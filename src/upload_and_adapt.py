"""
Upload the Personal Finance Part 2 dataset to Adaption and (optionally) run adaptation.
Steps:
  1. POST /datasets/upload/initiate        -> presigned S3 upload URL
  2. PUT the JSONL to S3
  3. POST /datasets/upload/complete        -> dataset_id
  4. Poll GET /datasets/{id}/status        -> wait for 'ready'
  5. POST /datasets/{id}/run (estimate=true) -> credit quote
  6. (if --run) POST /datasets/{id}/run    -> start adaptation

Usage:
  python src/upload_and_adapt.py --file data/finance/personal_finance_part2.jsonl --estimate
  python src/upload_and_adapt.py --file data/finance/personal_finance_part2.jsonl --run
"""
import sys
import os
import json
import time
import argparse
import urllib.request
import urllib.error

sys.stdout.reconfigure(encoding="utf-8")

BASE = "https://api.prod.adaptionlabs.ai/api/v1"


def load_env_key(var_name):
    env_path = os.path.join(os.path.dirname(__file__), "..", ".env")
    with open(env_path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line.startswith(var_name + "="):
                return line.split("=", 1)[1].strip().strip('"').strip("'")
    return None


def api(method, path, key, body=None, timeout=60):
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(
        BASE + path,
        data=data,
        headers={
            "Authorization": f"Bearer {key}",
            "Content-Type": "application/json",
        },
        method=method,
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            raw = r.read()
            return r.status, json.loads(raw) if raw else {}
    except urllib.error.HTTPError as e:
        raw = e.read()
        try:
            return e.code, json.loads(raw)
        except Exception:
            return e.code, raw[:500].decode("utf-8", "replace")
    except Exception as e:
        return None, str(e)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--file", required=True, help="path to JSONL file")
    parser.add_argument("--name", default="personal_finance_part2", help="dataset name")
    parser.add_argument("--estimate", action="store_true", help="only quote credits")
    parser.add_argument("--run", action="store_true", help="start adaptation run")
    args = parser.parse_args()

    key = load_env_key("ADAPTION_API_KEY")
    print("KEY present:", bool(key))

    file_path = args.file
    file_size = os.path.getsize(file_path)
    print(f"File: {file_path} ({file_size:,} bytes)")

    # 1. Initiate upload
    status, resp = api(
        "POST",
        "/datasets/upload/initiate",
        key,
        {"file_format": "jsonl", "name": args.name},
    )
    print(f"[initiate] status={status}")
    print("  response:", json.dumps(resp)[:800])
    if status not in (200, 201):
        return
    upload_url = resp.get("upload_url") or resp.get("url")
    # s3_key: prefer explicit field, else derive from URL path after host
    s3_key = resp.get("s3_key") or resp.get("key")
    if not s3_key and upload_url:
        from urllib.parse import urlparse
        parsed = urlparse(upload_url)
        s3_key = parsed.path.lstrip("/")
    dataset_id = resp.get("dataset_id")
    print(f"  s3_key: {s3_key}")
    print(f"  dataset_id(from initiate): {dataset_id}")

    # 2. PUT file to S3
    with open(file_path, "rb") as f:
        data = f.read()
    req = urllib.request.Request(upload_url, data=data, method="PUT")
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            print(f"[s3 put] status={r.status}")
    except urllib.error.HTTPError as e:
        print(f"[s3 put] FAILED status={e.code} body={e.read()[:300]}")
        return
    except Exception as e:
        print(f"[s3 put] FAILED {e}")
        return

    # 3. Complete upload (long timeout - processing can be slow)
    status, resp = api(
        "POST",
        "/datasets/upload/complete",
        key,
        {
            "file_format": "jsonl",
            "file_size_bytes": file_size,
            "name": args.name,
            "s3_key": s3_key,
        },
        timeout=300,
    )
    print(f"[complete] status={status}")
    if status not in (200, 201):
        print("  response:", json.dumps(resp)[:500])
        return
    dataset_id = resp.get("dataset_id")
    print(f"  dataset_id: {dataset_id}")

    # 4. Poll status until ready
    for attempt in range(120):
        status, resp = api("GET", f"/datasets/{dataset_id}/status", key)
        if isinstance(resp, dict) and resp.get("status") in ("ready", "succeeded", "pending", "running"):
            st = resp.get("status")
            rows = resp.get("row_count")
            print(f"  [poll {attempt}] status={st} rows={rows}")
            if st == "ready" or (rows is not None and rows > 0):
                break
        time.sleep(5)

    # 5. Estimate
    run_body = {
        "column_mapping": {"prompt": "instruction", "completion": "output"},
        "recipe_specification": {
            "recipes": {
                "deduplication": True,
                "prompt_rephrase": True,
                "reasoning_traces": True,
            },
            "version": "v1",
        },
        "job_specification": {"max_rows": 3000},
        "training_type": "instruction_dataset",
        "estimate": True,
    }
    status, resp = api("POST", f"/datasets/{dataset_id}/run", key, run_body)
    print(f"[estimate] status={status}")
    print("  estimate:", json.dumps(resp)[:600])
    if not args.run:
        print("\nEstimate only. Run with --run to start adaptation.")
        return

    # 6. Start run
    run_body["estimate"] = False
    status, resp = api("POST", f"/datasets/{dataset_id}/run", key, run_body)
    print(f"[run] status={status}")
    print("  run:", json.dumps(resp)[:600])


if __name__ == "__main__":
    main()
