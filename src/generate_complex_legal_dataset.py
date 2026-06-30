import os
import json
import random
import requests
from tqdm import tqdm
from dotenv import load_dotenv

# Load API Key from .env
load_dotenv()
NVIDIA_API_KEY = os.environ.get("NVIDIA_API_KEY")

if not NVIDIA_API_KEY:
    print("ERROR: NVIDIA_API_KEY not found in .env file.")
    exit(1)

# API Endpoint and Model
API_URL = "https://integrate.api.nvidia.com/v1/chat/completions"
# Using Llama 3.1 70B for highly complex reasoning capability
MODEL_NAME = "meta/llama-3.1-70b-instruct"

# File Paths
INPUT_FILE = "data/legal/legal_curated.jsonl"
OUTPUT_FILE = "data/legal/legal_curated_2000_complex.jsonl"
# Set to 5 for initial testing, change to 2000 for final run
NUM_ROWS_TO_GENERATE = 2000 

def load_source_data(filepath):
    data = []
    with open(filepath, "r", encoding="utf-8") as f:
        for line in f:
            if line.strip():
                data.append(json.loads(line))
    return data

def generate_synthetic_row(source_clause):
    headers = {
        "Authorization": f"Bearer {NVIDIA_API_KEY}",
        "Content-Type": "application/json"
    }

    prompt = f"""You are a master legal data synthesizer and Senior Corporate Counsel. 
I am going to provide you with a basic commercial contract clause and its risk classification from the CUAD dataset.

Your objective is to transform this static fact into a highly complex, multi-step legal reasoning training example.

Output MUST be a raw JSON object (do NOT wrap it in markdown code blocks, just raw JSON) with exactly three keys:
"instruction": A complex prompt asking to analyze the client scenario, identify the specific risk in the clause, explain the danger, and draft a rewrite to mitigate it.
"input": A messy, realistic client scenario followed by the actual contract clause text.
"output": The target response. It MUST begin with `<reasoning_start>` followed by a deep, multi-step legal analysis simulating a master lawyer's thought process, then `<reasoning_end>`, followed by the final drafted rewrite of the clause.

Original Clause Data:
{json.dumps(source_clause, indent=2)}
"""

    payload = {
        "model": MODEL_NAME,
        "messages": [
            {"role": "system", "content": "You are a helpful data generation assistant. Always output valid, raw JSON."},
            {"role": "user", "content": prompt}
        ],
        "temperature": 0.7,
        "max_tokens": 2048,
        "top_p": 1
    }

    try:
        response = requests.post(API_URL, headers=headers, json=payload)
        response.raise_for_status()
        content = response.json()["choices"][0]["message"]["content"].strip()
        
        # Clean up any accidental markdown blocks the LLM might have added
        if content.startswith("```json"):
            content = content[7:]
        if content.startswith("```"):
            content = content[3:]
        if content.endswith("```"):
            content = content[:-3]
            
        return json.loads(content.strip())
    except Exception as e:
        print(f"API Error or JSON Parsing Error: {e}")
        # Print out the raw response to debug if it failed parsing
        try:
            print(f"Raw Output: {response.json()['choices'][0]['message']['content']}")
        except:
            pass
        return None

def main():
    print(f"Loading {INPUT_FILE}...")
    source_data = load_source_data(INPUT_FILE)
    print(f"Loaded {len(source_data)} real contract clauses.")
    
    print(f"\nGenerating {NUM_ROWS_TO_GENERATE} synthetic complex legal rows using {MODEL_NAME}...")
    
    successful_rows = 0
    with open(OUTPUT_FILE, "w", encoding="utf-8") as out_f:
        # Use tqdm to show progress bar
        pbar = tqdm(total=NUM_ROWS_TO_GENERATE, desc="Generating")
        
        while successful_rows < NUM_ROWS_TO_GENERATE:
            # Randomly sample a clause with replacement
            clause = random.choice(source_data)
            
            synthetic_row = generate_synthetic_row(clause)
            
            if synthetic_row and "instruction" in synthetic_row and "output" in synthetic_row:
                out_f.write(json.dumps(synthetic_row, ensure_ascii=False) + "\n")
                out_f.flush()
                successful_rows += 1
                pbar.update(1)
                
        pbar.close()
        
    print(f"\n[SUCCESS] Saved {successful_rows} complex rows to {OUTPUT_FILE}")

if __name__ == "__main__":
    main()
