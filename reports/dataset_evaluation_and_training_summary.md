# Comprehensive Dataset Evaluation & Training Summary

This report combines dataset-level quality metrics (fetched programmatically via the Adaption Labs API) with training-level metrics and win rates (extracted from the AutoScientist screenshots and configurations).

---

## 📊 Combined Metrics Table

| Dataset Name | API Quality Score (Bef $\rightarrow$ Aft) | API Grade (Bef $\rightarrow$ Aft) | Model Used | SFT Type / Hyperparams | Dataset Win Rate (Base vs. Adapted) | Category Win Rate (Base vs. Adapted) | Training Impact |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **telugu_qa_news_gen** | 5.0 $\rightarrow$ **8.3** | C $\rightarrow$ B | `gpt-oss-20b` | LoRA (r=2, a=4)<br>LR = `1e-4` | 44% vs. **57%** | **News:** 39% vs. **61%** 🚀 | **UPGRADE** |
| **telugu_qa_andhra_facts** | 5.0 $\rightarrow$ **8.3** | D $\rightarrow$ B | `gpt-oss-120b` | LoRA (r=8, a=8)<br>LR = `1e-4` | 41% vs. **59%** | **General:** 44% vs. **56%** | **UPGRADE** |
| **telugu_ai_instructions** | 6.0 $\rightarrow$ **8.2** | C $\rightarrow$ B | `gemma-4-31B-it` | LoRA (r=16, a=32)<br>LR = `1e-5` | 40% vs. **61%** | N/A | **UPGRADE** |
| **telugu_instruction_pairs** | 6.0 $\rightarrow$ **8.1** | C $\rightarrow$ B | `gemma-4-31B-it` | LoRA (r=16, a=32)<br>LR = `1e-5` | 46% vs. **54%** | N/A | **UPGRADE** |
| **english_to_telugu_translation** | 2.0 $\rightarrow$ **6.7** | E $\rightarrow$ C | `gpt-oss-120b` | LoRA (r=8, a=8)<br>LR = `1e-4` | 46% vs. **54%** | **Language:** 47% vs. **53%** | **MODEST / NEUTRAL** |
| **telugu_news_and_poetry_gen** | 6.0 $\rightarrow$ **8.2** | C $\rightarrow$ B | `gpt-oss-120b` | LoRA (r=8, a=8)<br>LR = `1e-4` | 43% vs. **57%** | **General:** **53%** vs. 48% ⚠️ | **DEGRADE (General)** |
| **telugu_news_summaries** | 2.0 $\rightarrow$ **8.6** | E $\rightarrow$ B | `gemma-4-31B-it` | Full SFT (No LoRA)<br>LR = `3e-6` | **67%** vs. 34% 🛑 | N/A | **DEGRADE (Collapse)** |

---

## 🔍 Detailed Analysis of Individual Datasets

### 1. `telugu_qa_news_gen` (Upgrade)
* **API Metrics:** Grade: C $\rightarrow$ B | Score: 8.3 | Relative Improvement: +66.0%
* **Training Metrics:** Dataset Win Rate: **57%** | General Win Rate: **61%**
* **Analysis:** Exceptionally strong general win rate (61%). The 20B base model (`gpt-oss-20b`) is highly receptive to news-based QA instructions. The training configuration used a lightweight LoRA profile (r=2, a=4, LR = `1e-4`).

### 2. `telugu_qa_andhra_facts` (Upgrade)
* **API Metrics:** Grade: D $\rightarrow$ B | Score: 8.3 | Relative Improvement: +66.0%
* **Training Metrics:** Dataset Win Rate: **59%** | General Win Rate: **56%**
* **Analysis:** Consistently upgrades model performance on both the target distribution and unseen tasks. The 120B base model (`gpt-oss-120b`) shows positive generalization with standard LoRA (r=8, a=8, LR = `1e-4`).

### 3. `telugu_news_summaries` (Degrade / SFT Collapse)
* **API Metrics:** Grade: E $\rightarrow$ B | Score: 8.6 | Relative Improvement: +330.0%
* **Training Metrics:** Dataset Win Rate: **34%** (Base model won at 67%)
* **Analysis:** Despite having the highest quality score improvement (8.6), the trained model collapsed, performing far worse than the base model.
* **Why:** The configuration shows this was the only run trained via **Full Parameter SFT (No LoRA)** on a large 31B model (`gemma-4-31B-it`) with a tiny dataset (4,998 rows). Doing full SFT with under 5,000 samples on a 31B parameter model causes rapid overfitting and representation collapse.

### 4. `telugu_news_and_poetry_gen` (Degrade on General Tasks)
* **API Metrics:** Grade: C $\rightarrow$ B | Score: 8.2 | Relative Improvement: +36.7%
* **Training Metrics:** Dataset Win Rate: **57%** | General Win Rate: **48%** (Base model won at 53%)
* **Analysis:** While domain win rate is positive, the General Win Rate drops. Creative generation and poetry format training are highly specialized and narrow, which degrades the model's performance on general unseen tasks.

### 5. `telugu_ai_instructions` & `telugu_instruction_pairs` (Upgrade)
* **API Metrics:** Grade: C $\rightarrow$ B | Score: 8.2/8.1 | Relative Improvement: +36.7%/+35.0%
* **Training Metrics:** Dataset Win Rates: **61%** and **54%** respectively.
* **Analysis:** Safe SFT instruction sets trained on `gemma-4-31B-it` via LoRA (r=16, a=32) with a low learning rate (`1e-5`), resulting in solid capability improvements.

---

## 🏆 The Winning Dataset Combination Strategy

To win the hackathon, we need to merge the best datasets into a unified corpus that maximizes both **domain accuracy** and **generalization** without causing model collapse.

### **The Formula:**
* **Exclude `telugu_news_summaries` from full SFT:** Or if we include it, we **must use LoRA** (LoRA is true, r=8, alpha=8) rather than full SFT to prevent the 31B model from collapsing.
* **Exclude `telugu_news_and_poetry_gen`:** Avoid creative poetry generation, as it degrades general instruction-following capabilities.
* **Core Blend (80% of Corpus):** 
  * Combine the high-performing factual reasoning sets: `telugu_qa_news_gen` (61% general win rate) and `telugu_qa_andhra_facts` (56% general win rate).
* **Instruction Base (20% of Corpus):**
  * Include `telugu_ai_instructions` and `telugu_instruction_pairs` to maintain general capability.
