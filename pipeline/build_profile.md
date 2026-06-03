# Build a Feeling Profile for a NEW feeling (the repeatable recipe)

Product-agnostic. Produces a `library/<feeling>/profile.md` to the schema, validated against baseline. Coziness is the worked gold-standard reference; follow its pattern.

## Steps
1. **Define the target.** Name the feeling; list its word-cluster (synonyms/near-words) and its 3-5 NEAREST NEIGHBOR feelings (the ones it gets confused with, these drive §2 and Phase 6). Use Cowen-Keltner's 27 + VAD proximity to pick neighbors.
2. **Lexicon (§1, §6):** `python3 pipeline/pull_lexicons.py --feeling <X> --words "<cluster>"` → real NRC VAD + EmoLex values. Place in circumplex / PAD / Cowen-Keltner.
3. **Verbatims (§3,§4,§6,§7):** set the right subreddits + phrase queries for the feeling, then `python3 pipeline/pull_verbatims.py --feeling <X> --subs a,b,c --queries "q1||q2"`. Target ≥500 with provenance. Then `python3 pipeline/analyze_verbatims.py --feeling <X>` → distilled language (feeling-filtered word/bigram/metaphor/body tallies + top quotes). WATCH for off-target subs polluting raw word-freq (the filter handles quotes; note skews).
4. **Cross-cultural (§8):** look up the feeling's untranslatable cousins (Tim Lomas lexicography); capture real definitions + the nuance/poles each adds. Write `data/cross-cultural.md`.
5. **Depiction (§9,§10):** dispatch agents (film/community, painting/art-history, photography+sonic) with HARD anti-fabrication rules (real fetched sources + URLs only). Organize by the feeling's poles. Write `data/depiction-*.md`.
6. **Frameworks (§3,§4,§5,§7):** map the appraisal pattern (Scherer SECs / OCC), body (Nummenmaa nearest), action tendency (Frijda), metaphors (Kövecses). See research/00-verified-sources.md §4.
7. **Assemble** all 13 sections to `schema/feeling-profile-schema.md`. FULL DATA in §6/§8/§9 (not summaries). Build the provenance appendix. Put the differentiation guard at the TOP (bleed enters in §1/§3/§7, not just §2).
8. **Differentiation pass (Phase 6):** run `schema/differentiation-protocol.md`, one ADVERSARIAL agent PER neighbor (different model = Wittgenstein public criterion), each trying to prove profile elements are neighbor-bleed. Apply fixes until elements are feeling-specific. (Coziness went 5/10 → hardened v2.)
9. **Validate (Phase 7):** blind A/B, generate one artifact for a neutral test product from the profile vs cold-baseline (same model, profile = only difference); independent judge (different model), blind, scores specificity/coherence/feeling-fidelity/cliché-avoidance. Profile MUST win, else fix the schema. Record in `validation/`.
10. **Cache:** the profile is now in `library/<feeling>/` and reused instantly.

## Quick-tier (speed, lower stakes)
§1 + §2 + §3 + §6 + §12 only (lexicon + verbatims + differentiation), skip art/sound. Use when a fast grounded profile is enough; upgrade to full later.
