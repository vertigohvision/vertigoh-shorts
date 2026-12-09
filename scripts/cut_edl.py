#!/usr/bin/env python3
"""Render a multi-segment A-roll cut from an EDL (list of {src,in,out,zoom}).

Usage: cut_edl.py EDL.json KEY SRC_DIR OUT.mp4 [--map A=IMG_7657.mov ...]
Each segment is rendered on its own (seeked, so 4K HEVC phone footage stays light on memory),
scaled to 1080x1920 with an optional centre punch-in, given 12ms audio fades so cuts don't
click, then the segments are joined and loudness-normalised to -14 LUFS / -1 dBTP.

Optional per-segment keys:
  punch: {"z": [[t, zoom], ...], "c": [[t, cx, cy], ...], "fy": 0.42}
         animated punch-in (segment-local seconds; cx/cy = face centre in the 1080x1920
         frame before zoom; fy = where the face lands vertically). Rendered from 2x res.
  mute_at: source second where the speech should stop (cuts off a run-on word like the
         "to" after "camera"); the rest of the segment is filled with room tone so the
         last word gets a breath. tone_in: source second of clean room tone (same file).
"""
import argparse, json, pathlib, subprocess, tempfile

def lerp_expr(keys, T):
    """piecewise-linear ffmpeg expression over [[t, v], ...] keyframes"""
    e = f"{keys[-1][1]}"
    for (t0, v0), (t1, v1) in reversed(list(zip(keys, keys[1:]))):
        e = f"if(lt({T},{t1}),{v0}+({v1}-{v0})*({T}-{t0})/{t1 - t0},{e})"
    return f"if(lt({T},{keys[0][0]}),{keys[0][1]},{e})"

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
        src = str(pathlib.Path(a.src_dir) / fmap[s["src"]])
        vf = f"scale={w}:{h}:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,fps=30,setsar=1"
        if "punch" in s:
            pu, T = s["punch"], "(on/30)"
            Z = lerp_expr(pu["z"], T)
            CX = lerp_expr([[k[0], k[1] * 2] for k in pu["c"]], T)
            CY = lerp_expr([[k[0], k[2] * 2] for k in pu["c"]], T)
            fy = pu.get("fy", 0.42)
            vf = (f"scale=2160:3840:force_original_aspect_ratio=increase:flags=lanczos,crop=2160:3840,fps=30,"
                  f"zoompan=z='{Z}':x='max(0,min(iw-iw/zoom,{CX}-iw/zoom/2))':"
                  f"y='max(0,min(ih-ih/zoom,{CY}-{fy}*ih/zoom))':d=1:s=1080x1920:fps=30,setsar=1")
        afmt = f"afade=t=in:d=0.012,afade=t=out:st={d-0.012:.4f}:d=0.012,apad,atrim=end_sample={round(d*48000)}"
        if "mute_at" in s:
            m = s["mute_at"] - ss
            tone = ["-ss", f"{s['tone_in']:.3f}", "-t", f"{d - m + 0.1:.3f}", "-i", src]
            fc = (f"[0:v]{vf}[v];[0:a]afade=t=out:st={m-0.03:.4f}:d=0.03[sp];"
                  f"[1:a]afade=t=in:d=0.03,adelay={int((m-0.03)*1000)}:all=1[tn];"
                  f"[sp][tn]amix=inputs=2:normalize=0:duration=first,{afmt}[a]")
            filt = ["-filter_complex", fc, "-map", "[v]", "-map", "[a]"]
        else:
            tone, filt = [], ["-vf", vf, "-af", afmt]
        subprocess.run([*ff, "-ss", f"{ss:.6f}", "-t", f"{d:.6f}", "-i", src, *tone, *filt,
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
