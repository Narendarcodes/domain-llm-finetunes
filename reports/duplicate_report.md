# Deduplication Report

Generated: 2026-06-25 23:53:32

## Summary

- Initial rows: 93,682
- Exact duplicates removed: 5
- Deduplication rate: 0.0%
- Final unique rows: 93,677

## Method

Deduplication was performed using SHA-256 hashing of concatenated instruction + output text.
This catches exact duplicates across different source datasets.

> [!NOTE]
> Near-duplicate detection (fuzzy matching) was not performed at this stage.
> Adaptive Data's platform handles additional deduplication during enhancement.
