import os
import re
import sys
from bs4 import BeautifulSoup

# Reconfigure stdout to prevent Windows terminal encoding crashes on non-ASCII characters
sys.stdout.reconfigure(encoding='utf-8')

DISCORD_DIR = r"c:\Users\golla\Documents\Projects\adaptionlab hackathon\docs\discord server on hackathon"


def extract_channel_name(filename):
    """Extract channel name from old and new DiscordChatExporter filenames."""
    if "--" in filename:
        # old: discord-adaption--💬︱general-2026-06-27T09-59-37.html
        return filename.split("--")[1].split("-2026")[0]
    # new: adaption - Adaption - 💬︱general [151...] (after 2026-06-27).html
    base = re.sub(r"\.html$", "", filename)
    base = re.sub(r"\s*\[\d+\]\s*(?:\(after.*\))?$", "", base)
    return base.split(" - ")[-1].strip()


keywords = [
    "learning rate", "lr", "epoch", "scheduler", "optimizer", "overfit", "forgetting", "underfit", "steps",
    "rank", "lora", "alpha", "layer", "q_proj", "v_proj", "linear",
    "dataset size", "datapoint", "row count", "20000", "20k", "5000", "8500", "size",
    "license", "validation", "restrict",
    "bug", "error", "fail", "upload", "s3", "token", "parse",
    "telugu", "translation", "spelling",
    "recipe", "deduplicate", "trace", "reasoning",
    "win rate", "benchmark", "score", "grade", "general"
]

print("Scanning Discord HTML exports...")

# We will collect matching messages
matches = []

for filename in os.listdir(DISCORD_DIR):
    if not filename.endswith(".html"):
        continue
    
    filepath = os.path.join(DISCORD_DIR, filename)
    channel_name = extract_channel_name(filename)
    
    print(f"Parsing channel: {channel_name}...")
    with open(filepath, "r", encoding="utf-8") as f:
        soup = BeautifulSoup(f.read(), "html.parser")
        
    messages = soup.find_all("article", class_="message")
    for msg in messages:
        # Get meta info
        meta_div = msg.find("div", class_="meta")
        if not meta_div:
            continue
        
        sender_elem = meta_div.find("strong")
        sender = sender_elem.text.strip() if sender_elem else "Unknown"
        
        time_elem = meta_div.find("time")
        timestamp = time_elem.text.strip() if time_elem else "Unknown"
        
        # Get content
        body_div = msg.find("div", class_="body")
        if not body_div:
            continue
            
        p_tags = body_div.find_all("p")
        text = "\n".join([p.text for p in p_tags])
        
        # Search keywords
        matched_kws = []
        for kw in keywords:
            if re.search(r'\b' + re.escape(kw) + r'\b', text, re.IGNORECASE):
                matched_kws.append(kw)
                
        if matched_kws:
            matches.append({
                "channel": channel_name,
                "sender": sender,
                "time": timestamp,
                "content": text,
                "keywords": matched_kws
            })

print(f"Found {len(matches)} matching messages.")

# Let's save the matched messages to a file for easy reading
out_path = r"c:\Users\golla\Documents\Projects\adaptionlab hackathon\docs\discord_analysis.txt"
with open(out_path, "w", encoding="utf-8") as out:
    for m in matches:
        out.write("="*80 + "\n")
        out.write(f"Channel: {m['channel']} | Sender: {m['sender']} | Time: {m['time']}\n")
        out.write(f"Keywords matched: {', '.join(m['keywords'])}\n")
        out.write("-"*80 + "\n")
        out.write(m['content'] + "\n\n")

print(f"Analysis saved to: {out_path}")
