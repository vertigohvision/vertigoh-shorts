#!/usr/bin/env python3
"""Build an .ass caption file from words.json.

Usage: captions.py WORDS_JSON OUT_ASS [--mode word|chunk] [--chunk 4]
                   [--offset SEC] [--start SEC --end SEC] [--y 1250] [--size 82]
  --mode word   one word at a time, pop-in (Landon-style; use when screen is busy-free)
  --mode chunk  3-5 words per line (use when lots is happening on screen)
  --mode pair   1-2 words at a time; pairs short words, keeps --keep phrases together
  --mode one    1 word at a time, except --keep phrases
  --static      no pop-in animation
  --soft        soft blurred shadow layer instead of a hard outline
  --skip "Insta360" ...   no caption for these (a logo goes there); times printed as JSON
  --keep "Los Angeles" "Film Tools" ...   phrases never split in pair mode
  --strip       drop trailing punctuation (commas, periods) from captions
  --start/--end keep only words inside this window of the source; times are
                re-based so the clip starts at 0.
Style defaults come from EDITING_PLAYBOOK.md (Montserrat SemiBold, white, soft shadow,
kept out of the platform UI zones).
"""
import argparse, json, re

ap = argparse.ArgumentParser()
ap.add_argument("words"); ap.add_argument("out")
ap.add_argument("--mode", choices=["word", "chunk", "pair", "one"], default="word")
ap.add_argument("--chunk", type=int, default=4)
ap.add_argument("--start", type=float, default=0.0)
ap.add_argument("--end", type=float, default=1e9)
ap.add_argument("--y", type=int, default=1250, help="caption baseline (px from top)")
ap.add_argument("--size", type=int, default=82)
ap.add_argument("--font", default="Montserrat SemiBold")
ap.add_argument("--upper", action="store_true", help="UPPERCASE captions")
ap.add_argument("--keep", nargs="*", default=[], help="pair mode: phrases kept on one card")
ap.add_argument("--strip", action="store_true", help="drop commas/periods")
ap.add_argument("--bold", type=int, default=0, help="1 = bold")
ap.add_argument("--emph", nargs="*", default=[], help="keywords/phrases set in --emph-font")
ap.add_argument("--emph-font", default="Montserrat ExtraBold")
ap.add_argument("--static", action="store_true")
ap.add_argument("--soft", action="store_true")
ap.add_argument("--skip", nargs="*", default=[])
ap.add_argument("--zone", nargs="*", default=[], help='"START-END=Y": captions starting in this window sit at Y (e.g. to clear a logo)')
a = ap.parse_args()

words = [w for w in json.load(open(a.words)) if a.start <= w["start"] < a.end]
for w in words:
    w["start"] -= a.start; w["end"] -= a.start

def ts(t):
    t = max(t, 0); h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"

def clean(txt):
    txt = re.sub(r"[{}\\]", "", txt)
    if a.strip: txt = re.sub(r"[.,]+$", "", txt)
    return txt.upper() if a.upper else txt

header = f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,{a.font},{a.size},&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,{-1 if a.bold else 0},0,0,0,100,100,0,0,1,{"0.8" if a.soft else "2.5"},{"0" if a.soft else "3"},5,120,160,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
POP = "" if a.static else r"{\fscx85\fscy85\t(0,80,\fscx100\fscy100)}"  # quick scale-up pop
pos = rf"{{\pos(540,{a.y})}}"
events = []

if a.mode == "word":
    for i, w in enumerate(words):
        nxt = words[i + 1]["start"] if i + 1 < len(words) else w["end"] + 0.4
        end = min(nxt, w["end"] + 0.5)          # hold through tiny gaps, clear on pauses
        events.append((w["start"], max(end, w["start"] + 0.12), pos + POP + clean(w["word"])))
elif a.mode in ("pair", "one"):
    norm = lambda w: re.sub(r"[^\w']", "", w).lower()
    keep = [k.lower().split() for k in a.keep]
    cards, i = [], 0
    while i < len(words):
        k = next((k for k in keep if [norm(w["word"]) for w in words[i:i+len(k)]] == k), None)
        if k: cards.append(words[i:i+len(k)]); i += len(k); continue
        w, nx = words[i], words[i + 1] if i + 1 < len(words) else None
        pair_ok = (a.mode == "pair" and nx is not None and not re.search(r"[.?!,]$", w["word"])
                   and len(norm(w["word"])) + len(norm(nx["word"])) <= 11
                   and nx["start"] - w["end"] < 0.2
                   and norm(nx["word"]) not in ("and", "or", "but")
                   and not any([norm(x["word"]) for x in words[i+1:i+1+len(k2)]] == k2 for k2 in keep))
        cards.append(words[i:i+2] if pair_ok else [w]); i += 2 if pair_ok else 1
    for j, c in enumerate(cards):
        nxt = cards[j + 1][0]["start"] if j + 1 < len(cards) else c[-1]["end"] + 0.4
        end = min(nxt, c[-1]["end"] + 0.35)
        events.append((c[0]["start"], min(max(end, c[0]["start"] + 0.15), nxt),
                       pos + POP + " ".join(clean(w["word"]) for w in c)))
else:
    chunks, cur = [], []
    for w in words:
        cur.append(w)
        brk = len(cur) >= a.chunk or re.search(r"[.?!,]$", w["word"])
        if brk: chunks.append(cur); cur = []
    if cur: chunks.append(cur)
    for c in chunks:
        events.append((c[0]["start"], c[-1]["end"] + 0.15,
                       pos + POP + " ".join(clean(w["word"]) for w in c)))

zones = [(float(z.split("=")[0].split("-")[0]), float(z.split("=")[0].split("-")[1]), int(z.split("=")[1])) for z in a.zone]
def place(st, txt):
    y = next((zy for z0, z1, zy in zones if z0 <= st < z1), a.y)
    return txt.replace(pos, rf"{{\pos(540,{y})}}", 1)
def emph(txt):
    for ph in sorted(a.emph, key=len, reverse=True):
        txt = re.sub(rf"(?i)(?<![\w]){re.escape(ph)}(?![\w])",
                     lambda m: rf"{{\fn{a.emph_font}}}{m.group(0)}{{\fn{a.font}}}", txt)
    return txt
events = [(st, en, emph(place(st, txt))) for st, en, txt in events]
plain = lambda t: re.sub(r"\{[^}]*\}", "", t)
skipped = [(st, en, plain(t)) for st, en, t in events
           if re.sub(r"[^\w ]", "", plain(t)).lower() in [k.lower() for k in a.skip]]
events = [e for e in events if (e[0], e[1], plain(e[2])) not in skipped]
if a.skip: print(json.dumps([{"at": round(s, 3), "to": round(e, 3), "text": t} for s, e, t in skipped]))
if a.soft:  # layer 0: blurred dark halo under the text
    SH = r"{\bord9\blur12\shad0\1c&H000000&\3c&H000000&\1a&H50&\3a&H60&}"
    events = [(st, en, txt, 0) for st, en, txt in events] + \
             [(st, en, re.sub(r"\\pos\(540,(\d+)\)", lambda m: f"\\pos(540,{int(m.group(1))+5})", txt, count=1)
               .replace("}", "}" + SH, 1).replace(POP, "") if POP else
               re.sub(r"\\pos\(540,(\d+)\)", lambda m: f"\\pos(540,{int(m.group(1))+5})", txt, count=1)
               .replace("}", "}" + SH, 1), -1) for st, en, txt in events]
else:
    events = [(st, en, txt, 0) for st, en, txt in events]

with open(a.out, "w") as f:
    f.write(header)
    for s, e, txt, lay in sorted(events, key=lambda x: (x[3], x[0])):
        f.write(f"Dialogue: {lay + 1},{ts(s)},{ts(e)},Cap,,0,0,0,,{txt}\n")
print(f"{len(events)} caption events -> {a.out}")
