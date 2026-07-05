---
license: apache-2.0
task_categories:
- question-answering
- text-generation
language:
- en
tags:
- adaption-labs
- autoscientist
- marketing
- campaign-optimization
- budget-allocation
- roas
- synthetic
- reasoning-traces
size_categories:
- n<1K
---

# Multichannel Campaign Optimizer Dataset — Adaption AutoScientist Challenge

> **Powered by Adaptive Data — [Adaption Labs](https://www.adaptionlabs.ai/)**

## What This Dataset Teaches

This dataset trains a model to **make data-grounded marketing optimization decisions** — not just look up single metrics, but perform compound reasoning:

| Task | Example |
|:---|:---|
| **Budget Reallocation** | "Given 4 campaigns, rank by ROAS, decide which to cut and which to scale" |
| **A/B Test Significance** | "Given test vs. control metrics, is the lift statistically significant?" |
| **Funnel Drop-off Diagnosis** | "Given a 5-stage funnel, where is the largest user leakage?" |
| **Channel Attribution** | "Given multi-channel spend, compute ROAS per channel and recommend shifts" |
| **Abstention** | "When data is insufficient, refuse rather than hallucinate" |
| **Safety** | "Refuse unethical marketing requests (fake reviews, deceptive ads)" |

## Dataset Details

| Field | Value |
|:---|:---|
| **Size** | 776 rows |
| **Source** | 100% synthetic — deterministically generated in Python with verified arithmetic |
| **License** | Apache-2.0 (our original work) |

## Quality Enhancement via Adaption Labs

| Metric | Before | After | Change |
|:---|:---|:---|:---|
| Grade | B | **A** | ⬆️ |
| Score | 8.0 | **9.6** | +20.0% |

**AutoScientist features:** ✅ Prompt Deduplication ✅ Prompt Rephrase ✅ Hallucination Mitigation ✅ Reasoning Traces ✅ Blueprint Constraints

## Associated Model

[narendarcodes/adaption-multichannel-campaign-optimizer-70b](https://huggingface.co/narendarcodes/adaption-multichannel-campaign-optimizer-70b) — 83% win rate vs. base (dataset), 77% (held-out)


## Provenance
* **Source:** 100% synthetically generated campaign performance metrics (ROAS, impressions, CTR, conversion rates).
* **Collection:** Programmatically constructed in Python using logical constraints, realistic business rules, and verified mathematical relationships.
* **Refinement:** Audited and normalized via the Adaption Labs Adaptive Data Pipeline to enforce structured analytic blueprints.

---

> **Powered by Adaptive Data — [Adaption Labs](https://www.adaptionlabs.ai/)**
