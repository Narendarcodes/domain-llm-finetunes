# Evaluation Summary: Telugu News Summaries

This report documents the dataset-level quality evals from the API alongside the AutoScientist fine-tuning results.

## 📊 API Dataset Quality Metrics
* **Grade:** E → B
* **Quality Score:** 2.0 → 8.6
* **Relative Improvement:** 330.0%
* **Percentile Rank:** 33.0%

## ⚙️ AutoScientist Run Configuration
* **Base Model Name:** `google/gemma-4-31B-it`
* **Training Type:** `Full SFT (No LoRA)`
* **Hyperparameters:** `LoRA: False, LR: 3e-06, Scheduler: linear`

## 📈 AutoScientist Win Rates
* **Dataset Win Rate:** Base: 67% vs. Adapted: 34%
* **Category Win Rate:** N/A

## 🎯 Verdict
**DEGRADE (SFT Model Collapse / Severe Overfitting)**

## 💡 Key Findings
Despite having the highest quality score lift (8.6), the trained model collapsed, performing far worse than the base model (34% win rate). Training a large 31B model via full-parameter SFT on a small sample (4,998 rows) caused catastrophic forgetting. For future runs, LoRA MUST be used instead of full SFT.
