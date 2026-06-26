# Adaptive Data Segment Plan

Generated: 2026-06-25 23:53:47

## Credit Budget

| Item | Credits | Rows |
|------|---------|------|
| pilot | 20 | 2,000 |
| segment_a_qa_part1 | 200 | 20,000 |
| segment_a_qa_part2 | 57 | 5,677 |
| segment_b_summarization | 50 | 5,000 |
| segment_c_instruction_part1 | 200 | 20,000 |
| segment_c_instruction_part2 | 180 | 18,011 |
| segment_d_translation | 50 | 5,000 |
| english_for_translation | 200 | 19,989 |
| **Total** | **957** | - |
| Available | 1,100 | - |
| Remaining | 143 | - |

## Capability Bucket Statistics

| Bucket | Total Rows | Telugu | English (Needs Translation) |
|--------|-----------|--------|----------------------------|
| Instruction Following | 53,766 | 38,011 | 15,755 |
| Question Answering | 25,677 | 25,677 | 0 |
| Summarization | 5,388 | 5,000 | 388 |
| Translation | 5,000 | 5,000 | 0 |
| Knowledge | 2,283 | 0 | 2,283 |
| Conversation | 818 | 0 | 818 |
| Classification | 745 | 0 | 745 |

## Segment Files

- **pilot**: 2,000 rows → `c:\Users\golla\Documents\Projects\adaptionlab hackathon\segments\pilot_2k.jsonl`
- **segment_a_qa_part1**: 20,000 rows → `c:\Users\golla\Documents\Projects\adaptionlab hackathon\segments\segment_a_qa_part1.jsonl`
- **segment_a_qa_part2**: 5,677 rows → `c:\Users\golla\Documents\Projects\adaptionlab hackathon\segments\segment_a_qa_part2.jsonl`
- **segment_b_summarization**: 5,000 rows → `c:\Users\golla\Documents\Projects\adaptionlab hackathon\segments\segment_b_summarization.jsonl`
- **segment_c_instruction_part1**: 20,000 rows → `c:\Users\golla\Documents\Projects\adaptionlab hackathon\segments\segment_c_instruction_part1.jsonl`
- **segment_c_instruction_part2**: 18,011 rows → `c:\Users\golla\Documents\Projects\adaptionlab hackathon\segments\segment_c_instruction_part2.jsonl`
- **segment_d_translation**: 5,000 rows → `c:\Users\golla\Documents\Projects\adaptionlab hackathon\segments\segment_d_translation.jsonl`
- **english_for_translation**: 19,989 rows → `c:\Users\golla\Documents\Projects\adaptionlab hackathon\segments\english_for_translation.jsonl`

## Upload Schedule

| Priority | Segment | Upload Date | Est. Credits |
|----------|---------|-------------|-------------|
| 1 | pilot_2k | Jun 28 | 20 |
| 2 | segment_a_qa | Jun 30 | ~200 |
| 3 | segment_b_summarization | Jun 30 | ~200 |
| 4 | segment_c_instruction | Jul 1 | ~200 |
| 5 | segment_d_translation | Jul 1 | ~200 |

> [!IMPORTANT]
> Submit the **pilot** first (Jun 28) to validate quality before committing to full segments.
> Check win rate on pilot before proceeding.
