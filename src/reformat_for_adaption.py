import json
import os

def reformat_file(input_file, output_file):
    if not os.path.exists(input_file):
        print(f"Skipping {input_file} (Not found)")
        return
        
    print(f"Reformatting {input_file}...")
    reformatted_data = []
    
    with open(input_file, "r", encoding="utf-8") as f:
        for line in f:
            if not line.strip(): continue
            row = json.loads(line)
            
            # The Adaption Platform officially expects 'instruction', 'input', and 'output'
            # We rename original_prompt -> instruction, and original_completion -> output
            new_row = {
                "instruction": row.get("original_prompt", ""),
                "input": "", # Leave empty or extract from prompt if needed, but empty is fine for now
                "output": row.get("original_completion", "")
            }
            reformatted_data.append(new_row)
            
    with open(output_file, "w", encoding="utf-8") as out:
        for row in reformatted_data:
            out.write(json.dumps(row, ensure_ascii=False) + "\n")
            
    print(f"[SUCCESS] Saved {len(reformatted_data)} formatted rows to {output_file}")

def main():
    # Reformat Finance
    reformat_file("data/finance/finance_curated.jsonl", "data/finance/finance_adaption_ready.jsonl")
    # Reformat Legal
    reformat_file("data/legal/legal_curated.jsonl", "data/legal/legal_adaption_ready.jsonl")

if __name__ == "__main__":
    main()
