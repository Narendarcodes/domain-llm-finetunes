import os
import sys
import requests

# Reconfigure standard output to UTF-8 to support terminal emojis and special characters on Windows
sys.stdout.reconfigure(encoding='utf-8')

def load_api_key():
    env_path = ".env"
    if not os.path.exists(env_path):
        print("[ERROR] .env file not found! Please create a .env file with your ADAPTION_API_KEY.")
        sys.exit(1)
        
    with open(env_path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line.startswith("ADAPTION_API_KEY="):
                val = line.split("ADAPTION_API_KEY=")[1].strip()
                # Strip wrapping quotes
                if (val.startswith('"') and val.endswith('"')) or (val.startswith("'") and val.endswith("'")):
                    val = val[1:-1]
                return val
                
    print("[ERROR] ADAPTION_API_KEY not found in .env file.")
    sys.exit(1)

def main():
    api_key = load_api_key()
    base_url = "https://api.prod.adaptionlabs.ai/api/v1"
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
    
    print("\n" + "="*80)
    print("        ADAPTION LABS - DATASET & EVALUATION METRICS RETRIEVER (READ-ONLY)")
    print("="*80)
    
    try:
        # 1. Fetch list of all datasets
        resp = requests.get(f"{base_url}/datasets", headers=headers)
        if resp.status_code != 200:
            print(f"[ERROR] Failed to fetch datasets from API (HTTP {resp.status_code})")
            print(resp.text)
            return
            
        datasets = resp.json().get("datasets", [])
        print(f"Total Datasets Found: {len(datasets)}\n")
        
        for idx, ds in enumerate(datasets, 1):
            ds_id = ds.get("dataset_id")
            name = ds.get("name")
            status = ds.get("status")
            row_count = ds.get("row_count", "N/A")
            created_at = ds.get("created_at", "N/A")
            
            # Column mapping
            mapping = ds.get("configured_column_mapping")
            mapping_str = "N/A"
            if mapping:
                mapping_str = ", ".join([f"{k} -> {v}" for k, v in mapping.items() if v])
                
            # Progress status
            progress = ds.get("progress")
            progress_str = "0%"
            if progress:
                percent = progress.get("percent", 0)
                processed = progress.get("processed_rows", 0)
                total = progress.get("total_rows", 0)
                progress_str = f"{percent}% ({processed}/{total} rows)"
                
            # Error data
            error_data = ds.get("error_data")
            error_str = ""
            if error_data:
                error_str = f" | ERROR: {error_data.get('message', 'Unknown Error')}"
                
            # Fetch detailed evaluation metrics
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
                    improvement_val = quality.get("improvement_percent")
                    percentile_val = quality.get("percentile_after")
                    
                    if isinstance(improvement_val, (int, float)):
                        improvement = f"{improvement_val:.1f}%"
                    if isinstance(percentile_val, (int, float)):
                        percentile = f"{percentile_val:.1f}%"
            
            # Print detailed block
            print(f"{idx}. Dataset: {name}")
            print(f"   - ID:           {ds_id}")
            print(f"   - Status:       {status.upper()}{error_str}")
            print(f"   - Created:      {created_at}")
            print(f"   - Rows:         {row_count}")
            print(f"   - Progress:     {progress_str}")
            print(f"   - Mappings:     {mapping_str}")
            print(f"   - Grade:        {grade_before} -> {grade_after}")
            print(f"   - Score:        {score_before} -> {score_after}")
            print(f"   - Improvement:  {improvement}")
            print(f"   - Percentile:   {percentile}")
            print("-" * 50)
            
    except Exception as e:
        print(f"[ERROR] An unexpected exception occurred: {e}")

if __name__ == "__main__":
    main()
