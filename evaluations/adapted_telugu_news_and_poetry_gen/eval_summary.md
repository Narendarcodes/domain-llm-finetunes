# Evaluation Summary: Telugu News & Poetry Generation

This report documents the dataset-level quality evals from the API alongside the AutoScientist fine-tuning results.

## 📊 API Dataset Quality Metrics
* **Grade:** C → B
* **Quality Score:** 6.0 → 8.2
* **Relative Improvement:** 36.7%
* **Percentile Rank:** 17.8%

## ⚙️ AutoScientist Run Configuration
* **Base Model Name:** `openai/gpt-oss-120b`
* **Training Type:** `LoRA SFT`
* **Hyperparameters:** `Rank: 8, Alpha: 8, LR: 0.0001, Scheduler: cosine`

## 📈 AutoScientist Win Rates
* **Dataset Win Rate:** Adapted: 57% vs. Base: 43%
* **Category Win Rate:** General Win Rate: Base: 53% vs. Adapted: 48%

## 🎯 Verdict
**DEGRADE (General unseen tasks)**

## 💡 Key Findings
The model successfully learned the poetry formatting on the target dataset (57% win rate) but degraded on general unseen tasks (48% win rate). Poetry generation is highly specialized and narrow, which harms general instruction-following capabilities.
