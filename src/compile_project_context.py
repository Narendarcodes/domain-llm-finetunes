import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

insights_path = r"docs/discord_hackathon_insights.md"

with open(insights_path, "r", encoding="utf-8") as f:
    text = f.read()

# Let's search for any paragraphs or quotes discussing Telugu or Telugu datasets
print("--- DISCORD MENTIONS OF TELUGU ---")
telugu_matches = re.findall(r"(### \*\*.*?\n(?:>.*?\n)+)", text)
for m in telugu_matches:
    if "telugu" in m.lower():
        print(m)
        print("-" * 50)

# Let's search for discussions of "overfit", "forgetting", "learning rate", "epochs" or "win rate" in #🧪︱autoscientist-challenge
print("\n--- HYPERPARAMETER & OPTIMIZATION DISCUSSIONS ---")
hyper_matches = re.findall(r"### \*\*(.*?)\*\* \((.*?)\)\n((?:>.*?\n)+)", text)
for sender, time, msg in hyper_matches:
    msg_lower = msg.lower()
    if any(k in msg_lower for k in ["overfit", "forgetting", "learning rate", "lr", "epoch", "scheduler", "loss"]):
        print(f"Sender: {sender} | Time: {time}")
        print(msg)
        print("-" * 50)
