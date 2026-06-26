import os
import sys
import requests

# Set stdout to UTF-8 to prevent Windows terminal display errors with non-ASCII chars
sys.stdout.reconfigure(encoding='utf-8')

# Manual parsing of .env to avoid dependency on python-dotenv
def load_env_api_key():
    env_path = ".env"
    if not os.path.exists(env_path):
        print("Error: .env file not found!")
        sys.exit(1)
        
    with open(env_path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line.startswith("ADAPTION_API_KEY="):
                # Strip quotes and spacing
                val = line.split("ADAPTION_API_KEY=")[1].strip()
                if (val.startswith('"') and val.endswith('"')) or (val.startswith("'") and val.endswith("'")):
                    val = val[1:-1]
                return val
    print("Error: ADAPTION_API_KEY not found in .env!")
    sys.exit(1)

api_key = load_env_api_key()
base_url = "https://api.prod.adaptionlabs.ai/api/v1"
headers = {
    "Authorization": f"Bearer {api_key}",
    "Content-Type": "application/json"
}

print("Fetching datasets from Adaption Labs API...")

try:
    resp = requests.get(f"{base_url}/datasets", headers=headers)
    if resp.status_code != 200:
        print(f"Error fetching datasets: API returned HTTP {resp.status_code}")
        print(resp.text)
        sys.exit(1)
        
    data = resp.json()
    datasets = data.get("datasets", [])
    print(f"Found {len(datasets)} datasets in total.\n")
    
    # We will build a report list
    report_lines = []
    report_lines.append("# Adaption Labs Datasets & Evaluation Metrics Report\n")
    report_lines.append(f"Generated via Adaption API Key integration.\n")
    report_lines.append("| Name | Dataset ID | Status | Rows | Grade (Bef/Aft) | Score (Bef/Aft) | Improvement | Percentile |\n")
    report_lines.append("| --- | --- | --- | --- | --- | --- | --- | --- |\n")
    
    for idx, ds in enumerate(datasets, 1):
        ds_id = ds.get("dataset_id")
        name = ds.get("name")
        status = ds.get("status")
        row_count = ds.get("row_count", "N/A")
        
        print(f"[{idx}/{len(datasets)}] Checking dataset: {name} (ID: {ds_id})")
        
        # Get evaluation details
        grade_before, grade_after = "N/A", "N/A"
        score_before, score_after = "N/A", "N/A"
        improvement = "N/A"
        percentile = "N/A"
        
        eval_resp = requests.get(f"{base_url}/datasets/{ds_id}/evaluation", headers=headers)
        if eval_resp.status_code == 200:
            eval_data = eval_resp.json()
            quality = eval_data.get("quality")
            if quality:
                grade_before = quality.get("grade_before", "N/A")
                grade_after = quality.get("grade_after", "N/A")
                score_before = quality.get("score_before", "N/A")
                score_after = quality.get("score_after", "N/A")
                improvement = quality.get("improvement_percent", "N/A")
                percentile = quality.get("percentile_after", "N/A")
                
                # Format improvement and percentile
                if isinstance(improvement, (int, float)):
                    improvement = f"{improvement:.1f}%"
                if isinstance(percentile, (int, float)):
                    percentile = f"{percentile:.1f}%"
        
        # Format table row
        report_lines.append(f"| {name} | `{ds_id}` | {status} | {row_count} | {grade_before} → {grade_after} | {score_before} → {score_after} | {improvement} | {percentile} |\n")
    
    # Save the report
    report_dir = "reports"
    os.makedirs(report_dir, exist_ok=True)
    report_path = os.path.join(report_dir, "platform_evaluation_summary.md")
    
    with open(report_path, "w", encoding="utf-8") as f:
        f.writelines(report_lines)
        
    print(f"\nAll metrics fetched successfully! Summary saved to: {report_path}")
    
    # Print the report to stdout so we can see it
    print("\n" + "="*80)
    print("DATASET EVALUATION METRICS SUMMARY")
    print("="*80)
    for line in report_lines[2:]:
        print(line.strip())
    print("="*80)

except Exception as e:
    print(f"An error occurred: {e}")
    sys.exit(1)
