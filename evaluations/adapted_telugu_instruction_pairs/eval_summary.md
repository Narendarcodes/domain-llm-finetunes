# Evaluation Summary: Telugu Instruction Pairs

This report documents the dataset-level quality evals from the API alongside the AutoScientist fine-tuning results.

## 📊 API Dataset Quality Metrics
* **Grade:** C → B
* **Quality Score:** 6.0 → 8.1
* **Relative Improvement:** 35.0%
* **Percentile Rank:** 17.8%

## ⚙️ AutoScientist Run Configuration
* **Base Model Name:** `google/gemma-4-31B-it`
* **Training Type:** `LoRA SFT`
* **Hyperparameters:** `Rank: 16, Alpha: 32, LR: 1e-05, Scheduler: cosine`

## 📈 AutoScientist Win Rates
* **Dataset Win Rate:** Adapted: 54% vs. Base: 46%
* **Category Win Rate:** N/A

## 🎯 Verdict
**UPGRADE (General alignment)**

## 💡 Key Findings
Positive alignment dataset that safely upgrades SFT instruction-following without risk of representation collapse.
