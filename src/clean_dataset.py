"""
clean_dataset.py

Validates and formats the LLM-generated finance dataset against the
original FinQA gold answers before uploading to AdaptionLab.

Pipeline:
  1. Load source data (finance_curated.jsonl) and generated data
     (finance_curated_1000_complex.jsonl).
  2. Normalize the generated "output" field (flatten nested dicts to strings).
  3. Match each generated row back to its most likely source row using a
     NUMERIC FINGERPRINT (the set of numbers appearing in the context),
     not string similarity -- financial text is too repetitive for that
     to be reliable.
  4. Extract the gold answer from the source row and the model's final
     answer from the generated row, compare them with tolerant numeric
     parsing (handles $, %, commas, rounding).
  5. Split results into three buckets:
       - validated:  matched + answer agrees with gold      -> KEEP
       - review:     couldn't confidently match to a source -> MANUAL CHECK
       - rejected:   matched + answer disagrees with gold   -> DROP
  6. Write TWO output schemas for the validated rows so you're not
     blocked on confirming Adaption's exact expected format:
       - finance_validated_2key.jsonl  (instruction, output)
       - finance_validated_3key.jsonl  (instruction, input, output)

Adjust the SOURCE_KEY_* constants below if your actual source file uses
different field names than assumed.
"""

import json
import re
import sys
from pathlib import Path

# ---------------------------------------------------------------------------
# CONFIG - adjust these if your file uses different field/key names
# ---------------------------------------------------------------------------
SOURCE_FILE = "data/finance/finance_curated.jsonl"
GENERATED_FILE = "data/finance/finance_curated_1000_complex.jsonl"

# Source row field names (the FinQA-derived ground-truth file)
SOURCE_PROMPT_KEYS = ["original_prompt", "prompt_text", "instruction", "prompt"]
SOURCE_COMPLETION_KEYS = ["original_completion", "completion", "output"]

# Generated row field names (DeepSeek/NVIDIA output)
GEN_INSTRUCTION_KEYS = ["instruction"]
GEN_INPUT_KEYS = ["input"]
GEN_OUTPUT_KEYS = ["output"]

# Matching / tolerance thresholds -- tune if too strict/loose
MIN_NUMERIC_OVERLAP = 0.5   # fraction of generated-row numbers that must
                             # appear in a source row's numbers to call it a match
REL_TOLERANCE = 0.01        # 1% relative tolerance on final answer comparison
ABS_TOLERANCE = 0.01        # small absolute fallback tolerance

OUTPUT_2KEY = "data/finance/finance_validated_2key.jsonl"
OUTPUT_3KEY = "data/finance/finance_validated_3key.jsonl"
REVIEW_FILE = "data/finance/finance_needs_review.jsonl"
REJECTED_FILE = "data/finance/finance_rejected.jsonl"


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------
def load_jsonl(path):
    rows = []
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                rows.append(json.loads(line))
            except json.JSONDecodeError:
                continue
    return rows


def get_first(d, keys, default=""):
    for k in keys:
        if k in d and d[k]:
            return d[k]
    return default


NUMBER_RE = re.compile(r"-?\d[\d,]*\.?\d*")


def extract_numbers(text):
    """Return a set of normalized floats found in text (numbers >= 3 digits
    are more distinguishing, but we keep everything and let overlap scoring
    handle noise)."""
    if not isinstance(text, str):
        text = json.dumps(text)
    found = set()
    for match in NUMBER_RE.findall(text):
        cleaned = match.replace(",", "")
        try:
            val = float(cleaned)
            found.add(round(val, 2))
        except ValueError:
            continue
    return found


def normalize_output_field(output_field):
    """Flatten nested dict outputs (DeepSeek sometimes returned a dict
    instead of a string) into a single string."""
    if isinstance(output_field, str):
        return output_field
    if isinstance(output_field, dict):
        parts = []
        for k, v in output_field.items():
            parts.append(f"{k}: {v}" if not str(k).startswith("<") else str(v))
        return "\n".join(str(p) for p in parts)
    return str(output_field)


def extract_final_answer_text(output_str):
    """Pull the trailing numeric answer from the model's output.
    Looks after </reasoning_end> or <answer> tags if present, else takes
    the last number-like token in the text."""
    tag_match = re.search(r"(?:reasoning_end>|<answer>)\s*(.*)", output_str, re.IGNORECASE | re.DOTALL)
    tail = tag_match.group(1) if tag_match else output_str
    nums = NUMBER_RE.findall(tail)
    if nums:
        return tail, nums[-1]
    # fallback: search whole string
    nums = NUMBER_RE.findall(output_str)
    return output_str, (nums[-1] if nums else None)


SAFE_EXPR_RE = re.compile(r"^[\d\s\.\,\+\-\*\/\(\)%]+$")


def try_evaluate_formula(raw):
    """If the gold answer is a bare arithmetic expression (e.g.
    '(7,381 - 6,385) / 6,385') rather than a pre-computed number, safely
    evaluate it. Returns None if it doesn't look like a safe pure-arithmetic
    expression (no letters, no function calls, nothing but digits/operators)."""
    if raw is None:
        return None
    candidate = raw.strip().lstrip(":").strip()
    cleaned = candidate.replace(",", "").replace("%", "")
    if not SAFE_EXPR_RE.match(candidate):
        return None
    if not re.search(r"[\+\-\*\/]", cleaned):
        return None  # not actually a formula, just a bare number (handled elsewhere)
    try:
        # eval is safe here ONLY because SAFE_EXPR_RE already restricted the
        # charset to digits/./,/+-*/()% -- no names, no calls, no attributes.
        value = eval(cleaned, {"__builtins__": {}}, {})
        return float(value)
    except Exception:
        return None


def parse_number(raw, context=""):
    """Parse a number string, trying to detect percentage vs raw decimal
    based on surrounding context (a % sign nearby)."""
    if raw is None:
        return None
    cleaned = raw.replace(",", "").replace("$", "").strip()
    try:
        val = float(cleaned)
    except ValueError:
        return None
    if "%" in context:
        # if context has %, this number is already a percentage value (e.g. 11.7)
        return val
    return val


def numbers_match(gold, predicted):
    """Compare gold vs predicted, trying both raw and percentage-scaled
    interpretations since FinQA gold answers are often raw decimals
    (0.117) while generated answers are often percentages (11.7%)."""
    if gold is None or predicted is None:
        return False
    candidates = [predicted, predicted / 100, predicted * 100]
    for c in candidates:
        if abs(c - gold) <= max(REL_TOLERANCE * abs(gold), ABS_TOLERANCE):
            return True
    return False


# ---------------------------------------------------------------------------
# Main pipeline
# ---------------------------------------------------------------------------
def mine_source_rows_directly(source_rows, existing_count_hint=0):
    """
    Build additional training rows straight from the source FinQA-derived
    file, with zero LLM calls. Uses the row's own <think> reasoning trace,
    but replaces the <answer> content with the ALREADY-VERIFIED computed
    value (parsed or formula-evaluated) so we never reintroduce the
    'stops at an unresolved formula' failure mode.

    Only emits rows where a gold numeric value could be confirmed.
    """
    mined = []
    for row in source_rows:
        prompt = get_first(row, SOURCE_PROMPT_KEYS)
        completion = get_first(row, SOURCE_COMPLETION_KEYS)
        if not prompt or not completion:
            continue

        gold_match = re.search(r"<answer>\s*(.*?)\s*</answer>", str(completion), re.IGNORECASE | re.DOTALL)
        if not gold_match:
            continue
        gold_raw = gold_match.group(1)
        gold_val = parse_number(gold_raw, context=str(completion))
        if gold_val is None:
            gold_val = try_evaluate_formula(gold_raw)
        if gold_val is None:
            continue  # placeholder / prose explanation -- genuinely unusable, skip

        # Rebuild the completion with the RESOLVED numeric answer, keeping
        # the original reasoning trace intact.
        resolved_completion = re.sub(
            r"<answer>\s*.*?\s*</answer>",
            f"<answer>{gold_val}</answer>",
            str(completion),
            flags=re.IGNORECASE | re.DOTALL,
        )
        mined.append({"instruction": prompt, "input": "", "output": resolved_completion})

    print(f"\nMined {len(mined)} additional rows directly from source data (no LLM calls).")
    return mined


def main():
    if not Path(SOURCE_FILE).exists() or not Path(GENERATED_FILE).exists():
        print(f"[ERROR] Could not find {SOURCE_FILE} or {GENERATED_FILE} in the current directory.")
        sys.exit(1)

    source_rows = load_jsonl(SOURCE_FILE)
    generated_rows = load_jsonl(GENERATED_FILE)
    print(f"Loaded {len(source_rows)} source rows, {len(generated_rows)} generated rows.")

    # Pre-index source rows: numeric fingerprint + gold answer
    source_index = []
    for row in source_rows:
        prompt = get_first(row, SOURCE_PROMPT_KEYS)
        completion = get_first(row, SOURCE_COMPLETION_KEYS)
        gold_match = re.search(r"<answer>\s*(.*?)\s*</answer>", str(completion), re.IGNORECASE | re.DOTALL)
        gold_raw = gold_match.group(1) if gold_match else None
        gold_val = parse_number(gold_raw, context=str(completion)) if gold_raw else None
        if gold_val is None and gold_raw:
            # gold answer might be an unevaluated formula, e.g. "(7,381 - 6,385) / 6,385"
            gold_val = try_evaluate_formula(gold_raw)
        source_index.append({
            "numbers": extract_numbers(prompt),
            "gold_val": gold_val,
            "gold_raw": gold_raw,
        })

    validated, review, rejected = [], [], []

    for i, row in enumerate(generated_rows):
        instruction = get_first(row, GEN_INSTRUCTION_KEYS)
        gen_input = get_first(row, GEN_INPUT_KEYS)
        raw_output = get_first(row, GEN_OUTPUT_KEYS, default=None)
        if raw_output is None:
            rejected.append({"row": row, "reason": "missing output field"})
            continue

        output_str = normalize_output_field(raw_output)
        combined_context = f"{instruction} {gen_input}"
        gen_numbers = extract_numbers(combined_context)

        # --- find best matching source row by numeric overlap ---
        best_score, best_source = 0.0, None
        for src in source_index:
            if not gen_numbers or not src["numbers"]:
                continue
            overlap = len(gen_numbers & src["numbers"])
            score = overlap / max(1, len(gen_numbers))
            if score > best_score:
                best_score, best_source = score, src

        if best_source is None or best_score < MIN_NUMERIC_OVERLAP or best_source["gold_val"] is None:
            review.append({
                "row_index": i,
                "instruction": instruction,
                "input": gen_input,
                "output": output_str,
                "match_score": round(best_score, 2),
                "reason": "could not confidently match to a source row",
            })
            continue

        tail_text, predicted_raw = extract_final_answer_text(output_str)
        predicted_val = parse_number(predicted_raw, context=tail_text) if predicted_raw else None

        if predicted_val is not None and numbers_match(best_source["gold_val"], predicted_val):
            validated.append({
                "instruction": instruction,
                "input": gen_input,
                "output": output_str,
            })
        else:
            rejected.append({
                "row_index": i,
                "instruction": instruction,
                "output": output_str,
                "gold": best_source["gold_raw"],
                "predicted": predicted_raw,
                "reason": "final answer does not match gold within tolerance",
            })

    # --- write outputs ---
    with open(OUTPUT_3KEY, "w", encoding="utf-8") as f:
        for r in validated:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")

    with open(OUTPUT_2KEY, "w", encoding="utf-8") as f:
        for r in validated:
            merged_instruction = r["instruction"]
            if r.get("input"):
                merged_instruction = f"{r['instruction']}\n\nContext:\n{r['input']}"
            f.write(json.dumps({"instruction": merged_instruction, "output": r["output"]}, ensure_ascii=False) + "\n")

    with open(REVIEW_FILE, "w", encoding="utf-8") as f:
        for r in review:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")

    with open(REJECTED_FILE, "w", encoding="utf-8") as f:
        for r in rejected:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")

    print("\n=== VALIDATION REPORT ===")
    print(f"Total generated rows:      {len(generated_rows)}")
    print(f"Validated (kept):          {len(validated)}  -> {OUTPUT_2KEY} / {OUTPUT_3KEY}")
    print(f"Needs manual review:       {len(review)}  -> {REVIEW_FILE}")
    print(f"Rejected (math mismatch):  {len(rejected)}  -> {REJECTED_FILE}")
    print("\nReview the REVIEW_FILE rows manually -- some may be valid rows the")
    print("matching heuristic simply couldn't confirm, not real hallucinations.")

    # --- Optional: pad row count using source data directly (no LLM cost) ---
    mined = mine_source_rows_directly(source_rows)
    seen_instructions = {r["instruction"] for r in validated}
    unique_mined = [r for r in mined if r["instruction"] not in seen_instructions]

    combined = validated + unique_mined
    COMBINED_FILE = "data/finance/finance_combined_padded.jsonl"
    with open(COMBINED_FILE, "w", encoding="utf-8") as f:
        for r in combined:
            merged_instruction = r["instruction"]
            if r.get("input"):
                merged_instruction = f"{r['instruction']}\n\nContext:\n{r['input']}"
            f.write(json.dumps({"instruction": merged_instruction, "output": r["output"]}, ensure_ascii=False) + "\n")

    print(f"\nCombined total (DeepSeek-validated + directly-mined, deduped): {len(combined)} rows")
    print(f"-> {COMBINED_FILE}")


if __name__ == "__main__":
    main()
