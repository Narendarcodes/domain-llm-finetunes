"""
High-Quality Dataset Extractor for Adaption Labs Telugu Hackathon
=================================================================
Extracts only the highest-quality datapoints from all 7 adapted datasets,
applying strict quality filters and diversity balancing.

Quality Criteria:
1. Enhanced completion length >= threshold (dense, informative responses)
2. Enhanced prompt length >= threshold (well-formed, detailed prompts)
3. Has reasoning trace (shows step-by-step thinking)
4. No near-duplicate prompts (deduplication via normalized prompt hashing)
5. Telugu character density check (ensures actual Telugu content, not English)
6. Balanced representation across capability buckets

Output: A single JSONL file with the highest-quality rows from all sources.
"""

import json
import sys
import os
import hashlib
import re
from collections import defaultdict

sys.stdout.reconfigure(encoding='utf-8')

# ============================================================
# CONFIGURATION
# ============================================================

ADAPTED_DIR = r"data\telugu"
OUTPUT_FILE = r"data\telugu\high_quality_curated.jsonl"

# Source files with their quality tiers and sampling limits
# Tier 1: Proven positive General Win Rate or strong category WR
# Tier 2: Positive dataset WR, useful for diversity
# Tier 3: Modest/risky, include only the absolute best rows
SOURCES = {
    "telugu_qa_andhra_facts.jsonl": {
        "tier": 1,
        "max_rows": 800,       # All high-quality rows from our best General WR dataset
        "min_completion_len": 100,
        "min_prompt_len": 200,
        "label": "QA (Andhra Facts)",
        "general_wr": "56%"
    },
    "telugu_qa_news_gen.jsonl": {
        "tier": 1,
        "max_rows": 500,       # Best rows from 61% News WR dataset
        "min_completion_len": 400,  # Higher threshold - select only dense completions
        "min_prompt_len": 300,
        "label": "QA (News Gen)",
        "general_wr": "61% News"
    },
    "telugu_ai_instructions.jsonl": {
        "tier": 2,
        "max_rows": 300,       # Best instruction-following rows
        "min_completion_len": 1000,  # Only select the long, detailed completions
        "min_prompt_len": 200,
        "label": "Instructions (AI)",
        "general_wr": "61% Dataset"
    },
    "telugu_instruction_pairs.jsonl": {
        "tier": 2,
        "max_rows": 200,       # Complementary instruction diversity
        "min_completion_len": 1000,  # Only the most detailed responses
        "min_prompt_len": 300,
        "label": "Instructions (Pairs)",
        "general_wr": "54% Dataset"
    },
    "telugu_news_summaries.jsonl": {
        "tier": 2,
        "max_rows": 150,       # Small allocation - great quality (8.6 score) but collapsed when over-used
        "min_completion_len": 400,
        "min_prompt_len": 500,
        "label": "Summarization",
        "general_wr": "8.6 API Score"
    },
    "telugu_news_and_poetry_gen.jsonl": {
        "tier": 3,
        "max_rows": 50,        # Tiny allocation - only absolute best rows (degraded General WR)
        "min_completion_len": 500,  # Very strict - only the most detailed
        "min_prompt_len": 400,
        "label": "News & Poetry",
        "general_wr": "48% General (DEGRADED)"
    },
    "english_to_telugu_translation.jsonl": {
        "tier": 3,
        "max_rows": 0,         # EXCLUDE - Grade C, 6.7 score, very short completions (avg 87 chars)
        "min_completion_len": 200,
        "min_prompt_len": 100,
        "label": "Translation",
        "general_wr": "53% Language (MODEST)"
    },
}

# ============================================================
# QUALITY SCORING FUNCTIONS
# ============================================================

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
    return len(trace) > 50  # Must be substantial, not just a few words

def normalize_prompt(text):
    """Normalize prompt text for deduplication."""
    # Remove whitespace, punctuation, and convert to lowercase
    text = re.sub(r'\s+', ' ', text.strip().lower())
    text = re.sub(r'[^\w\s\u0C00-\u0C7F]', '', text)
    return text

def compute_quality_score(row, source_config):
    """
    Compute a composite quality score for a single row.
    Higher score = higher quality.
    
    Scoring factors:
    - Enhanced completion length (longer = more informative)
    - Enhanced prompt length (longer = more structured)
    - Has reasoning trace (+bonus)
    - Telugu character density (higher = more actual Telugu content)
    - Source tier (Tier 1 datasets get a boost)
    """
    prompt = row.get("enhanced_prompt", "")
    completion = row.get("enhanced_completion", "")
    
    score = 0.0
    
    # 1. Completion length score (0-40 points)
    # Longer, denser completions are more valuable
    comp_len = len(completion)
    score += min(comp_len / 50, 40)  # Cap at 40 points (2000+ chars)
    
    # 2. Prompt length score (0-20 points)
    prompt_len = len(prompt)
    score += min(prompt_len / 50, 20)  # Cap at 20 points (1000+ chars)
    
    # 3. Reasoning trace bonus (0 or 15 points)
    if has_reasoning_trace(row):
        score += 15
    
    # 4. Telugu character density in completion (0-15 points)
    telugu_ratio = telugu_char_ratio(completion)
    score += telugu_ratio * 15
    
    # 5. Source tier bonus
    tier = source_config.get("tier", 3)
    if tier == 1:
        score += 10
    elif tier == 2:
        score += 5
    
    return score

# ============================================================
# MAIN EXTRACTION PIPELINE
# ============================================================

def main():
    print("=" * 70)
    print("  HIGH-QUALITY DATASET EXTRACTOR")
    print("  Extracting the best rows from all 7 adapted Telugu datasets")
    print("=" * 70)
    
    all_selected = []
    seen_prompts = set()  # For global deduplication
    stats = defaultdict(lambda: {"total": 0, "passed_filters": 0, "selected": 0})
    
    for filename, config in SOURCES.items():
        filepath = os.path.join(ADAPTED_DIR, filename)
        max_rows = config["max_rows"]
        label = config["label"]
        
        if max_rows == 0:
            print(f"\n[SKIP] {label} ({filename}) — Excluded from final dataset")
            continue
        
        if not os.path.exists(filepath):
            print(f"\n[ERROR] File not found: {filepath}")
            continue
        
        print(f"\n[SCANNING] {label} ({filename})")
        print(f"  Target: {max_rows} rows | Min Completion: {config['min_completion_len']} chars | Min Prompt: {config['min_prompt_len']} chars")
        
        # Pass 1: Load all rows and compute quality scores
        candidates = []
        
        with open(filepath, "r", encoding="utf-8") as f:
            for line in f:
                if not line.strip():
                    continue
                    
                row = json.loads(line)
                stats[filename]["total"] += 1
                
                prompt = row.get("enhanced_prompt", "").strip()
                completion = row.get("enhanced_completion", "").strip()
                
                # Filter 1: Minimum length thresholds
                if len(completion) < config["min_completion_len"]:
                    continue
                if len(prompt) < config["min_prompt_len"]:
                    continue
                
                # Filter 2: Must have actual Telugu content (>20% Telugu chars in completion)
                if telugu_char_ratio(completion) < 0.20:
                    continue
                
                # Filter 3: Must have non-empty enhanced prompt and completion
                if not prompt or not completion:
                    continue
                
                # Filter 4: Global deduplication (no duplicate prompts across sources)
                norm_prompt = normalize_prompt(prompt)
                prompt_hash = hashlib.md5(norm_prompt.encode('utf-8')).hexdigest()
                if prompt_hash in seen_prompts:
                    continue
                
                stats[filename]["passed_filters"] += 1
                
                # Compute quality score
                quality_score = compute_quality_score(row, config)
                
                candidates.append({
                    "row": row,
                    "score": quality_score,
                    "prompt_hash": prompt_hash,
                    "source_file": filename,
                    "source_label": label
                })
        
        # Pass 2: Sort by quality score and take top N
        candidates.sort(key=lambda x: x["score"], reverse=True)
        selected = candidates[:max_rows]
        
        # Mark prompts as seen
        for item in selected:
            seen_prompts.add(item["prompt_hash"])
        
        stats[filename]["selected"] = len(selected)
        all_selected.extend(selected)
        
        print(f"  Total rows: {stats[filename]['total']}")
        print(f"  Passed filters: {stats[filename]['passed_filters']}")
        print(f"  Selected (top by quality score): {len(selected)}")
        if selected:
            print(f"  Quality score range: {selected[-1]['score']:.1f} — {selected[0]['score']:.1f}")
    
    # ============================================================
    # WRITE FINAL DATASET
    # ============================================================
    
    print("\n" + "=" * 70)
    print("  FINAL DATASET COMPOSITION")
    print("=" * 70)
    
    # Shuffle to mix sources
    import random
    random.seed(42)
    random.shuffle(all_selected)
    
    # Write output
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f_out:
        for item in all_selected:
            row = item["row"]
            # Add source metadata for traceability
            row["_source_file"] = item["source_file"]
            row["_source_label"] = item["source_label"]
            row["_quality_score"] = round(item["score"], 2)
            f_out.write(json.dumps(row, ensure_ascii=False) + "\n")
    
    # Print summary
    source_counts = defaultdict(int)
    source_avg_scores = defaultdict(list)
    bucket_counts = defaultdict(int)
    
    for item in all_selected:
        source_counts[item["source_label"]] += 1
        source_avg_scores[item["source_label"]].append(item["score"])
        bucket_counts[item["row"].get("capability_bucket", "Unknown")] += 1
    
    print(f"\nTotal rows in final dataset: {len(all_selected)}")
    print(f"\nBy Source:")
    for label, count in sorted(source_counts.items(), key=lambda x: -x[1]):
        avg = sum(source_avg_scores[label]) / len(source_avg_scores[label])
        print(f"  {label}: {count} rows (avg quality score: {avg:.1f})")
    
    print(f"\nBy Capability Bucket:")
    for bucket, count in sorted(bucket_counts.items(), key=lambda x: -x[1]):
        pct = count / len(all_selected) * 100
        print(f"  {bucket}: {count} rows ({pct:.1f}%)")
    
    print(f"\nOutput saved to: {OUTPUT_FILE}")
    print(f"File size: {os.path.getsize(OUTPUT_FILE) / 1024 / 1024:.2f} MB")
    print("=" * 70)
    print("Upload this file to the platform, adapt it, and train on gpt-oss-120b!")
    print("=" * 70)

if __name__ == "__main__":
    main()
