# Feeling Profile, Schema v1 (the contract)

A **Feeling Profile** is a structured, deeply-grounded model of ONE feeling, built so an AI generates emotional creative FROM the profile instead of from its thin, averaged priors. One feeling = one `library/<feeling>/profile.md` filled to this contract, backed by raw data in `library/<feeling>/data/`.

## Non-negotiable rules
- **Full data, not scaffolding.** Sections 6, 8, 9 embed REAL data (verbatims with permalinks, real word/number tables, named reference scenes with sources). No "e.g." illustrative placeholders standing in for the dataset.
- **Provenance.** Every non-obvious claim traces to a source (URL or framework citation) in the appendix. If it isn't grounded, mark `INFERRED` or `UNVERIFIED`, never fabricate a number, quote, or source.
- **Differentiation first.** The profile is only as strong as Section 2. Any element that would equally fit a neighboring feeling is not specific enough and must be cut or sharpened.
- **Generated artifacts must beat baseline** (validated in Phase 7) or the profile is not done.

---

## The 13 sections

### 1. Identity & coordinates
- **Purpose:** place the feeling precisely in affective space.
- **Contents:** canonical name; word-cluster; Russell valence×arousal quadrant; PAD vector using REAL NRC-VAD numbers (cite values); Cowen-Keltner nearest category(ies) + gradient neighbors; a one-line essence.
- **Grounded in:** Russell circumplex; PAD; NRC-VAD; Cowen-Keltner. **Source:** `data/lexicon.json` + source-catalog §1/§4.
- **Done when:** real V/A/D numbers present for the cluster; nearest Cowen-Keltner categories named.

### 2. Boundary & contrast (DIFFERENTIATION CORE)
- **Purpose:** define what the feeling IS by what it is NOT.
- **Contents:** the 3-5 nearest neighbors it gets confused with, each with the single distinguishing variable (table: neighbor | shares | differs on).
- **Grounded in:** Cowen-Keltner gradients + VAD deltas + the differentiation protocol.
- **Done when:** each neighbor has a crisp, testable distinguisher; survives the Phase 6 adversarial pass.

### 3. Triggers / appraisal
- **Purpose:** the conditions that generate the feeling.
- **Contents:** the Scherer SEC pattern (novelty/pleasantness/goal/coping/norm values that produce it); the OCC branch; the concrete situational triggers observed in the verbatim + depiction data.
- **Grounded in:** Scherer SECs; OCC. **Source:** frameworks §4 + verbatims.
- **Done when:** the appraisal pattern is stated AND ≥5 concrete real-world triggers are listed from data.

### 4. Phenomenology / body
- **Purpose:** what it feels like physically.
- **Contents:** bodily-activation map (Nummenmaa nearest-emotion) + real first-person body language pulled from verbatims (quote them).
- **Grounded in:** Nummenmaa + verbatim corpus.
- **Done when:** ≥5 real bodily descriptions from the corpus, mapped to body regions.

### 5. Action tendency
- **Purpose:** what the feeling makes a person want to DO.
- **Contents:** the Frijda action-readiness state (e.g., cozy = quiescence / prolong / nestle, distinct from withdrawal).
- **Grounded in:** Frijda. **Done when:** the action tendency is named and distinguished from look-alike tendencies.

### 6. The words [FULL DATA]
- **Purpose:** the real language people use, for VO/headline/on-screen text.
- **Contents:** a distilled lexicon (top words, phrases, collocations, intensifiers) AND the raw verbatim corpus reference (`data/verbatims.jsonl`, N items, with permalinks). Include the most articulate real quotes verbatim.
- **Grounded in:** Arctic Shift corpus + NRC. **Done when:** ≥500 corpus items on disk; distilled lexicon + ≥15 quoted verbatims with permalinks.

### 7. The metaphors
- **Purpose:** the cognitive/linguistic structures the feeling is built from.
- **Contents:** the conceptual-metaphor system (from Kövecses) + metaphors actually observed in the verbatims.
- **Grounded in:** Kövecses + corpus extraction. **Done when:** the standard metaphors listed + ≥3 corpus-observed metaphor patterns.

### 8. Cross-cultural variants [FULL DATA]
- **Purpose:** the feeling's full range beyond English.
- **Contents:** the untranslatable cousins with real definitions + the specific nuance each adds + any that name a sub-variant of the feeling.
- **Grounded in:** Lomas lexicography. **Source:** `data/cross-cultural.md`. **Done when:** ≥6 variants with sourced definitions.

### 9. How it looks [FULL DATA]
- **Purpose:** the visual grammar for image/video/scene.
- **Contents:** recurring concrete visual elements; named reference scenes (film/art/photo) WITH sources; the contrast-engine (what opposition makes it legible); the cinematography stack (color temp, light, framing, focus, grade).
- **Grounded in, with a hard SOURCE-TIER RULE:** ASPIRATIONAL references = MASTER craft ONLY: feature cinematography (named DPs/films), fine-art painting, and ART photography (named photographers/series). **Stock / lifestyle / commercial photography is NEVER an aspirational source**: it is the visual median (20 years of commercial slop = the same median-collapse this engine exists to escape; the laugh-test: if people mocked it, it's anti-grounding). Stock appears ONLY as the ANTI-reference: evidence of the cliché/saturation, feeding §12, never the look to emulate. Technique facts (Kelvin, lens, grade) are source-neutral and may come from anywhere. For PRODUCTION, feed real master-reference frames to the image tool; never stock plates. **Source:** `data/depiction-*.md`. **Done when:** ≥10 MASTER-tier sourced references + the must-hit list; ZERO stock refs in the aspire column.

### 10. How it sounds
- **Purpose:** the sonic grammar (video is half audio).
- **Contents:** ambient sounds, tempo, instrumentation, silence/space, the diegetic signature.
- **Grounded in:** sound-design corpus + verbatim sound mentions. **Done when:** the sonic signature is specified with sources.

### 11. POV / demographic & cultural variance
- **Purpose:** how the feeling shifts by who feels it.
- **Contents:** variance by age/gender/role/culture; the distinct POVs (a client coziness build is one worked instance).
- **Grounded in:** persona work + cross-cultural data. **Done when:** ≥4 distinct POVs, each psychologically differentiated.

### 12. Clichés to kill
- **Purpose:** block the median depiction the AI defaults to.
- **Contents:** the forbidden over-used depictions + saturated ad tropes for this feeling.
- **Grounded in:** adversarial critique + ad-library saturation. **Done when:** ≥8 named clichés with the reason each is dead.

### 13. Application / persuasion notes
- **Purpose:** how to deploy the feeling in creative.
- **Contents:** how it's been sold (brands/campaigns), the ethical line (no manipulation into negative-prime), the generation levers (which elements for which product/format).
- **Grounded in:** ad-library + case studies. **Done when:** levers stated + ethical boundary noted.

### 14. Era & cohort expression (the TEMPORAL SKIN)
- **Purpose:** the same feeling is *expressed* differently across eras and generations even when its core is stable. A feeling = a stable CORE (§1-§5: coordinates, boundary, appraisal, body, action-tendency, roughly time-invariant) + a variable SKIN (§6/§9/§10 words/looks/sounds + §11 POV, indexed by culture AND era/cohort). The wool-blanket-and-hearth coziness is *one era's skin*, not the feeling.
- **Contents:** how the feeling's OBJECTS / aesthetics / rituals / language shift by ERA (e.g. 1960s → 1990s → 2010s → 2020s) and by COHORT. Two rules: **formative imprint**, a person carries the expression-vocabulary of the era they came of age in (a 75-yo's cozy ≈ 1960s-70s; a 30-yo's ≈ 2000s-2010s); **revival ≠ original**, a younger cohort readopting an old skin (Gen-Z cottagecore reviving wool/cottage) MEANS something different (curated/ironic aesthetic vs lived memory).
- **Grounded in:** trend/era research + cohort data + the corpus tagged by sub-era/sub-community (e.g. r/CozyGamers = a younger cozy skin, not noise).
- **Done when:** ≥3 era/cohort expression-variants mapped with their distinct objects + language, AND the model's DEFAULT-SKEW named (which single era's iconography is masquerading as "timeless", for cozy, the mid-century/2016-hygge wool+candle+hearth).
- **Tag §6/§9/§10 by era** where it matters: distilled words, visual must-hits, and sonic palette all have era/cohort variants.

### Provenance appendix
Every claim → source URL or framework citation. UNVERIFIED/INFERRED items flagged.

---

## Filling a profile for a NEW feeling
Run `pipeline/build_profile.md`: pull lexicons (§1/§6) → pull verbatims (§3/§4/§6/§7) → cross-cultural (§8) → depiction agents (§9/§10) → synthesize all 13 → differentiation pass (§2, Phase 6) → validate vs baseline (Phase 7) → cache. Quick-tier (optional, future): §1+§2+§3+§6+§12 only, skip art/sound, for speed.
