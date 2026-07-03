import os
import json
import re
from pathlib import Path

# 1. Global replacements (bad spelling / literal translations)
GLOBAL_REPLACEMENTS = {
    "అంతర్నిర్మిత": "అంతర్గత",
    "చేసామని": "చేశామని",
    "క్లియర్": "స్పష్టం",
    "మెషిన్": "యంత్రం",
    "కస్టమర్ సర్వీస్": "గ్రాహక సేవ",
    "కాళీ చైయం": "ఖాళీ చేసేది",
    "తెల్సుకున్నారు": "తెలుసుకున్నారు",
    "తచ్చి": "తెచ్చి",
    "మెడిపెల్లి": "మేడిపల్లి",
    "పొలిసు": "పోలీసు",
    "పిర్యాదు": "ఫిర్యాదు",
    "కరోన": "కరోనా",
    "అయ్యాయి.ఇది": "అయ్యాయి. ఇది",
    "జననం.ప్రభుత్వ": "జననం. ప్రభుత్వ",
    "జిల్లా,మచిలీపట్నం": "జిల్లా, మచిలీపట్నం",
    "డివిజను,కొండపల్లి": "డివిజను, కొండపల్లి",
    "ఉన్నాయి.ఒక": "ఉన్నాయి. ఒక",
    "గడ్డి,దాన": "గడ్డి, దాన",
    "అయ్యాయి.తాను": "అయ్యాయి. తాను"
}

# 2. Specific translation corrections based on input key
TRANSLATION_SPECIFIC = {
    "There was once a girl who was made of junk.": "ఒకసారి చెత్తతో తయారైన అమ్మాయి ఉండేది.",
    "But why blame me?": "కానీ నన్ను ఎందుకు నిందిస్తారు?",
    "I am.": "నేను.",
    "Wings of fire": "వింగ్స్ ఆఫ్ ఫైర్",
    "Rs 19 lakh": "రూ. 19 లక్షలు",
    "But its very difficult.": "కానీ ఇది చాలా కష్టం.",
    "Husband killed his wife by hitting sharp weapon": "భర్త తన భార్యను పదునైన ఆయుధంతో కొట్టి చంపాడు.",
    "Team India defeated Australia in the ongoing Test series, even as the last Test match ended in a draw in Sydney on Monday": "సిడ్నీ టెస్ట్ మ్యాచ్ డ్రాగా ముగిసినప్పటికీ, ప్రస్తుత టెస్ట్ సిరీస్‌లో ఆస్ట్రేలియాపై టీమ్ ఇండియా విజయం సాధించింది."
}

def clean_text_spacing(text):
    """Adds a space after period or comma if followed immediately by a Telugu character."""
    if not isinstance(text, str):
        return text
    # Telugu Unicode range: \u0c00 to \u0c7f
    text = re.sub(r'(\.)([\u0c00-\u0c7f])', r'\1 \2', text)
    text = re.sub(r'(,)([\u0c00-\u0c7f])', r'\1 \2', text)
    return text

def apply_global_replacements(text):
    """Applies global word replacements."""
    if not isinstance(text, str):
        return text
    for bad, good in GLOBAL_REPLACEMENTS.items():
        if bad in text:
            text = text.replace(bad, good)
    return text

def process_file(file_path):
    print(f"Applying review improvements to {file_path.name}...")
    temp_file = file_path.with_suffix(".tmp")
    changes_count = 0
    
    with open(file_path, 'r', encoding='utf-8') as f_in, open(temp_file, 'w', encoding='utf-8') as f_out:
        for idx, line in enumerate(f_in, 1):
            if not line.strip():
                continue
            try:
                row = json.loads(line)
            except Exception:
                f_out.write(line)
                continue
                
            orig_row = json.dumps(row, ensure_ascii=False)
            
            # 1. Clean spacing after periods and commas in all string fields
            for key in ['instruction', 'input', 'output']:
                if key in row and isinstance(row[key], str):
                    row[key] = clean_text_spacing(row[key])
                    
            # 2. Apply global word/phrase replacements in all string fields
            for key in ['instruction', 'input', 'output']:
                if key in row and isinstance(row[key], str):
                    row[key] = apply_global_replacements(row[key])
                    
            # 3. Apply translation-specific corrections
            if "translation" in file_path.name:
                inp_val = row.get("input", "").strip()
                if inp_val in TRANSLATION_SPECIFIC:
                    row["output"] = TRANSLATION_SPECIFIC[inp_val]
                    
            new_row = json.dumps(row, ensure_ascii=False)
            if new_row != orig_row:
                changes_count += 1
                
            f_out.write(new_row + "\n")
            
    # Replace original file with modified one
    os.replace(temp_file, file_path)
    print(f"  [SUCCESS] Updated {changes_count} rows in {file_path.name}")
    return changes_count

def main():
    segments_dir = Path(r"c:\Users\golla\Documents\Projects\adaptionlab hackathon\segments")
    total_updates = 0
    for file_path in sorted(segments_dir.glob("*.jsonl")):
        if "english" in file_path.name:
            continue
        total_updates += process_file(file_path)
    print(f"\nDone! Made {total_updates} total updates across all working segment copies.")

if __name__ == "__main__":
    main()
