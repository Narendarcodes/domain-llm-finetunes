import json
import os
import random
import time
import requests
from datasets import load_dataset

# Spelling corrections dictionary to clean up text
SPELLING_CORRECTIONS = {
    "అద్యక్షుడు": "అధ్యక్షుడు",
    "స్టాయి": "స్థాయి",
    "పరిది": "పరిధి",
    "బాగంగా": "భాగంగా",
    "బాద్యత": "బాధ్యత",
    "సబ్యులు": "సభ్యులు",
    "ప్రభుత్వము": "ప్రభుత్వం",
    "ముఖ్యమంత్రి": "ముఖ్యమంత్రి",
    "రరాష్ట్ర": "రాష్ట్ర",
    "అబినందనలు": "అభినందనలు"
}

def clean_text(text):
    if not isinstance(text, str):
        return text
    for k, v in SPELLING_CORRECTIONS.items():
        text = text.replace(k, v)
    return text.strip()

def format_table(table_data):
    # Formats raw lists of lists table into markdown table
    if not table_data or not isinstance(table_data, list):
        return ""
    lines = []
    for row in table_data:
        lines.append("| " + " | ".join([str(x) for x in row]) + " |")
    if len(lines) > 1:
        # Add markdown separator
        col_count = len(table_data[0])
        lines.insert(1, "| " + " | ".join(["---"] * col_count) + " |")
    return "\n".join(lines)

def download_with_retry(url, retries=5, backoff=2):
    for i in range(retries):
        try:
            print(f"Attempt {i+1}/{retries} to download from {url}...")
            resp = requests.get(url, timeout=30)
            if resp.status_code == 200:
                return resp.json()
            else:
                print(f"HTTP error status: {resp.status_code}")
        except Exception as e:
            print(f"Network error on attempt {i+1}: {e}")
        time.sleep(backoff * (i + 1))
    raise ConnectionError(f"Failed to download from {url} after {retries} retries.")

def create_finance_dataset():
    print("--- CREATING EXPANDED FINANCE DATASET (1100 ROWS) ---")
    curated_records = []

    # 1. Download FinQA from GitHub with retries
    url = "https://raw.githubusercontent.com/czyssrs/FinQA/main/dataset/train.json"
    finqa_data = download_with_retry(url)
    
    # Filter for examples with valid qa steps and non-empty queries
    valid_finqa = []
    for row in finqa_data:
        qa = row.get("qa", {})
        if qa and qa.get("question") and qa.get("steps") and qa.get("exe_ans") is not None:
            valid_finqa.append(row)
            
    print(f"Total valid FinQA rows available: {len(valid_finqa)}")
    
    # Sample 550 rows
    target_finqa_rows = min(len(valid_finqa), 550)
    finqa_sample = random.sample(valid_finqa, target_finqa_rows)
    print(f"Selected {len(finqa_sample)} rows from FinQA")
    
    for row in finqa_sample:
        # Reconstruct table context
        table_md = format_table(row.get("table", []))
        pre_text = " ".join(row.get("pre_text", []))
        post_text = " ".join(row.get("post_text", []))
        
        prompt = (
            "You are a quantitative financial analyst. Solve the user's financial arithmetic query by extracting the exact numbers from the provided tables and executing the calculations sequentially.\n"
            f"Financial Context:\n{pre_text}\n\n{table_md}\n\n{post_text}\n\n"
            f"Question: {row['qa']['question']}"
        )
        
        # Format the gold calculations CoT
        steps = row["qa"].get("steps", [])
        step_lines = []
        for idx, s in enumerate(steps, 1):
            op = s.get("op", "calculate")
            arg1 = s.get("arg1", "")
            arg2 = s.get("arg2", "")
            res = s.get("res", "")
            step_lines.append(f"Step {idx}: Perform {op} on ({arg1}, {arg2}) -> Result = {res}")
            
        trace = (
            "1. Variable Extraction: Identified target columns and rows from the table.\n"
            "2. Mathematical Execution:\n" + 
            "\n".join([f"   - {line}" for line in step_lines]) + "\n" +
            f"3. Verification: Calculation verified against gold reasoning program: {row['qa'].get('program')}"
        )
        
        exe_ans = str(row["qa"]["exe_ans"])
        completion = f"<think>\n{trace}\n</think>\n<answer>{exe_ans}</answer>"
        
        curated_records.append({
            "original_prompt": clean_text(prompt),
            "original_completion": completion
        })

    # 2. Load cerebras/TAT-QA-Arithmetic-CoT
    print("Loading cerebras/TAT-QA-Arithmetic-CoT...")
    tat_ds = load_dataset("cerebras/TAT-QA-Arithmetic-CoT", split="train")
    
    # Sample 550 rows
    target_tat_rows = min(len(tat_ds), 550)
    tat_sample = random.sample(list(tat_ds), target_tat_rows)
    print(f"Selected {len(tat_sample)} rows from TAT-QA-Arithmetic-CoT")
    
    for row in tat_sample:
        # Prompt construction
        user_msg = ""
        for msg in row["messages"]:
            if msg["role"] == "user":
                user_msg = msg["content"]
                break
                
        prompt = (
            "You are a quantitative financial analyst. Solve the user's financial arithmetic query by extracting the exact numbers from the provided tables and executing the calculations sequentially.\n"
            f"Financial Context:\n{row['document']}\n\n"
            f"Question: {user_msg}"
        )
        
        # Split Cerebras native CoT into think and answer blocks
        raw_cot = row["answers"][0]
        if "The final answer is" in raw_cot:
            parts = raw_cot.split("The final answer is")
            think_block = parts[0].strip()
            answer_block = parts[1].strip().rstrip(".")
        else:
            think_block = raw_cot.strip()
            answer_block = "See step-by-step calculations above."
            
        completion = f"<think>\n{think_block}\n</think>\n<answer>{answer_block}</answer>"
        
        curated_records.append({
            "original_prompt": clean_text(prompt),
            "original_completion": completion
        })

    # Shuffle the records
    random.shuffle(curated_records)
    print(f"Total curated finance records: {len(curated_records)}")
    
    # Save to file
    out_path = "data/finance/finance_curated.jsonl"
    with open(out_path, "w", encoding="utf-8") as f:
        for r in curated_records:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
            
    print(f"Successfully saved expanded finance dataset to: {out_path} ({os.path.getsize(out_path) / (1024*1024):.2f} MB)")

if __name__ == "__main__":
    create_finance_dataset()
