---
name: dead-space
description: Remove dead space from Jani's (@builtbyjani) talking takes: silences, ums, false starts, repeated lines and gaps over 0.15 s, while keeping breaths natural and her deliberate emotional pauses. Use on every talking take after audio cleanup, or when someone says dead space, cut the silences, tighten it, remove pauses, cut the ums. Always allowed for every department.
---

# /dead-space — tight, never choppy

## Rules
- Cut every gap over **0.15 s**, keeping about **120 ms** of air on each side so words never clip.
- Remove ums, false starts, repeated words and repeated lines (keep the BEST take of each line).
- **Keep deliberate pauses:** on story, grief, faith and confession Reels keep any pause over **0.6 s** that sits
  after a hard line. Keep laughs and real reactions.
- Speed after cutting: 1.1x story/emotional, 1.15-1.2x list/teaching, never over 1.2x, pitch kept natural.

## Steps
1. Clean audio first (adobe-cleanup-audio, or a light `highpass=f=80,afftdn=nf=-25` if unavailable).
2. Use the **cut-video** skill when installed (word-accurate cuts). Tell it the Reel type so it keeps the right
   pauses (its default is very aggressive).
3. Without it, find silences: `ffmpeg -i talk.mov -af silencedetect=noise=-32dB:d=0.15 -f null - 2>&1 | grep silence_`
   and build keep-ranges with 0.12 s padding; check the transcript for repeats.
4. Render, then listen to every cut point: no clipped first/last syllable, no double breath, no pop. Fix by moving
   the cut 1-2 frames.
5. Write the cut list (in/out times, what was removed) to the edit notes so any cut can be put back.
