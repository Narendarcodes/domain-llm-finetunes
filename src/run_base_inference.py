import json
import os
import sys
import time
from openai import OpenAI

# Load API key from .env file or environment
def load_nvidia_key():
    api_key = os.environ.get("NVIDIA_API_KEY")
    if api_key:
        return api_key
        
    if os.path.exists(".env"):
        for encoding in ["utf-8", "utf-16", "utf-8-sig", "latin1"]:
            try:
                with open(".env", "r", encoding=encoding) as f:
                    content = f.read()
                    if "NVIDIA_API_KEY" in content:
                        for line in content.splitlines():
                            stripped = line.strip()
                            if stripped.startswith("NVIDIA_API_KEY="):
                                return stripped.split("NVIDIA_API_KEY=")[1].strip().strip('"').strip("'")
            except Exception:
                continue
    return None

def run_base_inference():
    api_key = load_nvidia_key()
    if not api_key:
        print("\n[ERROR] NVIDIA_API_KEY not found! Please add it to your .env file or export it:")
        print('NVIDIA_API_KEY="nvapi-your-key-here"')
        sys.exit(1)

    # Initialize OpenAI client pointing to NVIDIA integrate endpoint
    client = OpenAI(
        base_url="https://integrate.api.nvidia.com/v1",
        api_key=api_key
    )

    # Load prompts
    prompts_path = "data/eval/eval_prompts.json"
    if not os.path.exists(prompts_path):
        print(f"[ERROR] Prompts file not found at {prompts_path}! Run generate_eval_prompts.py first.")
        sys.exit(1)
        
    with open(prompts_path, "r", encoding="utf-8") as f:
        prompts = json.load(f)

    # Determine run mode
    run_all = "--run-all" in sys.argv
    
    if not run_all:
        print("\n--- RUNNING PRE-FLIGHT CHECK (PROMPT ID = 1) ---")
        prompt = prompts[0]
        prompt_text = prompt["prompt_text"]
        
        print(f"Prompt ID: {prompt['prompt_id']}")
        print(f"Category: {prompt['category']}")
        print(f"Expected Answer: {prompt['expected_answer']}")
        print(f"Querying NVIDIA NIM (mistralai/mixtral-8x7b-instruct-v0.1) with temperature=0...")
        
        try:
            response = client.chat.completions.create(
                model="mistralai/mixtral-8x7b-instruct-v0.1",
                messages=[{"role": "user", "content": prompt_text}],
                temperature=0.0,
                max_tokens=512
            )
            completion_text = response.choices[0].message.content.strip()
            print("\n--- BASELINE MODEL RESPONSE ---")
            print(completion_text)
            print("--------------------------------\n")
            print("[SUCCESS] Pre-flight check completed! Verify the output above is coherent.")
            print("To run the full 50 prompts, run: python src/run_base_inference.py --run-all")
        except Exception as e:
            print(f"\n[ERROR] Pre-flight query failed: {e}")
            sys.exit(1)
            
    else:
        print("\n--- RUNNING FULL INFERENCE ON 50 PROMPTS ---")
        output_file = "data/eval/base_model_responses.jsonl"
        
        # Load existing responses to support resuming
        existing_responses = {}
        if os.path.exists(output_file):
            with open(output_file, "r", encoding="utf-8") as f:
                for line in f:
                    data = json.loads(line)
                    existing_responses[data["prompt_id"]] = data
            print(f"Found {len(existing_responses)} existing responses in {output_file}. Skipping already completed prompts.")

        # Open file in append mode
        with open(output_file, "a", encoding="utf-8") as f:
            for idx, prompt in enumerate(prompts, 1):
                p_id = prompt["prompt_id"]
                if p_id in existing_responses:
                    continue
                    
                prompt_text = prompt["prompt_text"]
                print(f"[{idx}/50] Querying prompt_id={p_id} ({prompt['category']})...")
                
                # Retry with exponential backoff on rate limits
                retries = 5
                backoff = 2
                for attempt in range(retries):
                    try:
                        response = client.chat.completions.create(
                            model="mistralai/mixtral-8x7b-instruct-v0.1",
                            messages=[{"role": "user", "content": prompt_text}],
                            temperature=0.0,
                            max_tokens=512
                        )
                        completion_text = response.choices[0].message.content.strip()
                        break
                    except Exception as e:
                        # If rate limited or network issue, backoff
                        if attempt == retries - 1:
                            print(f"[ERROR] Failed to query prompt_id={p_id} after {retries} retries. Error: {e}")
                            sys.exit(1)
                        print(f"[WARNING] Attempt {attempt+1} failed due to: {e}. Retrying in {backoff} seconds...")
                        time.sleep(backoff)
                        backoff *= 2
                
                # Write response incrementally
                record = {
                    "prompt_id": p_id,
                    "category": prompt["category"],
                    "prompt_text": prompt_text,
                    "expected_answer": prompt["expected_answer"],
                    "base_response": completion_text
                }
                f.write(json.dumps(record, ensure_ascii=False) + "\n")
                f.flush()
                
        print(f"\n[SUCCESS] Completed all 50 prompts! Output saved to: {output_file}")

if __name__ == "__main__":
    run_base_inference()
