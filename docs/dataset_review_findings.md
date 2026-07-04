# High Quality Curated Dataset — Full Review Findings

**File:** `high_quality_curated.jsonl`
**Rows:** 2,000 | **Size:** ~39.8 MB

---

## 1. Structure & Completeness

| Field | Presence | Length Range |
|-------|----------|-------------|
| All 15 fields | 100% across all rows | — |
| `enhanced_completion` | 100% | 100–30,051 chars |
| `input` | 100% | **0–3,000 chars** |
| `output` | 100% | **2–9,329 chars** |
| `reasoning_trace` | 100% | 103–17,530 chars |

## 2. Quality Score Distribution

| Range | Count | % |
|-------|-------|---|
| **Below 70 (poor)** | **585** | **29.3%** |
| 70–80 | 122 | 6.1% |
| 80–90 | 239 | 12.0% |
| 90–100 | 1,054 | 52.7% |
| **Mean** | **82.06** | — |

**→ 29% of the dataset (585 rows) has scores below 70.** These are mostly simple QA pairs (e.g. "Who is X?" → "John Doe") with short outputs. The scoring model penalizes brevity.

## 3. Spelling & Typographical Errors Found

### 3A. Systematic Telugu Spelling Mistakes

| Error | Correct | Rows Affected | Example Row |
|-------|---------|---------------|-------------|
| `జనన్మించింది` | `జన్మించింది` (extra న్) | 1 | Row 3 (enhanced_prompt) |
| `మైనార్టీ` | `మైనారిటీ` (minority) | **21** | Rows 6, 328, 587, ... |
| `పంపిణి` (without దీర్ఘం) | `పంపిణీ` | **31** | Rows 6, 91, 1025, 1869, ... |
| `చెప్పడుతున్న` | `చేపడుతున్న` or `చేపట్టారు` | 1 | Row 4 (output) |
| `కార్యదర్రశి` | `కార్యదర్శి` | 1 | Row 32 (enhanced_prompt, repeated 5×) |
| `జిల్ర్లా` | `జిల్లా` | 1 | Row 32 (enhanced_prompt, repeated 5×) |
| `అధ్యక్ర్షల` | `అధ్యక్షులు` | 1 | Row 32 (enhanced_prompt) |
| `పాల్ర్గొననార్రు` | `పాల్గొన్నారు` | 1 | Row 32 (enhanced_prompt) |
| `వెల్ఫేర్` | `వెల్ఫేర్` (welfare) | **14** | Row 6, ... |
| `మున్సిపల్` | `మున్సిపల్` (municipal) | **149** | Row 6, ... |
| `పైనా` (extra vowel) | `పైన` | **24** | Rows 159, 211, 263, ... |
| `సాఫ్ట్‌వేర్` (ZWJ issue) | `సాఫ్ట్వేర్` | **347** | Many rows |
| `అగ్రహారం` | `ఆగ్రహారం` | **20** | Row 7, 228, 300, ... |

### 3B. Archaic Forms in Modern Telugu Context

- `సంతోషించితినఁ`, `సౌఖ్యంబు` — Classical Telugu poetry forms. Fine in Row 10 (శ్రీ కాళహస్తీశ్వర శతకం) but inconsistent for training data.

### 3C. English Words Used Inconsistently

Loanwords appear heavily but are inconsistently transliterated:
- `వెల్ఫేర్` / `వెల్ఫేర్` / `వెల్ఫేర్` — different spellings for "welfare"
- `మున్సిపల్` / `మున్సిపల్` — "municipal"
- `రెగ్యులరైజేషన్` — anglicized "regularization", appears 15× across different rows

## 4. Grammar & Sentence Structure Issues

### 4A. Missing End Punctuation

**1,404 instances** across fields where text does not end with `.`, `?`, `!`, or `।`. Many of these are incomplete sentences in `instruction` fields that are clearly cut off mid-thought.

### 4B. Repeated Words (Not Reduplication)

The "repeated word" detector found **3,792 matches**. While some are legitimate Telugu reduplication (e.g. `పెద్ద పెద్ద` = "very big"), many are actual errors like:
- `ని ని` (postposition repeated)
- `రాష్ట్ర రాష్ట్ర` (state state)
- `మారి మారి` (changed changed)
- Single character + Halant repeats: `ర్ ర్`

### 4C. Sentence Fragments

Pattern `చేశారు. ఈ` appears **140×** — sentences that start abruptly, likely due to copy-paste from original text without proper restructuring.

## 5. Data Contamination / Artifacts

### 5A. HTML/XML Tags in Text

**1,223 instances** of XML-like tags found in text fields:
- `</think>` — in reasoning_trace (ChatGPT/Claude chain-of-thought artifacts)
- `<p>`, `</p>` — HTML paragraph remnants
- `<వార్తా_కథనం>`, `</వార్తా_కథనం>` — Telugu XML-style wrapper tags
- `<వ్యాసం>`, `</వ్యాసం>` — same pattern

### 5B. Enhanced Prompt ↔ Completion Overlap

**98 rows** where `enhanced_completion` text appears within `enhanced_prompt`. This means the model was given both the question AND answer during generation, making the training signal weaker.

### 5C. Reasoning Trace = Enhanced Completion (Identical)

Multiple rows have **identical** `reasoning_trace` and `enhanced_completion`. E.g. Row 1697 — the "thinking" field is just a copy of the output, not actual reasoning. This indicates script-generated traces without actual multi-step reasoning.

## 6. Factual Issues

### 6A. Contradictory Information

| Row | Field Discrepancy | Detail |
|-----|-------------------|--------|
| **1697** | output says **206** countries; enhanced_completion says **207** | 2016 Olympics participant count — 207 NOCs actually participated, output is wrong |
| **9** | `50 వేల కోట్లు` labor force | ~50k crores = 500 billion, but India's labor force is ~500 **million** (50 crores). Off by factor of 1000. |

### 6B. Very Short QA Outputs

**401 rows** (20%) have outputs < 10 characters — these are one-word answers. Fine for QA, but questionable for "high quality curated" dataset meant to push 80%+ win rate. These dilute the quality signal.

### 6C. Empty `input` Fields

**939 rows** have empty `input` fields. For QA tasks this is fine (instruction suffices), but these rows lack the grounding context, meaning the model learns to answer from world knowledge rather than provided context.

## 7. English-Heavy Reasoning Traces

**1,437 rows (72%)** have reasoning traces that are >50% English. For a Telugu fine-tuning dataset, this is problematic:
- The model learns to reason in English then translate to Telugu
- Creates language mixing at inference time
- Several traces contain explicit `</think>` markers, indicating unprocessed model output

## 8. Source & Task Distribution

| Source | Count |
|--------|-------|
| QA (Andhra Facts) | 800 |
| QA (News Gen) | 500 |
| Instructions (AI) | 300 |
| Instructions (Pairs) | 200 |
| Summarization | 150 |
| News & Poetry | 50 |

---

## Priority Improvements

### 🔴 Critical (fix before training)
1. **Remove HTML/XML artifacts** (1,223 instances of `<think>`, `<p>`, custom tags)
2. **Fix contradictory facts** — especially Rows 1697 (206 vs 207 countries)
3. **Deduplicate reasoning_trace = enhanced_completion** rows
4. **Filter or fix rows with quality score < 65** — 342 rows dragging down the mean

### 🟡 High Priority
5. **Fix systematic spelling errors**: `మైనార్టీ→మైనారిటీ`, `పంపిణి→పంపిణీ`, `వెల్ఫేర్→వెల్ఫేర్`
6. **Add end punctuation** to 1,404 unterminated fields
7. **Fix Row 32 completely garbled text** (`కార్యదర్రశి`, `జిల్ర్లా`, etc.)
8. **Remove or rewrite 1437 English reasoning traces** to be Telugu-only

### 🟢 Nice to Have
9. **Expand 401 short outputs** (<10 chars) with full answers
10. **Add context (input field)** to 939 empty-input rows
11. **Normalize transliteration of English loanwords** (consistent spelling)
12. **Fix zero-width joiner artifacts** in `సాఫ్ట్‌వేర్` (347 rows)
