import os
import sys
import time
from dotenv import load_dotenv
from adaption import Adaption

# Load API Key from .env
load_dotenv()
api_key = os.getenv("ADAPTION_API_KEY")
if not api_key:
    print("[ERROR] ADAPTION_API_KEY not found in .env!")
    sys.exit(1)

client = Adaption(api_key=api_key)

LEGAL_FILE = "data/legal/legal_curated_augmented.jsonl"

LEGAL_BLUEPRINT = """You are a senior corporate counsel and expert legal analyst. When processing contract clauses or legal problems, you must adhere to the following scaffolding rules:
1. Always structure your response into two distinct parts: a thinking process and a final answer.
2. Begin your response with the `<think>` tag.
3. Within the thinking process, break down your analysis into clear, labeled steps:
   - Issue/Topic Identification: State the legal question or classification target.
   - Rule/Clause Reference: Cite the specific rules of evidence, tax code, or contract terms.
   - Rule-Element Scaffolding / Application: Apply the rule elements step-by-step to the facts or contract text.
   - Conclusion Rationale: Summarize why the classification or answer is logically sound.
4. End the thinking process with the `</think>` tag.
5. Provide the final classification label, category name, or category 'NONE' (for CUAD) or 'Yes'/'No'/'Entailment'/'Contradiction' (for hearsay/tax cases) strictly within the `<answer>` and `</answer>` tags. E.g., <answer>Termination For Convenience</answer>.
"""

def upload_and_adapt(filepath, name, blueprint):
    print(f"\n--- Processing {name} ({filepath}) ---")
    if not os.path.exists(filepath):
        print(f"[ERROR] File {filepath} does not exist. Run augment script first!")
        return None

    # 1. Upload dataset
    print(f"Uploading {filepath}...")
    upload_res = client.datasets.upload_file(filepath)
    dataset_id = upload_res.dataset_id
    print(f"Uploaded successfully. Dataset ID: {dataset_id}")

    # 2. Wait for processing
    print("Waiting for dataset ingestion processing...")
    while True:
        status = client.datasets.get_status(dataset_id)
        if status.row_count is not None:
            print(f"Ingested row count: {status.row_count}")
            break
        time.sleep(2)

    # 3. Start adaptation run
    print("Starting adaptation run on platform...")
    run_res = client.datasets.run(
        dataset_id,
        column_mapping={"prompt": "instruction", "completion": "output"},
        brand_controls={
            "length": "detailed",
            "safety_categories": [],
            "hallucination_mitigation": False,
            "blueprint": blueprint
        }
    )
    print(f"Adaptation job run started. Run ID: {run_res.run_id}")
    print(f"Estimated credits: {run_res.estimated_credits_consumed}")
    return dataset_id

def main():
    # 1. Adapt Legal
    legal_id = upload_and_adapt(LEGAL_FILE, "cuad_legal_risk_classification_v2", LEGAL_BLUEPRINT)
    
    print("\n=======================================================")
    print("LEGAL JOB LAUNCHED SUCCESSFULLY!")
    print(f"New Legal Dataset ID:   {legal_id}")
    print("Wait for this dataset to succeed on the dashboard, then trigger retraining.")
    print("=======================================================")

if __name__ == "__main__":
    main()
