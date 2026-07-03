import json
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')

OUTPUT_FILE = r"data\telugu\high_quality_curated_v2.jsonl"

SPELLING_REPLACEMENTS = [
    "అద్యక్షుడు", "అద్యక్షుని", "పూర్తిస్టాయి", "పరిథి", "ఊరాట", 
    "చేసుతున్నా", "కల్గుతంద", "రాష్ట్రపాల్"
]

def verify():
    print(f"Verifying {OUTPUT_FILE}...")
    if not os.path.exists(OUTPUT_FILE):
        print(f"[FAIL] File not found: {OUTPUT_FILE}")
        return
        
    error_counts = {word: 0 for word in SPELLING_REPLACEMENTS}
    total_rows = 0
    
    with open(OUTPUT_FILE, "r", encoding="utf-8") as f:
        for line in f:
            if not line.strip():
                continue
            total_rows += 1
            row = json.loads(line)
            
            # Check all text values in the JSON row for any of our bad spelling words
            def check_val(val):
                if isinstance(val, str):
                    for word in SPELLING_REPLACEMENTS:
                        if word in val:
                            error_counts[word] += 1
                elif isinstance(val, dict):
                    for k, v in val.items():
                        check_val(v)
                elif isinstance(val, list):
                    for item in val:
                        check_val(item)
                        
            check_val(row)
            
    print(f"Total rows scanned: {total_rows}")
    has_errors = False
    for word, count in error_counts.items():
        if count > 0:
            print(f"  [FAIL] Found {count} occurrences of incorrect word '{word}'!")
            has_errors = True
        else:
            print(f"  [PASS] No occurrences of '{word}' found.")
            
    if not has_errors:
        print("[SUCCESS] All targeted spelling errors have been successfully corrected and eliminated!")
    else:
        print("[FAIL] Some spelling errors are still present.")

if __name__ == "__main__":
    verify()
