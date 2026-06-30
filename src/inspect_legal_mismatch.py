import json

INPUT_FILE = "data/legal/legal_adaption_ready.jsonl"
FLAG_ANSWERS = {"yes", "no", "contradiction", "entailment"}

def get_field(row, keys):
    for k in keys:
        if k in row and row[k]:
            return row[k]
    return ""

rows = []
with open(INPUT_FILE, "r", encoding="utf-8") as f:
    for line in f:
        line = line.strip()
        if line:
            rows.append(json.loads(line))

flagged = []
for row in rows:
    instruction = get_field(row, ["instruction", "prompt", "prompt_text"])
    output = get_field(row, ["output", "completion"])
    # crude answer extraction
    import re
    m = re.search(r"<answer>\s*(.*?)\s*</answer>", str(output), re.IGNORECASE | re.DOTALL)
    ans = (m.group(1) if m else str(output)).strip().lower()
    if ans in FLAG_ANSWERS:
        flagged.append({"instruction": instruction, "answer": ans})

print(f"Total flagged rows: {len(flagged)}\n")
print("=== First 8 flagged rows (instruction + answer) ===\n")
for r in flagged[:8]:
    print("INSTRUCTION:", r["instruction"][:300])
    print("ANSWER:", r["answer"])
    print("-" * 60)
