---
name: video-style7
description: "Edit a video in the Native Stories style: Looks like an Instagram story sequence: progress bars, sticker captions, link sticker. Use when the user says /video-style7, \"style 7\", \"Native Stories style\", or asks to edit a video with this look."
---

# /video-style7: Native Stories

**Group:** Full caption and edit looks

Looks like an Instagram story sequence: progress bars, sticker captions, link sticker.

From the creator's Mac style list (not one of the 49 picked on the Video Style Board).

## Spec

| | |
|---|---|
| Captions | Sticker-style white boxes, slightly rotated, one per phrase. |
| Type | Inter Black |
| Palette | `#ffffff` `#0a66ff` `#de6262` |
| Pacing | Segments of 2–4 s, each with its own progress bar. |
| Transitions | Tap-through and cube transitions. |
| Sound | Trending audio or raw voice. |
| Best for | Behind the scenes, ads that should not look like ads. |

**Needs:** Phone footage; works with raw clips.

**Watch out:** Feels organic and blends into the feed. Low production value by design, so it is a poor fit for premium positioning.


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
- https://github.com/pycodebr/heditor (stories ad format)
