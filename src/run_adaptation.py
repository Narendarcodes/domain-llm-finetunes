"""
Start / estimate an adaptation run on an existing Adaption dataset.

Usage:
  python src/run_adaptation.py --dataset af8a52bb-e03c-46c2-b9c5-962557efc7ce --estimate
  python src/run_adaptation.py --dataset af8a52bb-e03c-46c2-b9c5-962557efc7ce --run
  python src/run_adaptation.py --dataset <id> --poll            # poll run completion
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


def api(method, path, key, body=None, timeout=300):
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


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--dataset", required=True)
    parser.add_argument("--estimate", action="store_true")
    parser.add_argument("--run", action="store_true")
    parser.add_argument("--poll", action="store_true")
    parser.add_argument("--max_rows", type=int, default=3000)
    args = parser.parse_args()

    key = load_env_key("ADAPTION_API_KEY")
    did = args.dataset

    if args.poll:
        for _ in range(180):
            status, resp = api("GET", f"/datasets/{did}", key)
            if isinstance(resp, dict):
                st = resp.get("status")
                ev = resp.get("evaluation_summary") or {}
                print(f"  status={st} rows={resp.get('row_count')} eval={json.dumps(ev)[:200]}")
                if st in ("succeeded", "failed", "ready"):
                    break
            time.sleep(15)
        return

    # status first
    status, resp = api("GET", f"/datasets/{did}", key)
    print(f"[get] status={status}")
    if isinstance(resp, dict):
        print(
            f"  name={resp.get('name')} status={resp.get('status')} rows={resp.get('row_count')}"
        )
        print("  column_mapping:", json.dumps(resp.get("configured_column_mapping")))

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
        "job_specification": {"max_rows": args.max_rows},
        "training_type": "instruction_dataset",
        "estimate": True,
    }

    status, resp = api("POST", f"/datasets/{did}/run", key, run_body)
    print(f"\n[estimate] status={status}")
    print("  ", json.dumps(resp)[:800])

    if not args.run:
        print("\nEstimate only. Run with --run to start.")
        return

    run_body["estimate"] = False
    status, resp = api("POST", f"/datasets/{did}/run", key, run_body)
    print(f"\n[run] status={status}")
    print("  ", json.dumps(resp)[:800])


if __name__ == "__main__":
    main()
