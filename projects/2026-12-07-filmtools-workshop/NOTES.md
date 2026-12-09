# Film Tools workshop announcement (Dec 12): edit notes

**Source:** Frame.io › 00 PHONE INBOX, 14 iPhone clips uploaded 2026-12-07, all 30fps.
**Goal:** announce the free pocket-camera workshop (Insta360 × Film Tools, downtown Burbank, Dec 12).
**Status:** A-roll first cut done (2 versions). B-roll plan below, not yet laid in.

## Clip log

### A-roll (4K vertical, talking to camera)
| Clip | Where | Length | Usable? | Notes |
|---|---|---|---|---|
| **IMG_7657** | Film Tools storefront, sign in frame | 33.2s | **Main take** | Clean, complete read. Walks in from far at 0–1.8s. |
| IMG_7656 | Film Tools storefront | 6.1s | No | False start (swears at 2s). |
| **IMG_7654** | Downtown Burbank street (white mural building) | 22.1s | **Cut-in** | Clean through "...Luna Ultra" at 19.2s, then "let me try one more time". No CTA. |
| IMG_7655 | Downtown Burbank, other corner | 37.7s | Backup | Stumbles in the first 11s ("I shook the cabinet"); clean from 11.6s. Has a CTA. |

### B-roll (1080×1920, phone, mostly no useful audio)
| Clip | Length | What's in it | Good for |
|---|---|---|---|
| IMG_7629 | 8.6s | Close-up of Kai mounting the Luna Ultra on a mini tripod (red clamp) in an alley, then walks off leaving it recording | "how to use the pocket camera" |
| IMG_7630 | 11.7s | Kai setting up the camera on the tripod, tighter hands; walks off past a staircase | "30 minutes of how to use..." |
| IMG_7631 | 9.9s | Kai frames the tripod shot, facing us; walks into the alley | setup / "film on the ground" |
| IMG_7632 | 1.1s | Kai filming with mountains behind | quick flash cut |
| IMG_7643 | 8.5s | **Kai filming the Batman statue** (downtown Burbank) | **"beautiful downtown Burbank"**: the most recognizable Burbank visual |
| IMG_7647 | 13.0s | Kai crossing a crosswalk filming with the pocket camera, mural behind | "walk you around downtown Burbank" |
| IMG_7648 | 3.8s | Crosswalk with storefronts, someone off camera says "maybe a little bit tighter" | quick cut |
| IMG_7649 | 12.6s | Medium close-ups of Kai filming at street corners | "actually film on the ground" |
| IMG_7650 | 13.2s | **POV: hand holding the Luna Ultra, screen live**, street behind | product hero for "Insta360 Luna Ultra" |
| IMG_7651 | 5.0s | POV Luna Ultra, flip screen moving | product hero, alt |

## Transcripts (word timings in `transcripts/*.words.json`)

**IMG_7657 (main):**
> [1.84] Los Angeles, if you're in the area and you wanna learn how to use your pocket camera to the best of your
> ability, [7.08] I'm partnering with Insta360 and Film Tools to throw a free workshop. [11.46] We're gonna go over 30
> minutes of how to use the pocket camera to your best disposal. [14.90] And then we're gonna go to beautiful
> downtown Burbank [17.72] to actually film on the ground where we can lend out and let you use your Insta360 Luna
> Ultra or a borrowed one. [25.46] Come through, it's gonna be a lot of fun. I'll see you on December 12th. Let's go.

**IMG_7654 (Burbank):**
> [2.60] If you want to learn how to get better shots with your pocket camera, I'm hosting a workshop on the 12th of
> December with Insta360 and Film Tools where we're gonna take you on a 30-minute workshop [12.04] and then walk you
> around beautiful downtown Burbank [14.90] to give you your hands-on experience with the Insta360 Luna Ultra. [19.20]

**IMG_7655 (Burbank backup):** clean from [11.61] "I am working with Insta360 and Film Tools to throw a free workshop ...
[27.51] If you are free December 12th come through, I would love to see you and create with you, let's go."

## A-roll cut (`edl.json`, render with `scripts/cut_edl.py`)

Trims in both versions: "All right, speeding", the pause after "Los Angeles", the doubled "to the best of your
ability" / "to your best disposal" (the second is a malapropism), and breaths. Same-angle jump cuts are hidden
with alternating 112% punch-ins.

| # | V1: single take (24.6s) | V2: Burbank cut-in (24.7s), **recommended** |
|---|---|---|
| 1 | 7657 "Los Angeles, if you're in the area and you wanna learn how to use your pocket camera" | same |
| 2 | 7657 "I'm partnering with Insta360 and Film Tools to throw a free workshop." (punch) | same |
| 3 | 7657 "We're gonna go over 30 minutes of how to use the pocket camera" | same |
| 4 | 7657 "and then we're gonna go to beautiful downtown Burbank" (punch) | **7654 "and then walk you around beautiful downtown Burbank"** (location change) |
| 5 | 7657 "to actually film on the ground where we can lend out and let you use your Insta360 Luna Ultra or a borrowed one." | same |
| 6 | 7657 "Come through, it's gonna be a lot of fun. I'll see you on December 12th. Let's go." | same |

The V2 cut-in changes location right on the word "Burbank" and doesn't stand out in the sentence, so the
location change does the job a re-hook would (playbook: change the visual every ≤10s).

## Proposed flow with B-roll (next pass)

| Time (V2) | Line | Picture | On-screen text |
|---|---|---|---|
| 0.0–3.7 | "Los Angeles, if you're in the area... pocket camera" | A-roll, Film Tools sign | Title, held for 3s: **FREE pocket camera workshop · Dec 12** |
| 3.7–7.7 | "partnering with Insta360 and Film Tools... **free** workshop" | A-roll (punch). Optional 1s flash of 7650 POV on "Insta360" | Emphasis word: **FREE** |
| 7.7–9.9 | "30 minutes of how to use the pocket camera" | **B-roll 7629/7630**: tripod setup hands | "30 min lesson" |
| 9.9–12.9 | "walk you around beautiful downtown Burbank" | **Burbank A-roll (7654)**, then 7643 Batman statue under "Burbank" | "Downtown Burbank" |
| 12.9–16.4 | "actually film on the ground where we can lend out" | **B-roll 7647** crosswalk, then 7649 | |
| 16.4–20.4 | "let you use your Insta360 Luna Ultra or a borrowed one" | **B-roll 7650 POV Luna Ultra** (product hero) | "Bring yours or borrow one" |
| 20.4–24.7 | "Come through... December 12th. Let's go." | Back to A-roll at Film Tools. End within 1s of "Let's go" | **Dec 12 · Film Tools Burbank** + time / RSVP link |

Captions: one word at a time over A-roll; 3–5 word chunks over B-roll (playbook §3).

## Open questions for Kai
1. **Time and RSVP link?** Neither take says the time or how to sign up. That belongs in on-screen text and the caption.
2. **Frame 1:** 7657 opens with Kai walking in from far, small in frame (playbook: craft/person readable at 0.0s).
   Option: open on 7650 POV of the Luna Ultra under the title card, then cut to A-roll on "pocket camera".
3. **"Lend out ... or a borrowed one"** is a little tangled. V3 option: take 7654 through "...hands-on experience with
   the Insta360 Luna Ultra" (cleaner, 22s) but lose the loaner info. Or keep it and add the text "Free loaner cameras".

## Luna Ultra footage (12/09)
Raw clips: Kai's T7 `/Volumes/GOH T7 BLUE/01 ACTIVE PROJECTS/261207 Luna Ultra x Film Tools Workshop/01 - FOOTAGE/` (Mac only).
Graded (s65 LUT) selects: Frame.io `261207 Luna Ultra x Film Tools Workshop/04 DRAFT EXPORTS/Luna Ultra Workshop Announcement V1.mp4`
(25.4s, 23.976fps, made by the Mac session). Shots: 0–4.1 Granville walk-up, 4.1–7.1 AMC/IMAX, 7.1–10.7 Batman push-in,
10.7–13 Christmas tree, 13–16 leaves, 16–19.3 Kai in sun flare, 19.3–22.4 selfie walk past mural, 22.4–25.4 walk-and-talk smile.
**Workshop schedule (from that session):** talk 12:00–12:30 PM at Film Tools, photowalk 12:30–2:30, group photo 2:30–2:45.
