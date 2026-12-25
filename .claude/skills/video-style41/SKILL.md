---
name: video-style41
description: "Edit a video in the Glass Widgets style: Smoked-glass phone widgets float in the room behind you: a clock, a song, a notification that drops in. Use when the user says /video-style41, \"style 41\", \"Glass Widgets style\", or asks to edit a video with this look."
---

# /video-style41: Glass Widgets

**Group:** Things behind me

Smoked-glass phone widgets float in the room behind you: a clock, a song, a notification that drops in.

Approved on the Video Style Board.

## Spec

| | |
|---|---|
| Captions | Clean captions; the notification carries the key line. |
| Type | Inter (iOS feel) |
| Palette | `#ffffff40` `#2c2f38` `#ffffff` |
| Pacing | A widget animates on each point. |
| Transitions | Notification drop-ins, glass blur. |
| Sound | iPhone-style tap and ding. |
| Best for | Tech, productivity, "day in my life", app tips. |

**Needs:** Footage of you with a clean background (a plain wall or seamless is best) so you can be cut out. A person-cutout tool runs on it. Record on a plain white wall.

**Watch out:** Very current and polished. Must feature real info (your real song, your real numbers).

## Filming rule: white wall

This style cuts you out of the background. **Record in front of a plain white (or very light) wall**, about 1–1.5 m in front of it, with even, soft light on your face and no shadows on the wall. Wear something that contrasts with the wall (not white). Phone on a tripod, exposure and focus locked, HDR Video off. A busy room makes the cut-out edges look cheap. Say this in the filming notes before the user films, never after.

## How to apply it

1. Get the footage (uploaded file or direct download link). Transcribe with word-level timestamps.
2. Rough cut: remove silences over 0.25 s, false starts and repeated takes. Keep the creator's best take of each line.
3. Build captions to the spec above (font, size, colors, animation, position).
4. Add the motion moves from Pacing and Transitions at the moments the spec names.
5. Add sound from the Sound line, then mix to the audio rule.
6. Render and run the QA checklist.

**Ways to produce it, best to simplest:**
- **Automated render here:** Remotion or HyperFrames composition built from the spec. This needs the footage file in this session.
- **Connected editors:** Eddie AI or AI Producer by OpusClip (OpusClip's own connector needs its Pro plan or higher).
- **Manual (CapCut / Premiere):** give the user a step-by-step list with exact font, size, hex colors, animation preset names and timings.

## Rules for every edit (all styles)

- **Your words, your voice.** Captions use the creator's exact spoken words from the transcript. Fix spelling only; never rewrite, summarize or "improve" what they said.
- **Format:** 1080×1920 (9:16), 30 fps (60 fps when the style uses speed ramps), H.264 MP4.
- **Instagram safe zones:** keep captions and key graphics out of the top 220 px and bottom 420 px (Reels UI covers them) and away from the right edge (like/comment buttons).
- **Audio:** voice always on top. Mix to about −14 LUFS integrated, music bed 18–22 dB under the voice, true peak below −1 dBTP.
- **Hook:** the first 1.5 s must already show this style's signature move. Never open on a slow fade.
- **Check needs first.** Read the "Needs" line before touching footage. If anything is missing, tell the user right away in one message, listing everything missing at once. Don't start and stop later.
- **QA before delivery:** watch the full render once at phone size. Check caption spelling against the audio, no caption sits in a safe zone, no frozen frames, no audio clipping, and the hook lands in the first 1.5 s.

## Sources

Spec derived from these open-source projects (patterns only; no code or assets copied):
- https://github.com/yassinebssl/claude-code-edits (GlassWidgets)
- https://github.com/thisisfaizi/Video-Editing-Skill (Apple liquid-glass UI)
