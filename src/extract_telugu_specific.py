import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

insights_path = r"docs/discord_hackathon_insights.md"

with open(insights_path, "r", encoding="utf-8") as f:
    text = f.read()

print("--- TELUGU / HACKINDIA SPECIFIC DISCUSSIONS ---")

# Let's search for "telugu", "india", "hackindia", "pixels", "vaidya"
keywords = ["telugu", "india", "hackindia", "pixels", "vaidya"]
blocks = text.split("---")

for b in blocks:
    b_lower = b.lower()
    if any(k in b_lower for k in keywords):
        # Print sender and channel info (first few lines) and message
        print(b.strip())
        print("="*60)
