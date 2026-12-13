---
name: animations
description: Titles, motion graphics and effects for Jani's (@builtbyjani) Reels: her title pack (WordSlam, FlyingWords, LightbulbPop), reference looks (ReachPull, OneWordTruth, BrightTitle), HyperFrames graphics, girly templates and the named Effects/. Use when a Reel needs a title, hook effect, counter, checklist, sticker, sparkle or transition. Always allowed for every department.
---

# /animations

## Where each one comes from (one tool per job)
- **Titles and hooks:** `~/claude-code/creator-os/titlepack` (WordSlam, FlyingWords, LightbulbPop, Storyboard) and
  `~/claude-code/creator-os/reference-looks` (ReachPull, OneWordTruth, BrightTitle). Render transparent ProRes 4444:
  `npx remotion render src/index.ts <Comp> out/<name>.mov --codec=prores --prores-profile=4444 --props=props/<post>.json`
  (make the props file from the hook text on the Reel's Notion page).
- **Graphics:** HyperFrames: counters, Bow Counter, glass checklists, tool tiles, tutorial picture-in-picture card,
  comment cards, CTA stickers, sparkle bursts, scrapbook frames, glitter wipes.
- **Visual hooks:** `visual-hooks` (Orbit 360, Vanish, Sticker Peel): 5-second test first.
- **Named effects:** Notion "Effects Library" page (Frame Break, Headline Wall, Glass Type, Orbit, Spotlight, UI World,
  Vertigo, Papercut, Couch Wall, Zoom Through Cut, Digital Zoom, Pull Back Reveal). Higgsfield only for AI camera
  moves, cost stated first and Jani's yes.

## Rules
- Max **3 signature effects** per Reel; never the previous post's signature effect, hook or template.
- Motion: ease in/out (no linear moves), pops 4 frames, fades 6-8 frames, transitions 3-8 frames, holds long enough
  to read (about 0.4 s per word).
- Text behind her uses a clean cut-out (no halo); palette from the Reel's page; safe zone respected.
- Every graphic gets its sound from the in-house library (sparkle whirl, bubble bloop, rubber-stamp thunk, air swish,
  glass tinks...), never whoosh/pop on every cut.
- Pull one frame at each animation moment for /edit-qa.
