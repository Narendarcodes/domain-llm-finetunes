import json
import os
from pathlib import Path

# Common spelling and character replacements in Telugu text
SPELLING_REPLACEMENTS = {
    "అద్యక్షుడు": "అధ్యక్షుడు",
    "అద్యక్షుని": "అధ్యక్షుని",
    "పూర్తిస్టాయి": "పూర్తిస్థాయి",
    "పరిథి": "పరిధి",
    "ఊరాట": "ఊరట",
    "చేసుతున్నా": "చేస్తున్నా",
    "కల్గుతంద": "కలుగుతుంద",
    "ఈవీఎం ల": "ఈవీఎంల",
    "ఎదో ": "ఏదో ",
    " ఎదో": " ఏదో",
    "స్టాయి ": "స్థాయి ",
    "రాష్ట్రపాల్": "రాష్ట్రపతి"
}

def clean_spelling(file_path):
    print(f"Fixing spelling in {file_path.name}...")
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
            
            for key in ['instruction', 'input', 'output']:
                val = data.get(key, '')
                if isinstance(val, str):
                    for bad, good in SPELLING_REPLACEMENTS.items():
                        if bad in val:
                            data[key] = val.replace(bad, good)
                            changes_made += 1
            
            cleaned_rows.append(data)
            
    if changes_made > 0:
        with open(file_path, 'w', encoding='utf-8') as f:
            for row in cleaned_rows:
                f.write(json.dumps(row, ensure_ascii=False) + '\n')
        print(f"  [SUCCESS] Made {changes_made} spelling corrections.")
    else:
        print("  No spelling issues found.")

def main():
    segments_dir = Path(r"c:\Users\golla\Documents\Projects\adaptionlab hackathon\segments")
    for file_path in sorted(segments_dir.glob("*.jsonl")):
        if "english" in file_path.name:
            continue
        clean_spelling(file_path)

if __name__ == "__main__":
    main()
