# Evaluation Summary: Telugu QA News Generation

This report documents the dataset-level quality evals from the API alongside the AutoScientist fine-tuning results.

## 📊 API Dataset Quality Metrics
* **Grade:** C → B
* **Quality Score:** 5.0 → 8.3
* **Relative Improvement:** 66.0%
* **Percentile Rank:** 17.8%

## ⚙️ AutoScientist Run Configuration
* **Base Model Name:** `openai/gpt-oss-20b`
* **Training Type:** `LoRA SFT`
* **Hyperparameters:** `Rank: 2, Alpha: 4, LR: 0.0001, Scheduler: cosine`

## 📈 AutoScientist Win Rates
* **Dataset Win Rate:** Adapted: 57% vs. Base: 44%
* **Category Win Rate:** News Win Rate: Adapted: 61% vs. Base: 39%

## 🎯 Verdict
**UPGRADE (Highly recommended for news-based QA tasks)**

## 💡 Key Findings
The 20B base model generalized exceptionally well to news-based QA. The lightweight LoRA rank/alpha profile (r=2, a=4) and high quality adapted prompts/completions prevented overfitting, leading to a strong 61% win rate on unseen news tasks.
