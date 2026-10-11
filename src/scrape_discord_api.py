"""Scrape Adaption Discord server text channels into JSONL via the Discord REST API.

Requires your personal Discord user token (NOT cookies) in the DISCORD_TOKEN env var.
Your token is the value stored in browser DevTools -> Application -> Local Storage
-> https://discord.com -> key "token".

Usage (PowerShell):
    $env:DISCORD_TOKEN = "paste-your-token-here"
    python src/scrape_discord_api.py

Output: data/discord/<channel>.jsonl  (one JSON object per line per message)

NOTE: Automated access with a personal account token violates Discord ToS and can
get the account flagged. This matches the DiscordChatExporter method you already
used on June 27; use it on your own server and keep the token private.
"""

import json
import os
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime

sys.stdout.reconfigure(encoding="utf-8")

API_BASE = "https://discord.com/api/v10"
GUILD_ID = os.environ.get("DISCORD_GUILD_ID", "1489364846855196814")  # Adaption server
TOKEN = os.environ.get("DISCORD_TOKEN", "").strip()

OUT_DIR = r"c:\Users\golla\Documents\Projects\adaptionlab hackathon\data\discord"
SLEEP = 0.35  # keep under Discord's rate limits

if not TOKEN:
    sys.exit("Error: set DISCORD_TOKEN first. Run:  $env:DISCORD_TOKEN = 'your-token'")

os.makedirs(OUT_DIR, exist_ok=True)

HEADERS = {
    "Authorization": TOKEN,
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/126.0 Safari/537.36"
    ),
}


def api_get(path, params=None):
    """GET a Discord API endpoint with 429-aware retry. Returns parsed JSON or None."""
    url = API_BASE + path
    if params:
        url += "?" + "&".join(f"{k}={v}" for k, v in params.items())
    while True:
        req = urllib.request.Request(url, headers=HEADERS)
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            if e.code == 429:
                body = json.loads(e.read().decode("utf-8") or "{}")
                wait = float(body.get("retry_after", 1)) + 1.0
                print(f"    rate limited - waiting {wait:.1f}s")
                time.sleep(wait)
            elif e.code in (401, 403):
                sys.exit(f"Auth error {e.code}: token invalid or lacks permission. Check DISCORD_TOKEN.")
            elif e.code == 404:
                return None
            else:
                print(f"    HTTP {e.code} - retrying in 5s")
                time.sleep(5)
        except (urllib.error.URLError, TimeoutError) as e:
            print(f"    network error ({e}) - retrying in 5s")
            time.sleep(5)


def sanitize(name):
    return "".join(c if c.isalnum() or c in "-_" else "_" for c in name).strip("_")


def fetch_all_messages(channel_id):
    """Paginate backwards through every message in a channel."""
    messages = []
    before = None
    while True:
        params = {"limit": 100}
        if before:
            params["before"] = before
        batch = api_get(f"/channels/{channel_id}/messages", params)
        if not batch:
            break
        messages.extend(batch)
        if len(batch) < 100:
            break
        before = batch[-1]["id"]
        time.sleep(SLEEP)
    return messages


def main():
    print(f"Fetching channels for guild {GUILD_ID} ...")
    channels = api_get(f"/guilds/{GUILD_ID}/channels")
    if not channels:
        sys.exit("No channels returned. Check DISCORD_TOKEN / DISCORD_GUILD_ID / permissions.")

    text_channels = [c for c in channels if c.get("type") == 0 and c.get("id")]
    print(f"Found {len(text_channels)} text channels.\n")

    summary = {}
    for ch in text_channels:
        name = ch.get("name", "unknown")
        cid = ch["id"]
        print(f"[{name}] scraping ...", flush=True)
        msgs = fetch_all_messages(cid)
        out_path = os.path.join(OUT_DIR, f"{sanitize(name)}.jsonl")
        with open(out_path, "w", encoding="utf-8") as f:
            # oldest -> newest for readability
            for m in reversed(msgs):
                record = {
                    "channel": name,
                    "channel_id": cid,
                    "id": m.get("id"),
                    "author": (m.get("author") or {}).get("username"),
                    "author_id": (m.get("author") or {}).get("id"),
                    "timestamp": m.get("timestamp"),
                    "content": m.get("content", ""),
                    "attachments": [a.get("url") for a in (m.get("attachments") or [])],
                }
                f.write(json.dumps(record, ensure_ascii=False) + "\n")
        summary[name] = len(msgs)
        print(f"    -> {len(msgs)} messages -> {os.path.basename(out_path)}")
        time.sleep(SLEEP)

    print("\n=== DONE ===")
    for name, count in summary.items():
        print(f"  {name}: {count}")
    total = sum(summary.values())
    print(f"TOTAL: {total} messages saved under {OUT_DIR}")


if __name__ == "__main__":
    main()
