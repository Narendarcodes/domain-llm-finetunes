import os
import json
import random
from pathlib import Path

def sample_segment(file_path, output_dir, sample_size=100, seed=42):
    random.seed(seed)
    print(f"Sampling {sample_size} rows from {file_path.name}...")
    
    rows = []
    with open(file_path, 'r', encoding='utf-8') as f:
        for idx, line in enumerate(f, 1):
            if not line.strip():
                continue
            try:
                data = json.loads(line)
                rows.append((idx, data))
            except Exception:
                continue
                
    if len(rows) <= sample_size:
        sampled = rows
    else:
        sampled = random.sample(rows, sample_size)
        # Sort by original line number to make it easier to read/trace
        sampled.sort(key=lambda x: x[0])
        
    output_file = output_dir / f"{file_path.stem}_sample.txt"
    with open(output_file, 'w', encoding='utf-8') as out_f:
        for sample_idx, (orig_line, data) in enumerate(sampled, 1):
            out_f.write(f"--- SAMPLE {sample_idx} (Line: {orig_line}) ---\n")
            out_f.write(f"Prompt: {data.get('instruction', '').strip()}\n")
            out_f.write(f"Input: {data.get('input', '').strip()}\n")
            out_f.write(f"Output: {data.get('output', '').strip()}\n")
            out_f.write("\n")
            
    print(f"  [SUCCESS] Wrote {len(sampled)} samples to {output_file.name}")

def main():
    workspace_dir = Path(r"c:\Users\golla\Documents\Projects\adaptionlab hackathon")
    segments_dir = workspace_dir / "segments"
    output_dir = workspace_dir / "segments_to_review"
    output_dir.mkdir(parents=True, exist_ok=True)
    
    # We want to sample from the main Telugu segments
    files_to_sample = [
        "segment_a_qa_part1.jsonl",
        "segment_a_qa_part2.jsonl",
        "segment_b_summarization.jsonl",
        "segment_c_instruction_part1.jsonl",
        "segment_c_instruction_part2.jsonl",
        "segment_d_translation.jsonl"
    ]
    
    for filename in files_to_sample:
        file_path = segments_dir / filename
        if file_path.exists():
            sample_segment(file_path, output_dir, sample_size=100)
        else:
            print(f"  [WARNING] File {filename} does not exist in segments/.")

if __name__ == "__main__":
    main()
