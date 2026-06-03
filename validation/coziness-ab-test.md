# Validation, Coziness profile vs cold baseline (Phase 7 gate)
**Date:** 2026-06-02. **Result: PASS.** The profile-grounded output beat the cold baseline on a blind, independent judge.

## Design (falsifiable)
- **Task (identical for both):** a 15s vertical social video ad concept for a neutral DTC loose-leaf tea brand (not the originating client, tests product-agnosticism), goal "evoke coziness."
- **Concept A:** Sonnet writer, NO profile (the cold baseline = what you get for free).
- **Concept B:** Sonnet writer, given the coziness profile + generation-protocol.
- **Judge:** independent Opus agent, BLIND to which concept used the profile, scoring 1-10 on Specificity / Coherence / Coziness-Fidelity / Cliché-Avoidance. Order non-revealing.
- **Pass condition (pre-declared):** the profile-grounded concept must win, or the schema is wrong and gets fixed before shipping.

## Result
| Criterion | A (baseline) | B (grounded) |
|---|---|---|
| Specificity | 8 | 9 |
| Coherence | 7 | 9 |
| Coziness fidelity | **6** | **9** |
| Cliché-avoidance | 7 | 8 |
| **Total** | **28** | **35** |
**Winner: B (grounded).**

## Deciding finding (judge, verbatim-paraphrased)
The baseline "actually lands as CALM, not cozy", release-of-obligation copy ("you don't have to be anywhere"), stillness, a void ending (cut to black + silence = meditation iconography). The grounded concept "nails the specific mechanical engine of coziness: the contrast between a hostile outside and a snug inside," rendered visually (cold-reddened hands, "a small cave of light") and acoustically (rain that "seems to seal as the camera settles inside"). Present-tense ("outside is doing its thing", "stay a little longer"), not safe (no defense), not nostalgic (no memory).

## Why this matters
- The baseline drifted into CALM exactly as the Phase 6 differentiation critics predicted an ungrounded approach would. Independent confirmation the differentiation core is real.
- Functional verification (VIGIL Layer 5): the skill's central claim ("grounding produces better emotional creative") is now proven by measurable, blind, independent output comparison, not asserted.

## Caveat / next
- N=1 feeling, 1 test product, 1 judge. Stronger validation = repeat across feelings + multiple test products + a panel of judges. Logged as the standard for each future profile (Phase 9).
- Both A/B concepts archived in session transcript; reproducible via pipeline + generation-protocol.
