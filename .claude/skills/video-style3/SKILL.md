---
name: video-style3
description: "Edit a video in the Karaoke Line style: A full caption line on screen with the spoken word lit up as you talk. Use when the user says /video-style3, \"style 3\", \"Karaoke Line style\", or asks to edit a video with this look."
---

# /video-style3: Karaoke Line

**Group:** Full caption and edit looks

A full caption line on screen with the spoken word lit up as you talk.

From the creator's Mac style list (not one of the 49 picked on the Video Style Board).

## Spec

| | |
|---|---|
| Captions | 3–5 words visible, active word highlighted with a purple pill. |
| Type | Montserrat ExtraBold / Inter Black |
| Palette | `#ffffff` `#7c4dff` `#11131a` |
| Pacing | Medium. Silence cuts, occasional slow push-in. |
| Transitions | Hard cuts, soft crossfade between sections. |
| Sound | Light music bed, minimal SFX. |
| Best for | Tutorials and 45–90 s explainers where people need to follow every word. |

**Needs:** Your talking-head footage.

**Watch out:** The most readable style and good for sound-off viewers. The least eye-catching in the first second.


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
- https://github.com/remotion-dev/template-tiktok (official template)
- https://github.com/mrpaidsocial/mrpaidsocial-video-editor-agent (reel-recut)
