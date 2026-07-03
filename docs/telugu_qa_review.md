# Telugu QA Dataset Review (100 Samples)

Review of 100 question-answering samples for translation errors, spelling mistakes, awkward wording, and factual mismatches.

---

## Summary of Recurring Errors

| Error Type | Count | Severity |
|---|---|---|
| Spelling mistakes / typos | 15+ | High — directly affects quality |
| Incomplete or garbled words | 3 | High — unintelligible output |
| Awkward/unnatural phrasing | 4 | Medium — readable but not native |
| Spacing errors | 2 | Low — cosmetic |
| Headline content mismatch | 2 | Medium — loses key information |

---

## Detailed Findings by Sample

### Spelling Mistakes / Typos

| Sample | Current | Correct | Notes |
|---|---|---|---|
| 2 | మీడియం-**వవర్** | మీడియం-**పవర్** | Transliteration error in input |
| 3 | ఊర**ాట** | ఊర**ట** | Missing 'ం' sound — "relief" not "activity" |
| 35 | చేసు**తున్నా**మని | చేస్**తున్నా**మని | Extra 'ఉ' character |
| 35 | పూర్తి**స్టాయి** | పూర్తి**స్థాయి** | Wrong conjunct — "stage" not "style" |
| 36 | కల్గు**తంద**ని | కలు**గుతుంద**ని | Multiple character errors |
| 44 | **పందర్భ**ంగా | **సందర్భ**ంగా | Wrong word — " occasion" not "occasion" |
| 68 | దిగ**జార**ను | దిగ**జార**ను | "దిగజారను" should be "దిగజారను" (అ not ఆ) |
| 81 | జంగా**ని** | జంగా **కృష్ణమూర్తిని** | Name truncated — lost surname |
| 82 | పరి**థి**లొ**ని** | పరి**ధి**లో**ని** | Two errors: 'థ' → 'ధ', 'లొ' → 'లో' |
| 82 | **అద్య**క్షుడు | **అధ్య**క్షుడు | Missing 'హ' |
| 82 | చేస్తార**న్నారు** | చేస్తార**ని** | Wrong ending — indirect speech requires 'ని' |
| 86 | **రి**ని | **వా**రిని | Incomplete word — missing 'వా' |

### Incomplete or Garbled Words

| Sample | Current | Suggested Fix | Notes |
|---|---|---|---|
| 5 | రాష్ట్ర**పాల్** | Verify name — possibly "రాష్ట్రపాలకుడు" or a person's name | Word truncated, unclear meaning |
| 68 | దిగజార**ను** | "దిగజారను" or "దిగజారకుండా" | Possible typo in negation |
| 86 | రిని దుబాయ్ నుంచి | వారిని దుబాయ్ నుంచి | First word garbled |

### Spacing Errors

| Sample | Current | Correct |
|---|---|---|
| 10 | ఈవీఎం **ల** | ఈవీఎం**ల** |
| 10 | ట్యాంపరింగ్ (used inconsistently) | టాంపరింగ్ (standardize) |

### Headline / Output Mismatches

| Sample | Issue | Detail |
|---|---|---|
| 3 | Headline spelling | "ఊరాట" is not a valid Telugu word — should be "ఊరట" (relief) |
| 81 | Name loss | Headline says "జంగాని" but input refers to "జంగా కృష్ణమూర్తి" — surname dropped |

### Awkward but Understandable Phrasing

| Sample | Current | Suggested | Why |
|---|---|---|---|
| 10 | ట్యాంపరింగ్ అనేది ఆధారం లేని ఆరోపణ | టాంపరింగ్ అనేది ఆధారం లేని ఆరోపణ | 'ట్యాం' vs 'టాం' — standardize |
| 10 | విమానంలో ఎదో టాంపరింగ్ | విమానంలో ఏదో టాంపరింగ్ | 'ఎదో' → 'ఏదో' (question word) |
| 36 | అస్తమా. దగ్గు ఉన్నవారు | అస్తమా, దగ్గు ఉన్నవారు | Period should be comma |
| 36 | పార్కు నిర్మాణ పనులు తుదిదశకు చేర**కుంద**న్నారు | చేర**ింద**న్నారు | Wrong verb form |

---

## QA Pair Accuracy Check

All QA pairs where input contains factual data were verified against the output:

| Sample | Question | Output | Match? |
|---|---|---|---|
| 1 | చక్రాయపేట జనాభా | 5610 | ✓ |
| 2 | అయస్కాంతాలు ఎన్ని రకాలు | మూడు | ✓ |
| 7 | కొకరజాడ జనాభా | 2865 | ✓ |
| 15 | తిల్లపూడి విస్తీర్ణత | 509 హెక్టార్ల | ✓ |
| 16 | స్థూల ఆర్థిక శాస్త్రపు పితామహుడు | జాన్ మేనార్డ్ కీన్స్ | ✓ |
| 17 | నువ్వుల ఎత్తు | 2-5 అడుగుల | ✓ |
| 18 | చనుగొండ్ల విస్తీర్ణం | 3442 హెక్టార్ల | ✓ |
| 20 | అబ్దుల్లాపూర్‌మెట్ గ్రామాలు | ముప్పైఐదు | ✓ |
| 23 | కార్బోహైడ్రేటులు ఎక్కువ ఆహారం | బంగాళదుంప | ✓ |
| 27 | ఈశ్వర చంద్ర జననం | సెప్టెంబరు 26, 1820 | ✓ |
| 31 | నాగర్‌కర్నూల్ మండలాలు | 20 | ✓ |
| 42 | షాజహాన్ ప్రేమకి చిహ్నం | తాజ్ మహల్ | ✓ |
| 49 | మెదడు బరువు | 1350 గ్రాములు | ✓ |
| 63 | బైరం ఖాన్ జన్మస్థలం | సెంట్రల్ ఆసియా, బాదాఖ్షాన్ | ✓ |
| 64 | లాంకషైర్ బాయిలరు పొడవు | 9-10 మీటర్ల | ✓ |
| 66 | లార్డ్స్ నిర్మాణ కాలం | 1787-1814 | ✓ |
| 71 | పక్షములు ఎన్ని | రెండు | ✓ |
| 72 | ఖర్జూరం ఎక్కువ దేశం | ఈజిప్టు | ✓ |
| 73 | ఒరిస్సా రాజధాని | భువనేశ్వర్ | ✓ |
| 77 | శ్రీరాముడు వనవాసం | 14 ఏండ్ల | ✓ |
| 87 | అరిస్టాటిల్ మరణం | క్రీ.పూ. 322 | ✓ |
| 96 | ప్రధాన పంట | వరి, చెరకు, కొబ్బరి, వేరుశనగ, మామిడి | ✓ |

All 22 verified QA pairs are factually accurate.

---

## Top Priority Fixes

1. **Sample 82** — 4+ spelling errors in one article ("పరిథిలొని", "అద్యక్షుడు", "చేస్తారన్నారు"). This is the worst sample.

2. **Sample 81** — Name truncated in headline: "జంగాని" loses the surname "కృష్ణమూర్తి".

3. **Sample 35** — Multiple errors: "చేసుతున్నామని", "పూర్తిస్టాయి".

4. **Sample 36** — "కల్గుతందని" (should be "కలుగుతుందని"), "తుదిదశకు చేరకుందన్నారు" (should be "చేరిందన్నారు").

5. **Sample 3** — Headline "ఊరాట" is not a real word — should be "ఊరట".

---

## Recurring Patterns to Address in Data Pipeline

| Pattern | Recommendation |
|---|---|
| Telugu conjunct consonant errors (స్టాయి, పరిథి) | Add post-processing spell-check for common conjunct mistakes |
| Name truncation in headlines | Validate that person names are complete before generating headlines |
| Inconsistent transliteration of English words (ట్యాంపరింగ్ vs టాంపరింగ్) | Build a glossary of standard transliterations |
| Spurious periods inside sentences (అస్తమా. దగ్గు) | Regex filter for periods not at sentence boundaries |
| 'ఎదో' vs 'ఏదో' confusion | Add grammar rule for interrogative pronouns |
