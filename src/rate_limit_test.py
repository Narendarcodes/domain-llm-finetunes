import json, random, requests, time, sys, os
from concurrent.futures import ThreadPoolExecutor, as_completed

API_URL = "https://opencode.ai/zen/v1/chat/completions"
MODEL = "deepseek-v4-flash-free"
# Load API key from environment (never hardcode secrets)
KEY = os.environ.get("ZEN_API_KEY", "")

# Load a few rows
with open("data/finance/finance_curated.jsonl", "r", encoding="utf-8") as f:
    rows = [json.loads(line) for line in f if line.strip()][:50]

def send_request(_):
    t0 = time.time()
    try:
        r = requests.post(API_URL, headers={"Authorization": f"Bearer {KEY}"}, json={
            "model": MODEL,
            "messages": [{"role": "user", "content": "Say 'ok'"}],
            "max_tokens": 10
        }, timeout=30)
        elapsed = time.time() - t0
        code = r.status_code
        if code == 200:
            return ("OK", elapsed)
        elif code == 429:
            retry = r.headers.get("retry-after", "?")
            return ("429", elapsed, retry)
        else:
            return (f"HTTP{code}", elapsed, r.text[:100])
    except Exception as e:
        return ("ERR", time.time() - t0, str(e)[:100])

def burst_test(label, workers, count):
    print(f"\n=== {label}: {workers} workers, {count} reqs ===")
    results = {"OK": 0, "429": 0, "other": 0}
    ok_times = []
    with ThreadPoolExecutor(max_workers=workers) as ex:
        futures = [ex.submit(send_request, i) for i in range(count)]
        for i, f in enumerate(as_completed(futures)):
            r = f.result()
            if r[0] == "OK":
                results["OK"] += 1
                ok_times.append(r[1])
            elif r[0] == "429":
                results["429"] += 1
            else:
                results["other"] += 1
                print(f"  [{i}] {r}")
    avg = sum(ok_times)/len(ok_times) if ok_times else 0
    print(f"  OK={results['OK']} 429={results['429']} other={results['other']} avg_time={avg:.3f}s")
    return results

# Probe increasing concurrency
for w in [1, 3, 5, 10, 15, 20, 30, 50, 80, 100, 150, 200]:
    r = burst_test(f"{w}w", w, w * 2)
    if r["429"] > r["OK"]:
        print(f"\n>>> HITTING LIMIT around {w} concurrent workers <<<")
        break
    time.sleep(1)
