#!/usr/bin/env python3
"""Pull NRC VAD v2.1 + NRC EmoLex values for a feeling's word-cluster. Stdlib only.

Usage:
  python3 pull_lexicons.py --feeling coziness [--words cozy,comfort,warm,...]

Downloads (and caches) the official NRC lexicons, extracts the rows for the
cluster, writes library/<feeling>/data/lexicon.json, and prints a real-values
table. Non-commercial research use (NRC license).
"""
import sys, os, json, zipfile, io, urllib.request

SKILL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EMOLEX_URL = "http://saifmohammad.com/WebDocs/Lexicons/NRC-Emotion-Lexicon.zip"
VAD_URL    = "http://saifmohammad.com/WebDocs/Lexicons/NRC-VAD-Lexicon-v2.1.zip"

DEFAULT_WORDS = ["cozy","cosy","comfort","comfortable","warm","warmth","snug","snuggle",
                 "content","contented","hygge","homely","homey","sheltered","shelter",
                 "safe","secure","relaxed","serene","calm","nestle","blanket","fireplace"]

def arg(flag, default=None):
    return sys.argv[sys.argv.index(flag)+1] if flag in sys.argv else default

def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent":"feeling-engine/1.0"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return r.read()

def cache(url, path):
    if os.path.exists(path) and os.path.getsize(path) > 0:
        print(f"  cached: {path}"); return path
    os.makedirs(os.path.dirname(path), exist_ok=True)
    data = fetch(url)
    with open(path,"wb") as f: f.write(data)
    print(f"  downloaded: {url} -> {path} ({len(data):,} bytes)")
    return path

def pick(names, must, avoid=("readme","paper","license")):
    cand = [n for n in names if n.lower().endswith(".txt")
            and not any(a in n.lower() for a in avoid)]
    pref = [n for n in cand if all(m in n.lower() for m in must)]
    chosen = (pref or cand)
    return chosen[0] if chosen else None

def parse_emolex(zip_path, wl):
    out = {w:{} for w in wl}
    with zipfile.ZipFile(zip_path) as z:
        names = z.namelist()
        target = pick(names, ["wordlevel"]) or pick(names, ["emotion"]) or pick(names, [])
        print(f"  EmoLex inner file: {target}")
        with z.open(target) as f:
            for line in io.TextIOWrapper(f, encoding="utf-8", errors="ignore"):
                p = line.rstrip("\n").split("\t")
                if len(p) != 3: continue
                w, emo, flag = p
                if w in wl:
                    try: out[w][emo] = int(flag)
                    except ValueError: pass
    return out

def parse_vad(zip_path, wl):
    out = {}
    with zipfile.ZipFile(zip_path) as z:
        names = z.namelist()
        target = pick(names, ["vad"]) or pick(names, [])
        print(f"  VAD inner file: {target}")
        with z.open(target) as f:
            for line in io.TextIOWrapper(f, encoding="utf-8", errors="ignore"):
                p = line.rstrip("\n").split("\t")
                if len(p) < 4: continue
                w = p[0]
                try: v,a,d = float(p[1]), float(p[2]), float(p[3])
                except ValueError: continue   # header row
                if w in wl: out[w] = {"valence":v,"arousal":a,"dominance":d}
    return out

def main():
    feeling = arg("--feeling","coziness")
    words = arg("--words")
    wl = set(words.split(",")) if words else set(DEFAULT_WORDS)
    data_dir = os.path.join(SKILL,"library",feeling,"data")
    raw_dir  = os.path.join(data_dir,"raw")
    os.makedirs(data_dir, exist_ok=True)

    print(f"[lexicons] feeling={feeling}  cluster={sorted(wl)}")
    emolex_zip = cache(EMOLEX_URL, os.path.join(raw_dir,"NRC-Emotion-Lexicon.zip"))
    vad_zip    = cache(VAD_URL,    os.path.join(raw_dir,"NRC-VAD-Lexicon-v2.1.zip"))

    emo = parse_emolex(emolex_zip, wl)
    vad = parse_vad(vad_zip, wl)

    merged = {}
    for w in sorted(wl):
        merged[w] = {
            "vad": vad.get(w),
            "emolex": {k:v for k,v in emo.get(w,{}).items() if v} or None,
            "sources": ["NRC-VAD-Lexicon-v2.1 (saifmohammad.com)",
                        "NRC-Emotion-Lexicon v0.92 (saifmohammad.com)"]
        }
    out_path = os.path.join(data_dir,"lexicon.json")
    with open(out_path,"w") as f: json.dump(merged, f, indent=2)

    # Readable table
    print(f"\n  {'word':<13}{'V':>6}{'A':>6}{'D':>6}   emolex(flagged)")
    print("  "+"-"*60)
    for w in sorted(wl):
        m = merged[w]; v=m["vad"]
        vs = f"{v['valence']:>6.2f}{v['arousal']:>6.2f}{v['dominance']:>6.2f}" if v else f"{'--':>6}{'--':>6}{'--':>6}"
        es = ",".join(sorted((m['emolex'] or {}).keys())) or "-"
        print(f"  {w:<13}{vs}   {es}")
    miss_v = [w for w in wl if not merged[w]["vad"]]
    print(f"\n  saved -> {out_path}")
    print(f"  VAD hits: {len(wl)-len(miss_v)}/{len(wl)}  (missing VAD: {miss_v})")

if __name__ == "__main__":
    main()
