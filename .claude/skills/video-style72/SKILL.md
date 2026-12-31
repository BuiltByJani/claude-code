---
name: video-style72
description: "Edit a video in the Laptop Tour style: one laptop by a window, a serif line above the screen, and a real product shown on the screen in quick beats. Use when the user says /video-style72, \"style 72\", \"Laptop Tour\", or wants to show or sell a dashboard, app, template or website without filming a face."
---

# /video-style72: Laptop Tour

**Group:** Layouts

One laptop by a window. A serif line sits above the screen, and the real product plays on it in quick beats.

Reverse engineered from a reference Reel. Technique only: no footage, words or music from it.

## Spec

| | |
|---|---|
| Captions | One serif headline above the laptop, two short lines, second line italic. One idea per beat. |
| Type | Instrument Serif (headline), DM Sans (small interface text) |
| Palette | `#f7f4ee` `#16264a` `#a9c4ea` `#e3a0b0` |
| Pacing | 16 to 20 s. Opening 3.5 s, then a new screen every 2 to 3.5 s, call to action for the last 4 s. |
| Transitions | Quick crossfades inside the screen. The laptop never leaves the frame. |
| Sound | Music led, no voice. Soft whoosh on the opening, key clicks on typing, a tick on each checkbox. |
| Best for | Dashboards, apps, templates, websites, digital products. |

**Needs:** a working copy of the product to record, with sample data in it, and either about 20 s of a real laptop filmed by a window (locked tripod, screen on plain green) or a rendered laptop scene. No paid credits needed.

**Watch out:** Faceless and music only, so it builds less trust than a talking video. A real filmed laptop is more believable than a rendered one.

## The beats

1. **0 to 3.5 s, the assembly.** The product's own pieces (cards, days, tiles, names) fly in and build one shape on the screen, under a quoted request such as "Claude, make me a ...". Pieces are already moving on frame 0.
2. **3.5 to 6.5 s, the size of it.** The most impressive real screen, with one true number.
3. **6.5 to 10 s, the proof.** Type a request with a visible cursor and show the answer. Push in until the text is readable on a phone.
4. **10 to 16 s, three quick benefits.** One screen and one short line each.
5. **16 to 20 s, the call to action.** "Comment WORD" stays up for the full 4 s. The pieces fly back out so the last frame matches the first and the video loops.

## How to apply it

1. **Record the real product.** Drive it in a browser at a fixed clock (Playwright `page.clock`, one screenshot per frame) so the motion is smooth and repeatable. Zoom the page until the text reads on a phone.
2. **Use sample data.** Never show private notes, messages, clients, money or internal numbers. Check every recorded screen for them before editing.
3. **Place it on the laptop.** Map the recording to the four screen corners with a perspective transform, and add a light reflection over it.
4. **Move the camera a little on every beat:** pull back for a whole screen, push in for text. Keep the headline clear of the laptop's edge at every zoom.
5. **Check the claims.** Every number and feature named must be in what the buyer gets.
6. **Have the link ready first.** The comment word needs a working auto-reply and a live page before posting.

## Rules for every edit (all styles)

- **Your words, your voice.** Captions use the creator's exact spoken words from the transcript. Fix spelling only; never rewrite, summarize or "improve" what they said. This style has no voice, so show the on-screen lines for approval.
- **Format:** 1080×1920 (9:16), 30 fps (60 fps when the style uses speed ramps), H.264 MP4.
- **Instagram safe zones:** keep captions and key graphics out of the top 220 px and bottom 420 px (Reels UI covers them) and away from the right edge (like/comment buttons).
- **Audio:** voice always on top. Mix to about −14 LUFS integrated, music bed 18–22 dB under the voice, true peak below −1 dBTP.
- **Hook:** the first 1.5 s must already show this style's signature move. Never open on a slow fade.
- **Check needs first.** Read the "Needs" line before touching footage. If anything is missing, tell the user right away in one message, listing everything missing at once. Don't start and stop later.
- **QA before delivery:** watch the full render once at phone size. Check caption spelling, no caption sits in a safe zone, no frozen frames, no audio clipping, and the hook lands in the first 1.5 s.

## Sources

Spec measured from one reference Reel supplied by the creator (timing, layout and structure only; no footage, words or music copied).
