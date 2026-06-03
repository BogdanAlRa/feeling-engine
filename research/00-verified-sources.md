# Feeling-Engine, Verified Source Catalog
**Compiled 2026-06-02 from 3 parallel recon agents. Every entry confirmed on a real fetched page. URLs are real. This is the grounded data foundation, not a summary.**

Test feeling for the gold-standard build: **COZY / coziness** (cluster: comfort, warmth, snug, content, safe, hygge).

---

## SECTION 1, Structured datasets & lexicons

### NRC VAD Lexicon v2 (Valence-Arousal-Dominance), TIER 1, pull first
- Access: direct ZIP, no form. https://saifmohammad.com/WebPages/nrc-vad.html
- v2 (March 2025): ~55,000 words, continuous V/A/D. License CC BY-NC-SA 4.0 (non-commercial; commercial via saif.mohammad@nrc-cnrc.gc.ca).
- Format: `word | Valence | Arousal | Dominance`. Also `textdata::lexicon_nrc_vad()` in R.
- Cozy mapping (theory): HIGH valence, LOW arousal, MODERATE-HIGH dominance. Distinguishes cozy from excitement (high arousal) and from helplessness (low dominance). EXACT values require downloading the ZIP, must verify per word at build.

### NRC Emotion Lexicon (EmoLex) v0.92, TIER 1, cozy values CONFIRMED
- Access: `http://saifmohammad.com/WebDocs/Lexicons/NRC-Emotion-Lexicon.zip` or `pip install NRCLex`. Raw TSV mirror: https://github.com/Franck-Dernoncourt/NRC_Emotion_Lexicon
- 14,182 unigrams × (8 emotions + 2 sentiments): anger, anticipation, disgust, fear, joy, sadness, surprise, trust | positive, negative. License: non-commercial research, citation required (Mohammad & Turney 2013).
- **Confirmed cozy-cluster entries (real values):**
  | word | anger | anticip | disgust | fear | joy | neg | pos | sad | surprise | trust |
  |---|---|---|---|---|---|---|---|---|---|---|
  | cozy | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 0 | 0 |
  | comfort | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 0 | 1 |
  | comfortable | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
  | warm | 0 | 1 | 0 | 0 | 1 | 0 | 1 | 0 | 0 | 1 |
  | snug | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 0 | 0 |
  | content | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 0 | 1 |
  - Pattern: cluster = joy + positive. "warm"/"comfort"/"content" additionally carry TRUST (and warm carries ANTICIPATION), a real nuance distinguishing them from bare "cozy". Binary only (no intensity).

### GoEmotions (Google), taxonomy reference; cozy NOT a label
- `load_dataset("google-research-datasets/go_emotions", "simplified")`. Apache 2.0 (most permissive). 58k Reddit comments, 27 labels + neutral. Raw: https://github.com/google-research/google-research/tree/master/goemotions
- 27 labels: admiration, amusement, anger, annoyance, approval, caring, confusion, curiosity, desire, disappointment, disapproval, disgust, embarrassment, excitement, fear, gratitude, grief, joy, love, nervousness, optimism, pride, realization, relief, remorse, sadness, surprise.
- Cozy absent. Closest: joy, relief, caring, love. Use for taxonomy + as a classifier of cozy-adjacent neighbors only.

### EmoBank, VAD sentence corpus (training, not lookup)
- https://github.com/JULIELab/EmoBank . ~10k sentences, VAD 1-5, writer + reader perspectives. CC BY-SA 4.0. Use to train/validate a text→VAD regressor.

### Cowen & Keltner 2017 (PNAS), categorical taxonomy reference
- DOI 10.1073/pnas.1702247114 (paywalled; PubMed https://pubmed.ncbi.nlm.nih.gov/28874542/ ). 853 participants, 2,185 videos.
- 27 categories: admiration, adoration, aesthetic appreciation, amusement, anger, anxiety, awe, awkwardness, boredom, calmness, confusion, craving, disgust, empathic pain, entrancement, excitement, fear, horror, interest, joy, nostalgia, relief, romance, sadness, satisfaction, sexual desire, surprise. **Bridged by continuous gradients** (categories blend; not discrete).
- Cozy NOT a category → lives in the gradient between **calmness + satisfaction**, adjacent to **nostalgia**. Raw data needs author contact (cowen.dev interactive map public).

### Not useful for cozy (logged so we don't re-check)
- ISEAR (7 emotions: anger/sadness/disgust/shame/fear/joy/guilt). DepecheMood (8 news labels). SemEval-2018 Task 1 (11 basic, tweets). WordNet-Affect (synset-level, author-contact required, low value).

---

## SECTION 2, Real human verbatim pipeline (the "how people describe it" data)

### PRIMARY: Arctic Shift API, FREE, no auth, CONFIRMED WORKING LIVE
- Site/docs: https://arctic-shift.photon-reddit.com  /  https://github.com/ArthurHeitmann/arctic_shift (active, releases Mar/Apr 2026). Pushshift successor.
- Tested live, returned real data:
  - Comments: `GET https://arctic-shift.photon-reddit.com/api/comments/search?subreddit=CozyPlaces&body=cozy&limit=100`
  - Posts: `GET .../api/posts/search?subreddit=hygge&query=feel&limit=100`
- Params: subreddit, body (FTS, supports phrases/OR/negation), query (title+selftext), after/before (ISO or "1year"/"3m"), limit 1-100, sort asc/desc. Returns author, body, score, created_utc, permalink, parent_id.
- Throughput: ~100/request, paginate via `after`. Thousands of comments at $0. Soft limit "a couple req/sec." Narrow with after/before if a heavy user causes timeout.

### BACKUP: PRAW (Reddit official), free, OAuth, 100 req/min
- `pip install praw`; register app at reddit.com/prefs/apps. ~500-1000 results/query (Reddit pagination ceiling). Use for current/live posts.

### BACKUP: Apify `trudax/reddit-scraper-lite`, $3.40/1k results
- https://apify.com/trudax/reddit-scraper-lite . Same schema (subreddit, searchTerm, maxItems, sort, date). NOTE: Apify MCP not currently connected to the session, use REST API + token, or connect MCP. Only if Arctic Shift + PRAW exhausted.

### Subreddits (verified)
- r/CozyPlaces ~7.2M (PRIMARY), r/CozyGamers ~374K (quarantine flag, may block scraper). r/hygge exists (count unverified, quarantine flag). Additional cozy-verbatim sources: r/cottagecore, r/SlowLiving, r/softlife. UNVERIFIED/avoid: r/cozyglow, r/comfort (no data).

### Editorial / long-form (qualitative, lower volume)
- Quora threads exist (403 to bots; use Google cache/SerpAPI): "What does cozy look like to you", "definition of cozy / create the feeling".
- aestheticsofjoy.com (Ingrid Fetell Lee), accessible, high-quality editorial on coziness.

### RECOMMENDED verbatim pull (per feeling)
Loop Arctic Shift over [target subreddits] × [phrase queries: "cozy feeling", "feels so cozy", "warm and safe", "makes me feel cozy"], paginate by month → 1-2k comments with provenance, $0.

---

## SECTION 3, Cross-cultural feeling vocabulary (Tim Lomas positive lexicography)
- Project: https://www.drtimlomas.com/lexicography/cm4mi (interactive, not a CSV). Paper: "Towards a positive cross-cultural lexicography…216 untranslatable words", J. Positive Psychology 2016. Full DB ~1,400 words / ~100 languages in book "Translating Happiness" (MIT Press 2019). Cross-checked: JSTOR https://daily.jstor.org/cozy-linguistics-hygge-untranslatable-words/ , Babbel.
- **Cozy-cluster (real definitions):**
  | Word | Language | Meaning / nuance |
  |---|---|---|
  | hygge | Danish | cosiness; convivial joys of home, family, friendship; candlelight, knit wool; safety + stability + comforting controlled conformity |
  | koselig | Norwegian | cosiness; broad everyday use (a koselig evening/place) |
  | mysig / mysa | Swedish | cosy (adj) / to snuggle-be-cosy (verb); warmth + contentment + peace |
  | gezellig | Dutch | SOCIAL cosiness; atmosphere from good company + togetherness |
  | gemütlichkeit | German | cosiness + cheerfulness + good-naturedness; includes the character of people who make it |
  | cwtch | Welsh | a cuddle AND a small safe enclosed space (held in a small safe place) |
  | còsagach | Scottish Gaelic | snug, sheltered, cosy; burrowing into shelter from the elements |
  | **gluggaveður** | **Icelandic** | **"window weather": weather beautiful from inside but harsh outside, warm indoors observing a cold/stormy exterior. = the literal warm-glass-enclosure geometry, named as a feeling.** |
  | kalsarikännit | Finnish | maximum domestic comfort + social withdrawal (home, undressed, no plan to go out) |

---

## SECTION 4, Affective-science frameworks (ground the schema structure)

1. **Appraisal, Scherer SECs.** 5 checks: novelty; intrinsic pleasantness; goal/need conduciveness; coping potential (control/power); norm/self compatibility. (2001: 4 macro-checks, relevance, implication, coping, normative.) Evaluated fast→slow; emotion = the PATTERN across checks. https://www.nature-nurture.org/appraisal-models-scherer-et-al → grounds TRIGGERS.
2. **Appraisal, OCC (1988).** 3 branches: Events vs GOALS (joy/distress, hope/fear, fortunes-of-others); Agents vs STANDARDS (pride/shame, admiration/reproach); Objects vs ATTITUDES (liking/disliking). ~22 types. Cozy ≈ object/attitude (liking) + event well-being. https://psychologyfanatic.com/ortony-clore-and-collins-occ-model-of-emotion/ → grounds TRIGGER TAXONOMY.
3. **Russell Circumplex (1980).** Axes: Valence (X) × Arousal (Y). Cozy = pleasant + low-arousal quadrant (with contented/serene/relaxed/calm). https://psu.pb.unizin.org/psych425/chapter/circumplex-models/ → grounds COORDINATES (2D).
4. **PAD (Mehrabian & Russell 1974).** Pleasure / Arousal / Dominance. Cozy = high-P, low-A, mid-high-D (dominance = feeling the environment is safe/enabling, distinguishes cozy from helpless). Originated in ENVIRONMENTAL psychology (how spaces produce emotion), directly relevant to a built space. https://en.wikipedia.org/wiki/PAD_emotional_state_model → grounds COORDINATES (3D).
5. **Cowen & Keltner (2017).** 27 categories + gradients (see §1). → grounds CATEGORICAL IDENTITY + ADJACENCIES.
6. **Scherer CPM, 5 components:** cognitive appraisal → neurophysiology → motivation/action-tendency → motor expression → subjective feeling. Emotion = synchronized PROCESS, not a state. https://psu.pb.unizin.org/psych425/chapter/component-process-model-cpm/ → grounds EPISODE STRUCTURE.
7. **Frijda, action readiness.** Emotion = change in action readiness. Mappings: fear→flee, anger→confront, joy→approach/connect, sadness→withdraw, love→seek-proximity. **Contentment = quiescence / "satisfied non-action": desire for the situation to continue unchanged** (distinct from sadness-withdrawal). https://pmc.ncbi.nlm.nih.gov/articles/PMC3246364/ → grounds ACTION TENDENCY.
8. **Nummenmaa 2014 (PNAS), bodily maps.** n=701, color body silhouettes. Happiness = whole-body activation; LOVE = near-full-body warmth (head/chest/heart/limbs, "warm pleasurable all over"). Contentment not studied (closest = happiness/love). Figures public: https://emotion.utu.fi/media/ → grounds BODY/PHENOMENOLOGY.
9. **Kövecses, Metaphor and Emotion (2000).** Master: EMOTION IS TEMPERATURE. AFFECTION IS WARMTH (lack = cold); INTIMACY IS CLOSENESS/PHYSICAL PROXIMITY; LOVE IS FIRE (passion, distinct). Warmth (not heat) = comfort/affection. Comfort/security = ENTAILMENTS of warmth+closeness, not standalone metaphors. https://www.cambridge.org/9780521541466 → grounds METAPHOR LAYER.
10. **Williams & Bargh (2008).** Claimed physical warmth → interpersonal warmth. **FAILED REPLICATION** (Lynott et al.; 3-lab N=861; Illinois). Treat behavioral priming as UNRELIABLE. Conceptual warmth↔affection link stands via Kövecses/language only. https://econtent.hogrefe.com/doi/10.1027/1864-9335/a000187 → CAUTION flag, not a load-bearing ground.
