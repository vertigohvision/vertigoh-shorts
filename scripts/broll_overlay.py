#!/usr/bin/env python3
"""Lay B-roll over a rendered A-roll cut (video only; A-roll audio is kept).

Usage: broll_overlay.py AROLL.mp4 EDL.json KEY SRC_DIR OUT.mp4
EDL[KEY]["items"] = [{at, to, src, in, [lut], [zoom]}]: output times at/to, source in-point.
Each item is rendered to 1080x1920 30fps first (optional .cube LUT via lut=, e.g. Luna Ultra
I-LOG -> Rec709), then overlaid with enable windows. Audio is copied from the A-roll.
Optional item keys:
  track: [[t, x_frac], ...]  horizontal crop centre over time (0..1 of the zoomed frame), to keep
         a subject centred while punching in (needs zoom > 1)
  ty: vertical crop centre (0..1), default 0.5
  fit: 0.85  shrink the shot inside black bars (zoom out past the frame edges)
  box: {"s": 2160, "cx": 0.5 | [[t, x], ...], "cy": 0.5, "size": 1080, "y": 960}  cut an s x s
       square from the source (centre as 0..1 of the source) and show it size x size on black
  grade: extra ffmpeg filters after the LUT, e.g. "eq=gamma=0.85:brightness=-0.03"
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
        vf = (f"lut3d='{it['lut']}'," if it.get("lut") else "") + (f"{it['grade']}," if it.get("grade") else "")
        if it.get("box"):
            # square window cut from the source (side s px, centre cx/cy as 0..1 of the source,
            # cx may be keyframed), shown as a size x size box centred on black: "1:1 with bars"
            bx = it["box"]; s = bx["s"]; cx = bx.get("cx", 0.5); cy = bx.get("cy", 0.5); size = bx.get("size", 1080)
            if isinstance(cx, list):
                e = f"{cx[-1][1]}"
                for (t0, v0), (t1, v1) in reversed(list(zip(cx, cx[1:]))):
                    e = f"if(lt(t,{t1}),{v0}+({v1}-{v0})*(t-{t0})/{t1-t0},{e})"
                cx = e
            vf += (f"crop={s}:{s}:x='max(0,min(iw-{s},iw*({cx})-{s}/2))':y='max(0,min(ih-{s},ih*{cy}-{s}/2))',"
                   f"scale={size}:{size}:flags=lanczos,fps=30,setsar=1,"
                   f"pad=1080:1920:(ow-iw)/2:{bx.get('y', 960)}-ih/2:black")
        elif it.get("track"):
            tk = it["track"]; e = f"{tk[-1][1]}"
            for (t0, v0), (t1, v1) in reversed(list(zip(tk, tk[1:]))):
                e = f"if(lt(t,{t1}),{v0}+({v1}-{v0})*(t-{t0})/{t1-t0},{e})"
            crop = f"crop=1080:1920:x='max(0,min(iw-1080,iw*({e})-540))':y='max(0,min(ih-1920,ih*{it.get('ty',0.5)}-960))'"
        else:
            crop = "crop=1080:1920"
        if not it.get("box"):
            vf += f"scale={w}:{h}:force_original_aspect_ratio=increase:flags=lanczos,{crop},fps=30,setsar=1"
        if it.get("fit"):
            fw, fh = int(1080 * it["fit"] / 2) * 2, int(1920 * it["fit"] / 2) * 2
            vf += f",scale={fw}:{fh},pad=1080:1920:(ow-iw)/2:(oh-ih)/2:black"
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
