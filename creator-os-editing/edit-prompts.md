# Edit Prompt Breakdown: "Words Behind My Head" kinetic-caption reel

> **CREATOR OS RULES OVERRIDE THIS FILE (added Nov 28 2026).** When anything below conflicts with the Creator OS playbook, the playbook wins:
> - **Technique only.** Never reuse the reference creator's script, exact words, rooms, music or handle. Build every edit on Jani's own script and one of her proven formulas.
> - **Ask before every edit:** reference video, opening hook, effects and caption style, and what the edit needs from her (footage, linked Mac, credits).
> - **Safe zone (1080×1920):** nothing in the top 250 px or the bottom 420 px. Move any text placed above Y 13% or below Y 78% inside that band.
> - **Colour:** never red or orange text. Rotate the palettes (Blush & Orchid, Lilac Dream, Rose Gold, Gold Hour), never the same one two posts in a row. Gold isn't the default.
> - **Max 3 signature effects per Reel**, never the previous post's signature effect. The full reference recipe is a menu to choose from, not a checklist.
> - **Edit order:** clean audio → speed 1.1x (story) / 1.15–1.2x (teaching) → cut gaps over 0.15 s (keep ~120 ms of breath) → captions → effects, music, SFX → /edit-qa.
> - **Swearing:** censored on screen (sh*t) and beeped in the audio.
> - **Cost:** text and graphics in HyperFrames or Remotion (free). Higgsfield or other paid generations only after stating the cost and getting her OK.
> - **Edits are built in Claude Code on her Mac** (`~/claude-code/creator-os`), then they go through Quality and the Critic before she sees anything.


**Source:** 15.3s, 9:16 vertical (720×1280), 30fps, talking-head + dance/walk B-roll.
**Format:** Kinetic typography reel where the captions *are* the content. Every phrase gets a new type style, and most text sits **behind the subject** (depth-masked).

---

## 1. Style DNA (give this to the agent first)

```
STYLE GUIDE: apply to every edit
- Aspect 9:16, 1080×1920 export, 30fps, ~15s total.
- Color grade: warm tungsten/amber. Deep brown shadows, orange-gold highlights, slight film grain, lifted blacks. Moody "lamp-lit apartment" look.
- Captions are word-by-word (1–3 words on screen at a time), timed to the exact syllable.
- Every phrase uses a DIFFERENT type treatment. The caption style literally illustrates what the word says
  ("glowing letters" glows, "big white capitals" is big white caps, "chunky italics" is chunky italic).
- Default: text is placed BEHIND the subject using subject segmentation / rotoscope mask, so the person occludes the letters.
- Text animates in with a blur-to-sharp fade (≈4–6 frames), often with slight 3D rotation/perspective. It exits with a motion-blur fly-out or dissolve.
- Type families used: (a) elegant serif italic (Instrument Serif / Playfair Italic), (b) clean rounded sans (Inter / SF Pro Rounded),
  (c) heavy condensed caps (Bebas Neue / Anton), (d) chunky bold italic sans (Inter Black Italic), (e) monospace micro-labels.
- Small creator handle + Instagram glyph pinned top-right at ~40% opacity throughout.
- Pacing: a cut or a big visual change every 1–2.5s. No dead frames.
- Audio: continuous VO, no gaps longer than 0.3s. Add a whoosh on each text fly-in, an impact hit on "OH SH*T", a riser into the flash transition, and a subtle low music bed.
```

---

## 2. Shot list / timeline

| Time | Scene | VO (approx.) | Caption treatment |
|---|---|---|---|
| 0.0–1.6 | Wide, side profile by gold curtains, gesturing confused | "Wait, how are these words…" | Serif italic "Wait," then sans words orbiting in 3D perspective around head |
| 1.6–2.7 | **Hard cut** to subject cut out, B&W, on clean white background | "…behind my head?" | Big black serif italic "behind my *head?*" with a bronze 3D ribbon swooshing around/behind the body |
| 2.7–3.0 | Cut to hallway, hands in pockets, looks up | (beat) | Previous text blurs out top-left |
| 3.0–4.7 | Reacts, ducks/runs out of frame (camera shake) | "OH SH*T" | Grey 3D-extruded caps, motion blur in, letters **shatter into particles** |
| 4.7–5.0 | **Overexposed white flash / bloom transition** | (riser) | none |
| 5.0–6.0 | Walks toward camera down hallway | "Every time I move…" | Small sans "every", then giant condensed "I MOVE" behind subject |
| 6.0–7.5 | Medium wide, living room, lamp | "…it switches up," | "it switches up" in sans **morphs into serif italic** mid-phrase |
| 7.5–8.5 | Same shot, background darkened | "glowing letters," | White text with heavy bloom/glow, shifts to blue glow; scene exposure dips |
| 8.5–10.0 | Same, slight push-in | "big white capitals," | Huge stacked condensed white caps BIG / WHITE / CAPITALS, then tilts away in 3D |
| 10.0–11.3 | Punch-in to medium, then extreme close-up | "chunky italics." | Chunky bold italic at chest height; ECU with smoke/motion-blur whip as transition |
| 11.3–13.0 | **New scene:** seated at desk, dark room, frame on wall | "I've set Claude Code up to design all my…" | the brand name in the palette keyword colour (orchid #A66BFF) with its logo mark, small white lead-in words |
| 13.0–14.0 | Same | "…captions," | Serif italic "captions," with **typographer annotation lines**: X-HEIGHT, BASELINE, "WGHT 540 TRACK +0" in mono |
| 14.0–15.3 | Same, hand gestures | "even the words behind the…" | Words scattered in 3D space at different depths, some blurred (depth of field), placed around head |

---

## 3. Edit prompts, step by step

Run these in order. Each one is self-contained and can be pasted as is.

### Prompt 1: Assembly / rough cut
```
Assemble a 15-second 9:16 rough cut from my clips, in this order:
1) side-profile wide shot (confused gesture) 0–1.6s
2) same moment as a B&W subject cutout on pure white background 1.6–2.7s
3) hallway shot looking up 2.7–3.0s
4) reaction / duck-out-of-frame shot 3.0–4.7s
5) white flash transition 4.7–5.0s
6) walking toward camera 5.0–6.0s
7) living-room medium wide 6.0–10.0s
8) punch-in medium + extreme close-up 10.0–11.3s
9) seated desk talking-head 11.3–end.
Cut tight on the VO: remove every breath and pause over 0.15s. Keep the energy continuous.
```

### Prompt 2: Color grade
```
Grade every clip to match: warm amber/tungsten look, deep chocolate-brown shadows, orange-gold highlights,
slightly lifted blacks, low saturation in greens, light 35mm grain. Match skin tones across all shots.
Exception: the white-background shot at 1.6–2.7s is desaturated to pure B&W with the background at 100% white.
```

### Prompt 3: Subject masking (needed for text-behind-subject)
```
Generate a per-frame subject segmentation mask (person + hoodie + hands + hair) for every shot.
I will use it to place captions between the background and the subject layer.
Make edges clean around the hood and fingers. Feather 1–2px.
```

### Prompt 4: Opening hook captions (0–2.7s)
```
Add captions for "Wait, how are these words behind my head?":
- "Wait," in white serif italic (Instrument Serif Italic), left of the subject's face, blur-in over 5 frames.
- "how are these words" in white rounded sans, each word appearing on its own and arranged on a tilted 3D arc
  that orbits BEHIND the subject's head (use the subject mask so the head occludes the letters).
- On the cut to the white-background shot: "behind my" small black serif italic, then "head?" very large black
  serif italic. Animate a glossy bronze/gold 3D ribbon that swoops in from the top, wraps behind the subject and
  in front of the text, and exits bottom-left.
Add a soft whoosh on each word and a bigger swoosh on the ribbon.
```

### Prompt 5: Reaction beat (2.7–5.0s)
```
At 3.0s add "OH" then "SH*T" in light-grey heavy sans with a 3D extrusion, slightly rotated, behind the subject.
Fly in with strong motion blur. On "SH*T", shatter the letters into small white particles that scatter downward.
Add handheld camera shake (medium intensity, 8 frames) as the subject ducks out of frame.
Add an impact/boom SFX on "SH*T".
At 4.7s: overexposed white flash transition. Ramp exposure +3 stops with heavy bloom over 4 frames, then
dissolve into the walking shot. Riser SFX leading into it.
```

### Prompt 6: "Every time I move, it switches up" (5.0–7.5s)
```
- "every" small white sans at chest height, fading in as the subject walks forward.
- "I MOVE" giant white condensed caps (Bebas Neue), filling the top third, placed BEHIND the subject.
  Slight scale-up (100→105%) while on screen.
- "it switches up," starts in white rounded sans, then halfway through MORPHS into serif italic
  (crossfade between the font versions with a 3-frame blur). The style change is the joke, so make it obvious.
```

### Prompt 7: Style-says-what-it-is captions (7.5–11.3s)
```
Each caption must look like what it says:
- "glowing letters": white text with a strong outer glow/bloom. Drop background exposure ~30% while it's on screen.
  On "letters", shift the glow to electric blue.
- "big white capitals": huge stacked white condensed caps BIG / WHITE / CAPITALS at top-right, behind the subject.
  Exit by rotating backward in 3D (rotateX ~60°) with motion blur.
- "chunky italics.": extra-bold italic sans, white, at chest height. Starts blurred and snaps sharp.
Camera: slow digital push-in through this section, then a hard punch-in to an extreme close-up at ~10.8s
with a smoky motion-blur whip that transitions into the desk scene.
```

### Prompt 8: Reveal / CTA section (11.3s–end)
```
Desk talking-head section:
- "i've set" small white lowercase sans, then the brand name in orchid #A66BFF (palette keyword colour), medium-weight sans,
  with an orchid #A66BFF logo mark to the right. Place it behind the subject's head.
- "up to design all my" small white sans, then "captions," large serif italic.
- On "captions," draw typographer annotation guides: thin white hairlines at the baseline and x-height, with tiny
  monospace labels "X-HEIGHT", "BASELINE", "WGHT 540 TRACK +0". Lines draw on left→right over 6 frames.
- "even the words behind the…": scatter each word at a different 3D depth around the head. Apply depth-of-field
  so far words are blurred, and parallax-drift them slightly. Some sit behind the head (masked), some in front.
```

### Prompt 9: Global finishing
```
- Pin a small Instagram glyph + "@MYHANDLE" in the top-right safe area at 40% opacity for the whole video.
- Keep all captions inside the 9:16 safe zone (avoid the bottom 18% and right 12% UI areas).
- Mix: VO at -14 LUFS integrated, music bed -28 dB under the voice, SFX peaks at -6 dB.
- Export 1080×1920, H.264, 30fps, high bitrate.
```

---

## 4. One-shot master prompt (if your agent prefers one instruction)

```
Make a 15-second 9:16 kinetic-typography reel from my footage in the style of "words behind my head".
Warm amber tungsten grade. Word-by-word captions synced to my VO, with every phrase in a different type style
that illustrates its own meaning (glowing text glows, "big white capitals" is huge white caps, "chunky italics" is
chunky italic). Use subject segmentation so most text sits BEHIND me. Blur-in entrances, 3D rotation, motion-blur exits.
Beats: confused hook by the curtains → cut to B&W cutout on white with a bronze ribbon wrapping me on "behind my head?"
→ "OH SH*T" shatter + camera shake → overexposed flash → walking in on "every time I move" (giant condensed caps)
→ font morphs on "it switches up" → glowing / big white capitals / chunky italics section with push-in → punch-in
whip → desk reveal: "I've set Claude Code up to design all my captions" with the brand name in palette colours and
typographer annotation lines (baseline, x-height, weight/tracking labels) → 3D depth-scattered words to end.
Cut or change something every 1–2.5s, no pauses, whoosh SFX on text, impact on the swear, riser into the flash.
```

---

## 5. Shooting checklist (so the edit works)

- Wear a dark hood/hoodie against a lighter warm background. Strong silhouette contrast makes masking clean.
- Leave **headroom** above you in every shot. That space is where the behind-the-head text goes.
- Shoot the hook line twice: once normally, once against a plain wall or backdrop (for the white cutout shot).
- Get one walking-toward-camera take, one medium-wide performance take, one ECU, and one seated desk take.
- Use practical lamps in frame for the warm glow.
- Write a script where each caption line names a visual style. That's the hook mechanic.
