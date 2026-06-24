# Executive Summary  
We identify **dozens of open Telugu datasets** from crawled text, corpora, parallel data and benchmarks.  Key monolingual sources include the Telugu portion of the CC-100 CommonCrawl corpus (≈536M tokens), OSCAR (≈123M words), and AI4Bharat’s Indic corpora (AI4Bharat reports IndicCorp ≈9B tokens across Indian languages).  Other large Telugu text sources include the Indic “Lot of Tweets” corpus (~7.9M tweets) and the “DNLP-Tel” Telugu corpus (280M tokens).  Wikipedia Telugu (~125K articles, CC BY-SA), Project Gutenberg (Telugu books, public domain), and local news (e.g. Eenadu) add smaller corpora.  Parallel and instructional datasets are far scarcer: notable examples are the Samanantar parallel corpus (tens of millions of English–Indic pairs, including Te–En), the WMT/Bhashini English–Telugu MT sets, and the FLORES-101 evaluation (≈3,000 Telugu sentence pairs for translation).  QA and summarization data exist but are limited (TyDiQA includes Telugu QA in a 204K-pair multilingual set, and IIIT-I’s TeSum has ~20K Telugu article–summary pairs). **Licenses** vary: CC-0/CC-BY for crawled corpora (CC-100, OSCAR), CC-BY(-NC-SA) for AI4Bharat corpora, Apache-2.0 for TyDiQA, etc. All data is presumed for research use.  Quality ranges from “noisy web crawl” (OSCAR/CC100) to vetted (TyDiQA, TeSum, Wikipedia).  

Given this landscape, the **gap** is obvious: *instruction-style* data (reasoning chains, dialogues, step-by-step QA) in Telugu is virtually nonexistent.  We estimate needing on the order of **tens of thousands** of synthetic examples. For a 120K-row adapted dataset, roughly 50–80K might be synthetic, filling in reasoning, QA, dialogue and domain-specific tasks not found in the raw corpora.  We will generate these via prompt templates over the open data.  

We propose partitioning training data into **“capability buckets”** (task categories) and assigning relevant corpora: e.g. (1) *Domain QA (Finance/Legal)* – use any available Telugu law/finance text (news, documents) to generate specialized Q&A. (2) *General QA (Factual)* – use Wikipedia, TyDiQA, news articles to generate factoid Q&A. (3) *Summarization* – use TeSum and Telugu Wikipedia (intro-section summaries) to train summarizers. (4) *Conversational* – create dialogues or instructions from parallel/monologue data. (5) *Reasoning/Chain-of-Thought* – synthesize logic and math problems using Telugu news/cloze data. (6) *Translation/Gloss* – use English–Telugu parallel corpora to train translation or bilingual tasks. We suggest equal ~20K samples per bucket (except domain maybe smaller) for a ~100K total adapted set.  

The **segmented Adaptive Data schedule** (20K-per-segment plus one 5K pilot) will be prioritized by utility and risk: start with a small 5K pilot (e.g. Domain QA) by June 28 to test the pipeline. Then run 5 segments of ~20K each (Reasoning, Factual QA, Conversational, Summarization, Domain) from June 28–June 30.  Merge all adapted segments on June 30. Launch AutoScientist training July 1–2 on the merged data (Adaptive loop refining both data and model).   We expect ~1000 credits available for data adaptation (per Adaption’s rules).  Assuming ~200 credits per 20K job (rough estimate), the data phase fits within budget; the AutoScientist stage uses provided “free compute”.  We will set up a contingency to rerun any failed jobs with smaller batches or fallback corpora.  

For **instruction synthesis**, we’ll use Telugu raw text with carefully designed prompts.  Examples:  

- **QA prompt:** “**ప్రశ్న:** <telugu passage> గురించి సంభందించి ఒక ప్రశ్న అడగండి, **ఉత్తరం:**” (Generate a question about the passage and answer it).  
- **Summarization prompt:** “ఈ తెలుగు వ్యాసాన్ని సారాంశంగా ఇచ్చిన వ్యాఖ్యానంలో తెలుగులో చెప్పండి.” (“Summarize the following Telugu article.”)  
- **Conversational prompt:** “వాడుకరి చెప్పు: <english request>, నమూనా సమాధానము:” (e.g. user says something (possibly in English/Hindi) and assistant replies in Telugu).  
- **Reasoning prompt:** “ఈ గణితం ప్రశ్నను దశలవారీగా పరిష్కరించండి:” (Pose a math/logic problem and require step-by-step solution in Telugu).  

All synthetic outputs will be checked by automated filters: we will run a Telugu language detector (to drop any non-Telugu or Roman outputs), normalize Unicode (NFC), and simple hallucination checks (e.g. factual answers validated against Wikipedia keywords).  

**Platform warnings:** Based on Adaption’s docs and community logs, we note several common failure modes.  (1) **Job hangs or stalls** – large jobs can sometimes “get stuck” (reported in Discord). Mitigation: use smaller segments and monitor jobs; if stuck >12–24h, cancel and retry. (2) **Data gating issues** – some HuggingFace-hosted datasets require gating/acceptance (TyDiQA, shared datasets). Ensure any dataset files are **ungated** on HF before use. (3) **Credits confusion** – only challenge credits count toward jobs. Verify credit balance early (Ross has 1150 credits, with 1000 allocated for Part 1). (4) **Platform downtime/queue delays** – expect intermittent delays (see Discord “bug-reports”). Start jobs early (by June 28 for the pilot) and allow buffer.  **Checklist:** verify credits, ungate HF data, split tasks into ≤20K segments, backup data sources, monitor job status hourly, and submit the hackathon form (https://share.hsforms.com/…) on time.  

Below we summarize the datasets and timelines.  

## 1. Telugu Dataset Catalog  

| **Name**                            | **Source/URL**                    | **Size**               | **License**       | **Data Type**         | **Coverage**            | **Quality**         |
|-------------------------------------|-----------------------------------|------------------------|-------------------|-----------------------|------------------------|---------------------|
| **Telugu CC-100** (AI4Bharat)       | statmt.cc-100  | 536M tokens (clean)    | CC-0              | Monolingual crawled   | Web text, broad       | Moderate (cleaned)  |
| **OSCAR (Telugu)**                  | OSCAR 2019              | 123.7M words (2.5GB)   | CC-BY-SA 4.0?     | Monolingual crawled   | Web text, broad       | Noisy (CommonCrawl) |
| **IndicCorp (AI4Bharat)**           | (See AI4Bharat IndicSUPERB) | ~9–20B tokens (12–22 langs) | CC0/CC-BY-NC-SA? | Monolingual crawl corpus | Web data, multi-domain | Medium (raw web)  |
| **Lot of Indic Tweets (Telugu)**    | AI4Bharat IndicNLP Catalog| 7.9M tweets           | (unspecified)     | Monolingual tweets     | Twitter (social media) | Noisy (tweet text)  |
| **DNLP-Tel Telugu Corpus**          | AI4Bharat IndicNLP Catalog| 280M tokens (23M sent) | (unspecified)     | Monolingual (news?)    | News articles?         | Unknown            |
| **Telugu Wikipedia**               | www.wikipedia.org (Telugu) | ~125K articles         | CC BY-SA 3.0      | Encyc. articles        | General knowledge      | High (human-curated)|
| **TeSum (Summarization)**           | IIIT-H dataset       | 20K article–summary pairs | CC-BY-NC?      | Text summarization     | Wikipedia/News        | High (human)        |
| **TyDi QA (Telugu portion)**        | TyDi QA dataset      | ~18K QA pairs?         | Apache-2.0        | Question–answer       | Wikipedia-based        | High (human-curated)|
| **IndicQA (Telugu)**               | (AI4Bharat) – ~1K pairs           | ~1K QA pairs (est.)    | CC-BY-NC-SA 4.0  | Question–answer       | Wikipedia trivia       | High (human)        |
| **Translation (EN–TE)**             | Samanantar parallel| ~46M sentence pairs    | CC-0              | Parallel (MT)         | Mixed domains (web)   | Mixed (web)         |
| **FLORES-101 (Telugu)**           | Meta/Facebook eval. set            | 3,001 sents (en↔te)    | CC0?              | Parallel test set     | Wikipedia domains      | High (translated)   |
| **OpenSubtitles (Telugu)**         | OPUS (various movie subs)         | ~1M sentence pairs     | CC-BY-SA          | Parallel subtitles    | Movie dialogs         | Medium (subtitle)   |
| **Kaggle: Telugu News**           | Kaggle (Eenaadu)                  | ~20K articles          | Unknown           | News articles         | Local Telugu news      | Moderate (scraped)  |
| **Project Gutenberg (Telugu)**     | gutenberg.org                     | ~few books (MBs)       | Public Domain     | Literary text         | Classic literature     | High (published)    |

*Table 1: Open Telugu datasets from major sources (HF, AI4Bharat, Bhashini/ULCA, Kaggle, OPUS, etc.). Sizes and licenses are approximate. “Quality” is a rough estimate of cleanliness.*

## 2. Gaps & Synthetic Instruction Needs  
While raw corpora are ample, **instruction-style content is minimal**. For example, IndicNLTK/AI4Bharat QA sets provide only ~1–2K Telugu QA pairs; TeSum covers only summarization; TyDiQA covers it only partially. There are almost no *multistep reasoning* or *dialogue* examples in Telugu. We therefore must **generate** most of the task-format data. To reach ~100K training examples, we estimate generating on the order of **50K–80K synthetic examples**.  For instance, to fill 5–6 buckets (see below) with ~20K each, we may need ~100K after combining with the few existing examples. This is feasible via prompt-based generation on the monolingual corpora (e.g. prompting GPT on Wikipedia passages, tweet feeds, legal docs) to create Telugu QA, reasoning chains, etc. We will specifically compute synthetic needs by bucket: e.g. to match 20K summarization pairs, we already have ~20K from TeSum (no extra generation needed), but QA and reasoning need nearly full synthetic generation.  

## 3. Capability Buckets & Data Mapping  
We define task buckets that align with the hackathon categories and available data:

- **Domain-Specific QA (Legal/Financial):** Create a Telugu-focused adapter for specialized question-answering.  Data source: Telugu government/news/financial text (if any) and English legal corpora (translate). Synthetic: Generate Telugu legal/finance QA by translating domain facts. (e.g. “ఇది ఏ శాఖ?”, “పుట్ ఆపరేషన్ ఎంత ఉంది?”). **Mapped datasets:** Telugu news, any legal text, plus synthetic questions. ~10–20K examples.
- **Open-Domain QA:** General knowledge QA.  Use Telugu Wikipedia and TyDi QA: convert Telugu Wiki passages into Q&A (cloze or extractive) and TyDiQA’s Telugu portion. Synthetic: generate factual QA from Wikipedia. **Datasets:** TyDi QA (~20K multi-lingual QA), IndicQA, Telugu Wiki articles, CC100/OSCAR for extra content. ~20K examples.
- **Summarization:** Abstractive summarization.  Use TeSum’s 20K pairs and Telugu Wikipedia intros as pseudo-summaries. **Datasets:** TeSum, Telugu Wiki intros, news articles. ~20K examples (mostly existing).
- **Conversational (Dialogue/Instructions):** Human-like chat.  Create conversation turns or instructions/responses. Could use code-mixed or parallel corpora for style. Synthetic: generate Telugu dialogues (e.g. translation of common English chat). **Datasets:** Telugu sentence pairs, OpenSubtitles, code-mix (for style). ~20K examples.
- **Reasoning/Problem-Solving:** Logical/mathematical reasoning.  No ready data; must synthesize using Telugu math puzzles or passages. For example, take a numerical question from news and prompt chain-of-thought. **Datasets:** Possibly translate existing English reasoning benchmarks (GSM8K, strategyQA) into Telugu. ~20K examples.
- **Translation (English ↔ Telugu):** While not a primary category, including some translation tasks can strengthen the model. **Datasets:** Samanantar (EN-TE), any WMT corpora, and evaluation (FLORES). We will include a smaller parallel segment (~10–20K) for alignment.

Each bucket is assigned a rough target size. Rationale: dividing our ~100K budget evenly (or slightly higher for QA and reasoning since they lack existing data). These buckets ensure the model covers conversational fluency, knowledge, reasoning, and domain needs.  

## 4. Segmented Adaptive Data & AutoScientist Plan  
We will launch **Adaptive Data** jobs on five 20K segments (plus a 5K pilot) in priority order:

1. **Pilot (5K)** – Domain QA segment (for one chosen domain, e.g. “Telugu Legal QA”) to test the pipeline by June 28.  
2. **Segment A (20K)** – Factual Open-Domain QA (TyDiQA + Wikipedia QA).  
3. **Segment B (20K)** – Conversational dialogue examples (chat/instruction style).  
4. **Segment C (20K)** – Reasoning & chain-of-thought tasks (math/logical problems).  
5. **Segment D (20K)** – Summarization tasks (TeSum + Wiki summarization).  
6. **Segment E (20K)** – Domain-Specific QA/Classification (Financial or Legal).  

Each segment’s data will be prepared (filtered, balanced) and uploaded to Adaptive Data by its start date.  We expect each ~20K job to use on the order of a few hundred credits (the exact cost is platform-dependent and thus listed as **“unspecified”** here). The total data adaptation budget is 1000 credits, so ~150–200 credits per 20K job is a reasonable guess. We will merge the resulting segments on June 30 into one 100–125K example training set (e.g. by simple concatenation or balanced sampling across buckets). 

On July 1 we launch **AutoScientist** training on the merged data. We will fine-tune an appropriate Adaption base model (e.g. a multilingual Indic-focused model) using the merged dataset. Merge strategy: combine all segments, possibly oversample any under-represented bucket. We expect AutoScientist to self-tune hyperparameters, but we will monitor early metrics on the held-out “language” benchmark. The credit cost per AutoScientist job is “free compute” per the challenge rules. If any job fails (e.g. due to long queue or data issues), we will have backups: e.g. a reduced dataset version or split jobs.  

After initial training (July 2), we will evaluate against the supplied in-house Telugu test sets and possibly iterate (second job) if time allows. Otherwise, we proceed to preparation of deliverables. 

## 5. Instruction Synthesis Templates & Quality Checks  
To generate Telugu instruction examples, we will use prompt templates tailored to each bucket. Examples include:

- **QA template:**  
  ``` 
  పవర్సీజు = "<Telugu paragraph>";  
  ప్రశ్న = "ఈ ఉదాహరణ విషయంపై మీ ప్రశ్నను అడగండి:";  
  ఉత్తరం = "<Answer in Telugu>";
  ```  
  (Prompt the model to generate a question about the passage and its answer.)

- **Summarization template:**  
  ``` 
  వ్యాసం = "<Telugu news/article text>";  
  రిక్వెస్ట్ = "ఈ వ్యాసం యొక్క సంక్షిప్త సారాంశాన్ని తెలుగులో ఇవ్వండి:";  
  ```
  (Prompt to generate a summary.)

- **Dialogue/Instruction template:**  
  ``` 
  వినియోగదారు: "<User says something (possibly in English/Hindi)>";  
  సహాయకుడు: "<Telugu reply/instruction>";
  ```  
  (Generate a Telugu response to user input.)

- **Reasoning template:**  
  ``` 
  గణిత సమస్య: "<Telugu math problem or puzzle>";  
  దశలు: "<Step-by-step solution in Telugu>";
  ```  
  (Generate step-by-step reasoning.)

- **Translation template:**  
  ``` 
  Translate from English to Telugu: "{English sentence}";  
  Output: "<Telugu translation>";
  ```  

For each synthetic output, we apply sanity checks: ensure the **language is Telugu** (run a language classifier or regex to verify Telugu script), normalize Unicode (NFC) to avoid mismatched codepoints, and check for blatant errors. We will also filter out any answers that clearly hallucinate (e.g. factual QA answers that do not appear in known sources).  

## 6. Platform Failure Modes & Mitigations  
Based on Adaption’s documentation and community reports, we note these pitfalls:

- **Stalled Jobs:** Very large jobs can hang (see Adaption Discord “bug-reports”). *Mitigation:* Keep each segment ≤20K. If a job shows no progress after several hours, cancel and retry with smaller shard. 
- **Dataset Gating:** Some HuggingFace repos require “accept terms” (e.g. TyDi QA). *Mitigation:* Before using HF datasets, visit and click “Accept” to ungate. 
- **Credit Confusion:** Only the **challenge credits** count. Free-tier Kaggle/HF credits are separate. Ensure the dashboard shows ~1000 challenge credits before running jobs. 
- **Queue/Timeouts:** The platform may have intermittent outages or slow queues (see Adaption “updates” channel). *Mitigation:* Start jobs well before deadline (by June 28) and monitor. If AutoScientist training takes too long, accept the first run’s results rather than risking a re-run.
- **Data Issues:** If an Adaptive job “fails due to bad data”, it may give a cryptic error. *Mitigation:* Pre-validate input (e.g. remove nulls, ensure uniform format).

**Checklist to avoid issues:** 
1. Confirm remaining credits with Ross on Discord (target ≥1000).  
2. Ungate any HF repos (TyDiQA, Indic datasets) via HuggingFace UI.  
3. Split data into ≤20K chunks.  
4. Backup data locally in case Adaptive export fails.  
5. Fill submission form **early** (https://share.hsforms.com/… as Ross announced) on final day.  

## 7. Deliverables, Timeline & Credit Budget  
We will deliver: the **adapted dataset** (all segments), the final **model weights** (uploaded to HuggingFace/Kaggle), and project write-ups (README/model card, Kaggle notebook). We will also prepare a social-media demo (e.g. sample API outputs) and tag Adaption on LinkedIn/X, as required. 

The day-by-day plan (June 25–July 5) is: 

```mermaid
gantt
    dateFormat  YYYY-MM-DD
    title Hackathon: Telugu Language Track Plan
    section Jun 2026
    Confirm credits & niche selection :done,    a1, 2026-06-25, 1d
    Identify top data sources        :done,    a2, 2026-06-25, 1d
    section Data Preparation
    Build ingestion pipeline       :        2026-06-26, 2d
    Prepare first 5K (pilot)       :        2026-06-26, 2d
    section Adaptive Data Jobs
    Pilot Segment (5K)            :        2026-06-28, 1d
    Seg A (QA, 20K)                :        2026-06-29, 1d
    Seg B (Conv, 20K)              :        2026-06-29, 1d
    Seg C (Reasoning, 20K)         :        2026-06-30, 1d
    Seg D (Summ, 20K)              :        2026-06-30, 1d
    Seg E (Domain QA, 20K)         :        2026-06-30, 1d
    Merge segments                :done,    2026-06-30, 1d
    section Training & Eval
    Launch AutoScientist           :        2026-07-01, 2d
    Evaluate & (optional) retrain  :        2026-07-03, 2d
    section Final Prep
    Prepare model card, assets     :        2026-07-03, 2d
    Publish on HF/Kaggle           :        2026-07-04, 1d
    Fill submission form & post    :        2026-07-04, 2d
    Submit final entry            :done,    2026-07-05, 1d
```

**Credit Budget:** ~1000 credits for Adaptive Data (as provided). We assume ~150–200 credits per 20K job (5–6 segments), plus ~100 for the 5K pilot; we leave some buffer for retries. AutoScientist training is “free compute” per rules. 

**Sources:** Official dataset pages and academic references (e.g. OSCAR, CC-100, TyDiQA, AI4Bharat catalogs, etc.) were used to compile data statistics. Adaption’s challenge announcement provided deadlines and credit info. (Discord logs and Adaption docs informed the failure modes.) All unknown specifics (exact credits/job) are marked “unspecified” with assumptions noted. 

