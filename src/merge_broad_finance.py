import json
import random
import os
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

def merge_broad_finance():
    print("--- MERGING BROAD FINANCE REASONING (1250 ROWS TOTAL) ---")
    
    # 1. Load existing arithmetic rows (1100 rows)
    existing_file = "data/finance/finance_curated.jsonl"
    existing_records = []
    if os.path.exists(existing_file):
        with open(existing_file, "r", encoding="utf-8") as f:
            for line in f:
                existing_records.append(json.loads(line))
        print(f"Loaded {len(existing_records)} existing arithmetic records.")
    else:
        print("[WARNING] Existing finance_curated.jsonl not found! Will start fresh.")

    # 2. Load 150 qualitative QA rows from HF
    print("Loading virattt/financial-qa-10K...")
    ds = load_dataset("virattt/financial-qa-10K", split="train")
    
    # Filter for valid rows (with context and answers)
    valid_rows = [row for row in ds if row.get("question") and row.get("answer") and row.get("context")]
    print(f"Total valid qualitative QA rows available: {len(valid_rows)}")
    
    sample_size = min(len(valid_rows), 150)
    qual_sample = random.sample(valid_rows, sample_size)
    print(f"Selected {sample_size} qualitative reasoning rows.")
    
    new_records = []
    for row in qual_sample:
        prompt = (
            "You are a quantitative financial analyst. Solve the user's financial arithmetic or analytical query by extracting the exact facts or numbers from the provided context and reasoning step-by-step.\n"
            f"Financial Context:\n{row['context']}\n\n"
            f"Question: {row['question']}"
        )
        
        # Build logical reasoning trace
        trace = (
            f"1. Context Examination: The user is asking: '{row['question']}'.\n"
            f"2. Fact Extraction: Reviewing the provided context: '{row['context'][:250]}...'\n"
            f"3. Logical Application: Aligning the facts in the text to answer the query.\n"
            f"4. Conclusion: The exact match indicates the answer is '{row['answer']}'."
        )
        
        completion = f"<think>\n{trace}\n</think>\n<answer>{row['answer']}</answer>"
        
        new_records.append({
            "original_prompt": clean_text(prompt),
            "original_completion": completion
        })
        
    # Combine lists
    combined_records = existing_records + new_records
    
    # Shuffle to interleave arithmetic and qualitative reasoning
    random.shuffle(combined_records)
    print(f"Total records in merged dataset: {len(combined_records)}")
    
    # Save back to file
    with open(existing_file, "w", encoding="utf-8") as f:
        for r in combined_records:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
            
    print(f"Successfully saved merged dataset to: {existing_file} ({os.path.getsize(existing_file) / (1024*1024):.2f} MB)")

if __name__ == "__main__":
    merge_broad_finance()
