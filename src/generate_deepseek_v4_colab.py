# ============================================================
# 🚀 ADAPTION HACKATHON — DeepSeek V4 Flash Dataset Generator
# ============================================================
# Run this in Google Colab.
# Model: deepseek-v4-flash-free via ZenAPI (opencode.ai)
# Workers: 80 parallel (with automatic rate-limit backing off and verbose prints)
# Output: legal_deepseek_v4.jsonl + marketing_deepseek_v4.jsonl
#
# FIXES FROM PREVIOUS FAILED RUNS:
# [FIX 1] Stale API key - updated to latest working key
# [FIX 2] max_tokens was 16384 → caused timeouts. Now 3000 max.
# [FIX 3] JSON parse failures: model returned content="", had to fall back
#          to reasoning_content field. Added proper fallback handling.
# [FIX 4] Markdown fence stripping was incomplete (only checked prefix).
#          Now strips all fence variants fully.
# [FIX 5] Worker count NOT scaling back up after rate limit eases.
#          Now recovers workers every 30 successful rows.
# [FIX 6] submit_tasks() used nonlocal saved inside nested def — buggy in
#          Python closures. Now uses a mutable list [saved] to avoid closure bug.
# [FIX 7] Exception inside thread swallowed silently. Added explicit logging.
# [FIX 8] No timeout on requests.post → hung threads. Now timeout=120s.
# [FIX 9] Output file written with encoding issues on Windows. Colab is fine
#          but added explicit utf-8 + ensure_ascii=False everywhere.
# [FIX 10] No quality gate on generated rows: short/empty outputs slipped in.
#           Now enforces: clean_completion >= 80 words, reasoning_trace >= 100 words.
# ============================================================

# --- Cell 1: Install dependencies ---
# !pip install -q tqdm requests

import os, json, random, math, time, requests
import concurrent.futures
from tqdm.auto import tqdm

# --- API Key: reads from Colab Secrets panel first, falls back to env var ---
try:
    from google.colab import userdata
    ZEN_API_KEY = userdata.get('zenapikey')  # Key name in Colab Secrets panel
    print(f"✅ API key loaded from Colab Secrets")
except Exception:
    # Fallback: read from ZEN_API_KEY environment variable
    ZEN_API_KEY = os.environ.get("ZEN_API_KEY", "")
    print(f"⚠️  Using ZEN_API_KEY env var (add 'zenapikey' to Colab Secrets to avoid this)")

if not ZEN_API_KEY:
    raise ValueError("❌ ZEN_API_KEY is empty! Add 'zenapikey' to Colab Secrets panel.")

API_URL  = "https://opencode.ai/zen/v1/chat/completions"
MODEL    = "deepseek-v4-flash-free"
HEADERS  = {"Authorization": f"Bearer {ZEN_API_KEY}", "Content-Type": "application/json"}

# --- Config ---
MAX_WORKERS      = 80      # ZenAPI supports high concurrency; auto-backs off on rate limits
LEGAL_TARGET     = 800     # rows to generate for legal
MARKETING_TARGET = 800     # rows to generate for marketing
LEGAL_OUT        = "legal_deepseek_v4.jsonl"
MARKETING_OUT    = "marketing_deepseek_v4.jsonl"


# ============================================================
#   3. Train with: Rank=16, Alpha=32, Epochs=1, all-linear, LR=0.00005
# ============================================================
def call_api(system_msg: str, user_msg: str, max_tokens: int = 8192):
    """
    Returns: dict (parsed JSON) | "RATE_LIMIT" | None (failed/bad parse)
    """
    import threading
    tname = threading.current_thread().name

    payload = {
        "model": MODEL,
        "messages": [
            {"role": "system", "content": system_msg},
            {"role": "user",   "content": user_msg},
        ],
        "temperature": 0.7,
        "max_tokens": max_tokens,  # 8192 default — long rich reasoning
        "top_p": 0.95,
    }

    # Only 3 attempts (2 retries) to prevent long silent hangs if API is unresponsive
    for attempt in range(3):
        try:
            print(f"\n[{tname}] Attempt {attempt+1}/3: Sending request to ZenAPI...", flush=True)
            resp = requests.post(API_URL, headers=HEADERS, json=payload, timeout=60)  # 60s timeout

            # Detect rate limit from status OR body
            if resp.status_code == 429 or "FreeUsageLimitError" in resp.text or "rate_limit" in resp.text.lower():
                wait = int(resp.headers.get("retry-after", 5 * (attempt + 1)))
                if wait > 60:
                    raise ValueError(f"Daily quota/rate limit reached! (Requested sleep: {wait}s). Please switch your API key.")
                print(f"\n[{tname}] RATE_LIMIT HIT (status={resp.status_code}). Sleep {wait}s...", flush=True)
                time.sleep(wait)
                return "RATE_LIMIT"

            if resp.status_code != 200:
                print(f"\n[{tname}] API STATUS {resp.status_code} on attempt {attempt+1}. Body: {resp.text[:100]}", flush=True)
                return None

            msg = resp.json()["choices"][0]["message"]

            # Fallback to reasoning_content if content is empty
            content = msg.get("content", "") or msg.get("reasoning_content", "")
            if not content:
                print(f"\n[{tname}] Warning: API returned empty content and reasoning_content", flush=True)
                return None
            content = content.strip()

            # Full fence stripping
            for fence in ("```json\n", "```json", "```\n", "```"):
                if content.startswith(fence):
                    content = content[len(fence):]
                    break
            if content.endswith("```"):
                content = content[:-3]
            content = content.strip()

            parsed = json.loads(content)
            print(f"[{tname}] Successful API response received and parsed.", flush=True)
            return parsed

        except json.JSONDecodeError as e:
            print(f"\n[{tname}] JSON parsing failed: {type(e).__name__}: {str(e)[:80]}. Raw content snippet: {content[:200]}", flush=True)
            return None
        except (requests.exceptions.Timeout, requests.exceptions.ReadTimeout, requests.exceptions.ConnectionError) as e:
            print(f"\n[{tname}] API Timeout/Conn Error (attempt {attempt+1}/3): {type(e).__name__}: {str(e)[:80]}", flush=True)
            time.sleep(5 * (attempt + 1))
            continue
        except Exception as e:
            print(f"\n[{tname}] API exception (attempt {attempt+1}/3): {type(e).__name__}: {str(e)[:80]}", flush=True)
            time.sleep(2)

    return None


# ============================================================
# PARALLEL RUNNER — Fixes for closure + worker recovery
# ============================================================
def run_parallel_generator(generate_fn, target: int, output_file: str, label: str):
    """
    FIX 6: Uses mutable list [saved_count] instead of nonlocal to avoid
            Python closure bug with submit_tasks() inside the while loop.
    FIX 5: Workers recover back toward MAX_WORKERS every 30 successful rows.
    """
    # Count existing rows for resume
    saved_count = [0]
    if os.path.exists(output_file):
        with open(output_file, "r", encoding="utf-8") as f:
            saved_count[0] = sum(1 for line in f if line.strip())

    print(f"\n{'='*65}", flush=True)
    print(f"  {label} GENERATOR — Target: {target} | Resuming from: {saved_count[0]}", flush=True)
    print(f"{'='*65}", flush=True)

    if saved_count[0] >= target:
        print(f"  Already complete ({saved_count[0]} rows)!", flush=True)
        return

    workers = [MAX_WORKERS]  # FIX 6: mutable container
    last_recovery = [saved_count[0]]  # track when we last recovered workers

    pbar = tqdm(total=target, initial=saved_count[0], desc=label)

    with open(output_file, "a", encoding="utf-8") as out_f:
        with concurrent.futures.ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:
            active = set()

            def submit_tasks():
                # FIX 6: reads from mutable list, not closure variable
                while len(active) < workers[0] and (saved_count[0] + len(active)) < target:
                    active.add(executor.submit(generate_fn))

            submit_tasks()

            while active:
                done, _ = concurrent.futures.wait(active, return_when=concurrent.futures.FIRST_COMPLETED)
                # Remove completed from active set
                active -= done

                for future in done:
                    try:
                        result = future.result()
                    except Exception as e:
                        # FIX 7: don't swallow thread exceptions
                        print(f"[THREAD ERROR] {type(e).__name__}: {str(e)[:80]}", flush=True)
                        result = None
                    
                    if result is None:
                        # Print indicator
                        print(".", end="", flush=True)
                        result = None

                    elif result == "RATE_LIMIT":
                        # Back off workers on rate limit
                        workers[0] = max(10, workers[0] - 10)
                        print(f"\n[RUNNER] Rate limit detected. Active workers reduced to {workers[0]}", flush=True)

                    elif result is not None and saved_count[0] < target:
                        # FIX 9: ensure_ascii=False + utf-8
                        out_f.write(json.dumps(result, ensure_ascii=False) + "\n")
                        out_f.flush()
                        saved_count[0] += 1
                        pbar.update(1)
                        print(f"\n[RUNNER] Success! Saved row {saved_count[0]} of {target}", flush=True)

                        # FIX 5: gradually recover workers after rate limit eases
                        if saved_count[0] - last_recovery[0] >= 30 and workers[0] < MAX_WORKERS:
                            workers[0] = min(MAX_WORKERS, workers[0] + 10)
                            last_recovery[0] = saved_count[0]
                            print(f"\n[RUNNER RECOVER] Workers restored back up to {workers[0]}", flush=True)

                submit_tasks()

    pbar.close()
    print(f"\n  ✅ {label} done: {saved_count[0]} rows → {output_file}")


# ============================================================
# SECTION 1 — LEGAL DATASET
# ============================================================

CLAUSE_TYPES = [
    ("Indemnification",                 "one party indemnifies the other for losses arising from specific events"),
    ("Limitation of Liability",         "caps the maximum damages claimable by either party"),
    ("Governing Law & Jurisdiction",    "specifies which state/country law governs the contract"),
    ("IP Assignment",                   "transfers ownership of intellectual property created during the engagement"),
    ("Non-Compete / Non-Solicitation",  "restricts competition and employee poaching for a set period"),
    ("Termination for Convenience",     "allows termination without cause with notice period"),
    ("Force Majeure",                   "excuses performance due to events outside a party's control"),
    ("Confidentiality / NDA",           "prohibits disclosure of proprietary information to third parties"),
    ("Payment Terms",                   "specifies invoicing schedule, due dates, and late payment penalties"),
    ("Warranty & Representations",      "asserts facts about quality or fitness of a product or service"),
    ("Audit Rights",                    "grants one party the right to inspect the other's books and records"),
    ("Change of Control",               "triggers rights or obligations if a party is acquired or merged"),
    ("Data Processing / GDPR",          "governs how personal data is collected, stored, and processed"),
    ("SLA / Service Levels",            "defines performance thresholds and remedies for breach of service levels"),
    ("Exclusivity",                     "prevents parties from working with competitors for a defined period"),
    ("Auto-Renewal",                    "contract auto-renews unless cancelled within a specified notice window"),
    ("Assignment",                      "governs whether contract rights can be transferred to a third party"),
    ("Dispute Resolution / Arbitration","requires disputes be resolved via arbitration rather than litigation"),
]

INDUSTRIES_L = ["SaaS","Healthcare IT","Financial Services","Manufacturing",
                 "Retail & E-commerce","Government Contracting","Media & Entertainment","Biotech"]
CONTRACT_L   = ["Master Service Agreement","Software License Agreement","Employment Contract",
                 "Vendor Agreement","Consulting Agreement","NDA","Distribution Agreement",
                 "Asset Purchase Agreement","Franchise Agreement","Joint Venture Agreement"]
RISK_L       = ["LOW","MEDIUM","HIGH","CRITICAL"]

LEGAL_SYSTEM = (
    'You are a world-class Senior Corporate Counsel. '
    'Output MUST be a raw JSON object with exactly 3 keys — no extra keys, no markdown:\n'
    '{\n'
    '  "prompt": "<the legal scenario verbatim>",\n'
    '  "reasoning_trace": "<deep multi-step legal analysis, 300-600 words, numbered steps>",\n'
    '  "clean_completion": "<final professional opinion 200-400 words, as advice to client, '
    'NO <think> tags, clean prose>"\n'
    '}'
)

LEGAL_VARIANTS = [
    # Variant A: Risk analysis + redline rewrite
    lambda ct, cd, ind, con, risk: (
        f"You are Senior Corporate Counsel reviewing a {con} for a {ind} company.\n\n"
        f"Risk level flagged: {risk}\n\n"
        f"The {ct} clause reads as follows (summarized):\n"
        f"'{cd.capitalize()}.'\n\n"
        f"Provide:\n"
        f"1. Analysis of all legal risks and ambiguities\n"
        f"2. Which party is disadvantaged and why\n"
        f"3. Confirmed risk level with justification\n"
        f"4. Redlined rewrite mitigating the risks"
    ),
    # Variant B: Negotiation strategy
    lambda ct, cd, ind, con, risk: (
        f"As outside counsel for a {ind} startup negotiating a {con} against a large enterprise:\n\n"
        f"The enterprise proposed a one-sided {ct} clause ({cd}). Risk: {risk}.\n\n"
        f"Develop a counter-proposal strategy covering:\n"
        f"1. Specific problematic language and why it's unacceptable\n"
        f"2. Market-standard alternative with mutual obligations\n"
        f"3. Fallback positions if enterprise resists\n"
        f"4. Risk profile if client signs as-is"
    ),
    # Variant C: Breach scenario
    lambda ct, cd, ind, con, risk: (
        f"A {ind} company believes their counterparty breached the {ct} clause in their {con}.\n\n"
        f"Facts: The counterparty took actions that appear to violate {cd}. Risk was rated {risk}.\n\n"
        f"Analyze:\n"
        f"1. Whether a breach occurred under the clause language\n"
        f"2. Available damages and remedies\n"
        f"3. Immediate procedural steps the client should take\n"
        f"4. Likelihood of success and settlement recommendation"
    ),
]

def make_legal_prompt():
    ct, cd = random.choice(CLAUSE_TYPES)
    ind    = random.choice(INDUSTRIES_L)
    con    = random.choice(CONTRACT_L)
    risk   = random.choice(RISK_L)
    return random.choice(LEGAL_VARIANTS)(ct, cd, ind, con, risk)

def generate_legal_row():
    import threading
    tname = threading.current_thread().name

    prompt   = make_legal_prompt()
    user_msg = f"Generate a high-quality legal training example for this scenario:\n\n{prompt}\n\nReturn raw JSON: prompt, reasoning_trace, clean_completion"
    result   = call_api(LEGAL_SYSTEM, user_msg)
    if result == "RATE_LIMIT":
        return "RATE_LIMIT"
    if not result:
        print(f"[{tname}] Skipping row: API call returned None", flush=True)
        return None

    # Quality check validation
    c_len = len(result.get("clean_completion", "").split()) if isinstance(result.get("clean_completion"), str) else 0
    r_len = len(result.get("reasoning_trace", "").split()) if isinstance(result.get("reasoning_trace"), str) else 0
    has_think = "<think>" in result.get("clean_completion", "") if isinstance(result.get("clean_completion"), str) else False

    if c_len < 80 or r_len < 100 or has_think:
        print(f"[{tname}] REJECTED by quality gate (completion words: {c_len}/80, reasoning words: {r_len}/100, has <think>: {has_think})", flush=True)
        return None
    return result


# ============================================================
# SECTION 2 — MARKETING DATASET
# ============================================================

CHANNELS_M = ["Google Ads","Meta Ads","TikTok","LinkedIn Ads","YouTube Ads","Email Marketing",
               "Instagram","Twitter/X Ads","Organic Search","Affiliate Marketing","Display Ads",
               "Podcast Ads","Pinterest","SMS Marketing","Reddit Ads","Influencer Marketing"]
PRODUCTS_M = ["SaaS Platform Pro","Mobile App Premium","E-commerce Starter Kit","Enterprise Dashboard",
               "AI Chat Assistant","CRM Integration Tool","Marketing Automation Hub","Meal Kit Subscription",
               "Online Course Bundle","FinTech App","Analytics Suite","Smart Home Device"]
CAMPAIGNS_M= ["Summer Blitz","New Year Push","Back to School","Holiday Promo","Spring Launch",
               "Product Launch Alpha","Win-Back Drive","Brand Awareness Q3","Free Trial Funnel",
               "VIP Access Campaign","Retention Boost","Flash Friday"]

def _m(v):
    return f"${v:,.2f}" if v < 1_000_000 else f"${v:,.0f}"
def _n(v): return f"{int(v):,}"
def _p(v): return f"{v:.2f}%"

def make_marketing_scenario():
    t = random.choice(["campaign", "abtest", "attribution", "funnel"])

    if t == "campaign":
        ch = random.choice(CHANNELS_M); camp = random.choice(CAMPAIGNS_M); prod = random.choice(PRODUCTS_M)
        imp = random.randint(10_000, 500_000); ctr = random.uniform(0.5, 7.0)
        clicks = max(1, int(imp * ctr / 100)); cvr = random.uniform(0.8, 12.0)
        convs  = max(1, int(clicks * cvr / 100)); spend = round(random.uniform(300, 20_000), 2)
        aov    = round(random.uniform(20, 400), 2); rev = round(convs * aov, 2)
        gt = {
            "CTR":    round(clicks/imp*100, 2),
            "CPC":    round(spend/clicks, 2),
            "CVR":    round(convs/clicks*100, 2),
            "CPA":    round(spend/convs, 2),
            "ROAS":   round(rev/spend, 2),
            "ROI_pct":round((rev-spend)/spend*100, 2),
            "Profit": round(rev-spend, 2),
        }
        prompt = (
            f"Analyze the following campaign performance data and provide a complete KPI assessment "
            f"with strategic recommendations.\n\n"
            f"Campaign: {camp}\nProduct: {prod}\nChannel: {ch}\nPeriod: 30 days\n\n"
            f"Metrics:\n- Impressions: {_n(imp)}\n- Clicks: {_n(clicks)}\n"
            f"- Conversions: {_n(convs)}\n- Total Spend: {_m(spend)}\n- Revenue: {_m(rev)}"
        )

    elif t == "abtest":
        elem   = random.choice(["headline","CTA color","landing page layout","email subject line","hero image"])
        camp   = random.choice(CAMPAIGNS_M)
        va, vb = random.randint(500,30_000), random.randint(500,30_000)
        ca     = max(1, int(va * random.uniform(1.0, 12.0) / 100))
        cb     = max(1, int(vb * random.uniform(0.5, 14.0) / 100))
        pa, pb = ca/va, cb/vb
        pp     = (ca+cb)/(va+vb)
        se     = math.sqrt(pp*(1-pp)*(1/va+1/vb)) if 0<pp<1 else 1e-6
        z      = round(abs(pb-pa)/se, 2)
        gt = {
            "CVR_A": round(pa*100, 2), "CVR_B": round(pb*100, 2),
            "lift_pct": round((pb-pa)/pa*100, 2) if pa>0 else 0,
            "z_score": z, "significant": z > 1.96,
            "p_pooled": round(pp, 4), "se": round(se, 6),
        }
        prompt = (
            f"Evaluate the A/B test results below and determine statistical significance.\n\n"
            f"Campaign: {camp}\nTest Element: {elem}\n\n"
            f"Variant A: {_n(va)} visitors, {_n(ca)} conversions\n"
            f"Variant B: {_n(vb)} visitors, {_n(cb)} conversions"
        )

    elif t == "attribution":
        n   = random.randint(3, 5); chs = random.sample(CHANNELS_M, n); prod = random.choice(PRODUCTS_M)
        cds = []
        for c in chs:
            sp = round(random.uniform(500,15_000),2); roas = round(random.uniform(0.8,7.0),2)
            rev= round(sp*roas,2); convs=max(1,int(rev/random.uniform(20,150))); cpa=round(sp/convs,2)
            cds.append({"channel":c,"spend":sp,"revenue":rev,"conversions":convs,"roas":roas,"cpa":cpa})
        ts  = round(sum(c["spend"] for c in cds),2)
        tr  = round(sum(c["revenue"] for c in cds),2)
        tc  = sum(c["conversions"] for c in cds)
        gt  = {"channels":cds,"blended_ROAS":round(tr/ts,2),"blended_CPA":round(ts/tc,2),"total_spend":ts,"total_revenue":tr}
        tbl = "\n".join(f"  {c['channel']}: Spend {_m(c['spend'])}, Revenue {_m(c['revenue'])}, Conversions {_n(c['conversions'])}" for c in cds)
        prompt = (
            f"Analyze multi-channel marketing performance. Calculate ROAS and CPA per channel, "
            f"rank by efficiency, and recommend budget reallocation.\n\n"
            f"Product: {prod}\nPeriod: Last 30 days\n\nChannel Performance:\n{tbl}"
        )

    else:  # funnel
        camp   = random.choice(CAMPAIGNS_M); ch = random.choice(CHANNELS_M)
        stages = ["Ad Impression","Ad Click","Landing Page View","Form Start","Form Submit","Purchase"]
        vals   = [random.randint(20_000,300_000)]
        for _  in range(5): vals.append(max(1, int(vals[-1]*(1-random.uniform(0.15,0.65)))))
        drops  = [round(100 - vals[j]/vals[j-1]*100, 2) for j in range(1,6)]
        bi     = drops.index(max(drops))
        gt     = {
            "drop_offs": drops, "overall_cvr": round(vals[-1]/vals[0]*100, 4),
            "bottleneck": f"{stages[bi]} → {stages[bi+1]}", "bottleneck_drop_pct": drops[bi]
        }
        funnel_str = "\n".join(f"  {stages[j]}: {_n(vals[j])}" for j in range(6))
        prompt = (
            f"Analyze the marketing funnel below. Calculate step-by-step drop-off rates, "
            f"identify the biggest bottleneck, and recommend optimizations.\n\n"
            f"Campaign: {camp}\nChannel: {ch}\n\nFunnel:\n{funnel_str}"
        )

    return {"prompt": prompt, "ground_truth": gt}


MARKETING_SYSTEM = (
    'You are a world-class Marketing Analytics Director. '
    'Output MUST be a raw JSON object with exactly 3 keys — no extra keys, no markdown:\n'
    '{\n'
    '  "prompt": "<copy full prompt verbatim>",\n'
    '  "reasoning_trace": "<step-by-step math showing every calculation with exact numbers, 250-500 words>",\n'
    '  "clean_completion": "<professional final analysis with all KPI values and strategic recommendations, '
    '200-400 words. NO <think> tags. All numbers must match reasoning_trace exactly.>"\n'
    '}'
)

def generate_marketing_row():
    import threading
    tname = threading.current_thread().name

    scenario = make_marketing_scenario()
    user_msg = (
        f"Generate a high-quality marketing analytics training example.\n\n"
        f"PROMPT (copy verbatim as 'prompt' key):\n{scenario['prompt']}\n\n"
        f"GROUND TRUTH NUMBERS (use EXACTLY these — do not invent different values):\n"
        f"{json.dumps(scenario['ground_truth'], indent=2, default=str)}\n\n"
        f"Return raw JSON: prompt, reasoning_trace, clean_completion"
    )
    result = call_api(MARKETING_SYSTEM, user_msg)
    if result == "RATE_LIMIT":
        return "RATE_LIMIT"
    if not result:
        print(f"[{tname}] Skipping row: API call returned None", flush=True)
        return None

    # Quality check validation
    c_len = len(result.get("clean_completion", "").split()) if isinstance(result.get("clean_completion"), str) else 0
    r_len = len(result.get("reasoning_trace", "").split()) if isinstance(result.get("reasoning_trace"), str) else 0
    has_think = "<think>" in result.get("clean_completion", "") if isinstance(result.get("clean_completion"), str) else False

    if c_len < 80 or r_len < 100 or has_think:
        print(f"[{tname}] REJECTED by quality gate (completion words: {c_len}/80, reasoning words: {r_len}/100, has <think>: {has_think})", flush=True)
        return None
    return result


# ============================================================
# VALIDATION HELPER
# ============================================================
def validate(filepath, label):
    rows = []
    with open(filepath, "r", encoding="utf-8") as f:
        for line in f:
            if line.strip(): rows.append(json.loads(line.strip()))
    if not rows:
        print(f"  {label}: 0 rows — file empty!"); return

    p_lens = [len(r.get("prompt","").split()) for r in rows]
    c_lens = [len(r.get("clean_completion","").split()) for r in rows]
    t_lens = [len(r.get("reasoning_trace","").split()) for r in rows]
    clean  = sum(1 for r in rows if "<think>" not in r.get("clean_completion",""))

    print(f"\n{'='*65}")
    print(f"  {label} VALIDATION — {len(rows)} rows")
    print(f"  Prompt avg words:            {sum(p_lens)/len(p_lens):.0f}")
    print(f"  Clean completion avg words:  {sum(c_lens)/len(c_lens):.0f}")
    print(f"  Reasoning trace avg words:   {sum(t_lens)/len(t_lens):.0f}")
    print(f"  Clean (no <think>):          {clean}/{len(rows)} ✅")
    print(f"\n  SAMPLE PROMPT: {rows[0]['prompt'][:200]}...")
    print(f"  SAMPLE COMPLETION: {rows[0]['clean_completion'][:200]}...")
    print(f"{'='*65}")


# ============================================================
# MAIN — Run both generators
# ============================================================
if __name__ == "__main__":
    print("\n🚀 DeepSeek V4 Flash — Adaption Hackathon Dataset Generator")
    print(f"   API: {API_URL}")
    print(f"   Model: {MODEL}")
    print(f"   Workers: {MAX_WORKERS}")
    print(f"   Legal: {LEGAL_TARGET} rows → {LEGAL_OUT}")
    print(f"   Marketing: {MARKETING_TARGET} rows → {MARKETING_OUT}\n")

    # Generate Legal dataset
    run_parallel_generator(generate_legal_row, LEGAL_TARGET, LEGAL_OUT, "Legal")

    # Generate Marketing dataset
    run_parallel_generator(generate_marketing_row, MARKETING_TARGET, MARKETING_OUT, "Marketing")

    # Validate both
    if os.path.exists(LEGAL_OUT):    validate(LEGAL_OUT, "LEGAL")
    if os.path.exists(MARKETING_OUT): validate(MARKETING_OUT, "MARKETING")

    # Auto-download in Colab
    try:
        from google.colab import files
        print("\n📥 Auto-downloading files to your computer...")
        for f in [LEGAL_OUT, MARKETING_OUT]:
            if os.path.exists(f):
                files.download(f)
                print(f"  ✅ {f}")
    except ImportError:
        print(f"\n  Files saved locally:\n  → {LEGAL_OUT}\n  → {MARKETING_OUT}")

    print("\n✅ ALL DONE!")
    print("=" * 65)
    print("📋 ADAPTION PLATFORM — COLUMN MAPPING:")
    print("   Prompt        → 'prompt'")
    print("   Completion    → 'clean_completion'  ← NO <think> tags")
    print("   Reasoning     → 'reasoning_trace'")
    print("\n   TRAIN CONFIG:")
    print("   Rank=16, Alpha=32, Epochs=1, all-linear, LR=0.00005")
    print("=" * 65)
