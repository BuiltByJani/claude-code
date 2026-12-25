---
name: video-style26
description: "Edit a video in the Anamorphic Epic style: Blockbuster teal-and-orange color grade with letterbox bars. Use when the user says /video-style26, \"style 26\", \"Anamorphic Epic style\", or asks to edit a video with this look."
---

# /video-style26: Anamorphic Epic

**Group:** AI-generated looks

Blockbuster teal-and-orange color grade with letterbox bars.

Approved on the Video Style Board.

## Spec

| | |
|---|---|
| Captions | Clean serif captions. |
| Type | Cinzel |
| Palette | `#0f4c5c` `#e36414` `#000000` |
| Pacing | Slow, cinematic holds. |
| Transitions | Lens flares, fades to black. |
| Sound | Epic orchestral. |
| Best for | Travel, transformations, launches, "movie trailer of my life". |

**Needs:** Your footage graded, or AI scenes for faceless versions.

**Watch out:** Makes anything look like a movie. Common look; it's the grade, not the idea, so the story has to carry it.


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
- https://github.com/su6osec/faceless-shorts (teal_orange / anamorphic_epic)
