---
name: video-style40
description: "Edit a video in the Knockout Text Portal style: Your video plays inside giant letters on black, then the camera flies through the letters into the full shot. Use when the user says /video-style40, \"style 40\", \"Knockout Text Portal style\", or asks to edit a video with this look."
---

# /video-style40: Knockout Text Portal

**Group:** Hooks and openers

Your video plays inside giant letters on black, then the camera flies through the letters into the full shot.

Approved on the Video Style Board.

## Spec

| | |
|---|---|
| Captions | One giant word as a window into the footage. |
| Type | Anton |
| Palette | `#000000` `#ffffff` |
| Pacing | 1.5–2 s opener, then normal edit. |
| Transitions | Zoom-through the letters. |
| Sound | Rising whoosh into a hit. |
| Best for | Openers, hooks, chapter starts. |

**Needs:** Any footage.

**Watch out:** One of the strongest scroll-stopping openers. Use it once per video, at the start.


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
- https://github.com/Rythamo8055/kinetic-typography-kit (knockout + zoom-through)
- https://github.com/yassinebssl/claude-code-edits (ZoomThrough)
