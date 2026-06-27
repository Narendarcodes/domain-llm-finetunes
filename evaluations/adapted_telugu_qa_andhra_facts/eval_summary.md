# Evaluation Summary: Telugu QA Andhra Facts

This report documents the dataset-level quality evals from the API alongside the AutoScientist fine-tuning results.

## 📊 API Dataset Quality Metrics
* **Grade:** D → B
* **Quality Score:** 5.0 → 8.3
* **Relative Improvement:** 66.0%
* **Percentile Rank:** 17.8%

## ⚙️ AutoScientist Run Configuration
* **Base Model Name:** `openai/gpt-oss-120b`
* **Training Type:** `LoRA SFT`
* **Hyperparameters:** `Rank: 8, Alpha: 8, LR: 0.0001, Scheduler: cosine`

## 📈 AutoScientist Win Rates
* **Dataset Win Rate:** Adapted: 59% vs. Base: 41%
* **Category Win Rate:** General Win Rate: Adapted: 56% vs. Base: 44%

## 🎯 Verdict
**UPGRADE (Strong factual reasoning booster)**

## 💡 Key Findings
This factual reasoning dataset boosted the 120B model's overall correctness on Andhra Pradesh facts. It maintains a positive win rate on general unseen tasks (56% vs. 44% base), showing that it prevents hallucination without degrading base conversational skills.
