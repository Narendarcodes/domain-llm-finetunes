import json
import os
import sys
import tarfile
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig
from peft import PeftModel

# Configuration
BASE_MODEL_ID = "mistralai/Mixtral-8x7B-Instruct-v0.1"
ADAPTER_TGZ_PATH = "models/finance/weights/adaption_mixtral_8x7b_instruc_finqa_arithmetic_samples_f96e62c6.tgz"
EXTRACT_DIR = "./models/finance/extracted"
PROMPTS_PATH = "data/eval/eval_prompts.json"
OUTPUT_FILE = "data/eval/finetuned_model_responses.jsonl"
HUGGINGFACE_TOKEN = os.environ.get("HF_TOKEN", None) # Provide via environment or edit directly

def extract_adapter_if_needed():
    if not os.path.exists(EXTRACT_DIR):
        print(f"Extracting adapter tarball from {ADAPTER_TGZ_PATH} to {EXTRACT_DIR}...")
        if not os.path.exists(ADAPTER_TGZ_PATH):
            print(f"[ERROR] Tarball not found at {ADAPTER_TGZ_PATH}!")
            print("Please make sure you have unzipped your download or edit ADAPTER_TGZ_PATH.")
            sys.exit(1)
        os.makedirs(EXTRACT_DIR, exist_ok=True)
        import subprocess
        try:
            subprocess.run(["tar", "-xf", ADAPTER_TGZ_PATH, "-C", EXTRACT_DIR], check=True)
            print("Extraction complete!")
        except Exception as e:
            print(f"[ERROR] Native tar extraction failed: {e}")
            sys.exit(1)
    else:
        print(f"Extracted adapter folder found at {EXTRACT_DIR}.")

def run_finetuned_inference():
    extract_adapter_if_needed()

    if not os.path.exists(PROMPTS_PATH):
        print(f"[ERROR] Prompts file not found at {PROMPTS_PATH}! Run generate_eval_prompts.py first.")
        sys.exit(1)

    with open(PROMPTS_PATH, "r", encoding="utf-8") as f:
        prompts = json.load(f)

    # Determine run mode
    run_all = "--run-all" in sys.argv

    # 4-bit Quantization Config to fit model in Kaggle GPU memory
    print(f"Configuring 4-bit quantization for base model: {BASE_MODEL_ID}...")
    bnb_config = BitsAndBytesConfig(
        load_in_4bit=True,
        bnb_4bit_use_double_quant=True,
        bnb_4bit_quant_type="nf4",
        bnb_4bit_compute_dtype=torch.float16
    )

    print("Loading base tokenizer and model (this might take a few minutes)...")
    tokenizer = AutoTokenizer.from_pretrained(BASE_MODEL_ID, token=HUGGINGFACE_TOKEN)
    tokenizer.pad_token = tokenizer.eos_token

    base_model = AutoModelForCausalLM.from_pretrained(
        BASE_MODEL_ID,
        quantization_config=bnb_config,
        device_map="auto",
        token=HUGGINGFACE_TOKEN
    )

    print(f"Loading LoRA adapter from {EXTRACT_DIR}...")
    # PEFT automatically finds files like adapter_config.json in the dir
    model = PeftModel.from_pretrained(base_model, EXTRACT_DIR)
    model.eval()

    if not run_all:
        print("\n--- RUNNING PRE-FLIGHT CHECK (PROMPT ID = 1) ---")
        prompt = prompts[0]
        prompt_text = prompt["prompt_text"]
        
        print(f"Prompt ID: {prompt['prompt_id']}")
        print(f"Category: {prompt['category']}")
        print(f"Expected Answer: {prompt['expected_answer']}")
        print("Querying Fine-Tuned Model with greedy decoding...")

        # Apply Chat Template (requires chat template configuration)
        messages = [{"role": "user", "content": prompt_text}]
        inputs = tokenizer.apply_chat_template(
            messages,
            add_generation_prompt=True,
            return_tensors="pt"
        ).to("cuda")

        with torch.no_grad():
            outputs = model.generate(
                inputs,
                max_new_tokens=512,
                do_sample=False,
                pad_token_id=tokenizer.eos_token_id
            )
        
        # Decode only the generated response tokens (skipping input tokens)
        gen_tokens = outputs[0][inputs.shape[1]:]
        completion_text = tokenizer.decode(gen_tokens, skip_special_tokens=True).strip()

        print("\n--- FINE-TUNED MODEL RESPONSE ---")
        print(completion_text)
        print("---------------------------------\n")
        print("[SUCCESS] Pre-flight check completed! Compare this output to your baseline model response.")
        print("Verify the reasoning traces (<think>...</think>) are active.")
        print("To run the full 50 prompts, run: python src/run_finetuned_inference.py --run-all")

    else:
        print("\n--- RUNNING FULL INFERENCE ON 50 PROMPTS ---")
        
        existing_responses = {}
        if os.path.exists(OUTPUT_FILE):
            with open(OUTPUT_FILE, "r", encoding="utf-8") as f:
                for line in f:
                    data = json.loads(line)
                    existing_responses[data["prompt_id"]] = data
            print(f"Found {len(existing_responses)} existing responses in {OUTPUT_FILE}. Skipping already completed prompts.")

        # Open file in append mode
        with open(OUTPUT_FILE, "a", encoding="utf-8") as f:
            for idx, prompt in enumerate(prompts, 1):
                p_id = prompt["prompt_id"]
                if p_id in existing_responses:
                    continue

                prompt_text = prompt["prompt_text"]
                print(f"[{idx}/50] Querying prompt_id={p_id} ({prompt['category']})...")

                messages = [{"role": "user", "content": prompt_text}]
                inputs = tokenizer.apply_chat_template(
                    messages,
                    add_generation_prompt=True,
                    return_tensors="pt"
                ).to("cuda")

                try:
                    with torch.no_grad():
                        outputs = model.generate(
                            inputs,
                            max_new_tokens=512,
                            do_sample=False,
                            pad_token_id=tokenizer.eos_token_id
                        )
                    
                    gen_tokens = outputs[0][inputs.shape[1]:]
                    completion_text = tokenizer.decode(gen_tokens, skip_special_tokens=True).strip()
                except Exception as e:
                    print(f"[ERROR] Generation failed for prompt_id={p_id}: {e}")
                    completion_text = f"Error during generation: {e}"

                # Write response incrementally
                record = {
                    "prompt_id": p_id,
                    "category": prompt["category"],
                    "prompt_text": prompt_text,
                    "expected_answer": prompt["expected_answer"],
                    "finetuned_response": completion_text
                }
                f.write(json.dumps(record, ensure_ascii=False) + "\n")
                f.flush()

        print(f"\n[SUCCESS] Completed all 50 prompts! Output saved to: {OUTPUT_FILE}")

if __name__ == "__main__":
    run_finetuned_inference()
