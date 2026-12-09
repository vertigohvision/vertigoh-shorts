# Film Tools workshop announcement: cloud edit v9 package

Latest draft: `04 DRAFT EXPORTS/Film Tools Workshop Announcement v9 (cloud edit).mp4`
(1080x1920, 30 fps, 27.733 s, voice at -14 LUFS, **no music yet**).

Made in a Claude Code cloud session from the Frame.io 00 phone footage. The source of truth is
the repo `vertigohvision/vertigoh-shorts`, branch `claude/laughing-bohr-c1659s`,
`projects/2026-12-07-filmtools-workshop/` (edl.json keys `v7` = A-roll, `v8_broll` = B-roll).
The FEEDBACK_LOG.md entry for 2026-12-07 has every round of Kai's notes.

## Files in this folder
| File | What it is |
|---|---|
| `v9_picture_no_text.mp4` | Full picture edit (A-roll + all B-roll, grades, zooms), no captions or logos, enhanced voice |
| `voice_enhanced_-14LUFS.wav` | Voice only, 24-bit, enhanced and normalised (use this under the music) |
| `captions_v9.srt` | One-word captions with real punctuation; logo moments marked `[LOGO: ...]` |
| `captions_v9.ass` | The burned-in caption styling (Montserrat SemiBold 92, ExtraBold keywords, soft shadow) |
| `endcard_v9.ass` | End card text and timings |
| `insta360_white.png`, `filmtools_white.png` | Logos with black turned white (Film Tools red kept), transparent |
| `insta360_ov.png`, `filmtools_ov.png` | Same logos, sized for 1080 wide, with a soft drop shadow baked in |
| `edl.json` | Machine-readable edit (all versions) |

## A-roll (timeline at 30 fps)
| Timeline | Source | In to out (s) | Notes |
|---|---|---|---|
| 0.000–0.833 | IMG_7656.mov | 1.92–2.75 | "LOS ANGELES!": snap zoom to 1.7x on Kai's face over 0.03–0.17 s, creeping to 1.8x, face kept centred |
| 0.833–3.800 | IMG_7657.mov | 2.95–5.92 | "if you're in the area ... pocket camera," |
| 3.800–7.833 | IMG_7657.mov | 7.06–11.10 | 1.12x punch-in; "I'm partnering with Insta360 and Film Tools to throw a free workshop." |
| 7.833–10.367 | IMG_7657.mov | 11.42–13.96 | "...how to use the pocket camera," speech muted from 13.77 (cuts the "to"), then 0.2 s room tone from 7657 at 0.95 s so "camera" breathes; picture covered by B-roll |
| 10.367–13.267 | IMG_7654.mov | 12.06–14.95 | Burbank take: "and then walk you around beautiful downtown Burbank" |
| 13.267–20.700 | IMG_7657.mov | 17.72–25.15 | 1.12x punch-in |
| 20.700–27.733 | IMG_7657.mov | 25.42–32.45 | Holds through the jump at the end |

## B-roll over it (video only)
| Timeline | Source | In (s) | Notes |
|---|---|---|---|
| 1.767–2.600 | IMG_7631.mov | 0.5 | hands on the camera, "and you wanna learn how" |
| 2.600–3.067 | VID_20261002_114209_026_trim.mp4 | 0.3 | Luna example: street stall, crop centre 0.50 |
| 3.067–3.467 | VID_20261002_120128_038_trim.mp4 | 0.4 | Luna example: diners, crop centre 0.55 |
| 3.467–3.800 | VID_20260930_211547_333_trim.mp4 | 0.4 | Luna example: night ride, crop centre 0.37; less yellow, teal shadows / orange skin |
| 4.533–6.233 | IMG_7651.mov | 0.5 | Luna unfolds and powers on (Insta360 / Film Tools logos land here) |
| 7.833–10.367 | IMG_7650.mov | 2.0 | POV live screen, "how to use the pocket camera" |
| 12.267–13.267 | Luna Ultra Workshop Announcement V1.mp4 | 4.3 | AMC/IMAX, "downtown Burbank" |
| 13.267–14.600 | IMG_7643.mov | 1.0 | iPhone BTS filming Batman |
| 14.600–15.733 | Luna Ultra Workshop Announcement V1.mp4 | 8.0 | Batman: 1.5x with tracking crop to keep the head centred (x 0.398 to 0.315 over 1.2 s), darker grade (gamma 0.82, contrast 1.06, light vignette). Re-pull from the T7 original for full sharpness |
| 15.733–17.633 | IMG_7629.mov | 0.3 | hands mounting the camera |
| 17.633–19.233 | IMG_7647.mov | 1.5 | Kai filming on the crosswalk, "your Insta360 Luna Ultra" |
| 21.200–22.400 | Luna Ultra Workshop Announcement V1.mp4 | 23.45 | smile shot, both faces in frame, scaled to 86% inside black bars |

The 3 Luna example clips are I-LOG; graded by hand (curves + saturation) because the s65 LUT
wasn't available in the cloud. Apply the real LUT in Premiere if preferred. Luna V1 shots are
23.976 fps inside a 30 fps cut; pull them at 30 fps from the T7 for the final if possible.

## Captions and logos
- One word per card, static, Montserrat SemiBold 92, white, soft blurred shadow, centred at y 1120
  (y 1280 during 4.533–6.233). Keywords in ExtraBold: LOS ANGELES, downtown, Burbank, Luna Ultra,
  December 12th.
- Logos replace the words: Insta360 500 px wide at 4.633–5.053 (centre y 1280) and 18.233–18.753
  (centre y 1120); Film Tools 620 px wide at 5.673–6.233 (centre y 1280).
- End card 25.30–27.73: "FREE pocket camera workshop" / "Dec 12 · 12 PM" / "Film Tools · Burbank".
  No RSVP link yet.

## Audio
Voice chain (ffmpeg): highpass 90 Hz, afftdn nr 24, -2 dB at 250 Hz, +2 dB at 3.5 kHz, de-ess,
gentle gate (range -8 dB), 2:1 compression from -18 dB, two-pass loudnorm to -14 LUFS / -1.5 dBTP.

## Still to do
1. **Music:** Twuan "California Surf (Instrumental)" (Audiio, already downloaded on the Mac to
   `02 - ASSETS/Music/`). Kai's note: keep it in the background so the voice comes through, dip it
   under speech, and adjust cuts to the music's pacing where it helps. Final mix -14 LUFS.
2. Audiio licence: the licence text says end clients over 100 employees need an enterprise upgrade.
   Kai to confirm with Audiio before posting.
3. RSVP link on the end card once Kai has one.
