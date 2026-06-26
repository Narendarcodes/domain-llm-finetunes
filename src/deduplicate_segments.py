import json
from pathlib import Path

def deduplicate_file(file_path):
    print(f"Deduplicating {file_path.name}...")
    unique_rows = []
    seen_prompts = set()
    duplicates_removed = 0
    
    with open(file_path, 'r', encoding='utf-8') as f:
        for line in f:
            if not line.strip():
                continue
            try:
                data = json.loads(line)
            except Exception:
                continue
            
            inst = data.get('instruction', '').strip()
            inp = data.get('input', '').strip()
            
            prompt_key = (inst, inp)
            if prompt_key in seen_prompts:
                duplicates_removed += 1
            else:
                seen_prompts.add(prompt_key)
                unique_rows.append(data)
                
    if duplicates_removed > 0:
        # Overwrite with deduplicated rows
        with open(file_path, 'w', encoding='utf-8') as f:
            for row in unique_rows:
                f.write(json.dumps(row, ensure_ascii=False) + '\n')
        print(f"  [SUCCESS] Removed {duplicates_removed} duplicates.")
    else:
        print("  No duplicates found.")

def main():
    segments_dir = Path(r"c:\Users\golla\Documents\Projects\adaptionlab hackathon\segments")
    for file_path in sorted(segments_dir.glob("*.jsonl")):
        if "english" in file_path.name:
            continue
        deduplicate_file(file_path)

if __name__ == "__main__":
    main()
