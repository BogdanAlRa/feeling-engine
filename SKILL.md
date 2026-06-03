---
name: feeling-engine
description: Use when creating ANY creative artifact that must evoke a specific FEELING or emotion, ad, video script, scene, headline, body copy, image/video brief, campaign, landing page mood. Grounds the feeling in a deeply-researched, structured profile (real human language from corpora, cross-cultural vocabulary, film/art/photo/sonic depiction, affective science) and generates FROM that profile instead of from generic priors, differentiating the target feeling from its neighbors (so "cozy" doesn't drift into calm/safe/nostalgia) and blocking clichés. Trigger whenever a brief names a feeling to convey (cozy, communion, awe, nostalgia, freedom, sanctuary, pride, etc.) for any product or brand. Upstream of copy-engine / creative-director / lp-senate: it produces the grounded feeling those consume.
---

# Feeling-Engine

An AI's default emotional output collapses to the median (cliché) and bleeds across neighboring feelings, because training data stores emotion at the label level, not as grounded, decomposed structure. This skill fixes that: it builds (or retrieves) a **Feeling Profile**, a feeling decomposed into 13 dimensions, each grounded in real evidence, and generates from it. Validated: a profile-grounded ad beat the cold baseline on a blind independent judge, winning decisively on feeling-fidelity (`validation/coziness-ab-test.md`).

## When invoked
1. **Identify the feeling(s)** the brief needs (e.g. "make this cozy", "a film about communion").
2. **Retrieve or build the profile:**
   - If `library/<feeling>/profile.md` exists → load it.
   - If not → run `pipeline/build_profile.md` (the repeatable recipe: lexicons → verbatims → cross-cultural → depiction → frameworks → assemble → differentiate → validate → cache). Full build for a reusable feeling; quick-tier for one-off/low-stakes.
3. **Generate** via `schema/generation-protocol.md`: pick the feeling's POLE first; select grounded elements that fit the product's REAL truth; deploy the contrast-engine; use the hero gesture/anchor; differentiate from named neighbors; block the cliché list; positive-presence only.
4. **Self-check before delivering** against the profile's §2 (differentiation) and §12 (clichés). Every concrete choice should trace to a profile element; ungrounded choices are guesses, replace or justify.

## What's here
- `schema/feeling-profile-schema.md`, the 13-section contract every profile fills (grounded in Scherer/OCC, Russell/PAD, Cowen-Keltner, Frijda, Nummenmaa, Kövecses).
- `schema/differentiation-protocol.md`, the adversarial neighbor-contrast + anti-cliché pass (separate critic per neighbor = no self-verification).
- `schema/generation-protocol.md`, how to consume a profile to produce creative.
- `pipeline/`, `pull_lexicons.py` (NRC VAD/EmoLex), `pull_verbatims.py` (Arctic Shift, free), `analyze_verbatims.py` (distill), `build_profile.md` (recipe).
- `library/<feeling>/`, cached profiles + raw data. **Built: coziness, freedom, communion, sanctuary, awe.** Validated vs baseline (blind): coziness, freedom (3-judge), awe.
- `research/00-verified-sources.md`, the verified data-source catalog (datasets, corpora, frameworks, access methods).
- `validation/`, the baseline-beat proof per feeling.

## Principles
- **Full data, not scaffolding**, profiles embed real verbatims/numbers/refs with provenance, never illustrative placeholders.
- **Differentiation is the core**, a feeling is defined by what it is NOT; an element that fits a neighbor is too generic.
- **Validate, don't assert**, a profile isn't done until a blind judge confirms it beats the cold baseline.
- **Poles before generation**, most feelings have internal poles (coziness: social/solitary/threshold); pick one, never average (averaging = cliché).

## Status / roadmap
- **5 profiles built:** coziness, freedom, communion, sanctuary, awe (cover a premium outdoor-living palette + general high-reuse).
- **3 validated vs cold baseline, blind, all wins:** coziness 35-28; freedom ~36-21 (3-judge unanimous, grounded handicapped); awe 36-26 (vs a strong baseline). The grounding-beats-baseline claim holds across sensory / agency / transcendent feelings, product types, and single+panel judging.
- **Engine confirmed.** Each profile carries a differentiation core + cliché list + depiction layers; validation records in `validation/`.
- Next options: more feelings (pride, longing, joy, resolve...) via `build_profile.md`; backfill deferred §6 corpora for communion/sanctuary/awe; or human/in-market validation tier.
