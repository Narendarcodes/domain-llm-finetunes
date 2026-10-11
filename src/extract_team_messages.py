import os
import re
import sys
from bs4 import BeautifulSoup

# Reconfigure stdout for UTF-8 compatibility
sys.stdout.reconfigure(encoding='utf-8')

DISCORD_DIR = r"c:\Users\golla\Documents\Projects\adaptionlab hackathon\docs\discord server on hackathon"
OUTPUT_MD = r"c:\Users\golla\Documents\Projects\adaptionlab hackathon\docs\discord_hackathon_insights.md"


def extract_channel_name(filename):
    """Extract channel name from old and new DiscordChatExporter filenames."""
    if "--" in filename:
        # old: discord-adaption--💬︱general-2026-06-27T09-59-37.html
        return filename.split("--")[1].split("-2026")[0]
    # new: adaption - Adaption - 💬︱general [151...] (after 2026-06-27).html
    base = re.sub(r"\.html$", "", filename)
    base = re.sub(r"\s*\[\d+\]\s*(?:\(after.*\))?$", "", base)
    return base.split(" - ")[-1].strip()

print("Extracting crucial insights from Discord logs...")

channels_info = {}

for filename in os.listdir(DISCORD_DIR):
    if not filename.endswith(".html"):
        continue
    
    filepath = os.path.join(DISCORD_DIR, filename)
    # Extract channel name
    channel_name = extract_channel_name(filename)
    
    with open(filepath, "r", encoding="utf-8") as f:
        soup = BeautifulSoup(f.read(), "html.parser")
        
    messages = soup.find_all("article", class_="message")
    
    channel_records = []
    
    for msg in messages:
        # Meta info
        meta_div = msg.find("div", class_="meta")
        if not meta_div:
            continue
        
        sender = meta_div.find("strong").text.strip() if meta_div.find("strong") else "Unknown"
        timestamp = meta_div.find("time").text.strip() if meta_div.find("time") else "Unknown"
        
        # Content
        body_div = msg.find("div", class_="body")
        if not body_div:
            continue
        
        p_tags = body_div.find_all("p")
        text = "\n".join([p.text for p in p_tags])
        
        # Filter rules:
        # 1. From an Adaption team member
        is_team = "adaption" in sender.lower()
        # 2. In announcement/FAQ channel
        is_announcement = any(x in channel_name for x in ["updates", "faq"])
        # 3. Mentions key topics like Telugu, hyperparameter, training, etc.
        contains_key_topic = any(w in text.lower() for w in ["telugu", "learning rate", "lr", "overfit", "forgetting", "epoch", "lora", "alpha", "scheduler", "loss"])
        
        if is_team or is_announcement or contains_key_topic:
            channel_records.append({
                "sender": sender,
                "time": timestamp,
                "text": text,
                "is_team": is_team,
                "contains_key_topic": contains_key_topic
            })
            
    if channel_records:
        channels_info[channel_name] = channel_records

# Now let's format it nicely in Markdown
with open(OUTPUT_MD, "w", encoding="utf-8") as out:
    out.write("# Discord Hackathon Insights & Core Information\n\n")
    out.write("> [!NOTE]\n")
    out.write("> This document compiles official updates, FAQs, team member advice, and discussions regarding training recipes and language tasks (specifically Telugu).\n\n")
    
    # Sort channels by importance
    sorted_channels = sorted(list(channels_info.keys()))
    
    for ch in sorted_channels:
        out.write(f"## Channel: #{ch}\n\n")
        
        for record in channels_info[ch]:
            sender_badge = " [TEAM]" if record["is_team"] else ""
            out.write(f"### **{record['sender']}{sender_badge}** ({record['time']})\n")
            # Indent blockquote
            indented_text = "\n".join([f"> {line}" for line in record["text"].split("\n")])
            out.write(indented_text + "\n\n")
            out.write("---\n\n")

print(f"Crucial insights saved to: {OUTPUT_MD}")
