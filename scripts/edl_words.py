#!/usr/bin/env python3
"""Map source word timings through an EDL onto the cut's timeline (for captions).

Usage: edl_words.py EDL.json KEY TRANSCRIPTS_DIR OUT.words.json [--fix "film tools=Film Tools" ...]
Uses <TRANSCRIPTS_DIR>/<source stem>.words.json for each segment, keeps words that start
inside the segment, and shifts them to frame-exact cut times (same snapping as cut_edl.py).
"""
import argparse, json, pathlib, re
ap = argparse.ArgumentParser()
for x in ("edl", "key", "tx", "out"): ap.add_argument(x)
ap.add_argument("--fix", nargs="*", default=[], help='"wrong phrase=Right Phrase"')
a = ap.parse_args()
e = json.loads(pathlib.Path(a.edl).read_text())
fmap = {k: v.split()[0] for k, v in e["sources"].items()}
out, t = [], 0.0
for s in e[a.key]:
    fi, nf = round(s["in"] * 30), round((s["out"] - s["in"]) * 30)
    ss, d = fi / 30, nf / 30
    src = json.loads((pathlib.Path(a.tx) / (pathlib.Path(fmap[s["src"]]).stem + ".words.json")).read_text())
    # Whisper word edges drift ~0.1s, so a time window alone catches or drops words at
    # cuts. Take exactly the segment's scripted words (EDL "text"), found nearest the in-point.
    norm = lambda x: re.sub(r"[^\w']", "", x).lower()
    toks = [norm(x) for x in re.sub(r"\[.*?\]", "", s.get("text", "")).split() if norm(x)]
    cand = [i for i, w in enumerate(src) if abs(w["start"] - ss) < 0.6
            and [norm(x["word"]) for x in src[i:i+len(toks)]] == toks]
    if toks and cand:
        i0 = min(cand, key=lambda i: abs(src[i]["start"] - ss)); pick = src[i0:i0+len(toks)]
    else:
        pick = [w for w in src if ss - 0.02 <= w["start"] < ss + d - 0.05]
    for w in pick:
        out.append({"word": w["word"], "start": round(min(max(w["start"] - ss, 0), d - 0.1) + t, 3),
                    "end": round(min(max(w["end"] - ss, 0.1), d) + t, 3)})
    t += d
for fx in a.fix:                                   # multi-word fixes, case-insensitive
    wrong, right = fx.split("="); ww, rw = wrong.split(), right.split()
    i = 0
    while i <= len(out) - len(ww):
        if [re.sub(r"[^\w']", "", x["word"]).lower() for x in out[i:i+len(ww)]] == [x.lower() for x in ww]:
            tail = re.sub(r"^[\w']+", "", out[i+len(ww)-1]["word"])
            for j, r in enumerate(rw[:len(ww)]):
                out[i+j]["word"] = r + (tail if j == len(ww) - 1 else "")
        i += 1
pathlib.Path(a.out).write_text(json.dumps(out, indent=1))
print(f"{len(out)} words, {t:.3f}s -> {a.out}")
