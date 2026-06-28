import os
import json
import random
import requests
from tqdm import tqdm
from dotenv import load_dotenv

# Load API Key from .env
load_dotenv()
# --- OPENCODE API CONFIGURATION ---
OPENCODE_API_KEY = os.environ.get("zen_api_key")

if not OPENCODE_API_KEY:
    print("ERROR: zen_api_key not found in .env file.")
    exit(1)

# You might need to change this URL if Opencode uses a different one!
API_URL = "https://opencode.ai/zen/v1/chat/completions" 
# Change this to whatever model name Opencode uses (e.g., 'llama-3.1-70b-instruct')
MODEL_NAME = "deepseek-v4-flash-free" 

# File Paths
INPUT_FILE = "data/finance/finance_curated.jsonl"
OUTPUT_FILE = "data/finance/finance_curated_1000_complex.jsonl"
NUM_ROWS_TO_GENERATE = 1000

def load_source_data(filepath):
    data = []
    with open(filepath, "r", encoding="utf-8") as f:
        for line in f:
            if line.strip():
                data.append(json.loads(line))
    return data

def generate_synthetic_row(source_row):
    headers = {
        "Authorization": f"Bearer {OPENCODE_API_KEY}",
        "Content-Type": "application/json"
    }

    prompt = f"""You are a master quantitative financial analyst. 
I am going to provide you with a raw financial Q&A pair where the original completion stops at a mathematical formula instead of actually calculating the final number.

Your objective is to rewrite this into a highly complex, multi-step financial reasoning training example where the math is explicitly calculated and solved.

Output MUST be a raw JSON object (do NOT wrap it in markdown code blocks, just raw JSON) with exactly three keys:
"instruction": A complex prompt asking to analyze the financial data and solve the query step-by-step.
"input": The financial tables and context.
"output": The target response. It MUST begin with `<reasoning_start>` followed by a deep, step-by-step mathematical execution where you ACTUALLY COMPUTE THE FINAL NUMBERS. End with `<reasoning_end>`, followed by the final resolved numeric answer.

Original Prompt:
{source_row.get("original_prompt", "")}

Original Completion (Notice how it fails to compute the final answer! Fix this!):
{source_row.get("original_completion", "")}
"""

    payload = {
        "model": MODEL_NAME,
        "messages": [
            {"role": "system", "content": "You are a helpful data generation assistant. Always output valid, raw JSON."},
            {"role": "user", "content": prompt}
        ],
        "temperature": 0.7,
        "max_tokens": 16384,
        "top_p": 1
    }

    try:
        response = requests.post(API_URL, headers=headers, json=payload)
        response.raise_for_status()
        
        message = response.json()["choices"][0]["message"]
        content = message.get("content", "")
        if not content:
            content = message.get("reasoning_content", "")
            
        content = content.strip()
        
        # Clean up any accidental markdown blocks the LLM might have added
        if content.startswith("```json"):
            content = content[7:]
        if content.startswith("```"):
            content = content[3:]
        if content.endswith("```"):
            content = content[:-3]
            
        return json.loads(content.strip())
    except Exception as e:
        print(f"\nAPI or Parsing Error: {e}")
        try:
            print(f"Raw Response: {response.text}")
        except:
            pass
        raise e

def main():
    print(f"Loading {INPUT_FILE}...")
    source_data = load_source_data(INPUT_FILE)
    print(f"Loaded {len(source_data)} raw financial records.")
    
    print(f"\nGenerating {NUM_ROWS_TO_GENERATE} synthetic complex finance rows using {MODEL_NAME}...")
    
    successful_rows = 0
    with open(OUTPUT_FILE, "w", encoding="utf-8") as out_f:
        # Use tqdm to show progress bar
        pbar = tqdm(total=NUM_ROWS_TO_GENERATE, desc="Generating")
        
        while successful_rows < NUM_ROWS_TO_GENERATE:
            # Randomly sample a clause with replacement
            row = random.choice(source_data)
            
            synthetic_row = generate_synthetic_row(row)
            
            if synthetic_row and "instruction" in synthetic_row and "output" in synthetic_row:
                out_f.write(json.dumps(synthetic_row, ensure_ascii=False) + "\n")
                out_f.flush()
                successful_rows += 1
                pbar.update(1)
                
        pbar.close()
        
    print(f"\n[SUCCESS] Saved {successful_rows} complex rows to {OUTPUT_FILE}")

if __name__ == "__main__":
    main()
