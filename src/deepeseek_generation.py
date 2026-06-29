import os
import json
import random
import requests
import time
from tqdm import tqdm
from dotenv import load_dotenv

# Load API Key from .env
load_dotenv()
# --- API SELECTION ---
# Change this to "NVIDIA" if you want to use Nvidia API
USE_API = "NVIDIA" 

if USE_API == "OPENCODE":
    try:
        from google.colab import userdata
        API_KEY = userdata.get('zenapikey')
    except Exception:
        API_KEY = os.environ.get("zen_api_key")
    API_URL = "https://opencode.ai/zen/v1/chat/completions" 
    MODEL_NAME = "deepseek-v4-flash-free" 
elif USE_API == "NVIDIA":
    API_KEY = os.environ.get("NVIDIA_API_KEY")
    API_URL = "https://integrate.api.nvidia.com/v1/chat/completions"
    MODEL_NAME = "meta/llama-3.1-70b-instruct"
    
if not API_KEY:
    print(f"ERROR: API key for {USE_API} not found in .env file.")
    exit(1)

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
        "Authorization": f"Bearer {API_KEY}",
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
        err_msg = str(e)
        if "429" in err_msg or "Too Many Requests" in err_msg or "FreeUsageLimitError" in err_msg:
            time.sleep(5)
            return "RATE_LIMIT"
            
        print(f"\nAPI or Parsing Error: {e}")
        try:
            print(f"Raw Response: {response.text}")
        except:
            pass
        
        # SLEEP BACKOFF: If it hits a formatting error, wait 10 seconds
        time.sleep(10)
        return None

import concurrent.futures

def main():
    print(f"Loading {INPUT_FILE}...")
    source_data = load_source_data(INPUT_FILE)
    print(f"Loaded {len(source_data)} raw financial records.")
    
    # Nvidia NIM has a strict rate limit for free tier, 3 workers is very safe.
    max_workers = 80 if USE_API == "OPENCODE" else 3
    
    print(f"\nGenerating {NUM_ROWS_TO_GENERATE} synthetic complex finance rows using {MODEL_NAME} with {max_workers} workers...")
    
    successful_rows = 0
    if os.path.exists(OUTPUT_FILE):
        with open(OUTPUT_FILE, "r", encoding="utf-8") as f:
            successful_rows = sum(1 for line in f if line.strip())
            
    print(f"Resuming progress: {successful_rows} rows already saved in {OUTPUT_FILE}.")
    
    if successful_rows >= NUM_ROWS_TO_GENERATE:
        print("Dataset generation is already complete!")
        return

    with open(OUTPUT_FILE, "a", encoding="utf-8") as out_f:
        pbar = tqdm(total=NUM_ROWS_TO_GENERATE, desc="Generating", initial=successful_rows)
        current_max_workers = max_workers
        
        with concurrent.futures.ThreadPoolExecutor(max_workers=max_workers) as executor:
            active_futures = set()
            
            # Helper to keep the pool full of exactly enough tasks
            def submit_tasks():
                while len(active_futures) < current_max_workers and (successful_rows + len(active_futures) < NUM_ROWS_TO_GENERATE):
                    row = random.choice(source_data)
                    active_futures.add(executor.submit(generate_synthetic_row, row))
            
            # Initial fill
            submit_tasks()
            
            while active_futures:
                done, active_futures = concurrent.futures.wait(
                    active_futures, 
                    return_when=concurrent.futures.FIRST_COMPLETED
                )
                
                for f in done:
                    synthetic_row = f.result()
                    
                    if synthetic_row == "RATE_LIMIT":
                        if current_max_workers > 5:
                            current_max_workers = max(5, current_max_workers - 10)
                            print(f"\n[WARNING] 429 Rate Limit Hit! Dropping active workers to {current_max_workers}...")
                    
                    # If it succeeded and we still need rows, write it
                    elif synthetic_row and "instruction" in synthetic_row and "output" in synthetic_row:
                        if successful_rows < NUM_ROWS_TO_GENERATE:
                            out_f.write(json.dumps(synthetic_row, ensure_ascii=False) + "\n")
                            out_f.flush()
                            successful_rows += 1
                            pbar.update(1)
                
                # If a task failed (returned None/RATE_LIMIT), or if we just need more, replenish the pool
                submit_tasks()
                
        pbar.close()
        
    print(f"\n[SUCCESS] Saved {successful_rows} complex rows to {OUTPUT_FILE}")

if __name__ == "__main__":
    main()
    
    # Automatically download the file if running in Google Colab
    try:
        from google.colab import files
        print(f"\n[Colab Detected] Triggering automatic download of {OUTPUT_FILE} to your computer...")
        files.download(OUTPUT_FILE)
    except ImportError:
        pass
