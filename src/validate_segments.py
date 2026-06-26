import os
import sys
import json
import re
from pathlib import Path

# Telugu Unicode range: \u0C00 to \u0C7F
TELUGU_RE = re.compile(r'[\u0c00-\u0c7f]')

def check_purity(text):
    if not text:
        return 1.0
    # Strip spaces, numbers and standard ASCII punctuation to isolate characters
    cleaned = re.sub(r'[\s\d\!\@\#\$\%\^\&\*\(\)\_\+\-\=\[\]\{\}\;\:\'\"\,\.\<\>\/\?\|\\`~\xa0]+', '', text)
    if not cleaned:
        return 1.0
    telugu_chars = len(TELUGU_RE.findall(cleaned))
    return telugu_chars / len(cleaned)

def validate_file(file_path):
    print(f"\nValidating {file_path.name}...")
    total_rows = 0
    malformed_rows = 0
    missing_keys = 0
    empty_fields = 0
    low_purity_rows = 0
    
    total_inst_len = 0
    total_input_len = 0
    total_out_len = 0
    
    unique_prompts = set()
    duplicates = 0
    
    with open(file_path, 'r', encoding='utf-8') as f:
        for idx, line in enumerate(f, 1):
            total_rows += 1
            try:
                data = json.loads(line)
            except Exception as e:
                malformed_rows += 1
                if malformed_rows <= 3:
                    print(f"  [ERROR] Malformed JSON on line {idx}: {e}")
                continue
                
            # Check keys
            keys = ['instruction', 'input', 'output']
            has_keys = True
            for k in keys:
                if k not in data:
                    missing_keys += 1
                    has_keys = False
                    if missing_keys <= 3:
                        print(f"  [ERROR] Missing key '{k}' on line {idx}")
                    break
            
            if not has_keys:
                continue
                
            # Check empty fields
            inst = data.get('instruction', '').strip()
            inp = data.get('input', '').strip()
            out = data.get('output', '').strip()
            
            if not inst or not out:
                empty_fields += 1
                if empty_fields <= 3:
                    print(f"  [WARNING] Empty instruction or output on line {idx}")
            
            # Check duplicate prompt
            prompt_key = (inst, inp)
            if prompt_key in unique_prompts:
                duplicates += 1
            else:
                unique_prompts.add(prompt_key)
                
            # Accumulate lengths
            total_inst_len += len(inst.split())
            total_input_len += len(inp.split())
            total_out_len += len(out.split())
            
            # Purity check on combined text
            full_text = inst + " " + inp + " " + out
            purity = check_purity(full_text)
            if purity < 0.6:  # Less than 60% Telugu characters (excluding symbols/digits)
                low_purity_rows += 1
                if low_purity_rows <= 3:
                    print(f"  [WARNING] Low Telugu purity ({purity:.1%}) on line {idx}: {inst[:50]}...")

    print(f"  Total Rows: {total_rows}")
    print(f"  Malformed Rows: {malformed_rows}")
    print(f"  Missing Keys: {missing_keys}")
    print(f"  Empty Fields: {empty_fields}")
    print(f"  Duplicate Prompts: {duplicates}")
    print(f"  Low Purity Rows (<60% Telugu): {low_purity_rows}")
    if total_rows > 0:
        print(f"  Avg Word Count -> Inst: {total_inst_len/total_rows:.1f} | Input: {total_input_len/total_rows:.1f} | Output: {total_out_len/total_rows:.1f}")

def main():
    sys.stdout.reconfigure(encoding='utf-8')
    segments_dir = Path(r"c:\Users\golla\Documents\Projects\adaptionlab hackathon\segments")
    for file_path in sorted(segments_dir.glob("*.jsonl")):
        # Skip pilot and english source
        if "pilot" in file_path.name or "english" in file_path.name:
            continue
        validate_file(file_path)

if __name__ == "__main__":
    main()
