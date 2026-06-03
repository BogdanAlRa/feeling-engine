#!/usr/bin/env python3
"""Pull real verbatims for a feeling from Arctic Shift (Pushshift successor).

Stdlib only, free, no auth. Saves library/<feeling>/data/verbatims.jsonl with
full provenance (id, subreddit, query, body, author, score, created_utc, permalink).

Usage:
  python3 pull_verbatims.py --feeling coziness [--target 1500]

For a new feeling, pass --subs a,b,c and --queries "q1||q2||q3".

Note: Arctic Shift returns created_utc as a FLOAT; the `before` pagination
parameter must be an INT epoch or the API returns 4xx. We cast accordingly.
"""
import sys
import os
import json
import time
import urllib.request
import urllib.parse

SKILL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://arctic-shift.photon-reddit.com/api/comments/search"

DEFAULT_SUBS = ["CozyPlaces", "hygge", "cottagecore", "SlowLiving", "CozyGamers"]
DEFAULT_QUERIES = ["cozy feeling", "feels so cozy", "makes me feel cozy", "warm and safe",
                   "curled up", "so cozy", "feels like home", "worlds away"]
PAGES_PER = 3       # pages per (subreddit, query)
SLEEP = 0.7         # polite (~1.4 req/s)
MIN_LEN = 15
SAFETY_CAP = 4000


def arg(flag, default=None):
    return sys.argv[sys.argv.index(flag) + 1] if flag in sys.argv else default


def fetch(params, retries=2):
    url = BASE + "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"User-Agent": "feeling-engine/1.0"})
    last = None
    for attempt in range(retries + 1):
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.load(r)
        except Exception as e:
            last = e
            time.sleep(1.0 + attempt)
    raise last


def main():
    feeling = arg("--feeling", "coziness")
    target = int(arg("--target", "1500"))
    subs = (arg("--subs") or ",".join(DEFAULT_SUBS)).split(",")
    queries = (arg("--queries") or "||".join(DEFAULT_QUERIES)).split("||")

    data_dir = os.path.join(SKILL, "library", feeling, "data")
    os.makedirs(data_dir, exist_ok=True)
    out_path = os.path.join(data_dir, "verbatims.jsonl")

    seen = set()
    rows = []
    tally = {}
    print(f"[verbatims] feeling={feeling} target={target} subs={subs}")

    for sub in subs:
        for q in queries:
            before = None
            for _ in range(PAGES_PER):
                params = {"subreddit": sub, "body": q, "limit": 100, "sort": "desc"}
                if before is not None:
                    params["before"] = before
                try:
                    d = fetch(params)
                except Exception as e:
                    print(f"  warn {sub}/{q!r}: {type(e).__name__} {getattr(e,'code','')}")
                    break
                items = d.get("data", []) if isinstance(d, dict) else d
                if not items:
                    break
                new = 0
                oldest = None
                for it in items:
                    cu = it.get("created_utc")
                    if cu is not None:
                        oldest = cu if oldest is None else min(oldest, cu)
                    cid = it.get("id") or it.get("_id")
                    body = (it.get("body") or "").strip()
                    if not cid or cid in seen or len(body) < MIN_LEN or body == "[deleted]":
                        continue
                    seen.add(cid)
                    new += 1
                    perm = it.get("permalink")
                    if perm and perm.startswith("/"):
                        perm = "https://reddit.com" + perm
                    rows.append({
                        "id": cid, "subreddit": it.get("subreddit", sub), "query": q,
                        "body": body, "author": it.get("author"), "score": it.get("score"),
                        "created_utc": cu, "permalink": perm,
                    })
                    tally[sub] = tally.get(sub, 0) + 1
                # paginate: before must be an INT epoch (created_utc is a float)
                before = int(oldest) if oldest is not None else None
                time.sleep(SLEEP)
                if new == 0 or before is None or len(rows) >= SAFETY_CAP:
                    break

    rows.sort(key=lambda r: (r["score"] or 0), reverse=True)
    if len(rows) > target:
        rows = rows[:target]
    with open(out_path, "w") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")

    print(f"\n  saved {len(rows)} verbatims -> {out_path}")
    print(f"  per-subreddit: {tally}")
    print("  --- 3 top-scored samples ---")
    for r in rows[:3]:
        print(f"  [r/{r['subreddit']} score={r['score']}] {r['body'][:200]!r}")


if __name__ == "__main__":
    main()
