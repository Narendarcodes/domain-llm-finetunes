import os
import json
from pathlib import Path

# Common words or grammatical terms that should not be replaced as substrings globally
UNSAFE_GLOBAL_KEYS = {
    "మనదేశం", 
    "ఆశ్రయించింది", 
    "వొమ్ము", 
    "డిజే కథ"
}

def load_master_improvements(json_path):
    with open(json_path, 'r', encoding='utf-8') as f:
        return json.load(f)

def process_line(row, improvements):
    """Applies improvements to a row in the dataset."""
    updated = False
    
    # 1. Apply replacements to all text fields
    for key in ['instruction', 'input', 'output']:
        if key in row and isinstance(row[key], str):
            val = row[key]
            orig_val = val
            
            # A. Safe global substring replacements
            for bad, good in improvements.items():
                if bad in UNSAFE_GLOBAL_KEYS:
                    continue
                if bad in val:
                    val = val.replace(bad, good)
            
            # B. Safe exact value replacements for unsafe keys
            for bad, good in improvements.items():
                if bad in UNSAFE_GLOBAL_KEYS:
                    # Strip whitespace/quotes for comparison
                    if val.strip() == bad or val.strip() == f'"{bad}"' or val.strip() == f"'{bad}'":
                        val = val.replace(bad, good)
            
            if val != orig_val:
                row[key] = val
                updated = True
                
    return row, updated

def apply_improvements_to_files():
    workspace_dir = Path(r"c:\Users\golla\Documents\Projects\adaptionlab hackathon")
    improvements_path = workspace_dir / "config" / "master_improvements.json"
    segments_dir = workspace_dir / "segments"
    
    if not improvements_path.exists():
        print("[ERROR] master_improvements.json not found!")
        return
        
    improvements = load_master_improvements(improvements_path)
    print(f"Loaded {len(improvements)} improvements from master_improvements.json")
    
    total_rows_updated = 0
    for file_path in sorted(segments_dir.glob("*.jsonl")):
        if "english" in file_path.name:
            continue
            
        print(f"Applying master improvements to {file_path.name}...")
        temp_file = file_path.with_suffix(".tmp")
        file_updates = 0
        
        with open(file_path, 'r', encoding='utf-8') as f_in, open(temp_file, 'w', encoding='utf-8') as f_out:
            for line in f_in:
                if not line.strip():
                    continue
                try:
                    row = json.loads(line)
                except Exception:
                    f_out.write(line)
                    continue
                    
                updated_row, is_updated = process_line(row, improvements)
                if is_updated:
                    file_updates += 1
                    
                f_out.write(json.dumps(updated_row, ensure_ascii=False) + "\n")
                
        os.replace(temp_file, file_path)
        print(f"  [SUCCESS] Updated {file_updates} rows in {file_path.name}")
        total_rows_updated += file_updates
        
    print(f"\nDone! Made {total_rows_updated} additional master improvements across all segments.")

if __name__ == "__main__":
    apply_improvements_to_files()
