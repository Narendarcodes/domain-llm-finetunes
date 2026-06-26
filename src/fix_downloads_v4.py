"""
Fix downloads v4 - Direct HTTP download of parquet/JSONL files from HuggingFace repos.
Also searches for alternative Telugu datasets that are in standard (non-script) format.
"""
import os
import sys
import json
import logging
import requests
import io
from pathlib import Path
from datetime import datetime

# Read HF token from environment (never hardcode credentials in source)
os.environ["HF_TOKEN"] = os.environ.get("HF_TOKEN", os.environ.get("HUGGING_ACCESS_TOKEN", ""))

BASE_DIR = Path(r"c:\Users\golla\Documents\Projects\adaptionlab hackathon")
DATASETS_DIR = BASE_DIR / "datasets"
LOGS_DIR = BASE_DIR / "logs"

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s | %(levelname)-8s | %(message)s',
    handlers=[
        logging.FileHandler(LOGS_DIR / "fix_downloads_v4.log", encoding='utf-8'),
        logging.StreamHandler(sys.stdout)
    ]
)
logger = logging.getLogger(__name__)

HEADERS = {"Authorization": f"Bearer {os.environ['HF_TOKEN']}"}


def save_rows(rows, target_dir_name, name, license_str, columns=None):
    target_dir = DATASETS_DIR / target_dir_name
    target_dir.mkdir(exist_ok=True)
    output_file = target_dir / "data.jsonl"
    with open(output_file, 'w', encoding='utf-8') as f:
        for item in rows:
            f.write(json.dumps(item, ensure_ascii=False, default=str) + '\n')
    marker = target_dir / "_downloaded.json"
    with open(marker, 'w', encoding='utf-8') as f:
        json.dump({
            "name": name,
            "downloaded_at": datetime.now().isoformat(),
            "num_rows": len(rows),
            "columns": columns or [],
            "license": license_str
        }, f, indent=2)
    logger.info(f"Saved {name}: {len(rows)} rows -> {output_file}")
    return True


def list_repo_files(repo_id, repo_type="dataset"):
    """List all files in a HF repo."""
    url = f"https://huggingface.co/api/{repo_type}s/{repo_id}/tree/main"
    resp = requests.get(url, headers=HEADERS)
    if resp.status_code != 200:
        return []
    return [f["rfilename"] for f in resp.json()]


def download_parquet_from_repo(repo_id, path):
    """Download a parquet file directly from HF repo."""
    import pandas as pd
    url = f"https://huggingface.co/datasets/{repo_id}/resolve/main/{path}"
    resp = requests.get(url, headers=HEADERS)
    if resp.status_code != 200:
        raise Exception(f"Download failed: {resp.status_code}")
    df = pd.read_parquet(io.BytesIO(resp.content))
    return df.to_dict('records'), list(df.columns)


def download_jsonl_from_repo(repo_id, path):
    """Download a JSONL file directly from HF repo."""
    url = f"https://huggingface.co/datasets/{repo_id}/resolve/main/{path}"
    resp = requests.get(url, headers=HEADERS, stream=True)
    if resp.status_code != 200:
        raise Exception(f"Download failed: {resp.status_code}")
    rows = []
    for line in resp.iter_lines(decode_unicode=True):
        if line.strip():
            try:
                rows.append(json.loads(line))
            except:
                pass
    return rows


if __name__ == "__main__":
    import pandas as pd
    
    logger.info("=" * 50)
    logger.info("FIX DOWNLOADS V4 - Direct file download")
    logger.info("=" * 50)
    
    results = {}
    
    # 1. XL-Sum Telugu - find parquet files in the repo
    logger.info("\n--- XL-Sum Telugu ---")
    target = DATASETS_DIR / "XLSum_Telugu"
    if (target / "_downloaded.json").exists():
        results["XLSum"] = True
    else:
        try:
            # List files in the repo
            files = list_repo_files("csebuetnlp/xlsum")
            logger.info(f"XLSum files (first 20): {files[:20]}")
            
            # Find Telugu parquet files
            te_files = [f for f in files if 'telugu' in f.lower() and f.endswith('.parquet')]
            if not te_files:
                te_files = [f for f in files if 'telugu' in f.lower()]
            
            if te_files:
                logger.info(f"Found Telugu files: {te_files}")
                all_rows = []
                for tf in te_files:
                    if tf.endswith('.parquet'):
                        rows, cols = download_parquet_from_repo("csebuetnlp/xlsum", tf)
                        all_rows.extend(rows)
                    elif tf.endswith('.jsonl'):
                        rows = download_jsonl_from_repo("csebuetnlp/xlsum", tf)
                        all_rows.extend(rows)
                results["XLSum"] = save_rows(all_rows, "XLSum_Telugu", "XL-Sum Telugu", "CC-BY-NC-SA-4.0")
            else:
                # Maybe it's organized differently - check for data/ directory
                data_files = [f for f in files if f.startswith('data/') or 'train' in f.lower()]
                logger.info(f"Data files: {data_files[:10]}")
                
                # Try to download the first parquet file and filter for Telugu
                pq_files = [f for f in files if f.endswith('.parquet')]
                if pq_files:
                    logger.info(f"Trying to filter from: {pq_files[0]}")
                    rows, cols = download_parquet_from_repo("csebuetnlp/xlsum", pq_files[0])
                    # Filter for Telugu if there's a language column
                    if 'language' in cols:
                        rows = [r for r in rows if r.get('language') == 'telugu']
                    results["XLSum"] = save_rows(rows, "XLSum_Telugu", "XL-Sum Telugu", "CC-BY-NC-SA-4.0") if rows else False
                else:
                    results["XLSum"] = False
        except Exception as e:
            logger.error(f"XLSum failed: {e}")
            results["XLSum"] = False
    
    # 2. IndicQA - find and download Telugu portion
    logger.info("\n--- IndicQA Telugu ---")
    target = DATASETS_DIR / "IndicQA_Telugu"
    if (target / "_downloaded.json").exists():
        results["IndicQA"] = True
    else:
        try:
            files = list_repo_files("ai4bharat/IndicQA")
            logger.info(f"IndicQA files (first 20): {files[:20]}")
            
            te_files = [f for f in files if ('te' in f.lower().split('/') or 'telugu' in f.lower()) and f.endswith('.parquet')]
            if not te_files:
                te_files = [f for f in files if 'indicqa.te' in f.lower() and f.endswith('.parquet')]
            if not te_files:
                te_files = [f for f in files if f.endswith('.parquet')]
            
            logger.info(f"IndicQA parquet files: {te_files[:5]}")
            
            if te_files:
                all_rows = []
                for tf in te_files[:3]:  # Limit to first 3 files
                    rows, cols = download_parquet_from_repo("ai4bharat/IndicQA", tf)
                    # Filter for Telugu if needed
                    if 'language' in cols:
                        rows = [r for r in rows if r.get('language', '') in ['te', 'telugu', 'tel']]
                    all_rows.extend(rows)
                    if len(all_rows) > 3000:
                        break
                
                if all_rows:
                    results["IndicQA"] = save_rows(all_rows, "IndicQA_Telugu", "IndicQA Telugu", "CC-BY-NC-SA-4.0")
                else:
                    results["IndicQA"] = False
            else:
                results["IndicQA"] = False
        except Exception as e:
            logger.error(f"IndicQA failed: {e}")
            results["IndicQA"] = False
    
    # 3. Try Telugu-specific instruction datasets from HF search
    logger.info("\n--- Searching for Telugu instruction datasets ---")
    search_terms = ["telugu instruction", "telugu qa", "telugu summarization"]
    found_datasets = []
    
    for term in search_terms:
        try:
            resp = requests.get(
                f"https://huggingface.co/api/datasets?search={term}&sort=downloads&limit=5",
                headers=HEADERS
            )
            if resp.status_code == 200:
                for ds in resp.json():
                    ds_id = ds.get("id", "")
                    ds_tags = ds.get("tags", [])
                    downloads = ds.get("downloads", 0)
                    logger.info(f"  Found: {ds_id} (downloads: {downloads})")
                    found_datasets.append(ds_id)
        except Exception as e:
            logger.warning(f"Search failed for '{term}': {e}")
    
    # 4. Try specific known working Telugu datasets
    logger.info("\n--- Known Telugu Datasets ---")
    known_datasets = [
        ("Tensoic/Alpaca-Telugu", "Alpaca_Telugu_Direct", "Alpaca Telugu (direct)", "Apache-2.0"),
        ("Telugu-LLM-Labs/telugu_alpaca_yahma_cleaned_filtered_romanized", "Telugu_Alpaca_LLM_Labs", "Telugu Alpaca LLM Labs", "CC-BY-4.0"),
        ("ai4bharat/IN22-Gen", "IN22_Gen_Telugu", "IN22 Gen Telugu", "CC-BY-4.0"),
        ("sarvamai/samvaad-hi-te-prompt-completion", "Samvaad_Telugu", "Samvaad Hindi-Telugu", "CC-BY-4.0"),
    ]
    
    for ds_id, dir_name, name, lic in known_datasets:
        target = DATASETS_DIR / dir_name
        if (target / "_downloaded.json").exists():
            logger.info(f"{name}: Already downloaded")
            results[dir_name] = True
            continue
            
        try:
            files = list_repo_files(ds_id)
            if not files:
                logger.warning(f"{name}: No files found (may not exist)")
                results[dir_name] = False
                continue
            
            logger.info(f"{name} files: {files[:10]}")
            
            pq_files = [f for f in files if f.endswith('.parquet')]
            jsonl_files = [f for f in files if f.endswith('.jsonl')]
            json_files = [f for f in files if f.endswith('.json') and f != 'README.md']
            csv_files = [f for f in files if f.endswith('.csv')]
            
            all_rows = []
            
            if pq_files:
                for pf in pq_files[:5]:
                    try:
                        rows, cols = download_parquet_from_repo(ds_id, pf)
                        all_rows.extend(rows)
                        logger.info(f"  Parquet {pf}: {len(rows)} rows")
                    except Exception as e:
                        logger.warning(f"  Parquet {pf} failed: {e}")
            elif jsonl_files:
                for jf in jsonl_files[:3]:
                    try:
                        rows = download_jsonl_from_repo(ds_id, jf)
                        all_rows.extend(rows)
                        logger.info(f"  JSONL {jf}: {len(rows)} rows")
                    except Exception as e:
                        logger.warning(f"  JSONL {jf} failed: {e}")
            elif json_files:
                for jf in json_files[:3]:
                    try:
                        url = f"https://huggingface.co/datasets/{ds_id}/resolve/main/{jf}"
                        resp = requests.get(url, headers=HEADERS)
                        if resp.status_code == 200:
                            data = resp.json()
                            if isinstance(data, list):
                                all_rows.extend(data)
                            elif isinstance(data, dict):
                                all_rows.append(data)
                            logger.info(f"  JSON {jf}: {len(data) if isinstance(data, list) else 1} rows")
                    except Exception as e:
                        logger.warning(f"  JSON {jf} failed: {e}")
            elif csv_files:
                for cf in csv_files[:3]:
                    try:
                        url = f"https://huggingface.co/datasets/{ds_id}/resolve/main/{cf}"
                        resp = requests.get(url, headers=HEADERS)
                        if resp.status_code == 200:
                            df = pd.read_csv(io.StringIO(resp.text))
                            rows = df.to_dict('records')
                            all_rows.extend(rows)
                            logger.info(f"  CSV {cf}: {len(rows)} rows")
                    except Exception as e:
                        logger.warning(f"  CSV {cf} failed: {e}")
            
            if all_rows:
                # Filter for Telugu if there's a language column
                if all_rows and 'language' in all_rows[0]:
                    te_rows = [r for r in all_rows if r.get('language', '') in ['te', 'telugu', 'tel']]
                    if te_rows:
                        all_rows = te_rows
                
                results[dir_name] = save_rows(all_rows, dir_name, name, lic)
            else:
                results[dir_name] = False
                
        except Exception as e:
            logger.error(f"{name} failed: {e}")
            results[dir_name] = False
    
    # Print results
    logger.info("\n" + "=" * 50)
    logger.info("V4 RESULTS")
    logger.info("=" * 50)
    for name, success in results.items():
        logger.info(f"  {name}: {'SUCCESS' if success else 'FAILED'}")
    
    # Final inventory
    logger.info("\n" + "=" * 50)
    logger.info("COMPLETE DATA INVENTORY")
    logger.info("=" * 50)
    total_rows = 0
    telugu_rows = 0
    english_rows = 0
    for d in sorted(DATASETS_DIR.iterdir()):
        if d.is_dir():
            marker = d / "_downloaded.json"
            if marker.exists():
                with open(marker, 'r', encoding='utf-8') as f:
                    meta = json.loads(f.read())
                rows = meta.get('num_rows', 0)
                total_rows += rows
                # Check if it's Telugu or English
                if 'translation' in d.name.lower() or 'alpaca' in d.name.lower() or 'dolly' in d.name.lower():
                    english_rows += rows
                else:
                    telugu_rows += rows
                logger.info(f"  [OK] {d.name}: {rows:,} rows ({meta.get('license', '?')})")
    
    logger.info(f"\n  TOTAL: {total_rows:,} rows")
    logger.info(f"  Telugu-native: ~{telugu_rows:,} rows")
    logger.info(f"  English (need translation): ~{english_rows:,} rows")
