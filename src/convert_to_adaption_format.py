"""
Convert datasets to Adaption-platform-compatible format.
The platform expects: original_prompt and original_completion columns
(when mapping Prompt → Original prompt, Completion → Original completion)
"""
import json, sys
sys.stdout.reconfigure(encoding='utf-8')

def convert_file(input_path, output_path, dataset_name):
    rows = []
    with open(input_path, 'r', encoding='utf-8') as f:
        for line in f:
            if line.strip():
                r = json.loads(line)
                # Convert instruction/output → original_prompt/original_completion
                converted = {
                    "original_prompt": r.get("instruction", ""),
                    "original_completion": r.get("output", "")
                }
                rows.append(converted)
    
    with open(output_path, 'w', encoding='utf-8') as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + '\n')
    
    print(f"[{dataset_name}] Converted {len(rows)} rows → {output_path}")
    
    # Validate
    with open(output_path, 'r', encoding='utf-8') as f:
        check = [json.loads(l) for l in f if l.strip()]
    
    assert len(check) == len(rows), "Row count mismatch!"
    assert all('original_prompt' in r for r in check), "Missing original_prompt!"
    assert all('original_completion' in r for r in check), "Missing original_completion!"
    
    # Check no empty fields
    empty_prompts = sum(1 for r in check if not r['original_prompt'].strip())
    empty_completions = sum(1 for r in check if not r['original_completion'].strip())
    print(f"  Empty prompts: {empty_prompts}, Empty completions: {empty_completions}")
    
    # File size
    import os
    size_mb = os.path.getsize(output_path) / (1024 * 1024)
    print(f"  File size: {size_mb:.2f} MB")
    
    return len(rows)

print("=" * 60)
print("CONVERTING TO ADAPTION PLATFORM FORMAT")
print("=" * 60)

# Legal
legal_count = convert_file(
    "data/legal/legal_competition_dataset.jsonl",
    "data/legal/legal_adaption_ready_v2.jsonl",
    "Legal"
)

print()

# Marketing
marketing_count = convert_file(
    "data/marketing/marketing_competition_dataset.jsonl",
    "data/marketing/marketing_adaption_ready.jsonl",
    "Marketing"
)

print(f"\n{'='*60}")
print("READY FOR UPLOAD")
print(f"{'='*60}")
print(f"Legal:     legal_adaption_ready_v2.jsonl     ({legal_count} rows)")
print(f"Marketing: marketing_adaption_ready.jsonl    ({marketing_count} rows)")
print(f"\nColumn mapping on platform:")
print(f"  Prompt → 'original_prompt'")
print(f"  Completion → 'original_completion'")
print(f"\nTraining recommendations:")
print(f"  Legal:     No Blueprint (matches successful 53% run)")
print(f"  Marketing: No Blueprint initially (test first)")
print(f"  Both:      Map to 'Original prompt' / 'Original completion' to bypass re-adaptation")
