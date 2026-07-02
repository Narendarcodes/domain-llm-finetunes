import json
import random
import os

BASE_FILE = "data/eval/base_model_responses.jsonl"
FINETUNED_FILE = r"data\eval\finetuned_model_responses.jsonl"
OUTPUT_EVAL = "data/eval/blind_evaluation_set.json"
OUTPUT_KEY = "data/eval/blind_evaluation_key.json"

def load_jsonl(filepath):
    data = {}
    with open(filepath, "r", encoding="utf-8") as f:
        for line in f:
            if not line.strip(): continue
            row = json.loads(line)
            # Use prompt_id as key
            pid = row.get("prompt_id")
            if pid is not None:
                data[pid] = row
    return data

def main():
    base_data = load_jsonl(BASE_FILE)
    ft_data = load_jsonl(FINETUNED_FILE)
    
    blind_evals = []
    answer_key = {}
    
    for pid, base_row in base_data.items():
        if pid not in ft_data:
            continue
            
        ft_row = ft_data[pid]
        
        prompt_text = base_row["prompt_text"]
        expected_answer = base_row["expected_answer"]
        base_resp = base_row["base_response"]
        ft_resp = ft_row["finetuned_response"]
        
        # Randomly shuffle A and B
        models = [("Base", base_resp), ("Finetuned", ft_resp)]
        random.shuffle(models)
        
        model_a_name, model_a_resp = models[0]
        model_b_name, model_b_resp = models[1]
        
        blind_evals.append({
            "prompt_id": pid,
            "category": base_row["category"],
            "prompt": prompt_text,
            "expected_answer_for_reference": expected_answer,
            "Model_A_Response": model_a_resp,
            "Model_B_Response": model_b_resp
        })
        
        answer_key[pid] = {
            "Model_A_is": model_a_name,
            "Model_B_is": model_b_name
        }
        
    with open(OUTPUT_EVAL, "w", encoding="utf-8") as f:
        json.dump(blind_evals, f, indent=2)
        
    with open(OUTPUT_KEY, "w", encoding="utf-8") as f:
        json.dump(answer_key, f, indent=2)
        
    print(f"Successfully merged {len(blind_evals)} prompts!")
    print(f"Blind Eval File: {OUTPUT_EVAL}")
    print(f"Answer Key File: {OUTPUT_KEY}")

if __name__ == "__main__":
    main()
