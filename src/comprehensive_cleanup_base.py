import os
import json
from pathlib import Path

class ComprehensiveAudit:
    def __init__(self, segments_dir, output_dir):
        self.segments_dir = Path(segments_dir)
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        
    def load_all_data(self):
        """Loads all data rows from the JSONL files in the segments directory."""
        all_data = {}
        for file_path in sorted(self.segments_dir.glob("*.jsonl")):
            # Skip english translations source
            if "english" in file_path.name:
                continue
            print(f"Loading {file_path.name}...")
            rows = []
            with open(file_path, 'r', encoding='utf-8') as f:
                for idx, line in enumerate(f, 1):
                    if not line.strip():
                        continue
                    try:
                        data = json.loads(line)
                        rows.append({"line": idx, "data": data})
                    except Exception:
                        continue
            all_data[file_path.name] = rows
            print(f"  Loaded {len(rows)} rows.")
        return all_data

    def consolidate_reviews(self, reviews_dir):
        """
        Reads all review markdown files, extracts the correction lists,
        and creates a deduplicated master dictionary of corrections.
        """
        reviews_path = Path(reviews_dir)
        corrections = {}
        
        print(f"Scanning for reviews in {reviews_path}...")
        for review_file in reviews_path.glob("*_review.md"):
            print(f"Processing {review_file.name}...")
            # Simple parser to extract corrections from tables
            with open(review_file, 'r', encoding='utf-8') as f:
                in_table = False
                for line in f:
                    if '|' in line:
                        parts = [p.strip() for p in line.split('|')]
                        # Match tables with spelling or phrasing corrections
                        if len(parts) >= 6:
                            # Typical layout: | # | Line Ref | Category | Severity | Original | Suggested Fix |
                            # Or: | Sample | Original Line | Error Context (Current) | Corrected Telugu |
                            orig = parts[4].strip()
                            fix = parts[6].strip() if len(parts) > 6 else ""
                            
                            # Clean up markdown formatting
                            orig = orig.replace('**', '').replace('`', '').strip()
                            fix = fix.replace('**', '').replace('`', '').strip()
                            
                            if orig and fix and orig != "Original" and fix != "Suggested Fix" and not orig.startswith('---'):
                                corrections[orig] = fix
                                
        # Save the deduplicated master dictionary
        master_file = reviews_path / "master_improvements.json"
        with open(master_file, 'w', encoding='utf-8') as f:
            json.dump(corrections, f, ensure_ascii=False, indent=2)
            
        print(f"\n[SUCCESS] Consolidated {len(corrections)} unique corrections into {master_file.name}")
        return corrections

if __name__ == "__main__":
    audit = ComprehensiveAudit(
        segments_dir=r"c:\Users\golla\Documents\Projects\adaptionlab hackathon\segments",
        output_dir=r"c:\Users\golla\Documents\Projects\adaptionlab hackathon\reviews"
    )
    # Load data example
    data = audit.load_all_data()
