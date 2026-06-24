# Legal Category Datasets

- **theatticusproject/cuad** – *Contract Understanding Atticus Dataset (CUAD)*.  CUAD contains 510 real contracts with 13,000+ expert labels across 41 legal clause types (e.g. “Governing Law,” “Confidentiality,” etc.).  This fine-grained clause-extraction task is known to challenge base LLMs: a model must parse dense contract text to extract or classify specific clauses.  Baselines typically struggle with the specialized legal terminology and precise span extraction required.  For fine-tuning, use a QA-style prompt: include the contract text and ask for the target clause/category. For example:

  ```
  Prompt: "Identify the **Termination** clause in the following contract excerpt and extract its key terms:
  [Contract text goes here]"
  Completion (Chain-of-Thought): "First, I scan for keywords like “terminate” or “notice.” I see the sentence: 'Either party may terminate this Agreement upon thirty (30) days’ written notice…'. This appears to be the Termination for Convenience clause. Key terms are: notice period = 30 days. **Answer:** The clause is 'Either party may terminate… 30 days’ notice' (30-day notice period)."
  ```  

  This format encourages the model to reason step-by-step (identify keywords, context) before giving the answer. By fine-tuning on such examples, the model learns to generate intermediate reasoning (“first I check… then I find…”) as it extracts each clause.  

- **strova-ai/legal_contract_dataset** – *Synthetic Legal Contract Q&A (compliance focus)*. This is a high-quality synthetic corpus of contract-related Q&A modeled on SEC filings and regulatory scenarios.  It contains questions about regulatory compliance and risk (e.g. “detect high-risk clauses before deployment”).  Because the content simulates realistic compliance issues (with nuanced contract language), a base LLM will often miss subtle compliance requirements or contract risks.  We train on prompts like:

  ```
  Prompt: "Suppose a new customer contract contains an auto-renewal provision without clear notice terms. Is this a compliance risk under consumer protection regulations? Why or why not?"
  Completion (Chain-of-Thought): "I first note that auto-renewal clauses can be regulated, especially if notice terms are unclear. Regulations often require clear notice for auto-renewals. Since this contract lacks clear notice, it likely violates those rules. **Answer:** Yes, it is a compliance risk because lack of notice conflicts with consumer auto-renewal disclosure laws."
  ```
  
  Here, the model is guided to articulate its reasoning (“I first note… then…”), linking contract details to compliance rules. This forces it to use “cognitive blocks” (identifying clause, recalling regulation) before the answer.  

- **prajubhao/legal-compliance-ai-dataset** – *Legal Compliance Q&A*. A small (≈220-row) dataset of legal/regulatory questions (e.g. NDA risk, AI-generated contracts, financial compliance).  Each example pairs an instruction (“Summarize NDA risks”) or question with an expert answer.  Baseline LLMs often give vague answers on such domain-specific issues.  Fine-tuning with chain-of-thought helps. For instance:

  ```
  Prompt: "Summarize the key risks in a non-disclosure agreement (NDA)."
  Completion (Chain-of-Thought): "I think of common NDA pitfalls. First, if confidentiality terms are too broad, they may unfairly limit a party’s rights. Second, lacking a clear duration means obligations could last indefinitely. Third, overly broad definitions of confidential info can be problematic. **Answer:** Key NDA risks include vague confidentiality scope, indefinite duration, and unbalanced restrictions."
  ```

  This format (drawn from the dataset’s style, e.g. Q&A examples) ensures the model “talks through” its analysis of legal risks. The chain-of-thought (“I think of… first… second…”) trains the model to reveal its reasoning steps, defeating the base model’s tendency to give shorthand or incomplete answers.  

Each recommended format begins with a clear **prompt** (question plus context) and an answer that includes *structured reasoning* (“Step 1… Step 2…”) before the final **Answer**. This guides the fine-tuned model to output the reasoning trace itself during generation, improving accuracy on these hard tasks.

# Finance Category Datasets

- **ibm-research/finqa** – *FinQA (Financial QA)*.  FinQA has ∼2.8K financial reports with ~8K Q&A pairs involving detailed numerical reasoning.  Questions require arithmetic over tables and text (e.g. computing growth rates, sums, ratios). Base LLMs fail here because they must parse tables and perform multi-step math beyond rote knowledge.  A good prompt format for fine-tuning is:

  ```
  Prompt: "Based on the following excerpt from a financial report, what is the change in net income from 2019 to 2020? [Insert relevant table rows or numbers here]"
  Completion (Chain-of-Thought): "First, I find net income for 2019 and 2020. From the text, net income was $X in 2019 and $Y in 2020. The change is $Y – $X. I compute: Y minus X equals $Z. **Answer:** The net income changed by $Z from 2019 to 2020."
  ```
  
  Here the chain-of-thought (“First… I find… then I compute…”) makes the calculation explicit. By training on many such examples (reflecting the structured reasoning in FinQA), the model learns to carry out the arithmetic steps itself, outperforming the base model.  

- **yale-nlp/FinanceMath** – *FinanceMath (Tabular Arithmetic)*. A small dataset (≈1.2K examples) of math word problems in finance, often requiring parsing markdown tables and domain-specific terms.  For example, questions like “What is the price-to-earnings ratio given these values?” require both finance knowledge and multi-step math.  The description notes this task “requires the model to comprehend specialized financial terminology and interpret tabular data”.  We fine-tune with prompts such as:

  ```
  Prompt: "Refer to this income statement table and compute the earnings per share (EPS): [table showing net income and shares outstanding]."
  Completion (Chain-of-Thought): "I see net income = $A and shares = B. EPS is net income divided by shares. Calculate $A ÷ B = $C. **Answer:** $C"
  ```
  
  The model is trained to output each reasoning step (“EPS = net income/share … compute = $C”) before the final answer. This chain-of-thought format (parsing table values, performing division) targets the arithmetic reasoning in FinanceMath and forces the model to show its work, which defeats the baseline’s superficial predictions.  

- **ImBinarry/FinClaimRadar-Financial-Reasoning** – *Financial Claim Veracity* (630 examples). This dataset contains synthetic financial claims (e.g. news or expert quotes) with detailed reasoning chains and a classification of the claim’s evidentiary basis (e.g. “Reported Factual Data” vs. “Expert Opinion”).  Each example comes with a multi-step justification (as shown in sample chains above).  Such tasks demand nuanced reasoning about evidence and credibility.  Fine-tuning prompts should elicit similar thinking. For example:

  ```
  Prompt: "A report claims 'X corp’s debt ratio fell after the merger.' Determine if this is supported by data, giving detailed reasoning."
  Completion (Chain-of-Thought): "First, identify evidence: I see a table or text mentioning debt pre- and post-merger. Suppose debt went from $M to $N. This supports the claim. Next, check context: Is merger date given? If yes, timeline matches. **Answer:** It is supported (Reported Data) because the reported values ($M → $N) confirm the decrease."
  ```

  Training the model to output this kind of step-by-step analysis (“First identify evidence… Next check timeline…”) aligns with FinClaimRadar’s structured reasoning. It teaches the LLM to break down complex financial assertions logically. In practice, a fine-tuned model will enumerate evidentiary checks and then state the conclusion, outperforming the baseline on these forensic accounting reasoning tasks.

**Sources:** Each dataset is publicly available (see the Hugging Face IDs above). The descriptions and statistics cited come from the official dataset pages. These sources highlight the specialized, reasoning-heavy nature of the tasks (e.g. CUAD’s 41 clause types and FinanceMath’s table math) and justify why they challenge out-of-the-box models. The prompt templates with chain-of-thought are our recommendations for fine-tuning to exploit these datasets’ reasoning demands.