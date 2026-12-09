---
name: edit-short
description: Edit one of Kai's shorts from raw clips to a posted video — first draft in his house style, revisions from his Frame.io comments, final render, delivery to Frame.io / T7, and scheduling in Metricool. Use whenever Kai hands over footage for a short, leaves notes on a draft, or approves a final.
---

# Edit a short (Kai's house style)

Kai has authorized the whole post-production chain (12/09): make the edits, render, move files,
deliver and schedule without asking at each step. Still ask before anything that deletes his files,
spends money, or posts under a name other than his own.

## 1. First draft
Read `EDITING_PLAYBOOK.md` §2b (first-draft checklist) and follow every point. It's what took the
Film Tools promo 11 rounds; the first draft should already have all of it. Then the rest of the playbook.

Pipeline (scripts in `scripts/`, project files in `projects/<date>-<slug>/`):
1. Transcribe; pick takes; write the A-roll EDL → `cut_edl.py EDL KEY SRC OUT` (frame-exact, -14 LUFS,
   `punch` for the opening snap zoom).
2. B-roll items → `broll_overlay.py` (`box` for 1:1 sample footage, `track`/`ty` for face-centred
   crops, `fit`, `grade`). Build a 3-way split as its own 1080×1920 clip and overlay it as one item.
3. Captions → `captions.py WORDS OUT --mode one --static --soft --font "Montserrat SemiBold" --size 92
   --y 1120 --emph … --skip <brand names> --zone <per-shot moves>`. Logos as PNG overlays in the
   skipped slots (white, soft shadow, `assets/*_ov.png`).
4. End card ASS + logo lockup PNG.
5. Render: libx264 CRF 16, preset slow, High, yuv420p, 30fps, AAC 256k.
6. Music: `mix_music.sh DRAFT SONG OUT <beat-drop sec> 9`, then check that the music under speech is
   ≥6–10 dB under the voice (aim ~12).
7. Look at frames from every shot before sending: no flat log footage, no caption over a face or
   logo, no clipped words at cuts.

## 2. Revisions
- Kai's Frame.io comments: `read_comments` on the draft; timestamps are 30fps SMPTE on that draft's
  timeline. Re-time everything after any cut that changes length.
- After each round: playbook rule (source-tagged) + `FEEDBACK_LOG.md` line, commit, push.

## 3. Delivery (on Kai's approval)
1. Frame.io: move the final into the project's `05 FINAL EXPORTS` folder.
2. T7: ask the Mac session (Kai's Mac, bridge) to save it to
   `/Volumes/GOH T7 BLUE/01 ACTIVE PROJECTS/<project>/05 - FINAL EXPORTS/`. It may need Kai's OK in
   that session. Tell him if so.
3. Metricool (brand "Kai Goh", blogId 8502212, America/Los_Angeles): schedule Instagram Reel, TikTok
   and YouTube Short at the time Kai gives, with the Frame.io download URL as media (Metricool copies
   it). YouTube: `madeForKids` false, title ≤100 chars with `#shorts`.
4. Caption formula: line 1 = the offer + place in plain words ("FREE pocket camera workshop in LA");
   line 2 = when · where; 2–3 lines on what you get and who it's with (@ the partners); a low-friction
   CTA ("just pull up", "tag a friend who…"); 5–7 hashtags (brand, product, city, topic).
5. Log the post (date, platforms, caption) in `FEEDBACK_LOG.md`; 7 days later fill in the numbers.
