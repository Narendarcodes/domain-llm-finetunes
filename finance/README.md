---
license: mit
task_categories:
- question-answering
- text-generation
language:
- en
tags:
- adaption-labs
- autoscientist
- finance
- sec-filings
- financial-arithmetic
- table-reasoning
- reasoning-traces
size_categories:
- 1K<n<10K
---

# SEC Financial Arithmetic Dataset — Adaption AutoScientist Challenge

> **Powered by Adaptive Data — [Adaption Labs](https://www.adaptionlabs.ai/)**

## What This Dataset Teaches

This dataset trains a model to **extract numbers from SEC filing tables and execute verified multi-step arithmetic** — every answer is cross-checked against a gold reasoning program:

| Task | Source | Example |
|:---|:---|:---|
| **Table Variable Extraction** | FinQA | "From this 10-K table, extract 2021 and 2022 revenue values" |
| **Multi-Step Arithmetic** | FinQA + TAT-QA | "Compute YoY growth: ((2022 - 2021) / 2021) × 100" |
| **Formula Verification** | FinQA | "Verify against gold program: `subtract(8.5, 7.2) → divide(#0, 7.2)`" |
| **Compound Financial Metrics** | TAT-QA | "Compute operating margin, debt-to-equity, LTI payout percentages" |

## Dataset Details

| Field | Value |
|:---|:---|
| **Size** | 1,055 rows |
| **License** | MIT |

**Source Attribution:**

| Source | License |
|:---|:---|
| [czyssrs/FinQA](https://github.com/czyssrs/FinQA) — real SEC filings | MIT |
| [cerebras/TAT-QA-Arithmetic-CoT](https://huggingface.co/datasets/cerebras/TAT-QA-Arithmetic-CoT) | Apache-2.0 |

## Quality Enhancement via Adaption Labs

| Metric | Before | After | Change |
|:---|:---|:---|:---|
| Grade | B | **B** | — |
| Score | 9.0 | **8.9** | -1.1% |

**AutoScientist features:** ✅ Prompt Deduplication ✅ Reasoning Traces ✅ Blueprint Constraints ❌ Prompt Rephrase (disabled to preserve table formatting)

## Associated Model

[narendarcodes/adaption-sec-financial-arithmetic-109b](https://huggingface.co/narendarcodes/adaption-sec-financial-arithmetic-109b) — 56% win rate vs. base (dataset), 61% (held-out)


## Provenance
* **Source:** Extracted from czyssrs/FinQA (MIT) and cerebras/TAT-QA-Arithmetic-CoT (Apache-2.0) datasets.
* **Collection:** Gathered quantitative financial tables and tabular QA pairs from public corporate SEC filings (10-K, 10-Q).
* **Refinement:** Ingested and structured on the Adaption Labs AutoScientist platform, linking tabular cells to step-by-step formula verify logs.

---

> **Powered by Adaptive Data — [Adaption Labs](https://www.adaptionlabs.ai/)**
