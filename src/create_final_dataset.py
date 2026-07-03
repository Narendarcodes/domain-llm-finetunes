import json
import random
from pathlib import Path

def create_balanced_dataset(target_rows=8500, seed=42):
    random.seed(seed)
    workspace_dir = Path(r"c:\Users\golla\Documents\Projects\adaptionlab hackathon")
    adapted_dir = workspace_dir / "data" / "telugu"
    
    files = sorted(adapted_dir.glob("*.jsonl"))
    # Filter out output files
    files = [f for f in files if not f.name.startswith("final_")]
    
    if not files:
        print("[ERROR] No adapted files found in adapted datasets/.")
        return
        
    print(f"Found {len(files)} adapted source files.")
    
    # Load all rows from each file
    all_data_by_file = {}
    for file_path in files:
        rows = []
        with open(file_path, 'r', encoding='utf-8') as f:
            for line in f:
                if line.strip():
                    try:
                        row = json.loads(line)
                        # Extract enhanced prompt and completion
                        prompt = row.get('enhanced_prompt', row.get('Enhanced prompt', row.get('prompt', row.get('instruction', '')))).strip()
                        completion = row.get('enhanced_completion', row.get('Enhanced completion', row.get('completion', row.get('output', '')))).strip()
                        
                        if not prompt or not completion:
                            continue
                            
                        # Standardize columns to clean format
                        clean_row = {
                            'prompt': prompt,
                            'completion': completion
                        }
                        
                        # Retain metadata for debugging
                        for k in ['source', 'task', 'language', 'capability_bucket']:
                            if k in row:
                                clean_row[k] = row[k]
                                
                        rows.append(clean_row)
                    except Exception:
                        continue
        all_data_by_file[file_path.name] = rows
        print(f"  - {file_path.name}: Loaded {len(rows)} valid rows")
        
    # Standardize sample sizes to hit exactly target_rows
    # Since we want a balanced representation, we try to take equal samples from each
    num_files = len(files)
    sample_size_per_file = target_rows // num_files
    remainder = target_rows % num_files
    
    print(f"\nTargeting {target_rows} total rows (~{sample_size_per_file} rows per dataset).")
    
    final_rows = []
    
    # Simple deduplication within the final pool
    seen_prompts = set()
    
    # Sample from each file
    for idx, (file_name, rows) in enumerate(all_data_by_file.items()):
        # Shuffle rows before sampling to ensure diversity
        random.shuffle(rows)
        
        needed = sample_size_per_file
        if idx < remainder:
            needed += 1
            
        sampled = []
        for r in rows:
            p_key = r['prompt'].strip()
            if p_key not in seen_prompts:
                seen_prompts.add(p_key)
                sampled.append(r)
                if len(sampled) == needed:
                    break
                    
        print(f"  - {file_name}: Sampled {len(sampled)} rows (requested {needed})")
        final_rows.extend(sampled)
        
    # Shuffle final combined list to mix tasks
    random.shuffle(final_rows)
    
    output_file = adapted_dir / f"final_curated_{target_rows}.jsonl"
    with open(output_file, 'w', encoding='utf-8') as f_out:
        for row in final_rows:
            f_out.write(json.dumps(row, ensure_ascii=False) + "\n")
            
    print("\n==================================================")
    print(f"[SUCCESS] Final curated dataset created: {output_file.name}")
    print(f"Total rows: {len(final_rows)}")
    print("==================================================")
    print("You can now upload this file to the platform to train your final model!")

if __name__ == "__main__":
    create_balanced_dataset()
