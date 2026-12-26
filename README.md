# Adaption AutoScientist Challenge — Team LoneWolf 🐺
### 🥈 2nd Place Winner — Marketing Category (Adaption Multichannel Campaign Optimizer 70B)

[![HackIndia 2026](https://img.shields.io/badge/HackIndia-2026-orange.svg)](https://hackindia.xyz)
[![Prize Winner](https://img.shields.io/badge/Award-2nd%20Place%20Winner%20%F0%9F%A5%88-gold.svg)](#-hackathon-journey--podium-finish)
[![Platform](https://img.shields.io/badge/Platform-Adaption%20Labs%20AutoScientist-blue.svg)](https://www.adaptionlabs.ai/)
[![Hugging Face](https://img.shields.io/badge/%F0%9F%A4%97%20Hugging%20Face-Models%20%26%20Datasets-yellow.svg)](https://huggingface.co/narendarcodes)
[![Kaggle](https://img.shields.io/badge/Kaggle-Open%20Source%20Datasets-20BEFF.svg)](https://www.kaggle.com/gollanarendar)
[![License](https://img.shields.io/badge/License-Apache%202.0%20%7C%20MIT-green.svg)](#-licenses--attribution)

> **Submission Repository for Team LoneWolf** (`hackindia-team:adaption-autoscientist-challenge-50000-prize-pool:lonewolf`)  
> **Contest:** Adaption Labs AutoScientist Challenge ($50,000 Prize Pool) | HackIndia 2026  
> **Participant:** Golla Narendar ([@Narendarcodes](https://github.com/Narendarcodes) | [LinkedIn](https://www.linkedin.com/in/golla-narendar))

---

## 🏆 Hackathon Journey & Podium Finish

In the **Adaption AutoScientist Challenge**, general-purpose foundation models frequently stumble on domain-specific high-stakes tasks:
* **Marketing:** Models hallucinate ROAS metrics, guess budget splits, and fail compound funnel arithmetic.
* **Legal:** Models fabricate legal citations and lose track of statutory definitions.
* **Finance:** Models mix up table cell coordinates in dense SEC 10-K filings and miscalculate percentages.
* **Low-Resource Language:** Foundation models output grammatically broken Telugu or refuse regional prompts entirely.

By leveraging **[Adaption Labs AutoScientist](https://www.adaptionlabs.ai/)**—a platform pioneering automated data curation, prompt deduplication, hallucination mitigation, reasoning traces, and blueprint constraints—team **LoneWolf** built four specialized frontier models (70B, 109B, and 120B parameter scales). 

### 🌟 Result: 
Our flagship **Multichannel Campaign Optimizer (70B)** achieved an **83% blind win rate** over the base model, earning **🥈 2nd Place in the Marketing Category**!

```
═══════════════════════════════════════════════════════════════════════════════════════
🏆 2nd PLACE WINNER — MARKETING CATEGORY ($50,000 PRIZE POOL)
Model: narendarcodes/adaption-multichannel-campaign-optimizer-70b
Win Rate: 83.0% vs Base LLaMA-3.3-70B | Quality Enhancement: Grade B (8.0) → Grade A (9.6)
═══════════════════════════════════════════════════════════════════════════════════════
```

---

## 🚀 Master Submissions Catalog

All datasets and model adapters have been open-sourced and verified on Hugging Face, Kaggle, and LinkedIn:

| Category | Model Name | Parameters | Base Model | Win Rate | Hugging Face Model | Hugging Face Dataset | Kaggle Dataset | LinkedIn Showcase |
| :--- | :--- | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| **Marketing 🥈** *(2nd Place)* | `adaption-multichannel-campaign-optimizer-70b` | **70B** | LLaMA 3.3 70B Instruct | **83.0%** | [Model Card](https://huggingface.co/narendarcodes/adaption-multichannel-campaign-optimizer-70b) | [Dataset Card](https://huggingface.co/datasets/narendarcodes/adaption-multichannel-campaign-optimizer-dataset) | [Kaggle](https://www.kaggle.com/datasets/gollanarendar/adaption-multichannel-campaign-optimizer-dataset) | [Post](https://www.linkedin.com/posts/golla-narendar_ai-marketingtech-machinelearning-ugcPost-7479925304757739520-Aqfu/) |
| **Legal** | `adaption-contract-clause-analyzer-109b` | **109B MoE** | LLaMA 4 Scout 17B (16E) | **81.0%** | [Model Card](https://huggingface.co/narendarcodes/adaption-contract-clause-analyzer-109b) | [Dataset Card](https://huggingface.co/datasets/narendarcodes/adaption-contract-clause-analyzer-dataset) | [Kaggle](https://www.kaggle.com/datasets/gollanarendar/adaption-contract-clause-analyzer-dataset) | [Post](https://www.linkedin.com/posts/golla-narendar_ai-legaltech-nlp-ugcPost-7479926083413368832-m4lQ/) |
| **Finance** | `adaption-sec-financial-arithmetic-109b` | **109B MoE** | LLaMA 4 Scout 17B (16E) | **56.0%** dataset, **61.0%** general | [Model Card](https://huggingface.co/narendarcodes/adaption-sec-financial-arithmetic-109b) | [Dataset Card](https://huggingface.co/datasets/narendarcodes/adaption-sec-financial-arithmetic-dataset) | [Kaggle](https://www.kaggle.com/datasets/gollanarendar/adaption-sec-financial-arithmetic-dataset) | [Post](https://www.linkedin.com/posts/golla-narendar_ai-fintech-dataanalytics-share-7479926701200924672-hYu1/) |
| **Language (Telugu)** | `adaption-gpt-oss-120b-telugu-instruct` | **120B** | GPT-OSS 120B BF16 | **66.0%** | [Model Card](https://huggingface.co/narendarcodes/adaption-gpt-oss-120b-telugu-instruct) | [Dataset Card](https://huggingface.co/datasets/narendarcodes/Telugu-MultiTask-Instruct-77K) | [Kaggle](https://www.kaggle.com/datasets/gollanarendar/telugu-multitask-instruct-77k) | [Post](https://www.linkedin.com/posts/golla-narendar_ai-telugu-lowresourcenlp-ugcPost-7479927366035652608-ukWG/) |

---

## 🛠️ End-to-End System Architecture & Methodology

```mermaid
graph TD
    A[Raw Domain Ingestion / Generation] --> B[Ground-Truth Verification Engine]
    B -->|Deterministic Math & IRAC Rules| C[Adaption Labs AutoScientist Pipeline]
    
    subgraph "Adaption Labs Adaptive Data Optimization"
        C --> D1[Semantic Prompt Deduplication]
        C --> D2[Diverse Prompt Rephrasing]
        C --> D3[Hallucination Mitigation Engine]
        C --> D4[Structured Reasoning Traces <think>]
        C --> D5[Blueprint Constraints Enforcer]
    end
    
    D1 & D2 & D3 & D4 & D5 --> E[Enhanced Dataset Grade A]
    E --> F[Automated LoRA Fine-Tuning Engine]
    
    subgraph "Targeted Frontier Base Models"
        F --> G1[LLaMA 3.3 70B - Marketing]
        F --> G2[LLaMA 4 Scout 109B MoE - Legal]
        F --> G3[LLaMA 4 Scout 109B MoE - Finance]
        F --> G4[GPT-OSS 120B - Telugu NLP]
    end
    
    G1 & G2 & G3 & G4 --> H[Double-Blind Preference Evaluation]
    H --> I[Production Deployment on HF & Kaggle]
```

### 1. Data Engineering & Ground-Truth Verification
* **Marketing:** 100% synthetically generated in Python using realistic campaign rules (CTR, CPC, Conversion Rates, ROAS) with mathematical validation. No external unverified datasets.
* **Legal:** Curated from CUAD and LegalBench, mapped strictly to **IRAC (Issue, Rule, Application, Conclusion)** methodology. Enforced zero-hallucination constraint on external citations.
* **Finance:** Ingested 10-K and 10-Q corporate SEC filings from FinQA and TAT-QA, mapping table cell coordinates directly to multi-step arithmetic formula execution programs.
* **Telugu Language:** Consolidated 77,653 rows across 7 diverse Telugu open-source collections (news QA, Alpaca instructions, regional facts, Samanantar translations, creative writing).

### 2. AutoScientist Platform Enhancement
* **Deduplication:** Sanitized overlapping prompts to prevent catastrophic memorization.
* **Rephrase Controls:** Rephrased marketing prompts to enhance prompt flexibility, while strictly freezing legal and financial prompts to maintain statutory and tabular schema integrity.
* **Reasoning Traces:** Guided completions to output explicit `<think>` verification blocks before producing the final `<answer>`.
* **Blueprint Enforcers:** Enforced structural compliance rules requiring variable declaration, formula citation, arithmetic steps, and verified final conclusions.

### 3. Parameter-Efficient Fine-Tuning (PEFT / LoRA)
* **Optimization:** Fine-tuned on specialized high-parameter backbones using LoRA targeting all-linear and Mixture-of-Experts (MoE) projection layers.
* **Precision & Schedules:** Bfloat16 mixed precision, Cosine learning rate decay with 5% warmup, weight decay of 0.01, and max gradient norm of 1.0.

---

## 📊 Category Deep-Dives

### 1. 📈 Marketing: Multichannel Campaign Optimizer (70B) — 🥈 2nd Place
* **Core Problem:** Standard LLMs fail when asked to balance multiple campaigns, evaluate A/B test significance, or identify funnel drop-offs.
* **Base Architecture:** `meta-llama/Llama-3.3-70B-Instruct-Reference`
* **Training Setup:** LoRA (Rank 64, Alpha 128) across all linear layers (`q_proj`, `v_proj`, `k_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`).
* **Quality Score:** Grade B (8.0) ➔ **Grade A (9.6)** (+20.0% improvement).
* **Evaluation Result:** **83.0% Win Rate** vs Base Model on marketing decision prompts.
* **Dataset Size:** 776 rows | Verified Python ground truth.

### 2. ⚖️ Legal: Contract Clause Analyzer (109B MoE)
* **Core Problem:** General models fabricate legal citations, confuse indemnification with limitation of liability, and hallucinate external precedents.
* **Base Architecture:** `meta-llama/Llama-4-Scout-17B-16E-Instruct` (109B MoE)
* **Training Setup:** LoRA (Rank 64, Alpha 128) targeting MoE attention and feed-forward routing experts.
* **Quality Score:** Grade B (9.0) ➔ **Grade A (9.8)** (+8.9% improvement).
* **Evaluation Result:** **81.0% Win Rate** vs Base Model with zero hallucinated references.
* **Dataset Size:** 800 rows covering 41 CUAD categories, evidence hearsay rules, and tax statutory entailments.

### 3. 💰 Finance: SEC Financial Arithmetic (109B MoE)
* **Core Problem:** LLMs frequently misalign table rows, misread currency denominations (thousands vs millions), and fail multi-step division/percentage math.
* **Base Architecture:** `meta-llama/Llama-4-Scout-17B-16E-Instruct` (109B MoE)
* **Training Setup:** LoRA (Rank 16, Alpha 32, Dropout 0.1) trained with gold arithmetic programs.
* **Quality Score:** Consistent Grade B (8.9) with 100% mathematical syntax verification.
* **Evaluation Result:** **56.0% Win Rate** vs Base Model on its own dataset, and **61.0%** across the General category, on SEC filing calculations.
* **Dataset Size:** 1,055 rows derived from real SEC 10-K and 10-Q corporate filings.

### 4. 🇮🇳 Language: Telugu MultiTask Instruct (120B)
* **Core Problem:** Low-resource languages suffer from severe digital divides; models produce broken grammar, mixed scripts, or refuse Telugu inputs.
* **Base Architecture:** `togethercomputer/gpt-oss-120b-bf16` (117B)
* **Training Setup:** LoRA (Rank 64, Alpha 128) targeting attention projections.
* **Quality Score:** Grade C (6.0) ➔ **Grade B (8.14)** (+35.6% improvement).
* **Evaluation Result:** **66.0% Win Rate** on held-out Telugu conversational and translation benchmarks.
* **Dataset Size:** 77,653 multi-task instruction rows.

---

## 📁 Repository Structure

```
.
├── marketing/                                          # 🥈 2nd Place Winning Category (70B)
│   ├── marketing_analytics_bench.jsonl                 # Final 776-row verified benchmark
│   ├── dataset-metadata.json                           # Kaggle / AutoScientist metadata
│   ├── README.md                                       # Comprehensive dataset documentation
│   └── model/                                          # PEFT LoRA adapter configs & model card
│       ├── adapter_config.json                         # PEFT LoRA configuration
│       ├── tokenizer.json / tokenizer_config.json      # Tokenizer configs
│       ├── chat_template.jinja                         # Prompt template
│       └── README.md                                   # Model card & benchmark evaluation
│
├── legal/                                              # Legal Category Submission (109B MoE)
│   ├── legal_breach_advisory_samples.jsonl             # Final 800-row IRAC benchmark
│   ├── dataset-metadata.json / README.md               # Dataset cards
│   └── model/                                          # Adapter configs, tokenizer & model card
│
├── finance/                                            # Finance Category Submission (109B MoE)
│   ├── finqa_financial_reasoning.jsonl                 # Final 1,055-row SEC QA benchmark
│   ├── dataset-metadata.json / README.md               # Dataset cards
│   └── model/                                          # Adapter configs, tokenizer & model card
│
├── language/                                           # Language (Telugu) Submission (120B)
│   ├── Telugu-MultiTask-Instruct-77K.jsonl             # 77K multi-task dataset
│   ├── dataset-metadata.json / README.md               # Dataset cards
│   └── model/                                          # Adapter configs, tokenizer & model card
│
├── assets/                                             # High-resolution Kaggle cover banners
│   └── kaggle_banners/                                 # [marketing, legal, finance, telugu]
│
├── src/                                                # Full Data Generation & Training Pipeline
│   ├── build_marketing_dataset.py                      # Synthetic marketing generator
│   ├── build_legal_dataset.py                          # Legal CUAD/IRAC builder
│   ├── create_finance_dataset.py                       # SEC table arithmetic extractor
│   ├── pipeline.py                                     # Telugu multi-stage pipeline
│   ├── generate_eval_prompts.py                        # Blind eval prompt generator
│   ├── run_base_inference.py                           # Base model evaluator
│   └── run_finetuned_inference.py                      # Adapted model evaluator
│
├── evaluations/                                        # AutoScientist Platform Evaluation Results
│   ├── adapted_general_reasoning_category/             # Win rate logs & metrics
│   ├── adapted_telugu_news_and_poetry_gen/             # Language task scores
│   └── new 3 datasets evaluations/                     # Preference judge summaries
│
├── reports/                                            # Technical Audit Reports
│   ├── dataset_evaluation_and_training_summary.md      # AutoScientist run summaries
│   ├── platform_evaluation_summary.md                  # Win rate analysis
│   └── license_report.md                               # Source dataset license audit
│
├── kaggle_cover_images/                                # High-Resolution Banners for Kaggle Cards
├── config/                                             # settings.yaml & master_improvements.json
└── README.md                                           # Master Showcase Documentation
```

---

## ⚡ Quickstart & Reproducibility Guide

### 1. Installation
Clone the repository and install the lightweight requirements:
```bash
git clone https://github.com/HackIndiaXYZ/adaption-autoscientist-challenge-50000-prize-pool-lonewolf.git
cd adaption-autoscientist-challenge-50000-prize-pool-lonewolf
pip install -r requirements.txt
```
*(Dependencies: `transformers>=4.48.0`, `peft>=0.14.0`, `datasets`, `torch`, `accelerate`)*

### 2. Loading Fine-Tuned Models from Hugging Face
To run inference with our winning models directly using Hugging Face's `peft` and `transformers`:

```python
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer
from peft import PeftModel

# Example: 70B Marketing Campaign Optimizer (2nd Place Winner)
base_model_id = "meta-llama/Llama-3.3-70B-Instruct-Reference"
adapter_id = "narendarcodes/adaption-multichannel-campaign-optimizer-70b"

tokenizer = AutoTokenizer.from_pretrained(adapter_id)
base_model = AutoModelForCausalLM.from_pretrained(
    base_model_id,
    torch_dtype=torch.bfloat16,
    device_map="auto"
)
model = PeftModel.from_pretrained(base_model, adapter_id)

prompt = """
You are a senior marketing performance analyst.
Given the following campaign metrics:
Campaign A: Spend $4,000, Revenue $16,000 (ROAS: 4.0x)
Campaign B: Spend $6,000, Revenue $15,000 (ROAS: 2.5x)
Campaign C: Spend $2,000, Revenue $10,000 (ROAS: 5.0x)
Campaign D: Spend $5,000, Revenue $7,500 (ROAS: 1.5x)

You have a $5,000 budget surplus to allocate. Which campaign should be cut, and where should the surplus be allocated? Show your reasoning.
"""

inputs = tokenizer(prompt, return_tensors="pt").to("cuda")
with torch.no_grad():
    outputs = model.generate(**inputs, max_new_tokens=512, temperature=0.2)
print(tokenizer.decode(outputs[0], skip_special_tokens=True))
```

### 3. Generating the Benchmark Datasets
All pipeline scripts are fully runnable from the repository root:
```bash
# Generate Marketing Analytics Benchmark (776 rows)
python src/build_marketing_dataset.py

# Build Legal CUAD/IRAC Benchmark (800 rows)
python src/build_legal_dataset.py

# Extract SEC Financial Tabular Benchmark (1,055 rows)
python src/create_finance_dataset.py
```

---

## 📜 Licenses & Attribution

* **Marketing Dataset & Model:** [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0) (100% original work).
* **Legal Dataset & Model:** [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) (attributing CUAD and LegalBench).
* **Finance Dataset & Model:** [MIT](https://opensource.org/licenses/MIT) (attributing FinQA and TAT-QA).
* **Telugu Dataset & Model:** [CC-BY-SA-3.0](https://creativecommons.org/licenses/by-sa/3.0/) (attributing source collections).
* **Repository Source Code:** [MIT License](LICENSE).

---

## 🤝 Acknowledgments

Special thanks to:
* **[Adaption Labs](https://www.adaptionlabs.ai/)** for organizing the AutoScientist Challenge and providing the foundational Adaptive Data platform.
* **[HackIndia](https://hackindia.xyz/)** for hosting the nationwide hackathon.
* The open-source AI community on Hugging Face and Kaggle.

---

## 🏷️ Keywords & Search Topics

`adaption-labs` • `autoscientist` • `hackindia-2026` • `hackathon-winner` • `llm` • `fine-tuning` • `peft` • `lora` • `llama-3` • `llama-4` • `marketing-analytics` • `legaltech` • `fintech` • `telugu-nlp` • `synthetic-data` • `reasoning-traces` • `data-centric-ai` • `ai-benchmarks`

---

## 📑 Citation

```bibtex
@software{golla2026autoscientist,
  author       = {Golla Narendar},
  title        = {Adaption AutoScientist Challenge: Winning Multichannel Campaign Optimizer and Domain-Specific LLMs},
  year         = {2026},
  publisher    = {GitHub},
  howpublished = {\url{https://github.com/HackIndiaXYZ/adaption-autoscientist-challenge-50000-prize-pool-lonewolf}}
}
```

---
*Maintained by Golla Narendar — Team LoneWolf 🐺*

