---
license: cc-by-4.0
task_categories:
- question-answering
- text-generation
- text-classification
language:
- en
tags:
- adaption-labs
- autoscientist
- legal
- contract-clause-classification
- cuad
- hearsay
- statutory-entailment
- reasoning-traces
size_categories:
- n<1K
---

# Contract Clause Analyzer Dataset — Adaption AutoScientist Challenge

> **Powered by Adaptive Data — [Adaption Labs](https://www.adaptionlabs.ai/)**

## What This Dataset Teaches

This dataset trains a model to **classify contract clauses, evaluate hearsay admissibility, and determine statutory entailment** — all with grounded, step-by-step legal reasoning:

| Task | Source | Example |
|:---|:---|:---|
| **41-Category CUAD Classification** | zenml/cuad-deepseek | "Is this clause an IP ownership provision, non-compete, termination, or indemnification?" |
| **Hearsay Admissibility** | nguha/legalbench | "Does this witness statement qualify as hearsay under evidence rules?" |
| **Tax Statutory Entailment** | nguha/legalbench | "Does this IRS statute entail or contradict the taxpayer's fact pattern?" |

## Dataset Details

| Field | Value |
|:---|:---|
| **Size** | 800 rows |
| **License** | CC-BY-4.0 |

**Source Attribution:**

| Source | License |
|:---|:---|
| [zenml/cuad-deepseek](https://huggingface.co/datasets/zenml/cuad-deepseek) | Apache-2.0 |
| [nguha/legalbench](https://huggingface.co/datasets/nguha/legalbench) (hearsay + sara_entailment) | CC-BY-4.0 |

## Quality Enhancement via Adaption Labs

| Metric | Before | After | Change |
|:---|:---|:---|:---|
| Grade | B | **A** | ⬆️ |
| Score | 9.0 | **9.8** | +8.9% |

**AutoScientist features:** ✅ Prompt Deduplication ✅ Reasoning Traces ✅ Blueprint Constraints ❌ Prompt Rephrase (disabled to preserve legal terminology)

## Associated Model

[narendarcodes/adaption-contract-clause-analyzer-109b](https://huggingface.co/narendarcodes/adaption-contract-clause-analyzer-109b) — 81% win rate vs. base (dataset), 66% (held-out)


## Provenance
* **Source:** Extracted from zenml/cuad-deepseek (Apache-2.0) and nguha/legalbench (CC-BY-4.0) evidentiary/tax sub-tasks.
* **Collection:** Gathered public-domain contracts and legal benchmarks, filtering out incomplete records.
* **Refinement:** Engineered and augmented on the Adaption Labs AutoScientist platform, applying IRAC-style structured legal logic blueprints.

---

> **Powered by Adaptive Data — [Adaption Labs](https://www.adaptionlabs.ai/)**
