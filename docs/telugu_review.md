# Telugu Dataset Review

Review of 10 samples from the Telugu instruction-tuning dataset for grammatical correctness, natural phrasing, spelling, and awkward literal translations.

---

## Sample 1 — Recipe (Vegetable Fried Rice)

**Prompt:** "వెజిటబుల్ ఫ్రైడ్ రైస్" కోసం ఈ రెసిపీని శాకాహారి వెర్షన్గా మార్చండి.

| # | Issue | Current | Suggested |
|---|---|---|---|
| 1 | Garlic quantity hallucinated | "వెల్లుల్లి రెబ్బలు 2 కప్పులు" (2 cups) | "వెల్లుల్లి రెబ్బలు 2" (2 cloves) — matches input |
| 2 | Rice quantity swapped with soya sauce | "వండిన వైట్ రైస్ 2 టేబుల్ స్పూన్లు" | "వండిన వైట్ రైస్ 2 కప్పులు" — matches input |
| 3 | Eggs silently dropped | Input lists 2 eggs, output omits them without explanation | Mention eggs are removed for the vegetarian version |

---

## Sample 2 — Data Backup

**Prompt:** డేటాను బ్యాకప్ చేయడం ఎందుకు ముఖ్యమో వివరించండి.

| # | Issue | Current | Suggested |
|---|---|---|---|
| 1 | Grammar error — verb form | "కలిగి **ఉందని**" | "కలిగి **ఉంటుందని**" |
| 2 | Awkward transliteration | "యాక్సిడెంటల్ డిలీట్" | "యాదృచ్ఛిక తొలగింపు" or "ఆకస్మిక తొలగింపు" |
| 3 | Garbled word | "పునరుద్ధరించాల్సిన" (not a real word) | "పునరుద్ధరణ" (recovery) |
| 4 | Wrong word choice | "సంపన్న వినియోగదారు అనుభవాన్ని" ("సంపన్న" = wealthy) | "సమృద్ధమైన వినియోగదారు అనుభవాన్ని" or "ఆకర్షణీయమైన" |

---

## Sample 3 — API Explanation

**Prompt:** ఏపీఐ అంటే ఏమిటో వివరించండి.

| # | Issue | Current | Suggested |
|---|---|---|---|
| 1 | Over-Sanskritized | "సద్వినియోగం చేసుకోగల" | "సమర్థంగా ఉపయోగించుకోగల" |
| 2 | Odd metaphor for API | "అనువాదకుడిగా" (as a translator) | "మధ్యవర్తిగా" (as an intermediary) or "సంధానకుడిగా" (as a connector) |

---

## Sample 4 — Sales Proposal

**Prompt:** అమ్మకాలను పెంచడానికి వ్యాపార ప్రతిపాదనను రూపొందించండి.

| # | Issue | Current | Suggested |
|---|---|---|---|
| 1 | Literal translation of "drive" | "మీ వృద్ధిని నడిపించడానికి" | "మీ వృద్ధికి దోహదపడటానికి" or "మీ వృద్ధిని సాధించడానికి" |
| 2 | Excessive English loanwords | "పిపిసి అడ్వర్టైజింగ్", "ఎస్ఇఓ", "లాయల్టీ ప్రోగ్రామ్ లు", "సోర్సింగ్" | Use Telugu equivalents where possible: "సందేశ ప్రచారం", "శోధన ఆప్టిమైజేషన్" (acceptable), "విశ్వాస కార్యక్రమాలు", "సమకూర్చడం" |

---

## Sample 5 — Presentation Tips

**Prompt:** సమర్థవంతమైన ప్రజంటేషన్ లు ఇవ్వడం కొరకు చిట్కాల జాబితాను రూపొందించండి.

| # | Issue | Current | Suggested |
|---|---|---|---|
| 1 | Non-standard verb | "మీ ప్రజంటేషన్ ను **గేర్** చేయడానికి" | "మీ ప్రజెంటేషన్‌ను **సర్దుపట్టడానికి**" or "అనుగుణంగా మార్చడానికి" |
| 2 | Wrong word for anecdotes | "**ఉపకథలు**, గణాంకాలు లేదా ఆశ్చర్యకరమైన వాస్తవాలతో" | "ఉప**కథలు**" means parables/sub-stories. Use "**కథాంశాలు**" or "**సంఘటనలు**" |
| 3 | Awkward eye contact phrase | "**మంచి కంటి పరిచయం**" | "**కళ్ళ సంపర్కం**" or "**చూపు సంపర్కం**" |

---

## Sample 6 — Travel Software

**Prompt:** సెలవుల్లో మీతో తీసుకెళ్లడానికి అవసరమైన సాఫ్ట్ వేర్ ల జాబితాను అభివృద్ధి చేయండి.

| # | Issue | Current | Suggested |
|---|---|---|---|
| 1 | Redundant word | "**ప్రయాణ ప్రయాణాలు**" | "**ప్రయాణ పత్రాలు**" (travel documents) |
| 2 | Unnatural transliteration | "**డౌన్టైమ్లో**" | "**విశ్రాంతి సమయంలో**" or "**ఖాళీ సమయంలో**" |
| 3 | Mismatched header and description | "వాతావరణం: స్థానిక **సమాచారం** గురించి" | "వాతావరణం: స్థానిక **వాతావరణ సమాచారం** గురించి" |

---

## Sample 7 — API Method for Message Count

**Prompt:** గడిచిన 30 రోజుల్లో ఒక యూజర్ పంపిన సందేశాల సంఖ్యను పొందడం కొరకు మీరు ఏ API పద్ధతిని ఉపయోగిస్తారు?

| # | Issue | Current | Suggested |
|---|---|---|---|
| 1 | Fake API method names | "సంభాషణలు.చరిత్ర", "యూజర్.సందేశాలు.జాబితా" | Use real method names: `conversations.history`, `users.messages.list` — or note these are illustrative examples |
| 2 | Inconsistent transliteration | "ఎపిఐ" vs "ఏపీఐ" | Standardize to one form throughout |

---

## Sample 8 — Parallel/Perpendicular Lines

**Prompt:** పంక్తులను పరిగణనలోకి తీసుకోండి... ఎన్ని జతలు బాగున్నాయి?

| # | Issue | Current | Suggested |
|---|---|---|---|
| 1 | Wrong terminology for negative reciprocal | "ప్రతికూల పరస్పర చర్యలైన వాలులు" | "ఋణాత్మక ప్రతిలోమ వాలులు" or explain: "వాలుల లబ్దం −1 అయ్యేలా" |
| 2 | Wrong word for perpendicular | "ప్రతికూల **రేఖలు**" (negative lines) | "**లంబ రేఖలు**" (perpendicular lines) — used correctly elsewhere in the same output |

---

## Sample 9 — Classroom Rules

**Prompt:** స్కూలు తరగతి గదిలో పాటించాల్సిన నియమాల జాబితాను రూపొందించండి.

| # | Issue | Current | Suggested |
|---|---|---|---|
| 1 | Incomplete phrase | "మీ తరువాత శుభ్రం చేయండి" | "మీ తర్వాత **చోటును** శుభ్రం చేయండి" |
| 2 | Redundant repetition | "మీ **ఆలోచనలు** మరియు **ఆలోచనలను**" | "మీ **ఆలోచనలు** మరియు **అభిప్రాయాలను**" |

---

## Sample 10 — Movie Idea

**Prompt:** సినిమా కోసం ఓ ఐడియా వచ్చింది.

| # | Issue | Current | Suggested |
|---|---|---|---|
| 1 | Awkward phrasing | "ప్రదేశాల **దర్శనాలు**" (visions of places) | "ప్రదేశాల **సందర్శనలు**" or "ప్రదేశాల **చిత్రాలు**" |
| 2 | Unnatural word choice | "**మునుపెన్నడూ** చూడని" | "**ఎన్నడూ** చూడని" or "**గతంలో ఎన్నడూ** చూడని" |
| 3 | Inconsistent language mixing | Title: "ప్రతిధ్వనులు" (Telugu) vs body: "ఎకోస్ ఇన్ టైమ్" (English) | Pick one language for the title and be consistent |

---

## Recurring Patterns

| Pattern | Frequency | Recommendation |
|---|---|---|
| Incorrect units/quantities | 1 sample | Validate numerics against input before generation |
| Awkward literal translations from English | 4 samples | Use natural Telugu collocations (కళ్ళ సంపర్కం, సర్దుపట్టడం, దోహదపడటం) |
| Redundant phrasing | 2 samples | Deduplicate: ప్రయాణ ప్రయాణాలు → ప్రయాణ పత్రాలు, ఆలోచనలు మరియు ఆలోచనలు → ఆలోచనలు మరియు అభిప్రాయాలు |
| Over-transliteration of English | 3 samples | Prefer Telugu equivalents where they exist (యాదృచ్ఛిక తొలగింపు > యాక్సిడెంటల్ డిలీట్) |
| Inconsistent transliteration | 1 sample | Standardize casing (ఏపీఐ everywhere, not ఎపిఐ) |
| Hallucinated content not in input | 1 sample | Ground output strictly in input data |
| Wrong word choice / false friends | 3 samples | Verify semantic fit: సంపన్న ≠ rich/experience, ప్రతికూల ≠ perpendicular |
