#!/usr/bin/env python3
"""Lay B-roll over a rendered A-roll cut (video only; A-roll audio is kept).

Usage: broll_overlay.py AROLL.mp4 EDL.json KEY SRC_DIR OUT.mp4
EDL[KEY]["items"] = [{at, to, src, in, [lut], [zoom]}]: output times at/to, source in-point.
Each item is rendered to 1080x1920 30fps first (optional .cube LUT via lut=, e.g. Luna Ultra
I-LOG -> Rec709), then overlaid with enable windows. Audio is copied from the A-roll.
"""
import argparse, json, pathlib, subprocess, tempfile

ap = argparse.ArgumentParser()
for x in ("aroll", "edl", "key", "src_dir", "out"): ap.add_argument(x)
a = ap.parse_args()
items = json.loads(pathlib.Path(a.edl).read_text())[a.key]["items"]
ff = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-threads", "4"]

with tempfile.TemporaryDirectory() as td:
    ins, F, last = ["-i", a.aroll], [], "0:v"
    for n, it in enumerate(items):
        d = (round(it["to"] * 30) - round(it["at"] * 30)) / 30 + 0.5; z = it.get("zoom", 1.0)
        w, h = int(round(1080 * z / 2) * 2), int(round(1920 * z / 2) * 2)
        vf = (f"lut3d='{it['lut']}'," if it.get("lut") else "") + \
             f"scale={w}:{h}:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,fps=30,setsar=1"
        p = pathlib.Path(td) / f"b{n:02d}.mp4"
        subprocess.run([*ff, "-ss", str(it["in"]), "-t", f"{d:.3f}", "-i", str(pathlib.Path(a.src_dir) / it["src"]),
                        "-an", "-vf", vf, "-c:v", "libx264", "-preset", "fast", "-crf", "12",
                        "-pix_fmt", "yuv420p", str(p)], check=True)
        ins += ["-i", str(p)]
        F.append(f"[{n+1}:v]setpts=PTS-STARTPTS+{round(it['at']*30)/30}/TB[b{n}]")
        # snap to frames and open the window half a frame inside each edge, so float
        # timestamps on the 30fps grid can't catch or miss one frame at a cut
        f0, f1 = round(it["at"] * 30), round(it["to"] * 30) - 1
        F.append(f"[{last}][b{n}]overlay=0:0:eof_action=pass:"
                 f"enable='between(t,{(f0 - 0.5) / 30:.5f},{(f1 + 0.5) / 30:.5f})'[o{n}]")
        last = f"o{n}"
    subprocess.run([*ff, *ins, "-filter_complex", ";".join(F), "-map", f"[{last}]", "-map", "0:a",
                    "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-profile:v", "high",
                    "-pix_fmt", "yuv420p", "-movflags", "+faststart", "-c:a", "copy", a.out], check=True)
print(f"{len(items)} B-roll shots -> {a.out}")
