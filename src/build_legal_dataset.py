"""
Build Legal Dataset for Adaption Labs Hackathon
================================================
Strategy: Pure CUAD contract clause classification with genuine reasoning traces.
- Keep 800 existing CUAD rows from legal_curated.jsonl (they have quality <think>/<answer> traces)
- Drop ALL hearsay (94 rows) and tax entailment (206 rows) — they dilute the signal
- Augment with ~400 rows from zenml/cuad-deepseek (HuggingFace) for category diversity and NONE class
- Deduplicate across both local and HF datasets using clause text hashes
- Target: ~1,200 rows, all single-task (clause classification)
"""
import json
import hashlib
import re
import sys
import os
import random
from collections import Counter
from datasets import load_dataset

sys.stdout.reconfigure(encoding='utf-8')

INPUT_FILE = "data/legal/legal_curated.jsonl"
OUTPUT_FILE = "data/legal/legal_competition_dataset.jsonl"

def load_jsonl(filepath):
    rows = []
    with open(filepath, "r", encoding="utf-8") as f:
        for line in f:
            if line.strip():
                rows.append(json.loads(line))
    return rows

def is_cuad_row(row):
    """Check if this row is a CUAD contract clause classification row."""
    prompt = row.get("original_prompt", "")
    return "commercial contract clause" in prompt

def extract_answer(completion):
    """Extract the label from <answer>...</answer> tags."""
    m = re.search(r'<answer>(.*?)</answer>', completion, re.DOTALL)
    if m:
        return m.group(1).strip()
    return None

def has_valid_reasoning(completion):
    """Check that the completion has genuine <think>/<answer> tags with real content."""
    think_match = re.search(r'<think>(.*?)</think>', completion, re.DOTALL)
    answer_match = re.search(r'<answer>(.*?)</answer>', completion, re.DOTALL)
    
    if not think_match or not answer_match:
        return False
    
    think_text = think_match.group(1).strip()
    answer_text = answer_match.group(1).strip()
    
    # Reasoning must be substantial
    if len(think_text) < 100:
        return False
    if len(answer_text) < 2:
        return False
    
    # Check for the known templated filler pattern
    if "Decomposing the statutory brackets" in think_text:
        return False
    
    return True

def get_clause_hash(clause_text):
    """Generate MD5 hash of clean clause text for deduplication."""
    clean_text = clause_text.strip().lower()
    # Normalize whitespaces
    clean_text = re.sub(r'\s+', ' ', clean_text)
    return hashlib.md5(clean_text.encode('utf-8')).hexdigest()

def local_clause_text_hash(row):
    """Create a hash of the clause text from a local dataset row."""
    prompt = row.get("original_prompt", "") or row.get("instruction", "")
    m = re.search(r'CLAUSE TEXT:\s*(.*?)(?:CONTEXT:|$)', prompt, re.DOTALL)
    if m:
        clause = m.group(1).strip()
    else:
        clause = prompt[:500]
    return get_clause_hash(clause)

def reformat_to_instruction_output(row):
    """Convert original_prompt/original_completion to instruction/output format."""
    return {
        "instruction": row.get("original_prompt", ""),
        "output": row.get("original_completion", "")
    }

def main():
    print("=" * 60)
    print("LEGAL DATASET BUILDER WITH HF AUGMENTATION")
    print("=" * 60)
    
    # Step 1: Load and filter local data
    print(f"\n[1/6] Loading local data from {INPUT_FILE}...")
    local_rows = load_jsonl(INPUT_FILE)
    print(f"  Total local rows loaded: {len(local_rows)}")
    
    local_cuad = [r for r in local_rows if is_cuad_row(r)]
    print(f"  Local CUAD rows: {len(local_cuad)}")
    
    # Step 2: Validate local CUAD rows
    print(f"\n[2/6] Validating local reasoning quality...")
    valid_local_cuad = []
    for r in local_cuad:
        completion = r.get("original_completion", "")
        if has_valid_reasoning(completion):
            valid_local_cuad.append(r)
            
    print(f"  Valid local CUAD rows: {len(valid_local_cuad)}")
    
    # Step 3: Deduplicate local rows
    print(f"\n[3/6] Deduplicating local rows...")
    seen_hashes = set()
    deduped_local = []
    for r in valid_local_cuad:
        h = local_clause_text_hash(r)
        if h not in seen_hashes:
            seen_hashes.add(h)
            deduped_local.append(r)
    print(f"  Unique local CUAD rows: {len(deduped_local)}")
    
    # Step 4: Load and sample from zenml/cuad-deepseek
    print(f"\n[4/6] Loading zenml/cuad-deepseek from HuggingFace...")
    hf_ds = load_dataset("zenml/cuad-deepseek", split="train")
    print(f"  HF train dataset size: {len(hf_ds)}")
    
    # Group HF rows by label
    hf_by_label = {}
    for row in hf_ds:
        clause = row.get("clause", "")
        label = row.get("label", "")
        rationale = row.get("rationale", "")
        clause_with_context = row.get("clause_with_context", "")
        
        if not clause or not label or not rationale:
            continue
            
        h = get_clause_hash(clause)
        if h in seen_hashes:
            continue # Skip duplicate clauses already in local
            
        # Reconstruct into target instruction/output structure
        instruction = f"You are reviewing a commercial contract clause for risk classification.\nCLAUSE TEXT: {clause}\nCONTEXT: {clause_with_context}\nClassify this clause into one of the CUAD categories (e.g., Governing Law, Indemnification, etc.) or NONE."
        output = f"<think>\n{rationale}\n</think>\n<answer>{label}</answer>"
        
        row_obj = {
            "instruction": instruction,
            "output": output,
            "hash": h,
            "label": label
        }
        
        if label not in hf_by_label:
            hf_by_label[label] = []
        hf_by_label[label].append(row_obj)
        
    print("  Processed HF rows and grouped by label.")
    
    # Target: ~1,200 total rows. We have len(deduped_local) rows.
    target_total = 1200
    needed_rows = target_total - len(deduped_local)
    print(f"  Currently have {len(deduped_local)} local rows. Target: {target_total}. Need to sample {needed_rows} rows from HF.")
    
    # Local label distribution to see which categories need boosting
    local_labels = Counter()
    for r in deduped_local:
        lbl = extract_answer(r["original_completion"])
        if lbl:
            local_labels[lbl] += 1
            
    # Sample strategically:
    # 1. We want to boost underrepresented categories in local (count < 19).
    # 2. We want a decent representation of the NONE class (~60 rows total).
    # 3. We want a balanced distribution.
    
    sampled_hf_rows = []
    
    # Determine NONE class budget
    current_none_count = local_labels["NONE"]
    target_none_count = 60
    none_needed = max(0, target_none_count - current_none_count)
    
    random.seed(42)
    
    if "NONE" in hf_by_label and none_needed > 0:
        none_candidates = hf_by_label["NONE"]
        random.shuffle(none_candidates)
        sampled_none = none_candidates[:none_needed]
        sampled_hf_rows.extend(sampled_none)
        # Remove selected ones from hash set and candidates list
        for r in sampled_none:
            seen_hashes.add(r["hash"])
        print(f"  Sampled {len(sampled_none)} NONE rows from HF.")
    
    # Now distribute the remaining needed count among other classes.
    # We sort all labels by their count in local (ascending) to boost the rarest ones.
    remaining_needed = needed_rows - len(sampled_hf_rows)
    all_hf_labels = [l for l in hf_by_label.keys() if l != "NONE"]
    
    # Print target counts per label
    print(f"  Distributing remaining {remaining_needed} rows among {len(all_hf_labels)} categories...")
    
    # We will loop and add 1 row per label from HF candidates (if available and not already added)
    # until we reach the target number.
    while remaining_needed > 0:
        added_in_round = 0
        # Sort labels by current representation (local + sampled HF) to keep it balanced
        current_counts = Counter(local_labels)
        for r in sampled_hf_rows:
            current_counts[r["label"]] += 1
            
        sorted_labels = sorted(all_hf_labels, key=lambda l: current_counts[l])
        
        for lbl in sorted_labels:
            if remaining_needed <= 0:
                break
            candidates = hf_by_label.get(lbl, [])
            # Filter candidates to ensure hash not in seen_hashes
            valid_candidates = [c for c in candidates if c["hash"] not in seen_hashes]
            if valid_candidates:
                selected = random.choice(valid_candidates)
                sampled_hf_rows.append(selected)
                seen_hashes.add(selected["hash"])
                remaining_needed -= 1
                added_in_round += 1
                
        if added_in_round == 0:
            # No more valid candidates across any label
            break
            
    print(f"  Sampled {len(sampled_hf_rows)} total rows from HF.")
    
    # Step 5: Merge and shuffle final dataset
    print(f"\n[5/6] Merging and shuffling...")
    final_rows = []
    
    # Add local rows
    for r in deduped_local:
        final_rows.append(reformat_to_instruction_output(r))
        
    # Add HF rows (already in instruction/output format)
    for r in sampled_hf_rows:
        final_rows.append({
            "instruction": r["instruction"],
            "output": r["output"]
        })
        
    random.shuffle(final_rows)
    
    # Step 6: Write and validate
    print(f"\n[6/6] Writing output to {OUTPUT_FILE}...")
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        for r in final_rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
            
    print(f"\n{'=' * 60}")
    print(f"FINAL DATASET SUMMARY")
    print(f"{'=' * 60}")
    print(f"Total rows: {len(final_rows)}")
    print(f"Output file: {OUTPUT_FILE}")
    
    # Label distribution
    labels_counter = Counter()
    for r in final_rows:
        label = extract_answer(r["output"])
        if label:
            labels_counter[label] += 1
            
    print(f"\nLabel distribution ({len(labels_counter)} unique labels):")
    for label, count in sorted(labels_counter.items(), key=lambda x: -x[1]):
        print(f"  {label}: {count}")
        
    # Check checks
    all_have_instruction = all("instruction" in r for r in final_rows)
    all_have_output = all("output" in r for r in final_rows)
    all_have_think = all("<think>" in r.get("output", "") for r in final_rows)
    all_have_answer = all("<answer>" in r.get("output", "") for r in final_rows)
    
    print(f"\nValidation checks:")
    print(f"  All have 'instruction' key: {all_have_instruction}")
    print(f"  All have 'output' key: {all_have_output}")
    print(f"  All have <think> tag: {all_have_think}")
    print(f"  All have <answer> tag: {all_have_answer}")

if __name__ == "__main__":
    main()
