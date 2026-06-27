# Data Quality Report

Generated: 2026-06-25 23:53:32

## Cleaning Statistics

| Metric | Count |
|--------|-------|
| initial | 93,682 |
| empty_removed | 0 |
| duplicates_removed | 5 |
| encoding_fixed | 0 |
| mixed_language_flagged | 2,607 |
| unicode_normalized | 0 |
| final | 93,677 |

## Language Distribution

| Language | Count | % |
|----------|-------|---|
| te | 73,688 | 78.7% |
| en | 19,989 | 21.3% |

## Task Distribution

| Task | Count | % |
|------|-------|---|
| instruction_following | 53,002 | 56.6% |
| question_answering | 25,677 | 27.4% |
| summarization | 5,388 | 5.8% |
| translation | 5,000 | 5.3% |
| open_qa | 1,199 | 1.3% |
| general_qa | 764 | 0.8% |
| classification | 745 | 0.8% |
| brainstorming | 583 | 0.6% |
| closed_qa | 565 | 0.6% |
| information_extraction | 519 | 0.6% |
| creative_writing | 235 | 0.3% |

## Source Distribution

| Source | Count |
|--------|-------|
| Telugu Alpaca Cleaned | 28,908 |
| Aya Telugu News Articles | 15,000 |
| Alpaca (for Telugu Translation) | 14,991 |
| Dolci SFT Telugu | 9,103 |
| TyDi QA (Telugu) | 5,563 |
| Aya Telugu Poems | 5,114 |
| Telugu News Summarization | 5,000 |
| Samanantar EN-TE (Sample) | 5,000 |
| Dolly 15K (for Telugu Translation) | 4,998 |

## Text Statistics

- Average instruction length: 213 chars
- Average output length: 576 chars
- Telugu rows: 73,688
- English rows (need translation): 19,989
- Quality-flagged rows: 2,607

> [!WARNING]
> 19,989 rows are in English and need Telugu translation before submission.
> Use the translation pipeline (src/translate.py) to convert these.
