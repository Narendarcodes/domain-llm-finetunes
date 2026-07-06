# Adaption AutoScientist Challenge — LoneWolf 🐺

Hackathon team repository for **LoneWolf** — `hackindia-team:adaption-autoscientist-challenge-50000-prize-pool:lonewolf`.

This repo contains the full pipeline for building **4 submissions** to the Adaption AutoScientist Challenge (2026): high-quality instruction datasets plus the fine-tuned model adapters produced on the Adaption platform.

---

## 📁 Repository Structure

```
.
├── finance/          # FINAL submission: FinQA financial reasoning dataset + adapted model config
├── legal/            # FINAL submission: Legal breach advisory dataset + adapted model config
├── marketing/        # FINAL submission: Marketing analytics benchmark + adapted model config
├── adaption-language-category-final-decided-submission/
│                     # FINAL submission: Telugu multi-task instruction dataset (77K) + model config
│
├── data/             # Intermediate datasets (curated pipeline outputs)
│   ├── finance/      #   finance_curated, validated/rejected, 590/1000/2000-row variants
│   ├── legal/        #   legal_curated, augmented, competition datasets
│   ├── marketing/    #   marketing competition/ready datasets
│   ├── telugu/       #   adapted Telugu datasets + high-quality curated extracts
│   ├── eval/         #   eval prompts, base/finetuned model responses, blind-eval set + key
│   └── final/        #   (optional) final merged dataset copies
│
├── src/              # All pipeline & generation scripts (run from repo root)
├── scratch/          # One-off inspection / utility scripts (not part of submission)
├── docs/             # Research notes, API docs, Discord insights, reviews
├── evaluations/      # AutoScientist platform evaluation summaries + screenshots
├── reports/          # Generated pipeline reports (quality, license, inventory…)
├── metadata/         # Dataset catalog + conversion stats
├── segments/         # Telugu segment files for Adaptive Data jobs
├── cleaned/          # Cleaned/validated intermediate files
├── datasets/         # Raw downloaded HuggingFace datasets
├── assets/           # Kaggle cover banners
├── models/           # Local adapter weights (published to HF, not committed)
├── config/           # settings.yaml + master_improvements.json
└── logs/             # Pipeline logs
```

> **Large files** (model weights, big JSONL) are git-ignored — publish them to Hugging Face / Kaggle and document the links in each category's README.

---

## 🏆 Submissions

| Category | Final Dataset | Model Adapter |
|---|---|---|
| Finance | `finance/finqa_financial_reasoning.jsonl` | `finance/adaption_llama_4_scout_17b_16_finqa_financial_reasonin_4fa65b4d/` |
| Legal | `legal/legal_breach_advisory_samples.jsonl` | `legal/adaption_llama_4_scout_17b_16_legal_breach_advisory_sa_0ded6a5c/` |
| Marketing | `marketing/marketing_analytics_bench.jsonl` | `marketing/adaption_llama_3_3_70b_instru_marketing_analytics_benc_c20f5fb9/` |
| Language (Telugu) | `adaption-language-category-final-decided-submission/Telugu-MultiTask-Instruct-77K.jsonl` | `adaption-language-category-final-decided-submission/adaption_gpt_oss_120b_all_combined_general_a9910567/` |

Each category folder contains its `dataset-metadata.json`, a `README.md`, and the full adapter config (tokenizer, trainer state, chat template) for reproducibility.

---

## 🔧 Setup

1. **Install dependencies**
   ```bash
   pip install -r requirements.txt   # or: openai, datasets, transformers, peft, dotenv, tqdm
   ```

2. **Configure secrets** — copy `.env.example` to `.env` and fill in:
   - `ADAPTION_API_KEY` — from https://adaptionlabs.ai/app/settings?tab=api_keys
   - `HUGGING_ACCESS_TOKEN` / `KAGGLE_USERNAME` / `KAGGLE_KEY` — for publishing
   - `NVIDIA_API_KEY` / `ZEN_API_KEY` — for LLM-based dataset generation

3. **Run pipeline scripts from the repo root** (scripts use root-relative paths):
   ```bash
   python src/pipeline.py all            # Telugu discovery → clean → segment
   python src/create_finance_dataset.py  # build curated finance rows
   python src/build_legal_dataset.py     # build curated legal rows
   python src/build_marketing_dataset.py # build marketing analytics rows
   ```

---

## 🧪 Evaluation Workflow

1. `python src/generate_eval_prompts.py` → writes `data/eval/eval_prompts.json`
2. `python src/run_base_inference.py` → base model responses in `data/eval/base_model_responses.jsonl`
3. `python src/run_finetuned_inference.py` → finetuned responses in `data/eval/finetuned_model_responses.jsonl`
4. `python src/prepare_blind_eval.py` → randomized blind eval set + answer key in `data/eval/`

Summaries and screenshots from the platform's blind evaluations live in `evaluations/`.

---

## 📚 Docs

- `docs/Adaption Labs Hackathon Overview.md` — hackathon context & goals
- `docs/adaption-api.md` — Adaption platform API notes
- `docs/deep-research-report.md` — research report
- `docs/discord_hackathon_insights.md` — community insights from the Discord server
- `docs/context.md`, `docs/dataset_review_findings.md` — curation analysis

---

## 📄 License

See `LICENSE` for dataset licensing details. Individual source datasets retain their own licenses (see `reports/license_report.md`).
