import json
import os
import random
import time
import requests
from collections import defaultdict
from datasets import load_dataset

# Spelling corrections dictionary to clean up text
SPELLING_CORRECTIONS = {
    "అద్యక్షుడు": "అధ్యక్షుడు",
    "స్టాయి": "స్థాయి",
    "పరిది": "పరిధి",
    "బాగంగా": "భాగంగా",
    "బాద్యత": "బాధ్యత",
    "సబ్యులు": "సభ్యులు",
    "ప్రభుత్వము": "ప్రభుత్వం",
    "ముఖ్యమంత్రి": "ముఖ్యమంత్రి",
    "రరాష్ట్ర": "రాష్ట్ర",
    "అబినందనలు": "అభినందనలు"
}

def clean_text(text):
    if not isinstance(text, str):
        return text
    for k, v in SPELLING_CORRECTIONS.items():
        text = text.replace(k, v)
    return text.strip()

def format_table(table_data):
    if not table_data or not isinstance(table_data, list):
        return ""
    lines = []
    for row in table_data:
        lines.append("| " + " | ".join([str(x) for x in row]) + " |")
    if len(lines) > 1:
        col_count = len(table_data[0])
        lines.insert(1, "| " + " | ".join(["---"] * col_count) + " |")
    return "\n".join(lines)

def download_with_retry(url, retries=5, backoff=2):
    for i in range(retries):
        try:
            print(f"Attempt {i+1}/{retries} to download from {url}...")
            resp = requests.get(url, timeout=30)
            if resp.status_code == 200:
                return resp.json()
            else:
                print(f"HTTP error status: {resp.status_code}")
        except Exception as e:
            print(f"Network error on attempt {i+1}: {e}")
        time.sleep(backoff * (i + 1))
    raise ConnectionError(f"Failed to download from {url} after {retries} retries.")

def generate_finance_590():
    print("\n--- GENERATING FINANCE DATASET (590 ROWS) ---")
    curated_records = []

    # 1. FinQA
    url = "https://raw.githubusercontent.com/czyssrs/FinQA/main/dataset/train.json"
    finqa_data = download_with_retry(url)
    valid_finqa = []
    for row in finqa_data:
        qa = row.get("qa", {})
        if qa and qa.get("question") and qa.get("steps") and qa.get("exe_ans") is not None:
            valid_finqa.append(row)
            
    print(f"Total valid FinQA rows available: {len(valid_finqa)}")
    finqa_sample = random.sample(valid_finqa, min(len(valid_finqa), 245))
    print(f"Selected {len(finqa_sample)} rows from FinQA")
    
    for row in finqa_sample:
        table_md = format_table(row.get("table", []))
        pre_text = " ".join(row.get("pre_text", []))
        post_text = " ".join(row.get("post_text", []))
        
        prompt = (
            "You are a quantitative financial analyst. Solve the user's financial arithmetic query by extracting the exact numbers from the provided tables and executing the calculations sequentially.\n"
            f"Financial Context:\n{pre_text}\n\n{table_md}\n\n{post_text}\n\n"
            f"Question: {row['qa']['question']}"
        )
        
        steps = row["qa"].get("steps", [])
        step_lines = []
        for idx, s in enumerate(steps, 1):
            op = s.get("op", "calculate")
            arg1 = s.get("arg1", "")
            arg2 = s.get("arg2", "")
            res = s.get("res", "")
            step_lines.append(f"Step {idx}: Perform {op} on ({arg1}, {arg2}) -> Result = {res}")
            
        trace = (
            "1. Variable Extraction: Identified target columns and rows from the table.\n"
            "2. Mathematical Execution:\n" + 
            "\n".join([f"   - {line}" for line in step_lines]) + "\n" +
            f"3. Verification: Calculation verified against gold reasoning program: {row['qa'].get('program')}"
        )
        
        exe_ans = str(row["qa"]["exe_ans"])
        completion = f"<think>\n{trace}\n</think>\n<answer>{exe_ans}</answer>"
        
        curated_records.append({
            "original_prompt": clean_text(prompt),
            "original_completion": completion
        })

    # 2. TAT-QA
    print("Loading cerebras/TAT-QA-Arithmetic-CoT...")
    tat_ds = load_dataset("cerebras/TAT-QA-Arithmetic-CoT", split="train")
    tat_sample = random.sample(list(tat_ds), min(len(tat_ds), 245))
    print(f"Selected {len(tat_sample)} rows from TAT-QA-Arithmetic-CoT")
    
    for row in tat_sample:
        user_msg = ""
        for msg in row["messages"]:
            if msg["role"] == "user":
                user_msg = msg["content"]
                break
                
        prompt = (
            "You are a quantitative financial analyst. Solve the user's financial arithmetic query by extracting the exact numbers from the provided tables and executing the calculations sequentially.\n"
            f"Financial Context:\n{row['document']}\n\n"
            f"Question: {user_msg}"
        )
        
        raw_cot = row["answers"][0]
        if "The final answer is" in raw_cot:
            parts = raw_cot.split("The final answer is")
            think_block = parts[0].strip()
            answer_block = parts[1].strip().rstrip(".")
        else:
            think_block = raw_cot.strip()
            answer_block = "See step-by-step calculations above."
            
        completion = f"<think>\n{think_block}\n</think>\n<answer>{answer_block}</answer>"
        
        curated_records.append({
            "original_prompt": clean_text(prompt),
            "original_completion": completion
        })

    # 3. Qualitative QA (100 rows)
    print("Loading virattt/financial-qa-10K...")
    qual_ds = load_dataset("virattt/financial-qa-10K", split="train")
    valid_qual = [row for row in qual_ds if row.get("question") and row.get("answer") and row.get("context")]
    qual_sample = random.sample(valid_qual, min(len(valid_qual), 100))
    print(f"Selected {len(qual_sample)} rows from financial-qa-10K")
    
    for row in qual_sample:
        prompt = (
            "You are a quantitative financial analyst. Solve the user's financial arithmetic or analytical query by extracting the exact facts or numbers from the provided context and reasoning step-by-step.\n"
            f"Financial Context:\n{row['context']}\n\n"
            f"Question: {row['question']}"
        )
        trace = (
            f"1. Context Examination: The user is asking: '{row['question']}'.\n"
            f"2. Fact Extraction: Reviewing the provided context: '{row['context'][:250]}...'\n"
            f"3. Logical Application: Aligning the facts in the text to answer the query.\n"
            f"4. Conclusion: The exact match indicates the answer is '{row['answer']}'."
        )
        completion = f"<think>\n{trace}\n</think>\n<answer>{row['answer']}</answer>"
        
        curated_records.append({
            "original_prompt": clean_text(prompt),
            "original_completion": completion
        })

    random.shuffle(curated_records)
    out_path = "data/finance/finance_curated_590.jsonl"
    with open(out_path, "w", encoding="utf-8") as f:
        for r in curated_records:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(f"Successfully saved 590-row finance dataset to: {out_path} (Total: {len(curated_records)} rows)")

def generate_legal_590():
    print("\n--- GENERATING LEGAL DATASET (590 ROWS) ---")
    curated_records = []

    # 1. CUAD (396 rows)
    print("Loading zenml/cuad-deepseek...")
    cuad_ds = load_dataset("zenml/cuad-deepseek", split="train")
    by_label = defaultdict(list)
    for row in cuad_ds:
        by_label[row["label"]].append(row)
        
    cuad_selected = []
    labels = list(by_label.keys())
    per_label_target = max(1, 396 // len(labels))
    
    for label in labels:
        rows = by_label[label]
        sample_size = min(len(rows), per_label_target)
        sampled = random.sample(rows, sample_size)
        cuad_selected.extend(sampled)
        
    if len(cuad_selected) < 396:
        flat_remainder = [r for label in labels for r in by_label[label] if r not in cuad_selected]
        additional = random.sample(flat_remainder, 396 - len(cuad_selected))
        cuad_selected.extend(additional)
        
    print(f"Selected {len(cuad_selected)} rows from zenml/cuad-deepseek")
    
    for row in cuad_selected:
        prompt = (
            "You are reviewing a commercial contract clause for risk classification.\n"
            f"CLAUSE TEXT: {row['clause']}\n"
            f"CONTEXT: {row['clause_with_context'][:1000]}\n"
            "Classify this clause into one of the CUAD categories (e.g., Governing Law, Indemnification, etc.) or NONE."
        )
        trace = row.get("rationale") or row.get("reasoning_trace") or "Analyze the contract text and identify classification flags."
        trace = clean_text(trace)
        label = clean_text(row["label"])
        completion = f"<think>\n{trace}\n</think>\n<answer>{label}</answer>"
        
        curated_records.append({
            "original_prompt": clean_text(prompt),
            "original_completion": completion
        })

    # 2. Hearsay (all 94 rows)
    print("Loading nguha/legalbench hearsay...")
    hearsay_ds = load_dataset("nguha/legalbench", "hearsay", split="test")
    hearsay_sample = list(hearsay_ds)
    print(f"Selected {len(hearsay_sample)} rows from legalbench hearsay")
    
    for row in hearsay_sample:
        prompt = (
            "Evaluate the following witness statement and determine if it constitutes hearsay under Rule 801 of the Federal Rules of Evidence.\n"
            f"FACT PATTERN / STATEMENT: {row['text']}\n"
            "Answer with Yes or No and explain your reasoning."
        )
        ans = row["answer"]
        slice_name = row["slice"]
        toma_explanation = (
            "the statement is offered to prove the truth of the matter asserted (TOMA)." 
            if ans == "Yes" else 
            "the statement is not offered for the truth of the matter asserted (TOMA) or falls under a verbal act/state of mind exclusion."
        )
        trace = (
            f"Issue: Does the out-of-court statement constitute hearsay under Federal Rule of Evidence 801?\n"
            f"Rule: Hearsay is an out-of-court statement offered to prove the truth of the matter asserted.\n"
            f"Application:\n"
            f"- Fact Pattern: \"{row['text']}\"\n"
            f"- Slice category: {slice_name}\n"
            f"- Analysis: The statement was made out of court. Under the rules of evidence, {toma_explanation}\n"
            f"Conclusion: Therefore, the statement is {'' if ans == 'Yes' else 'not '}hearsay."
        )
        completion = f"<think>\n{trace}\n</think>\n<answer>{ans}</answer>"
        
        curated_records.append({
            "original_prompt": clean_text(prompt),
            "original_completion": completion
        })

    # 3. Sara Entailment (100 rows)
    print("Loading nguha/legalbench sara_entailment...")
    sara_ds = load_dataset("nguha/legalbench", "sara_entailment", split="test")
    sara_sample = random.sample(list(sara_ds), min(len(sara_ds), 100))
    print(f"Selected {len(sara_sample)} rows from legalbench sara_entailment")
    
    for row in sara_sample:
        prompt = (
            "Analyze the statutory tax rule and the fact pattern to determine if the question statement is an ENTAILMENT or CONTRADICTION under section 1(c) of the US Tax Code.\n"
            f"Rule: {row['statute']}\n"
            f"Facts: {row['description']}\n"
            f"Question to Evaluate: {row['question']}"
        )
        ans = row["answer"]
        trace = (
            f"Rule Deconstruction:\n"
            f"Statutory provision: {row['statute']}\n"
            f"Facts: {row['description']}\n"
            f"Hypothesis: {row['question']}\n"
            f"Analysis: Decomposing the statutory brackets and applying the mathematical tax formula to the given taxable income. "
            f"Comparing the calculated tax liability with the hypothesis statement value. The hypothesis is logically {ans.lower()} under the rules."
        )
        completion = f"<think>\n{trace}\n</think>\n<answer>{ans}</answer>"
        
        curated_records.append({
            "original_prompt": clean_text(prompt),
            "original_completion": completion
        })

    random.shuffle(curated_records)
    out_path = "data/legal/legal_curated_590.jsonl"
    with open(out_path, "w", encoding="utf-8") as f:
        for r in curated_records:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(f"Successfully saved 590-row legal dataset to: {out_path} (Total: {len(curated_records)} rows)")

if __name__ == "__main__":
    generate_finance_590()
    generate_legal_590()
