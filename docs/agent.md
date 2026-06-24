# Custom Agent Guidelines & Project Heuristics

This document outlines the rules, constraints, optimization patterns, and domain-specific heuristics discovered during this project. Any agent working on this workspace must follow these guidelines to maintain quality.

---

## 🧠 Optimization & Fine-Tuning Heuristics

### **1. Overfitting & Dataset Size Limits**
* **The Problem:** Fine-tuning on large, uncurated datasets (>20k rows, e.g. 54k) with high default learning rates ($10^{-4}$) leads to catastrophic forgetting on the General Benchmark (unseen tasks), dropping the win rate from 39% down to 19%.
* **The Solution:** Prioritize data **density and balance** over raw volume. Cap fine-tuning datasets to a high-density curated sample of **5,000–8,500 rows** (stratified across domains) to preserve general conversational capabilities while improving domain performance.

### **2. General Win Rate Feature (June 24 Update)**
* **Heuristic:** Evaluate models using the **General Win Rate** metric (which tests performance on unseen tasks in the domain).
* **Mitigation:** If a model scores poorly on the General Win Rate, augment the dataset with general instruction-following pairs rather than narrowly specializing.

### **3. Fixed Hyperparameters**
* The platform's AutoScientist training loop operates on fixed configurations:
  * **Algorithm:** LoRA (`q_proj, v_proj` target layers).
  * **Epochs:** `1` (not configurable by the user, making data quality the primary lever for performance).
  * **LoRA Rank:** `8`, **Alpha:** `8`.
  * **Optimizer/Scheduler:** `cosine`, **Warmup Ratio:** `0.1`, **Gradient Clipping:** `2.0`.

---

## 🇮🇳 Telugu spelling & Translation Guidelines

When cleaning, post-processing, or writing Telugu text, follow these specific linguistic guidelines to fix common machine-translation issues:

1. **Standardize English Transliterations:**
   * **Wrong:** Inconsistent spellings like `ట్యాంపరింగ్` (tyam-paring).
   * **Correct:** Use standard `టాంపరింగ్` (tam-paring).
2. **Correct Conjunct Spacing & Spellings:**
   * **Wrong:** `స్టాయి` (style/stage with typo).
   * **Correct:** `స్థాయి` (sthaayi).
   * **Wrong:** `పరిథిలొని`.
   * **Correct:** `పరిధిలోని` ('థ' to 'ధ', 'లొ' to 'లో').
   * **Wrong:** `అద్యక్షుడు`.
   * **Correct:** `అధ్యక్షుడు` (add 'హ' sound).
3. **Fix Negations & Verb Endings:**
   * Ensure negation forms like `చేరకుందన్నారు` are corrected to their positive intended meaning (e.g. `చేరిందన్నారు` - "said they reached") if context demands.
   * Fix truncated names in headlines (e.g., ensure surnames are not dropped).

---

## 🛠️ API & SDK Quick Start

Always load the API key from the local `.env` file using the `python-dotenv` package:

```python
import os
from dotenv import load_dotenv
from adaption import Adaption

load_dotenv()
api_key = os.getenv("ADAPTION_API_KEY")
client = Adaption(api_key=api_key)

# 1. Fetch all datasets
for dataset in client.datasets.list():
    print(f"ID: {dataset.dataset_id} | Name: {dataset.name} | Status: {dataset.status}")

# 2. Get quality score & grade
eval_res = client.datasets.get_evaluation("dataset-id-here")
if eval_res.quality:
    print(f"Grade: {eval_res.quality.grade_before} -> {eval_res.quality.grade_after}")
    print(f"Score: {eval_res.quality.score_before} -> {eval_res.quality.score_after}")

# 3. Get presigned download URL
download_url = client.datasets.download("dataset-id-here", fileFormat="jsonl")
```
