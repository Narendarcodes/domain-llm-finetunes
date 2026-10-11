"""Test Adaption API access and enumerate capabilities (read-only)."""
import sys
import os
import json
import urllib.request
import urllib.error

sys.stdout.reconfigure(encoding="utf-8")


def load_env_key(var_name):
    """Parse .env manually (avoids needing python-dotenv)."""
    env_path = os.path.join(os.path.dirname(__file__), "..", ".env")
    with open(env_path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line.startswith(var_name + "="):
                val = line.split("=", 1)[1].strip()
                return val.strip('"').strip("'")
    return None


def api_get(path, key):
    req = urllib.request.Request(
        "https://api.prod.adaptionlabs.ai/api/v1" + path,
        headers={"Authorization": f"Bearer {key}"},
    )
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            return r.status, json.loads(r.read())
    except urllib.error.HTTPError as e:
        try:
            body = json.loads(e.read())
        except Exception:
            body = e.read()[:300].decode("utf-8", "replace")
        return e.code, body
    except Exception as e:
        return None, str(e)


def main():
    key = load_env_key("ADAPTION_API_KEY")
    print("KEY present:", bool(key), "prefix:", key[:12] if key else "")

    # 1. List datasets (proves auth + dataset abilities)
    status, data = api_get("/datasets?limit=20", key)
    print(f"\n[GET /datasets] status={status}")
    if isinstance(data, dict) and "datasets" in data:
        for d in data["datasets"]:
            print(
                "  -",
                d.get("dataset_id"),
                "|",
                str(d.get("name"))[:45],
                "|",
                d.get("status"),
                "| rows:",
                d.get("row_count"),
                "| run:",
                d.get("run_id"),
            )
    else:
        print("  response:", str(data)[:300])

    # 2. Try to discover finetune/training endpoints (HEAD-like probes)
    print("\n[probing training endpoints]")
    for probe in [
        "/finetunes",
        "/finetune",
        "/training",
        "/finetunes?limit=5",
        "/models",
        "/jobs",
        "/experiments",
    ]:
        status, body = api_get(probe, key)
        hint = ""
        if isinstance(body, dict):
            hint = "keys=" + ",".join(list(body.keys())[:6])
        print(f"  {probe:30s} -> {status}  {hint}")


if __name__ == "__main__":
    main()
