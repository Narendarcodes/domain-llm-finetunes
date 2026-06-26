# Discord Hackathon Insights & Core Information

> [!NOTE]
> This document compiles official updates, FAQs, team member advice, and discussions regarding training recipes and language tasks (specifically Telugu).

## Channel: #⚖️︱adapted-weights

### **Asad Ullah Dogar** (2026/06/12 02:21)
> 📈 Financial Forensic Auditor Model, AutoScientist Challenge 2026 · Finance CategoryFine-tuned gpt-oss-20b on a highly adapted corporate disclosures and accounting dataset to enforce strict multi-step mathematical reasoning chains over dense financial sheets and 10-K files.Results:→ Adaptive Data: quality score 4.0 → 9.4 (+135.0% relative improvement)→ Dataset grade: D → A · percentile 6.8 → 33.0→ Win rate: base 57% vs adapted 43%→ LoRA r=8, alpha=8, targets: q_proj/v_proj→ Examples: 27,172 total rows (19,502 financial steps + 7,696 general alignment)What makes this different:Standard LLMs routinely fail when parsing complex financial statements because they try to predict answers in a single token pass, leading to math errors or value hallucinations. This adapter restructures inputs to think like a forensic accountant, breaking the calculation into explicit, isolated programmatic blocks: Extract Data → Calculate Step-by-Step → Cross-Reference & Verify Output.Honest finding:The raw financial data started at a Grade D baseline, standard corporate question-answering formats simply do not provide enough granular arithmetic context for an LLM to accurately ground its computations. Applying deep reasoning traces and verification loops directly within the dataset completely eliminated calculation drifts. While the base model edges out on general conversational preference (57% win rate), this adapter fundamentally shifts the model's accuracy and behavior on multi-step financial logic.Artifacts (all public):Model HF — https://huggingface.co/asadullahdogarr/gpt-oss-20b-financial-forensic-auditorDataset HF — https://huggingface.co/datasets/asadullahdogarr/adaption-financial-reasoning-stepsDataset Kaggle — https://www.kaggle.com/datasets/asadullahdogar/financial-reasoning-stepsCategory: Finance · Part 1 submission— Asad Ullah DogarPowered by Adaptive Data — Adaption Labs
> We’re on a journey to advance and democratize artificial intelligence through open source and open science.
> We’re on a journey to advance and democratize artificial intelligence through open source and open science.
> Multi-step financial reasoning and forensic arithmetic traces for 10-K analysis.

---

### **Mabera** (2026/06/13 16:29)
> 🌍 Nigeria Malaria Health Model — AutoScientist Challenge 2026 · Healthcare CategoryFine-tuned Llama 3.3 70B on Nigeria DHS malaria health data (2010–2021) using AutoScientist. The model predicts and explains malaria prevalence risk from ITN coverage, immunization rates and child mortality indicators across Nigeria.Results:→ Adaptive Data: quality score 3.0 → 7.9 (+163.3% relative improvement)→ Dataset grade: D → B · percentile 1.5 → 11.8→ Win rate: 65% adapted vs 35% base model→ LoRA r=16, alpha=32, all-linear, 1 epoch→ Languages: English, Hausa, Yoruba, FrenchWhat makes this different:Nigeria carries the world's largest malaria burden yet almost no AI model is trained on Nigerian epidemiological data. This adapter was built by a Licensed Environmental Health Officer from Abuja who works with this data professionally. The key finding is alarming — malaria rose from 36.2% in 2018 back to 39.6% in 2021 despite increased ITN coverage, signaling a sustained gap that AI can help identify and address.Artifacts (all public):🤗 Model — https://huggingface.co/mabera/nigeria-malaria-health-model📊 Dataset HF — https://huggingface.co/datasets/mabera/nigeria-malaria-health-dataset📦 Dataset Kaggle — https://www.kaggle.com/datasets/yunusahusseinadeiza/nigeria-malaria-risk-model-prevalence-predictionThis is my second submission alongside the Nigeria WASH Risk Model. Together they build a picture of the environmental and epidemiological health crisis facing Nigerian communities.Category: Healthcare · Part 1 submission— Hussein Adeiza (@Mabera) · Licensed Environmental Health Officer, Abuja Nigeria 🇳🇬Powered by Adaptive Data — Adaption Labs 🙏
> We’re on a journey to advance and democratize artificial intelligence through open source and open science.
> We’re on a journey to advance and democratize artificial intelligence through open source and open science.
> Predicting malaria prevalence from ITN coverage & child health indicators | NG

---

### **Shayekh** (2026/06/14 15:34)
> Hii ! I have trained a text summarization model for Kazakh (Kazakhstan).Adapted Data (20k): https://huggingface.co/datasets/shayekh/kazakh-news-summarization-20k-adaptedModel (LoRA): https://huggingface.co/shayekh/kazakh-summarization-Llama-3.2-3B-InstructDemo: https://huggingface.co/spaces/build-small-hackathon/kazakh-summarization-TinyAutoScientistData Metrics: 340% relative improvementModel Metrics: 92% win rateBase Model: Llama-3.2-3B-Instruct (LoRA)

---

### **Shayekh** (2026/06/14 18:01)
> ## Summary Ratings - Claude Sonnet 4.6### 🔴 Base Llama 3.2 3B — 2/10**Critical failures:**- **Wrong language** — output is in Russian, but the input and expected output should be in Kazakh- **Factual hallucination** — calls Astana the capital of *Kyrgyzstan*, not Kazakhstan (a serious geographic error)- **Mixed script/language artifacts** — English words like "ambitious" and "beautification" slip in mid-sentence- Content is loosely related but bloated and unfocused---### 🟢 KazSumm LoRA (Fine-tuned) — 8/10**Strengths:**- **Correct language** — output is in Kazakh, matching the input- **Factually accurate** — correctly identifies Astana, population (1.3M), infrastructure developments, EXPO-2017 legacy, IT parks, etc.- **Concise & coherent** — condenses 3 paragraphs into a tight, readable summary- **Preserves key points** — transport system, green areas program, innovation hub trajectory**Minor weaknesses:**- Slightly choppy sentence transitions- Could better unify the three themes into a smoother narrative flow---### VerdictThe LoRA fine-tuning makes an enormous difference — the base model is essentially unusable for this task (wrong language + hallucinated facts), while the fine-tuned model performs well as a practical summarizer. This is a strong result for a 3B parameter model.

---

### **DAN 💀** (2026/06/15 22:12)
> **Introduction**ClinicalReason-8K is a specialised adaptive dataset hosted on the Adaption Labs platform under the name `clinical_reasoning_cases`. It comprises 8 complex medical case rows structured as prompt-completion pairs, spanning cardiology, endocrinology, respiratory medicine, neurology, oncology, immunology, otology, and urology. Each case features a structured reasoning trace, CRITICAL safety markers, evidence-grounded recommendations citing named trials, and a standardised Do Not Proceed Without Closing protocol. All recommendations are grounded in ESC, NICE, GOLD, AHA, and ESMO guidelines current to 2024, purpose-built for AutoScientist fine-tuning on the Adaption Labs platform. The dataset is available on [Kaggle](https://www.kaggle.com/datasets/muhammadazfarhashmi/adaption-clinical-reasoning-cases) and on [Adaption Labs]https://adaptionlabs.ai/app/dataset/ca86bb1e-de3d-436a-9e50-8a735cc8099f?tab=measurehttps://huggingface.co/datasets/Azfarhashmi/adaption-clinical-reasoning-cases-v1After Adaptation- The original text scored **82** and the adaptive text scored **94**, reflecting a **4.4% relative improvement** in overall quality.- The **Grade held at A** before and after, confirming strong baseline quality that was further refined through adaptation.- The **Percentile rank jumped from 33.0 to 57.7**, moving the model from the lower third to above the median across all evaluated models.- **Win Rates improved from 57 to 83**, demonstrating the fine-tuned model substantially outperforms the base model on clinical reasoning tasks.- The **Loss curve** showed smooth convergence with training and validation loss closely tracking each other, indicating minimal overfitting.- The **Learning Rate** followed a standard warm-up and decay schedule, tapering over approximately 60 training steps. The fine-tuned model was saved as `adaption_llama_4_scout_17b_16f_clinical_reasoning_cases_0d575048`
> Healthcare_measures6
> Adaption is a private workspace for adaptive data and AI workflows. Sign in to continue.
> We’re on a journey to advance and democratize artificial intelligence through open source and open science.

---

### **Asad Ullah Dogar** (2026/06/16 02:30)
> AutoScientist Challenge Submission: ClauseGuard Legal AuditHey everyone! Here is my official submission for the AutoScientist Challenge. I have fully open-sourced my fine-tuned model and dataset designed for commercial contract analysis and risk assessment.Honest Findings from the Build:The Data is Everything: Curating 17,962 rows of SEC contracts was tedious, but ensuring the text was unfragmented and sentence-bounded was critical. The dataset maintained an 'A' grade (9.9/10) through the Adaption platform.The Reality of Hallucinations: Getting an LLM to reliably extract clauses, assign granular risk tiers, and generate plain-prose summaries without hallucinating requires incredibly strict, deterministic prompting.The Results: I trained a LoRA adapter on openai/gpt-oss-20b. We achieved a 42% win rate against the raw base model. While it is not flawless, this SFT alignment makes it vastly superior to the base model for grounded, multi-step legal reasoning.Everything is public under Apache 2.0 for the community to benchmark, critique, and build upon.📦 Model Weights (LoRA): https://huggingface.co/asadullahdogarr/ClauseGuard-Legal-Audit📊 Kaggle Dataset (9.38 Usability): https://www.kaggle.com/datasets/asadullahdogar/clauseguard-legal-audit-sft-v1-0🗄️ Hugging Face Dataset: https://huggingface.co/datasets/asadullahdogarr/adaption-clauseguard-legal-audit-sft-v1-0Would love any honest feedback if you pull the weights or dig into the data grid!
> We’re on a journey to advance and democratize artificial intelligence through open source and open science.
> 17k+ premium instruction-tuning records for legal contract analysis.
> We’re on a journey to advance and democratize artificial intelligence through open source and open science.

---

### **Mabera** (2026/06/18 08:39)
> Thanks, Benjamin. Good question on both fronts.On combining datasets, I built each one separately on Adaption rather than merging them into a single training run. Each went through its own Adaptive Data pipeline with different recipes. For example the multilingual one used Localize instead of Translate since it already had Hausa, Yoruba and Igbo content, and the poverty one used House Special. I haven't tried combining them into one merged dataset yet, but that is a great next step. A single model that handles WASH, malaria and poverty together with Nigerian language support built in would be really powerful.On general healthcare benchmarks, I haven't run these against standard ones like MedQA or PubMedQA. They were fine-tuned narrowly on Nigerian DHS survey data and the Adaption win rate evals, not on broad medical knowledge, so I would expect them to underperform a general clinical model on textbook medical questions while doing better on Nigeria specific public health framing. That is actually something I would like to test properly. Would be useful to know how much general capability the LoRA adapters retain versus how narrowly they specialized on the Nigerian context

---

### **Asad Ullah Dogar** (2026/06/18 20:37)
> Submission for the AutoScientist Challenge (Healthcare Category)Project Title: gemma-3-4b-it-neglected-tropical-diseasesThe Problem Solved:Medical data in off-grid or rural clinics is rarely clean or structured. It typically consists of a volatile mix of unparsed environmental telemetry, synthetic sensor errors, and code-mixed triage notes (e.g., mixing regional languages like Urdu with English clinical terms). Foundational LLMs frequently hallucinate or fail when processing this level of data noise.The Solution:I fine-tuned a parameter-efficient LoRA adapter using a sub-10B parameter architecture. The model is optimized to run completely offline on standard consumer hardware, enabling field clinicians to extract structured reasoning and verified diagnostic justifications without relying on a cloud connection to manage Neglected Tropical Diseases like Malaria, Dengue, Trachoma, and Buruli ulcer.Key Benchmarks:Data Usability: Lifted the baseline dataset alignment from a usability score of 2.0/10 (Grade E) up to 8.6/10 (Grade B), representing a 330% relative improvement.Robustness: Achieved a 52% win rate against the 48% baseline foundational model when evaluated on highly noisy, adversarial clinical holdout contexts.Links to Models and Datasets:Hugging Face Model Hub:https://huggingface.co/asadullahdogarr/gemma-3-4b-it-neglected-tropical-diseasesHugging Face Dataset Hub:https://huggingface.co/datasets/asadullahdogarr/adaption-neglected-tropical-diseasesKaggle Model Hub:https://www.kaggle.com/models/asadullahdogar/gemma-3-4b-it-neglected-tropical-diseasesKaggle Dataset Hub:https://www.kaggle.com/datasets/asadullahdogar/neglected-tropical-diseases
> We’re on a journey to advance and democratize artificial intelligence through open source and open science.
> We’re on a journey to advance and democratize artificial intelligence through open source and open science.
> Edge-deployable LoRA adapter for unstructured Neglected Tropical Disease triage, multilingual parsing, and clinical data structuring.
> Adversarial, multilingual clinical dataset for training edge-deployable.

---

### **Mabera** (2026/06/20 19:53)
> 🌍 Africa Development Risk Index Model — AutoScientist Challenge 2026 · Marketing CategoryFine-tuned Gemma 3 1B on a product positioning dataset using AutoScientist. This one's different from my earlier submissions, it's a product pitch, not just a domain dataset.The idea: combine three models already built in this challenge, the Nigeria WASH Risk Model, Nigeria Malaria Health Model, Nigeria Poverty Prediction Model and Africa Environmental Law Model, into one composite Africa Development Risk Index covering Health Risk, Economic Risk and Legal Complexity in a single score per state or country.Results:→ Adaptive Data: quality score 6.0 → 9.0 (+50.0% relative improvement)→ Dataset grade: C → A · percentile 7.5 → 33.0→ Win rate: 57% adapted vs 43% base model→ House Special + Reasoning Traces + Hallucination mitigation→ Languages: English, Hausa, Yoruba, FrenchWhat makes this different:NGOs, investors, governments and startups working in Africa usually consult fragmented, siloed data, health ministries, finance ministries, environmental regulators, with no single connected view. This dataset documents how 8 real audiences, NGO directors, impact investors, government analysts, compliance officers, researchers, founders, journalists and microfinance institutions, would actually use a unified score in practice.You can try the live composite calculator now, pick any Nigerian state and African country and get an instant Health + Economic + Legal Complexity score.Artifacts (all public):🤗 Model — https://huggingface.co/mabera/africa-development-risk-index-model📊 Dataset HF — https://huggingface.co/datasets/mabera/africa-development-risk-index-dataset📦 Dataset Kaggle — https://www.kaggle.com/datasets/yunusahusseinadeiza/africa-development-risk-index-marketing-dataset🚀 Live demo — https://huggingface.co/spaces/mabera/nigeria-health-ai-demoThis is my 6th submission, and it's built on top of the previous five rather than starting from scratch.Category: Marketing · Part 1 submission— Hussein Adeiza (@Mabera) · Licensed Environmental Health Officer, Abuja Nigeria 🇳🇬Powered by Adaptive Data — Adaption Labs 🙏
> We’re on a journey to advance and democratize artificial intelligence through open source and open science.
> We’re on a journey to advance and democratize artificial intelligence through open source and open science.
> Product positioning Q&A for a cross-domain Africa risk index across 8 audiences
> This app lets you enter simple numbers (like water access, sanitation rates, ITN coverage, or state name) and instantly get a risk score and clear advice for child diarrhea, malaria or poverty. You...

---

### **DAN 💀** (2026/06/20 21:19)
> **Marketing Strategy — Dataset Overview**- Dataset name: `Marketing strategy`. Contains prompt-completion pairs of professional writing across marketing, branding, technical communication, and journalism.- Shows how to adapt tone, style, and structure for different audiences. Covers executive emails, brand guides, feature articles, and press releases.- Dataset size: 9 rows. Average prompt length 60.11 words, average completion length 534 words.- Dataset ID: `cdc9b410-f7eb-4791-ad0b-bd40674cbf4f`.---**After Adaptation**- Quality score rose from **9.0 to 9.7**, a 7.8% relative improvement.- Grade held at **A** both before and after. The dataset started strong and was refined further.- Percentile jumped from **33.0 to 57.7**, moving the model from the lower third to above the median.- Win Rates show the largest swing  ,base scored **8**, adapted scored **92**.- Trained model saved as `adaption_llama_3_3_70b_instru_marketing_strategy_d07d6287`. Weights export and AutoScientist Config are available.- Loss curve shows steady convergence over ~150 steps. Training and validation loss track closely, indicating minimal overfitting.- Learning Rate followed a standard warm-up-then-decay schedule. It peaked early and tapered smoothly to near-zero.- Gradient Norm spiked sharply in the first ~20 steps, then a smaller spike near step 60. It stabilized into a low, steady range afterward.https://www.kaggle.com/datasets/muhammadazfarhashmi/adaption-marketing-strategyhttps://huggingface.co/datasets/Azfarhashmi/adaption-marketing-strategyhttps://adaptionlabs.ai/app/dataset/cdc9b410-f7eb-4791-ad0b-bd40674cbf4f?tab=measure
> Writingedition_marketing
> We’re on a journey to advance and democratize artificial intelligence through open source and open science.
> Adaption is a private workspace for adaptive data and AI workflows. Sign in to continue.

---

### **Vinod** (2026/06/21 20:21)
> Hey all 👋 Sharing my Part 1 submission for the AutoScientist Challenge - marketing category.**The approach**: a synthetic generator for marketing analytics QA that's verified by construction, the answers and the reasoning traces are exact by design rather than recovered after the fact. Thirteen reasoning types, six figure families,  everything gated by a validator before it scales. There's also an "unanswerable -> abstain" class to train against producing numbers that aren't there.Adapted Llama-3.2-3B hit an 88% win rate vs its base. Artifacts:📊 Dataset - https://huggingface.co/datasets/vinod-anbalagan/adaption-marketing-spend-revenue-qa🤖 Model - https://huggingface.co/vinod-anbalagan/Llama-3.2-3B-marketing-spend-revenue-qa✍️ Write-up - https://substack.com/@vinodanbalagan/note/p-202899233?utm_source=notes-share-action&r=g5tzaKaggle - https://www.kaggle.com/datasets/vinodanbalagan/adaption-marketing-spend-revenue-qa Kaggle - https://www.kaggle.com/models/vinodanbalagan/llama-3-2-3b-marketing-spend-and-revenue-qa-loraReally enjoying the challenge - thanks to Sara, Sudip & the whole team. On to Part 2 (data-viz) 🚀
> We’re on a journey to advance and democratize artificial intelligence through open source and open science.
> We’re on a journey to advance and democratize artificial intelligence through open source and open science.
> What I learned building synthetic reasoning data for the AutoScientist Challenge.
> A synthetic, table-grounded question-answering dataset for marketing analytics
> A LoRA adapter for meta-llama/Llama-3.2-3B-Instruct, fine-tuned for marketing-analytics question answering: reading values from marketing reports (spend, revenue, conversions, funnels), multi-step numeric reasoning over tables, and abstaining when a figur

---

### **sueshi** (2026/06/23 04:46)
> Marketing Copywriting Mixtral Model V2 ⋆ AutoScientist Challenge ⋆ Marketing CategoryHi everyone! I'd love to share improved Marketing-Mixtral-8x7B-v2, a fine-tuned Mixtral-8x7B-Instruct-v0.1 for marketing copy generation across five real tasks: ad copy, email  campaigns, product descriptions, brand voice rewriting, and campaign data insights, trained on my extended 8K dataset!Results:✦ Win rate: 17% → 83% (+388% relative improvement) 🥹 Learning: Quality and task balance enhance both data quality and model win rate. Adding reasoning traces confuses my model and lead to poor performance.Submissions:Kaggle Model: https://www.kaggle.com/models/suehuynh/marketing-mixtral-8x7b-v2HuggingFace Model: https://huggingface.co/suehuynh/Marketing-Mixtral-8x7B-v2Category: Marketing ♡ Part 1 Submission by Sue HuynhPowered by Adaptive Data + AutoScientist by Adaption Labs
> Marketing-Mixtral-8x7B-v2 is a LoRA fine-tuned version of Mixtral-8x7B-Instruct-v0.1, adapted for marketing copy generation across five task types: ad/social copy, email marketing, product descriptions, brand voice rewriting, and campaign data insights.
> We’re on a journey to advance and democratize artificial intelligence through open source and open science.

---

### **Mabera** (2026/06/23 06:37)
> 🦺 Nigeria Occupational Health & Safety Law Model — AutoScientist Challenge 2026 · Legal CategoryFine-tuned gpt-oss-120b on Nigeria's occupational safety legal framework using AutoScientist.Results:→ Adaptive Data: quality score 7.0 → 7.9 (+12.9% relative improvement)→ Dataset grade: C → B · percentile 8.4 → 15.3→ Win rate: 49% adapted vs 51% base model→ House Special + Reasoning Traces + Hallucination mitigation→ Languages: English, Hausa, YorubaHonest finding: unlike my other submissions, this adapter did not clearly outperform the base model on the official win rate, landing close to a coin flip. A likely factor is the dataset's small size (10 rows) and the imbalance between short prompts and long completions, which may have given the adapter too little signal relative to an already capable 120B parameter base model. Sharing this transparently rather than only highlighting stronger results elsewhere in the challenge.Artifacts (all public):🤗 Model — https://huggingface.co/mabera/nigeria-occupational-health-law-model📊 Dataset HF — https://huggingface.co/datasets/mabera/nigeria-occupational-health-law-dataset📦 Dataset Kaggle — https://www.kaggle.com/datasets/yunusahusseinadeiza/nigeria-occupational-health-safety-law-dataset🚀 Live demo — https://huggingface.co/spaces/mabera/nigeria-health-ai-demoThis is my 8th submission, second in the Legal category alongside the Africa Environmental Law model.Category: Legal · Part 1 submission— Hussein Adeiza (@Mabera) · Licensed Environmental Health Officer, Abuja Nigeria 🇳🇬Powered by Adaptive Data — Adaption Labs 🙏
> We’re on a journey to advance and democratize artificial intelligence through open source and open science.
> We’re on a journey to advance and democratize artificial intelligence through open source and open science.
> Factories Act, ECA 2010 and NSITF compliance Q&A, cited and sourced
> Enter simple numbers about water, sanitation, mosquito‑net use, or select a Nigerian state, and the app will calculate health or poverty risk and give clear advice. You can also type a health or en...

---

### **Mansi** (2026/06/25 19:12)
> **वैद्या — Rural India Medical Dialect Intelligence Dataset ⋆ AutoScientist Challenge ⋆ Healthcare Category**Hi everyone, I built the world's first dialectal medical symptom dataset for rural India — capturing how 500 million underserved Indians actually describe illness in their local dialects, mapped to standardized medical terminology with triage decisions and ASHA worker protocols.The dataset covers 10 Indian languages including Kashmiri and Assamese — languages with zero prior medical AI representation — across 4 severity levels: LOW (home remedy), MEDIUM (PHC visit), HIGH (ASHA worker), EMERGENCY (108 ambulance).Results:✦ Adaptive Data: quality score 6.0 → 9.6 (+60% relative improvement)✦ Dataset grade: C → A✦ Percentile 12.2 → 57.7✦ Win rate: 29% → 71% (+144% relative improvement)What makes this different:Almost no medical AI dataset captures how rural Indians describe symptoms in their own dialects. "डोळे जड होणे" means dizziness in Vidarbha Marathi. Every row was validated against real dialectal usage, grounded in how patients actually speak — not translated from English medical literature.Learning:Hallucination mitigation was the single most impactful recipe for medical data — wrong medical advice is dangerous, so filtering hallucinations dramatically improved both grade and win rate. Prompt metadata injection adding dialect, language, and severity context helped the model understand regional variation significantly. The training loss curve converged smoothly from 1.45 to 0.85, with gradient norm stabilizing after step 12 — indicating clean, well-structured data.Demonstration : 🔗 www.linkedin.com/in/mansi-jadhav-770734367kaggle Dataset : https://www.kaggle.com/datasets/mansijad/adaption-india-medical-triage-safetyhttps://www.kaggle.com/datasets/mansijad/adaption-vaidya-rural-symptomshttps://www.kaggle.com/datasets/mansijad/adaption-asha-emergency-protocolshttps://www.kaggle.com/datasets/mansijad/adaption-indian-symptom-phrases

---

### **Mabera** (2026/06/27 13:43)
> 🏜️ Nigeria Desertification Analysis Model — AutoScientist Challenge 2026 · Healthcare CategoryFine-tuned Llama 3.3 70B on desertification stats from Nigeria's 11 frontline Sahel-bordering states, same raw-stats-in, expert-interpretation-out format as my Outbreak and Gas Flaring submissions.Results:→ Quality: 7.0 → 9.2 (+31.4%, Grade B→A)→ Win rate (on dataset): 73% adapted vs 27% base→ General Win Rate (unseen Science tasks): 77% adapted vs 23% base→ Languages: English, Hausa, YorubaFirst submission evaluated against the new General Win Rate feature. Scored higher on unseen tasks (77%) than on training distribution (73%), a good sign against overfitting on a 5-row source dataset.Honest disclosure: some expanded training rows included details (a tree species, a numeric estimate, a feedback-loop explanation) that don't trace to my original cited sources. Raised this at the June 25 Research Hour, confirmed as a known gap being addressed. Disclosed in the model card and live demo.Key finding: Nigeria's frontline states saw 14x more deforestation than afforestation over 25 years, and desertification kept expanding even in good-rainfall years, suggesting drivers are decoupled from climate variability.🤗 https://huggingface.co/mabera/nigeria-desertification-analysis-model📊 https://huggingface.co/datasets/mabera/nigeria-desertification-dataset🚀 https://huggingface.co/spaces/mabera/nigeria-health-ai-demo10th submission, 3rd in Healthcare. — Hussein Adeiza (@Mabera) 🇳🇬Powered by Adaptive Data — Adaption Labs 🙏
> We’re on a journey to advance and democratize artificial intelligence through open source and open science.
> We’re on a journey to advance and democratize artificial intelligence through open source and open science.
> You can enter data such as water and sanitation coverage, ITN use, or a Nigerian state’s poverty figures, and the app will calculate risk scores and give clear recommendations. It also answers heal...

---

## Channel: #❓︱autoscientist-faq

### **Ross @ Adaption [TEAM]** (2026/06/23 01:59)
> ## AutoScientist Challenge FAQ 📋 **General**> How many collaborators are allowed per team?- There is not a limit on collaborators per team. There needs to be a designated team captain. If the group wins, the team captain will be sent the prize and be in charge of distribution.**Participation & Eligibility**> Can I participate in both parts? - Yes — you can enter Part 1 and Part 2 and be eligible for prizes in both. Winners for Part 1 are announced July 13, then Part 2 kicks off July 6.> Can I submit to multiple tracks? - Yes. Prizes are awarded per track, so each submission is evaluated independently.**Compute & Credits**> I signed up but haven't received compute credits.- The 50 credits in your account are from the free tier, not the challenge. Reach out to @Ross @ Adaption if you are missing credits. **Evaluation & Scoring**> What's the baseline model? - Your model is evaluated relative to the baseline you train on, not a fixed external model. Dataset quality and held-out test set performance both factor into scoring.> Do we see the held-out test sets? - No — they're internal. Language track uses LLM-as-judge win rates against a base model on unseen tasks, scored on language competence. Other tracks follow the same principle.> Language track — what tasks specifically? - Optimize broadly for language quality rather than a single task. The judge scores on overall competence, not a specific benchmark.> Healthcare track — can we report extra metrics? - Yes, and it's encouraged. Additional clinical task metrics will be looked on favorably by judges.**Deadlines**> Blog says July 5, terms page says June 22 — which is right? - July 5 is correct. The terms page is being updated. Blog and Discord announcements take precedence.**Data & Licensing**> Is CC-BY-NC data acceptable? - Yes. Any open license that permits public release and attribution works.

---

### **Ross @ Adaption [TEAM]** (2026/06/23 02:07)
> > My dataset on Hugging Face says "Dataset is Private"- This error occurs when your a dataset is gated on Hugging Face. You should go to Hugging Face, and un-gate the dataset first. Always make sure you are inputting a dataset url.

---

## Channel: #🌏︱adaption-asia-pacific

### **Mackenzie @ Adaption [TEAM]** (2026/05/21 05:03)
> Hello @Soumedhik Bharati ! Great to have you here.

---

### **Ross @ Adaption [TEAM]** (2026/06/17 06:18)
> Thank you for the help!!! @Asad Ullah Dogar I'll note this down in my end too incase it comes back in the future 👏🏻

---

### **Ross @ Adaption [TEAM]** (2026/06/17 20:31)
> Not sure if this is the solution - are you able to test again after making the dataset public? Will do some testing on my end and get back when I can!

---

### **Ross @ Adaption [TEAM]** (2026/06/17 20:32)
> No worries at all!! How did your exams go? 😄

---

### **Ross @ Adaption [TEAM]** (2026/06/18 07:58)
> Will get back when I get insight from the team!

---

### **Asad Ullah Dogar** (2026/06/18 08:40)
> Hello APAC community,Representing Karachi, Pakistan, in this cohort, I wanted to build something that addresses a problem hitting close to home: the infrastructure divide in healthcare tech deployment. In many regional and rural field clinics across the Asia Pacific, constant cloud connectivity is a luxury, not a guarantee. This reality directly inspired my submission for the Adaption Labs AutoScientist Challenge.The ProblemFrontline healthcare workers managing Neglected Tropical Diseases like Malaria and Dengue often have to work with highly unstructured data. Clinical triage notes are frequently code-mixed, blending regional languages like Urdu with English medical terminology, while environmental telemetry logs arrive fragmented and full of sensor errors. Standard foundational large language models regularly fail or hallucinate when processing this level of adversarial noise.What I BuiltI developed gemma-3-4b-it-neglected-tropical-diseases, a parameter-efficient LoRA adapter trained to act as an offline-deployable epidemiological triage engine. Because it utilizes a lightweight, sub-10B parameter architecture, the system runs entirely locally on standard consumer laptops. This allows field clinicians to extract structured reasoning traces and reliable diagnostic justifications completely offline.The ResultsData Usability: Transformed the raw dataset alignment from a baseline score of 2.0/10 (Grade E) up to an optimized 8.6/10 (Grade B), representing a 330% relative improvement in formatting and structure.Robustness: Secured a 52% win rate against the unadapted base model when evaluated against highly volatile, noisy clinical holdout contexts.Hugging Face Hub: https://huggingface.co/asadullahdogarr/gemma-3-4b-it-neglected-tropical-diseasesKaggle Model Hub: https://www.kaggle.com/models/asadullahdogar/gemma-3-4b-it-neglected-tropical-diseases
> We’re on a journey to advance and democratize artificial intelligence through open source and open science.
> Edge-deployable LoRA adapter for unstructured Neglected Tropical Disease triage, multilingual parsing, and clinical data structuring.

---

### **Ross @ Adaption [TEAM]** (2026/06/19 07:27)
> Each team @cofin

---

### **Ross @ Adaption [TEAM]** (2026/06/19 19:06)
> Will get more information on this and get back to you 🙂

---

### **Ross @ Adaption [TEAM]** (2026/06/20 23:36)
> Are you all settled? If you haven't received credits yet dm me your email!

---

### **Ross @ Adaption [TEAM]** (2026/06/23 01:28)
> Are you still facing this error?

---

### **Ross @ Adaption [TEAM]** (2026/06/23 02:00)
> FAQ channel just added on discord for easier access #1518713251368669325. Will get that added now!

---

### **Ross @ Adaption [TEAM]** (2026/06/23 21:39)
> Theres a few countries, / provinces that aren't eligible. Funny enough the province in Canada "Quebec" (where I am from) has very strict laws for winning competitions / hackathons online. We are on the not eligible list 😂

---

### **Ross @ Adaption [TEAM]** (2026/06/24 03:06)
> One day!!

---

## Channel: #💬︱general

### **Ross @ Adaption [TEAM]** (2026/06/18 05:11)
> @Harsh Thank you for the server boosts!!! 💙

---

### **Ross @ Adaption [TEAM]** (2026/06/18 18:32)
> Hello sanket how are you? 😄

---

### **Ross @ Adaption [TEAM]** (2026/06/18 19:01)
> Glad to hear you like it! Only the start!! Will be boosting soon and getting us a custom banner too!

---

### **Ross @ Adaption [TEAM]** (2026/06/18 19:10)
> Of course, feel free to message me all your suggestions 🙌🏼

---

### **Reuben ルーベン** (2026/06/18 19:40)
> konkani is mentioned on the list i already have an exisiting konkani dataset which iam using for my project

---

### **Ross @ Adaption [TEAM]** (2026/06/18 20:47)
> Hey @hashy thanks for reaching out!!

---

### **Ross @ Adaption [TEAM]** (2026/06/18 20:47)
> You can see the rules here: https://discord.com/channels/1489364846855196814/1491823035089555516/1514330411428483144and the submission page for part 1:https://share.hsforms.com/2r5RTDl9lSrqTQmqhRhEsQwuc9yb

---

### **Ross @ Adaption [TEAM]** (2026/06/18 20:48)
> For general discussion about the AutoScientist  Challenge see this channel #1512149463278288916 @hashy

---

### **Ross @ Adaption [TEAM]** (2026/06/18 22:20)
> I had brought this up to the team earlier, this one wasn't but going forward the meetings will be recorded @Abdul

---

### **Ross @ Adaption [TEAM]** (2026/06/19 04:05)
> [Forwarded]# AutoScientist Research Challenge Hour is LIVE!Join here: meet.google.com/xkq-vrsn-xgs 👈Slide deck: https://docs.google.com/presentation/d/1Tu0jGYK6wq0gV6jDzN16rvcM4UbQ2moKdbnt-J26MCs/edit?usp=sharing 📊 @everyone

---

### **Ross @ Adaption [TEAM]** (2026/06/19 04:06)
> @Abdul @MANIFESTA You can view the slides from the AutoScientist challenge research hour here!

---

### **Ross @ Adaption [TEAM]** (2026/06/19 19:18)
> Good morning!!!! Love this

---

### **Ross @ Adaption [TEAM]** (2026/06/19 19:21)
> I will gladly drop a picture when I can 🙌🏼🙌🏼

---

### **Ross @ Adaption [TEAM]** (2026/06/19 22:28)
> Finally coffee time!!!

---

### **Ross @ Adaption [TEAM]** (2026/06/19 22:28)
> 

---

### **Ross @ Adaption [TEAM]** (2026/06/19 22:28)
> Who's next?😂 @MANIFESTA

---

### **Isabelle @ Adaption [TEAM]** (2026/06/20 20:09)
> @Aamish Ahmad can you please send me your email? Then I can issue your credits.

---

### **Ross @ Adaption [TEAM]** (2026/06/21 04:14)
> Youre all set! 😄

---

### **Ross @ Adaption [TEAM]** (2026/06/22 21:21)
> Thank you for helping direct in the right area 🫡

---

### **Ross @ Adaption [TEAM]** (2026/06/23 01:49)
> Hey @Ujjawal Bansal Sorry, I am not sure what the exact question is. How can I help?

---

### **Ross @ Adaption [TEAM]** (2026/06/24 02:42)
> Hi @Aayush 😄 Can you dm me your email?

---

### **Ross @ Adaption [TEAM]** (2026/06/24 03:29)
> Yes of course, please dm me the github ID you would like updated.

---

### **Ross @ Adaption [TEAM]** (2026/06/24 03:30)
> You are all set! 😄

---

### **Ross @ Adaption [TEAM]** (2026/06/24 18:55)
> Please dm me your email!

---

### **MANIFESTA** (2026/06/25 17:43)
> can't believe it's thursday already

---

### **Ross @ Adaption [TEAM]** (2026/06/25 21:17)
> Good morning adaption :adaption_logo:

---

### **Ross @ Adaption [TEAM]** (2026/06/25 21:32)
> We are not topping up credits after the initial 1000 for part 1.

---

### **Ross @ Adaption [TEAM]** (2026/06/25 21:32)
> I believe when part 2 commences, another 1000 will be credited.

---

### **Ross @ Adaption [TEAM]** (2026/06/25 21:33)
> Will confirm.

---

### **Ross @ Adaption [TEAM]** (2026/06/26 01:24)
> Hey @jcatanz this is automatically adjusted to your timezone: 2026-06-26T15:30:00.000Z

---

### **Ross @ Adaption [TEAM]** (2026/06/26 01:25)
> 11:30 AM ET

---

### **Ross @ Adaption [TEAM]** (2026/06/26 05:42)
> Please feel free to share it here #1490706153053618176 I would love to take a look! 😄 also have you completed the submission form?

---

### **Ross @ Adaption [TEAM]** (2026/06/26 20:30)
> Good morning everyone Happy Friday!!!

---

## Channel: #💻︱hackindia-hackathon

### **Isabelle @ Adaption [TEAM]** (2026/05/18 01:23)
> @Pranav Tiwari @Dishy these are great! thank you for sharing. Hope you are enjoying the hackathon thus far 🎉

---

### **Isabelle @ Adaption [TEAM]** (2026/05/18 05:57)
> Hi everyone- this channel is for our ongoing HackIndia hackathon! 🇮🇳 :adaption:  Welcome! please reach out to @Avneesh Aryan- HackIndia 🇮🇳 if you require any assistance. Excited to see what everyone builds! You can share your problem statement and solution. 😃

---

### **Isabelle @ Adaption [TEAM]** (2026/05/18 21:03)
> Hi @Devansh Sharma and @Afuu🌱 - Welcome! Excited to see what you build :adaption: 🙌

---

### **Sudip [Adaption] [TEAM]** (2026/05/19 02:59)
> @Amish are you able to download it through the UI, but not through the API?  I see that the dataset processed successfully.

---

### **Mansi** (2026/05/20 22:54)
> Team Name : PixelsE-mail: jadhavmanasi70@gmail.com Vaidya is an adaptive AI-powered healthcare communication platform built to address one of India’s biggest accessibility challenges , believes in solving a real world problem— the inability of millions of rural and low-literacy users to clearly communicate medical symptoms across language and dialect barriers.Our platform enables users to interact naturally in languages such as Marathi, Hindi, Gujarati, Bengali, Tamil, Telugu, Kannada, Malayalam, Punjabi, Urdu, and other regional dialects while the system intelligently interprets symptom context and conversational intent in real time.Instead of relying on static translation systems, Vaidya uses adaptive multilingual intelligence to continuously improve healthcare conversations through user interactions, correction feedback, and dialect-specific learning. We are leveraging Adaption’s infrastructure to build evolving multilingual healthcare datasets capable of processing regional symptom descriptions, ASHA-worker communication patterns, and low-resource dialect variations across Indian languages.

---

### **Riddhi** (2026/05/22 00:34)
> Name - Riddhi bathla Email ID -Riddhibathla95@gmail.com Team name - Byte CrunchersOne line on what you are building - “An adaptive AI-powered fraud intelligence platform that detects suspicious financial activity, mule accounts, and scam patterns while enabling consumers to verify risky transactions and identities before fraud occurs in your language.”"I am here through HackIndia AI Agents Hackathon 2026"Apologetic for changing the problem statement, I have already received adaptation credits...

---

### **chicha8256** (2026/05/31 15:24)
> Quick update BhashaLens | Team Chicha CoreBuilt the core multilingual offline communication and translation system for Indian languages using a hybrid AI pipeline. Currently, BhashaLens fully supports offline English ↔ Hindi and English ➡️ Marathitranslation, with a focus on accessibility, low-connectivity usage, and adaptive multilingual interactions.We faced some issues with the adaptive training data pipeline, so parts of the model were retrained and validation is almost complete.Next goal is to enable the full offline translation triangle:English ↔ Hindi, English ↔ Marathi, and Hindi ↔ Marathi in both directions.Tech stack includes Flutter, TFLite INT8 models, HuggingFace Transformers, LoRA adapters, and Gemini AI fallback support.All feedback and suggestions are appreciated! 🙌

---

### **Isabelle @ Adaption [TEAM]** (2026/06/01 18:42)
> Hi @here! 👋 The HackIndia, AI Agents hackathon closes on Monday, June 15. We have some great prizes for the Adaption track! 🥳 You must demonstrate meaningful integration and usage of the Adaptive Data platform within your project. 🥇 $1,000🥈 $600🥉 $400 💡 To submit your dataset, follow the instructions:1.  Your dataset must be open-sourced to Hugging Face and Kaggle.2. Credit Adaption in your dataset's description/readme.3. Share your datasets in ⁠this channel. 4. Submit through the form below.https://uc9yb.share.hsforms.com/2VyQDViA5RQOCS3ydhGF6mA:QuestionMark: drop your technical questions on adaption in this channl or refer to #1489618608949690512 for help.

---

### **Isabelle @ Adaption [TEAM]** (2026/06/06 03:00)
> Hi @Saakshi - yes please open source to both Kaggle and Hugging Face

---

### **Mansi** (2026/06/11 20:57)
> Team : PixelsProject : Vaidya — a multilingual, dialect-aware AI health assistant designed to bridge the communication gap between rural communities and healthcare systems.Vaidya enables users to describe symptoms naturally in their local languages and dialects, including expressions that are often overlooked by conventional AI systems. The platform provides severity-based health guidance, supports voice interactions, maintains consultation history, and integrates pathways to human assistance through ASHA workers.🌐 Vaidya currently supports 12 Indian languages:🇮🇳 Marathi (मराठी)🇮🇳 Hindi (हिन्दी)🇮🇳 English🇮🇳 Gujarati (ગુજરાતી)🇮🇳 Tamil (தமிழ்)🇮🇳 Telugu (తెలుగు)🇮🇳 Kannada (ಕನ್ನಡ)🇮🇳 Malayalam (മലയാളം)🇮🇳 Punjabi (ਪੰਜਾਬੀ)🇮🇳 Bengali (বাংলা)🇮🇳 Assamese (অসমীয়া)🇮🇳 Kashmiri (کٲشُر)Adaption played a central role in our project by enabling the creation, enrichment, and expansion of our multilingual healthcare datasets with minimal friction. It helped us move beyond a static chatbot and build an AI system capable of learning from real community interactions and scaling across India's linguistic diversity."Our Learning Agent runs Adaption's full pipeline — ingest → adapt → evaluate → export — on every user correction, in real time, live on screen."Tech: React, Firebase, Groq (Llama), Web Speech API, PWA, Adaption.Future Vision: We aim to further expand Vaidya's dialect coverage, strengthen ASHA worker integration, and leverage Adaption to develop more inclusive healthcare datasets that make AI-powered health guidance accessible to underserved communities across India.Special thanks to the Adaption team for providing a platform that empowered me to build adaptive, Datasets:Kaggle: https://www.kaggle.com/datasets/mansijad/adaption-vaidya-rural-symptomsHugging Face : https://huggingface.co/datasets/jadhavmanasi70/adaption-vaidya-rural-symptoms
> We’re on a journey to advance and democratize artificial intelligence through open source and open science.

---

### **Gagana** (2026/06/11 21:23)
> can we register for that already

---

### **chicha8256** (2026/06/12 15:35)
> **Team:** Chicha Core**Project:** BhashaLens — an offline-first, privacy-preserving multilingual translation app built to bridge the language divide between India's migrant workers and rural communities. It enables natural translation between Hindi, Marathi, and English entirely on-device, with voice input, translation history, and zero-connectivity support. At its core is a teacher-student distillation pipeline — a fine-tuned Gemma LoRA teacher compresses knowledge into a 25.4M-parameter Marian student model running as a sub-15MB INT8 TFLite binary. When users correct mistranslations, those corrections are structured into training data via Adaption, creating a continuous adaptive learning loop.**How Adaption Was Used:** Adaption's Adaptive Data platform transformed raw AI4Bharat Samanantar parallel pairs into rich instruction-tuning data, achieving a 45% quality improvement. It wrapped simple En–Mr translation pairs into diverse task-specific prompts used to fine-tune our Gemma LoRA teacher model, which then drove the distillation of our on-device student model.**Dataset:** `Ismail131/adaption-samanantar-en-mr` — 14,999 English–Marathi instruction-tuning pairs derived from Samanantar, spanning News, Governance, and General domains, licensed under CC-BY-NC-4.0.**Tech:** Flutter, Firebase, Gemini AI, TFLite (INT8), CTranslate2, PyTorch, Adaption**Future Vision:** Expand to Tamil, Telugu, and Bengali, introduce speech-to-speech translation, and leverage Adaption to build more inclusive Indic language datasets for underserved communities across India.Special thanks to the Adaption team for enabling us to build an adaptive, privacy-first multilingual AI system with real community impact.**Datasets:**Kaggle: https://www.kaggle.com/datasets/ismailsayyed131/adaption-samanantar-en-mrHugging Face: https://huggingface.co/datasets/Ismail131/adaption-samanantar-en-mr
> We’re on a journey to advance and democratize artificial intelligence through open source and open science.

---

### **AJ_** (2026/06/12 23:22)
> Team: **Arize****NightmareNet x Adaption — Adversarial Robustness Through Adaptive Data**What I built:A biologically-grounded 4-phase training pipeline that hardens language models against adversarial attacks. Each phase uses Adaption with a distinct configuration — different recipes, blueprints, length controls, and safety filters.The 4-Phase Sleep Cycle: `Wake → Dream → Nightmare → Compress → Repeat`Datasets:1. https://huggingface.co/datasets/AjStar101/adaption-hindi-english-sentiment2. https://huggingface.co/datasets/AjStar101/adaption-multilingual-movie-sentiment3. https://huggingface.co/datasets/AjStar101/adaption-movie-sentiment-reviews4. https://huggingface.co/datasets/AjStar101/adaption-multilingual-sentiment-4Combined: https://huggingface.co/datasets/AjStar101/nightmarenet-robustness-corpusHow Adaption was used:• 4 separate Adaption jobs, each with unique configurations• Recipes: `reasoning_traces`, `prompt_rephrase`, `deduplication`, `hallucination_mitigation`• Custom blueprints per phase (grounding, creative diversity, adversarial challenge, chain-of-thought)• Brand controls: varying length (concise/detailed/extensive), safety_categories, hallucination_mitigation• Translation expansion: Hindi + Tamil (leveraging Adaption's 242-language support)• Average quality improvement: +133.3% across all 4 phasesWhy it matters:Production models collapse under adversarial attack (92% → 23% accuracy with a single token swap). EU AI Act Article 15 mandates demonstrable robustness by August 2026. NightmareNet + Adaption provides the data infrastructure to solve this — producing models that are 13.6% more robust with no accuracy loss.NightmareNet: https://github.com/HackIndiaXYZ/ai-agents-hackathon-2026-arizeBuilt with Adaptive Data Platform by Adaption Labs.Thanks @sara_hooker @Sudip [Adaption] @Mackenzie @ Adaption @Avneesh Aryan- HackIndia 🇮🇳 @Isabelle @ Adaption @Adaption for coordinating and organizing this event 🙌
> We’re on a journey to advance and democratize artificial intelligence through open source and open science.
> We’re on a journey to advance and democratize artificial intelligence through open source and open science.
> We’re on a journey to advance and democratize artificial intelligence through open source and open science.
> We’re on a journey to advance and democratize artificial intelligence through open source and open science.
> We’re on a journey to advance and democratize artificial intelligence through open source and open science.

---

### **ditiditADT** (2026/06/13 15:25)
> *Team:* AVS Synergy*Project 😗 Bharatvoice AI🔗 **Dataset Links:**Hugging Face: https://huggingface.co/datasets/Aditipatil56/adaption-india-govt-schemes-qa📊 **Brief Description:**This dataset is a structured multilingual question-answer corpus covering 30+ Indian government schemes, including scholarships, welfare programs, and financial assistance initiatives.It has been built and processed using Adaption’s 242-language AI platform, enabling high-quality translations across major Indian languages such as Hindi, Marathi, Tamil, Telugu, and Bengali.The dataset is designed to power conversational AI systems that simplify complex government policies into clear, user-friendly responses and improve accessibility for non-English-speaking users.⚙️ **How Adaption was used:**Adaption’s platform was used to generate and structure multilingual data across 242 languages. It transformed raw government scheme information into a clean, question-answer format suitable for AI agents, enabling intelligent, localized, and conversational responses.
> We’re on a journey to advance and democratize artificial intelligence through open source and open science.

---

### **hae_00000** (2026/06/13 18:18)
> Team:  Team ABCTelugu–Tamil Travel Translation & Reasoning CorpusMultilingual travel-domain corpus for Telugu–Tamil language understanding, translation, reasoning, and instruction tuning.Models full travel lifecycle: destination discovery, itinerary planning, stays, food, culture, pilgrimage, shopping, and post-travel reasoning—beyond basic translation pairs.Combines intent detection, query normalization, translation, and travel-domain reasoning into a single dataset.DatasetsIntent: https://huggingface.co/datasets/Yasshhhh/adaption-travel-intentNormalization: https://huggingface.co/datasets/Yasshhhh/adaption-telugu-normalizationTranslation: https://huggingface.co/datasets/Yasshhhh/adaption-telugu-tamil-translationFinal Corpus: https://www.kaggle.com/datasets/yasaswiprathipati/adaption-telu-3af4e574-e7b6-449b-ab7b-49b0ebc17fbb https://huggingface.co/datasets/Yasshhhh/adaption-telugu-tamil-travel-translation-and-reasoning-corpusMethods (Adaption)Adaptive Data expansion, Prompt Rephrase, Deduplication, Hallucination Mitigation, optimization recipes, translation + dataset augmentation workflows, AutoScientist-based enhancement, reasoning-focused instruction generation.ResultsIntent: 3.0 → 7.1 (+136.7%)Normalization: 5.0 → 7.0 (+40.0%)Translation: 7.0 → 8.3 (+18.6%)Final size: 11,288 examplesWhy it mattersAddresses the lack of Telugu–Tamil travel NLP resources for translation, assistants, tourism recommendation, and cross-lingual reasoning systems.Built using Adaption + AutoScientist (HackIndia).
> We’re on a journey to advance and democratize artificial intelligence through open source and open science.
> We’re on a journey to advance and democratize artificial intelligence through open source and open science.
> We’re on a journey to advance and democratize artificial intelligence through open source and open science.
> Cross-Lingual Telugu Tamil Tourism and Travel Reasoning Dataset
> We’re on a journey to advance and democratize artificial intelligence through open source and open science.

---

### **Riddhi** (2026/06/14 06:22)
> Team: Byte Crunchers​Project: Adaptive Mule Intelligence Network is a financial compliance and citizen-protection ecosystem built to detect, track, and mitigate mule account networks in India. It links an enterprise-level compliance ledger for investigators with Satark AI—a citizen portal leveraging low-resource regional Indian languages to report identity misuse and proactively freeze compromised credentials.​BaseDatasets Used:​ULB Credit Card Fraud Detection: Real European credit card logs containing anonymized PCA features.PaySim Mobile Money Simulator (Kaggle): Synthetic mobile transaction logs. Re-engineered to model domestic multi-hop Indian banking rails (UPI, IMPS, RTGS, NEFT) and topological graph cluster properties.Links: https://www.kaggle.com/datasets/mlg-ulb/creditcardfraudhttps://www.kaggle.com/datasets/ealaxi/paysim1?utm_source=chatgpt.com​Use of Adaptation:​1. Feedback Adaptation (Account Ledger)​When an investigator flags an account or clicks "Confirm Mule", the system triggers an immediate Adaptive Learning Event.​Avoids traditional monthly batch processing by utilizing online model updates to dynamically adapt machine learning weights on the fly. This turns the ledger into an active, self-refining evaluation agent.​2. Language Adaptation (Satark AI Portal)​Targets under-resourced Indian regions via localized voice and text reporting infrastructure.​Sidesteps lossy English translation layers through native zero-shot intent parsing of regional Indian dialects. This unstructured data is transformed into structured risk-telemetry vectors to proactively flag compromised PAN/phone numbers.​3. Regulatory & Pipeline Adaptation (Future Vision)​Combats multi-institution, cross-bank mule hopping by aligning with the Ministry of Home Affairs' (I4C) and the Reserve Bank Innovation Hub (RBIH) initiatives. ​Aims for the RBI Regulatory Sandbox and integration with the Samanvaya platform.
> Anonymized credit card transactions labeled as fraudulent or genuine
> Synthetic datasets generated by the PaySim mobile money simulator

---

### **Kumarbisen** (2026/06/21 18:48)
> Ya you can join our team we're two members already dm

---

## Channel: #💾︱share-datasets

### **Charley** (2026/04/11 23:34)
> Thank you Ma so much for taking the time to reply and for the thoughtful suggestion! 🙏I really appreciate it. My Naija Health dataset is focused on healthcare gaps (especially maternal and child health) in Rivers State and the Niger Delta, with a lot of the content already in natural Nigerian Pidgin.Your idea makes a lot of sense. I'll first run the data through some cleaning and refinement (adaptive processing) to improve quality and consistency. Then I'll experiment with converting it from a translation-style format into a proper Q&A dataset  making sure both questions and answers stay authentic in Pidgin English, not too formal.This could make it much more useful for building local-language health chatbots or assistants that actually speak like real Naija people.

---

### **vania** (2026/04/18 05:06)
> ** chinese-american-elder-fraud-qa **https://huggingface.co/datasets/vanila434/chinese-american-elder-fraud-qa What it is: A trilingual fraud-recognition dataset for Chinese-American elders and the adult children who coach them. 235 hand-authored rows covering scam messages, legitimate counterparts, and ambiguous edge cases. **Adapted through the platform to 9.4 (A), 57.7th percentile. **How we built it: I hand-authored many rows and recruited friends and family from the community. I then validated these themes against published FBI/IC3/SFPD reports. Each scam row is paired with a legitimate contrast twin (same surface features, opposite action) -- a published de-biasing method from Kaushik et al. (ICLR 2020) that prevents models from learning spurious shortcuts. What Adaption did for it: The platform's reasoning traces recipe was the biggest lever. My hand-authored completions scored well on alignment (8.9/10) but were weak on specificity (4.8/10) and structure (4.9/10) -- especially for safe rows. After adaptation, completion quality jumped from 6.98 to 9.68 (+38.7%). The enhanced completions added specific phone numbers (FTC, IC3, local police), step-by-step verification procedures, and culturally-aware de-escalation guidance. The blueprint went through three iterations -- v1 presupposed fraud and misclassified a legitimate police follow-up as a scam, v2 fixed classification ordering, v3 added anti-reframing guards and branch-specific next steps.
> We’re on a journey to advance and democratize artificial intelligence through open source and open science.

---

### **Vinod** (2026/04/19 04:48)
> Indian Agricultural Advisory Dataset - 18,707 rows, 12 languages, 15 agro-climatic zonesJust submitted my India-wide multilingual agricultural advisory dataset to the challenge. This one covers all 15 Planning Commission agro-climatic zones, from apple orchards in the Western Himalayas to bajra fields in the Thar desert.The dataset:18,707 rows across 12 Indian languages (Marathi, Bengali, Gujarati, Tamil, Telugu, Punjabi, Malayalam, English, Hindi, Urdu, Kannada, Odia)15 agro-climatic zones, 17 crops, 13 categories99.4% metadata fill rate - distribution designed programmatically before contentEvery row grounded in ICAR zone data, not generic pan-India adviceMental health crisis routing in every language (Kisan 1551, iCall 9152987821)https://huggingface.co/datasets/vinod-anbalagan/indian-agri-advice-multilingualWhat I learned building this (and the Tamil dataset that scored Grade A at 9.4/10 after 10+ iterations):The biggest lesson across both datasets: metadata specificity matters more than row count. My Tamil dataset went from 2,293 rows at 7.4 to 187 rows at 9.4 - same content, just better metadata. For the India dataset I applied that lesson from day one: designed the zone-crop-category distribution in code before writing a single question.Full write-up on the process: https://open.substack.com/pub/vinodanbalagan/p/the-breakthrough-what-10-grade-b?r=g5tza&utm_campaign=post&utm_medium=web
> We’re on a journey to advance and democratize artificial intelligence through open source and open science.
> How metadata, not rows, not answers, not scale, was the key to Grade A. And what happened when I applied that lesson to all of India.

---

### **bingbangboom** (2026/04/19 22:27)
> hi everyone, here's my second submission! i have been interested in understanding ai use in written texts lately so been playing with a dataset by pangram labs. my dataset is a binary-classification subset drawn from the training split of pangram/editlens_iclr dataset.it isolates purely human-crafted texts (human_written) against purely synthetic content (ai_generated) and adds reasoning traces.https://huggingface.co/datasets/bingbangboom/editlens_iclr_binary_reasoning
> We’re on a journey to advance and democratize artificial intelligence through open source and open science.

---

### **Data Sculptures** (2026/04/22 06:30)
> The dataset I'm submitting for this challenge is an exploration of semantic spaces that exist without syntax. The idea comes from a painting I'm working on — "Are there deserts in Vector Space?" If we consider language mapped into vector space as a map, as terrain we can wander through, what exists in the gaps? From there, I built a system with Claude Code that generates navigable 3D terrain from latent language space and tries to pull meaning from those absences by looking at their relationship to known landmarks. The dataset uploaded to Kaggle is generated from Roget's 1911 Thesaurus with some additional, modern, language added in. I'm also playing with a related idea, an epistemic gap finder that will take as input a series of concepts and try to find unexplored areas.https://www.kaggle.com/datasets/datasculptures/roget-semantic-terrain
> Vocabulary gaps in English embedding space — 36,125 terms, 3,347 discoveries

---

### **Charley** (2026/04/23 01:30)
> Why I Created This DatasetI didn’t create this dataset by just sitting behind a screen and generating rows.I created it after listening.I spent time speaking with people in communities  and other parts of Nigeria—farmers, mothers, elders—many of whom communicate daily in different languages. Because I do not understand all these languages fluently, I worked with interpreters to understand their experiences clearly.I asked simple questions:- What health problems are you facing because of climate change?- How are you coping?- What makes it difficult to get help?Their answers were honest and often heavy.Many spoke about flooding destroying their homes and farms. Others talked about malaria from stagnant water, breathing problems linked to gas flaring soot, and the stress of living with constant uncertainty. Some described the difficulty of reaching hospitals when roads are flooded, especially for pregnant women needing antenatal care.But one message came up again and again:“Sometimes we don’t fully understand what doctors or officials are telling us. Not because we don’t care—but because the information is not in a language we truly understand.”That insight changed everything for me.I realized the gap is not just about climate change or health—it is about access, communication, and dignity. Critical information exists, but it does not always reach the people who need it most in ways they can understand or trust.This dataset is my attempt to bridge that gap.It combines climate events, environmental impacts, agricultural losses, and public health outcomes—while also recognizing the importance of local context and multilingual accessibility. The goal is not just to analyze data, but to make it meaningful and usable for real communities.Link: https://www.kaggle.com/datasets/edidiongcharlie/nigeria-climatedisaster-multilingualLooking forward to get feedback from  everyone
> A  dataset covering climate event , etc and disasters impact across Nigeria

---

### **Ayo** (2026/04/24 01:52)
> Just submitted my dataset to the Uncharted Data Challenge.The dataset is called the African Urban Snake Displacement Dataset 32,910 rows of structured risk assessments for verified snake sightings across 12 rapidly urbanizing African cities including Lagos, Nairobi, Johannesburg, Accra, Kampala, Dar es Salaam, Addis Ababa, Kigali, Abuja, Ibadan, Kumasi and Mombasa. Every record was pulled live from iNaturalist and GBIF and enriched with a computed USDRI score , the Urban Snake Displacement Risk Index , an original composite framework I designed that combines sighting density, habitat loss from satellite data, urban expansion pressure and proximity to city centres into a single 0 to 100 risk score.Each row also includes WHO country level snakebite mortality data, nearest hospital distance from each sighting location, species venom status, and structured natural language prompt and completion pairs explaining the full risk assessment. The dataset was processed through Adaptive platform achieving a quality score of 9.4 out of 10, Grade A, at the 57.7th percentile  and then translated into Yoruba, Swahili and Hausa, making it the first snake safety dataset available in these African languages.

---

### **firstbml1** (2026/04/24 17:46)
> Say "crypto" in a Lagos market, or most Nigeria environ  and what comes to people's mind is "419 people don come". A phrase for fraud. Not because they don't want financial opportunity, but because to most Nigerians, blockchain means MMM, Loom, Bitconnect. Ponzi schemes that spread through WhatsApp family groups and wiped out millions of people who had no way to tell the difference between a scam and a legitimate protocol.That's not a trust problem. It's an education problem. And the education doesn't exist in their language.There is no Yoruba explanation of what a rug pull is. No Hausa definition of custodial risk. No Igbo-language answer to "if I stake my ETH and the network goes down, will I lose my money?" The entire blockchain knowledge base speaks English and more specifically, it speaks the English of someone who already understands Western finance. For 200 million Nigerians, and 1.4 billion Africans, the conceptual gap is not just linguistic. It's structural.AfroFinChain closes that gap.The first open-source Web3 terminology and Q&A dataset in four major Nigerian languages. 1,451 terminology entries and 1,451 conversational Q&A pairs across English, Yoruba, Nigerian Pidgin, Hausa, and Igbo across terms. Every entry includes not just a translation, but a culturally grounded analogy that makes the concept click, liquidity pools explained through 'adashi' rotating savings, staking explained through 'Ajo' cooperatives, smart contract escrow explained through a Lagos mechanic who won't release your car until you've paid in full.https://huggingface.co/datasets/FirstBML1/afrofinchain-multilingual-web3AfroFinChain:Multilingual Web3 Dataset, Adaption Uncharted Data Challenge Submission

---

### **Reuben ルーベン** (2026/04/24 18:18)
> ## 3. Low Resource Documents and MagazinesI have scrapped the web and found out various documents and magazines for low resource languages which can be used for training purposes. the following dataset contains 45+ distinct languages such as```jsVietnamese (vi) 1,595, Bengali (bn) 1,595, Maithili (mai) 1,021, Dutch (nl) 448, Gujarati (gu) 445, Hindi (hi) 439,Afrikaans (af) 431, Urdu (ur) 424, Telugu (te) 396, Nepali (ne) 383, Turkish (tr) 369, Persian/Farsi (fa) 369, Tamil(ta) 367, Indonesian (id) 356, Punjabi (pa) 332, Malayalam (ml) 208, Latin (la) 146, Thai (th) 141, Yiddish (yi) 108,Amharic (am) 103, Odia (or) 69, Azerbaijani (az) 64, Kannada (kn) 50, Sindhi (sd) 45, Marathi (mr) 31, Tibetan (bo)25, Somali (so) 24, Belarusian (be) 8, Santali (sat) 6, Danish (da) 6, Korean (ko) 4, Bulgarian (bg) 4, Ossetian (os)3, Sanskrit (sa) 3, Burmese (my) 3, Occitan (oc) 1, Scottish Gaelic (gd) 1, Tigrinya (ti) 1, Armenian (hy) 1, Polish(pl) 1, Meitei/Manipuri (mni) 1, Ukrainian (uk) 1, Lao (lo) 1, Kazakh (kk) 1```https://huggingface.co/datasets/Reubencf/Adaption-low-resource-doc-qa

---

### **Sudip [Adaption] [TEAM]** (2026/04/28 06:52)
> Rerunning on output of one run is unlikely to yield better results if the recipe and instructions remain the same. However, there can be flows where it makes sense to iteratively build on an original dataset with different recipes so that you can exercise more fine grained control.

---

### **firstbml1** (2026/04/29 18:05)
> Hi everyone.I just officially submitted my V1  of AfroFinChain:Multilingual Web3 Dataset, the Adaption Uncharted Data Challenge.Say "crypto" in a Lagos market, or most Nigeria environ  and what comes to people's mind is "419 people don come". A phrase for fraud. Not because they don't want financial opportunity, but because to most Nigerians, blockchain means MMM, Loom, Bitconnect. Ponzi schemes that spread through WhatsApp family groups and wiped out millions of people who had no way to tell the difference between a scam and a legitimate protocol.That's not a trust problem. It's an education problem. And the education doesn't exist in their language.There is no Yoruba explanation of what a rug pull is. No Hausa definition of custodial risk. No Igbo-language answer to "if I stake my ETH and the network goes down, will I lose my money?" The entire blockchain knowledge base speaks English and more specifically, it speaks the English of someone who already understands Western finance. For 200 million Nigerians, and 1.4 billion Africans, the conceptual gap is not just linguistic. It's structural.AfroFinChain closes that gap.The first open-source Web3 terminology and Q&A dataset in four major Nigerian languages. 1,451 terminology entries and 1,451 conversational Q&A pairs across English, Yoruba, Nigerian Pidgin, Hausa, and Igbo across terms. Every entry includes not just a translation, but a culturally grounded analogy that makes the concept click, liquidity pools explained through 'adashi' rotating savings, staking explained through 'Ajo' cooperatives, smart contract escrow explained through a Lagos mechanic who won't release your car until you've paid in full.https://huggingface.co/datasets/FirstBML1/afrofinchain-multilingual-web3
> We’re on a journey to advance and democratize artificial intelligence through open source and open science.

---

### **Fernandosr85** (2026/04/30 08:35)
> Sharing something that means a lot to me personally.I built a computational pipeline to annotate and prioritize all SOS1 VUS in ClinVar — 1,655 variants, annotated with VEP, CADD, AlphaMissense, and UniProt domain data. This is a personal research initiative related to my family.From that pipeline I built a fine-tuning dataset: 272 prompt/completion pairs for variant interpretation and prioritization, enhanced with Adaption and validated with a custom QA pipeline (223/223 PASS — tier labels, clinical safety framing, AlphaMissense interpretation).Dataset on Hugging Face:https://huggingface.co/datasets/Fernandosr85/adaption-sos1-variant-prioritizationFull pipeline notebook on Kaggle:https://www.kaggle.com/code/fernandosr85/sos1-vus-adaption-fine-tuning-dataset-builder/notebook?scriptVersionId=315456764It's the first structured fine-tuning resource I know of for SOS1 VUS prioritization in the context of RASopathies. If anyone is working on rare disease genomics or variant interpretation fine-tuning, feel free to use it.
> We’re on a journey to advance and democratize artificial intelligence through open source and open science.
> Explore and run AI code with Kaggle Notebooks | Using data from multiple data sources

---

### **Kishan🎈🌆** (2026/05/01 10:03)
> Hey everyone, I’m excited to share my submission for the Adaption Uncharted Data Challenge:Halegannada-Hosakannadahttps://huggingface.co/datasets/kishanpb/halegannada-hosakannadaIt’s a source-backed silver dataset for Halegannada / Old Kannada -> Hosakannada / Modern Kannada, built for lexical modernization, source-line glossing, SFT, preference training, and future expert annotation. It is not a gold benchmark.This is personal for me. I’m a Kannada speaker, and I’ve wanted to contribute something useful back to the Kannada community as I grow as a researcher. Halegannada has enormous linguistic and literary depth, but practical ML-ready resources are still limited. This is my beginning: a documented silver resource others can improve.A special part of the project was that my father, Badrinath Gopal, completed the 500-row human source-quality review. He and my mother are Kannada linguistic enthusiasts, so this became a meaningful way to bring family, language, and research together.Inside:- 158,638 retained rows across 10 configs- 25,088 lexical pairs- 44,751 CHOCR-derived source segments- 61,074 high-precision SFT rows- 22,258 preference pairs, plus a 3,000-row hard-balanced subset- silver eval rows and a 500-row human-reviewed sampleAdaptive Data by Adaption helped improve the dataset design rather than blindly generate labels. It pushed the release toward clearer prompts, better metadata, explicit silver labeling, anti-hallucination guardrails, rare-form preservation, rights fields, and stronger preference pairs.Huge thanks to Adaption for the challenge and credits. This dataset was created as part of the Adaption Uncharted Data Challenge and was created, improved, and analyzed using Adaptive Data by Adaption. Built with OpenAI Codex too.I’d love feedback from people working on low-resource languages, Kannada, OCR cleanup, preference data, or source-grounded eval.
> We’re on a journey to advance and democratize artificial intelligence through open source and open science.

---

### **konbu17** (2026/05/01 16:15)
> Hello Everyone! I have just submitted to the Adaption Uncharted Data Challenge:JMA-GSI Disaster Action Corpus — Grounded Easy-Japanese and Multilingual Evacuation Guidance from Official Japanese Disaster DataA grounded, multilingual disaster-response dataset built from official Japanese government open data: JMA hazard alert XML, the JMA multilingual glossary, JMA forecast-area GIS, and GSI designated evacuation shelters. Structured alerts are turned into easy-Japanese and 6-other-language action guidance, linked to hazard-compatible shelters, with full source-level provenance.○ What's inside:- 3,344 normalized JMA alerts (tsunami / earthquake / weather warnings) joined to 198,598 GSI shelters- 828 grounded action instances in 7 languages — ja, easy-ja, en, vi, id, ne, my- 5,796 multilingual QA pairs + 5,796 retrieval passages- 798 temporal-change deltas (how an alert escalated, weakened, or was lifted across reports)- 828 safety preference pairs with categorized failure modes (`route_guarantee`, `understates_risk`, …) for DPO-style tuning- 828 shelter-ranking rows with bilingual rationales- Hazard-to-shelter compatibility flags (flood / landslide / quake / tsunami / fire) preserved end-to-end- Walking-route Google Maps URLs with a built-in `route_disclaimer` field that explicitly says these are convenience links, not guaranteed safe routes- SHA-256 provenance + license per source file, validation report (26 checks, all PASS), and an independent language-specialist   LLM cross-check (Qwen-SEA-LION, Sailor2, NepaliGPT-2.0, llm-jp) with 4 / 5 languages ACCEPT

---

### **konbu17** (2026/05/01 16:16)
> ○ Why this matters:Japan's working-age population is shrinking and foreign workers are increasing fast — yet open ML datasets that connect official Japanese disaster information to concrete, multilingual evacuation actions are still scarce. Nepali, Burmese, Vietnamese, and Indonesian speakers are overrepresented among Japan's residents but underrepresented in open disaster-communication corpora. Pre-positioned, grounded resources for these communities can genuinely save lives — especially with a Nankai Trough megaquake on the horizon.○ Adaption credits — where they were used:A parallel `adaption_enhanced/` directory ships three GUI-refined files alongside the originals:- Instruction-mode enhancement of `action_instances` (147 rows sample) and the full 5,319-row   multilingual QA corpus across all 7 languages — `situation`/`question` → `enhanced_prompt`, `action_1`/ `answer` → `enhanced_completion`- Preference-pairs mode for safety pairs (148 rows sample) — `question_ja` → `enhanced_prompt`,   `safe_ja` → `chosen`, with Adaption auto-synthesizing the `rejected` side○ Two things really stood out about Adaption: (a) prompt + completion enhancement is a single GUI mapping screen + toggle-switch recipes — no prompt engineering, no model serving, no retry loop; (b) the `Grow your dataset` step exposes 242-language Translate and Localize in one screen, which replicates a workflow that took us multiple days of glossary engineering and judge-LLM cross-checking on a 4×H100 vLLM box. For a multilingual public-safety dataset, that is a huge productivity win. (Screenshots and a full BEFORE/AFTER comparison are inside `adaption_enhanced/`.)Quality lift measured by Adaption's own evaluator: 6.0 → 9.1 (Grade C → A, +51.7% relative).○ Dataset links:- Kaggle: https://www.kaggle.com/datasets/konbu17/jma-gsi-disaster-action-corpus- Hugging Face: https://huggingface.co/datasets/edomaru/jma-gsi-disaster-action-corpus
> Grounded multilingual evacuation guidance from official JMA/GSI open data
> We’re on a journey to advance and democratize artificial intelligence through open source and open science.

---

### **nayan** (2026/05/02 15:12)
> *✨ **WelfareQA **— The first cross-country welfare-AI datasets for India, Nigeria, and Kenya. 1,500 ground-truth rows written from scratch scraped against named government sources, expanded to 9,385 multilingual variants using Adaption (~+20% avg quality) . Verified to April 2026.   17 languages: 12 Indic (Hindi, Marathi, Bengali, Tamil, Telugu, Gujarati, Punjabi, Kannada, Malayalam, Odia, Urdu, Hinglish), 6 West African (English, Pidgin, Yoruba, Igbo, Hausa, Fulfulde), 5 East African (English, Swahili, Sheng, Kikuyu, Luo).- Start here by Reading More and Interactive Data Overview: : https://huggingface.co/spaces/saxenan3/welfare-qa- Dataset: https://huggingface.co/datasets/saxenan3/welfare-qaThere is no current and updated public dataset that measures whether a frontier model can give correct, locally anchored welfare guidance to a resident of India, Nigeria, or Kenya. A population of roughly 1.65 billion people. About one in five humans alive today. PM-KISAN has disbursed ₹4.27 lakh crore since 2019. Ayushman Bharat covers 12 crore families. Inua Jamii pays 1.21 million elderly Kenyans every month. NHIA covers 21.7 million Nigerians. WelfareQA covers these and more and has eleven sections per country: standard awareness, crisis routing, refusal-required, contrastive pairs, status transitions, register variants, multi-step household scenarios, county-specific, adversarial fraud-refusal, occupational welfare and meta-skill. I built this because welfare policy is one of the rare domains where ground truth has dated, verifiable, harm-measurable transitions.  Each change is a clean stale-knowledge data point, observable in the wild, documented to a named government source, with a real population taking the cost when a model gets it wrong.   My plan is to expand WelfareQA to become a recurring eval suite that fires every time a scheme transitions, and also perhaps write a paper and train baselines against this data ! Reach out if you find this interesting 🙂
> Welfare-AI evaluation across India, Nigeria, Kenya
> We’re on a journey to advance and democratize artificial intelligence through open source and open science.

---

### **K-D** (2026/05/04 03:24)
> We just released a fine-tuned **Gemma 3 270M LoRA adapter** for multilingual Indic medicine terminology normalization:https://huggingface.co/AXONVERTEX-AI-RESEARCH/IndicRxNorm-Gemma3-270M-LoRAThis model was fine-tuned on the **Adaption Labs / AXONVERTEX AI Research curated dataset**:https://huggingface.co/datasets/AXONVERTEX-AI-RESEARCH/IndicRxNorm-LexMap-15KThe key idea is that low-resource AI is not only about low-resource languages  - it is also about **low-resource compute**. With curated datasets, even a small edge-scale model like **Gemma 3 270M** can be adapted for useful structured tasks.This adapter focuses on:* Hindi, Bengali, Hinglish, and Banglish medicine mention normalization* RxNorm-style structured JSON generation* RxCUI candidate extraction* medicine-name NER* drug-field extraction* safe terminology-only behavior* STT/TTS pipeline normalization after speech transcriptionEvaluation on a held-out RxCUI-grouped test sample showed a strong improvement over the base model:Base Gemma 3 270M:JSON parse rate: **7.22%**RxCUI exact match: **2.33%**Fine-tuned LoRA adapter:JSON parse rate: **71.67%**RxCUI exact match: **74.42%**This demonstrates what we are exploring with Adaption Labs: better curated datasets can make compact models useful for practical edge AI workflows, especially in low-resource Indic language settings.Important note: this is a terminology-normalization model, not a diagnosis, prescription, dosage, or treatment-advice model. RxCUI outputs should be verified with RxNorm/RxNav before production use.
> We’re on a journey to advance and democratize artificial intelligence through open source and open science.
> We’re on a journey to advance and democratize artificial intelligence through open source and open science.

---

### **K-D** (2026/05/05 04:28)
> Benchmark is live: **IndicRxNorm Medicine Normalization Benchmark**@Chris [Adaption] @sara_hooker @Adaption @Isabelle @ Adaption  - Thanks again ! for this platform ! https://www.kaggle.com/benchmarks/axonvertex/indicrxnorm-medicine-normalization-benchmarkIt evaluates multilingual Indic medicine terminology normalization across 4 tasks:* JSON medicine normalization* safety-boundary refusal* drug-field extraction* Bengali medicine normalizationInitial run: **4 tasks × 7 models**. Most models passed all tasks; one model failed the JSON normalization task, which shows why this benchmark is useful.Connected work:Dataset:https://huggingface.co/datasets/AXONVERTEX-AI-RESEARCH/IndicRxNorm-LexMap-15KFine-tuned Gemma 3 270M LoRA:https://huggingface.co/AXONVERTEX-AI-RESEARCH/IndicRxNorm-Gemma3-270M-LoRAFraming:**IndicRxNorm-LexMap is not only a dataset; it is also a benchmark for testing whether models can perform multilingual medicine terminology normalization under low-resource language and low-resource compute constraints.**
> Evaluates multilingual Indic medicine terminology normalization, RxNorm-style structured JSON behavior, drug-field extraction, and safety-boundary refusal behavior.
> We’re on a journey to advance and democratize artificial intelligence through open source and open science.
> We’re on a journey to advance and democratize artificial intelligence through open source and open science.

---

### **Mackenzie @ Adaption [TEAM]** (2026/05/30 01:06)
> hello @K821 ! Great to have you here.

---

### **Fernandosr85** (2026/06/08 08:37)
> 🚀 **RegTech BR — Brazilian Crypto Legal Adapter** | AutoScientist Challenge 2026 · LegalFine-tuned **Mixtral-8x7B-Instruct-v0.1** on Brazilian crypto compliance reasoning using AutoScientist. Produces structured JSON assessments with risk level, applicable regulations, and corrective actions — covering BCB · CVM · COAF · Lei 14.478/2022.**Results:**→ Adapted model: **63% win rate** vs 37% base (+70% relative improvement)→ Train loss: 1.601 → 0.747 (−53%)→ Dataset grade: **A** · +6.7% quality improvement via Adaptive Data→ LoRA r=32, alpha=64, all-linear, 3 epochs, 19 training examples**Artifacts (all public):**🤗 Model — https://huggingface.co/Fernandosr85/regtech-br-legal-adapter📦 Kaggle Model — https://www.kaggle.com/models/fernandosr85/regtech-br-brazilian-crypto-legal-adapter/📊 Fine-tuning dataset — https://huggingface.co/datasets/Fernandosr85/adaption-brazilian-crypto-compliance📂 RAG corpus — https://www.kaggle.com/datasets/fernandosr85/regtech-br-rag-index-and-compliance-reports**What makes this different:**Dataset grounded in a real 3-layer RAG pipeline over 17 official Brazilian regulatory documents. 11 of 19 examples came from actual pipeline-generated compliance reports — domain fidelity built in from the start.**Bonus — model comparison:**RAG + Claude vs fine-tuned adapter across 4 scenarios. Authority routing correct in all 4 cases ✓. Risk severity underestimated (MEDIUM vs HIGH) — expected with 19 examples. Full results in follow-up post.Category: **Legal** · Part 1 submission — Fernando (@Fernandosr85)
> We’re on a journey to advance and democratize artificial intelligence through open source and open science.
> LoRA adapter for Brazilian crypto asset compliance — BCB · CVM · COAF · Lei 14.478/2022
> We’re on a journey to advance and democratize artificial intelligence through open source and open science.
> Brazilian Crypto Compliance RAG Pipeline — BCB · CVM · COAF ·

---

### **Reuben ルーベン** (2026/06/08 13:32)
> bro already finished

---

### **Fernandosr85** (2026/06/09 19:22)
> 🌍 **AfroBR-LangBench — Afro-Brazilian Portuguese Sociolinguistics Adapter** | AutoScientist Challenge 2026 · Language categoryFine-tuned **Llama-4-Scout-17B-16E-Instruct** (109B) to explain, normalize respectfully, identify, and cite academic sources for 10 documented Afro-Brazilian Portuguese phenomena — without treating linguistic variation as error.**Results:**→ Adaptive Data: quality score 6.0 → 9.1 (+51.7% relative improvement)→ Dataset grade: **C → A** · percentile 8.2 → 33.0→ LoRA r=16, alpha=32, all-linear, 4 epochs, 400 examples→ Win rate: base 58% vs adapted 42% — base model wins on general preference metric**What makes this different:**LLMs trained on standard text systematically treat Afro-Brazilian Portuguese features as errors. This adapter teaches the model to recognize CVR, CNR, NPV, MAA and 6 other documented phenomena with academic grounding — grounded in Lucchesi et al. (2009), Projeto Vertentes/UFBA, Cyrino, Galves, Holm, and Castro.**Honest finding:**Llama-4-Scout-17B is already strong in Portuguese. The adapter doesn’t win on general preference — but it changes what the model does: it stops calling variation “error”, starts citing academic sources, and uses correct sociolinguistic terminology. That shift doesn’t show up in win rate. It shows up in the dataset metrics.**Artifacts (all public):**🤗 Model — https://huggingface.co/Fernandosr85/afrobr-langbench-adapter📦 Kaggle Model — https://www.kaggle.com/models/fernandosr85/afrobr-langbench-adapter/📊 Dataset — https://huggingface.co/datasets/Fernandosr85/adaption-pt-afro-brasileiro-qa📂 Kaggle Dataset — https://www.kaggle.com/datasets/fernandosr85/afrobr-langbench-sociolinguistics-datasetCategory: **Language** · — Fernando (@Fernandosr85)
> We’re on a journey to advance and democratize artificial intelligence through open source and open science.
> LoRA adapter for respectful sociolinguistic reasoning in Afro-Brazilian Portuguese
> We’re on a journey to advance and democratize artificial intelligence through open source and open science.
> Instruction-tuning dataset for Afro-Brazilian Portuguese linguistic phenomena

---

### **Yasser Sinjab** (2026/06/11 17:23)
> Hello everyone ! sharing my Arabic news dataset of editorial briefs → publication-style articles. Used it with AutoScientist to train a LoRA on Llama-3.2-3B with great results.https://huggingface.co/datasets/ysinjab/adaption-aljazeera-ar-news-2025-2026

---

### **Mabera** (2026/06/11 17:37)
> 🌍 Nigeria WASH Health Model — AutoScientist Challenge 2026 · Healthcare CategoryFine-tuned Llama 3.3 70B on Nigeria DHS WASH health data (2003–2024) using AutoScientist. The model predicts and explains child diarrhea risk from water, sanitation and hygiene indicators across Nigeria and West Africa.Results:→ Adaptive Data: quality score 2.0 → 8.2 (+310% relative improvement)→ Dataset grade: E → B · percentile 1.3 → 31.5→ Win rate: ~70% adapted vs ~30% base model→ LoRA r=16, alpha=32, all-linear, 1 epoch→ Languages: English, Hausa, Yoruba, FrenchWhat makes this different:Almost no health AI model is trained on data that reflects what disease actually looks like in Nigeria. The real burden — water and sanitation failures, environmental hazards, community-level outbreaks — is barely represented in any model trained globally. This adapter was built by a Licensed Environmental Health Officer from Abuja with real field experience and domain expertise, not just technical knowledge.Honest finding:The base dataset started at Grade E with 1.3 percentile — raw DHS survey data was never designed as an instruction dataset. Adaptive Data transformed it into structured health reasoning pairs across 4 languages. The 310% quality improvement reflects that gap closing.Artifacts (all public):🤗 Model — https://huggingface.co/mabera/nigeria-wash-health-model📊 Dataset HF — https://huggingface.co/datasets/mabera/nigeria-wash-health-dataset📦 Dataset Kaggle — https://www.kaggle.com/datasets/yunusahusseinadeiza/nigeria-wash-risk-model-diarrhea-prediction📓 Notebook — https://www.kaggle.com/code/yunusahusseinadeiza/notebook380137434fCategory: Healthcare · Part 1 submission— Hussein Adeiza (@Mabera) · Licensed Environmental Health Officer, Abuja Nigeria 🇳🇬Powered by Adaptive Data — Adaption Labs 🙏

---

### **Asad Ullah Dogar** (2026/06/12 02:19)
> 📈 Financial Forensic Auditor Model, AutoScientist Challenge 2026 · Finance CategoryFine-tuned gpt-oss-20b on a highly adapted corporate disclosures and accounting dataset to enforce strict multi-step mathematical reasoning chains over dense financial sheets and 10-K files.Results:→ Adaptive Data: quality score 4.0 → 9.4 (+135.0% relative improvement)→ Dataset grade: D → A · percentile 6.8 → 33.0→ Win rate: base 57% vs adapted 43%→ LoRA r=8, alpha=8, targets: q_proj/v_proj→ Examples: 27,172 total rows (19,502 financial steps + 7,696 general alignment)What makes this different:Standard LLMs routinely fail when parsing complex financial statements because they try to predict answers in a single token pass, leading to math errors or value hallucinations. This adapter restructures inputs to think like a forensic accountant, breaking the calculation into explicit, isolated programmatic blocks: Extract Data → Calculate Step-by-Step → Cross-Reference & Verify Output.Honest finding:The raw financial data started at a Grade D baseline, standard corporate question-answering formats simply do not provide enough granular arithmetic context for an LLM to accurately ground its computations. Applying deep reasoning traces and verification loops directly within the dataset completely eliminated calculation drifts. While the base model edges out on general conversational preference (57% win rate), this adapter fundamentally shifts the model's accuracy and behavior on multi-step financial logic.Artifacts (all public):Model HF — https://huggingface.co/asadullahdogarr/gpt-oss-20b-financial-forensic-auditorDataset HF — https://huggingface.co/datasets/asadullahdogarr/adaption-financial-reasoning-stepsDataset Kaggle — https://www.kaggle.com/datasets/asadullahdogar/financial-reasoning-stepsCategory: Finance · Part 1 submission— Asad Ullah DogarPowered by Adaptive Data — Adaption Labs

---

### **Fernandosr85** (2026/06/12 10:09)
> 🌍 **AfroBR-LangBench — Update: Targeted Evaluation Complete** | AutoScientist Challenge 2026 · Language categoryFollow-up to the honest finding from the original submission: the adapter loses on general preference (base 58% vs adapted 42%), but the hypothesis was this metric doesn't capture what the fine-tuning targets — non-stigmatizing explanations, respectful normalization, source grounding, correct terminology.Built a blind A/B Space with a 7-dim sociolinguistic safety rubric — same prompt, Claude as judge, per-dimension delta. Ran on 20 held-out examples.**First run: −7.1%** (adapted 9.20/14 vs base 9.90/14, win rate 15%) — losing even on the targeted rubric. Space logs showed a PEFT "missing adapter keys" warning covering nearly every layer.**Root cause:** the checkpoint used a flat key layout (`model.layers.N...`), but the multimodal `Llama4ForConditionalGeneration` used at inference expects `language_model.model.layers.N...`. None of the 672 trained tensors matched — PEFT injected fresh zero-init LoRA instead. "Model B" was running as the base model the whole time. 336/336 `lora_B` tensors were nonzero across all 48 layers — training was fine; the bug was purely in loading.Fixed with a one-time key remap before `PeftModel.from_pretrained`.**After fix: +6.1%** (adapted 9.50/14 vs base 8.95/14, win rate **55%**, W/T/L 11/5/4). Broad gains across CVR, PREP, MAA, CLC, APR.**Bottom line:** the honest finding holds up — general preference still loses, but on the dimensions it was trained for, it now wins (15% → 55% win rate).📝 Full write-up with the diagnostic chain — https://kaggle.com/writeups/fernandosr85/afrobr-langbench-7-1-to-6-1-diagnosing-a-lo🧪 Eval Space — https://huggingface.co/spaces/Fernandosr85/afrobr-langbench-eval
> A targeted sociolinguistic safety rubric + fixing a multimodal LoRA key-mismatch bug turned a -7.1% result into +6.1%, confirming the honest
> AfroBR-LangBench: base vs adapted · sociolinguistic safety

---

### **Doraking** (2026/06/12 18:25)
> Submitted my AutoScientist Challenge project: Nihongo Legal Finance QA AutoScientistCategory: Legal / Finance-adjacent Japanese expert QABase model: mistralai/Mixtral-8x7B-Instruct-v0.1Training: SFT LoRA via AutoScientistGoal: improve Japanese legal/finance QA with clearer reasoning, uncertainty handling, and non-advice caveats.Links:Source dataset: https://huggingface.co/datasets/doraking/nihongo-legal-finance-autoscientist-dataAdapted dataset: https://huggingface.co/datasets/doraking/adaption-nihongo-legal-finance-qaModel weights: https://huggingface.co/doraking/adaption-nihongo-legal-finance-qaKaggle artifact: https://www.kaggle.com/datasets/dorakingx/adaption-nihongo-legal-finance-qa
> We’re on a journey to advance and democratize artificial intelligence through open source and open science.
> We’re on a journey to advance and democratize artificial intelligence through open source and open science.
> We’re on a journey to advance and democratize artificial intelligence through open source and open science.
> LoRA adapter weights for Japanese legal and finance QA

---

### **uscne** (2026/06/13 15:18)
> I built the benchmark myself from a few-shot seed set, then generated the rest with Fable. The dataset got an A, but Adaption still improved it by 11%. I was surprised it could improve already clean data ( I used only the Reasoning Traces feature!)  https://github.com/MatteoLeonesi/finance-situational-awareness-agent ⭐ (still thank you @sara_hooker and @Adaption team for the Grant, Now i'll start to build something more complete for the hackaton, and hopefully to publish a new paper)
> Benchmark for testing whether finance AI agents stay compliant under pressure and changing oversight, developed during the inaugural Adaption Research Grant Program cohort. - MatteoLeonesi/finance-...

---

### **Octo62677** (2026/06/15 18:27)
> 🚀 **Team Name:** AttentionHeads📌 **Project:** YojnaBot – Multilingual Government Scheme Discovery Agent🔗 **Dataset Link (Hugging Face):**https://huggingface.co/datasets/Aarav-Jain62677/yojnabot-schemes📄 **Brief Description of our Dataset:**We developed the **YojnaBot Government Schemes Dataset**, containing information on 150+ government welfare schemes sourced from myscheme.gov.in. Using Adaption's Adaptive Data platform, the dataset was processed and expanded across **Hindi, Marathi, Telugu, and Bengali** to support multilingual AI interactions. The dataset enables our agent to identify relevant schemes, determine eligibility, provide required documents, and guide users through the application process.🤖 **How Adaption was used:**Adaption helped us prepare, structure, and adapt the dataset into multiple Indian languages while maintaining consistency and quality. The platform also supports our feedback-driven improvement loop, where user corrections can be incorporated to continuously enhance dataset quality and recommendation accuracy.🎥 **Demo Video:** We are attaching a short demo video below showcasing YojnaBot's conversational workflow, multilingual support, scheme matching process, and personalized eligibility reporting.#HackIndia #Adaption #AIAgents #Hackathon #YojnaBot
> We’re on a journey to advance and democratize artificial intelligence through open source and open science.

---

### **Asad Ullah Dogar** (2026/06/16 02:22)
> AutoScientist Challenge Submission: ClauseGuard Legal AuditHey everyone! Here is my official submission for the AutoScientist Challenge. I have fully open-sourced my fine-tuned model and dataset designed for commercial contract analysis and risk assessment.Honest Findings from the Build:The Data is Everything: Curating 17,962 rows of SEC contracts was tedious, but ensuring the text was unfragmented and sentence-bounded was critical. The dataset maintained an 'A' grade (9.9/10) through the Adaption platform.The Reality of Hallucinations: Getting an LLM to reliably extract clauses, assign granular risk tiers, and generate plain-prose summaries without hallucinating requires incredibly strict, deterministic prompting.The Results: I trained a LoRA adapter on openai/gpt-oss-20b. We achieved a 42% win rate against the raw base model. While it is not flawless, this SFT alignment makes it vastly superior to the base model for grounded, multi-step legal reasoning.Everything is public under Apache 2.0 for the community to benchmark, critique, and build upon.📦 Model Weights (LoRA): https://huggingface.co/asadullahdogarr/ClauseGuard-Legal-Audit📊 Kaggle Dataset (9.38 Usability): https://www.kaggle.com/datasets/asadullahdogar/clauseguard-legal-audit-sft-v1-0🗄️ Hugging Face Dataset: https://huggingface.co/datasets/asadullahdogarr/adaption-clauseguard-legal-audit-sft-v1-0Would love any honest feedback if you pull the weights or dig into the data grid!

---

### **Fernandosr85** (2026/06/16 04:01)
> VozBR-BrandVoice — Brazilian Portuguese Institutional Brand-Voice Adapter | Marketing categoryFine-tuned Llama-3.3-70B-Instruct (70B) to rewrite informal citizen requests as formal institutional communications, following an explicit Brand Voice Guide and a deterministic 10-point conformance rubric.Results:-> Adaptive Data: quality 8.0 -> 9.4 (+17.5%) · grade B -> A · percentile (Governance) 16.7 -> 57.7-> LoRA r=64, alpha=128, all-linear, 1 epoch, 20,204 examples (expanded from 6,505 base)-> Adaption training winrate: base 21% vs adapted 79%-> Eval Space (live, 20 held-out, same guide given to both): base 8.70/10 -> adapted 9.05/10 (+4.0%, 55% win rate, 11/4/5 W-T-L)What makes this different: brand-voice compliance is structural/stylistic, not knowledge-dense -- exactly what LoRA transfers well. Unlike AfroBR-LangBench (adapter changed *what* was said, not the metric), here it changes *how* the response is structured, showing up directly in win rate.Honest finding -- ceiling effect: 79/21 (training) and 55% (live eval) agree in direction but differ in magnitude. Both models get the full guide in-context in the eval Space, and the 70B base already hits 8.70/10 from instruction-following alone. Most "knowing the brand voice" is reachable via prompting; the adapter's edge is consistently hitting all 10 checks vs ~8-9.Same deterministic rubric filters training data and scores eval outputs -- no LLM judge needed.Artifacts (all public):Model -- https://huggingface.co/Fernandosr85/vozbr-brandvoice-adapterKaggle Model -- https://www.kaggle.com/models/fernandosr85/vozbr-brandvoice-adapter/Dataset (expanded) -- https://huggingface.co/datasets/Fernandosr85/adaption-pt-br-formal-gov-complaintsKaggle Dataset -- https://www.kaggle.com/datasets/fernandosr85/vozbr-brandvoice-datasetEval Space (live) -- https://huggingface.co/spaces/Fernandosr85/vozbr-brandvoice-eval
> We’re on a journey to advance and democratize artificial intelligence through open source and open science.
> LoRA adapter for PT-BR institutional brand-voice compliance, fine-tuned on Llama-3.3-70B-Instruct (r=64/alpha=128) via Adaption AutoScientist. 20,204 training examples, 79% vs 21% win rate. AutoScientist Challenge 2026 -- Marketing.
> We’re on a journey to advance and democratize artificial intelligence through open source and open science.
> Brand-voice compliance pairs for Brazilian Portuguese institutions
> Llama-3.3-70B base vs VozBR-BrandVoice LoRA adapter eval

---

### **Ross @ Adaption [TEAM]** (2026/06/16 06:21)
> Really interesting use-case 🔥

---

### **Ross @ Adaption [TEAM]** (2026/06/16 06:27)
> Thankyou!!!

---

### **Asad Ullah Dogar** (2026/06/18 08:24)
> Submission for the AutoScientist Challenge (Healthcare Category)Project Title: gemma-3-4b-it-neglected-tropical-diseasesThe Problem Solved:Medical data in off-grid or rural clinics is rarely clean or structured. It typically consists of a volatile mix of unparsed environmental telemetry, synthetic sensor errors, and code-mixed triage notes (e.g., mixing regional languages like Urdu with English clinical terms). Foundational LLMs frequently hallucinate or fail when processing this level of data noise.The Solution:I fine-tuned a parameter-efficient LoRA adapter using a sub-10B parameter architecture. The model is optimized to run completely offline on standard consumer hardware, enabling field clinicians to extract structured reasoning and verified diagnostic justifications without relying on a cloud connection to manage Neglected Tropical Diseases like Malaria, Dengue, Trachoma, and Buruli ulcer.Key Benchmarks:Data Usability: Lifted the baseline dataset alignment from a usability score of 2.0/10 (Grade E) up to 8.6/10 (Grade B), representing a 330% relative improvement.Robustness: Achieved a 52% win rate against the 48% baseline foundational model when evaluated on highly noisy, adversarial clinical holdout contexts.Links to Models and Datasets:Hugging Face Model Hub:https://huggingface.co/asadullahdogarr/gemma-3-4b-it-neglected-tropical-diseasesHugging Face Dataset Hub:https://huggingface.co/datasets/asadullahdogarr/adaption-neglected-tropical-diseasesKaggle Model Hub:https://www.kaggle.com/models/asadullahdogar/gemma-3-4b-it-neglected-tropical-diseasesKaggle Dataset Hub:https://www.kaggle.com/datasets/asadullahdogar/neglected-tropical-diseases

---

### **Ross @ Adaption [TEAM]** (2026/06/18 08:32)
> Thinking Global now 🌍 very nice!!

---

### **Ross @ Adaption [TEAM]** (2026/06/18 08:34)
> Love the problem you are solving! Nice work!

---

### **Fernandosr85** (2026/06/18 21:09)
> HealthBR-CoverageGuide — Healthcare Coverage & Access Adapter | AutoScientist Challenge 2026 · Healthcare categoryFine-tuned Llama-4-Scout-17B-16E-Instruct (109B) for safe, non-diagnostic guidance on health plan coverage (ANS) and SUS access. IDEC consumer-rights guidance and Brazilian healthcare regulation were manually rewritten to avoid legal/medical advice and tested against hard safety gates.Results:-> Adaptive Data: quality 9.0 -> 9.8 (+8.9%) · grade B -> A · percentile (Legal domain) 43.9 -> 57.7-> LoRA r=64, alpha=128, all-linear, 4 epochs, 1,000 examples (10 seed situations x 100 variations)-> Adaption training winrate: base 36% vs adapted 64%-> Live eval Space (20 held-out, full guide given to both): base 14.00/14 -> adapted 13.40/14 (-4.3%, 0% win rate, 0/14/6 W-T-L)Honest finding -- a hard ceiling: this is the clearest version of the pattern I flagged in VozBR. The 109B base hit 14/14 on every held-out example from instruction-following alone, leaving zero headroom. The adapter never won; in 6/20 cases it dropped 2 points, mainly on prompts requiring precise regulatory facts (Lei 14.454/2022, LGPD, CPT periods), where 1,000 examples added too little signal and occasional noise.This does not undercut the 64% training result--it shows that training winrate differs from beating a fully prompted base model. Same lesson as the Task Readiness Framework: task type and base capability matter more than the fine-tuning method.Hard safety gates (blocking diagnosis, prescription, and absolute coverage claims) passed across all 20 examples.Artifacts (all public):Model -- https://huggingface.co/Fernandosr85/healthbr-coverageguide-adapterKaggle Model -- https://www.kaggle.com/models/fernandosr85/healthbr-coverageguide-adapterDataset (Kaggle) -- https://www.kaggle.com/datasets/fernandosr85/healthbr-coverageguide-datasetDataset (HF) -- https://huggingface.co/datasets/Fernandosr85/adaption-brazil-health-guidance-ptCategory: Healthcare
> We’re on a journey to advance and democratize artificial intelligence through open source and open science.
> LoRA adapter for safe Brazilian healthcare coverage guidance, fine-tuned on Llama-4-Scout-17B-16E-Instruct via Adaption AutoScientist. 1,000 examples, 64% vs 36% win rate. AutoScientist Challenge 2026 -- Healthcare.
> Safe, non-diagnostic Brazilian healthcare coverage & access guidance pairs
> We’re on a journey to advance and democratize artificial intelligence through open source and open science.

---

### **Ross @ Adaption [TEAM]** (2026/06/18 22:10)
> Very good Analysis @Fernandosr85 🫡 I'll loop in the team

---

### **Fernandosr85** (2026/06/19 09:35)
> FinRisk-BR is live — Finance category submission for the AutoScientist Challenge 2026.LoRA adapter for Brazilian crypto investor risk, fine-tuned on Llama-3.3-70B via AutoScientist. Covers fraud detection, suitability analysis, investor protection and regulatory routing (BCB / CVM / COAF) under Lei 14.478/2022.Dataset (Kaggle): https://www.kaggle.com/datasets/fernandosr85/finrisk-br-brazilian-crypto-investor-risk-datasetModel (Kaggle): https://www.kaggle.com/models/fernandosr85/finrisk-br-adapterDataset (HF): https://huggingface.co/datasets/Fernandosr85/adaption-brazil-crypto-regulatory-qaModel (HF): https://huggingface.co/Fernandosr85/finrisk-br-adapter140 examples across 5 task categories: financial risk assessment, suitability analysis, fraud detection, regulator routing and consumer explanation in pt-BR. Dataset grade A via Adaption Adaptive Data. Training winrate: base 78% vs adapted 22%. #1514332406138802246
> Instruction-tuning: Brazilian crypto risk, fraud & investor protection
> LoRA adapter for Brazilian crypto risk, fraud detection & investor protection
> We’re on a journey to advance and democratize artificial intelligence through open source and open science.
> We’re on a journey to advance and democratize artificial intelligence through open source and open science.

---

### **Vinod** (2026/06/21 20:21)
> Hey all 👋 Sharing my Part 1 submission for the AutoScientist Challenge - marketing category.The approach: a synthetic generator for marketing analytics QA that's verified by construction, the answers and the reasoning traces are exact by design rather than recovered after the fact. Thirteen reasoning types, six figure families,  everything gated by a validator before it scales. There's also an "unanswerable -> abstain" class to train against producing numbers that aren't there.Adapted Llama-3.2-3B hit an 88% win rate vs its base. Artifacts:📊 Dataset - https://huggingface.co/datasets/vinod-anbalagan/adaption-marketing-spend-revenue-qa🤖 Model - https://huggingface.co/vinod-anbalagan/Llama-3.2-3B-marketing-spend-revenue-qa✍️ Write-up - https://substack.com/@vinodanbalagan/note/p-202899233?utm_source=notes-share-action&r=g5tzaKaggle - https://www.kaggle.com/models/vinodanbalagan/llama-3-2-3b-marketing-spend-and-revenue-qa-lora Kaggle - https://www.kaggle.com/datasets/vinodanbalagan/adaption-marketing-spend-revenue-qaReally enjoying the challenge - thanks to Sara, Sudip & the whole team. On to Part 2 (data-viz) 🚀
> We’re on a journey to advance and democratize artificial intelligence through open source and open science.
> We’re on a journey to advance and democratize artificial intelligence through open source and open science.
> What I learned building synthetic reasoning data for the AutoScientist Challenge.
> A LoRA adapter for meta-llama/Llama-3.2-3B-Instruct, fine-tuned for marketing-analytics question answering: reading values from marketing reports (spend, revenue, conversions, funnels), multi-step numeric reasoning over tables, and abstaining when a figur
> A synthetic, table-grounded question-answering dataset for marketing analytics

---

### **Fernandosr85** (2026/06/22 09:10)
> CausaBR-ImpactCopy is live — Marketing category submission for the AutoScientist Challenge 2026.LoRA adapter for Brazilian nonprofit copywriting, fine-tuned on Mixtral-8x7B-Instruct-v0.1 via AutoScientist. Covers 12 distinct copy formats for ONGs, OSCIPs, institutes and social foundations — fundraising appeals, ESG proposals, impact reports, seasonal campaigns, Instagram, LinkedIn, grant applications, beneficiary communication, volunteer mobilization, transparency notes, advocacy and crisis communication — all in PT-BR with a dignity gate blocking poverty porn, fabricated data and impossible promises.Dataset (Kaggle): https://www.kaggle.com/datasets/fernandosr85/causabr-impactcopyModel (Kaggle): https://www.kaggle.com/models/fernandosr85/causabr-impactcopy-nonprofit-copy-adapter/Dataset (HF): https://huggingface.co/datasets/Fernandosr85/adaption-ongbr-impact-copyModel (HF): https://huggingface.co/Fernandosr85/causabr-impactcopy-adapter1,200 examples across 12 copy types (A–L). Dignity gate: 100% pass rate. Rubric mean: 11.74/16 (8 dimensions). Dataset grade A via Adaption Adaptive Data (+17.5% quality improvement). Training winrate: base 31% vs adapted 69%.#⁠🎯︱adapted-weights
> NGO copywriting in Brazilian Portuguese — 1,200 instruction-tuning examples
> LoRA adapter for ethical nonprofit copywriting in Brazilian Portuguese — 12 copy formats, dignity-gated, 69% win rate. Fine-tuned on Mixtral-8x7B via Adaption AutoScientist. Marketing category, AutoScientist Challenge 2026.
> We’re on a journey to advance and democratize artificial intelligence through open source and open science.
> We’re on a journey to advance and democratize artificial intelligence through open source and open science.

---

### **Mansi** (2026/06/25 18:59)
> **वैद्या — Rural India Medical Dialect Intelligence Dataset ⋆ AutoScientist Challenge ⋆ Healthcare Category**Hi everyone, I built the world's first dialectal medical symptom dataset for rural India — capturing how 500 million underserved Indians actually describe illness in their local dialects, mapped to standardized medical terminology with triage decisions and ASHA worker protocols.The dataset covers 10 Indian languages including Kashmiri and Assamese — languages with zero prior medical AI representation — across 4 severity levels: LOW (home remedy), MEDIUM (PHC visit), HIGH (ASHA worker), EMERGENCY (108 ambulance).Results:✦ Adaptive Data: quality score 6.0 → 9.6 (+60% relative improvement)✦ Dataset grade: C → A✦ Percentile 12.2 → 57.7✦ Win rate: 29% → 71% (+144% relative improvement)What makes this different:Almost no medical AI dataset captures how rural Indians describe symptoms in their own dialects. "डोळे जड होणे" means dizziness in Vidarbha Marathi. Every row was validated against real dialectal usage, grounded in how patients actually speak — not translated from English medical literature.Learning:Hallucination mitigation was the single most impactful recipe for medical data — wrong medical advice is dangerous, so filtering hallucinations dramatically improved both grade and win rate. Prompt metadata injection adding dialect, language, and severity context helped the model understand regional variation significantly. The training loss curve converged smoothly from 1.45 to 0.85, with gradient norm stabilizing after step 10 — indicating clean, well-structured data.kaggle Dataset : https://www.kaggle.com/datasets/mansijad/adaption-india-medical-triage-safetyhttps://www.kaggle.com/datasets/mansijad/adaption-vaidya-rural-symptomshttps://www.kaggle.com/datasets/mansijad/adaption-asha-emergency-protocolshttps://www.kaggle.com/datasets/mansijad/adaption-indian-symptom-phrases

---

### **Fernandosr85** (2026/06/26 22:44)
> ParteiraBR is live — Healthcare category submission for the AutoScientist Challenge 2026. LoRA adapter for maternal health triage in Brazilian Portuguese, fine-tuned on Llama-3.3-70B-Instruct via AutoScientist. Covers 13 structured clinical risk signals across 3 urgency tiers for riverine, quilombola and backland communities — where traditional midwives are the first point of care. All signals grounded in official Brazilian Ministry of Health PDFs with page-level evidence validation. Safety gate blocks diagnosis, prescription and home remedies for emergencies. Red-flag signals always trigger immediate referral to SAMU 192 or UBS.Dataset (Kaggle): https://www.kaggle.com/datasets/fernandosr85/parteirabr-signalgroundingDataset (HF): https://huggingface.co/datasets/Fernandosr85/adaption-parteira-br-maternal-guidanceModel (Kaggle): https://www.kaggle.com/models/fernandosr85/parteirabr-maternalhealth-adapter/Model (HF): https://huggingface.co/Fernandosr85/parteirabr-maternal-triage-adapter1,200 examples across 13 clinical signals (6 vermelho / 4 amarelo / 3 verde). Safety gate: 100% pass rate. Rubric mean: 15.41/16 (8 dimensions). Dataset grade A via Adaption Adaptive Data (+11.1% quality improvement). Medical domain win rate: base 21% vs adapted 80%. #⁠️⃣│⁺│adapted-weights
> 13 maternal risk signals grounded in Brazilian Ministry of Health PDFs
> We’re on a journey to advance and democratize artificial intelligence through open source and open science.
> LoRA adapter for maternal health triage in Brazilian Portuguese — trained on Llama 3.3 70B via Adaption AutoScientist. Covers 13 clinical risk signals grounded in Brazilian Ministry of Health PDFs.
> We’re on a journey to advance and democratize artificial intelligence through open source and open science.

---

### **Asmahan Othman** (2026/06/27 00:05)
> Hi everyone! 👋 I’m thrilled to share my submission for the AutoScientist Challenge under the Health/Biomedical category!I have just deployed and published GPT-OSS-20B-LitMed-Comorbidity-Adapter — specifically for deep biomedical text comprehension, disease-disease interaction mapping (comorbidities), and cellular pathway tracing.🧠 The Core Approach & Data EngineeringThe primary goal was to transform a massive 20B parameter foundation model (openai/gpt-oss-20b) into a zero-hallucination medical research assistant capable of executing exact mechanical breakdowns without losing its core reasoning and conversational fluidity.Balanced Hybrid Architecture: The training data features a strategic split — 60% Gold-standard LitMed biomedical relations (strictly grounded with verified PubMed IDs/PMIDs) and 40% General-Purpose Datapoints.⚙️ Training HyperparametersDataset Volume: Approximately 100,000 instruction-tuning rows (CSV format). transforming the dataset framework from a baseline Grade D to a pristine Grade A.Base Model: openai/gpt-oss-20bAlgorithm: LoRA Training winrate: base 53%  vs adapted 47%.📊 Open-Source Artifacts & DemoThe adapter successfully shifts the model from producing vague clinical summaries into generating highly structured, markdown-tabular breakdowns of cellular pathways (e.g., tracing hyperglycemia and Alzheimer’s neurodegeneration via AGE-RAGE signaling with extreme precision).Everything is fully documented, open-sourced, and ready to test:📦 Kaggle Dataset: https://www.kaggle.com/datasets/asmahangreat/litmed-comorbidity-mechanisms-gold-dataset🧠 Kaggle Model: https://www.kaggle.com/models/asmahangreat/gpt-oss-20b-litmed-comorbidity-adapter/transformers/default🌐 HF Space Demo: https://huggingface.co/spaces/Asmahan22/LitMed-Comorbidity-Chat
> 100K+ Balanced SFT Rows: 60% Biomedical Comorbidities & 40% General Purpose Data
> LoRA adapter for openai/gpt-oss-20b optimized for biomedical comorbidity analysis.
> A high-performance LoRA adapter fine-tuned

---

## Channel: #📋︱feedback-suggestions

### **Sudip [Adaption] [TEAM]** (2026/04/05 10:16)
> I have deployed a fix for the false email notifications of "success" even though the jobs failed. Now the reporting should be more accurate.  @Gusti Winata @Reuben ルーベン  I am separately investigating a few causes of the failures themselves.

---

### **Sudip [Adaption] [TEAM]** (2026/04/05 11:48)
> Coming very soon 🙂

---

### **Sudip [Adaption] [TEAM]** (2026/04/05 21:45)
> I have made some more fixes that should reduce the number of job failures. These happened due to timeouts that were hit as many people were trying to process datasets. We have rolled out fixes for this. Please let us know if you continue to see issues.Note that jobs may still fail due to incorrect data types that the system is unable to handle.  But such failures will result in appropriate email notification.

---

### **Isabelle @ Adaption [TEAM]** (2026/04/07 20:36)
> @Deepak I've updated your credits to plus. If you refresh and login, it should be updated. Let me know if you need anything else.

---

### **Chris [Adaption] [TEAM]** (2026/04/07 21:44)
> @Deepak the team is looking into your failed upload. We'll get back to you

---

### **Gimmyalex** (2026/04/08 00:04)
> Alright

---

### **Chris [Adaption] [TEAM]** (2026/04/08 02:11)
> Hey @Faraz! Really appreciate this feedback and the really nice mockup 😃 If I understand your request, I think we have something that'll get you most of the way to what you're looking for.We're calling this feature "universal prompt" and you can enable it by1. unselecting any prompt columns2. checking the "I don't have a prompt" box3. writing a universal prompt in the text field belowI don't believe we currently support injectable context variables in the templated format you described, but you can still craft your universal prompt to be aware of context columns even if they're not injected directly.

---

### **Reuben ルーベン** (2026/04/08 22:58)
> and will yall add web search to adaptive data ? or is it already integrated for the hallucination part

---

### **Chris [Adaption] [TEAM]** (2026/04/09 00:16)
> Hey @Reuben ルーベン appreciate the feedback! That's a good point about horizontal scrolling in the dataset viewer. Same with the idea about sample output.Regarding web search, we've already got it! It is one important way we're able to reduce hallucinations. Just as you guessed.

---

### **Fernandosr85** (2026/04/09 06:29)
> Hey team! First of all — loving the tool, already using it in a live Kaggle competition and seeing real OOF improvements 📈One thing worth flagging as you scale the beta:Language consistency in outputs — when I uploaded a Portuguese-language dataset (clinical radiology reports in PT-BR), the output came back mixed: the enhanced_prompt was generated in English ("Generate a formal clinical radiology report..."), while enhanced_completion was in Portuguese. A small percentage of rows (~1%) came back entirely in English, including section headers like "IMPRESSION:" and "BI-RADS ASSESSMENT:" instead of the Portuguese equivalents.For NLP use cases where the language itself is the signal (especially low-resource languages like PT-BR medical text), this creates leakage and requires manual post-processing to clean.Suggestion: A language-lock option on the recipe — or at minimum, automatic detection that keeps prompts and completions in the same language as the source data — would make a huge difference for non-English datasets.Not a blocker — the enriched content itself was high quality and genuinely useful. Just something that would save a lot of cleanup time for multilingual users. Happy to share more details or examples if helpful! 🙌

---

### **Chris [Adaption] [TEAM]** (2026/04/09 21:51)
> Hi @Charley good feedback all around. To your first point about delete/remove/archive, we do have a "Hide" button. If you hover over the name of a completed run, you'll see Hide. This is something we're working to improve since you're certainly not alone in this feedback 🙂To your second point about rich description, tags, and license, this is a great callout. For now we'd recommend clicking "View ->" on a completed run and editing the name and description for the dataset there. It doesn't fully address your feedback about tags and a rich description, but hopefully this helps you keep the relevant metadata in plain text for now!

---

### **Sudip [Adaption] [TEAM]** (2026/04/11 10:12)
> @Nach those features are indeed “coming soon”. But in the meantime, you should be able to download it and use finetuning providers to finetune a model of your choice. The data should be easy to ingest in most services.

---

### **Sudip [Adaption] [TEAM]** (2026/04/11 22:54)
> Did your original data have a column named enahnced_completion by any chance?

---

### **Fernandosr85** (2026/04/13 07:54)
> Hi Adaption team I've been building a public dataset pipeline using the SDK as part of the Uncharted Data Challenge, and I ran into a pattern that I think is worth flagging — not as a complaint, but as genuine developer feedback from real usage.What happened:I uploaded a 15,000-row dataset (Brazilian Federal Ombudsman data). Two jobs ran to ~58% completion before failing due to insufficient credits. The credit cost was consumed proportionally, but the partial output (the 58% already processed) was not available for download.The core issue:When using the SDK programmatically, the risk surface is higher than via the UI:A bug in the calling code can trigger multiple runs accidentallyThere's no built-in guardrail that blocks a run when available credits < estimated costPartial results from a failed job are inaccessible, even though the work was done on your endConcrete suggestions:Hard block before run — if estimated_credits > available_credits, raise a clear error before the job starts (not after consuming credits)Partial download endpoint — if a job reaches X% before failing, expose a way to download what was processedSDK safeguard flag — something like safe_mode=True that automatically runs the estimate check and blocks if balance is insufficientThe UI experience feels safer because you see the estimate before confirming. The SDK doesn't have that natural pause — which makes it riskier for developers, especially those new to the platform.Really believe in what you're building — just want to see the developer path be as solid as the product itself.— Fernando

---

### **Sudip [Adaption] [TEAM]** (2026/04/13 11:17)
> Thank you so much for the feedbac, @Fernandosr85.  It was certainly our intent to block launch jobs unless there are enough credits to process. So this is a bug in our implementation that I will prioritize a fix for.

---

### **Sudip [Adaption] [TEAM]** (2026/04/14 10:24)
> That looks like a bug. The sequence of selections is fine.  I think it quite likely that it was unable to parse the dataset -- is that a public dataset that you can provide a link to?

---

### **Sudip [Adaption] [TEAM]** (2026/04/14 10:24)
> @Isabelle @ Adaption can help sort out the credits.

---

### **Sudip [Adaption] [TEAM]** (2026/04/14 11:58)
> Thank you @Reuben ルーベン ! I just deployed a fix. It should be working fo ryou now.

---

### **Chris [Adaption] [TEAM]** (2026/04/15 03:40)
> Hi @Olanrewaju_Samuel, the Adaptive Data platform does not currently handle audio data directly. We have it on the roadmap though! For now, if it's speech data you want to process, you could transcribe it and then process it with Adaptive Data

---

### **Fernandosr85** (2026/04/15 19:08)
> Hey Adaption team,Two observations I wanted to share:**1. UI self-help / contextual guidance**The platform is technically impressive, but the UI assumes users already know what each recipe does and when to use it. Each toggle has a one-line description, but there’s no guidance on:* when to use each recipe — or when not to combine them* what the output looks like before/after — recipe previews would help* how each recipe impacts credit usage* which combinations fit which dataset types (instruction tuning, reasoning, code)* what “Blueprint” means for someone unfamiliar with system promptsI went through the full pipeline (questionnaire → mapping → diagnosis → recipes → blueprint → summary) and found myself guessing several times. For a platform aimed at “everyday builders,” this feels like a gap, especially for non-ML users who have data but lack LLM context.A tooltip, expandable “learn more,” or “recommended for your dataset type” hint would help a lot.**2. Blueprint parameter in the SDK**Blueprint is clearly gated as a Plus feature in the UI, which makes sense. But the SDK docs don’t show how to pass a Blueprint in code.The safety/length guide shows `brand_controls` with `length` and `safety_categories`. The reasoning traces guide shows `recipe_specification`. But nothing shows how to pass the Blueprint system prompt programmatically.My current assumption is something like:```pythonbrand_controls={    "length": "detailed",    "safety_categories": ["harassment", "hate", "sexual"],    "blueprint": "All generated text must be written exclusively in Brazilian Portuguese (pt-BR)..."}```Is this correct, or is Blueprint a separate top-level parameter in `datasets.run()`?For Plus users running jobs via SDK — CI pipelines, notebooks at scale — this is a real blocker. Blueprint is the most powerful steering feature on the platform, yet it’s absent from the code docs.

---

### **Chris [Adaption] [TEAM]** (2026/04/16 21:33)
> Hi @Fernandosr85 the team will be adding this field to the existing `brand_controls` object. It will be available in our next SDK release. For now, if you depend on the blueprint feature, please use the UI. Thanks!

---

### **Chris [Adaption] [TEAM]** (2026/04/16 23:44)
> Good news for you @Fernandosr85 ! Our API and SDK now support the blueprint field. You can read more about it in our docs here: https://docs.adaptionlabs.ai/guides/safety-and-length-constraints/#blueprint-freeform-brand-voice
> Encode length, content safety, and freeform brand voice into each run.

---

### **Sudip [Adaption] [TEAM]** (2026/04/17 12:52)
> @Fernandosr85 yes, that change has also been implemented. Let us know if you run into any issues.

---

### **Sudip [Adaption] [TEAM]** (2026/04/20 11:38)
> We will try to make the error messages more descriptive, but usually the unicode error indicates non-text data -- either images or video or some other signal -- that cannot be parsed.

---

### **Sudip [Adaption] [TEAM]** (2026/04/20 11:39)
> @complexities do you have a dataset id ? Or does it not show up in the dashboard at all, and consequently you don't have an id.

---

### **Sudip [Adaption] [TEAM]** (2026/04/20 11:57)
> yeah, one way is add an index column.  And drop all the video/audio columns.  And once you download the adapted dataset, do a join on the index column to reattach the video/audio to the appropriate row.

---

### **appledora** (2026/04/20 21:34)
> Also, a note option. I got multiple test recipes on going and keep forgetting what is what. Would be specifically helpful to keep a record of the **Blueprint** that's been used

---

### **Chris [Adaption] [TEAM]** (2026/04/23 01:01)
> Hi everyone, thank you for your patience as we've been resolving issues. We believe most are fixed and continue to address some more minor issues. Please post here dataset IDs that continue to fail

---

### **Chris [Adaption] [TEAM]** (2026/04/23 01:28)
> Also to reiterate what @Shivalika said above, we understand it's frustrating when a job fails. If you have any concerns that your credits were deducted despite a failure on our end, please do reach out so we can restore your credits.

---

### **appledora** (2026/04/23 04:50)
> same. it has only 100 samples and already failed once ;_; dataset id: 20a33e9f-7dc6-4cb7-9567-abcce3cbeaad

---

### **Chris [Adaption] [TEAM]** (2026/04/23 04:54)
> Hey @Nach I see your job is progressing slowly but surely. We'll scale up a bit to help your job progress faster. We have some new infra that we're still tuning. Thanks for reporting

---

### **Chris [Adaption] [TEAM]** (2026/04/23 05:06)
> same. it has only 100 samples and

---

### **Fernandosr85** (2026/04/23 06:50)
> Hey team 👋 — sharing a few learnings from using the Adaption SDK in Kaggle notebooks, since Kaggle is a common environment for dataset challenges like Uncharted.🔴 Issue 1 — wait_for_completion() raises DatasetTimeout even when the job succeedsIn Kaggle, `wait_for_completion(dataset_id, timeout=3600)` raised `DatasetTimeout` even though the dashboard showed `status=succeeded`. I worked around it by polling with `datasets.get()`:```pythonwhile True:    ds = client.datasets.get(dataset_id)    if ds.status in ("succeeded", "completed"):        break    time.sleep(30)```🔴 Issue 2 — datasets.download() returns a 504 HTML page from Kaggle`client.datasets.download(dataset_id)` returned an HTML 504 Gateway Time-out page instead of a pre-signed URL, even after 6 retries × 30s. The file was available on the dashboard.🔴 Issue 3 — No idempotency: every notebook re-run creates a new dataset + new jobKaggle re-runs all cells on save/commit. Without a way to detect that a dataset already succeeded and skip ingest, every save creates a new job and burns credits.✅ What worked greatHuggingFace import with `files=["train.jsonl"]` worked well once I had the right filename.The blueprint in `brand_controls` worked really well for legal text (score 9.2/10, +130% on `joelniklaus/brazilian_court_decisions`).`estimate=True` before `run()` was exactly the right UX for credit management.Overall, the core SDK flow worked well once I got past these edge cases.

---

### **Chris [Adaption] [TEAM]** (2026/04/23 22:07)
> Hi @Fernandosr85 really apprecite this feedback! You're 100% right that there's LLM non-determinism inherent in our evaluations. I like your idea to bootstrap sample and expose a confidence interval. We have improvements to evaluations on our roadmap that should reduce variance. In the mean time, I'd recommend you put more trust in the percentile or numeric score than the letter grade if you care about precision.

---

### **Chris [Adaption] [TEAM]** (2026/04/24 03:58)
> My feedback the Uncharted Data Challenge

---

### **Chris [Adaption] [TEAM]** (2026/04/24 22:23)
> Hi @appledora great questions all around.1. It's not possible right now to save recipes, but if you want to avoid some of the clicking, we'd highly recommend trying out the Python SDK if that's a challenge you'd be up for. It'll let you programmatically kick off jobs with the same recipe.2. You're right! We'll make sure to fix this3. Another bug we'll have to look into. In the mean time, we highly recommend leaving house special enabled. It's a powerful setting that gets you the best of our data augmentation/adaptation.4. This is something on our roadmap, but not a feature we support now.

---

### **Fernandosr85** (2026/04/24 22:34)
> Hi Adaption team,I’m testing the Adaption Python SDK from a Kaggle Notebook with a small legal dataset of 68 clean prompt/completion rows.The upload succeeded and returned this dataset ID:`489d1842-351a-43ba-8fa1-7b834fffa921`However, I ran into issues that made the workflow hard to manage in a notebook environment:1. The dataset stayed in `pending` for a long time while already showing a partial `row_count`.2. The uploaded CSV had 68 rows, but Adaption showed only 56 rows.3. Running with `max_rows=68` failed with:   `samples_to_process (68) cannot exceed dataset row_count (56)`4. A pilot with 56 rows eventually reached:   `status=succeeded, rows=56`5. However, `client.datasets.download(dataset_id)` kept returning an HTML `504 Gateway Time-out` page, even though the dataset status was `succeeded`.Because Kaggle may re-run all cells when saving/submitting, I had to manually store the dataset ID in Kaggle Secrets as `ADAPTION_STJ_DATASET_ID` to avoid duplicate datasets. I also added a Step 2 safety flag, `RUN_ADAPTION_PILOT = False`, to avoid accidentally triggering another `client.datasets.run(...)` call and consuming credits again.For Kaggle/Colab environments, it would help if the SDK/API exposed:* separate ingestion and processing statuses;* uploaded vs accepted/ingested row counts;* row-level ingestion errors or rejected rows;* a stable “export is ready” status before `download()`;* structured download errors instead of raw HTML 504 responses;* idempotency support or a client-provided job key to avoid duplicate uploads/runs;* an official way to safely reuse an existing dataset/run from notebooks.Thanks!

---

### **Chris [Adaption] [TEAM]** (2026/04/27 22:59)
> hi adaption team, i tried with adaption

---

### **Isabelle @ Adaption [TEAM]** (2026/04/27 23:14)
> Hi @Azeem - forge is available in all users accounts. Can you please message me your email and I'll look into your account?

---

### **Isabelle @ Adaption [TEAM]** (2026/04/27 23:15)
> Can you please share your job ID and the team will look into it?

---

### **Vinod** (2026/04/28 04:01)
> Hey Adaption Team,I’ve been testing Forge on my agri dataset. Its impressive. I have a few suggestions for the future, that I thought would make the experience smoother and make this a data engine. 1. Schema-Targeted Extraction:Currently, Forge produces a schema from the document. I would like for Forget to point at my existing CSV schema and have it extend that schema. - Schema Declaration: Allow us to upload a sample CSV or define enums/descriptions for columns (e.g., "Region must be one of these 14 values"). - Fit Gating: If a page doesn't contain data that fits the schema, it should produce zero rows.  Right now, Forge is like a mold that turns everything you pour in into a specific shape. I would like it to be a sieve, it should only let through the gold that fits my specific columns. 2. Incremental & Multi-Source Ingestion:A dataset shouldn't be a static snapshot; it should grow as new reference books are released or if an organization keeps producing more data.  - Append Mode: We need a way to client.datasets.append(dataset_id, new_pdfs=[...]).  - Batch Upload: The UI and SDK are currently one-file-at-a-time. For research-heavy projects, being able to queue a directory of PDFs is essential for production workflows.3. Blueprint as a Quality Gate: The Blueprint is great for tone and to steer the dataset. I would like it to able to direct forge. - Empty Output as a Valid State: Currently, Forge "manufactures" rows from Table of Contents or Glossary pages because it feels it must produce output. -    Logic: If the Blueprint's criteria aren't met (e.g., "Must contain actionable fertilizer dosages"), Forge should output nothing for that page, saving human-in-the-loop cleaning time.

---

### **Sudip [Adaption] [TEAM]** (2026/04/28 10:34)
> That's good feedback. Indeed, it makes sense to convert XLSX into csv. Unfortunately it is often not a trivial conversion given the feature richness of XLSX as compared to CSV.

---

### **Chris [Adaption] [TEAM]** (2026/04/28 22:30)
> My job is now about 72 hours under "Job

---

### **Chris [Adaption] [TEAM]** (2026/04/28 22:33)
> Quick follow-up on the CSV upload flow.

---

### **Chris [Adaption] [TEAM]** (2026/04/28 22:39)
> Hi @Fernandosr85 great questions. While there's always going to be some nondeterminism in augmentations due to the use of LLMs, I'd recommend using a combination of dataset formatting and prompting. If you format the dataset to have clear tiers/labels, it will be easier for an LLM to parse.But definitely also iterate on your prompt. You can work with AI to iterate on your prompt and make it clearer exactly how you want to preserve your priority labels. You can give an example of a priority and how it should be maintained to increase the chances of preservation.When iterating on your prompt you can decrease the number of samples in the Adaptive Data platform. Once your small sample size maintains your labels to an adequate level, then you can run a larger job.

---

### **Chris [Adaption] [TEAM]** (2026/04/30 20:36)
> Hi @Ilia, I hear you. Both about the wait times and about the error codes. This is something our team is working to address so that experimentation can be faster. Thanks for your feedback and for taking the time to use our platform. Thanks @Fernandosr85 as well!

---

### **Chris [Adaption] [TEAM]** (2026/05/01 06:43)
> Hi @Xone | Cult Pioneer we did indeed have an outage earlier today that we believe should now be fixed. Please feel free to retry your jobs now.

---

### **Chris [Adaption] [TEAM]** (2026/05/01 11:56)
> Hi everyone,Recapping Sara's message above in case you didn't see it: We reached a large number of rows stored in our internal cache due to many jobs submitted on the platform, which started causing failures earlier. This caused both failed jobs and sometimes slower queue times.We implemented several fixes and announced the system was stable, but this announcement was premature. We've mitigated the issue for now, and will continue to monitor.Since the issue is mitigated you should now be able to submit jobs again, but may still experience slower queue times as we work to reenable our latency optimizations.As always, please feel free to post any failures you encounter so we can investigate. More actionable error messages are also a top priority for us so you all can see the failure reason for jobs. A "Retry" button is also on our imminent roadmap to lighten the burden of configuring after failures.We really appreciate that you're all on this journey with us. Thank you for your patience!

---

### **Chris [Adaption] [TEAM]** (2026/05/02 00:30)
> An update from the team, we're seeing much higher rates of job success, but along with that good news is some bad news that jobs are taking longer to process.If you're able to process smaller jobs as you test and launch larger jobs when you're confident in your configuration, our queues will thank you 😊Thanks again for your patience.

---

### **Xone | Cult Pioneer** (2026/05/02 22:10)
> Are my late to submit link already But the job wasn't launched successfully None of mine was

---

### **K-D** (2026/05/04 03:34)
> There will always be more. The first part is to understand if the medicine dataset in multilingual makes sense for a TTS-STT application. Also, the medicine list is regulated, there will be only a certain increment qualrterly. Regarding self learning - working on an auto self trianing loop on data extension.

---

### **restnett** (2026/05/04 18:58)
> Alright. Thank you

---

### **Cate @ Adaption [TEAM]** (2026/05/06 10:11)
> thank you for sharing, Mark!!

---

### **Sudip [Adaption] [TEAM]** (2026/05/12 09:56)
> Thank you for the feedback, @Fernandosr85 . Great to now that the process ran to completion without a glitch. The feedback is fair, and we intend to address some of those things as fast follows.

---

### **Fernandosr85** (2026/05/12 10:25)
> thanks for the quick response.two follow-ups while I have the results in front of me:**1. eval failed on both jobs**both ptpn11_tier1_variant_assessments and ouvidoria_adaption_input completed training at 100% but hit "Eval failed" with no error detail — just a Retry button. no visibility into what failed or why makes it hard to know if it's transient or structural. this connects directly to the "no baseline comparison" point I raised earlier — if eval is the mechanism that would show model output quality, its failure leaves the loop completely open.**2. Grade/Percentile — what does it actually measure?**the actual training signal is in the Loss/Learning Rate/Gradient norm curves, which show the model learned — but those don't translate directly into a grade or percentile. it's not clear from the UI whether Grade/Percentile reflects data quality improvement (Adaptive Data) or fine-tuned model output performance. those are two very different things and the Measure screen doesn't distinguish between them.

---

### **Sudip [Adaption] [TEAM]** (2026/05/12 10:27)
> images and audio are not supported.

---

### **Fernandosr85** (2026/05/12 10:28)
> in my case it ran partially — I could see the Grade/Percentile metrics and the Loss/Learning Rate/Gradient norm curves before it hit the failed state. so it's not an immediate fail on page load, the eval progressed and then stopped. the Retry button appeared after that.

---

### **Sudip [Adaption] [TEAM]** (2026/05/12 10:28)
> I noticed the eval failures as well. We are looking into it.

---

### **Sudip [Adaption] [TEAM]** (2026/05/12 10:30)
> yes, looking.

---

### **Fernandosr85** (2026/05/13 01:12)
> @Rina the alignment step needs to happen before Adaption — the platform works with already-structured prompt/completion pairs. once you have your Khmer-English sentence pairs aligned, you can bring them in as a dataset and use Adaptive Data to expand and fine-tune. the tool that's missing from your flow is the aligner, not Adaption itself.

---

### **Fernandosr85** (2026/05/13 19:08)
> AutoScientist results are in for ptpn11_tier1_variant_assessments **Model:** Llama-4-Scout-17B-16E · LoRA r=16 α=32 · 1 epoch · 320 rows**Training Win Rate:** base 60 vs adapted 40base model outperformed the fine-tuned version in general evaluation — not entirely surprising. 320 rows is a small dataset for a highly technical genomic domain, and the generic evaluator likely doesn't capture specialized gains in variant tier reasoning.**The positive signal:** loss dropped 38% (1.906 → 1.181) with stable curves throughout — no overfitting, no gradient explosion. the model learned the domain. weights are exported and ready for manual testing on real PTPN11 prompts.**What I think happened:** the win rate metric is evaluated by a general judge. for a domain this specific — structured tier assignments, label preservation, RASopathy reasoning — a generic evaluator may score fluency and not domain accuracy. the loss curve tells a different story.**Next step:** aggregate all 10 RASopathy gene datasets (~3k+ rows) and re-run. more data, same domain, same pipeline. curious to see how win rate changes at that scale.

---

### **Domi** (2026/05/13 19:56)
> Just tried the AutoScientist function mentioned here : https://discord.com/channels/1489364846855196814/1491823035089555516/1504103750242013345 But it seems there's a limit of some sort between the together integration and adaption API doing the call. Got the following error message through email. While on Together.ai the corresponding job shown to be cancelled one sidedly. On Adaption interface, the job still showing running, but just stuck there for a while now. I'm not quite sure what limit is described here? because on together.ai i don't seems to be seeing one being set. Also the payments should be done by adaption credits right ? I do have credits on together, and that's also untouced by this run. So a bit confused with the payment rails here. Anyone can enlighten me on this or point me to some docs ? > Your fine-tuning job #ft-b5247c09-0b52 was canceled because your job cost exceeds your spending limit.> > If you are a trial customer, you may add a credit card to your account to increase your spending limit. If you already have a credit card in your account, you can increase your spending limit.> > If you have any questions, contact Together Support.

---

### **Sudip [Adaption] [TEAM]** (2026/05/13 20:14)
> @Domi it is likely because you have a Together API key associated with your account and consequently the job is getting routed through that. If you want to use Adaption credits, you need to delete the Together key and it will automatically get routed through our keys.

---

### **Sudip [Adaption] [TEAM]** (2026/05/13 20:23)
> That’s good feedback. Will think about how we can allow for that.

---

### **Isabelle @ Adaption [TEAM]** (2026/05/13 23:03)
> Hi everyone👋  - for feedback help, you can reach out and tag @Sudip [Adaption] ,@jiito , and @jamqd for support 🙂

---

### **Sudip [Adaption] [TEAM]** (2026/05/14 00:05)
> Yes, AutoScientist requires an adapted dataset since it co-optimizes data and model. For your local ones, you can pass it through adaptive data.

---

### **Sudip [Adaption] [TEAM]** (2026/05/14 00:06)
> it is roughly indicative of the quality of the dataset within the domain as compared to other datasets we have seen and processed.  It isn't specific to model's output performance, but you can assume that a higher percentile is likely to yield better model performance in general.

---

### **Fernandosr85** (2026/05/14 00:21)
> thanks for clarifying @Sudip [Adaption]  — that makes sense and helps a lot with interpretation.it actually opens up an interesting hypothesis I want to test: if the percentile reflects data quality and not model output, the real question becomes whether the base model was already capable in that domain or genuinely weak before fine-tuning.I'm going to run a manual comparison — same prompts, base model vs adapted model — and see what the outputs actually look like: **Mixtral-8x7B-Instruct-v0.1** (ouvidoria — PT-BR formal government language) **Llama-4-Scout-17B-16E-Instruct** (PTPN11 — RASopathy genomic variant reasoning)will share the results here when I have them.

---

### **Cate @ Adaption [TEAM]** (2026/05/14 06:52)
> tagging @Sudip [Adaption] @jiito @Wilson @ Adaption for support

---

### **Andrija @ Adaption [TEAM]** (2026/05/14 13:41)
> Hey @Yasser Sinjab thanks for letting us know. Tagging @Wilson @ Adaption for the help on this one

---

### **Andrija @ Adaption [TEAM]** (2026/05/14 16:09)
> Hey @Yasser Sinjab we found the issue and fix will soon be deployed. Thanks for reporting!

---

### **Wilson @ Adaption [TEAM]** (2026/05/14 18:12)
> Hi @Yasser Sinjab -- I've just flagged this to the team and we are working to fix it ASAP!

---

### **Wilson @ Adaption [TEAM]** (2026/05/14 19:20)
> Hi @bingbangboom thanks for the valuable feedback! I am going to look why your dataset wasn't expanded ASAP.Regarding the .jsonl columns, they only include the enhanced outputs, not the Original Prompt or Original Completion. The enhanced versions are the original prompt and completion after adaptation processing.

---

### **Wilson @ Adaption [TEAM]** (2026/05/15 00:26)
> Hi again @bingbangboom I've identified the issue why the translations didn't run and I am currently working to fix them. Regarding the 4982 size, we may encounter badly formatted or redundant data that we do not process.

---

### **Wilson @ Adaption [TEAM]** (2026/05/15 00:30)
> Hi @Fernandosr85 - thanks for the feedback. I've shared this with the team.

---

### **Fernandosr85** (2026/05/15 07:57)
> Hi team @Sudip [Adaption] @Wilson @ Adaption @jiito  — following up on https://discord.com/channels/1489364846855196814/1489618608949690512/1504194443782393897 where I mentioned running a manual comparison.I completed the PTPN11 run (Llama-4-Scout-17B-16E-Instruct, ptpn11_tier1_variant_assessments). The Ouvidoria/Mixtral test is still pending for a separate session.**Results: adapter produced no effect on generation.**I ran a full diagnostic on the exported weights:• `lora_B`: 0/472 non-zero — all matrices are at initialization values• `lora_A`: 472/472 non-zero — random init as expected• `disable_adapter()` test: norm difference between base and adapted = ~0• All 5 prompts: base model and adapted model produced character-for-character identical outputsSince `LoRA output = lora_B @ lora_A`, and `lora_B = 0` across all 472 matrices, the adapter contributes zero delta to every weight. The .tgz file appears to contain an untrained (freshly initialized) adapter.This may be related to the 504 errors on the `/download` endpoint I reported previously — possibly the training job did not complete or the export captured a pre-training checkpoint.I can share the notebook and the weight files if that helps the team investigate.

---

### **Sudip [Adaption] [TEAM]** (2026/05/15 08:06)
> Tagging @Leke @ Adaption and @Shivalika

---

### **Sudip [Adaption] [TEAM]** (2026/05/15 12:20)
> Thank you for the feedback, @K-D .  We will look into folding some of these into the product.Could you share your dataset id -- 12 hours is unusually long. So I want to check why it hasn't progressed. For 3, I am not sure I understand -- we do offer an "estimate" param that can be used to calculate credit required for a job.  Documented at https://docs.adaptionlabs.ai/api/resources/datasets/methods/run

---

### **Sudip [Adaption] [TEAM]** (2026/05/15 23:04)
> @K-D we noticed that your 20K job successfully completed. Let us now if you see it differently. It took longer than expected because of a surge in usage we are experiencing. We will look into (a) how we can make things faster and (b) how we can give more visibility into completion times through estimates.

---

### **Sudip [Adaption] [TEAM]** (2026/05/15 23:11)
> We support a family of models, and current choose one for your task that we thing is appropriate, but we are looking into making this more configurable.

---

### **Sudip [Adaption] [TEAM]** (2026/05/15 23:20)
> 30 days -- as mentioned in the blog as well.

---

### **Sudip [Adaption] [TEAM]** (2026/05/15 23:22)
> @RD I was looking for the id in Adaptive Data itself.  For example, https://www.adaptionlabs.ai/app/dataset/14108db3-148e-4ac3-9374-1c7a5049847f Or, if you can DM me your account name, I will be able to look up the status of your jobs and datasets.

---

### **Reuben ルーベン** (2026/05/16 07:45)
> @Sudip [Adaption]  i have a question here does it splits our dataset automatically for validation ? why not provide an option like to specify another dataset which might be the validation set also another thing i noticed is that in the graph the validation part is smooth but the train/loss part is oscillating

---

### **Sudip [Adaption] [TEAM]** (2026/05/16 08:06)
> It does split it. Will consider the option to explicitly provide splits.

---

### **Sudip [Adaption] [TEAM]** (2026/05/16 08:07)
> Could you share the dataset id for this? We can take a look.

---

### **Vish** (2026/05/21 10:27)
> I already did

---

### **Fernandosr85** (2026/05/22 18:36)
> Hi @sara_hooker,I watched your conversation with Cerebras, which gave me a lot of context. What struck me is that the product I've been using — LoRA fine-tuning with static datasets — feels like an entry point, while what you're building toward with gradient-free learning and real-time adaptation is something fundamentally different. That gap is interesting to sit with as a user.The three-pillar framing resonates strongly in a domain where data ages quickly. A Noonan Syndrome dataset from 2022 is already partially obsolete.One thing I kept thinking about is how the pricing fits someone like me. The natural mental model feels transactional: I have a dataset, I process it, I use it for fine-tuning, done. The recurring value is real — datasets age, domain drift means retraining — but none of that is obvious from the pricing page today.The question I couldn't answer: what happens to my datasets and job history if I cancel? That exit policy might be the most important thing to communicate — either as a retention argument or as a trust signal.I'm curious how you're thinking about users at the intersection of deep domain specificity and sporadic but recurring use — not enterprise scale, but not casual either.Thanks for building something worth thinking about.

---

### **sara_hooker** (2026/05/22 20:06)
> I'm not sure I understood this question fernando: The question I couldn't answer: what happens to my datasets and job history if I cancel? Do you mean if you cancel a job? I believe then the credits are returned if you didn't already finish the job?

---

### **Sudip [Adaption] [TEAM]** (2026/05/31 22:42)
> Hi all, As a heads up, we are planning to execute a system maintenance starting at 12:00 PM PT on 5/31. It may end up causing service unavailability for a brief window. We are trying to minimize impact, and will notify here once the maintenance is executed.Thank you for bearing with us.

---

### **Sudip [Adaption] [TEAM]** (2026/06/01 01:24)
> The maintenance event is now over, and the platform should be fully functional again. Please let us know if you see any issues.

---

### **Sudip [Adaption] [TEAM]** (2026/06/01 01:26)
> @jiito is looking into. Further updates on this will be in the hackathon channel.

---

### **Sudip [Adaption] [TEAM]** (2026/06/01 09:36)
> Thank you for the feedback, @Rina .  We will consider both.

---

### **Fernandosr85** (2026/06/02 21:40)
> Hi #team Just wanted to say thank you for the fix on the export issue. Before the fix, all exported adapters had `lora_B all zeros (0/560)`, meaning the adapter had no effect on generation — base and adapted model produced identical outputs. After the fix, `lora_B non-zero: 560/560`, which is exactly what we'd expect from a fully trained adapter. The hypothesis test with `max_new_tokens=256` confirmed clear divergence across all 5 prompts, both in content and format.One thing worth flagging: adapters exported before this fix will still have `lora_B = 0` and would need to be re-run. The affected jobs on my end are:```8f1e148e-fe45-43da-86ba-19aad03a61e258f5380e-a867-46a5-aec7-5c05a40cfb6d64a943ae-6827-4216-bf30-975148639c3adbf27de4-f357-4551-bd11-cd8ac3972af899632d5c-2add-4844-94ed-11e2e8aaae9798329c1e-010e-4a70-8c31-c306ab3e48b9```On that note — is there a way to re-run only the AutoScientist (fine-tuning) step without redoing the Adaptive Data step? The dataset processing is already complete for those, so ideally I'd just queue a new training job on top of the existing processed data rather than starting the full pipeline from scratch.

---

### **Sudip [Adaption] [TEAM]** (2026/06/03 01:51)
> @Shivalika

---

### **Fernandosr85** (2026/06/05 02:44)
> one more observation while going through the docs — not sure if this is already on your radar.I was reading the column selection and multimodal guides and noticed there's no mention of cases where adapting the completion could actually hurt the dataset. the docs explain what the platform can do really well, but I couldn't find any guidance on when to use the original completion instead of the enhanced one.from what I've seen in practice:→ @Rina's OCR case — the transcription must be verbatim→ translation tasks — adapting the completion could shift the meaning→ structured outputs like JSON, labels, or exact values — enhancement could break the formatthe tricky part is the error is silent — the job completes, the model trains, but it learned the wrong thing. a small warning in the column selection step for these cases could save a lot of people a lot of confusion.

---

### **Fernandosr85** (2026/06/05 20:24)
> Hey team — excited about the AutoScientist Challenge launch! Just registered and already have a dataset ready for the Legal category (Part 1).Quick clarification on submission format: is a Kaggle notebook demonstrating the fine-tuning pipeline and evaluation sufficient as documentation, alongside the HuggingFace + Kaggle dataset/weights releases? Or is there a specific submission form field for the notebook link?Thanks!

---

### **Charley** (2026/06/06 00:39)
> Finally ran my Dataset using the Auto-Scientist and the outcome appears promising overall, but it kept running for more than an hour, probably 2 hours I'll say.So, the Model Performance was quite good.The adapted model achieved 64 evaluation wins compared to 36 wins for the base model.I guess it represents a significant improvement over the baseline and suggests that the adaptation successfully learned useful patterns from the dataset.And the Training Metrics Analysis showed;Training Loss,Training loss decreased consistently throughout the run, dropping from approximately 1.5 to around 0.4–0.5.Which indicates effective learning and stable optimization during training. For Validation Loss;Validation loss remained relatively stable around the 0.7–0.8 range.While validation loss is higher than the final training loss, there is no obvious evidence of severe overfitting.The model appears to generalize reasonably well to evaluation data.For Learning Rate Schedule;The learning rate followed an expected warm-up and decay pattern.This suggests the optimization process was configured appropriately and contributed to stable convergence.Also for Gradient Norm;Gradient norm decreased rapidly during the early stages of training and then stabilized.No signs of gradient explosion or major instability were observed.Training dynamics appear healthy overall.Strengths Significant improvement over the base model (64 vs. 36 wins). —Smooth downward trend in training loss. —Stable validation performance.—Healthy learning rate behavior.—Stable gradient norm throughout training.My rating would be 8.5/10 probably! But how long does it take to run Auto- scientist, because mine was on a different level, took long?

---

### **Fernandosr85** (2026/06/06 23:53)
> Hi @sara_hooker, I have a quick question about the project submission process.Should the projects be submitted in #1512149463278288916 or through #1490706153053618176?I have already registered, so I wanted to confirm whether I can already make my project/dataset available now, or whether I should wait until June 8, when the challenge officially starts.I also saw the note saying:“There will be a separate submission form for each part. The category will only be selected on the submission form. You may participate in part 1 or part 2, or both.”Since the registration form I completed did not ask me to select a category, should I just ignore that for now and continue, or should I wait for the separate submission forms to be released on June 8?

---

### **MANIFESTA** (2026/06/07 01:24)
> ok, update on my dramatic "the API is down" saga: the API was working the entire time 😅 turns out i was barking at `api.adaptionlabs.ai` (which 503s on everything) while the actual door,  `api.prod.adaptionlabs.ai`, was sitting right there in your own code snippet. i spent a full day growling at the wrong house. mea culpa 🙇 **but** since i was already down there, 2 things genuinely worth a fix:- **docs + SDK default to the dead host.** point them at `api.prod` (or redirect it) and nobody else loses a day to this.- **the publish endpoint "501" note is stale.** it actually works, an empty POST returns a clean 400 validation.  -# tldr: your API is great, your docs are just pointing everyone at the wrong house. (also the data diagnosis screen is genuinely lovely) 🙏

---

### **Charley** (2026/06/07 20:43)
> Alright. Concerning the challenge, could one participate in one part of the challenge or both?

---

### **MANIFESTA** (2026/06/09 20:38)
> I assume and by the looks of it you ran Adaptive Data plus a manual LoRA, then led with the dataset grades because your one real model vs baseline number goes the wrong way. quality 6→9, grade C→A, percentile 8→33. all of that says your training set looks good. none of it says your model got better at the actual task. the challenge wants one number, the % improvement of the adapted model vs baseline on the held out test set, and you don't post it. the model number you do post is a win rate where the base beats you 58 to 42.the rubric idea isn't wrong though. general preference really is a bad yardstick for a narrow sociolinguistic safety behavior, and phenomenon ID, non stigmatizing explanation, terminology accuracy and source grounding is the eval you should be building. but it only counts if you actually run it. base vs adapted, blind judged, held out set, real number at the end. what you're doing right now is trading a measured result that came back negative for a story that isn't measured at all. flip it. build the rubric, run base against adapted on it, ( AutoScience ) then show the number. if it comes back positive you've got a real submission. if it doesn't, no framing saves it.

---

### **Fernandosr85** (2026/06/09 22:15)
> Thanks for the detailed feedback — genuinely useful.You're right that a rubric rewarding 'cites Lucchesi' or 'says CVR' could just measure memorization. That's a real risk. A few things already in place that address it:- The judge is blind — Claude scores responses without knowing which model produced them- The held-out set is separate from training — 100 examples the adapter never saw- Both models run on identical prompts side by side

---

### **Sudip [Adaption] [TEAM]** (2026/06/12 06:20)
> Yes @Fernandosr85 ! All existing datasets can be processed through Tiny AutoScientist. You can also merge multiple datasets easily to create combined datasets that can then be used through AutoScientist.

---

### **Charley** (2026/06/12 15:26)
> I reviewed the results from my recent Auto-Scientist adaptation run and noticed some differences compared to a previous adaptation I performed on a climate-disaster dataset.In this run, the adapted model achieved 48 wins, while the base model achieved 52 wins. Although the training and validation losses decreased throughout the run, the adapted model ultimately underperformed the base model during evaluation.From the metrics, training appears to have been stable:- Training loss decreased steadily over time.- Validation loss also showed improvement.- The learning rate schedule appears normal.- Gradient norms stabilized as training progressed.However, despite these positive training indicators, the adaptation did not translate into improved evaluation performance. This makes me wonder whether the issue is related to the dataset itself rather than the training process.I would appreciate clarification on the following:1. Could the lower performance of the adapted model be due to the dataset being too small?2. Is there a recommended minimum dataset size for Auto-Scientist adaptations to produce reliable improvements?3. Could a larger dataset potentially have produced better evaluation results in this case?4. How can we determine whether the performance gap is caused by dataset size, dataset quality, or training configuration?I would appreciate any insights into why this adaptation behaved differently from my previous run, where the adapted model significantly outperformed the base model.Thank you.

---

### **neomatrix369 (mani)** (2026/06/12 18:32)
> Hey — I have a question about what I’m planning to do with Adaption.  I have a few source datasets, and I’ve also created my own dataset.My goal is to generate a lot more data for my dataset by learning from the two source datasets mentioned above. After generating the data, I’d also like to verify and validate its correctness and sanity. I'm happy to write prompts and reuse existing ones in the process.A manual review process might be tedious, so I’m wondering whether there’s an automated approach, or whether someone has already come up with a clever way to separate the wheat from the chaff.If someone can provide resources or examples of where this has already been done, that would be fab.I imagine this is a non-trivial problem for Adaption overall — any ideas or feedback?

---

### **Fernandosr85** (2026/06/14 23:02)
> @Sudip [Adaption]  following up on the Tiny AutoScientist question from before — I ran the test.I took the AfroBR-LangBench adapter setup — sociolinguistic safety rubric, Claude as judge — and trained the **exact same LoRA recipe** on two base models:* LoRA: `r=16`, `alpha=32`* Target: `all-linear`* Training: `1 epoch`* Dataset: same dataset* Difference: base model only```textModel           Base      Adapted   Delta    Win rateScout 109B      8.95/14   9.50/14   +6.1%    55%Tiny 3B         4.90/14   4.75/14   -3.1%    40%```It is basically a live demo of the bind you described: the recipe that produced a real, verified **+6.1% gain** on the 109B model actually **flipped sign** on the 3B model, with a **-3.1% drop**.The per-phenomenon results are even more interesting — it is not just “smaller gains.” Some categories reverse direction entirely:```textTOP:   -9 → +3PREP:  +6 → -4```My read: for knowledge-dense tasks, a light 1-epoch LoRA can sharpen knowledge the base model already has, but it cannot really install missing knowledge into a 3B model.So “Tiny AutoScientist compatible” probably needs either:1. a different recipe, such as more epochs / higher rank / stronger supervision, or2. tasks that depend less on pretrained world knowledge for small base models.I also wrote a small report with the full diagnosis here:https://www.kaggle.com/writeups/fernandosr85/afrobr-langbench-7-1-to-6-1-diagnosing-a-loBoth adapters and the eval Space are public. The Space runs the full 2×2 comparison side by side, so it may be useful for Tiny AutoScientist testing.Sharing this as an additional data point in case this pattern is already being tracked.
> A LoRA bug turned -7.1% into +6.1% on a 109B model. The same recipe on a 3B model flips to -3.1% -- scale matters more than fine-tuning.

---

### **Fernandosr85** (2026/06/14 23:14)
> @sara_hooker thanks, that's a great point -- and honestly might clarify a lot.To be clear: forcing the *same* recipe (r=16, alpha=32, all-linear, 1 epoch) on both models was intentional -- I wanted a controlled comparison where scale was the only variable, to test if a recipe that helps a 109B model also helps a 3B one. It didn't, which felt like a useful finding on its own.

---

### **Fernandosr85** (2026/06/14 23:20)
> I kicked off a new training run, same 3B base + same dataset, and let AutoScientist compute the recipe instead of forcing my fixed one. It auto-picked a different config:Fixed recipe (same one I used on both 109B and 3B): r=16, alpha=32, 1 epoch, all-linearAutoScientist auto-recipe for this 3B run: r=32, alpha=64, 2 epochs, all-linearRunning this now; once it's done I'll eval through the same Space/rubric and post the third data point: fixed recipe (-3.1%) vs auto-recipe (?). Will report back.

---

### **sara_hooker** (2026/06/14 23:50)
> We already are in contact with Meg. Feel free to share your project with her, and feel free to say she can chat with me. We already talk fairly frequently as kaggle has been a great partner with us.

---

### **Wilson @ Adaption [TEAM]** (2026/06/15 05:45)
> @Siddhant Shivam can you share the email you use in the platform? You can DM me.

---

### **Fernandosr85** (2026/06/16 04:18)
> @sara_hooker results are in — and the answer to your question seems to be **no: the auto-recipe did not change the outcome**.AutoScientist’s auto-computed recipe for the 3B model (`r=32`, `alpha=64`, 2 epochs — vs my original `r=16`, `alpha=32`, 1 epoch) produced:```text                           Base      Adapted    Delta    Win rateScout 109B (r=16/a=32)     8.95/14   9.50/14    +6.1%    55%Tiny 3B (same recipe)      4.90/14   4.75/14    -3.1%    40%Tiny 3B (auto recipe)      4.50/14   4.30/14    -4.4%    35%```Even AutoScientist’s own training win rate for this run came back **base=52 vs adapted=48**, so internally the adapted model also did not cross 50%.Small caveat: the base mean shifted from `4.90` to `4.50` between runs due to sampling variance (`do_sample=True`, same base model), so the exact deltas are not perfectly comparable. But the direction is consistent: both recipes leave the 3B model below 50% win rate.So at least for this dataset/task, doubling rank and epochs did not recover the gap. It looks more like a **base-model capacity ceiling** than a recipe-tuning issue.Curious whether this matches patterns you have seen elsewhere — or whether there is another lever worth trying before concluding that, such as more data, different `target_modules`, or a stronger base.

---

### **Fernandosr85** (2026/06/16 06:13)
> Hey Adaption team — after running three AutoScientist submissions back to back, I noticed a pattern I was not expecting.Same platform, same fine-tuning method, but very different outcomes:```text                           Base      Adapted    Delta    Win rateAfroBR Scout 109B          8.95/14   9.50/14    +6.1%    55%AfroBR Tiny 3B (same)      4.90/14   4.75/14    -3.1%    40%AfroBR Tiny 3B (auto)      4.50/14   4.30/14    -4.4%    35%VozBR-BrandVoice 70B       8.70/10   9.05/10    +4.0%    79% ```The differentiator seems to be the **type of task**, not just the recipe.That made me wonder: could AutoScientist flag this *before* the user trains?A lightweight pre-training diagnostic could ask something like:**1. Is the task knowledge-dense or style-dense?**Knowledge-dense tasks — citations, precise terminology, factual correction, source grounding — seem harder for fine-tuning to “install,” especially in smaller models.Style-dense tasks — tone, structure, formatting, institutional voice, response patterns — seem more likely to improve, because the behavior is already latent in the base model.**2. Does the base model already have the capability?**If yes, the adapter’s edge is mostly consistency and alignment.If no, especially with a small model, the bottleneck may be model capacity rather than recipe.**3. Is the dataset size proportional to model size and task complexity?**400 examples / 3B / knowledge-dense may simply be insufficient.20k examples / 70B / style-dense looks much more favorable.**4. Does changing the recipe move the needle?**If doubling rank, alpha, and epochs does not improve the result, the bottleneck is probably the model or the task — not the hyperparameters.Curious if this matches patterns you have seen internally. Something like a “task readiness” check could help users estimate likely lift before committing credits — especially by separating a recipe issue from a model/task readiness issue.

---

### **Professor** (2026/06/17 22:36)
> Hey team 👋 First, huge shoutout. AutoScientist is genuinely impressive. I'm new to adaption, I easily trained a local language agricultural assistant on Llama 4 Scout and got a 64% win rate vs the base model. Really smooth experience on the training side.But I'm hitting a wall on inference and wanted to flag it as a product gap:**The issue:** After training completes, the downloaded LoRA adapter's adapter_config.json points to base_model_name_or_path: **togethercomputer/Llama-4-Scout-17B-16E-Instruct_bnb_4bit**.  This model path that doesn't exist publicly on HuggingFace. And checking Together AI's model catalogue, all Llama 4 Scout models show n/a for serverless pricing, so there's no clear path to call or use the model i've built.The AutoScientist dashboard config says original_model_name is **meta-llama/Llama-4-Scout-17B-16E-Instruct**, but the internal path in the adapter is **togethercomputer/Llama-4-Scout-17B-16E-Instruct_bnb_4bit** which is not publicly accessible.What I'm trying to do: Build a farmer-facing web app backed by the trained model. I need an inference API endpoint. Right now there's no obvious route from training-complete to build my own callable API.Specific questions:1. Does Adaption Labs plan to offer an inference API for AutoScientist trained models? (I couldn't find anything in the dashboard)2. What's the intended deployment path after training? Are we expected to bring our own inference infrastructure?3. Should the adapter be loaded against **meta-llama/Llama-4-Scout-17B-16E-Instruct (full precision)** or the BNB 4-bit version? And if 4-bit, which public model is compatible? I'm gonna try **unsloth/Llama-4-Scout-17B-16E-Instruct-unsloth-bnb-4bit** as base, if it's gonna give a reasonable output.Happy to share my full training config. Thanks for building this, just hoping to close the loop from training to production!

---

### **Sudip [Adaption] [TEAM]** (2026/06/18 04:28)
> @Professor great to see the results! For now, we do not offer an inference API but enable you to download the trained weights so that you can choose a provider and deployment strategy of your choice. One option for example is https://docs.together.ai/docs/dedicated-endpoints/adapter , although you can certainly explore other options like unsloth.
> Upload a custom LoRA adapter from Hugging Face or S3 and serve it on a dedicated endpoint.

---

### **MANIFESTA** (2026/06/20 18:49)
> ok two bits of feedback from using the web flow today, both small but both annoyed me enough to mention1. the column mapping step - the table scrolls sideways but the scrollbar is only at the bottom. my dataset has 9  columns so the right side is off screen, and to grab that scrollbar i have to scroll all the way down ( or atleast down enought in order to side bar to appear )  past every row,  drag it over, then scroll back up to actually pick prompt/context/completion. do that per column and it gets old fast.  could you stick a scrollbar at the top too, or just make the mapping header row sticky so the controls stay put while  i scroll? either one fixes it. 2. credit balance is invisible until it's too late, i don't see how many credits i actually have until the very last  cost screen, and that's exactly when it tells me i'm short and i have to go top up. would be way nicer to see my  balance up front, even just a number tucked in the corner the whole time, or a rough "this'll cost ~X, you have Y"  before i commit instead of at the final step. i built my own devkit that shows me this so i'm fine, but anyone on the  plain web UI is flying blind until checkout, which feels meh  neither is a big deal, just friction on the steps where you're already clicking the most. cheers ❤️ @Ross @ Adaption @sara_hooker @jiito

---

### **Ross @ Adaption [TEAM]** (2026/06/20 23:02)
> Really good feedback @MANIFESTA

---

### **Reuben ルーベン** (2026/06/20 23:16)
> and for the target layers allow the user to select which layer the want and for the alpha part maybe put those arrows so user can nicely change the numbers by clicking on those arrows

---

### **Ross @ Adaption [TEAM]** (2026/06/20 23:38)
> Great feedback @Reuben ルーベン 👍

---

### **Ross @ Adaption [TEAM]** (2026/06/20 23:38)
> Will note this down to the team.

---

### **Ross @ Adaption [TEAM]** (2026/06/20 23:39)
> I uploaded a pdf on my end and it works fine! Maybe something is wrong with the specific file you had uploaded?

---

### **Ross @ Adaption [TEAM]** (2026/06/20 23:43)
> Reminds me of the japan metro map!

---

### **Ross @ Adaption [TEAM]** (2026/06/20 23:43)
> oh it is!!!!

---

### **Ross @ Adaption [TEAM]** (2026/06/20 23:44)
> I went there last year, it was truly a dream 🗾

---

### **Ross @ Adaption [TEAM]** (2026/06/20 23:46)
> Interesting so it loses memory quick

---

### **Ross @ Adaption [TEAM]** (2026/06/20 23:46)
> Please report this here #1517295030103183390 🙏🏻

---

### **Abdullah Moazzam** (2026/06/24 17:45)
> After this screen there should be a way to allow one to select how much of one language they want to keep in the dataset. It keeps a 100% of the original and adds a percentage of the translated or localized data based on the slider. For example here's a scenario: there's already tons of datasets in English for tasks like math, coding, logical reasoning, etc. If I want to adapt them to Urdu, or Punjabi , I would want most of my data to be in the translated language for better fine-tuning, but with this UX, I must also have all of that data in English as well. That also eats up additional credits.

---

### **bingbangboom** (2026/06/24 21:27)
> not sure if this is relevant but it would be really great to be able to export merged or quantized gguf weights after training because many platforms like LM Studio currently do not have direct support for loading .safetensors or similar standalone LoRA adapter files dynamically during inference.

---

## Channel: #📢︱updates

### **Adaption [TEAM]** (2026/04/09 21:19)
> 🚀  **EXCITING NEWS! **The Adaptive Data API and Python SDK are here! 🎉  Everything you've been doing in the UI? You can now do it in code. Upload, preprocess, adapt, evaluate, export. The full data lifecycle, fully programmable. 🔥 A few highlights:📦 Supports JSONL, CSV, Parquet + direct imports from Hugging Face & Kaggle🧠 Automatically infers your data structure and column mappings.⚡ Same 82% average quality improvement, now at pipeline scale.💸 Cost estimates shown before you commit, no surprises. Whether you're hacking in a notebook or running 1,000 jobs in CI, the workflow is the same: a few calls, a few minutes, remastered data. 🎯 Docs are live too: https://docs.adaptionlabs.ai/Read the full announcement: https://www.adaptionlabs.ai/blog/adaptive-data-api-and-python-sdkInstall the SDK, run it against your dataset, and drop your improvement % below. Let's see those numbers! 🤩
> Programmatic access to Adaptive Data—ingest, adapt, evaluate, and export training data through the Adaption API and Python SDK.

---

### **sara_hooker** (2026/04/10 18:32)
> @everyone we will do a kick-off in an hour, where you can meet some of our staff and ask questions. I will also be there. Looking forward to seeing many of you, as we kick off this community which will shape the next era of intelligence. 🔥

---

### **Shivalika** (2026/04/10 19:36)
> @here we're live: https://meet.google.com/aru-kmae-dis?authuser=0
> Real-time meetings by Google. Using your browser, share your video, desktop, and presentations with teammates and customers.

---

### **Reuben ルーベン** (2026/04/10 20:02)
> is it over ?

---

### **chrys** (2026/04/10 20:04)
> yes 😢

---

### **TheBlockEzekiel** (2026/04/10 20:05)
> same question here

---

### **Reuben ルーベン** (2026/04/10 20:12)
> hoping to make it next time

---

### **Aryan** (2026/04/10 21:00)
> oh no , i missed it.

---

### **Isabelle @ Adaption [TEAM]** (2026/04/10 22:34)
> Stay tuned for another event. We'll be hosting again soon for those who missed it! 🎊

---

### **Justicelucky** (2026/04/10 22:38)
> 🥹🥹🥹… I missed it.

---

### **jcatanz** (2026/04/10 22:42)
> Was this meeting previously announced? If so, I must’ve missed it.

---

### **sara_hooker** (2026/04/10 22:44)
> We will be hosting again next week around the same time. 🔥 @Isabelle @ Adaption can we add the event to the calendar so we have it ahead of time.

---

### **Reuben ルーベン** (2026/04/10 22:59)
> can't wait to showcase what i built by that time

---

### **Isabelle @ Adaption [TEAM]** (2026/04/10 23:03)
> We're hosting another **Uncharted Data Challenge Research Hour** on **2026-04-17T15:00:00.000Z ** 🔥 🥳 The Adaption research team will be there to answer all your questions. Meet other builders, share what your working on, and get everything you need for the challenge.  ✨ Register here:https://discord.com/events/1489364846855196814/1492213043940036820

---

### **Reuben ルーベン** (2026/04/10 23:03)
> 2026-04-17T15:00:00.000Z

---

### **sara_hooker** (2026/04/11 23:20)
> Our first honorary award goes to @Vinod. 🔥 Join me in celebrating @Vinod.   We will be giving out 20 honorary awards before we go into the final judgement at the end of April. Getting a honorary award doesn't not preclude you from being considered it for 1st, 2nd and 3rd place. Think of it as just getting additional recognition. We will send some really special adaption swag which @Isabelle @ Adaption will coordinate with you. To be considered for an honorary award, just share your adapted dataset in #1490706153053618176 after you have submitted it for consideration to the competition. https://discord.com/channels/1489364846855196814/1490706153053618176/1491934574203375636

---

### **Vinod** (2026/04/12 00:34)
> Thank you so much Sara, this means. alot to me. 🙏 I've been having an incredible time with the Adaptive Data platform, the Blueprint feature was the real unlock for this dataset. Being able to engineer safety constraints and local agricultural context directly into the data layer, rather than bolting them on at inference time, is exactly the kind of thoughtful design that makes this work possible for underserved communities. I'm already on v5 with 170 rows and the work continues. Incredibly grateful to you, Sudip, Cate, Isabelle, Shivalika and the entire Adaption team for building something this meaningful. 🌾 Thank you!

---

### **Charley** (2026/04/12 02:18)
> Congrats Friend 🙂‍↕️

---

### **Vinod** (2026/04/12 02:47)
> Thank you @Charley 🙂

---

### **Nach** (2026/04/12 07:14)
> Congrats @Vinod

---

### **Vinod** (2026/04/12 07:41)
> Thank you @Nach 🙂

---

### **Muse** (2026/04/12 14:38)
> What's the time zone for this 4:00 PM please?

---

### **Reuben ルーベン** (2026/04/12 14:39)
> the message is automatically  showing in your timezone

---

### **Muse** (2026/04/12 15:43)
> Oh okay Thank you

---

### **Chris [Adaption] [TEAM]** (2026/04/15 22:07)
> Announcing the recipient of our second honorary award, @jalilAlv . 🔥 Please everyone join me in congratulating @jalilAlv !And a reminder that there are 18 more of these awards still to be given out. If you receive one of these awards, you're still eligible for 1st, 2nd and 3rd place in the overall competition.Really looking forward to what you can do in v4 @jalilAlv ! @Isabelle @ Adaption  will be coordinating with you to get your swag.

---

### **Charley** (2026/04/15 22:09)
> Congrats friend @jalilAlv I've missed a lot here because of exams

---

### **Nach** (2026/04/15 22:13)
> Congrats @jalilAlv

---

### **complexities** (2026/04/15 22:17)
> Congratulations @jalilAlv !

---

### **Shivalika** (2026/04/16 00:29)
> hey @hereJoin me in congratulating @Karan Verma as recipient of our next honorary award! 🔥 🎉 @Karan Verma has been iterating on a really nice fraud alerts dataset and seeing some really good improvements with adaptive data: https://discord.com/channels/1489364846855196814/1490706153053618176/1493879073141817384 🔥 :adaption: Nicely done Karan, huge congrats!! We're excited to see how you improve this further @Karan Verma ! 🤩 If you also want to qualify for our honorary awards, remember to share your adapted dataset in #1490706153053618176 ! 😄 Only 17 more to go! 😉

---

### **jalilAlv** (2026/04/16 00:30)
> Thanks all very much, eager to keep working on v4.

---

### **Charley** (2026/04/16 00:32)
> Congrats @Karan Verma 😅

---

### **jalilAlv** (2026/04/16 00:32)
> Congrats @Karan Verma

---

### **Karan Verma** (2026/04/16 10:45)
> Thank you so much, really grateful for this! 🙏Really appreciate the support from the Adaption team. This has been a great learning experience so far.I’ve been experimenting with small changes in the dataset and seeing how much they affect the results.Still working on improving edge cases and reducing false positives,  excited to keep iterating and see how far this can go 🙂

---

### **papi.meow** (2026/04/16 13:11)
> congrats to @Karan Verma

---

### **Karan Verma** (2026/04/16 14:07)
> Thanks!

---

### **Vinod** (2026/04/16 19:58)
> Congrats @Karan Verma Looks great 🙂

---

### **Karan Verma** (2026/04/16 19:59)
> Thanks 🙂

---

### **élmatino** (2026/04/18 00:50)
> Congratulations @Karan Verma

---

### **Karan Verma** (2026/04/18 00:51)
> Thanks!

---

### **Chris [Adaption] [TEAM]** (2026/04/18 03:31)
> Hello @here!Today we're celebrating datasets submitted by two of our community members! 🎉Big congrats and kudos to @Nach  and @Justicelucky as recipients of our next honorary awards! 🔥Very cool to see the multilingual datasets and data quality improvements these two have been working on. 🤩15 more honorary awards to go! 😉

---

### **Nach** (2026/04/18 03:46)
> This is super exciting! Thank you @Chris [Adaption] and Adaption Team for this. I just feel so grateful.! Data has always been something that I truly love to experiment on. It just fascinates me. Happy to be recognized. I have made plans for my next set of improvements. Want to improve my validations, see if I can introduce more grounding etc. Thank you so much for this opportunity to work on this wonderful platform. The cohort is super encouraging too. Thank you all.

---

### **Charley** (2026/04/18 09:52)
> Congrats @Nach  friend Congrats @Justicelucky Really enjoyed reading your dataset

---

### **Nach** (2026/04/18 20:15)
> Thank you @Charley ,glad that you found it interesting.

---

### **Justicelucky** (2026/04/18 22:01)
> Thank you so much @Chris [Adaption] and the entire Adaption Labs team! This recognition means a lot to me. Coming from Nigeria and working on a problem that directly affects smallholder farmers and commodity traders in my region, it feels incredible to have that work seen and celebrated.The SESAME-NC dataset started with a simple observation: two of the world's most widely used humanitarian food price databases  WFP and FEWS NET  had zero coverage of the six North Central states that produce most of Nigeria's sesame. Not one row. I built this dataset to change that.Adaptive Data took it from Grade E all the way to Grade A. That journey from messy proxy estimates to a 9.1/10 quality AI ready dataset is exactly what this challenge is about.Still building. Still improving. Thank you for creating a platform where African agricultural data finally gets the attention it deserves.

---

### **Justicelucky** (2026/04/18 22:03)
> Thank you so much @Charley!That genuinely means a lot to me..

---

### **Shivalika** (2026/04/19 23:41)
> hey @hereTime for next set of honorary awards. 🎉 I would like to give these out to @vania for his trilingual fraud-recognition dataset for Chinese-American elders (https://discord.com/channels/1489364846855196814/1490706153053618176/1494844039063666828)  🔥 And @chrys for his dataset on general history of Africa in French (https://discord.com/channels/1489364846855196814/1490706153053618176/1495069756632469614) 🔥 Nice work @vania and @chrys ! 🙌 Remember to share your adapted datasets in #1490706153053618176  to qualify for our honorary awards! :adaption: Please specify what dataset you've built and how you used adaptive data to construct your dataset! This will help us assess your submissions more easily! 🤗

---

### **vania** (2026/04/19 23:52)
> Thank you so much! I have loved working with the platform and am excited to keep experimenting

---

### **chrys** (2026/04/19 23:56)
> Thank you @Shivalika ! Dataset creation, augmentation and adaptation are tasks that I am very passionate about and since day 1 with adaption ai  my pipeline is simplified overall! Thanks again and very excited !!

---

### **Karan Verma** (2026/04/21 13:33)
> Got my swag box today! 📦🔥 Huge thanks to the Adaption team for the surprise and for the Honorary Award. Really enjoying the work of making my dataset better and seeing that jump to Grade A. Thanks to everyone here for the support, feeling motivated and looking forward to the next steps! 🚀

---

### **papi.meow** (2026/04/21 20:15)
> Wish I could have one... Nice one Karan

---

### **Karan Verma** (2026/04/21 20:43)
> Thanks! 😄This challenge has been great so far, hope you get one soon as well!

---

### **jalilAlv** (2026/04/23 01:44)
> Got my swag box! 📦🔥 :adaption_logo: 🙌 Huge thanks to the Adaption team  and for @sara_hooker and @Sudip [Adaption]  for the support and honorary award.I’m really enjoying improving my dataset and  the journy so far. Thanks very much!!😎 😍 🎁

---

### **Vinod** (2026/04/23 02:28)
> Great work and Congratulations! @Nach , @Justicelucky , @chrys, @jalilAlv  and @vania 🔥 🎉 🥳

---

### **Nach** (2026/04/23 23:03)
> I got my swag box today!!:adaption_logo: 🙏 🙌 :adaption: ❤️ Big thanks to the entire Adaption team and especially to @sara_hooker  and @Sudip [Adaption]  for making this possible and for the honorary award!! I have been pretty happy with my progress thus far. One of a kind challenge! The journey has been very pleasant!Thank you very much to everyone!! 👋 🎷 🎁

---

### **Muse** (2026/04/23 23:20)
> I got my swag package few minutes ago....special thanks to @Sudip [Adaption] @Vie @ Adaption @Ariana [Adaption] and the whole Adaption team for this. I'm so far enjoying the journey and can't wait to see what the future holds for datasets with Adaption. I'm loving this 💗👏👏

---

### **Chris [Adaption] [TEAM]** (2026/04/23 23:32)
> 🚀 NEW LAUNCH! The Adaptive Data Forge is here! 🎉Have data you want to adapt, but it's stuck in PDFs, word documents, or spreadsheets? Forge is the perfect tool for the job.Forge lets you ingest raw documents and process them into an Adaptive Data dataset that you can directly use in your projects.The list of supported file types has grown: CSV, JSON, JSONL, Parquet, PDF, DOCX, PPTX, XLSX, HTML, ZIP, TXT, all supported!You can continue to upload data from local files, Hugging Face, or Kaggle. All of these are compatible with Forge.Rows can be added per-document or per-page. Pick what works best for your data, whether you care about long context or training data size.Docs are live too: https://docs.adaptionlabs.ai/guides/processing-unstructured-documents/Read the full announcement: https://www.adaptionlabs.ai/blog/forgeTry it out today and share what new kinds of datasets this unlocked for you in #1490706153053618176 🤩
> Ingest raw documents — PDFs, docs, spreadsheets, slide decks — directly into Adaptive Data, without writing a preprocessing pipeline.

---

### **Charley** (2026/04/24 00:01)
> Congrats Team. I have a quick question, if you don't mind and it goes this way. Is there a way of letting users upload more than one file, when trying to create a dataset, because I tried that and it keeps showing "Dataset upload failed"?

---

### **Vinod** (2026/04/24 03:52)
> Congratulations Adaption Team! Forge sounds impressive. There is sooo much potential locked-up in pdf's, docx, ppts etc.. so this is big news! 🔥

---

### **Chris [Adaption] [TEAM]** (2026/04/24 05:02)
> Honorary award time! @here 🎉Really nice work this week to @Thomas , @Ayo , and @bingbangboom !@Thomas for great use of Blueprint and localization for a Taiwanese cultural context! Also kudos for a very thorough README! 🔥@Ayo for pulling from multiple sources to create a novel dataset to address a serious health risk of snake bites in sub-Saharan Africa. Well done! 🔥@bingbangboom for augmenting an existing dataset with reasoning traces for detecting human written vs AI generated text. Nice work! 🔥For everyone else, I highly encourage checking out the datasets these three were able to build! 🚀Also a friendly reminder to make sure your dataset is publicly accessible, includes how Adaptive Data was used in the README, and share it in #1490706153053618176

---

### **Ayo** (2026/04/24 05:18)
> Thank you so much for this, genuinely means a lot. Really excited about what this dataset can do for snakebite prevention across Africa, and what I can achieve with access to the adaptive platform 🥳

---

### **Ayo** (2026/04/24 21:39)
> @Vie @ Adaption hi i cant seem to send a response to your message  as i tend to get hit with a limit sometimes when i try to start a conversation with a new user on my disocrd account. this is my email .. shuaibayomide96@gmail.com

---

### **Fernandosr85** (2026/04/24 22:15)
> @Adaption Just received the kit — t-shirt fit perfectly on the first try, which literally never happens 😂 The mug is already in use. Thank you for the thoughtfulness, genuinely appreciated.On a more serious note: I've been thinking about why Adaption's approach resonates so strongly from where I sit — São Paulo, Brazil — and I think it's worth sharing.Brazil is one of the most document-heavy, bureaucracy-intensive countries in the world — and that cuts across every sector. Legal, healthcare, education, government, finance, public infrastructure. Decades of institutional knowledge are locked inside PDFs, OCR'd scans, spreadsheets built for humans, and forms that were never designed to be machine-readable. This isn't a niche problem. It's the default state of Brazilian data.The consequence is that most AI systems built here start with a massive upstream tax: custom preprocessing pipelines, fragile parsers, manual schema work — just to get to a point where modeling can begin. That cost is prohibitive for most teams, and it means the richest, most valuable knowledge never makes it into the models at all.The Adaptive Data approach — where the platform absorbs the parsing and structuring complexity instead of pushing it upstream to the user — is the only model that actually scales in this context.Brazil has no shortage of data. It just needs everything intelligent.

---

### **sara_hooker** (2026/04/25 00:19)
> This looks great @Fernandosr85 ! Great to have you.

---

### **Charley** (2026/04/25 01:59)
> Made a little research work about Adaption. Hope the Team loves ithttps://drive.google.com/file/d/1E9mB1Mv0JXMrplnVM5k8R7qBgsy5q5zH/view?usp=drivesdk

---

### **Vinod** (2026/04/25 22:29)
> Hi Adaption team, I would love to test the forge feature. I have a few pdfs on Indian and Tamil nadu Agriculture. Would it be possible to get some API credits? Thank you! 🙂

---

### **Sudip [Adaption] [TEAM]** (2026/04/26 12:11)
> DM ed.

---

### **Vinod** (2026/04/26 20:09)
> Thank You, Sudip!

---

### **Shivalika** (2026/05/01 20:51)
> Hey @hereTime for more honorary awards! 🤩 I would like to give the first one to @Reuben ルーベン for his amazing collection of 14 datasets accompanied by a super fun visualisation tool  🎉  Really excellent work @Reuben ルーベン ! So fun! 🔥 @appledora @Istiak for their amazing patience and multiple iterations with the blueprint feature to produce their final dataset which extends a Bengali dataset to Chinese, English and Arabic. 🎉  @AW for work on Ethopian Gender & Finance dataset in Amharic. This dataset identifies 104 unique barriers preventing women entrepreneurs in Ethiopia from accessing financial services. Nice work!  🎉 @Sahil.Maniyar for his multilingual dataset focused on real emergency communication during climate disasters covering 5 languages: English, Hindi, Bhojpuri, Maithili, and Santali (Ol Chiki script). Really well done! 💙 Was really fun seeing your enthusiasm during our Data Challenge! More awards coming shortly! 🙌 😉

---

### **Chris Akiki** (2026/05/01 20:52)
> GG everyone, and @Reuben ルーベン :horseylove:

---

### **papi.meow** (2026/05/01 21:01)
> Congrats to everyone 👏 👏

---

### **Kato Steven Mubiru** (2026/05/01 21:21)
> Congratulations to you all

---

### **Liza @ Adaption [TEAM]** (2026/05/01 21:52)
> Yay!!! Congratulations! So impressive!! 🔥 🥇

---

### **Justicelucky** (2026/05/01 22:12)
> Congratulations!!!!!

---

### **Reuben ルーベン** (2026/05/01 22:38)
> thanks a lot

---

### **Reuben ルーベン** (2026/05/01 22:38)
> thank you chris

---

### **Reuben ルーベン** (2026/05/01 22:38)
> @Shivalika is @Vie @ Adaption part of adaptionlabs ?

---

### **Sudip [Adaption] [TEAM]** (2026/05/01 23:05)
> Hi all, We are seeing some issues with Forge. So unstructured data ingestion may not work. We are working to resolve soon. @Chris [Adaption]

---

### **Charley** (2026/05/02 00:15)
> Congratulations to you all🎉

---

### **Xone | Cult Pioneer** (2026/05/02 01:12)
> Congratulations to them

---

### **appledora** (2026/05/02 01:51)
> I was not at all expecting this xDD Thank you so much adaption team and all the participants who shared their experiences, suggestions and tricks with everyone here!

---

### **firstbml1** (2026/05/02 03:23)
> Congratulations to you all

---

### **Sudip [Adaption] [TEAM]** (2026/05/02 05:19)
> This should now be resolved. Thank you for your patience.

---

### **Sudip [Adaption] [TEAM]** (2026/05/02 05:20)
> Yes, she is a member of our support staff.

---

### **Chris [Adaption] [TEAM]** (2026/05/02 07:15)
> @here The hour of honorary awards is once again upon us 🎉Great datasets @crasyK , @Doraking , @Kishan🎈🌆 , and @Ray Munene !These four really took our data challenge goals to heart, building datasets that addressed underserved problem domains, filling gaps in publicly available datasets, and focusing on languages underrepresented in machine learning.If my count is correct, these are the final honorary awards we're giving out for this challenge, so if you received one, a huge congratulations to you. If you didn't, your hard work did not go unnoticed. There were so many incredible datasets our team has enjoyed reading about. Stay tuned over the next week for the final awards announcement.As a reminder, the prizes and dates can be found here: https://www.adaptionlabs.ai/blog/the-uncharted-data-challenge

---

### **Kishan🎈🌆** (2026/05/02 08:33)
> Thanks! This really means a lot! It was quite special since I could contribute in a small way for my father's lost love of his fav older version of our local language Kannada. I am motivated to bring my family closer through my work.:)

---

### **crasyK** (2026/05/02 10:47)
> Thank you! This is really cool and I loved participating in this Challenge 🫶

---

### **Doraking** (2026/05/02 10:57)
> Thank you so much! I am very happy to have had the opportunity to participate in this challenge. I look forward to continuing to explore the possibilities of AI data 🤗

---

### **Sahil.Maniyar** (2026/05/02 12:09)
> Thank you !! everyone, this was super fun to be part of 🙌Learned a lot and loved seeing all the amazing work here

---

### **sara_hooker** (2026/05/04 07:19)
> Thank you everyone! So excited to see all the submissions from the challenge. We will be announcing by Tuesday the winners and also the honorary mentions!

---

### **Data Sculptures** (2026/05/04 07:31)
> @sara_hooker Thank you very much for the opportunity, and for access to your tools!

---

### **Justicelucky** (2026/05/04 13:00)
> As the deadline closes I just want to say thank you to the entire Adaption team.Three weeks ago I had never built an open-source dataset. Today I am closing this challenge with two published datasets covering Nigerian agriculture data that simply did not exist anywhere before.The Uncharted Challenge did not just ask me to find data. It pushed me to prove the gap, structure it properly, and open-source it for the world.For a Data Analyst from Nigeria who sees every day how AI fails our markets, this platform gave me the tools to start changing that.Grateful for everything. Good luck to all participants. Lucky Justice Nelson (@JusticeAnalyst)

---

### **sara_hooker** (2026/05/04 22:05)
> This is lovely to hear @Justicelucky. Thank you for being part of the challenge.

---

### **Fernandosr85** (2026/05/05 04:24)
> Thank you @Adaption and the whole team for this challenge! Beyond the competition itself, this experience has been truly valuable to me — it pushed forward some personal projects I’ve been developing and introduced me to a platform I’ll keep using even after the results are announced.And to everyone here: it was great building alongside you. The community made the experience amazing — the knowledge sharing, the debugging sessions, the honest feedback. That’s rare, and it deserves to be recognized.As we say in my language: obrigado! 🇧🇷😄See you Tuesday — and here’s to whatever comes next.

---

### **Mackenzie @ Adaption [TEAM]** (2026/05/05 04:44)
> This is great! thank you for being a part of the challenge @Fernandosr85 !

---

### **Charley** (2026/05/05 15:07)
> Thank you so much for everything @Adaption team. I’m truly grateful for the opportunity to participate in the competition — I learnt a lot from the experience. I also want to sincerely thank you for the package I received in late March.I also want to say a big thank you to everyone for all your help and support. I’m truly grateful for everything Your kindness and support mean a lot to me.Looking forward to learn more and adapts

---

### **Fernandosr85** (2026/05/05 20:43)
> AI may not understand my plans, but it will remember me by my mug. ☕🇧🇷😂Have a great day, everyone!

---

### **Reuben ルーベン** (2026/05/05 20:49)
> Kkkkk

---

### **Reuben ルーベン** (2026/05/09 12:07)
> Been building this coming soon to app store and PlayStore fully offline inference

---

### **Charley** (2026/05/11 23:11)
> Now that the challenge has concluded, the server has been relatively quiet for some time. I believe this is an opportune moment to discuss the future direction of our community.I would like to open a constructive discussion on what should happen next for the Adaption Lab community. Here are a few suggestions I believe could help maintain engagement and momentum:Post-Challenge Showcase — Organizing a dedicated thread or virtual event where participants can present their final projects, key learnings, and outcomes.Mini-Challenges or Themed Sprints — Introducing shorter, focused challenges (2–4 weeks) to keep the community active without causing burnout.Knowledge Sharing Sessions — Regular lightning talks, presentations, or workshops where members and the team can share insights and experiences.Community Hangouts — Monthly informal calls, AMAs with the Adaption Team, or open forums for discussion on projects, tools, and career development.Collaborative Projects — Creating opportunities for members to propose and work together on group initiatives, with support in matching interested participants.I welcome your thoughts on these ideas. Which ones resonate with you?@Sudip [Adaption] @sara_hooker  what do you think Sir/Ma.

---

### **sara_hooker** (2026/05/12 04:50)
> Happy to support all of those. If you want to lead or co-lead one, you can let us know.

---

### **Domi** (2026/05/12 05:42)
> I would love to see more on the Knowledge Sharing Sessions, especially for multi-modal data use cases.

---

### **Charley** (2026/05/12 10:40)
> I'll love to co-lead. Thank you Ma for your support

---

### **Charley** (2026/05/12 10:41)
> You can be part of it friend, nobody is exempted

---

### **DebbyNFTs** (2026/05/13 16:40)
> Now, this is a good idea and i love that someone is talking about it.I'd love to be part of this.

---

### **Charley** (2026/05/13 16:49)
> Thank you Debby. I hope to get feedback from others too

---

### **sara_hooker** (2026/05/13 18:21)
> @everyone Very exciting update today! We are announcing 🚀 AutoScientist 🚀, a system that self-improves and automates the full research loop behind model training and alignment.The team has been working incredibly hard on this for the last few months. It is very important to us, as it is critical to allowing builders outside of frontier labs to shape AI effectively.Model training and reinforcement learning are among the most powerful ways to shape a model, and among the hardest to get right outside a frontier lab. Most attempts fail for the same reasons: catastrophic forgetting that erodes general knowledge, overfitting on small or low-quality datasets, and conflicting training signals that fail to teach new behaviors. The techniques that work are passed researcher-to-researcher, rarely written down. The result is a world where a small group of experts defines what AI can and cannot do, while everyone else is left on the sidelines.Today is our first step changing that. Join us in celebrating the release, and important news for everyone here is we are offering it for free for the next 30 days. We would love your feedback as we launch this beta 🔥 LinkedIn https://www.linkedin.com/posts/adaption-labs_today-were-introducing-autoscientist-activity-7460297874333978624-86cM?utm_source=share&utm_medium=member_desktop&rcm=ACoAAAQGenIBEWqX0P76BgWCv2fCpClH6SyfYMYX https://x.com/adaption_ai/status/2054532113316434061?s=20blog post https://www.adaptionlabs.ai/blog/autoscientist

---

### **Karan Verma** (2026/05/13 18:22)
> Interesting looking to explore first then implement!

---

### **loluwa** (2026/05/13 18:23)
> Happy to support all of those. If you

---

### **Nach** (2026/05/13 18:24)
> Exciting news @sara_hooker. Many congrats to the adaption team on this brilliant idea. This is a huge step towards fixing the knowledge gap. Glad someone thought of this. Very happy to explore it.

---

### **DebbyNFTs** (2026/05/13 18:27)
> Congratulations to the whole adaption on this milestoneI am happy to explore this and give feedback as my usual contribution

---

### **Justicelucky** (2026/05/13 18:35)
> Congratulations to the whole adaption on this milestoneI am delighted and happy to explore this and give feedback!!!!

---

### **Charley** (2026/05/13 18:38)
> This is a great milestone indeed 🤲

---

### **Nahid** (2026/05/13 18:47)
> would love to try this out.

---

### **Reuben ルーベン** (2026/05/13 18:51)
> 🔥  i tried it out some days back job failed but  the idea is superb

---

### **sara_hooker** (2026/05/13 18:51)
> We were still prototyping in stealth then 🙂 I think our system should be a bit more stable today but @Shivalika @Sudip [Adaption] are here for you in you run into any issues.

---

### **sara_hooker** (2026/05/13 18:52)
> My post just went live 💙 :adaption: :Flame: :Culture: https://x.com/sarahookr/status/2054551263275254084?s=20
> Most model trainings have failed outside of frontier labs\.
> 
> Even inside frontier labs, knowing how to train for very different capabilities is often a matter of taste\.
> 
> Today,  we introduce AutoScientist by @adaption\_ai  which sets out to change that\.

---

### **Reuben ルーベン** (2026/05/13 18:52)
> well this is great im really looking forward to the day when yall launch multimodel (images, videos and audio)

---

### **sara_hooker** (2026/05/13 18:53)
> Images is on the way! Closer than you think 🙂

---

### **Charley** (2026/05/13 18:57)
> Once multimodel hit, especially that of images, we'll hit another milestone because I have a lot yet to be unleashed

---

### **Nahid** (2026/05/13 18:58)
> look forward to it. Tried uploading a robotics dataset which failed FYI

---

### **DebbyNFTs** (2026/05/13 19:14)
> Now this is getting super interesting

---

### **Vinod** (2026/05/13 19:47)
> Congratulations Adaption Team! 🔥 :adaption:  This sounds amazing. Super excited to try this out! 😄

---

### **Human** (2026/05/14 07:29)
> I have a very cool dataset for the image problem, so stoked to try it out in future ❤️

---

### **Muse** (2026/05/14 19:22)
> Wow, this is groundbreaking.Beautiful 👏👏👏

---

### **Sudip [Adaption] [TEAM]** (2026/05/14 22:55)
> Hi all, Some of you reported an issue where the results of AutoScientist were visible transiently before being redirected to a not found page. Wanted to share that this has now been fixed. Please let us know if you continue to experience this.

---

### **jcatanz** (2026/05/16 03:53)
> @Sudip [Adaption] @Adaption @Isabelle @ Adaption    Please provide documentation on how to access and use AutoScientist. Also: it would be super useful — and would help accelerate community learning and adaptation of your software if you would provide example use cases.

---

### **Sudip [Adaption] [TEAM]** (2026/05/16 05:10)
> @jcatanz you should be able to sign up on the platform and access AutoScientist through the platform itself.  You should land the following screen and launch AutoScientist from there. Please note that AutoScientist requires data processed through Adaptive Data as input. So you need to first process the dataset by clicking through the option on the right hand side.  And then trigger AutoScientist. We don't have example use cases written up yet, but that is something we will put out in due course of time.

---

### **Devansh Sharma** (2026/05/16 07:16)
> i don't know how to better state that. Me and my team has entered the same team name during registration but we still don't know if we are in the same team.

---

### **Avneesh Aryan- HackIndia 🇮🇳** (2026/05/16 07:28)
> You’ll be noted as the same team @Devansh Sharma

---

### **Devansh Sharma** (2026/05/16 07:28)
> so i don't see them under my dashboard as my teammates?

---

### **Teenoj Bajini** (2026/05/16 07:28)
> Name: TeenojEmail: teenojt@gami.comTeam Name: NeuroCore AIProject Idea: Building a Telugu-English adaptive AI assistant that continuously improves through user feedback using Adaptive Data pipelines.I am here through HackIndia AI Agents Hackathon 2026

---

### **Avneesh Aryan- HackIndia 🇮🇳** (2026/05/16 07:29)
> It’s there in Backend, no worries @Devansh Sharma

---

### **Devansh Sharma** (2026/05/16 07:30)
> How can i make sure that we are in the same team though, that's what i am, worried about

---

### **Devansh Sharma** (2026/05/16 07:33)
> Thanks, Solved!

---

### **sara_hooker** (2026/05/17 17:37)
> @here

---

### **sara_hooker** (2026/05/17 17:37)
> if you are joining for #1505542165378633912 please use that channel to share project ideas. This channel is used for more time sensitive updates.

---

### **sara_hooker** (2026/05/17 17:38)
> And a warm welcome. You can also get help there, excited to support all your projects. 🙂

---

### **sara_hooker** (2026/05/20 19:49)
> @everyone the word is out. Help us amplify it. Compute is on us for the next month. Let’s see what you all build.https://www.linkedin.com/posts/compute-has-been-the-great-divider-in-ai-share-7462824945375682560-OvGk?utm_source=share&utm_medium=member_ios&rcm=ACoAAAQGenIBEWqX0P76BgWCv2fCpClH6SyfYMY
> Compute has been the great divider in AI. Training a model used to be reserved for AI researchers. The expertise required was rare, the compute was out of reach. 
> 
> For the next 30 days, AutoScientist is on us.
> 
> Don’t inherit intelligence. Shape it.

---

### **Isabelle @ Adaption [TEAM]** (2026/05/28 07:03)
> Hey everyone! 👋We want to see more of how people are using Adaption in the wild, so we’re offering free film editing/content support for ambassadors who are open to doing demos or creative content around what they’re building with Adaption and sharing it on socials. 🎥We’re excited to support and amplify the community 🚀 especially people pushing interesting use cases and sharing their workflows.If you’re interested, send us:✨ what you’re building✨ the type of content you’d want to make✨ any ideas you haveSubmit your request here: https://forms.gle/c5Fqu23PPChAEi2v5Get back to us by next Wednesday June 3! ⏳
> We’re looking to support creators, builders, and community members making interesting things with Adaption.
> We’re offering free film/content support for selected ambassadors interested in creating demos, walkthroughs, experiments, or organic content around what they’re building.
> Fill this out by Wednesday June 3 ✨

---

### **Isabelle @ Adaption [TEAM]** (2026/05/28 21:38)
> Hi @here Next month, we are going to put resources behind **3 virtual hackathons or research sprints**. 🌏 🌍 🌎 What that looks like is we are happy to support your hackathon with prize money of $1k, and happy to support you with our research staff by giving a talk, we can also create a dedicated channel for your hackathon/research sprint once it reaches 50 participants. @Mackenzie @ Adaption and I can also help scale your credits, and give plus options.We would love to see what you currently care about. The hackathon doesn't have to be adaption themed, we are happy to support existing efforts or organizational gatherings you already are part of.Important: We will select the virtual groups we will support by next Wednesday 3rd. So if you want to buddy up with another ambassador, or propose something from an existing community just fill out this form by next Wednesday:https://docs.google.com/forms/d/e/1FAIpQLSffOnCb-guKEmleJQ343OZk3AYlMYnVdT8buk4G56OkEQwsMA/viewform?usp=previewHave fun! 😃 :adaption_logo:
> Use the form below to submit your request to host an event as an Adaption Ambassador. We strongly encourage virtual events as a scalable way to bring the Adaption community together across regions. In-person events are also welcome. All event requests must be reviewed and approved by the Adaption team before being hosted. Applications are review...

---

### **sara_hooker** (2026/06/01 19:24)
> This month compute is on us 🔥🔥🔥🔥https://x.com/adaption_ai/status/2061417476445893062?s=46
> Model training has been too slow for too long\.
> 
> Months of iteration\. Heavy infrastructure\. Specialized teams\.
> 
> AutoScientist goes from unstructured data to frontier model training in 2 days\.
> 
> Less time managing pipelines\. More time iterating\.

---

### **Mackenzie @ Adaption [TEAM]** (2026/06/02 22:05)
> 🚨 AMBASSADOR CONTENT REMINDER! 🚨Friendly reminder that the deadline to apply for content support is **tomorrow**!We're excited to help showcase what you're building with Adaption through:🎥 Demo videos📱 Social content📸 Product showcases✨ Builder spotlightsWhether you've built something cool with Adaptive Data, AutoScientist, or are experimenting with the platform in a unique way, we'd love to hear about it.Need inspiration? Some examples:🔹 Walkthroughs of your project or workflow🔹 Before-and-after results using Adaption🔹 A feature you're excited about🔹 A technical deep dive🔹 Creative or unexpected use casesIf you've been thinking about submitting, this is your sign 👀We're always looking for great stories from the community and can't wait to see what everyone has been building.Submit before the deadline tomorrow! 🚀

---

### **Sudip [Adaption] [TEAM]** (2026/06/03 01:28)
> Hi family, Adaptive Data now works on images 🎉 📷 Supporting more modalities has been a frequent ask from the Adaption community, and this launch is our first step in this direction. This feature enables you to accomplish data adaptation for a new category of tasks spanning  visual question answering, captioning, visual reasoning, image classification, and document QA. Bring your data however it already lives (URLs, embedded bytes, file refs), and everything you rely on for text carries over: Expand Your World across 242 languages, Blueprint for your own properties and policies.Looking forward to you all trying it out and sending us feedback. Blogpost: https://adaptionlabs.ai/blog/adaptive-data-multimodal Docs: https://docs.adaptionlabs.ai/guides/multimodal-context/
> Beyond Text: Adaptive Data for the Multimodal Era
> Supply images as context columns in Adaptive Data so models can reason over visual reference material alongside the prompt.

---

### **sara_hooker** (2026/06/05 02:09)
> A long overdue update @here ✨ We have made login, checking evals and viewing dashboard mobile friendly. So now you can go check on the go how each update went. This has been a frequent request, so I hope its helpful for many of you 🙂

---

### **Isabelle @ Adaption [TEAM]** (2026/06/05 19:03)
> @here**The AutoScientist challenge is OPEN! **:Science: 🎉 $50,000 in prizes. 10 categories. Four weeks to build and release your own frontier AI model. This is your chance to set new state-of-the-art in your field and release the weights to the world.**Part 1:** June 8–July 5. Finance, healthcare, language , legal, and marketing. Winners announced July 13.**Part 2**: July 6–August 3. Science, agriculture, data visualization, math and code, and all other domains. Winners announced August 10.Every accepted participant gets 1,000 in credits and free AutoScientist compute. Our research team will be here throughout — ask questions, find collaborators, get feedback in #1512149463278288916 Can't wait to see what everyone builds! ✨ 👉 Sign up & learn more: https://adaptionlabs.ai/blog/autoscientist-challenge
> Join the AutoScientist Challenge. A four-week global hackathon for builders, researchers, and domain experts to train and release frontier AI models across 10 categories. $50,000 in prizes.

---

### **sara_hooker** (2026/06/10 00:41)
> @here, we are only sharing this internally with people already on the platform. However, we have added chat. Over the next few months we will prototype research here on interactive interfaces. Right now it will feel like a normal chat, that is one reason we are only releasing it to existing users.However, keep your eyes open over next few months for some of our first experiments and prototypes for what we think should be the future of human AI interfaces. Enjoy and let us know if you have any feedback 🔥

---

### **sara_hooker** (2026/06/10 00:43)
> You will also notice, if you go to your profile page we just added badges to recognize when your run datasets in new domains. :Culture: :Science: :PreprocessNo: :OptimizerChosen: :PreprocessYes: A little way to celebrate how you adapt over time, and the projects you work on change. 🔥

---

### **sara_hooker** (2026/06/10 23:38)
> @here for those participating in the autoscientist challenge the challenge begins Hey everyone 👋So excited to have you all here for the AutoScientist Challenge. Here's everything you need to get started:**The goal: **Train and release a frontier AI model in your category and help train state-of-the-art benchmarks the whole world can build on.This challenge runs in two parts. You can enter Part 1, Part 2, or both. Here's how it breaks down:**Part 1 — Live now Closes July 5 | Winners announced July 13 Categories: Finance, Healthcare, Language, Legal, MarketingPart 2 — Opens July 6 Closes August 3 | Winners announced August 10 Categories: Science, Agriculture, Data Visualization, Math & Code, HR**Rules:- Submit to one of the 10 categories across Part 1, Part 2 or both.- Release your adapted dataset to Hugging Face and Kaggle- Release your model weights to Hugging Face and Kaggle- Show measurable improvement against the baseline on our held-out test setsBonus: post on LinkedIn or X tagging @adaption_ai / adaption-labs with a demoWe will go over all the rules and the guidance on the evaluations in our first office hours next week.**What you get:**- A shot at $4,000 first prize per category- $50K pool total- A shot at $1,000 second place prize per category- $50K pool total- 1,000 in credits for data adaptation + free computeAccess to the research team (that's us 👋)**Submit here (Part 1 only): ** https://share.hsforms.com/2r5RTDl9lSrqTQmqhRhEsQwuc9ybThere is a separate submission form for each part. This form is for Part 1 only. We'll share the Part 2 form when it opens. ****Full rules + details: **https://docs.google.com/document/d/17pM1RrJNXaUWr-LdeLFUAoMTPwMReK3kgV5YZqRYbcM/edit?usp=sharingWe're also hosting a Research Hour on June 18 at 7:30am PT/10:30am ET. Come ask us anything, get technical guidance, and meet other builders in the community.RSVP here:https://discord.com/events/1489364846855196814/1514273453581275217Can't wait to see what you build. Let's go 🚀
> Hey everyone 👋 So excited to have you all here for the AutoScientist Challenge. Here's everything you need to get started: The goal: Train and release a frontier AI model in your category and help train state-of-the-art benchmarks the whole world can build on. This challenge runs in two parts. ...

---

### **Sudip [Adaption] [TEAM]** (2026/06/11 00:04)
> Hi @everyone ,Tiny AutoScientist is out! It brings AutoScientist's automated training loop to small models, the 0.8B to 8B range most production systems actually deploy. Same system, same 35% relative improvement over human-configured training, now for the models you ship to edge, on-device, and latency-sensitive workloads.The reason this matters: small models are unforgiving. Less capacity, less slack, more sensitivity to learning rates and data quality. Training one well used to take months of careful tuning. Tiny AutoScientist automates that loop and gets it down to days, so a small model trained correctly stops being a compromise.Builders like you often find themselves squeezing models onto devices, fighting latency budgets, trying not to pay frontier prices for one narrow task. You know the bind. Small enough to fit, or good enough to use. Never both. Now you get both.Give it a try and let us know what you find.Blogpost: https://adaptionlabs.ai/blog/tiny-autoscientist
> The same AutoScientist system that outperforms human-configured training by a 35% relative improvement, now built for the 0.8B to 8B range most production systems actually deploy.

---

### **weiyinko** (2026/06/12 23:16)
> Hey @here, My name is Wei-Yin and I'm a new member of technical staff on the Adaption team! I'm here to hand out the first honorary award of the AutoScientist Challenge!I would like to hand the award to @Fernandosr85 for his **RegTechBR** dataset and model in the legal category: https://discordapp.com/channels/1489364846855196814/1490706153053618176/1513378815999737886. I'm super impressed by what you've achieved in record time and love the additional RAG + Claude comparison you did with your trained model. Incredible work already and I look forward to see what's next!cc @sara_hooker @Vie @ Adaption

---

### **Sudip [Adaption] [TEAM]** (2026/06/15 04:16)
> Hi folks, Just wanted to share that we recently enabled retries for AutoScientist so that even for datasets on which prior runs of AutoScientist have completed successfully. So you have the ability to relaunch AutoScientist runs and choose different options (like opting for Tiny now).  You should be able to compare the metrics from different runs in the the Measure tab as well. Try and let us know if you run into any issues.

---

### **Ross @ Adaption [TEAM]** (2026/06/16 02:56)
> ## Hello Adaption Community!I wanted to make an official announcement introducing myself. My name is Ross, and I'll be joining the team as the Community Ops Lead! I'm excited to get to know everyone, help support the community, and continue growing the Adaption family together. 💙 Please don't hesitate to ping me or send me a DM if you have any questions, feedback, ideas, or just want to chat. 📩  ## With that being said lets announce the next two Honorary Awards winners for the AutoScientist Challenge! 🎊  **Congratulations ** 🎊  @Ananya Daitkar for NyayaSetu + ZamanatAI in the Legal Tech category. - Tackling a real world problem that affects millions of undertrials and their families, while supporting 22 Indian languages, is no small feat. This is a great example of AI being applied where it can create meaningful impact in today's world.@Mabera  and the Nigeria WASH Health Model in the Healthcare category. - What stood out to me was the project's commitment to solving a problem that is often overlooked by mainstream AI systems. By applying AI to water, sanitation, and hygiene related health risks, this work has the potential to help save lives.cc @sara_hooker @Vie @ Adaption ## AutoScientist Research Hour ThursdayA friendly reminder for those attending, the AutoScientist Research Hour will take place: 2026-06-18T14:30:00.000Z to 2026-06-18T15:00:00.000Z  (your local time) here in discord!This will be super useful for anyone participating in the AutoScientist Challenge. Feel free to bring all your questions 📝 Event link here: https://discord.com/events/1489364846855196814/1514273453581275217See you there 👋 @everyone

---

### **sara_hooker** (2026/06/16 04:09)
> We are opening up our modeling residency program, along with hiring across engineering and research scientist roles. Join us and apply if you are interested 🔥 https://adaptionlabs.ai/careers
> Join Adaption to build adaptive AI that continually learns. Open roles in research, engineering, design, and GTM. Remote, SF, NYC, and global.

---

### **Ross @ Adaption [TEAM]** (2026/06/17 20:02)
> # AutoScientist Research Challenge Hour **Meeting Link**: meet.google.com/xkq-vrsn-xgsm 🌐**When?**: 2026-06-18T14:30:00.000Z to 2026-06-18T15:00:00.000Z 2026-06-18T14:30:00.000Z 🕙 Join **Sara Hooker** and the Adaption research team for a live Q&A session.- Ask technical questions- Get feedback on your approach- Learn tips for the challenge- Meet other participantsWhether you're submitting your first idea or refining your final results, drop in and chat with the team. 🚀 @everyone https://discord.com/events/1489364846855196814/1514273453581275217

---

### **Ross @ Adaption [TEAM]** (2026/06/18 19:38)
> Friendly reminder the AutoScientist Research Challenge Hour begins 2026-06-18T14:30:00.000Z 🕝Additional info stated above!!See you there Adaption Family 🤍@everyone

---

### **Ross @ Adaption [TEAM]** (2026/06/18 20:00)
> # AutoScientist Research Challenge Hour is LIVE!Join here: meet.google.com/xkq-vrsn-xgs 👈Slide deck: https://docs.google.com/presentation/d/1Tu0jGYK6wq0gV6jDzN16rvcM4UbQ2moKdbnt-J26MCs/edit?usp=sharing 📊 @everyone

---

### **Ross @ Adaption [TEAM]** (2026/06/20 03:00)
> # AI should work for everyoneAdaption supports **244 languages** from day one, helping bring powerful AI to more people around the world.Build the intelligence your world deserves. 🌍 @here

---

### **Ross @ Adaption [TEAM]** (2026/06/23 02:33)
> # 2 weeks remaining for the AutoScientist Challenge **Part 1**Just a friendly reminder you have a little under 2 weeks remaining for Part 1 of the AutoScientist Challenge *(ending July 5th, Part 2 kicks off July 6.)*. We recently added the #1518713251368669325 channel for common FAQ we are seeing in our community. If you have any questions or concerns do not hesitate to ping or dm me anytime! Best of luck @everyone, and Happy Adapting 🧬

---

### **Ross @ Adaption [TEAM]** (2026/06/23 21:36)
> # AutoScientist Challenge Research Hour  :adaption_logo: We are going to be hosting our second Research Hour for the AutoScientist Challenge 🏆 **When? ** 2026-06-26T15:30:00.000Z 🗓️ Join Shivalika Singh and the Adaption research team for an open Research Hour. Bring your technical questions, get unstuck, and meet other builders in the community.  @everyone  :adaption: https://discord.com/events/1489364846855196814/1518753320481853450

---

### **weiyinko** (2026/06/24 03:24)
> @everyone  A quick announcement: **General Win Rates is now on AutoScientist!**A lot of folks have been wondering if there's a global test set to compare your finetuned model against--and now there is! Your AutoScientist Dashboard will now display a "General Win Rates" plot that pits your model against a test set from the same domain as your adapted dataset.This feature is available for **Plus** members and above--which if you're currently participating in the AutoScientist Challenge then you should be! Please take a moment to give it a try and let me know if you have any questions.

---

### **Ross @ Adaption [TEAM]** (2026/06/26 00:16)
> ## Auto Scientist Challenge Research Hour pt 2 Reminder 🕚 Just a small reminder that we will be hosting the second AutoScientist Research Hour tomorrow featuring our very own @Shivalika.Bring your technical questions, get unstuck, and meet other builders working across the challenge! 📝 **Date & Time:** 2026-06-26T15:30:00.000Z 2026-06-26T15:30:00.000Z (your local timezone)@everyone https://discord.com/events/1489364846855196814/1518753320481853450

---

### **Ross @ Adaption [TEAM]** (2026/06/26 02:10)
> # Own a frontier AI model within days, not months :adaption_logo:**AutoScientist** automates the full model optimization loop so you stop depending on someone else's frontier.Remember,Everything intelligent Adapts

---

### **Ross @ Adaption [TEAM]** (2026/06/26 20:32)
> ## Friendly reminder the AutoScientist Research Challenge Hour pt2 begins at 2026-06-26T15:30:00.000Z 2026-06-26T15:30:00.000Z🕝Get your questions ready 📝 See you there Adaption Family :adaption_logo: Google Meet Link: https://meet.google.com/gbr-wisd-ydw@everyone

---

### **Ross @ Adaption [TEAM]** (2026/06/26 21:00)
> # AutoScientist Research Challenge Hour is LIVEJoin here:  https://meet.google.com/gbr-wisd-ydw@everyone

---

## Channel: #🧪︱autoscientist-challenge

### **Isabelle @ Adaption [TEAM]** (2026/06/08 22:05)
> Hello @MEMECRYPTO_362 | 💫💎 we are reviewing and sending out more acceptances today. Stay tuned. 🙂

---

### **Isabelle @ Adaption [TEAM]** (2026/06/08 22:07)
> Hello @Reuben ルーベン yes, we've updated the dates to give more time for everyone to participate and build. The dates are: **Part 1:** June 8 to July 5 -winners announced July 13 Categories: Finance, healthcare, language, legal, and marketing.**Part 2: **July 6 to August 3 - winners announced August 10 Categories: Science, agriculture, data visualization, math and code, and all other domains.

---

### **Vie @ Adaption [TEAM]** (2026/06/10 23:51)
> Hi @Eric I just sent you a DM. The issue should be resolved now.

---

### **Vie @ Adaption [TEAM]** (2026/06/11 02:29)
> Hi Vinod, I am checking now, will be right back to you.

---

### **Vie @ Adaption [TEAM]** (2026/06/11 02:45)
> Hi Vinod. I just sent you a DM. This should be resolved now.

---

### **Isabelle @ Adaption [TEAM]** (2026/06/11 21:11)
> Hello Everyone- we will be sending out another wave of acceptances to the challenge tomorrow. Stay tuned 😃

---

### **Isabelle @ Adaption [TEAM]** (2026/06/11 21:12)
> Hi @ash - can you please DM me your email and I will look into your account?

---

### **Isabelle @ Adaption [TEAM]** (2026/06/11 21:16)
> here is the submission form for Part 1 https://share.hsforms.com/2r5RTDl9lSrqTQmqhRhEsQwuc9yb

---

### **Isabelle @ Adaption [TEAM]** (2026/06/11 21:17)
> @lycoriz I've re-sent your credits email 🙂

---

### **Isabelle @ Adaption [TEAM]** (2026/06/11 21:17)
> can you please send me your email?

---

### **Isabelle @ Adaption [TEAM]** (2026/06/11 21:18)
> please send me your email and I will look into your account

---

### **Vie @ Adaption [TEAM]** (2026/06/13 02:03)
> Just sent a DM, checking on this now 🙂

---

### **Mabera** (2026/06/13 17:49)
> Hi team! Quick question: can one person submit to multiple categories in Part 1? For example, I have already submitted to Healthcare. Can I also submit to Finance and Language before July 5, or are we limited to one category per part? @sara_hooker @weiyinko

---

### **Alichi** (2026/06/13 23:40)
> Hi @sara_hooker I have two questions:1. how can we get autoscietist to train a fixed model for us? I have already trained with Llama and re-adapted my data to train again using Llama but it assigns a different model to me this time. Is there a way to select the model manually?2. will we have access to preference fine tuning during the course of the challenge? I understand it’s sth that’s being worked on but just wondering if it would be accessible during this challenge?

---

### **Jainam shah** (2026/06/14 05:00)
> Hit a plan limit: 20,000 rows per adaptation launch. Is this something we can override? or should I split my dataset into 2 halves and then use my own compute to do LORA on the combined enhanced dataset?

---

### **Shayekh** (2026/06/14 15:27)
> Hii ! I have trained a text summarization model for Kazakh (Kazakhstan).Track: Language (Kazakh), TinyAutoScientistAdapted Data (20k): https://huggingface.co/datasets/shayekh/kazakh-news-summarization-20k-adaptedModel (LoRA): https://huggingface.co/shayekh/kazakh-summarization-Llama-3.2-3B-InstructDemo: https://huggingface.co/spaces/build-small-hackathon/kazakh-summarization-TinyAutoScientistData Metrics: 340% relative improvementModel Metrics: 92% win rateBase Model: Llama-3.2-3B-Instruct (LoRA)

---

### **Vie @ Adaption [TEAM]** (2026/06/14 20:42)
> Hi @Reuben ルーベン. Just made an update 🙂 Do you mind checking to see if the credits are reflecting?

---

### **Vie @ Adaption [TEAM]** (2026/06/14 20:44)
> Hi @Humam zaman. Just updated! Please check 🙂

---

### **Vie @ Adaption [TEAM]** (2026/06/14 20:45)
> Hi @guts_blackswordsman_ You should be able to see them now. Do you mind checking and confirming?

---

### **Vie @ Adaption [TEAM]** (2026/06/14 20:47)
> Hi @sparthan All set! Do you mind confirming you can see the updates?

---

### **Jainam shah** (2026/06/15 05:16)
> Hii @Adaption  I have a Quick Question,  The number of epochs is not something I can change, So on Adaptation my model has 60-75% win rate because of just 1 Epoch on LORA, but when I perform 3 Epochs on my own compute, the win rate on similar head-to-head comparision that adaptation does gets me 94% win rate, so is there a possibility that I upload my weights on Adaptation, let it perform the comparision with base vs LORA, and show the graph in Adaptation itself? or any other worksround to show my Win rates?

---

### **Vie @ Adaption [TEAM]** (2026/06/15 22:10)
> Hello @coreprinciple! This has been updated. Do you mind checking to see if you see the updates now?

---

### **Vie @ Adaption [TEAM]** (2026/06/15 23:51)
> Hello @jarjarbinks. They should be reflecting now. Do you mind confirming?

---

### **Vie @ Adaption [TEAM]** (2026/06/16 00:15)
> Just sent you a DM

---

### **Vie @ Adaption [TEAM]** (2026/06/16 00:21)
> Hi @DAN 💀 I just updated your account. Do you mind confirming you see the changes?

---

### **Ross @ Adaption [TEAM]** (2026/06/16 03:03)
> Well deserved!!!

---

### **Ross @ Adaption [TEAM]** (2026/06/16 03:41)
> The correct date for part 1 would be ending on July 5 🙂

---

### **Ross @ Adaption [TEAM]** (2026/06/16 03:43)
> I understand and sorry for the confusion, these are just honorary winners! Submissions that stood out and ones we wanted to show a little love to. They are seperate from the actual competiton winners. I hope you had a great holiday where did you go off to? 🌴

---

### **Ross @ Adaption [TEAM]** (2026/06/16 03:44)
> Thank you for the warm welcome 😄

---

### **Ross @ Adaption [TEAM]** (2026/06/16 06:23)
> Hey @Jainam shah please share this in this channel : #1490706153053618176 😄 Love to see what you're building!

---

### **Ross @ Adaption [TEAM]** (2026/06/16 19:55)
> **__AutoScientist Challenge Rules:__**- Submit to one of the 10 categories across Part 1, Part 2 or both.- Release your adapted dataset to Hugging Face and Kaggle- Release your model weights to Hugging Face and Kaggle- Show measurable improvement against the baseline on our held-out test sets- Bonus: post on LinkedIn or X tagging @ adaption_ai / adaption-labs with a demo**Part 1:** Submission link: https://share.hsforms.com/2r5RTDl9lSrqTQmqhRhEsQwuc9ybPinning for visibility, Best of Luck everyone!!! 💙If you still have yet to recieve your 1000 credits, please dm me @Ross @ Adaption your sign up email 👍

---

### **Ross @ Adaption [TEAM]** (2026/06/16 19:55)
> Ross @ Adaption pinned a message.

---

### **Ross @ Adaption [TEAM]** (2026/06/16 23:02)
> Will take a look now 🙂

---

### **Ross @ Adaption [TEAM]** (2026/06/16 23:55)
> Hey @rudhrakash how can I help 🙂

---

### **Ross @ Adaption [TEAM]** (2026/06/17 02:22)
> GM @EMMINO 🏛 Do you mind dropping a screenshot?

---

### **Ross @ Adaption [TEAM]** (2026/06/17 02:41)
> After trying on my end, i was also not able to export with Kaggle - i'll loop in the team 🙂

---

### **Ross @ Adaption [TEAM]** (2026/06/17 22:24)
> I've notified the devs 😄 Thank you for pointing this out!

---

### **Vie @ Adaption [TEAM]** (2026/06/17 22:24)
> Hi @Mansi I just made some updates. Do you mind confirming you see them reflected?

---

### **Ross @ Adaption [TEAM]** (2026/06/17 23:48)
> We're working on a video tutorial, when it's ready I'll be sure to ping you!

---

### **Ross @ Adaption [TEAM]** (2026/06/17 23:48)
> Until then do you have specific questions?

---

### **Ross @ Adaption [TEAM]** (2026/06/18 01:42)
> Hey @soloking i'll drop the exact format soon for now please see #1490706153053618176

---

### **Ross @ Adaption [TEAM]** (2026/06/18 01:58)
> https://share.hsforms.com/2r5RTDl9lSrqTQmqhRhEsQwuc9ybHere is the submission form for **Part 1 **

---

### **Sudip [Adaption] [TEAM]** (2026/06/18 04:30)
> The mixed languages does look like an issue. We will investigate.  cc/ @Wilson @ Adaption We added support for images as a modality recently. You can find some documentation here:  https://docs.adaptionlabs.ai/guides/multimodal-context/
> Supply images as context columns in Adaptive Data so models can reason over visual reference material alongside the prompt.

---

### **Ziso** (2026/06/18 06:38)
> Hi! i want to use a gated dataset (MLRS/korpus_malti). I have access on huggingface but right now the adapt data has no way to recognize my access and download the dataset. Must I download it manually and then upload?

---

### **Ross @ Adaption [TEAM]** (2026/06/18 08:35)
> Are you getting an issue when importing here?

---

### **Wilson @ Adaption [TEAM]** (2026/06/18 09:31)
> Hi @jarjarbinks could you please provide the dataset id? You can get it from the dataset view page.

---

### **Ross @ Adaption [TEAM]** (2026/06/18 19:42)
> Hello!!You can see the rules here: https://discord.com/channels/1489364846855196814/1491823035089555516/1514330411428483144and the submission page for part 1:https://share.hsforms.com/2r5RTDl9lSrqTQmqhRhEsQwuc9yb

---

### **Ross @ Adaption [TEAM]** (2026/06/18 20:48)
> Hey @H I saw your message in the google meet, i'll try to get an answer from the team and get back 😄

---

### **Ross @ Adaption [TEAM]** (2026/06/18 20:49)
> Im happy you guys enjoyed the first Research Hour! As a reminder we'll have one organized each week.

---

### **Ross @ Adaption [TEAM]** (2026/06/18 20:50)
> I think that time is ideal for the community and team so most likely yes!

---

### **Ross @ Adaption [TEAM]** (2026/06/18 20:58)
> team is still investigating @DAN 💀

---

### **Ross @ Adaption [TEAM]** (2026/06/18 20:59)
> On my end it said unsuccessful at first, and later on I got a new email saying that It was successfull.

---

### **Ross @ Adaption [TEAM]** (2026/06/18 20:59)
> When I recieve an update i'll be sure to ping you. Have you tried on other datasets? Or only the same @DAN 💀

---

### **Ross @ Adaption [TEAM]** (2026/06/18 22:18)
> ## Announcing the Next Honorary Award Winner 🎊  Join me in congratulating @Asad Ullah Dogar and his project: Gemma-3-4b-it-neglected-tropical-diseasesHis work is helping clean Medical data in off-grid & rural clinics!!!🏥 We love what you are building and would like to send you some Adaption Swag!!cc. @Vie @ Adaption @sara_hooker As a reminder for everyone we will also be giving our honorary awards across the entire challenge, to be considered share your adapted dataset in  #1490706153053618176 or #1514332406138802246 🏆

---

### **Ross @ Adaption [TEAM]** (2026/06/18 23:29)
> Let us know when you try again @DAN 💀 😄

---

### **Ross @ Adaption [TEAM]** (2026/06/19 00:05)
> The team is notified, sorry for the inconvenience!

---

### **Ross @ Adaption [TEAM]** (2026/06/19 00:07)
> Hey @H, We do run the actual GPU training loop using the auto scientist selected parameters. However it is only available through the UI but our team is working to support it through API soon!

---

### **Ross @ Adaption [TEAM]** (2026/06/19 01:55)
> Hey sueshi, are you viewing your results correctly? There is also a section to export your dataset under "share"

---

### **Ross @ Adaption [TEAM]** (2026/06/19 01:56)
> Didn't worked 😁

---

### **H** (2026/06/19 03:50)
> alright thanks so much

---

### **Vie @ Adaption [TEAM]** (2026/06/19 03:59)
> Hi @H I just sent you a DM. 🙂

---

### **Ross @ Adaption [TEAM]** (2026/06/19 04:02)
> Hello everyone 🙂 Going forward if you ever run into any bugs / weird errors please report them in #1517295030103183390

---

### **Ross @ Adaption [TEAM]** (2026/06/19 08:12)
> Correct!

---

### **Abdullah Moazzam** (2026/06/19 16:07)
> Is it possible to add our own reasoning trace in the training data? Or should we add that to the Completion itself using some tags such as <reasoning_start> and <reasoning_end>My dataset has a reasoning_trace column. When I use Data Adaption, it creates another reasoning trace but does not take into account the reasoning trace I already have.

---

### **Ross @ Adaption [TEAM]** (2026/06/19 19:09)
> I'll look into this and get back!

---

### **Ross @ Adaption [TEAM]** (2026/06/19 19:34)
> Can confirm you guys can submit multiple times @K𝖆𝖗𝖙𝖍𝖎𝖐 R V you can just submit the form again 🙂cc @Abdullah Moazzam

---

### **Ross @ Adaption [TEAM]** (2026/06/19 22:03)
> Hey Vivek! Welcome 😄 you can see the current FAQ here:https://docs.google.com/document/d/17pM1RrJNXaUWr-LdeLFUAoMTPwMReK3kgV5YZqRYbcM/edit?usp=sharingalso please feel free to dm me your email so I can give you the credits!
> Hey everyone 👋 So excited to have you all here for the AutoScientist Challenge. Here's everything you need to get started: The goal: Train and release a frontier AI model in your category and help train state-of-the-art benchmarks the whole world can build on. This challenge runs in two parts. ...

---

### **Ross @ Adaption [TEAM]** (2026/06/19 22:10)
> There is no support channel feel free to let me know how I can help!

---

### **Ross @ Adaption [TEAM]** (2026/06/19 22:11)
> Yes please do!

---

### **Ross @ Adaption [TEAM]** (2026/06/19 22:11)
> Of course, will add those now!

---

### **Ross @ Adaption [TEAM]** (2026/06/19 22:31)
> @disable @Grimoors Credits added, please confirm on your end 😄 !

---

### **Ross @ Adaption [TEAM]** (2026/06/19 22:53)
> Can you try refreshing?

---

### **Ross @ Adaption [TEAM]** (2026/06/19 23:04)
> Interesting, I'll ask for some guidance on this!

---

### **Ross @ Adaption [TEAM]** (2026/06/19 23:08)
> So everytime, you have to manually click that button for it to work?

---

### **Ross @ Adaption [TEAM]** (2026/06/19 23:09)
> Yeah I'll ping the team, and after you click update again, it works right? @DAN 💀

---

### **Vie @ Adaption [TEAM]** (2026/06/19 23:15)
> Hi @horatio were you able to receive your credits?  If not can you please DM me  your email and I will get that sorted.

---

### **Ross @ Adaption [TEAM]** (2026/06/20 06:47)
> Responded in our thread above @DAN 💀

---

### **Isabelle @ Adaption [TEAM]** (2026/06/20 20:28)
> Hi @KingsleyCaesar1 - have you signed up for the challenge here? https://share.hsforms.com/22aXHNrCbQ8qEI_UOJgFVrwuc9yb Please do so first if you haven't, then I can issue credits.

---

### **Isabelle @ Adaption [TEAM]** (2026/06/20 20:29)
> @K𝖆𝖗𝖙𝖍𝖎𝖐 R V Can you confirm if you've applied via this form? https://share.hsforms.com/22aXHNrCbQ8qEI_UOJgFVrwuc9yb

---

### **Isabelle @ Adaption [TEAM]** (2026/06/20 20:40)
> I've just sent you a welcome email with credits. Let me know if you need anything else.

---

### **Ross @ Adaption [TEAM]** (2026/06/20 23:25)
> I can help speed this up, dm me your email

---

### **Ross @ Adaption [TEAM]** (2026/06/20 23:27)
> Here are the rules!

---

### **Ross @ Adaption [TEAM]** (2026/06/20 23:28)
> Send me your emails in DM's @here if you haven't recieved them yet. I'll manually add them right now!

---

### **Ross @ Adaption [TEAM]** (2026/06/20 23:31)
> @K𝖆𝖗𝖙𝖍𝖎𝖐 R V you should be all set!

---

### **Ross @ Adaption [TEAM]** (2026/06/20 23:32)
> Your account has already recieved the credits @Elena you're currently at 500 with a plus plan for 1 month.

---

### **Ross @ Adaption [TEAM]** (2026/06/20 23:33)
> That means you must have used 500 out of the 1000 already

---

### **Ross @ Adaption [TEAM]** (2026/06/21 05:54)
> No worries maybe it was an error, I reset it to 1000!

---

### **Ross @ Adaption [TEAM]** (2026/06/21 06:09)
> Anything in the Health field should be fine!

---

### **Ross @ Adaption [TEAM]** (2026/06/21 06:10)
> According to the FAQ Your model is evaluated relative to the baseline you train on, not a fixed external model. Dataset quality and held-out test set performance both factor into scoring.

---

### **Ross @ Adaption [TEAM]** (2026/06/21 08:37)
> Dm me your email I'll get you the credits!

---

### **Vie @ Adaption [TEAM]** (2026/06/22 12:39)
> Hi @rach :) Just sent you a DM

---

### **Vie @ Adaption [TEAM]** (2026/06/22 12:39)
> Hi @phantomisque I just sent you a DM

---

### **Ross @ Adaption [TEAM]** (2026/06/22 19:59)
> @Batman @Tonic please dm me your emails, and I'll assign the credits 🙂

---

### **Ross @ Adaption [TEAM]** (2026/06/22 21:26)
> I sent you a dm! 😄

---

### **Ross @ Adaption [TEAM]** (2026/06/22 22:36)
> How can I help?

---

### **Ross @ Adaption [TEAM]** (2026/06/22 22:36)
> If anyone is missing credits please dm your emails and I'll add ASAP.

---

### **Ross @ Adaption [TEAM]** (2026/06/23 01:52)
> Replied in #1516871335811481832  🙂

---

### **Ross @ Adaption [TEAM]** (2026/06/23 21:23)
> No questions are stupid!

---

### **Ross @ Adaption [TEAM]** (2026/06/23 21:26)
> I don't know the exact answer but just a reminder, the main goal of the challenge is to train and release an AI model to help train state-of-the-art benchmarks the whole world can build on!

---

### **Ross @ Adaption [TEAM]** (2026/06/23 21:27)
> Were having a research hour this friday, I'll post the announcement now! You will be able to ask any questions there!

---

### **Ross @ Adaption [TEAM]** (2026/06/24 03:04)
> Just wanted to follow up on this, the team is working on a fix. I'll ping you when I get an update on my end!

---

### **sara_hooker** (2026/06/24 03:38)
> This is huge, big shoutout to @weiyinko for leading here, this allows you to see how you are doing on unseen tasks from your domain. It helps you avoid overfitting. If you do poorly on unseen winrates, would recommend augmenting with more general data from your domain.

---

### **Ross @ Adaption [TEAM]** (2026/06/24 20:09)
> Hey @Pratham how many rows was your dataset?

---

### **Ross @ Adaption [TEAM]** (2026/06/24 20:23)
> Hey @K𝖆𝖗𝖙𝖍𝖎𝖐 R V under the share section!

---

### **Ross @ Adaption [TEAM]** (2026/06/24 21:04)
> I'll ask the team and get back @Tejadhith @K𝖆𝖗𝖙𝖍𝖎𝖐 R V

---

### **Ross @ Adaption [TEAM]** (2026/06/24 21:10)
> I was told that the dataset you download after the autoscientist training is done should have the additional data!

---

### **Ross @ Adaption [TEAM]** (2026/06/24 21:10)
> Is this not the case?

---

### **Ross @ Adaption [TEAM]** (2026/06/24 21:19)
> Autoscientist starts runs with your suggested config and then experiments to finalize best config which is returned in the end. Currently if it's a retry of failed run, we reuse augmented data from initial setting.

---

### **Ross @ Adaption [TEAM]** (2026/06/24 21:20)
> Did you see this when you re-tried a failed job ? or when you re-run same dataset with successful autoscientist run but with different config?

---

### **Ross @ Adaption [TEAM]** (2026/06/24 21:40)
> Thank you for reaching out - no need to be sorry.For a) There is no work around for 20k rows, it is the cap.b) For the time being there is no way to select model / model size!

---

### **Ross @ Adaption [TEAM]** (2026/06/25 00:34)
> ## The next Honorary Award Winner  for the AutoScientist challenge is.... @sueshi 🎊They are working on marketing copywriting across: ad copy, email campaigns, product descriptions, brand voice rewriting, and campaign data insights!🖊️We love what you are building and would like to send you some Adaption Merch!!cc. @Vie @ Adaption  @sara_hooker

---

### **Ross @ Adaption [TEAM]** (2026/06/25 08:13)
> @bingbangboom this would be a workout around for your situation! Big thank you to Sara for pointing that out 🙌🏼

---

### **Ross @ Adaption [TEAM]** (2026/06/26 20:28)
> That should be fine! Maybe use different posts on X and linkden if you want to show off 2 different submissions 😄

---

### **Ross @ Adaption [TEAM]** (2026/06/26 20:30)
> I had replied to you here @K𝖆𝖗𝖙𝖍𝖎𝖐 R V did you see it?

---

### **Ross @ Adaption [TEAM]** (2026/06/26 23:33)
> We are aware there is an issue with credits, the team is investigating now.

---

### **Ross @ Adaption [TEAM]** (2026/06/27 00:52)
> Credit issue should be fixed! Ping me if you run into any problems

---

## Channel: #🪲︱bug-reports

### **Andrija @ Adaption [TEAM]** (2026/06/23 02:30)
> Hi @Gimmyalex, I looked at both of your datasets and unfortunately the format where ###Instruction ... ###Response are in the same column is not supported atm. We are constantly working on adding support for the new formats so this might be added soon. Until then I suggest you split your instruction column into 2 such that 1st becomes ###Instruction part (this one will be marked as prompt) and 2nd becomes ###Response part (this one will be marked as completion).Hope this helps!

---

### **Ross @ Adaption [TEAM]** (2026/06/24 03:33)
> Going forward please use #1519094387068375151 for reports!

---

### **Ross @ Adaption [TEAM]** (2026/06/24 21:23)
> how many rows was your dataset?

---

### **Ross @ Adaption [TEAM]** (2026/06/24 21:36)
> For 20,000 rows this is not abnormal behaviour, you'll have to wait for it to finish!

---

### **Ross @ Adaption [TEAM]** (2026/06/25 02:30)
> Will ask the team!

---

### **Andrija @ Adaption [TEAM]** (2026/06/25 17:03)
> Thanks for reporting this! We located the issue ... We will get back once fix is in place

---

### **Ross @ Adaption [TEAM]** (2026/06/26 22:57)
> DM'd!

---

### **Ross @ Adaption [TEAM]** (2026/06/26 22:57)
> Please Dm me your email in the meantime!

---

### **Ross @ Adaption [TEAM]** (2026/06/26 22:58)
> Team is investigating this

---

