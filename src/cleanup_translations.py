import json
import os
from pathlib import Path

REPLACEMENTS = {
    "మంచి కంటి పరిచయం": "కళ్ళ సంపర్కం",
    "యాక్సిడెంటల్ డిలీట్": "యాదృచ్ఛిక తొలగింపు",
    "సంపన్న వినియోగదారు అనుభవాన్ని": "సమృద్ధమైన వినియోగదారు అనుభవాన్ని",
    "ప్రయాణ ప్రయాణాలు": "ప్రయాణ పత్రాలు",
    "ఆలోచనలు మరియు ఆలోచనలను": "ఆలోచనలు మరియు అభిప్రాయాలను",
    "వృద్ధిని నడిపించడానికి": "వృద్ధికి దోహదపడటానికి",
    "ప్రతికూల రేఖలు": "లంబ రేఖలు",
    "డౌన్టైమ్లో": "విశ్రాంతి సమయంలో",
    "సంభాషణలు.చరిత్ర": "conversations.history",
    "యూజర్.సందేశాలు.జాబితా": "users.messages.list",
    "ఎపిఐ": "ఏపీఐ"
}

def clean_file(file_path):
    print(f"Cleaning translations in {file_path.name}...")
    cleaned_rows = []
    changes_made = 0
    
    with open(file_path, 'r', encoding='utf-8') as f:
        for line in f:
            if not line.strip():
                continue
            try:
                data = json.loads(line)
            except Exception:
                continue
            
            # Apply replacements to string fields
            for key in ['instruction', 'input', 'output']:
                val = data.get(key, '')
                if isinstance(val, str):
                    for bad, good in REPLACEMENTS.items():
                        if bad in val:
                            data[key] = val.replace(bad, good)
                            changes_made += 1
            
            cleaned_rows.append(data)
            
    if changes_made > 0:
        with open(file_path, 'w', encoding='utf-8') as f:
            for row in cleaned_rows:
                f.write(json.dumps(row, ensure_ascii=False) + '\n')
        print(f"  [SUCCESS] Made {changes_made} replacement corrections.")
    else:
        print("  No issues found.")

def main():
    segments_dir = Path(r"c:\Users\golla\Documents\Projects\adaptionlab hackathon\segments")
    for file_path in sorted(segments_dir.glob("*.jsonl")):
        if "english" in file_path.name:
            continue
        clean_file(file_path)

if __name__ == "__main__":
    main()
