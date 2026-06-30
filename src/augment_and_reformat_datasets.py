import json
import os
import random
from datasets import load_dataset

# Configuration
LEGAL_INPUT = "data/legal/legal_curated.jsonl"
LEGAL_OUTPUT = "data/legal/legal_curated_augmented.jsonl"
NUM_GENERAL_ROWS = 300

def load_jsonl(path):
    rows = []
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            if line.strip():
                rows.append(json.loads(line))
    return rows

def main():
    print("Loading general instruction dataset (databricks/databricks-dolly-15k)...")
    try:
        dolly_ds = load_dataset("databricks/databricks-dolly-15k", split="train")
        print(f"Loaded {len(dolly_ds)} rows from Dolly.")
    except Exception as e:
        print(f"Error loading Dolly from HF: {e}.")
        return

    # Sample Dolly rows and format to instruction/output
    dolly_sample = random.sample(list(dolly_ds), min(len(dolly_ds), NUM_GENERAL_ROWS))
    general_rows = []
    for row in dolly_sample:
        inst = row.get("instruction", "").strip()
        context = row.get("context", "").strip()
        response = row.get("response", "").strip()
        
        prompt = inst
        if context:
            prompt = f"{inst}\n\nContext:\n{context}"
            
        general_rows.append({
            "instruction": prompt,
            "output": response
        })
    print(f"Prepared {len(general_rows)} general alignment rows.")

    # Downsample and Augment Legal
    if os.path.exists(LEGAL_INPUT):
        print(f"Loading Legal dataset from {LEGAL_INPUT}...")
        raw_legal = load_jsonl(LEGAL_INPUT)
        
        # Categorize rows to reproduce the 594-row distribution
        cuad_rows = []
        hearsay_rows = []
        tax_rows = []
        
        for row in raw_legal:
            prompt = row.get("original_prompt") or row.get("instruction") or ""
            completion = row.get("original_completion") or row.get("output") or ""
            
            record = {"instruction": prompt, "output": completion}
            
            if "commercial contract clause" in prompt:
                cuad_rows.append(record)
            elif "hearsay under Rule 801" in prompt:
                hearsay_rows.append(record)
            elif "tax rule" in prompt:
                tax_rows.append(record)
        
        # Downsample CUAD to 400 and Tax to 100
        random.seed(42)  # For reproducibility
        sampled_cuad = random.sample(cuad_rows, min(len(cuad_rows), 400))
        sampled_tax = random.sample(tax_rows, min(len(tax_rows), 100))
        
        legal_rows = sampled_cuad + hearsay_rows + sampled_tax
        print(f"Downsampled Legal: {len(legal_rows)} rows (CUAD: {len(sampled_cuad)}, Hearsay: {len(hearsay_rows)}, Tax: {len(sampled_tax)})")
        
        # Mix and shuffle
        augmented_legal = legal_rows + general_rows
        random.shuffle(augmented_legal)
        
        with open(LEGAL_OUTPUT, "w", encoding="utf-8") as f:
            for r in augmented_legal:
                f.write(json.dumps(r, ensure_ascii=False) + "\n")
        print(f"Saved {len(augmented_legal)} rows to {LEGAL_OUTPUT}")
    else:
        print(f"Legal input file {LEGAL_INPUT} not found.")

if __name__ == "__main__":
    main()
