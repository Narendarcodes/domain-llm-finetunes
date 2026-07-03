import json, sys, os
sys.stdout.reconfigure(encoding='utf-8')

d = r"data\telugu"
files = [
    "telugu_qa_andhra_facts.jsonl",
    "telugu_qa_news_gen.jsonl",
    "telugu_ai_instructions.jsonl",
    "telugu_instruction_pairs.jsonl",
    "english_to_telugu_translation.jsonl",
    "telugu_news_summaries.jsonl",
    "telugu_news_and_poetry_gen.jsonl"
]

for fn in files:
    buckets = set()
    tasks = set()
    total = 0
    avg_prompt_len = 0
    avg_completion_len = 0
    
    with open(os.path.join(d, fn), "r", encoding="utf-8") as f:
        for line in f:
            if not line.strip():
                continue
            r = json.loads(line)
            buckets.add(r.get("capability_bucket", "?"))
            tasks.add(r.get("task", "?"))
            avg_prompt_len += len(r.get("enhanced_prompt", ""))
            avg_completion_len += len(r.get("enhanced_completion", ""))
            total += 1
    
    avg_prompt_len = avg_prompt_len // max(total, 1)
    avg_completion_len = avg_completion_len // max(total, 1)
    
    print(f"=== {fn} ({total} rows) ===")
    print(f"  Capability Buckets: {sorted(buckets)}")
    print(f"  Tasks: {sorted(tasks)}")
    print(f"  Avg Enhanced Prompt Length: {avg_prompt_len} chars")
    print(f"  Avg Enhanced Completion Length: {avg_completion_len} chars")
    print()
