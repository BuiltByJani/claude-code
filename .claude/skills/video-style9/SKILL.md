---
name: video-style9
description: "Edit a video in the Variety Show Pop style: Interview clips dressed like a TV variety show: key-phrase cards, emoji stickers, chapter titles. Use when the user says /video-style9, \"style 9\", \"Variety Show Pop style\", or asks to edit a video with this look."
---

# /video-style9: Variety Show Pop

**Group:** Full caption and edit looks

Interview clips dressed like a TV variety show: key-phrase cards, emoji stickers, chapter titles.

Approved on the Video Style Board.

## Spec

| | |
|---|---|
| Captions | Key phrases pop out as rotated sticker cards; normal captions underneath. |
| Type | Inter Black |
| Palette | `#ffe066` `#ff6fb5` `#e91e63` `#ffffff` |
| Pacing | Follows the conversation, with a sticker or card every 3–4 s. |
| Transitions | Chapter title cards between topics. |
| Sound | Cartoon boings, laugh-track-style stingers. |
| Best for | Podcast and interview clips, collabs, funny moments. |

**Needs:** Interview or podcast footage.

**Watch out:** Makes plain interview footage fun to watch. Can tip into cheesy for serious topics.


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
- https://github.com/op7418/Video-Wrapper-Skills (variety-show effects)
