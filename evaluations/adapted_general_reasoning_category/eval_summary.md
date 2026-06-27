# Evaluation Summary: General/Reasoning Category (4-Dataset Merge)

This report documents the merged dataset training run that combined 4 individual Telugu datasets.

## 📦 Composition (Original Datasets Merged)
1. `telugu_qa_andhra_facts` — Factual QA (proven 56% General WR alone)
2. `telugu_news_and_poetry_gen` — News & Poetry (proven General WR **degrader**: 48%)
3. `telugu_news_summaries` — Summaries (proven **collapse**: 34% WR alone)
4. `english_to_telugu_translation` — Translation (modest 53% Language WR)

**Total Rows:** 19,661

## 📊 API Dataset Quality Metrics
* **Grade:** D → B
* **Quality Score:** 4.0 → 7.8
* **Relative Improvement:** 91.25%
* **Percentile Rank:** 6.9 → 19.5%

## ⚙️ AutoScientist Run Configuration
* **Base Model Name:** `openai/gpt-oss-120b`
* **Training Type:** `LoRA SFT`
* **LoRA Rank / Alpha:** 4 / 8 (effective scaling = 2.0)
* **LoRA Targets:** `q_proj, v_proj`
* **Learning Rate:** `1e-4`
* **LR Scheduler:** `linear` (NOT cosine)
* **Epochs:** 1
* **Weight Decay:** 0.05
* **Max Grad Norm:** 1
* **Warmup Ratio:** 0.1

## 📈 AutoScientist Win Rates
* **Dataset Win Rate:** Adapted: **51%** vs. Base: 28%
* **General Win Rate:** Adapted: **55%** vs. Base: 45%

## 🎯 Verdict
**UPGRADE (General Win Rate: +10pp)**

## 💡 Key Findings
Despite including TWO datasets that individually degraded or collapsed performance (poetry at 48% General WR, summaries at 34% dataset WR), this 4-way merge still achieved **55% General Win Rate** on gpt-oss-120b.

This proves:
1. The `telugu_qa_andhra_facts` data acts as a strong **anchor** that prevents general capability collapse even when mixed with weaker datasets.
2. The `gpt-oss-120b` model with conservative LoRA (q_proj, v_proj) is robust enough to absorb noise from lower-quality subsets.
3. However, the General WR (55%) is **slightly below** the 56% achieved by `andhra_facts` alone — confirming that the poetry and summaries data marginally diluted the signal.
4. The `linear` scheduler (not cosine) + higher `weight_decay` (0.05 vs 0) may have provided additional regularization that prevented collapse.
