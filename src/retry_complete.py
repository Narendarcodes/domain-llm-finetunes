"""
Retry the /datasets/upload/complete call for a previously-uploaded S3 key.
If complete keeps 504ing, poll the dataset list for the name (async processing).

Usage:
  python src/retry_complete.py --s3_key datasets/<uuid>.jsonl --name personal_finance_part2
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


def api(method, path, key, body=None, timeout=600):
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(
        BASE + path,
        data=data,
        headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"},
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
            return e.code, raw[:300].decode("utf-8", "replace")
    except Exception as e:
        return None, str(e)


def find_dataset(key, name):
    status, data = api("GET", f"/datasets?limit=100&q={name}", key)
    if isinstance(data, dict):
        for d in data.get("datasets", []):
            if d.get("name") == name:
                return d
    return None


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--s3_key", required=True)
    parser.add_argument("--name", required=True)
    parser.add_argument("--size", type=int, default=2567724)
    parser.add_argument("--attempts", type=int, default=5)
    args = parser.parse_args()

    key = load_env_key("ADAPTION_API_KEY")

    for attempt in range(args.attempts):
        print(f"\n--- attempt {attempt+1}/{args.attempts} ---")
        status, resp = api(
            "POST",
            "/datasets/upload/complete",
            key,
            {
                "file_format": "jsonl",
                "file_size_bytes": args.size,
                "name": args.name,
                "s3_key": args.s3_key,
            },
        )
        print(f"[complete] status={status} resp={json.dumps(resp)[:300]}")
        if status in (200, 201):
            print("COMPLETE OK!")
            return
        # give background processing a chance, then check list
        time.sleep(20)
        d = find_dataset(key, args.name)
        if d:
            print("Dataset appeared in list:", json.dumps(d)[:300])
            return
        print("  (not in list yet)")

    print("\nExhausted retries. Check the Adaption dashboard UI for the dataset.")


if __name__ == "__main__":
    main()
