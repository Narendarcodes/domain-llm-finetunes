# Adaption API & Python SDK Reference

Source: https://docs.adaptionlabs.ai (captured 2026-06-27)

---

## Overview

Adaptive Data brings data-optimization techniques to everyday teams. The API and Python SDK expose **ingest → adapt → evaluate → export** lifecycle.

**Base URL:** `https://api.prod.adaptionlabs.ai/api/v1`
**Auth:** Bearer token via `Authorization: Bearer $ADAPTION_API_KEY`
**SDK:** `pip install adaption` (Python 3.9+, httpx-based)

---

## Authentication

```python
from adaption import Adaption
client = Adaption(api_key="pt_live_...")
# Or set env var ADAPTION_API_KEY and omit arg
```

**Async:**
```python
from adaption import AsyncAdaption
client = AsyncAdaption(api_key="pt_live_...")
```

Create keys at https://adaptionlabs.ai/app/settings?tab=api_keys

---

## Lifecycle (Python SDK convenience methods)

### 1. Ingest

```python
# Local file
result = client.datasets.upload_file("training_data.csv")
print(result.dataset_id)

# Hugging Face
response = client.datasets.create_from_huggingface(
    url="https://huggingface.co/datasets/org/repo",
    files=["train.csv"],
)

# Kaggle (needs Kaggle creds in API keys settings)
response = client.datasets.create_from_kaggle(
    url="https://www.kaggle.com/datasets/org/dataset-name",
    files=["data.csv"],
)
```

### 2. Wait for processing

```python
while True:
    status = client.datasets.get_status(result.dataset_id)
    if status.row_count is not None:
        break
    time.sleep(2)
```

### 3. Adapt (start run)

```python
run = client.datasets.run(
    dataset_id,
    column_mapping={"prompt": "instruction", "completion": "response"},
)
print(run.run_id, run.estimated_credits_consumed)
```

### 4. Wait for completion

```python
from adaption import DatasetTimeout

try:
    final = client.datasets.wait_for_completion(dataset_id, timeout=600)
    print(f"Done: {final.status}")
except DatasetTimeout as e:
    print(f"Still running after {e.timeout}s (last status: {e.last_status})")
```

### 5. Export

```python
url = client.datasets.download(dataset_id)
# Returns presigned S3 URL
```

---

## REST API Reference

### Datasets

#### Create a dataset

**POST** `/api/v1/datasets`

Discriminated by `source.type`: `file`, `huggingface`, `kaggle`.

**Body:**
- `source.type` — `"file"` | `"huggingface"` | `"kaggle"`
- For file: `file_format` (csv/json/jsonl/parquet), `name`
- For huggingface: `url`, `files[]`
- For kaggle: `url`, `files[]`

**Returns:** `dataset_id`, `status`, `upload_instructions` (for file type: `method`, `s3_key`, `url`)

---

#### Get a dataset by ID

**GET** `/api/v1/datasets/{dataset_id}`

**Returns:** `Dataset` object with:
- `dataset_id`, `name`, `status` (pending/running/succeeded/failed)
- `created_at`, `updated_at`, `row_count`
- `configured_column_mapping` — `{chat, completion, context[], image, prompt}`
- `evaluation_summary` — `{grade_after, grade_before, improvement_percent, score_after, score_before}`
- `error_data` — `{code, level, message}`
- `progress` — `{percent, processed_rows, total_rows}`
- `run_id`
- `image_column_formats`

---

#### List datasets

**GET** `/api/v1/datasets`

**Query params:** `created_after`, `created_before`, `cursor`, `limit` (max 100, default 20), `q` (name search), `sort`, `sort_direction`, `status`

**Returns:** `{ datasets: [...], next_cursor }`

---

#### Get processing status

**GET** `/api/v1/datasets/{dataset_id}/status`

**Returns:** `dataset_id`, `status`, `row_count`, `progress {percent, processed_rows, total_rows}`, `error_data`

---

#### Download processed dataset

**GET** `/api/v1/datasets/{dataset_id}/download`

**Query params:** `fileFormat` (csv/json/jsonl/parquet)

Works on `ready` and `failed` datasets. Returns 422 if no run ever started.

---

#### Publish dataset

**POST** `/api/v1/datasets/{dataset_id}/publish`

**Body:** `target` (huggingface/kaggle), `target_spec` (optional map)

Currently returns 501.

---

#### Start augmentation run

**POST** `/api/v1/datasets/{dataset_id}/run`

**Body params:**
- `estimate` (boolean) — validate + quote only
- `column_mapping` — `{prompt, completion, context[], chat, image, universal_prompt}`
- `brand_controls` — `{length, safety_categories[], hallucination_mitigation, blueprint}`
- `recipe_specification` — `{recipes: {deduplication, prompt_rephrase, reasoning_traces}, version}`
- `job_specification` — `{max_rows, idempotency_key}`
- `training_type` — `"instruction_dataset"` (default) | `"preference_pairs"`
- `language_expansion` — `{type: translate|localize, sample_rate, languages[], pairs[]}`

**Returns:** `{estimate, estimatedCreditsConsumed, estimatedMinutes, run_id, multimodalPricingApplied, creditMultiplier}`

---

#### Get evaluation results

**GET** `/api/v1/datasets/{dataset_id}/evaluation`

**Returns:**
- `dataset_id`
- `status` — pending | running | succeeded | failed | skipped
- `quality` (null until complete):
  - `score_before` (0-10), `score_after` (0-10)
  - `grade_before` (A-E), `grade_after` (A-E)
  - `improvement_percent` (relative %)
  - `percentile_after` (0-100)
- `raw_results` (map, null until complete)

### Upload Endpoints

#### Initiate upload

**POST** `/api/v1/datasets/upload/initiate`

**Body:** `file_format`, `name`

**Returns:** `upload_url` (presigned S3 URL)

---

#### Complete upload

**POST** `/api/v1/datasets/upload/complete`

**Body:** `file_format`, `file_size_bytes`, `name`, `s3_key`

**Returns:** `dataset_id`

---

#### Complete upload by dataset ID

**POST** `/api/v1/datasets/{dataset_id}/upload/complete`

**Body:** `file_size_bytes`, `sha256` (optional)

**Returns:** `dataset_id`, `status`

---

## Python SDK Details

### Column Mapping Modes

| Mode | Fields | Description |
|------|--------|-------------|
| Prompt | `prompt` + optional `completion`, `context[]` | Per-row instruction → response |
| Chat | `chat` only | Multi-turn conversation column |
| Universal prompt | `universal_prompt` + required `context[]` | Same instruction for every row |

### Brand Controls

| Field | Type | Description |
|-------|------|-------------|
| `length` | `minimal` / `concise` / `detailed` / `extensive` | Response verbosity |
| `safety_categories` | `string[]` | e.g. `["harassment", "hate"]` |
| `hallucination_mitigation` | `boolean` | Web-search grounding |
| `blueprint` | `string` | Freeform system prompt for tone/persona |

### Recipe Specification

| Recipe | Description |
|--------|-------------|
| `deduplication` | Remove near-duplicate rows |
| `prompt_rephrase` | Rephrase prompts for variety |
| `reasoning_traces` | Add chain-of-thought to completions |

### Training Types

- `"instruction_dataset"` — enhanced prompt/completion pairs for SFT (default)
- `"preference_pairs"` — chosen/rejected pairs for DPO

### Language Expansion

- `type: "translate"` → 1 new row per target language code
- `type: "localize"` → 1 new row per country/language pair
- `sample_rate: 0.01–1.0` — fraction of input rows expanded per target
- Output rows ≈ input × (1 + sample_rate × target_count)

### Error Handling

| Status | Error Type |
|--------|-----------|
| 400 | `BadRequestError` |
| 401 | `AuthenticationError` |
| 403 | `PermissionDeniedError` |
| 404 | `NotFoundError` |
| 422 | `UnprocessableEntityError` |
| 429 | `RateLimitError` |
| >=500 | `InternalServerError` |
| N/A | `APIConnectionError` |

Retries: 2x by default (connection errors, 408, 409, 429, >=500)

### Evaluation Metrics (0-10 scale)

Retrieved via `client.datasets.get_evaluation(dataset_id)`:

```python
evaluation = client.datasets.get_evaluation(dataset_id)
print(evaluation.status)  # pending | running | succeeded | failed | skipped
if evaluation.quality:
    print(f"Score before: {evaluation.quality.score_before}")
    print(f"Score after:  {evaluation.quality.score_after}")
    print(f"Grade: {evaluation.quality.grade_before} → {evaluation.quality.grade_after}")
    print(f"Improvement: {evaluation.quality.improvement_percent}%")
    print(f"Percentile: {evaluation.quality.percentile_after}")
```

Or via dataset record:

```python
dataset = client.datasets.get(dataset_id)
if dataset.evaluation_summary:
    print(dataset.evaluation_summary.score_after)
    print(dataset.evaluation_summary.improvement_percent)
```

### Pagination

```python
for dataset in client.datasets.list():
    print(f"{dataset.dataset_id} — {dataset.status}")

# With filters
for dataset in client.datasets.list(status="succeeded", limit=10):
    print(dataset.name)
```

### Async

```python
from adaption import AsyncAdaption
client = AsyncAdaption(api_key="pt_live_...")
result = await client.datasets.upload_file("data.csv")
status = await client.datasets.wait_for_completion(result.dataset_id)
async for dataset in client.datasets.list():
    print(dataset.dataset_id)
```

### Low-level Methods

SDK convenience methods (`upload_file`, `create_from_huggingface`, `run`, `wait_for_completion`, `download`) delegate to:
- `datasets.create`, `datasets.get`, `datasets.get_status`, `datasets.list`, `datasets.download`, `datasets.publish`, `datasets.run`, `datasets.get_evaluation`
- `datasets.upload.initiate`, `datasets.upload.complete`, `datasets.upload.complete_by_id`

### Config

```python
client = Adaption(max_retries=0, timeout=20.0)
# Or per-request:
client.with_options(max_retries=5).datasets.get("id")
```

---

## Guides Summary

### Evaluating Dataset Quality
- `datasets.get_evaluation(dataset_id)` → full quality metrics
- `datasets.get(dataset_id)` → `evaluation_summary` for compact view
- Poll until status is `succeeded`/`failed`/`skipped`

### Mitigating Hallucinations
- Set `brand_controls={"hallucination_mitigation": True}` on `datasets.run`

### Reasoning Traces
- Set `recipe_specification={"recipes": {"reasoning_traces": True}}` on `datasets.run`

### Brand Controls
- `length`: minimal | concise | detailed | extensive
- `safety_categories`: list of category names
- `blueprint`: freeform system prompt string

### Processing Large Datasets
- `job_specification={"max_rows": 500}` to subsample
- Combine with `estimate=True` for cost quote

### Column Selection
- Required: `prompt` or `completion` column
- `context`: list of columns for RAG-style data
- `chat`: multi-turn conversation (mutually exclusive with prompt/completion/context)
- `image`: multimodal context column
- Cells accept plain text or chat-turn arrays

### Universal Prompts
- Web-app feature for same-instruction-on-every-row datasets
- No per-row prompt column needed

### Unstructured Documents
- PDFs, spreadsheets, slide decks, word docs
- Per-document or per-page splitting
- Maps to standard dataset for adaptation

### Applying Preferences
Three approaches (composable):
1. Universal prompt — same instruction, every row
2. Context columns — per-row supporting material
3. Blueprint (brand_controls) — global system prompt/voice
