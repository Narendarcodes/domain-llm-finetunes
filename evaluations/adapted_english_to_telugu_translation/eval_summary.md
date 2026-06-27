# Evaluation Summary: English to Telugu Translation

This report documents the dataset-level quality evals from the API alongside the AutoScientist fine-tuning results.

## 📊 API Dataset Quality Metrics
* **Grade:** E → C
* **Quality Score:** 2.0 → 6.7
* **Relative Improvement:** 235.0%
* **Percentile Rank:** 9.3%

## ⚙️ AutoScientist Run Configuration
* **Base Model Name:** `openai/gpt-oss-120b`
* **Training Type:** `LoRA SFT`
* **Hyperparameters:** `Rank: 8, Alpha: 8, LR: 0.0001, Scheduler: cosine`

## 📈 AutoScientist Win Rates
* **Dataset Win Rate:** Adapted: 54% vs. Base: 46%
* **Category Win Rate:** Language Win Rate: Adapted: 53% vs. Base: 47%

## 🎯 Verdict
**MODEST/NEUTRAL**

## 💡 Key Findings
The adapted translation dataset recovers a Grade C, yielding a modest 53% win rate on general language tasks. Standard translation pairs lack the prompt variety and task complexity needed to heavily upgrade LLM conversational capability.
