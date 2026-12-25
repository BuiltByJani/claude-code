---
name: video-style56
description: "Edit a video in the AI Avatar Presenter style: An AI clone of you presents the script, with animated backgrounds and punch captions. Use when the user says /video-style56, \"style 56\", \"AI Avatar Presenter style\", or asks to edit a video with this look."
---

# /video-style56: AI Avatar Presenter

**Group:** AI-generated looks

An AI clone of you presents the script, with animated backgrounds and punch captions.

From the creator's Mac style list (not one of the 49 picked on the Video Style Board).

## Spec

| | |
|---|---|
| Captions | Bold punch captions. |
| Type | Anton |
| Palette | `#ffffff` `#ffe600` `#3b3f4a` |
| Pacing | Like a normal talking head; animated backgrounds behind. |
| Transitions | Background swaps per section. |
| Sound | Music bed, context-aware SFX. |
| Best for | Posting daily without filming; scripts you'd otherwise never record. |

**Needs:** A clone of your face and voice made in an avatar tool (HeyGen or similar), plus a script.

**Watch out:** Lets you scale output. Audiences often spot avatars and trust drops, so don't use it for your most personal content.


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
- https://github.com/Upload-Post/avatar-mix (HeyGen avatar + captions)
- https://github.com/andyhuo520/digital-human-koubo (digital human)
