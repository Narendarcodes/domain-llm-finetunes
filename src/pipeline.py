"""
Telugu Dataset Intelligence & Curation Pipeline
AutoScientist Challenge 2026 - Language Category

This is the MAIN pipeline script. It handles:
1. Dataset discovery and cataloging
2. Downloading available Telugu datasets from HuggingFace
3. Converting all datasets to unified instruction format
4. Telugu language validation
5. Quality filtering and cleaning
6. Segment planning and export

Usage:
    python src/pipeline.py discover    # Catalog all datasets
    python src/pipeline.py download    # Download datasets
    python src/pipeline.py convert     # Convert to unified format
    python src/pipeline.py clean       # Clean and validate
    python src/pipeline.py segment     # Create segments for Adaptive Data
    python src/pipeline.py report      # Generate all reports
    python src/pipeline.py all         # Run everything
"""

import os
import sys
import json
import csv
import hashlib
import unicodedata
import re
import logging
import argparse
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional, Any
from collections import Counter, defaultdict

# ============================================================================
# CONFIGURATION
# ============================================================================

BASE_DIR = Path(r"c:\Users\golla\Documents\Projects\adaptionlab hackathon")
DATASETS_DIR = BASE_DIR / "datasets"
METADATA_DIR = BASE_DIR / "metadata"
REPORTS_DIR = BASE_DIR / "reports"
CLEANED_DIR = BASE_DIR / "cleaned"
SEGMENTS_DIR = BASE_DIR / "segments"
LOGS_DIR = BASE_DIR / "logs"

# Target unified schema
UNIFIED_SCHEMA = {
    "instruction": "",
    "input": "",
    "output": "",
    "source": "",
    "license": "",
    "task": "",
    "language": "te"
}

# Telugu Unicode range detection
TELUGU_RANGE = range(0x0C00, 0x0C80)  # Telugu block in Unicode

# ============================================================================
# LOGGING SETUP
# ============================================================================

def setup_logging():
    """Configure logging to both file and console."""
    log_file = LOGS_DIR / f"pipeline_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log"
    
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s | %(levelname)-8s | %(message)s',
        handlers=[
            logging.FileHandler(log_file, encoding='utf-8'),
            logging.StreamHandler(sys.stdout)
        ]
    )
    return logging.getLogger(__name__)

logger = None  # Initialized in main

# ============================================================================
# DATASET CATALOG - Complete Telugu Dataset Registry
# ============================================================================

TELUGU_DATASET_CATALOG = [
    {
        "name": "TyDi QA (Telugu)",
        "source_url": "https://huggingface.co/datasets/google-research-datasets/tydiqa",
        "hf_id": "google-research-datasets/tydiqa",
        "license": "Apache-2.0",
        "redistribution_allowed": True,
        "commercial_compatible": True,
        "task_type": "Question Answering",
        "language": "te",
        "estimated_samples": 5563,
        "file_format": "JSON",
        "instruction_ready": True,
        "quality_score": 9,
        "reasoning_score": 6,
        "cleaning_difficulty": "Low",
        "merge_compatibility": 9,
        "known_issues": "Need to filter for Telugu only from multilingual set",
        "recommendation": "MUST USE - High quality human-curated QA",
        "priority": 1,
        "download_method": "huggingface"
    },
    {
        "name": "IndicQA (Telugu)",
        "source_url": "https://huggingface.co/datasets/ai4bharat/IndicQA",
        "hf_id": "ai4bharat/IndicQA",
        "license": "CC-BY-NC-SA-4.0",
        "redistribution_allowed": True,
        "commercial_compatible": False,
        "task_type": "Question Answering",
        "language": "te",
        "estimated_samples": 1000,
        "file_format": "JSON",
        "instruction_ready": True,
        "quality_score": 8,
        "reasoning_score": 6,
        "cleaning_difficulty": "Low",
        "merge_compatibility": 9,
        "known_issues": "NC license restricts commercial use; fine for challenge",
        "recommendation": "USE - Good QA data, small but high quality",
        "priority": 2,
        "download_method": "huggingface"
    },
    {
        "name": "Telugu Alpaca Cleaned",
        "source_url": "https://huggingface.co/datasets/Telugu-LLM-Labs/telugu_alpaca_yahma_cleaned_filtered_romanized",
        "hf_id": "Telugu-LLM-Labs/telugu_alpaca_yahma_cleaned_filtered_romanized",
        "license": "CC-BY-4.0",
        "redistribution_allowed": True,
        "commercial_compatible": True,
        "task_type": "Instruction Following",
        "language": "te",
        "estimated_samples": 28910,
        "file_format": "JSON",
        "instruction_ready": True,
        "quality_score": 8,
        "reasoning_score": 6,
        "cleaning_difficulty": "Low",
        "merge_compatibility": 9,
        "known_issues": "Romanized text filtered, but needs clean instruction mapping",
        "recommendation": "MUST USE - Large instruction following set",
        "priority": 1,
        "download_method": "huggingface"
    },
    {
        "name": "Aya Telugu News Articles",
        "source_url": "https://huggingface.co/datasets/SuryaKrishna02/aya-telugu-news-articles",
        "hf_id": "SuryaKrishna02/aya-telugu-news-articles",
        "license": "Apache-2.0",
        "redistribution_allowed": True,
        "commercial_compatible": True,
        "task_type": "Question Answering",
        "language": "te",
        "estimated_samples": 15000,
        "file_format": "JSON",
        "instruction_ready": True,
        "quality_score": 9,
        "reasoning_score": 5,
        "cleaning_difficulty": "Low",
        "merge_compatibility": 9,
        "known_issues": "Very large, need to sample to keep under limits",
        "recommendation": "MUST USE - Cohere AI curated native Telugu news QA templates",
        "priority": 1,
        "download_method": "huggingface"
    },
    {
        "name": "Aya Telugu Poems",
        "source_url": "https://huggingface.co/datasets/SuryaKrishna02/aya-telugu-poems",
        "hf_id": "SuryaKrishna02/aya-telugu-poems",
        "license": "Apache-2.0",
        "redistribution_allowed": True,
        "commercial_compatible": True,
        "task_type": "Question Answering",
        "language": "te",
        "estimated_samples": 5115,
        "file_format": "JSON",
        "instruction_ready": True,
        "quality_score": 9,
        "reasoning_score": 6,
        "cleaning_difficulty": "Low",
        "merge_compatibility": 8,
        "known_issues": "None",
        "recommendation": "MUST USE - Culturally rich Telugu poetry explanations",
        "priority": 1,
        "download_method": "huggingface"
    },
    {
        "name": "Dolci SFT Telugu",
        "source_url": "https://huggingface.co/datasets/salmankhanpm/dolci-instruct-sft-no-tools-telugu",
        "hf_id": "salmankhanpm/dolci-instruct-sft-no-tools-telugu",
        "license": "Apache-2.0",
        "redistribution_allowed": True,
        "commercial_compatible": True,
        "task_type": "Instruction Following",
        "language": "te",
        "estimated_samples": 9103,
        "file_format": "JSON",
        "instruction_ready": True,
        "quality_score": 8,
        "reasoning_score": 7,
        "cleaning_difficulty": "Medium",
        "merge_compatibility": 9,
        "known_issues": "Requires loading 10k config, parse multi-turn lists",
        "recommendation": "MUST USE - High quality translated instruction set",
        "priority": 1,
        "download_method": "huggingface"
    },
    {
        "name": "Telugu News Summarization",
        "source_url": "https://huggingface.co/datasets/rohithbojja/telugu_news_summarization",
        "hf_id": "rohithbojja/telugu_news_summarization",
        "license": "MIT",
        "redistribution_allowed": True,
        "commercial_compatible": True,
        "task_type": "Summarization",
        "language": "te",
        "estimated_samples": 5000,
        "file_format": "JSON",
        "instruction_ready": False,
        "quality_score": 8,
        "reasoning_score": 5,
        "cleaning_difficulty": "Low",
        "merge_compatibility": 8,
        "known_issues": "Need to map news text/summary to instruction template",
        "recommendation": "USE - Standard Telugu summarization corpus",
        "priority": 2,
        "download_method": "huggingface"
    },
    {
        "name": "Samanantar EN-TE (Sample)",
        "source_url": "https://huggingface.co/datasets/ai4bharat/samanantar",
        "hf_id": "ai4bharat/samanantar",
        "license": "CC-0",
        "redistribution_allowed": True,
        "commercial_compatible": True,
        "task_type": "Translation",
        "language": "te",
        "estimated_samples": 5000,
        "file_format": "TSV",
        "instruction_ready": False,
        "quality_score": 7,
        "reasoning_score": 3,
        "cleaning_difficulty": "Medium",
        "merge_compatibility": 7,
        "known_issues": "Massive dataset - sample 5K high-quality pairs only",
        "recommendation": "USE - Good for translation capability bucket",
        "priority": 3,
        "download_method": "huggingface"
    },
    {
        "name": "FLORES-101 (Telugu)",
        "source_url": "https://huggingface.co/datasets/facebook/flores",
        "hf_id": "facebook/flores",
        "license": "CC-BY-SA-4.0",
        "redistribution_allowed": True,
        "commercial_compatible": True,
        "task_type": "Translation",
        "language": "te",
        "estimated_samples": 3000,
        "file_format": "JSON",
        "instruction_ready": False,
        "quality_score": 9,
        "reasoning_score": 3,
        "cleaning_difficulty": "Low",
        "merge_compatibility": 7,
        "known_issues": "Small but very high quality professional translations",
        "recommendation": "USE - Excellent translation quality benchmark",
        "priority": 3,
        "download_method": "huggingface"
    },
    {
        "name": "Alpaca (for Telugu Translation)",
        "source_url": "https://huggingface.co/datasets/tatsu-lab/alpaca",
        "hf_id": "tatsu-lab/alpaca",
        "license": "CC-BY-NC-4.0",
        "redistribution_allowed": True,
        "commercial_compatible": False,
        "task_type": "Instruction Following",
        "language": "en",
        "estimated_samples": 15000,
        "file_format": "JSON",
        "instruction_ready": True,
        "quality_score": 7,
        "reasoning_score": 6,
        "cleaning_difficulty": "Low",
        "merge_compatibility": 9,
        "known_issues": "English source - needs LLM translation to Telugu. NC license.",
        "recommendation": "MUST USE - Primary source for translated instruction data",
        "priority": 1,
        "download_method": "huggingface"
    },
    {
        "name": "Dolly 15K (for Telugu Translation)",
        "source_url": "https://huggingface.co/datasets/databricks/databricks-dolly-15k",
        "hf_id": "databricks/databricks-dolly-15k",
        "license": "CC-BY-SA-3.0",
        "redistribution_allowed": True,
        "commercial_compatible": True,
        "task_type": "Instruction Following",
        "language": "en",
        "estimated_samples": 5000,
        "file_format": "JSON",
        "instruction_ready": True,
        "quality_score": 8,
        "reasoning_score": 7,
        "cleaning_difficulty": "Low",
        "merge_compatibility": 9,
        "known_issues": "English source - needs LLM translation to Telugu. Human-written.",
        "recommendation": "MUST USE - Higher quality than Alpaca, commercially safe",
        "priority": 1,
        "download_method": "huggingface"
    },
    {
        "name": "IndicGenBench (Telugu)",
        "source_url": "https://huggingface.co/datasets/ai4bharat/IndicGenBench",
        "hf_id": "ai4bharat/IndicGenBench",
        "license": "CC-BY-4.0",
        "redistribution_allowed": True,
        "commercial_compatible": True,
        "task_type": "Generation Benchmark",
        "language": "te",
        "estimated_samples": 500,
        "file_format": "JSON",
        "instruction_ready": True,
        "quality_score": 9,
        "reasoning_score": 7,
        "cleaning_difficulty": "Low",
        "merge_compatibility": 8,
        "known_issues": "Small benchmark set - use for quality reference",
        "recommendation": "USE - High quality generation benchmark",
        "priority": 2,
        "download_method": "huggingface"
    }
]


# ============================================================================
# CORE UTILITIES
# ============================================================================

def ensure_dirs():
    """Create all required directories."""
    for d in [DATASETS_DIR, METADATA_DIR, REPORTS_DIR, CLEANED_DIR, SEGMENTS_DIR, LOGS_DIR]:
        d.mkdir(parents=True, exist_ok=True)
    # Sub-directories for each dataset
    for ds in TELUGU_DATASET_CATALOG:
        safe_name = ds["name"].replace(" ", "_").replace("/", "_").replace("(", "").replace(")", "")
        (DATASETS_DIR / safe_name).mkdir(exist_ok=True)


def is_telugu_text(text: str, threshold: float = 0.3) -> bool:
    """
    Check if text contains sufficient Telugu characters.
    threshold: minimum ratio of Telugu chars to total alpha chars.
    """
    if not text or not text.strip():
        return False
    
    telugu_chars = sum(1 for c in text if ord(c) in TELUGU_RANGE)
    alpha_chars = sum(1 for c in text if c.isalpha())
    
    if alpha_chars == 0:
        return False
    
    return (telugu_chars / alpha_chars) >= threshold


def normalize_unicode(text: str) -> str:
    """Apply NFC Unicode normalization to text."""
    if not text:
        return ""
    return unicodedata.normalize("NFC", text)


def compute_hash(text: str) -> str:
    """Compute SHA-256 hash of text for deduplication."""
    return hashlib.sha256(text.encode('utf-8')).hexdigest()


def to_unified_format(
    instruction: str,
    input_text: str,
    output: str,
    source: str,
    license_str: str,
    task: str,
    language: str = "te"
) -> Dict[str, str]:
    """Convert to the unified schema."""
    return {
        "instruction": normalize_unicode(instruction.strip()),
        "input": normalize_unicode(input_text.strip()) if input_text else "",
        "output": normalize_unicode(output.strip()),
        "source": source,
        "license": license_str,
        "task": task,
        "language": language
    }


# ============================================================================
# PHASE 1: DATASET DISCOVERY & CATALOGING
# ============================================================================

def generate_catalog():
    """Generate the dataset catalog in JSON and CSV formats."""
    logger.info("=" * 60)
    logger.info("PHASE 1: DATASET DISCOVERY & CATALOGING")
    logger.info("=" * 60)
    
    # Save JSON catalog
    catalog_json_path = METADATA_DIR / "dataset_catalog.json"
    with open(catalog_json_path, 'w', encoding='utf-8') as f:
        json.dump(TELUGU_DATASET_CATALOG, f, ensure_ascii=False, indent=2)
    logger.info(f"Saved JSON catalog: {catalog_json_path}")
    
    # Save CSV catalog
    catalog_csv_path = METADATA_DIR / "dataset_catalog.csv"
    csv_fields = [
        "name", "source_url", "license", "redistribution_allowed",
        "commercial_compatible", "task_type", "language", "estimated_samples",
        "file_format", "instruction_ready", "quality_score", "reasoning_score",
        "cleaning_difficulty", "merge_compatibility", "known_issues",
        "recommendation", "priority", "download_method"
    ]
    with open(catalog_csv_path, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=csv_fields, extrasaction='ignore')
        writer.writeheader()
        writer.writerows(TELUGU_DATASET_CATALOG)
    logger.info(f"Saved CSV catalog: {catalog_csv_path}")
    
    # Generate source inventory
    generate_source_inventory()
    
    # Generate license report
    generate_license_report()
    
    # Summary statistics
    total_datasets = len(TELUGU_DATASET_CATALOG)
    downloadable = sum(1 for d in TELUGU_DATASET_CATALOG if d["download_method"] not in ["skip", "mark_only", "manual"])
    skipped = sum(1 for d in TELUGU_DATASET_CATALOG if d["download_method"] == "skip")
    marked = sum(1 for d in TELUGU_DATASET_CATALOG if d["download_method"] == "mark_only")
    total_estimated = sum(d["estimated_samples"] for d in TELUGU_DATASET_CATALOG if d["download_method"] != "skip")
    
    logger.info(f"\n{'=' * 40}")
    logger.info(f"CATALOG SUMMARY")
    logger.info(f"{'=' * 40}")
    logger.info(f"Total datasets cataloged:    {total_datasets}")
    logger.info(f"Auto-downloadable (HF):      {downloadable}")
    logger.info(f"Manual download required:    {sum(1 for d in TELUGU_DATASET_CATALOG if d['download_method'] == 'manual')}")
    logger.info(f"Marked for later:            {marked}")
    logger.info(f"Skipped (noisy/unusable):     {skipped}")
    logger.info(f"Est. total usable samples:   ~{total_estimated:,}")
    logger.info(f"{'=' * 40}")
    
    return TELUGU_DATASET_CATALOG


def generate_source_inventory():
    """Generate a markdown report of all data sources."""
    report_path = REPORTS_DIR / "source_inventory.md"
    
    with open(report_path, 'w', encoding='utf-8') as f:
        f.write("# Telugu Dataset Source Inventory\n\n")
        f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        f.write("## Priority Datasets (Will Download)\n\n")
        f.write("| # | Dataset | Source | License | Est. Samples | Task | Quality | Priority |\n")
        f.write("|---|---------|--------|---------|-------------|------|---------|----------|\n")
        
        priority_datasets = sorted(
            [d for d in TELUGU_DATASET_CATALOG if d["download_method"] not in ["skip", "mark_only"]],
            key=lambda x: x["priority"]
        )
        for i, ds in enumerate(priority_datasets, 1):
            f.write(f"| {i} | {ds['name']} | {ds['source_url'][:50]}... | {ds['license']} | {ds['estimated_samples']:,} | {ds['task_type']} | {ds['quality_score']}/10 | P{ds['priority']} |\n")
        
        f.write("\n## Skipped Datasets (Too Noisy / Not Instruction-Ready)\n\n")
        for ds in TELUGU_DATASET_CATALOG:
            if ds["download_method"] == "skip":
                f.write(f"- **{ds['name']}** — {ds['known_issues']}\n")
        
        f.write("\n## Marked for Instruction Opportunity Detection\n\n")
        for ds in TELUGU_DATASET_CATALOG:
            if ds["download_method"] == "mark_only":
                f.write(f"- **{ds['name']}** — {ds['known_issues']}\n")
                f.write(f"  - Potential: QA generation, summarization, reading comprehension\n")
        
        f.write("\n## Manual Download Required\n\n")
        for ds in TELUGU_DATASET_CATALOG:
            if ds["download_method"] == "manual":
                f.write(f"- **{ds['name']}** — {ds['source_url']}\n")
                f.write(f"  - License: {ds['license']}, Notes: {ds['known_issues']}\n")
    
    logger.info(f"Generated source inventory: {report_path}")


def generate_license_report():
    """Generate a license compatibility report."""
    report_path = REPORTS_DIR / "license_report.md"
    
    with open(report_path, 'w', encoding='utf-8') as f:
        f.write("# License Compatibility Report\n\n")
        f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        f.write("> [!NOTE]\n")
        f.write("> This report covers license compatibility for the AutoScientist Challenge.\n")
        f.write("> The challenge requires publishing datasets and model weights publicly.\n\n")
        
        f.write("## License Summary\n\n")
        f.write("| Dataset | License | Redistribution | Commercial | Challenge OK? |\n")
        f.write("|---------|---------|---------------|------------|---------------|\n")
        
        for ds in TELUGU_DATASET_CATALOG:
            if ds["download_method"] == "skip":
                continue
            challenge_ok = "✅" if ds["redistribution_allowed"] else "⚠️ Check"
            commercial = "✅" if ds["commercial_compatible"] else "⚠️ NC"
            f.write(f"| {ds['name']} | {ds['license']} | {'✅' if ds['redistribution_allowed'] else '❌'} | {commercial} | {challenge_ok} |\n")
        
        f.write("\n## Notes\n\n")
        f.write("- **CC-BY-NC** datasets: Allowed for the challenge (open release) but NOT for commercial use.\n")
        f.write("- **Apache-2.0**: Fully permissive, ideal for the challenge.\n")
        f.write("- **CC-0**: Public domain, no restrictions.\n")
        f.write("- **CC-BY-SA**: Must share under same license, which is fine for HF/Kaggle publication.\n")
        f.write("- All listed datasets are presumed safe for the AutoScientist Challenge's open-release requirement.\n")
        
        # Gated datasets warning
        f.write("\n## ⚠️ Gated Access Datasets\n\n")
        f.write("The following datasets may require accepting terms on HuggingFace before download:\n\n")
        gated = ["TyDi QA", "IndicQA", "IndicGenBench", "ai4bharat"]
        for ds in TELUGU_DATASET_CATALOG:
            if any(g.lower() in ds["name"].lower() or (ds.get("hf_id") and g.lower() in ds["hf_id"].lower()) for g in gated):
                f.write(f"- **{ds['name']}** ({ds.get('hf_id', 'N/A')})\n")
        f.write("\n**Action Required:** Visit each HuggingFace page and click 'Accept' before running the download pipeline.\n")
    
    logger.info(f"Generated license report: {report_path}")


# ============================================================================
# PHASE 2: DATASET DOWNLOAD
# ============================================================================

def download_datasets():
    """Download all priority datasets from HuggingFace."""
    logger.info("=" * 60)
    logger.info("PHASE 2: DATASET DOWNLOAD")
    logger.info("=" * 60)
    
    download_log = []
    
    try:
        from datasets import load_dataset
        HF_AVAILABLE = True
    except ImportError:
        HF_AVAILABLE = False
        logger.warning("HuggingFace 'datasets' library not installed.")
        logger.warning("Install with: pip install datasets")
        logger.info("Generating download instructions instead...")
    
    for ds_info in TELUGU_DATASET_CATALOG:
        if ds_info["download_method"] != "huggingface":
            continue
        
        if not ds_info.get("hf_id"):
            continue
            
        safe_name = ds_info["name"].replace(" ", "_").replace("/", "_").replace("(", "").replace(")", "")
        target_dir = DATASETS_DIR / safe_name
        target_dir.mkdir(exist_ok=True)
        
        # Check if already downloaded
        marker_file = target_dir / "_downloaded.json"
        if marker_file.exists():
            logger.info(f"SKIP (already downloaded): {ds_info['name']}")
            download_log.append({
                "name": ds_info["name"],
                "status": "already_downloaded",
                "timestamp": datetime.now().isoformat()
            })
            continue
        
        if not HF_AVAILABLE:
            logger.info(f"WOULD DOWNLOAD: {ds_info['name']} from {ds_info['hf_id']}")
            download_log.append({
                "name": ds_info["name"],
                "status": "skipped_no_hf_lib",
                "hf_id": ds_info["hf_id"],
                "timestamp": datetime.now().isoformat()
            })
            continue
        
        logger.info(f"Downloading: {ds_info['name']} from {ds_info['hf_id']}...")
        
        try:
            # Handle different datasets differently
            if ds_info["hf_id"] == "google-research-datasets/tydiqa":
                dataset = load_dataset(ds_info["hf_id"], "secondary_task", split="train")
                # Filter for Telugu
                dataset = dataset.filter(lambda x: x.get("id", "").startswith("telugu") or 
                                        x.get("language", "") == "telugu")
                
            elif ds_info["hf_id"] == "ai4bharat/IndicQA":
                try:
                    dataset = load_dataset(ds_info["hf_id"], "indicqa.te", split="test")
                except Exception:
                    dataset = load_dataset(ds_info["hf_id"], split="test")
                    dataset = dataset.filter(lambda x: x.get("language", "") == "te")
                
            elif ds_info["hf_id"] == "Telugu-LLM-Labs/telugu_alpaca_yahma_cleaned_filtered_romanized":
                dataset = load_dataset(ds_info["hf_id"], split="train")
                
            elif ds_info["hf_id"] == "SuryaKrishna02/aya-telugu-news-articles":
                dataset = load_dataset(ds_info["hf_id"], split="train")
                if len(dataset) > 15000:
                    dataset = dataset.shuffle(seed=42).select(range(15000))
                    
            elif ds_info["hf_id"] == "SuryaKrishna02/aya-telugu-poems":
                dataset = load_dataset(ds_info["hf_id"], split="train")
                
            elif ds_info["hf_id"] == "salmankhanpm/dolci-instruct-sft-no-tools-telugu":
                dataset = load_dataset(ds_info["hf_id"], "10k", split="train")
                
            elif ds_info["hf_id"] == "rohithbojja/telugu_news_summarization":
                dataset = load_dataset(ds_info["hf_id"], split="train")
                if len(dataset) > 5000:
                    dataset = dataset.shuffle(seed=42).select(range(5000))
                    
            elif ds_info["hf_id"] == "tatsu-lab/alpaca":
                dataset = load_dataset(ds_info["hf_id"], split="train")
                # Sample a subset for translation
                if len(dataset) > 15000:
                    dataset = dataset.shuffle(seed=42).select(range(15000))
                    
            elif ds_info["hf_id"] == "databricks/databricks-dolly-15k":
                dataset = load_dataset(ds_info["hf_id"], split="train")
                # Take high-quality subset
                if len(dataset) > 5000:
                    dataset = dataset.shuffle(seed=42).select(range(5000))
                    
            elif ds_info["hf_id"] == "ai4bharat/samanantar":
                try:
                    dataset = load_dataset(ds_info["hf_id"], "te", split="train")
                    # Sample 5K from potentially millions
                    if len(dataset) > 5000:
                        dataset = dataset.shuffle(seed=42).select(range(5000))
                except Exception as e:
                    logger.warning(f"Samanantar download failed: {e}. Will try alternate method.")
                    download_log.append({
                        "name": ds_info["name"],
                        "status": "failed",
                        "error": str(e),
                        "timestamp": datetime.now().isoformat()
                    })
                    continue
                    
            else:
                # Generic download
                try:
                    dataset = load_dataset(ds_info["hf_id"], split="train")
                except Exception:
                    try:
                        dataset = load_dataset(ds_info["hf_id"])
                        # Take first available split
                        split_name = list(dataset.keys())[0]
                        dataset = dataset[split_name]
                    except Exception as e:
                        logger.error(f"Failed to download {ds_info['name']}: {e}")
                        download_log.append({
                            "name": ds_info["name"],
                            "status": "failed",
                            "error": str(e),
                            "timestamp": datetime.now().isoformat()
                        })
                        continue
            
            # Save to disk
            output_file = target_dir / "data.jsonl"
            with open(output_file, 'w', encoding='utf-8') as f:
                for item in dataset:
                    f.write(json.dumps(dict(item), ensure_ascii=False) + '\n')
            
            # Save metadata marker
            meta = {
                "name": ds_info["name"],
                "hf_id": ds_info["hf_id"],
                "downloaded_at": datetime.now().isoformat(),
                "num_rows": len(dataset),
                "columns": list(dataset.column_names) if hasattr(dataset, 'column_names') else [],
                "license": ds_info["license"]
            }
            with open(marker_file, 'w', encoding='utf-8') as f:
                json.dump(meta, f, indent=2)
            
            logger.info(f"[OK] Downloaded {ds_info['name']}: {len(dataset)} rows -> {output_file}")
            
            download_log.append({
                "name": ds_info["name"],
                "status": "success",
                "rows": len(dataset),
                "path": str(output_file),
                "timestamp": datetime.now().isoformat()
            })
            
        except Exception as e:
            logger.error(f"[FAIL] Failed to download {ds_info['name']}: {e}")
            download_log.append({
                "name": ds_info["name"],
                "status": "failed",
                "error": str(e),
                "timestamp": datetime.now().isoformat()
            })
    
    # Save download log
    log_path = LOGS_DIR / "download_log.json"
    with open(log_path, 'w', encoding='utf-8') as f:
        json.dump(download_log, f, indent=2, ensure_ascii=False)
    
    # Generate markdown download log
    generate_download_log_md(download_log)
    
    return download_log


def generate_download_log_md(download_log: List[Dict]):
    """Generate markdown download log."""
    report_path = REPORTS_DIR / "download_log.md"
    
    with open(report_path, 'w', encoding='utf-8') as f:
        f.write("# Dataset Download Log\n\n")
        f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        
        f.write("| Dataset | Status | Rows | Details |\n")
        f.write("|---------|--------|------|---------|\n")
        
        for entry in download_log:
            status_icon = "✅" if entry["status"] == "success" else "⏭️" if "skip" in entry["status"] or "already" in entry["status"] else "❌"
            rows = entry.get("rows", "-")
            details = entry.get("error", entry.get("path", "-"))
            if len(str(details)) > 60:
                details = str(details)[:57] + "..."
            f.write(f"| {entry['name']} | {status_icon} {entry['status']} | {rows} | {details} |\n")
    
    logger.info(f"Generated download log: {report_path}")


# ============================================================================
# PHASE 3: CONVERT TO UNIFIED FORMAT
# ============================================================================

def convert_datasets():
    """Convert all downloaded datasets to the unified instruction format."""
    logger.info("=" * 60)
    logger.info("PHASE 3: CONVERT TO UNIFIED FORMAT")
    logger.info("=" * 60)
    
    all_converted = []
    conversion_stats = {}
    
    for ds_info in TELUGU_DATASET_CATALOG:
        if ds_info["download_method"] in ["skip", "mark_only", "manual"]:
            continue
            
        safe_name = ds_info["name"].replace(" ", "_").replace("/", "_").replace("(", "").replace(")", "")
        data_file = DATASETS_DIR / safe_name / "data.jsonl"
        
        if not data_file.exists():
            logger.warning(f"No data file for {ds_info['name']}, skipping conversion")
            continue
        
        logger.info(f"Converting: {ds_info['name']}...")
        
        # Load raw data
        raw_data = []
        with open(data_file, 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if line:
                    try:
                        raw_data.append(json.loads(line))
                    except json.JSONDecodeError:
                        continue
        
        # Convert based on dataset type
        converted = convert_single_dataset(ds_info, raw_data)
        
        conversion_stats[ds_info["name"]] = {
            "raw_rows": len(raw_data),
            "converted_rows": len(converted),
            "task": ds_info["task_type"]
        }
        
        all_converted.extend(converted)
        logger.info(f"  Converted {len(raw_data)} -> {len(converted)} rows")
    
    # Save all converted data
    output_path = CLEANED_DIR / "all_converted.jsonl"
    with open(output_path, 'w', encoding='utf-8') as f:
        for item in all_converted:
            f.write(json.dumps(item, ensure_ascii=False) + '\n')
    
    logger.info(f"\nTotal converted: {len(all_converted)} rows -> {output_path}")
    
    # Save conversion stats
    stats_path = METADATA_DIR / "conversion_stats.json"
    with open(stats_path, 'w', encoding='utf-8') as f:
        json.dump(conversion_stats, f, indent=2, ensure_ascii=False)
    
    return all_converted


def convert_single_dataset(ds_info: Dict, raw_data: List[Dict]) -> List[Dict]:
    """Convert a single dataset to unified format based on its type."""
    converted = []
    source_name = ds_info["name"]
    license_str = ds_info["license"]
    
    if "tydiqa" in ds_info.get("hf_id", "").lower():
        converted = convert_tydiqa(raw_data, source_name, license_str)
    elif "indicqa" in ds_info.get("hf_id", "").lower():
        converted = convert_indicqa(raw_data, source_name, license_str)
    elif "telugu_alpaca_yahma" in ds_info.get("hf_id", "").lower():
        converted = convert_telugu_alpaca(raw_data, source_name, license_str)
    elif "aya-telugu-news" in ds_info.get("hf_id", "").lower():
        converted = convert_aya_telugu(raw_data, source_name, license_str)
    elif "aya-telugu-poems" in ds_info.get("hf_id", "").lower():
        converted = convert_aya_telugu(raw_data, source_name, license_str)
    elif "dolci-instruct-sft" in ds_info.get("hf_id", "").lower():
        converted = convert_dolci_sft(raw_data, source_name, license_str)
    elif "telugu_news_summarization" in ds_info.get("hf_id", "").lower():
        converted = convert_telugu_summarization(raw_data, source_name, license_str)
    elif "alpaca" in ds_info.get("hf_id", "").lower():
        converted = convert_alpaca(raw_data, source_name, license_str)
    elif "dolly" in ds_info.get("hf_id", "").lower():
        converted = convert_dolly(raw_data, source_name, license_str)
    elif "samanantar" in ds_info.get("hf_id", "").lower():
        converted = convert_samanantar(raw_data, source_name, license_str)
    elif "flores" in ds_info.get("hf_id", "").lower():
        converted = convert_flores(raw_data, source_name, license_str)
    elif "indicgenbench" in ds_info.get("hf_id", "").lower():
        converted = convert_generic_qa(raw_data, source_name, license_str)
    else:
        converted = convert_generic_instruction(raw_data, source_name, license_str)
    
    return converted


def convert_tydiqa(data, source, license_str):
    """Convert TyDi QA format to unified format."""
    results = []
    for item in data:
        question = item.get("question_text", item.get("question", ""))
        context = item.get("document_plaintext", item.get("context", ""))
        # Check standard answers format first
        answers = item.get("answers", {})
        answer_text = ""
        if isinstance(answers, dict) and "text" in answers:
            texts = answers.get("text", [])
            if isinstance(texts, list) and texts:
                answer_text = texts[0]
            elif isinstance(texts, str):
                answer_text = texts
        
        # Fallback to annotations (multilingual tydiqa format)
        if not answer_text:
            annotations = item.get("annotations", {})
            if isinstance(annotations, dict):
                answer_text = annotations.get("answer_text", [""])[0] if isinstance(annotations.get("answer_text"), list) else annotations.get("answer_text", "")
            elif isinstance(annotations, list) and annotations:
                answer_text = annotations[0].get("answer_text", "") if isinstance(annotations[0], dict) else str(annotations[0])
            else:
                answer_text = item.get("answer", "")
        
        if not question or not answer_text:
            continue
            
        instruction = f"క్రింది సందర్భం ఆధారంగా ప్రశ్నకు సమాధానం ఇవ్వండి." if is_telugu_text(question) else "Answer the following question based on the context provided."
        if is_telugu_text(question):
            instruction = f"ప్రశ్న: {question}"
        else:
            instruction = f"Question: {question}"
            
        results.append(to_unified_format(
            instruction=instruction,
            input_text=context[:2000] if context else "",  # Truncate very long contexts
            output=str(answer_text),
            source=source,
            license_str=license_str,
            task="question_answering",
            language="te"
        ))
    return results


def convert_indicqa(data, source, license_str):
    """Convert IndicQA format."""
    results = []
    for item in data:
        question = item.get("question", "")
        context = item.get("context", "")
        answers = item.get("answers", {})
        
        if isinstance(answers, dict):
            answer_text = answers.get("text", [""])[0] if isinstance(answers.get("text"), list) else answers.get("text", "")
        else:
            answer_text = str(answers) if answers else ""
        
        if not question or not answer_text:
            continue
        
        results.append(to_unified_format(
            instruction=question,
            input_text=context[:2000] if context else "",
            output=str(answer_text),
            source=source,
            license_str=license_str,
            task="question_answering",
            language="te"
        ))
    return results


def convert_telugu_alpaca(data, source, license_str):
    """Convert Telugu Alpaca Cleaned format."""
    results = []
    for item in data:
        instruction = item.get("telugu_instruction", item.get("instruction", ""))
        input_text = item.get("telugu_input", item.get("input", ""))
        output = item.get("telugu_output", item.get("output", ""))
        # Fallbacks to non-prefixed fields if telugu ones are empty
        if not instruction:
            instruction = item.get("instruction", "")
        if not output:
            output = item.get("output", "")
            
        if not instruction or not output:
            continue
        results.append(to_unified_format(
            instruction=instruction,
            input_text=input_text if input_text else "",
            output=output,
            source=source,
            license_str=license_str,
            task="instruction_following",
            language="te"
        ))
    return results


def convert_aya_telugu(data, source, license_str):
    """Convert Aya Telugu format (news or poems)."""
    results = []
    for item in data:
        inputs = item.get("inputs", "")
        targets = item.get("targets", "")
        if not inputs or not targets:
            continue
        results.append(to_unified_format(
            instruction=inputs,
            input_text="",
            output=targets,
            source=source,
            license_str=license_str,
            task="question_answering",
            language="te"
        ))
    return results


def convert_dolci_sft(data, source, license_str):
    """Convert Dolci SFT Telugu format (contains messages_telugu multi-turn)."""
    results = []
    for item in data:
        messages = item.get("messages_telugu", [])
        if not messages or len(messages) < 2:
            continue
        user_msg = ""
        assistant_msg = ""
        for msg in messages:
            if msg.get("role") == "user":
                user_msg = msg.get("content", "")
            elif msg.get("role") == "assistant":
                assistant_msg = msg.get("content", "")
                
        if not user_msg or not assistant_msg:
            continue
            
        results.append(to_unified_format(
            instruction=user_msg,
            input_text="",
            output=assistant_msg,
            source=source,
            license_str=license_str,
            task="instruction_following",
            language="te"
        ))
    return results


def convert_telugu_summarization(data, source, license_str):
    """Convert Rohith Bojja news summarization format."""
    results = []
    instruction_variants = [
        "ఈ క్రింది వార్తా కథనాన్ని సారాంశం చేయండి.",
        "క్రింది వచనానికి సారాంశం రాయండి.",
        "ఈ పత్రికా వ్యాసం యొక్క ముఖ్యాంశాలను తెలుగులో సంగ్రహించండి.",
        "క్రింది అంశం యొక్క ప్రధాన విషయాలను సంక్షేపించండి.",
    ]
    for i, item in enumerate(data):
        text = item.get("text", "")
        summary = item.get("summary", "")
        if not text or not summary:
            continue
            
        instruction = instruction_variants[i % len(instruction_variants)]
        results.append(to_unified_format(
            instruction=instruction,
            input_text=text[:3000],  # Truncate very long news
            output=summary,
            source=source,
            license_str=license_str,
            task="summarization",
            language="te"
        ))
    return results


def convert_alpaca(data, source, license_str):
    """Convert Alpaca format (English - will need translation later)."""
    results = []
    for item in data:
        instruction = item.get("instruction", "")
        input_text = item.get("input", "")
        output = item.get("output", "")
        
        if not instruction or not output:
            continue
        
        # Mark as English for later translation
        results.append(to_unified_format(
            instruction=instruction,
            input_text=input_text,
            output=output,
            source=source,
            license_str=license_str,
            task="instruction_following",
            language="en"  # Will be translated to Telugu
        ))
    return results


def convert_dolly(data, source, license_str):
    """Convert Dolly format (English - will need translation later)."""
    results = []
    for item in data:
        instruction = item.get("instruction", "")
        input_text = item.get("context", item.get("input", ""))
        output = item.get("response", item.get("output", ""))
        category = item.get("category", "general")
        
        if not instruction or not output:
            continue
        
        results.append(to_unified_format(
            instruction=instruction,
            input_text=input_text,
            output=output,
            source=source,
            license_str=license_str,
            task=category,
            language="en"  # Will be translated to Telugu
        ))
    return results


def convert_samanantar(data, source, license_str):
    """Convert Samanantar parallel data to translation instructions."""
    results = []
    instruction_variants = [
        "Translate the following English text to Telugu.",
        "ఈ ఆంగ్ల వాక్యాన్ని తెలుగులోకి అనువదించండి.",
        "Convert this English sentence into Telugu.",
        "ఈ క్రింది వచనాన్ని తెలుగులో అనువదించండి.",
    ]
    
    for i, item in enumerate(data):
        en_text = item.get("src", item.get("en", item.get("source", "")))
        te_text = item.get("tgt", item.get("te", item.get("target", "")))
        
        if not en_text or not te_text:
            continue
        
        instruction = instruction_variants[i % len(instruction_variants)]
        
        results.append(to_unified_format(
            instruction=instruction,
            input_text=en_text,
            output=te_text,
            source=source,
            license_str=license_str,
            task="translation",
            language="te"
        ))
    return results


def convert_flores(data, source, license_str):
    """Convert FLORES parallel data."""
    results = []
    for item in data:
        en_text = item.get("sentence_eng_Latn", item.get("en", ""))
        te_text = item.get("sentence_tel_Telu", item.get("te", ""))
        
        if not en_text or not te_text:
            continue
        
        results.append(to_unified_format(
            instruction="ఈ ఆంగ్ల వాక్యాన్ని తెలుగులోకి అనువదించండి.",
            input_text=en_text,
            output=te_text,
            source=source,
            license_str=license_str,
            task="translation",
            language="te"
        ))
    return results


def convert_generic_qa(data, source, license_str):
    """Generic QA conversion."""
    results = []
    for item in data:
        q = item.get("question", item.get("instruction", item.get("prompt", "")))
        a = item.get("answer", item.get("output", item.get("response", "")))
        ctx = item.get("context", item.get("input", ""))
        
        if not q or not a:
            continue
        
        results.append(to_unified_format(
            instruction=q,
            input_text=ctx,
            output=a,
            source=source,
            license_str=license_str,
            task="question_answering",
            language="te"
        ))
    return results


def convert_generic_instruction(data, source, license_str):
    """Generic instruction conversion."""
    results = []
    for item in data:
        instr = item.get("instruction", item.get("prompt", item.get("question", "")))
        inp = item.get("input", item.get("context", ""))
        out = item.get("output", item.get("response", item.get("answer", "")))
        
        if not instr or not out:
            continue
        
        results.append(to_unified_format(
            instruction=instr,
            input_text=inp,
            output=out,
            source=source,
            license_str=license_str,
            task="instruction_following",
            language="te"
        ))
    return results


# ============================================================================
# PHASE 4: CLEANING & VALIDATION
# ============================================================================

def clean_and_validate():
    """Clean, validate, and deduplicate the converted data."""
    logger.info("=" * 60)
    logger.info("PHASE 4: CLEANING & VALIDATION")
    logger.info("=" * 60)
    
    input_path = CLEANED_DIR / "all_converted.jsonl"
    if not input_path.exists():
        logger.error("No converted data found! Run 'convert' first.")
        return []
    
    # Load data
    data = []
    with open(input_path, 'r', encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if line:
                try:
                    data.append(json.loads(line))
                except json.JSONDecodeError:
                    continue
    
    logger.info(f"Loaded {len(data)} rows for cleaning")
    
    initial_count = len(data)
    cleaning_stats = {
        "initial": initial_count,
        "empty_removed": 0,
        "duplicates_removed": 0,
        "encoding_fixed": 0,
        "mixed_language_flagged": 0,
        "unicode_normalized": 0,
        "final": 0
    }
    
    cleaned = []
    seen_hashes = set()
    
    for item in data:
        # 1. Empty sample removal
        if not item.get("instruction") or not item.get("output"):
            cleaning_stats["empty_removed"] += 1
            continue
        
        # 2. Unicode normalization
        for field in ["instruction", "input", "output"]:
            if item.get(field):
                original = item[field]
                item[field] = normalize_unicode(item[field])
                if item[field] != original:
                    cleaning_stats["unicode_normalized"] += 1
        
        # 3. Deduplication (by output hash)
        content_hash = compute_hash(item["instruction"] + item["output"])
        if content_hash in seen_hashes:
            cleaning_stats["duplicates_removed"] += 1
            continue
        seen_hashes.add(content_hash)
        
        # 4. Mixed-language detection (for Telugu rows only)
        if item.get("language") == "te":
            # Check if output is actually Telugu
            if item["output"] and not is_telugu_text(item["output"], threshold=0.15):
                cleaning_stats["mixed_language_flagged"] += 1
                # Don't remove, but flag it
                item["_quality_flag"] = "mixed_language"
        
        # 5. Encoding fixes (remove common artifacts)
        for field in ["instruction", "input", "output"]:
            if item.get(field):
                # Remove null bytes
                item[field] = item[field].replace('\x00', '')
                # Remove excessive whitespace
                item[field] = re.sub(r'\s+', ' ', item[field]).strip()
        
        cleaned.append(item)
    
    cleaning_stats["final"] = len(cleaned)
    
    # Save cleaned data
    output_path = CLEANED_DIR / "cleaned_validated.jsonl"
    with open(output_path, 'w', encoding='utf-8') as f:
        for item in cleaned:
            f.write(json.dumps(item, ensure_ascii=False) + '\n')
    
    # Generate cleaning reports
    generate_quality_report(cleaned, cleaning_stats)
    generate_duplicate_report(cleaning_stats)
    
    logger.info(f"\n{'=' * 40}")
    logger.info(f"CLEANING SUMMARY")
    logger.info(f"{'=' * 40}")
    logger.info(f"Initial rows:         {cleaning_stats['initial']}")
    logger.info(f"Empty removed:        {cleaning_stats['empty_removed']}")
    logger.info(f"Duplicates removed:   {cleaning_stats['duplicates_removed']}")
    logger.info(f"Unicode normalized:   {cleaning_stats['unicode_normalized']}")
    logger.info(f"Mixed-lang flagged:   {cleaning_stats['mixed_language_flagged']}")
    logger.info(f"Final rows:           {cleaning_stats['final']}")
    logger.info(f"{'=' * 40}")
    
    return cleaned


def generate_quality_report(data, stats):
    """Generate quality report."""
    report_path = REPORTS_DIR / "quality_report.md"
    
    # Analyze data
    task_counts = Counter(item.get("task", "unknown") for item in data)
    lang_counts = Counter(item.get("language", "unknown") for item in data)
    source_counts = Counter(item.get("source", "unknown") for item in data)
    
    avg_instruction_len = sum(len(item.get("instruction", "")) for item in data) / max(len(data), 1)
    avg_output_len = sum(len(item.get("output", "")) for item in data) / max(len(data), 1)
    
    telugu_rows = sum(1 for item in data if item.get("language") == "te")
    english_rows = sum(1 for item in data if item.get("language") == "en")
    flagged_rows = sum(1 for item in data if item.get("_quality_flag"))
    
    with open(report_path, 'w', encoding='utf-8') as f:
        f.write("# Data Quality Report\n\n")
        f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        
        f.write("## Cleaning Statistics\n\n")
        f.write(f"| Metric | Count |\n")
        f.write(f"|--------|-------|\n")
        for key, val in stats.items():
            f.write(f"| {key} | {val:,} |\n")
        
        f.write("\n## Language Distribution\n\n")
        f.write(f"| Language | Count | % |\n")
        f.write(f"|----------|-------|---|\n")
        for lang, count in lang_counts.most_common():
            f.write(f"| {lang} | {count:,} | {count/len(data)*100:.1f}% |\n")
        
        f.write("\n## Task Distribution\n\n")
        f.write(f"| Task | Count | % |\n")
        f.write(f"|------|-------|---|\n")
        for task, count in task_counts.most_common():
            f.write(f"| {task} | {count:,} | {count/len(data)*100:.1f}% |\n")
        
        f.write("\n## Source Distribution\n\n")
        f.write(f"| Source | Count |\n")
        f.write(f"|--------|-------|\n")
        for src, count in source_counts.most_common():
            f.write(f"| {src} | {count:,} |\n")
        
        f.write(f"\n## Text Statistics\n\n")
        f.write(f"- Average instruction length: {avg_instruction_len:.0f} chars\n")
        f.write(f"- Average output length: {avg_output_len:.0f} chars\n")
        f.write(f"- Telugu rows: {telugu_rows:,}\n")
        f.write(f"- English rows (need translation): {english_rows:,}\n")
        f.write(f"- Quality-flagged rows: {flagged_rows:,}\n")
        
        if english_rows > 0:
            f.write(f"\n> [!WARNING]\n")
            f.write(f"> {english_rows:,} rows are in English and need Telugu translation before submission.\n")
            f.write(f"> Use the translation pipeline (src/translate.py) to convert these.\n")
    
    logger.info(f"Generated quality report: {report_path}")


def generate_duplicate_report(stats):
    """Generate deduplication report."""
    report_path = REPORTS_DIR / "duplicate_report.md"
    
    with open(report_path, 'w', encoding='utf-8') as f:
        f.write("# Deduplication Report\n\n")
        f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        f.write(f"## Summary\n\n")
        f.write(f"- Initial rows: {stats['initial']:,}\n")
        f.write(f"- Exact duplicates removed: {stats['duplicates_removed']:,}\n")
        f.write(f"- Deduplication rate: {stats['duplicates_removed']/max(stats['initial'],1)*100:.1f}%\n")
        f.write(f"- Final unique rows: {stats['final']:,}\n\n")
        f.write(f"## Method\n\n")
        f.write(f"Deduplication was performed using SHA-256 hashing of concatenated instruction + output text.\n")
        f.write(f"This catches exact duplicates across different source datasets.\n\n")
        f.write(f"> [!NOTE]\n")
        f.write(f"> Near-duplicate detection (fuzzy matching) was not performed at this stage.\n")
        f.write(f"> Adaptive Data's platform handles additional deduplication during enhancement.\n")
    
    logger.info(f"Generated duplicate report: {report_path}")


# ============================================================================
# PHASE 5: CAPABILITY CLASSIFICATION & SEGMENTATION
# ============================================================================

def classify_and_segment():
    """Classify examples into capability buckets and create segments."""
    logger.info("=" * 60)
    logger.info("PHASE 5: CAPABILITY CLASSIFICATION & SEGMENTATION")
    logger.info("=" * 60)
    
    input_path = CLEANED_DIR / "cleaned_validated.jsonl"
    if not input_path.exists():
        logger.error("No cleaned data found! Run 'clean' first.")
        return
    
    # Load cleaned data
    data = []
    with open(input_path, 'r', encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if line:
                try:
                    data.append(json.loads(line))
                except json.JSONDecodeError:
                    continue
    
    logger.info(f"Loaded {len(data)} cleaned rows for segmentation")
    
    # Classify into capability buckets
    buckets = defaultdict(list)
    for item in data:
        task = item.get("task", "unknown")
        lang = item.get("language", "te")
        
        # Map to capability bucket
        if task in ["question_answering", "qa"]:
            bucket = "Question Answering"
        elif task in ["summarization"]:
            bucket = "Summarization"
        elif task in ["translation"]:
            bucket = "Translation"
        elif task in ["instruction_following", "general"]:
            bucket = "Instruction Following"
        elif task in ["reasoning", "math", "logic"]:
            bucket = "Reasoning"
        elif task in ["conversation", "dialogue", "brainstorming", "creative_writing"]:
            bucket = "Conversation"
        elif task in ["classification", "sentiment"]:
            bucket = "Classification"
        elif task in ["open_qa", "closed_qa", "information_extraction"]:
            bucket = "Knowledge"
        else:
            bucket = "Instruction Following"
        
        item["capability_bucket"] = bucket
        buckets[bucket].append(item)
    
    # Log bucket distribution
    logger.info("\nCapability Bucket Distribution:")
    for bucket, items in sorted(buckets.items(), key=lambda x: -len(x[1])):
        logger.info(f"  {bucket}: {len(items):,} rows")
    
    # Create segments for Adaptive Data (≤20K each)
    segments = create_segments(data, buckets)
    
    # Generate segment plan
    generate_segment_plan(segments, buckets)
    
    return segments


def create_segments(all_data, buckets):
    """Create balanced segments for Adaptive Data jobs."""
    MAX_SEGMENT_SIZE = 20000
    PILOT_SIZE = 2000
    
    segments = {}
    
    # Separate Telugu vs English (needing translation)
    telugu_data = [item for item in all_data if item.get("language") == "te"]
    english_data = [item for item in all_data if item.get("language") == "en"]
    
    logger.info(f"\nTelugu ready: {len(telugu_data)}")
    logger.info(f"English (needs translation): {len(english_data)}")
    
    # Pilot segment: take first 2K Telugu items
    pilot_items = telugu_data[:PILOT_SIZE]
    if len(pilot_items) < PILOT_SIZE and english_data:
        # If not enough Telugu, note that we need translation first
        logger.warning(f"Only {len(pilot_items)} Telugu rows available for pilot (need {PILOT_SIZE})")
    
    pilot_path = SEGMENTS_DIR / "pilot_2k.jsonl"
    with open(pilot_path, 'w', encoding='utf-8') as f:
        for item in pilot_items:
            # Remove internal fields before export
            export_item = {k: v for k, v in item.items() if not k.startswith("_")}
            f.write(json.dumps(export_item, ensure_ascii=False) + '\n')
    segments["pilot"] = {"path": str(pilot_path), "size": len(pilot_items)}
    logger.info(f"Created pilot segment: {len(pilot_items)} rows -> {pilot_path}")
    
    # Full segments by task type
    segment_configs = [
        ("segment_a_qa", "Question Answering", MAX_SEGMENT_SIZE),
        ("segment_b_summarization", "Summarization", MAX_SEGMENT_SIZE),
        ("segment_c_instruction", "Instruction Following", MAX_SEGMENT_SIZE),
        ("segment_d_translation", "Translation", MAX_SEGMENT_SIZE),
        ("segment_e_reasoning", "Reasoning", MAX_SEGMENT_SIZE),
    ]
    
    for seg_base_name, bucket_name, max_size in segment_configs:
        items = buckets.get(bucket_name, [])
        # Only include Telugu items in segments
        items = [item for item in items if item.get("language") == "te"]
        
        if not items:
            logger.info(f"Segment {seg_base_name}: EMPTY (no Telugu data for {bucket_name})")
            continue
        
        # Split into chunks of max_size
        num_chunks = (len(items) + max_size - 1) // max_size
        for chunk_idx in range(num_chunks):
            chunk_items = items[chunk_idx * max_size : (chunk_idx + 1) * max_size]
            suffix = f"_part{chunk_idx + 1}" if num_chunks > 1 else ""
            seg_name = f"{seg_base_name}{suffix}"
            
            seg_path = SEGMENTS_DIR / f"{seg_name}.jsonl"
            with open(seg_path, 'w', encoding='utf-8') as f:
                for item in chunk_items:
                    export_item = {k: v for k, v in item.items() if not k.startswith("_")}
                    f.write(json.dumps(export_item, ensure_ascii=False) + '\n')
            
            segments[seg_name] = {"path": str(seg_path), "size": len(chunk_items)}
            logger.info(f"Created segment {seg_name}: {len(chunk_items)} rows -> {seg_path}")
    
    # English data segment (for translation pipeline)
    if english_data:
        en_path = SEGMENTS_DIR / "english_for_translation.jsonl"
        with open(en_path, 'w', encoding='utf-8') as f:
            for item in english_data:
                export_item = {k: v for k, v in item.items() if not k.startswith("_")}
                f.write(json.dumps(export_item, ensure_ascii=False) + '\n')
        segments["english_for_translation"] = {"path": str(en_path), "size": len(english_data)}
        logger.info(f"English for translation: {len(english_data)} rows -> {en_path}")
    
    # Save segment metadata
    seg_meta_path = METADATA_DIR / "segments_metadata.json"
    with open(seg_meta_path, 'w', encoding='utf-8') as f:
        json.dump(segments, f, indent=2)
    
    return segments


def generate_segment_plan(segments, buckets):
    """Generate the segment plan report."""
    report_path = REPORTS_DIR / "segment_plan.md"
    
    with open(report_path, 'w', encoding='utf-8') as f:
        f.write("# Adaptive Data Segment Plan\n\n")
        f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        
        f.write("## Credit Budget\n\n")
        f.write("| Item | Credits | Rows |\n")
        f.write("|------|---------|------|\n")
        total_credits = 0
        for name, info in segments.items():
            credits = info["size"] / 100  # 1 credit per 100 rows
            total_credits += credits
            f.write(f"| {name} | {credits:.0f} | {info['size']:,} |\n")
        f.write(f"| **Total** | **{total_credits:.0f}** | - |\n")
        f.write(f"| Available | 1,100 | - |\n")
        f.write(f"| Remaining | {1100 - total_credits:.0f} | - |\n")
        
        f.write("\n## Capability Bucket Statistics\n\n")
        f.write("| Bucket | Total Rows | Telugu | English (Needs Translation) |\n")
        f.write("|--------|-----------|--------|----------------------------|\n")
        for bucket, items in sorted(buckets.items(), key=lambda x: -len(x[1])):
            te_count = sum(1 for item in items if item.get("language") == "te")
            en_count = sum(1 for item in items if item.get("language") == "en")
            f.write(f"| {bucket} | {len(items):,} | {te_count:,} | {en_count:,} |\n")
        
        f.write("\n## Segment Files\n\n")
        for name, info in segments.items():
            f.write(f"- **{name}**: {info['size']:,} rows → `{info['path']}`\n")
        
        f.write("\n## Upload Schedule\n\n")
        f.write("| Priority | Segment | Upload Date | Est. Credits |\n")
        f.write("|----------|---------|-------------|-------------|\n")
        f.write("| 1 | pilot_2k | Jun 28 | 20 |\n")
        f.write("| 2 | segment_a_qa | Jun 30 | ~200 |\n")
        f.write("| 3 | segment_b_summarization | Jun 30 | ~200 |\n")
        f.write("| 4 | segment_c_instruction | Jul 1 | ~200 |\n")
        f.write("| 5 | segment_d_translation | Jul 1 | ~200 |\n")
        
        f.write("\n> [!IMPORTANT]\n")
        f.write("> Submit the **pilot** first (Jun 28) to validate quality before committing to full segments.\n")
        f.write("> Check win rate on pilot before proceeding.\n")
    
    logger.info(f"Generated segment plan: {report_path}")


# ============================================================================
# PHASE 6: INSTRUCTION OPPORTUNITY DETECTION
# ============================================================================

def detect_instruction_opportunities():
    """Identify raw text sources that could be converted to instruction data."""
    logger.info("=" * 60)
    logger.info("PHASE 6: INSTRUCTION OPPORTUNITY DETECTION")
    logger.info("=" * 60)
    
    opportunities = []
    
    for ds in TELUGU_DATASET_CATALOG:
        if ds["download_method"] in ["mark_only", "manual"] and not ds["instruction_ready"]:
            opp = {
                "dataset": ds["name"],
                "source": ds["source_url"],
                "estimated_samples": ds["estimated_samples"],
                "potential_tasks": [],
                "difficulty": ds["cleaning_difficulty"],
                "priority": ds["priority"]
            }
            
            task_type = ds["task_type"].lower()
            if "text" in task_type or "news" in task_type or "article" in task_type:
                opp["potential_tasks"].extend([
                    "QA generation from passages",
                    "Summarization",
                    "Reading comprehension",
                    "Topic classification"
                ])
            if "literary" in task_type or "book" in task_type:
                opp["potential_tasks"].extend([
                    "Reading comprehension QA",
                    "Style transfer",
                    "Summarization"
                ])
            if "dialogue" in task_type or "subtitle" in task_type:
                opp["potential_tasks"].extend([
                    "Conversational response generation",
                    "Dialogue continuation"
                ])
            if "corpus" in task_type or "crawl" in task_type:
                opp["potential_tasks"].extend([
                    "General QA from passages",
                    "Text classification",
                    "Named entity recognition"
                ])
            
            opportunities.append(opp)
    
    # Generate opportunity report
    report_path = REPORTS_DIR / "instruction_opportunities.md"
    with open(report_path, 'w', encoding='utf-8') as f:
        f.write("# Instruction Opportunity Detection Report\n\n")
        f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        f.write("## Raw Text Sources with Instruction Generation Potential\n\n")
        
        for opp in sorted(opportunities, key=lambda x: x["priority"]):
            f.write(f"### {opp['dataset']}\n\n")
            f.write(f"- **Source:** {opp['source']}\n")
            f.write(f"- **Est. Samples:** {opp['estimated_samples']:,}\n")
            f.write(f"- **Cleaning Difficulty:** {opp['difficulty']}\n")
            f.write(f"- **Potential instruction types:**\n")
            for task in opp["potential_tasks"]:
                f.write(f"  - {task}\n")
            f.write("\n")
        
        f.write("## Recommended Synthesis Approach\n\n")
        f.write("For each source above, instruction synthesis should:\n")
        f.write("1. Extract clean paragraphs from raw text\n")
        f.write("2. Use LLM to generate question-answer pairs from passages\n")
        f.write("3. Validate Telugu language purity of generated content\n")
        f.write("4. Merge into the unified schema format\n")
        f.write("\n> [!NOTE]\n")
        f.write("> Do NOT generate synthetic data until the pilot results confirm the pipeline works.\n")
        f.write("> Focus on existing instruction-ready datasets first.\n")
    
    logger.info(f"Generated instruction opportunities report: {report_path}")
    return opportunities


# ============================================================================
# MAIN ENTRY POINT
# ============================================================================

def main():
    global logger
    
    ensure_dirs()
    logger = setup_logging()
    
    parser = argparse.ArgumentParser(description="Telugu Dataset Intelligence Pipeline")
    parser.add_argument("command", choices=[
        "discover", "download", "convert", "clean", "segment", 
        "opportunities", "report", "all"
    ], help="Pipeline phase to execute")
    
    args = parser.parse_args()
    
    logger.info(f"{'=' * 60}")
    logger.info(f"TELUGU DATASET INTELLIGENCE PIPELINE")
    logger.info(f"Command: {args.command}")
    logger.info(f"Started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    logger.info(f"{'=' * 60}")
    
    if args.command == "discover" or args.command == "all":
        generate_catalog()
    
    if args.command == "download" or args.command == "all":
        download_datasets()
    
    if args.command == "convert" or args.command == "all":
        convert_datasets()
    
    if args.command == "clean" or args.command == "all":
        clean_and_validate()
    
    if args.command == "segment" or args.command == "all":
        classify_and_segment()
    
    if args.command == "opportunities" or args.command == "all":
        detect_instruction_opportunities()
    
    if args.command == "report":
        # Generate all reports from existing data
        generate_catalog()
        detect_instruction_opportunities()
    
    logger.info(f"\n{'=' * 60}")
    logger.info(f"PIPELINE COMPLETE: {args.command}")
    logger.info(f"Finished: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    logger.info(f"{'=' * 60}")


if __name__ == "__main__":
    main()
