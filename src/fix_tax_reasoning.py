import os
import re
import json
import requests
import time
from tqdm import tqdm
import concurrent.futures

# Load API Key from .env
from dotenv import load_dotenv
load_dotenv()
NVIDIA_API_KEY = os.getenv("NVIDIA_API_KEY")
API_URL = "https://integrate.api.nvidia.com/v1/chat/completions"
MODEL_NAME = "meta/llama-3.1-70b-instruct"

INPUT_FILE = "data/legal/legal_curated_augmented.jsonl"
OUTPUT_FILE = "data/legal/legal_curated_augmented_fixed.jsonl"

def parse_tax_prompt(prompt):
    # Extracts Statute, Facts, and Question using regex
    statute_match = re.search(r"Rule:\s*(.*?)\nFacts:", prompt, re.DOTALL)
    facts_match = re.search(r"Facts:\s*(.*?)\nQuestion to Evaluate:", prompt, re.DOTALL)
    question_match = re.search(r"Question to Evaluate:\s*(.*)$", prompt, re.DOTALL)
    
    statute = statute_match.group(1).strip() if statute_match else ""
    facts = facts_match.group(1).strip() if facts_match else ""
    question = question_match.group(1).strip() if question_match else ""
    
    return statute, facts, question

def generate_tax_reasoning(statute, facts, question, answer):
    headers = {
        "Authorization": f"Bearer {NVIDIA_API_KEY}",
        "Content-Type": "application/json"
    }
    
    prompt = f"""You are a master tax attorney and CPA. I will provide you with a statutory tax rule, a fact pattern, and a question statement. 

Rule: {statute}
Facts: {facts}
Question: {question}
Expected Answer: {answer}

Your goal is to write a detailed, step-by-step reasoning trace that applies the statutory tax rule to the facts, performs the exact mathematical calculations of tax liability, compares the calculated tax to the question statement, and determines whether it is an ENTAILMENT or CONTRADICTION.

Structure your response exactly as follows:
<think>
[Detailed step-by-step mathematical calculation and legal application of the tax statute to the facts. Reference specific names, thresholds, and calculations.]
</think>
<answer>{answer}</answer>
"""

    payload = {
        "model": MODEL_NAME,
        "messages": [
            {"role": "system", "content": "You are a helpful tax reasoning assistant. Always output the exact structure requested with <think> and <answer> tags."},
            {"role": "user", "content": prompt}
        ],
        "temperature": 0.1,
        "max_tokens": 1024,
        "top_p": 1
    }

    for attempt in range(5):
        try:
            response = requests.post(API_URL, headers=headers, json=payload)
            response.raise_for_status()
            content = response.json()["choices"][0]["message"]["content"].strip()
            
            # Simple validation: must contain both think and answer tags
            if "<think>" in content and "</think>" in content and "<answer>" in content and "</answer>" in content:
                return content
            else:
                print(f"\n[WARNING] Formatting mismatch. Retry {attempt+1}... Content: {content[:100]}...")
                time.sleep(2)
        except Exception as e:
            print(f"\n[ERROR] Request failed: {e}. Retry {attempt+1}...")
            time.sleep(5)
            
    return None

def process_row(row):
    prompt = row.get("instruction") or ""
    completion = row.get("output") or ""
    
    # Check if this is a tax row
    if "statutory tax rule" in prompt:
        # Extract statutory parts
        statute, facts, question = parse_tax_prompt(prompt)
        
        # Get expected answer
        m = re.search(r"<answer>\s*(.*?)\s*</answer>", completion, re.IGNORECASE)
        answer = m.group(1).strip() if m else completion.strip()
        
        # Generate clean reasoning
        new_completion = generate_tax_reasoning(statute, facts, question, answer)
        if new_completion:
            row["output"] = new_completion
            return row, True
        else:
            return row, False
    return row, False

def main():
    if not NVIDIA_API_KEY:
        print("[ERROR] NVIDIA_API_KEY not found in environment!")
        return

    print(f"Loading {INPUT_FILE}...")
    rows = []
    with open(INPUT_FILE, "r", encoding="utf-8") as f:
        for line in f:
            if line.strip():
                rows.append(json.loads(line))
    print(f"Loaded {len(rows)} rows.")

    # 1. Deduplicate rows
    seen_prompts = set()
    unique_rows = []
    duplicates_removed = 0
    
    for r in rows:
        prompt = r.get("instruction") or ""
        # Check for placeholder-only text or exact duplicates
        if "Object Code and Source Code for );" in prompt:
            duplicates_removed += 1
            print("Removing truncated CUAD placeholder row.")
            continue
            
        if prompt in seen_prompts:
            duplicates_removed += 1
            continue
            
        seen_prompts.add(prompt)
        unique_rows.append(r)
        
    print(f"Deduplicated: Removed {duplicates_removed} duplicate or malformed rows. Remaining: {len(unique_rows)} rows.")

    # 2. Fix tax reasoning in parallel
    print("Fixing tax reasoning traces using Nvidia Llama-3.1-70B-Instruct API...")
    fixed_rows = []
    
    # We use ThreadPoolExecutor to run API calls in parallel (max 5 threads to respect rate limits)
    with concurrent.futures.ThreadPoolExecutor(max_workers=5) as executor:
        futures = {executor.submit(process_row, r): r for r in unique_rows}
        
        fixed_count = 0
        failed_count = 0
        
        for future in tqdm(concurrent.futures.as_completed(futures), total=len(unique_rows), desc="Processing"):
            row, was_fixed = future.result()
            fixed_rows.append(row)
            if was_fixed:
                fixed_count += 1
            elif "statutory tax rule" in (row.get("instruction") or ""):
                failed_count += 1
                print(f"\n[WARNING] Failed to regenerate reasoning for prompt: {row.get('instruction')[:100]}...")

    print(f"Finished processing. Successfully regenerated {fixed_count} tax reasoning traces. Failed: {failed_count}.")

    # 3. Write back to output file
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        for r in fixed_rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(f"Saved cleaned and fixed dataset to {OUTPUT_FILE}")

    # Overwrite the original augmented file with the fixed version
    os.replace(OUTPUT_FILE, INPUT_FILE)
    print(f"Successfully updated {INPUT_FILE} in-place.")

if __name__ == "__main__":
    main()
