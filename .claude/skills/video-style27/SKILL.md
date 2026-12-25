---
name: video-style27
description: "Edit a video in the Hologram style: You appear as a flickering holographic projection. Use when the user says /video-style27, \"style 27\", \"Hologram style\", or asks to edit a video with this look."
---

# /video-style27: Hologram

**Group:** AI-generated looks

You appear as a flickering holographic projection.

Approved on the Video Style Board.

## Spec

| | |
|---|---|
| Captions | Typed monospace captions. |
| Type | JetBrains Mono |
| Palette | `#020b14` `#55ffff` `#00aaaa` |
| Pacing | Steady, with flicker glitches. |
| Transitions | Hologram flicker on/off. |
| Sound | Sci-fi hum, data blips. |
| Best for | AI and tech topics, futuristic announcements. |

**Needs:** Footage with background removal, or AI scenes. Record on a plain white wall.

**Watch out:** Cool, futuristic hook. A novelty for one-off posts.

## Filming rule: white wall

This style cuts you out of the background. **Record in front of a plain white (or very light) wall**, about 1–1.5 m in front of it, with even, soft light on your face and no shadows on the wall. Wear something that contrasts with the wall (not white). Phone on a tripod, exposure and focus locked, HDR Video off. A busy room makes the cut-out edges look cheap. Say this in the filming notes before the user films, never after.

## How to apply it

1. **Script first.** Use the creator's own script or voiceover. Don't write new lines in their name unless they ask; if they do, write in their voice and show it for approval.
2. **Shot list.** One visual per sentence or beat (about 2–3 s each). Write a generation prompt per shot that locks the look: the palette and style words above, the same character description in every prompt, 9:16.
3. **Confirm cost before generating.** AI generation uses the user's credits (Higgsfield is connected; ElevenLabs and OpenArt can also generate). Tell the user the number of shots and the estimated cost, and get a yes before the first generation.
4. Generate. Keep the character consistent: reuse the same reference image or character sheet for every shot.
5. Assemble the shots on the voiceover, add captions and transitions to the spec, add sound, run the QA checklist.
6. If the look uses the creator's face (reveal, teleport), show the result is AI where it would otherwise mislead viewers.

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
- https://github.com/su6osec/faceless-shorts (hologram style)
