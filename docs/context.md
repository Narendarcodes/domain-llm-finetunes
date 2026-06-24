# Project Context & State Map

This document acts as a persistent state manager for the Adaption Labs Hackathon project. If the AI agent loses context or is restarted, this file serves as the single source of truth for where everything is, what has been completed, and what to do next.

---

## 🏆 Competition Overview

**Competition:** [2026 Adaption AutoScientist Challenge ($50,000 Prize Pool)](https://hackindia.org/2026/adaption-autoscientist-challenge-50000-prize-pool)

**Categories Submitted (4 total):**
1. **Language** — Telugu (te)
2. **Marketing** — Multichannel Campaign Optimization
3. **Legal** — Contract Clause Analysis (CUAD + LegalBench)
4. **Finance** — SEC Filing Financial Arithmetic (FinQA + TAT-QA)

**Key Judging Criteria:**
1. Measurable performance improvement over baseline
2. Quality and originality of adapted training dataset
3. Real-world impact and applicability
4. **Depth of AutoScientist usage** (we used 100% platform-driven pipeline)
5. **Open release quality** — model card, documentation, reproducibility

---

## 🗺️ Project Workspace Map

All paths relative to: `c:/Users/golla/Documents/Projects/adaptionlab hackathon/`

### **Category Folders — Final Submission Assets**

#### Marketing (`marketing/`)
- **Model Weights:** [`marketing/adaption_llama_3_3_70b_instru_marketing_analytics_benc_c20f5fb9/`](file:///c:/Users/golla/Documents/Projects/adaptionlab%20hackathon/marketing/adaption_llama_3_3_70b_instru_marketing_analytics_benc_c20f5fb9/)
  - Contains: `adapter_config.json`, `adapter_model.safetensors`, tokenizer files, config, **README.md** (model card)
- **Dataset:** [`marketing/marketing_analytics_bench.jsonl`](file:///c:/Users/golla/Documents/Projects/adaptionlab%20hackathon/marketing/marketing_analytics_bench.jsonl) (776 rows)
- **Dataset README:** [`marketing/README.md`](file:///c:/Users/golla/Documents/Projects/adaptionlab%20hackathon/marketing/README.md) (dataset card)
- **Base Model:** `meta-llama/Llama-3.3-70B-Instruct-Reference`
- **License:** Apache-2.0 (100% synthetic, our original work)
- **Win Rates:** 83% (dataset), 77% (held-out)

#### Legal (`legal/`)
- **Model Weights:** [`legal/adaption_llama_4_scout_17b_16_legal_breach_advisory_sa_0ded6a5c/`](file:///c:/Users/golla/Documents/Projects/adaptionlab%20hackathon/legal/adaption_llama_4_scout_17b_16_legal_breach_advisory_sa_0ded6a5c/)
  - Contains: `adapter_config.json`, `adapter_model.safetensors`, tokenizer files, config, **README.md** (model card)
- **Dataset:** [`legal/legal_breach_advisory_samples.jsonl`](file:///c:/Users/golla/Documents/Projects/adaptionlab%20hackathon/legal/legal_breach_advisory_samples.jsonl) (800 rows)
- **Dataset README:** [`legal/README.md`](file:///c:/Users/golla/Documents/Projects/adaptionlab%20hackathon/legal/README.md) (dataset card)
- **Base Model:** `meta-llama/Llama-4-Scout-17B-16E-Instruct` (109B MoE)
- **License:** CC-BY-4.0 (from zenml/cuad-deepseek + nguha/legalbench)
- **Win Rates:** 81% (dataset), 66% (held-out)

#### Finance (`finance/`)
- **Model Weights:** [`finance/adaption_llama_4_scout_17b_16_finqa_financial_reasonin_4fa65b4d/`](file:///c:/Users/golla/Documents/Projects/adaptionlab%20hackathon/finance/adaption_llama_4_scout_17b_16_finqa_financial_reasonin_4fa65b4d/)
  - Contains: `adapter_config.json`, `adapter_model.safetensors`, tokenizer files, config, **README.md** (model card)
- **Dataset:** [`finance/finqa_financial_reasoning.jsonl`](file:///c:/Users/golla/Documents/Projects/adaptionlab%20hackathon/finance/finqa_financial_reasoning.jsonl) (1,055 rows)
- **Dataset README:** [`finance/README.md`](file:///c:/Users/golla/Documents/Projects/adaptionlab%20hackathon/finance/README.md) (dataset card)
- **Base Model:** `meta-llama/Llama-4-Scout-17B-16E-Instruct` (109B MoE)
- **License:** MIT (from czyssrs/FinQA + cerebras/TAT-QA-Arithmetic-CoT)
- **Win Rates:** 58% (dataset), 61% (held-out)

#### Telugu — Language Category (`adaption-language-category-final-decided-submission/`)
- **Model Weights:** [`adaption-language-category-final-decided-submission/adaption_gpt_oss_120b_all_combined_general_a9910567/`](file:///c:/Users/golla/Documents/Projects/adaptionlab%20hackathon/adaption-language-category-final-decided-submission/adaption_gpt_oss_120b_all_combined_general_a9910567/)
- **Dataset README:** [`adaption-language-category-final-decided-submission/README.md`](file:///c:/Users/golla/Documents/Projects/adaptionlab%20hackathon/adaption-language-category-final-decided-submission/README.md)
- **Base Model:** `togethercomputer/gpt-oss-120b-bf16` (117B)
- **License:** CC-BY-SA-3.0
- **Win Rate:** 66% adapted vs. 34% base
- **HF Model:** `narendarcodes/adaption-gpt-oss-120b-telugu-instruct` (already published)
- **HF Dataset:** `narendarcodes/Telugu-MultiTask-Instruct-77K` (already published)

---

### **HuggingFace Repo Names (Final)**

| Category | Model Repo | Dataset Repo |
|:---|:---|:---|
| Marketing | `narendarcodes/adaption-multichannel-campaign-optimizer-70b` | `narendarcodes/adaption-multichannel-campaign-optimizer-dataset` |
| Legal | `narendarcodes/adaption-contract-clause-analyzer-109b` | `narendarcodes/adaption-contract-clause-analyzer-dataset` |
| Finance | `narendarcodes/adaption-sec-financial-arithmetic-109b` | `narendarcodes/adaption-sec-financial-arithmetic-dataset` |
| Telugu | `narendarcodes/adaption-gpt-oss-120b-telugu-instruct` ✅ | `narendarcodes/Telugu-MultiTask-Instruct-77K` ✅ |

---

### **Dataset Build Scripts** (`src/`)

| Script | Category | What It Does |
|:---|:---|:---|
| [`src/build_marketing_dataset.py`](file:///c:/Users/golla/Documents/Projects/adaptionlab%20hackathon/src/build_marketing_dataset.py) | Marketing | 100% synthetic generation — deterministic Python, no external data |
| [`src/create_legal_dataset.py`](file:///c:/Users/golla/Documents/Projects/adaptionlab%20hackathon/src/create_legal_dataset.py) | Legal | Loads from zenml/cuad-deepseek + nguha/legalbench (hearsay + sara_entailment) |
| [`src/build_legal_dataset.py`](file:///c:/Users/golla/Documents/Projects/adaptionlab%20hackathon/src/build_legal_dataset.py) | Legal | Augments legal_curated.jsonl with additional CUAD rows |
| [`src/create_finance_dataset.py`](file:///c:/Users/golla/Documents/Projects/adaptionlab%20hackathon/src/create_finance_dataset.py) | Finance | Loads from FinQA (GitHub) + cerebras/TAT-QA-Arithmetic-CoT |
| [`src/fix_tax_reasoning.py`](file:///c:/Users/golla/Documents/Projects/adaptionlab%20hackathon/src/fix_tax_reasoning.py) | Legal | Fixes tax reasoning traces in legal_curated_augmented.jsonl |
| [`src/convert_to_adaption_format.py`](file:///c:/Users/golla/Documents/Projects/adaptionlab%20hackathon/src/convert_to_adaption_format.py) | All | Converts datasets to Adaption platform format |

### **Older Scripts** (Telugu/Language category)

| Script | Purpose |
|:---|:---|
| [`src/pipeline.py`](file:///c:/Users/golla/Documents/Projects/adaptionlab%20hackathon/src/pipeline.py) | Primary Telugu data ingestion and segmentation |
| [`src/create_final_dataset.py`](file:///c:/Users/golla/Documents/Projects/adaptionlab%20hackathon/src/create_final_dataset.py) | Stratified sampling for balanced 8.5K Telugu dataset |
| [`src/extract_high_quality_v2.py`](file:///c:/Users/golla/Documents/Projects/adaptionlab%20hackathon/src/extract_high_quality_v2.py) | Quality filtering for 44K top-performing Telugu rows |

---

### **Documentation & Analysis**

| File | Purpose |
|:---|:---|
| [`adaption-api.md`](file:///c:/Users/golla/Documents/Projects/adaptionlab%20hackathon/adaption-api.md) | Python SDK and REST API documentation |
| [`docs/discord_hackathon_insights.md`](file:///c:/Users/golla/Documents/Projects/adaptionlab%20hackathon/docs/discord_hackathon_insights.md) | Discord competitor insights and FAQs |
| [`reports/platform_evaluation_summary.md`](file:///c:/Users/golla/Documents/Projects/adaptionlab%20hackathon/reports/platform_evaluation_summary.md) | API metrics for all datasets |

---

## 📈 Current Status & Next Steps

### ✅ Completed
1. **All 4 category models trained** — Telugu, Marketing, Legal, Finance
2. **All model weights downloaded** — adapter_model.safetensors + configs in category folders
3. **All datasets downloaded** — JSONL files in category folders
4. **All 8 READMEs written** (model card + dataset card per category)
   - Each includes: license, problem statement, AutoScientist usage narrative, "Powered by Adaptive Data — Adaption Labs" credit, source attributions, win rates, hyperparams, How to Use, Citation
5. **Social media templates created** — X threads (≤280 chars) + LinkedIn posts for all 4 categories
6. **Telugu HF/Kaggle already published** — needs README update pushed

### 🔄 Next Steps — Upload & Submit
1. **Create HF Model Repos** — Upload weights folder contents for Marketing, Legal, Finance
2. **Create HF Dataset Repos** — Upload JSONL + dataset README for Marketing, Legal, Finance
3. **Update Telugu HF Repos** — Push updated READMEs to existing repos
4. **Create Kaggle Datasets** — 3 separate datasets (Marketing, Legal, Finance)
5. **Post on X** — 4 threads (one per category)
6. **Post on LinkedIn** — 4 posts (one per category)
7. **Submit HubSpot Form** — [Part 1 Form](https://share.hsforms.com/2r5RTDl9lSrqTQmqhRhEsQwuc9yb) — one per category

---

## 🔑 Key Decisions & Constraints

- **100% platform-driven** — We used AutoScientist for virtually all training pipeline decisions
- **Authentic licensing** — Each category uses the correct license respecting source data
- **Prompt Rephrase disabled for Legal/Finance** — Per Sara Hooker's guidance, rephrasing corrupts legal terminology and table formatting
- **Specific naming** — Repos named after the specific problem solved (e.g., "contract-clause-analyzer" not "legal-model")
- **AdaptionAI mentioned everywhere** — Required by judging criteria
