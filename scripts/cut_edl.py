#!/usr/bin/env python3
"""Render a multi-segment A-roll cut from an EDL (list of {src,in,out,zoom}).

Usage: cut_edl.py EDL.json KEY SRC_DIR OUT.mp4 [--map A=IMG_7657.mov ...]
Each segment is rendered on its own (seeked, so 4K HEVC phone footage stays light on memory),
scaled to 1080x1920 with an optional centre punch-in, given 12ms audio fades so cuts don't
click, then the segments are joined and loudness-normalised to -14 LUFS / -1 dBTP.
"""
import argparse, json, pathlib, subprocess, tempfile

ap = argparse.ArgumentParser()
ap.add_argument("edl"); ap.add_argument("key"); ap.add_argument("src_dir"); ap.add_argument("out")
ap.add_argument("--map", nargs="*", default=[], help="LETTER=filename")
a = ap.parse_args()

edl = json.loads(pathlib.Path(a.edl).read_text())
segs = edl[a.key]
fmap = dict(m.split("=", 1) for m in a.map) or {k: v.split()[0] for k, v in edl["sources"].items()}
ff = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-threads", "4"]

with tempfile.TemporaryDirectory() as td:
    parts = []
    for n, s in enumerate(segs):
        # snap to whole frames so video and audio lengths match exactly and cuts land
        # where the EDL says (unsnapped, each segment rounded up a frame and drifted)
        fi, nf = round(s["in"] * 30), round((s["out"] - s["in"]) * 30)
        z, ss, d = s.get("zoom", 1.0), fi / 30, nf / 30
        w, h = int(round(1080 * z / 2) * 2), int(round(1920 * z / 2) * 2)
        p = pathlib.Path(td) / f"{n:02d}.mkv"
        subprocess.run([*ff, "-ss", f"{ss:.6f}", "-t", f"{d:.6f}",
                        "-i", str(pathlib.Path(a.src_dir) / fmap[s["src"]]),
                        "-vf", f"scale={w}:{h}:force_original_aspect_ratio=increase:flags=lanczos,"
                               f"crop=1080:1920,fps=30,setsar=1",
                        "-af", f"afade=t=in:d=0.012,afade=t=out:st={d-0.012:.4f}:d=0.012,apad,atrim=end_sample={round(d*48000)}",
                        "-frames:v", str(nf),
                        "-c:v", "libx264", "-preset", "fast", "-crf", "12", "-pix_fmt", "yuv420p",
                        "-c:a", "pcm_s16le", "-ar", "48000", "-ac", "1", str(p)], check=True)
        parts.append(p)
    lst = pathlib.Path(td) / "list.txt"
    lst.write_text("".join(f"file '{p}'\n" for p in parts))
    # two-pass loudnorm: single-pass undershoots on short speech clips
    m = subprocess.run(["ffmpeg", "-hide_banner", "-nostdin", "-f", "concat", "-safe", "0", "-i", str(lst),
                        "-af", "loudnorm=I=-14:TP=-1.0:LRA=11:print_format=json", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    j = json.loads(m[m.rindex("{"):m.rindex("}") + 1])
    ln = (f"loudnorm=I=-14:TP=-1.0:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:"
          f"measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:"
          f"offset={j['target_offset']}:linear=true,aresample=48000")
    subprocess.run([*ff, "-f", "concat", "-safe", "0", "-i", str(lst),
                    "-af", ln,
                    "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-profile:v", "high",
                    "-pix_fmt", "yuv420p", "-movflags", "+faststart",
                    "-c:a", "aac", "-b:a", "256k", "-ar", "48000", a.out], check=True)
print(f"{len(segs)} segments, {sum(round((s['out']-s['in'])*30) for s in segs)/30:.3f}s -> {a.out}")
