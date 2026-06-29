import json
import os
import random
from collections import defaultdict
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

def create_legal_dataset():
    print("--- CREATING EXPANDED LEGAL DATASET (1100 ROWS) ---")
    curated_records = []

    # 1. Load zenml/cuad-deepseek
    print("Loading zenml/cuad-deepseek...")
    cuad_ds = load_dataset("zenml/cuad-deepseek", split="train")
    
    # Stratify by label to ensure balance
    by_label = defaultdict(list)
    for row in cuad_ds:
        label = row["label"]
        by_label[label].append(row)
        
    print(f"Total CUAD labels: {len(by_label)}")
    
    # We want 800 rows from CUAD (balanced)
    cuad_selected = []
    labels = list(by_label.keys())
    per_label_target = max(1, 800 // len(labels))
    
    for label in labels:
        rows = by_label[label]
        sample_size = min(len(rows), per_label_target)
        sampled = random.sample(rows, sample_size)
        cuad_selected.extend(sampled)
        
    # Sample additional to hit exactly 800
    if len(cuad_selected) < 800:
        flat_remainder = [r for label in labels for r in by_label[label] if r not in cuad_selected]
        additional = random.sample(flat_remainder, 800 - len(cuad_selected))
        cuad_selected.extend(additional)
        
    print(f"Selected {len(cuad_selected)} rows from zenml/cuad-deepseek")
    
    for row in cuad_selected:
        prompt = (
            "You are reviewing a commercial contract clause for risk classification.\n"
            f"CLAUSE TEXT: {row['clause']}\n"
            f"CONTEXT: {row['clause_with_context'][:1000]}\n"
            "Classify this clause into one of the CUAD categories (e.g., Governing Law, Indemnification, etc.) or NONE."
        )
        
        trace = row.get("rationale") or row.get("reasoning_trace") or "Analyze the contract text and identify classification flags."
        trace = clean_text(trace)
        label = clean_text(row["label"])
        
        completion = f"<think>\n{trace}\n</think>\n<answer>{label}</answer>"
        
        curated_records.append({
            "original_prompt": clean_text(prompt),
            "original_completion": completion
        })

    # 2. Load nguha/legalbench hearsay
    print("Loading nguha/legalbench hearsay...")
    hearsay_ds = load_dataset("nguha/legalbench", "hearsay", split="test")
    hearsay_sample = list(hearsay_ds) # Keep all 94 rows
    print(f"Selected {len(hearsay_sample)} rows from legalbench hearsay")
    
    for row in hearsay_sample:
        prompt = (
            "Evaluate the following witness statement and determine if it constitutes hearsay under Rule 801 of the Federal Rules of Evidence.\n"
            f"FACT PATTERN / STATEMENT: {row['text']}\n"
            "Answer with Yes or No and explain your reasoning."
        )
        
        ans = row["answer"]
        slice_name = row["slice"]
        
        toma_explanation = (
            "the statement is offered to prove the truth of the matter asserted (TOMA)." 
            if ans == "Yes" else 
            "the statement is not offered for the truth of the matter asserted (TOMA) or falls under a verbal act/state of mind exclusion."
        )
        
        trace = (
            f"Issue: Does the out-of-court statement constitute hearsay under Federal Rule of Evidence 801?\n"
            f"Rule: Hearsay is an out-of-court statement offered to prove the truth of the matter asserted.\n"
            f"Application:\n"
            f"- Fact Pattern: \"{row['text']}\"\n"
            f"- Slice category: {slice_name}\n"
            f"- Analysis: The statement was made out of court. Under the rules of evidence, {toma_explanation}\n"
            f"Conclusion: Therefore, the statement is {'' if ans == 'Yes' else 'not '}hearsay."
        )
        
        completion = f"<think>\n{trace}\n</think>\n<answer>{ans}</answer>"
        
        curated_records.append({
            "original_prompt": clean_text(prompt),
            "original_completion": completion
        })

    # 3. Load nguha/legalbench sara_entailment
    print("Loading nguha/legalbench sara_entailment...")
    sara_ds = load_dataset("nguha/legalbench", "sara_entailment", split="test")
    # We want 206 rows to reach exactly 1100 (800 + 94 + 206 = 1100)
    sara_sample = random.sample(list(sara_ds), min(len(sara_ds), 206))
    print(f"Selected {len(sara_sample)} rows from legalbench sara_entailment")
    
    for row in sara_sample:
        prompt = (
            "Analyze the statutory tax rule and the fact pattern to determine if the question statement is an ENTAILMENT or CONTRADICTION under section 1(c) of the US Tax Code.\n"
            f"Rule: {row['statute']}\n"
            f"Facts: {row['description']}\n"
            f"Question to Evaluate: {row['question']}"
        )
        
        ans = row["answer"]
        
        trace = (
            f"Rule Deconstruction:\n"
            f"Statutory provision: {row['statute']}\n"
            f"Facts: {row['description']}\n"
            f"Hypothesis: {row['question']}\n"
            f"Analysis: Decomposing the statutory brackets and applying the mathematical tax formula to the given taxable income. "
            f"Comparing the calculated tax liability with the hypothesis statement value. The hypothesis is logically {ans.lower()} under the rules."
        )
        
        completion = f"<think>\n{trace}\n</think>\n<answer>{ans}</answer>"
        
        curated_records.append({
            "original_prompt": clean_text(prompt),
            "original_completion": completion
        })

    # Shuffle the records
    random.shuffle(curated_records)
    print(f"Total curated legal records: {len(curated_records)}")
    
    # Save to file
    out_path = "data/legal/legal_curated.jsonl"
    with open(out_path, "w", encoding="utf-8") as f:
        for r in curated_records:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
            
    print(f"Successfully saved expanded legal dataset to: {out_path} ({os.path.getsize(out_path) / (1024*1024):.2f} MB)")

if __name__ == "__main__":
    create_legal_dataset()
