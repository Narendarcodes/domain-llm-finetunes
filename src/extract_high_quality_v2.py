"""
High-Quality Dataset Extractor v2 for Adaption Labs Telugu Hackathon
====================================================================
Extracts only the highest-quality datapoints from all 7 adapted datasets,
applying strict quality filters, spelling/conjunct corrections, spacing cleanup,
and density balancing.

Quality Criteria:
1. Length thresholds for prompt and completion (dataset-specific)
2. >20% Telugu characters in completion (actual Telugu language check)
3. Substantial reasoning trace bonus
4. Global prompt-level deduplication
5. Linguistic spelling & grammar corrections
6. Punctuation spacing check (space after period/comma)
"""

import json
import sys
import os
import hashlib
import re
import random
from collections import defaultdict

sys.stdout.reconfigure(encoding='utf-8')

# ============================================================
# CONFIGURATION
# ============================================================

ADAPTED_DIR = r"data\telugu"
OUTPUT_FILE = os.path.join(ADAPTED_DIR, "high_quality_curated_v2.jsonl")

# 7 Adapted Source files with their target rows, thresholds, and info
SOURCES = {
    "telugu_qa_andhra_facts.jsonl": {
        "tier": 1,
        "max_rows": 999999,
        "min_completion_len": 50,
        "min_prompt_len": 100,
        "label": "QA (Andhra Facts)",
        "general_wr": "56% (Anchor)"
    },
    "telugu_qa_news_gen.jsonl": {
        "tier": 1,
        "max_rows": 999999,
        "min_completion_len": 200,
        "min_prompt_len": 150,
        "label": "QA (News Gen)",
        "general_wr": "61% News"
    },
    "telugu_ai_instructions.jsonl": {
        "tier": 2,
        "max_rows": 999999,
        "min_completion_len": 400,
        "min_prompt_len": 150,
        "label": "Instructions (AI)",
        "general_wr": "61% Dataset"
    },
    "telugu_instruction_pairs.jsonl": {
        "tier": 2,
        "max_rows": 999999,
        "min_completion_len": 400,
        "min_prompt_len": 150,
        "label": "Instructions (Pairs)",
        "general_wr": "54% Dataset"
    },
    "telugu_news_summaries.jsonl": {
        "tier": 2,
        "max_rows": 999999,
        "min_completion_len": 200,
        "min_prompt_len": 200,
        "label": "Summarization",
        "general_wr": "8.6 API Score"
    },
    "english_to_telugu_translation.jsonl": {
        "tier": 3,
        "max_rows": 999999,
        "min_completion_len": 100,
        "min_prompt_len": 80,
        "label": "Translation",
        "general_wr": "53% Language"
    },
    "telugu_news_and_poetry_gen.jsonl": {
        "tier": 3,
        "max_rows": 999999,
        "min_completion_len": 400,
        "min_prompt_len": 300,
        "label": "News & Poetry",
        "general_wr": "48% General"
    },
}

# ============================================================
# LINGUISTIC SPELLING & GRAMMAR REPLACEMENTS
# ============================================================

SPELLING_REPLACEMENTS = {
    "అద్యక్షుడు": "అధ్యక్షుడు",
    "అద్యక్షుని": "అధ్యక్షుని",
    "అద్యక్షుడుగ": "అధ్యక్షుడుగా",
    "పూర్తిస్టాయి": "పూర్తిస్థాయి",
    "స్టాయి": "స్థాయి",
    "పరిథి": "పరిధి",
    "పరిథిలొని": "పరిధిలోని",
    "ఊరాట": "ఊరట",
    "చేసుతున్నా": "చేస్తున్నా",
    "కల్గుతంద": "కలుగుతుంద",
    "ఈవీఎం ల": "ఈవీఎంల",
    "రాష్ట్రపాల్": "రాష్ట్రపతి",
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
    "చేస్తారన్నారు": "చేస్తారని",
    "చేరకుంద": "చేరింద",
    "చేరకున్నారు": "చేరారన్నారు",
    "యాక్సిడెంటల్ డిలీట్": "యాదృచ్ఛిక తొలగింపు",
    "మంచి కంటి పరిచయం": "కళ్ళ సంపర్కం",
    "కంటి పరిచయం": "కళ్ళ సంపర్కం",
    "కళ్ళ పరిచయం": "కళ్ళ సంపర్కం",
    "కంటి సంపర్కం": "కళ్ళ సంపర్కం",
}

# Clean spelling dictionary to make sure there are no typos or mixed-character issues
CLEAN_SPELLING = {}
for k, v in SPELLING_REPLACEMENTS.items():
    CLEAN_SPELLING[k.strip()] = v.strip()

def clean_text_spacing(text):
    """Adds a space after period or comma if followed immediately by a Telugu character."""
    if not isinstance(text, str):
        return text
    # Telugu Unicode range: \u0c00 to \u0c7f
    text = re.sub(r'(\.)([\u0c00-\u0c7f])', r'\1 \2', text)
    text = re.sub(r'(,)([\u0c00-\u0c7f])', r'\1 \2', text)
    return text

def apply_spelling_corrections(text):
    """Applies word and spelling replacements, then cleans spacing."""
    if not isinstance(text, str) or not text:
        return text
    
    # 1. Spacing corrections
    text = clean_text_spacing(text)
    
    # 2. Word replacements
    for bad, good in CLEAN_SPELLING.items():
        if bad in text:
            text = text.replace(bad, good)
            
    # Resolve any specific double replacements
    text = text.replace("పూర్తిస్థాయిస్థాయి", "పూర్తిస్థాయి")
    text = text.replace("పూర్తిస్థాయియి", "పూర్తిస్థాయి")
    text = text.replace("పరిధిలోనిలోని", "పరిధిలోని")
    
    return text

def telugu_char_ratio(text):
    """Calculate the ratio of Telugu Unicode characters to total characters."""
    if not text:
        return 0.0
    telugu_chars = len(re.findall(r'[\u0C00-\u0C7F]', text))
    total_chars = len(text.strip())
    if total_chars == 0:
        return 0.0
    return telugu_chars / total_chars

def has_reasoning_trace(row):
    """Check if the row has a non-empty reasoning trace."""
    trace = (row.get("reasoning_trace") or "").strip()
    return len(trace) > 50

def normalize_prompt(text):
    """Normalize prompt text for deduplication."""
    text = re.sub(r'\s+', ' ', text.strip().lower())
    text = re.sub(r'[^\w\s\u0C00-\u0C7F]', '', text)
    return text

def compute_quality_score(row, source_config):
    """
    Compute a composite quality score for a single row.
    Higher score = higher quality.
    """
    prompt = row.get("enhanced_prompt", "")
    completion = row.get("enhanced_completion", "")
    
    score = 0.0
    
    # 1. Completion length score (0-40 points)
    comp_len = len(completion)
    score += min(comp_len / 50, 40)
    
    # 2. Prompt length score (0-20 points)
    prompt_len = len(prompt)
    score += min(prompt_len / 50, 20)
    
    # 3. Reasoning trace bonus (0 or 15 points)
    if has_reasoning_trace(row):
        score += 15
    
    # 4. Telugu character density in completion (0-15 points)
    telugu_ratio = telugu_char_ratio(completion)
    score += telugu_ratio * 15
    
    # 5. Source tier bonus (Tier 1 gets +10, Tier 2 gets +5)
    tier = source_config.get("tier", 3)
    if tier == 1:
        score += 10
    elif tier == 2:
        score += 5
        
    return score

# ============================================================
# MAIN PIPELINE
# ============================================================

def main():
    print("=" * 70)
    print("  HIGH-QUALITY DATASET EXTRACTOR v2")
    print("  Curating clean and corrected rows from all 7 adapted Telugu datasets")
    print("=" * 70)
    
    all_selected = []
    seen_prompts = set()
    stats = defaultdict(lambda: {"total": 0, "passed_filters": 0, "selected": 0, "corrections": 0})
    
    for filename, config in SOURCES.items():
        filepath = os.path.join(ADAPTED_DIR, filename)
        max_rows = config["max_rows"]
        label = config["label"]
        
        if not os.path.exists(filepath):
            print(f"\n[ERROR] File not found: {filepath}")
            continue
            
        print(f"\n[SCANNING] {label} ({filename})")
        print(f"  Target: {max_rows} rows | Min Completion: {config['min_completion_len']} | Min Prompt: {config['min_prompt_len']}")
        
        candidates = []
        
        with open(filepath, "r", encoding="utf-8") as f:
            for line in f:
                if not line.strip():
                    continue
                    
                row = json.loads(line)
                stats[filename]["total"] += 1
                
                # Fetch fields
                prompt = row.get("enhanced_prompt", "").strip()
                completion = row.get("enhanced_completion", "").strip()
                
                # Filter 1: Basic length thresholds
                if len(completion) < config["min_completion_len"]:
                    continue
                if len(prompt) < config["min_prompt_len"]:
                    continue
                    
                # Filter 2: Telugu density (>20% Telugu characters in completion)
                if telugu_char_ratio(completion) < 0.20:
                    continue
                    
                # Filter 3: Empty fields check
                if not prompt or not completion:
                    continue
                    
                # Filter 4: Global prompt-level deduplication
                norm_prompt = normalize_prompt(prompt)
                prompt_hash = hashlib.md5(norm_prompt.encode('utf-8')).hexdigest()
                if prompt_hash in seen_prompts:
                    continue
                    
                # Apply Spelling Corrections & Punctuation Spacing to the prompt/completion/reasoning
                corrected_prompt = apply_spelling_corrections(prompt)
                corrected_completion = apply_spelling_corrections(completion)
                
                # Check if corrections made a difference
                if corrected_prompt != prompt or corrected_completion != completion:
                    stats[filename]["corrections"] += 1
                    
                row["enhanced_prompt"] = corrected_prompt
                row["enhanced_completion"] = corrected_completion
                
                # Also clean original prompt/completion fields if they exist
                if "prompt" in row:
                    row["prompt"] = apply_spelling_corrections(row["prompt"])
                if "completion" in row:
                    row["completion"] = apply_spelling_corrections(row["completion"])
                if "instruction" in row:
                    row["instruction"] = apply_spelling_corrections(row["instruction"])
                if "output" in row:
                    row["output"] = apply_spelling_corrections(row["output"])
                if "input" in row:
                    row["input"] = apply_spelling_corrections(row["input"])
                if "reasoning_trace" in row and isinstance(row["reasoning_trace"], str):
                    row["reasoning_trace"] = apply_spelling_corrections(row["reasoning_trace"])
                
                stats[filename]["passed_filters"] += 1
                
                # Compute composite quality score
                score = compute_quality_score(row, config)
                
                candidates.append({
                    "row": row,
                    "score": score,
                    "prompt_hash": prompt_hash,
                    "source_file": filename,
                    "source_label": label
                })
                
        # Sort by quality score descending and slice top N
        candidates.sort(key=lambda x: x["score"], reverse=True)
        selected = candidates[:max_rows]
        
        # Add to global deduplication set
        for item in selected:
            seen_prompts.add(item["prompt_hash"])
            
        stats[filename]["selected"] = len(selected)
        all_selected.extend(selected)
        
        print(f"  Total rows in source: {stats[filename]['total']}")
        print(f"  Passed quality filters: {stats[filename]['passed_filters']}")
        print(f"  Cleaned/spelling-corrected rows: {stats[filename]['corrections']}")
        print(f"  Selected (top by score): {len(selected)}")
        if selected:
            print(f"  Quality score range: {selected[-1]['score']:.1f} — {selected[0]['score']:.1f}")

    # ============================================================
    # WRITE THE MERGED FILE
    # ============================================================
    print("\n" + "=" * 70)
    print("  FINAL DATASET CURATION SUMMARY")
    print("=" * 70)
    
    # Shuffle the selected rows to mix tasks/domains randomly
    random.seed(42)
    random.shuffle(all_selected)
    
    # Write to final jsonl
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f_out:
        for item in all_selected:
            row = item["row"]
            # Add trace metadata
            row["_source_file"] = item["source_file"]
            row["_source_label"] = item["source_label"]
            row["_quality_score"] = round(item["score"], 2)
            f_out.write(json.dumps(row, ensure_ascii=False) + "\n")
            
    # Print composition stats
    source_counts = defaultdict(int)
    source_avg_scores = defaultdict(list)
    bucket_counts = defaultdict(int)
    
    for item in all_selected:
        source_counts[item["source_label"]] += 1
        source_avg_scores[item["source_label"]].append(item["score"])
        bucket_counts[item["row"].get("capability_bucket", "Unknown")] += 1
        
    print(f"Total rows in final curated dataset: {len(all_selected)}")
    print("\nBy Source:")
    for label, count in sorted(source_counts.items(), key=lambda x: -x[1]):
        avg = sum(source_avg_scores[label]) / len(source_avg_scores[label])
        print(f"  {label}: {count} rows (avg quality score: {avg:.1f})")
        
    print("\nBy Capability Bucket:")
    for bucket, count in sorted(bucket_counts.items(), key=lambda x: -x[1]):
        pct = count / len(all_selected) * 100
        print(f"  {bucket}: {count} rows ({pct:.1f}%)")
        
    print(f"\nSuccessfully wrote final curated dataset to: {OUTPUT_FILE}")
    print(f"File size: {os.path.getsize(OUTPUT_FILE) / 1024 / 1024:.2f} MB")
    print("=" * 70)

if __name__ == "__main__":
    main()
