# Adaption Labs Platform UI Flow & Image Analysis

This document provides a complete description of the step-by-step UI screens and workflows captured in the `ui steps` screenshots. This serves as a reference for all platform settings, quality metrics, and training hyperparameters, allowing the agent to bypass repeated visual analysis of the original images.

---

## Part 1: Dataset Ingestion & Quality Adaptation (Adaptive Data)

### 1. Welcome & Project Selection (`Screenshot 2026-06-26 000343.png`)
* **Page:** Welcome page (`adaptionlabs.ai/app?tab=build`) for user **Golla Narendar**.
* **Options:**
  1. **Adapt my data:** Dynamic data adaptation to improve quality (leads to the dataset creation questionnaire).
  2. **AutoScientist (BETA+):** Automated system to train models on the adapted data.

### 2. Dataset Objective (`Screenshot 2026-06-26 000649.png`)
* **Question:** *"What type of training datasets do you want to build?"*
* **Selected Option:** **Instruction dataset** (prompts and expected completions for Supervised Fine-Tuning/SFT) vs. **Preference pairs** (chosen/rejected pairs for DPO/RLHF).

### 3. Dataset Size Expansion Choice (`Screenshot 2026-06-26 000735.png`)
* **Question:** *"How would you like to expand the size of your dataset?"*
* **Selected Option:** **Translate** (expand coverage up to 242 languages) vs. **Localize** (localize to specific country/language settings).

### 4. Brand Guidelines / Global Constraints (`Screenshot 2026-06-26 000817.png`)
* **Question:** *"Do you want to add brand guidelines or global constraints?"*
* **Options:** **Yes** (to add tone, length, or safety rules) or **No** (heavily recommended if unsure).

### 5. Column Mapping (`Screenshot 2026-06-26 000907.png`)
* **Page:** `choose what data to evolve` (`.../mapping`)
* **Configuration:**
  * **Prompt column:** Mapped to `instruction`
  * **Context column:** Mapped to `input`
  * **Completion column:** Mapped to `output`
* **Data Preview:** Shows a preview of Telugu rows from the `TyDi QA (Telugu)` dataset.

### 6. Initial Data Evaluation (`Screenshot 2026-06-26 001014.png`)
* **Page:** `Data evaluation` (`.../data-diagnosis`)
* **Dataset name:** `telugu_qa_andhra_facts`
* **Stats:** Size = 2,000 rows, Avg prompt length = 6.6 words, Avg completion length = 1.6 words.
* **Diagnosis:** **Grade D** (very poor), Quality Score = **5 out of 10**, Percentile = **6.9%** (meaning 93.1% of geography datasets perform better).

### 7. Recipe Calibration (`Screenshot 2026-06-26 001104.png`)
* **Page:** `Let's start adapting` (`.../recipes`)
* **Toggles:**
  * **Prompt Rephrase:** **ON**
  * **Prompt Deduplication:** **ON**
  * **Prompt Metadata Injection:** **ON**
  * **House Special:** **ON**
  * **Reasoning traces:** **OFF** (in this screen)
  * **Hallucination mitigation:** **OFF**

### 8. Localization Expansion (`Screenshot 2026-06-26 001213.png` & `001259.png`)
* **Page:** `Grow your dataset` (`.../grow`)
* **Settings:**
  * Selected Country: **India (Telugu)**
  * Percentage to Localize: **10%**
  * Expansion warning: Expands dataset size by **1.10x** (increases credits consumed).

### 9. Credit Summary & Launch (`Screenshot 2026-06-26 001346.png`)
* **Page:** `Golla Narendar, let's launch your data adaption recipe` (`.../summary`)
* **Stats:**
  * Current Balance: **1,150 Credits**
  * Dataset Cost: **40 Credits**
  * Row Expansion: 2,000 input rows expands to **4,000 rows**.

---

## Part 2: Monitoring & Completed Adaptation Results

### 1. Job Launch Status (`Screenshot 2026-06-26 010357.png` & `010913.png`)
* **Page:** `My data` (`adaptionlabs.ai/app/datasets`)
* **State:** `telugu_qa_andhra_facts` dataset shows **100%** progress with a **Job Launched** status badge.

### 2. Measure / Quality Improvement (`Screenshot 2026-06-26 011020.png`)
* **Page:** Dataset **Measure** page
* **Enhancement Delta:** **66.0% relative improvement**
  * **Before:** Quality Score = **5.0** (Grade D, Percentile 6.9)
  * **After:** Quality Score = **8.3** (Grade B, Percentile 17.8)
  * **Dataset ID:** `3bf5aeae-b485-4049-a3c4-ecbf02ed6fa7`

### 3. View / Side-by-Side Comparison (`Screenshot 2026-06-26 011035.png`)
* **Page:** Dataset **View** page
* Shows side-by-side comparison of:
  * **Original Prompt:** Simple Telugu question.
  * **Original Completion:** Short, simple factual answer.
  * **Enhanced Prompt:** Rephrased prompt with clear instructions (e.g. *"కింది ఇవ్వబడిన సమాచారాన్ని జాగ్రత్తగా చదవండి..."*).
  * **Enhanced Completion:** Explanatory Telugu answer.
  * **Enhanced Completion Reasoning:** Chain-of-Thought reasoning written in English.

### 4. Share & API Tabs (`Screenshot 2026-06-26 011052.png` & `011115.png`)
* **Share tab:** Download button (JSON/JSONL/CSV/Parquet), HuggingFace/Kaggle connectors.
* **API tab:** Complete cURL commands to initiate uploads, complete uploads, and poll status via terminal.

---

## Part 3: AutoScientist Model Training Flow

### 1. Training Landing (`Screenshot 2026-06-26 011102.png`)
* **Page:** **AutoScientist** tab
* Button: **Train** (starts the model training configuration).

### 2. Model Size constraints (`Screenshot 2026-06-26 011434.png`)
* **Question:** *"Do you have size constraints for the model you want to train?"*
* **Selected Option:** **All sizes** (targets best possible results, routes to the `gpt-oss-120b` model) vs. **Tiny AutoScientist** (restricted to models under 10B).

### 3. Column Selection for Training (`Screenshot 2026-06-26 011506.png` & `011636.png`)
* **Page:** `Select columns for training` (`.../columns`)
* **Mapping:**
  * **Prompt column:** Mapped to `Enhanced prompt`
  * **Completion column:** Mapped to `Enhanced completion`
  * **Reasoning trace column:** Mapped to `Reasoning trace`

### 4. Data Augmentation / Data Points Threshold (`Screenshot 2026-06-26 011712.png`)
* **Warning:** *"You have less than 20,000 datapoints. Our research shows training with more than 20,000 datapoints leads to a gain of +16 points in win-rate improvements."*
* **Setting:** Slider allows adding synthetic domain datapoints (shows adding 5,618 datapoints for 57 credits to get 8,128 rows).

### 5. Training Recipe & Hyperparameters (`Screenshot 2026-06-26 011805.png` & `011811.png`)
* **Page:** `We have computed the following recipe based upon your data to optimize performance`
* **Computed Parameters:**
  * **Algorithm:** `LoRA`
  * **Model Name:** `openai/gpt-oss-120b`
  * **Epochs:** `1`
  * **Rank of LoRA:** `8`
  * **Alpha:** `8`
  * **Target Layers:** `q_proj,v_proj`
  * **Scheduler/Optimizer:** `cosine`
  * **Warmup Ratio:** `0.1`
  * **Gradient Clipping:** `2`
