# Feedback Log

One entry per short. Kai's notes → turned into playbook rules (link the rule).
Performance check ~7 days after posting.

## Template

```
### [YYYY-MM-DD] <project> / <short title>
- Source: <file + timestamps>
- Format: <FPV split / storytime / ...>   Caption mode: <word / chunk>   Length: <s>
- Hook (first line + first frame):
- Choices I made & why:
- Kai's notes:
- Changes made → playbook rules added/changed:
- Posted: <date, platforms>
- 7-day numbers: views / avg % viewed / follows gained / retention drop-off @ <s>
- Lesson:
```

---

## Baseline (from Kai, 11/21)

YouTube numbers fetched with yt-dlp on Kai's Mac, 2026-11-21.

| Short | Format | Result | Uploaded | YT views | YT likes | Like rate | Length |
|---|---|---|---|---|---|---|---|
| ICCwFRpPrk0 (YT) / DDsMDPgyzJJ (IG) | FPV split screen BTS | Top performer, both platforms | 2024-12-17 | 84,904,844 | 4,183,861 | 4.93% | 79.0s (IG cut) |
| wQsN3IJga6I | FPV split screen BTS | High | 2023-12-26 | 10,669,844 | 458,010 | 4.29% | 45.4s |
| L9LfkWkKeqE | Storytime | High (Kai likes it) | 2023-02-28 | 547,322 | 24,335 | 4.45% | 57.7s |
| EVGZjg0l6_s | Storytime/experiment, Ludwig drone BTS + creative fix | Good, and the target direction | 2025-08-26 | 281,696 | 5,531 | 1.96% | 61.5s |
| zfKBLxp6I_g | China trip recap | Flop | 2026-11-06 | 1,456 | 44 | 3.02% | 75.8s |
| L9RJX-rQ0_E | Process vs result, 2 cameras | Flop | 2026-10-20 | 6,615 | 51 | 0.77% | 14.0s |
| LDtUDGfn4KE | iPhone BTS vs final shot | Flop | 2026-10-15 | 3,527 | 42 | 1.19% | 13.2s |

Breakdowns: `references/kai_yt_<id>/breakdown.md`. Diagnosis: `references/WINNERS_VS_FLOPS.md`.

*Still needed from Kai (YouTube Studio): retention graphs, avg % viewed, viewed-vs-swiped-away %,
and impressions. In particular, check for a channel-wide dip since October, because all 3 flops were
posted 2026-10-15 → 11-06.*

### [2026-12-07] filmtools-workshop / Free pocket camera workshop, Dec 12 (announcement)
- Source: Frame.io 00 PHONE INBOX. A-roll IMG_7657 (Film Tools sign, main) + IMG_7654 (downtown Burbank cut-in); 10 B-roll clips
- Format: promo / announcement talking head   Caption mode: word (A-roll) / chunk (B-roll)   Length: ~24.7s
- Hook (first line + first frame): "Los Angeles, if you're in the area and you wanna learn how to use your pocket camera"; Kai walking in under the Film Tools sign
- Choices I made & why: cut the doubled "best of your ability / best disposal"; punch-ins hide same-angle jumps; V2 cuts to the Burbank take right on "downtown Burbank" for a location change mid-video. Notes + B-roll plan in `projects/2026-12-07-filmtools-workshop/NOTES.md`
- Kai's notes (12/07): go with V2. Stutter after "pocket camera" at 0:10. Swap "Los Angeles" for the one in IMG_7656. Start the B-roll; add Luna Ultra shots (I-LOG to Rec709 65 LUT) from the T7 SSD.
- Changes made: cut-in in-point 12.00→12.06 (caught the tail of "workshop"); LA from 7656 1.92–2.75; 7 iPhone B-roll overlays (`edl.json` v2_broll, `scripts/broll_overlay.py`). Luna shots pending SSD access. → playbook v0.6 (2 rules)
- Kai's notes (12/08): jump cut at ~9s → 2-frame A-roll flash from frame rounding; cuts now frame-exact.
- Kai's notes (12/09): no B-roll at 0–1s (stay on A-roll, jump cut OK); move the crosswalk B-roll to "use your pocket camera"; "camera" was clipped (out 5.78→5.92); swap the 7s and 15s B-roll (face-visible shot to 7s); hold the end through the jump; captions Montserrat Regular, 1–2 words. → playbook v0.7. Luna video still not in Frame.io (only stills in 05 FINAL EXPORTS).
- v4 (12/09): Luna shots taken from the Mac session's graded export (Frame.io 04 DRAFT EXPORTS/Luna Ultra Workshop Announcement V1, s65 LUT): AMC/IMAX on "Burbank", iPhone BTS of filming Batman then the Luna Batman push-in, walk-and-talk smile on "a lot of fun". Schedule from that session: talk 12:00 PM at Film Tools, photowalk 12:30–2:30.
- v5 (12/09): end card from 25.1s (after the last caption) to the end: "FREE pocket camera workshop / Dec 12 · 12 PM / Film Tools · Burbank" (Montserrat; date bold), placed below the jump, above the bottom UI zone. No RSVP link yet (Kai).
- v6 (12/09), Kai: captions higher (1250→1120), Montserrat SemiBold, keywords ExtraBold (Film Tools, Insta360, downtown Burbank, Los Angeles, plus Luna Ultra and December 12th). POV Luna shots (4.5–6.2s, 17.4–19.0s) captions dropped to y 1330 below the Insta360 logo; walk-and-talk (21–22.2s) at 1420 to stay off faces. → playbook v0.8
- Kai's notes on v6 (12/09): snap zoom to face on "Los Angeles" + ALL CAPS; 1 word per caption, no pop; correct punctuation; Insta360 and Film Tools logos (inverted to white, brand colour kept) replace those words; Batman head centred, darker; softer shadow; "camera" at ~10s felt cut off; smile shot zoomed out so both faces show; captions dropped mid-shot at 21s; B-roll swaps (Luna power-on shot to 4.5s, hands-on-camera shot to 2s, crosswalk shot to 17s); music: surfer/skater chill, 3 options.
- v7 preview (12/09): all of the above except logos (waiting on files) and music. "camera" had no decay to extend (the next word starts 40ms later), so it gets a 0.2s breath of room tone instead, covered by the POV B-roll. 7650 POV live-screen moved to "how to use the pocket camera". Batman: 1.5x tracking crop (the export is 1080 wide, so it's slightly soft; full res needs the T7 original). Smile: in-point 23.8→23.45 so both faces are in, 0.86 fit in black bars.
- Kai (12/09): music = Twuan "California Surf (Instrumental)" from Audiio, low under the voice; cuts may follow the music; enhance the voice. Sent 3 Luna example clips (I-LOG, 4K 24fps) for the "use your pocket camera" beat.
- v8 preview (12/09): example clips flash on "your pocket camera" (2.6–3.8s) after the hands-on shot. Hand grade (curves + saturation; no I-LOG LUT file here). Voice chain: highpass 90, afftdn, -2dB @250, +2dB @3.5k, de-ess, gentle gate, 2:1 comp. About +4.6 dB voice over street noise. -14.4 LUFS. Still waiting on: logo files (they came through as pasted images, not files) and the music file (audiio.com is blocked here and needs Kai's login).
- v8b (12/09), Kai: night clip less yellow, toward orange/teal → colorbalance (teal shadows, warm mids/highs, -green).
- v9 (12/09): logos from Kai's links (filmtools.com PNG, Wikimedia Insta360 PNG), black → white, Film Tools red kept, soft shadow baked in (`assets/*_ov.png`). Insta360 500px wide at 4.63s (y 1280) and 18.23s (y 1120); Film Tools 620px at 5.67s (y 1280). The Insta360 logo is all one colour, so there's no yellow to keep. Environment now allows audiio.com, filmtools.com and Wikimedia. Audiio downloads need Kai's login, so the music is still pending.
- Shared (12/09, Kai): v9 draft to Frame.io 04 DRAFT EXPORTS; editable package to 06 CLOUD EDIT PACKAGE v9 (`EDIT_PACKAGE.md` here). Sent to the Mac session "Insta360 filmtools workshop announcement". That session already holds the licensed California Surf WAV (T7 `02 - ASSETS/Music/`). Audiio licence note: end clients with over 100 employees need an enterprise upgrade.
- Kai's notes on v9 (12/09, 9 Frame.io comments on the draft): camera-in-hand shot at 2.6–3.8; Luna example clips moved to 3.8–6.37 and zoomed out to 1:1 with black bars; Insta360 and "& Film Tools" logos both on screen together; remove the silence so "and" comes sooner (~10.2s); Batman shot 1:1 with bars, head centred; 3-way split screen at 21.2s (Luna clip VID_…123957_139 @0:04 / smile shot / VID_…125535_150 @0:07); end card with "Insta360 × Film Tools" logos on top, "FREE pocket camera workshop" and last line larger; music: California Surf from 0:12 (beat drop); voice "very processed", so remove all filters. Kai: skip Premiere; music ≥6–10 dB under the voice; render at final quality. → playbook v1.0
- v10 (12/09): all of the above, except the music and the split screen. The 0.2s room-tone breath is gone and the A-roll cuts right after "camera", so the timeline after 10.2s is 5 frames earlier (27.57s total). Luna examples: 2160² crop of the 4K frame → 1080² box, 26/26/25 frames each. Batman: full-width 1080² box. The statue sits at the left edge of the source, so its head is ~130px left of centre. Logos: Insta360 at y 1100 from 4.63s, "& Film Tools" at y 1250 from 5.67s, both to the 6.37s cut ("to" caption moved to 6.37). End card: logo lockup y 1060, "FREE pocket camera / workshop" SemiBold 80 on two lines (one line at a larger size overruns the frame), date unchanged, "Film Tools · Burbank" 70→86. Voice: unprocessed A-roll audio, loudnorm only (-14.9 LUFS). Rendered CRF 16 / slow preset, AAC 256k.
- v10 blocked: the California Surf WAV in Frame.io 06 is an empty entry (the Mac session's first upload failed with a 403). The split-screen clips are only on the T7 (`01 - FOOTAGE/Scouting Luna/`). The Mac session won't upload them on another session's request and needs Kai's OK. Once the WAV arrives, `scripts/mix_music.sh DRAFT SONG OUT 12` does the music mix (tested with a stand-in track).
- v10b (12/09): Kai OK'd the Mac session's upload; the WAV and both split clips are now in Frame.io 06. Split screen 21.03–22.23s: three 1080×636 panels with 6px black gutters. Top: VID_…123957_139 @4.0s; centre: LunaV1 smile @23.45s (crop y 582); bottom: VID_…125535_150 @7.0s. Both Luna clips are I-LOG with no LUT on hand, so they're graded with curves `0/0 0.2/0.08 0.5/0.47 0.8/0.88 1/1`, sat 1.55, contrast 1.08 (top gamma 0.92, bottom 1.15). Captions in that window sit on the lower gutter (y 1281). Music: California Surf from 0:12, `scripts/mix_music.sh … 12 9`. Measured over 0.8–24.8s: voice -14.9 LUFS, music -26.7 LUFS (~12 dB under). It comes up to -24 on the end card. Mix -13.4 LUFS, peak -1.0 dBFS. A first pass with heavier ducking put the music 23 dB under, almost inaudible, so the duck is now ratio 2 / threshold 0.1.
- Final (12/09, Kai): v10b approved. His one catch, which he let go: the 2nd Luna example (stall/table shot, ~4.7s) went out ungraded/flat. → grade every log clip (playbook §2b).
- Posted: scheduled via Metricool for 2026-12-09 3:15 PM PT on Instagram (Reel), TikTok and YouTube (Short). Caption: "FREE pocket camera workshop in LA 🎥 / Sat, Dec 12 · 12 PM · Film Tools, Burbank / …". The final is in Frame.io 05 FINAL EXPORTS (file b7766d94…); the T7 copy was asked of the Mac session.
- 7-day numbers:
- Lesson: 11 rounds from V1 to final. Most notes were house style that now lives in playbook §2b (captions, logos, literal B-roll, 1:1 sample footage, tight joins, no voice processing, music at the drop ~12 dB under, end card lockup).
