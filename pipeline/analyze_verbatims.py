#!/usr/bin/env python3
"""Distill a verbatim corpus into profile language data. Stdlib only.

Reads library/<feeling>/data/verbatims.jsonl and writes distilled.json plus a
printed summary: top content words, bigrams, sensory/emotion/metaphor tallies,
and the most feeling-rich quotes (first-person + multiple cues) with provenance.
Applies a feeling-language filter so off-topic promo comments don't skew the lexicon.

Usage: python3 analyze_verbatims.py --feeling coziness
"""
import sys
import os
import re
import json
from collections import Counter

SKILL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

STOP = set((
    "a an the and or but if then so to of in on at for with from by as is are was were be been "
    "being it its this that these those i you he she we they me my your our their him her them his "
    "hers also just really very much too do does did have has had what which who when where why how "
    "all any can will would could should there here out up down off over under into about more most "
    "some such own same other than only get got like one two im dont cant thats its theres youre "
    "theyre ive id ill youll were not no yes s t m re ve ll d ok okay even still way lot make makes "
    "made want see look looks looking go going know think people thing things really good nice love"
).split())

SENSORY = ["warm", "warmth", "soft", "snug", "blanket", "blankets", "fire", "fireplace", "candle",
           "candles", "tea", "coffee", "rain", "sunlight", "wood", "curl", "curled", "nestle",
           "wrapped", "sink", "hug", "cuddle", "cuddled", "pillow", "wool", "knit", "socks",
           "fuzzy", "glow", "crackle", "lamp", "duvet", "hot", "soup"]
EMOTION = ["cozy", "cosy", "comfort", "comfortable", "comforting", "safe", "secure", "calm",
           "relax", "relaxed", "relaxing", "peace", "peaceful", "content", "happy", "home",
           "homey", "homely", "serene", "quiet", "soothing", "nostalgic", "warmth"]
METAPHOR = ["like a", "feels like", "feel like", "as if", "a hug", "warm hug", "like home",
            "wrapped in", "like being", "cocoon", "nest", "burrow", "embrace"]
FIRST = ("i ", "i'", "my ", "me ", "we ", "us ", "our ")
PROMO = ("wishlist", "steam", "my game", "indie", "developer", " dev ", "trailer", "demo",
         "discord", "link in", "release date", "kickstarter", "pre-order", "preorder", "patreon")

WORD_RE = re.compile(r"[a-z']+")


def arg(flag, default=None):
    return sys.argv[sys.argv.index(flag) + 1] if flag in sys.argv else default


def words(text):
    return [w for w in WORD_RE.findall(text.lower()) if len(w) > 2 and w not in STOP]


def main():
    feeling = arg("--feeling", "coziness")
    data_dir = os.path.join(SKILL, "library", feeling, "data")
    path = os.path.join(data_dir, "verbatims.jsonl")
    rows = []
    with open(path) as f:
        for line in f:
            line = line.strip()
            if line:
                rows.append(json.loads(line))

    uni = Counter()
    bi = Counter()
    sens = Counter()
    emo = Counter()
    meta = Counter()
    scored = []

    for r in rows:
        body = (r.get("body") or "")
        low = body.lower()
        toks = words(body)
        uni.update(toks)
        bi.update([f"{toks[i]} {toks[i+1]}" for i in range(len(toks) - 1)])
        for w in SENSORY:
            if w in low:
                sens[w] += 1
        for w in EMOTION:
            if w in low:
                emo[w] += 1
        for m in METAPHOR:
            if m in low:
                meta[m] += 1
        # feeling-rich quote scoring
        if any(p in low for p in PROMO):
            continue
        if not (40 <= len(body) <= 360):
            continue
        s_cues = sum(1 for w in SENSORY if w in low)
        e_cues = sum(1 for w in EMOTION if w in low)
        fp = 2 if any(low.startswith(p) or (" " + p) in (" " + low) for p in FIRST) else 0
        score = s_cues + e_cues + fp
        if score >= 4:
            scored.append((score, r))

    scored.sort(key=lambda x: x[0], reverse=True)
    top_quotes = []
    seen = set()
    for s, r in scored:
        key = (r.get("body") or "")[:60]
        if key in seen:
            continue
        seen.add(key)
        top_quotes.append({"score": s, "subreddit": r.get("subreddit"),
                           "body": r.get("body"), "permalink": r.get("permalink")})
        if len(top_quotes) >= 25:
            break

    out = {
        "n_comments": len(rows),
        "top_words": uni.most_common(45),
        "top_bigrams": [b for b in bi.most_common(40) if bi[b[0]] > 2][:30],
        "sensory": sens.most_common(),
        "emotion": emo.most_common(),
        "metaphor": meta.most_common(),
        "top_quotes": top_quotes,
    }
    with open(os.path.join(data_dir, "distilled.json"), "w") as f:
        json.dump(out, f, indent=2, ensure_ascii=False)

    print(f"[distill] {feeling}: {len(rows)} comments analyzed")
    print("\nTOP CONTENT WORDS:")
    print("  " + ", ".join(f"{w}({c})" for w, c in uni.most_common(40)))
    print("\nTOP BIGRAMS:")
    print("  " + ", ".join(f"{b}({c})" for b, c in bi.most_common(25)))
    print("\nSENSORY tally:", dict(sens.most_common(20)))
    print("\nEMOTION tally:", dict(emo.most_common(20)))
    print("\nMETAPHOR cues:", dict(meta.most_common()))
    print(f"\nTOP FEELING-RICH QUOTES ({len(top_quotes)}):")
    for q in top_quotes[:14]:
        print(f"  [{q['score']} r/{q['subreddit']}] {q['body'][:200]!r}")
    print(f"\nsaved -> {os.path.join(data_dir, 'distilled.json')}")


if __name__ == "__main__":
    main()
