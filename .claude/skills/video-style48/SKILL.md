---
name: video-style48
description: "Edit a video in the Zoom Grid style: Pull back to a wall of your moments, glide across, then dive into another clip. Use when the user says /video-style48, \"style 48\", \"Zoom Grid style\", or asks to edit a video with this look."
---

# /video-style48: Zoom Grid

**Group:** Camera moves and transitions

Pull back to a wall of your moments, glide across, then dive into another clip.

Approved on the Video Style Board.

## Spec

| | |
|---|---|
| Captions | Clean captions. |
| Type | Inter |
| Palette | `#111111` `#7c4dff` `#ffd400` |
| Pacing | Grid moment between sections. |
| Transitions | Pull back, glide, dive in. |
| Sound | Whooshes. |
| Best for | Recaps, montages, "my year", multi-topic videos. |

**Needs:** Several clips of you.

**Watch out:** Great section transition. Needs several clips.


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
- https://github.com/yassinebssl/claude-code-edits (ZoomGrid)
