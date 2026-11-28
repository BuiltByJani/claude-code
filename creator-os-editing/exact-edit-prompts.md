# Exact Edit Prompts: Frame-by-Frame Recreation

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


Built from frames sampled every 0.2s across the full 15.3s reel (9:16, 30fps).
Positions are given as % of frame (X from the left, Y from the top). "BEHIND" means the subject layer sits in front of the text.

---

## 0. Exact script and word timing

| Time | Words |
|---|---|
| 0.20 | Wait, |
| 0.60 | how |
| 0.80 | are |
| 1.00 | these |
| 1.20 | words |
| 1.40 | going |
| 1.70 | behind |
| 1.95 | my |
| 2.10 | head? |
| 2.80 | OH |
| 3.15 | SH*T |
| 5.00 | every |
| 5.35 | time |
| 5.60 | I move |
| 6.20 | it switches up, |
| 7.40 | glowing |
| 7.80 | letters, |
| 8.60 | BIG |
| 8.85 | WHITE |
| 9.05 | CAPITALS, |
| 10.15 | chunky |
| 10.40 | italics. |
| 11.40 | i've set |
| 11.60 | Claude Code |
| 12.40 | up to design all my |
| 13.00 | captions, |
| 14.00 | even |
| 14.20 | the words |
| 14.60 | behind |
| 15.00 | my head. |

> The video **loops**. It opens on "behind my head?" and closes on "behind my head.", with the same serif italic in the same spot above the head.

---

## 1. Global setup prompt (run first)

```
Project: 1080×1920, 30fps, 15.3s.
1. Run subject segmentation (person, hood, hair, hands, necklace) on every clip and keep the matte as its own layer.
   Layer order for EVERY shot, bottom to top: [Room/background] → [Text layer] → [Subject cut-out] → [Watermark].
   Text goes in front of the subject only where a beat says so.
2. Grade: warm tungsten amber. Shadows #1A0F08, mids brown-orange, highlights warm gold (#FFC27A),
   blacks lifted ~4%, saturation -10% except orange, fine 35mm grain at 8%, soft vignette at 20%.
3. Watermark: Instagram glyph with "@YOURHANDLE" in tiny caps below it, white at 70%.
   Position: top-right (X 90%, Y 12%) from 0.2s to 9.1s, then it JUMPS to mid-left (X 7%, Y 30%) from 9.2s to the end
   to keep clear of the text.
4. Default text animation: IN = 5-frame blur (20px → 0) + opacity 0 → 100 + scale 92 → 100%.
   OUT = 4-frame motion-blur slide in the direction of travel, plus a fade.
5. Cut all audio pauses over 0.15s. VO -14 LUFS. Low warm lo-fi bed at -28dB.
```

---

## 2. Beat-by-beat prompts

### BEAT 1 · 0.00–0.15 · "Matte flash" intro
```
ROOM: Curtain room (R1).
FX: For the first 4 frames, fill the subject's cut-out with pure glowing white (#FFFFFF) plus a 30px outer glow,
so the subject reads as a white silhouette against the curtains. Then cut to the normal subject on frame 5.
TEXT: "Wait," already on screen. White serif italic (Instrument Serif Italic), X 12%, Y 27%, height ~6% of frame.
SFX: soft "shhk" light-pop.
```

### BEAT 2 · 0.15–1.55 · Words orbiting around the head
```
ROOM: R1. Subject in side profile facing left, hands out, confused. Static camera.
TEXT:
- "Wait," white serif italic at X 12%, Y 27%. As new words arrive it rotates on Y and recedes left (scale 100 → 60%,
  rotateY -50°), finally sliding BEHIND the head and blurring out by 1.3s.
- "how", "are", "these", "words", "going": white rounded bold sans (SF Pro Rounded Bold / Nunito Black), lowercase,
  height ~4%. Each word appears on the RIGHT (X 75%, Y 20%) and travels left along an invisible 3D ring around the
  head (ring tilted ~15°, centred on the head). Words in front of the face are sharp; words passing behind the head
  shrink, darken, blur and get occluded by the subject matte. 3–4 words are visible at once, like a carousel.
SFX: soft whoosh per word, panned right → left.
```

### BEAT 3 · 1.55–2.75 · White-void hard cut + bronze ribbon
```
ROOM: R2, white void. HARD CUT on "behind". Same side-profile pose.
SUBJECT: high-contrast black & white, almost a silhouette (blacks crushed, background clipped to #F2F2F2).
TEXT (black #111):
- "behind" at 1.70s: bold high-contrast serif italic (Playfair Display Black Italic / Ogg Bold Italic), X 40–60%, Y 22%, height 4%.
- "my" joins on the same line at 1.95s ("behind my").
- "head?" at 2.00s: SAME font, 2.5× larger, X 35–95%, Y 26–33%. It blurs in from 40px to sharp over 6 frames,
  BEHIND the subject's head (the head occludes part of the "a").
RIBBON: 3D glossy bronze/caramel ribbon (gradient #5A3418 → #C08850 → #7A4A22, specular highlight). Starts at 1.75s
  as a stroke drawing on from the top-left, curls down in a "C", then sweeps across the frame twice horizontally:
  once BEHIND the torso at Y 62% and once IN FRONT of the arm at Y 72%. It's fully drawn by 2.2s and stays.
SFX: silk swoosh 1.75s, soft thump on "head?".
```

### BEAT 4 · 2.75–4.65 · "OH SH*T" reaction in the hallway
```
ROOM: R3, hallway. HARD CUT at 2.75s. Medium shot, subject facing camera, hands in pockets, shocked mouth.
CAMERA: at 3.1s the subject lunges at the lens. Add hard camera shake (±25px, rotation ±3°, 10 frames) plus motion blur.
  At 3.3s the subject ducks down and bolts out frame-right, hood up, until 4.6s.
TEXT: "OH SH*T", heavy condensed sans in caps, light grey #D8D8D8 with a rough stone/chalk texture, a dark drop shadow
  (#000 50%, offset 6px) and a slight 3D bevel. Rotated -8°. Position X 10–65%, Y 22%. BEHIND the subject.
  - "OH" blurs in at 2.80s (heavy blur, 4 frames).
  - "SH*T" flies in from the top-right at 3.15s, rotating 40° → -8° with motion blur, and slams into place.
  - At 3.5s white chips/debris particles break off the letters and fall with gravity (40–60 particles, 0.8s).
  - The text holds until 4.65s.
SFX: impact boom + debris crumble on "SH*T".
```

### BEAT 5 · 4.65–4.85 · Flash transition
```
Overexposure flash: ramp exposure +3 stops with heavy bloom (radius 80px) over 3 frames on the end of the hallway
shot, cut, then pull back down over 3 frames into the living-room shot.
SFX: riser into a soft "fwump".
```

### BEAT 6 · 4.85–7.10 · "every time I move" + font switch
```
ROOM: R4, living room. Wide shot: open doorway behind the subject, mushroom lamp right, boucle armchair bottom-right.
Subject walks out of the doorway toward the camera.
TEXT:
- "every" (5.00) then "every time" (5.35): white bold sans (Inter Bold), lowercase, height 3.5%, at waist level
  X 20–55%, Y 47%, BEHIND the subject's arm. At 5.6s the phrase slides down and blurs out.
- "I MOVE" (5.60): giant white condensed caps (Bebas Neue / Anton), height 11%, X 4–74%, Y 27–36%, BEHIND the head
  (the head covers the "M"). Light drop shadow. Blur-in over 4 frames. Holds until 6.15s, then blurs out.
- "it switches up," (6.20): starts in white bold sans, X 15–80%, Y 13%, with a horizontal motion blur.
  6.55–6.75 MORPH: crossfade with blur from the sans to white serif italic (Instrument Serif Italic), with a tiny
  "it" in bold sans above the "s". Final at 6.8s: "switches up," serif italic, height 5%.
  It exits upward with a blur at 7.0s.
SFX: whoosh in, a "tick-tick" glitch on the morph.
```

### BEAT 7 · 7.10–8.35 · Neon "glowing letters" + room colour wash
```
ROOM: R4, same shot. Subject turns slightly, hand gesture.
TEXT: "glowing" (7.40) and "letters," (7.80), rounded bold sans, height 5%, X 20–65%, Y 52% and 58%, chest height,
  IN FRONT of the body.
- 7.40: "glowing" fades in grey and unlit.
- 7.55: it ignites HOT PINK neon (core #FFE0F0, glow #FF5FA8, 3 stacked glows: 4px, 15px, 40px). THE WHOLE ROOM
  WASHES PINK: colour-overlay layer #FF5FA8 in Soft Light at 45%.
- 7.75: the neon flips to ORCHID PURPLE (core #F1E6FF, glow #A66BFF) and the room wash flips to purple #7B4FD8 at 45%.
  "letters," lights up below in orchid.
- 8.10: the neon flickers off (2 flickers), the wash fades out and the text goes grey and dissolves.
SFX: neon buzz/hum, an electric "tink" on each colour flip.
```

### BEAT 8 · 8.35–9.90 · "BIG WHITE CAPITALS", camera-tracked 3D text
```
ROOM: R4. At 8.4s, a WHIP-PAN transition (horizontal motion blur, 3 frames) to a slightly tighter angle: subject
centre-left, armchair and lamp right.
TEXT: white condensed heavy caps (Bebas Neue / Oswald Bold), off-white #F4F1EC, soft shadow. Stacked, right-aligned
  block at X 45–96%:
  "BIG" height 14% at Y 11–24% (8.60) → "WHITE" height 8% at Y 26–33% (8.85) → "CAPITALS" height 6% at Y 34–39% (9.05).
  Each word blurs in from 30px. BEHIND the head (the head occludes the "W" and "C").
CAMERA: 9.4–9.9 slow handheld push-in plus a pan right. TRACK THE TEXT INTO 3D SPACE so it stays planted on a wall
  plane. As the camera moves, the block turns ~35° in perspective (it faces left), like the text is physically in the room.
SFX: three heavy "thud" hits, one per word.
```

### BEAT 9 · 9.90–11.15 · "chunky italics." + dust dissolve
```
ROOM: R4. The subject walks toward the camera: medium shot by 10.4s, medium close-up by 10.8s (natural walk-in
plus a digital push-in from 100 to 115%).
TEXT: "chunky" (10.15) / "italics." (10.40), extra-black italic sans (Inter Black Italic / Archivo Black Italic),
  white, height 6%, stacked, X 22–75%, Y 52–66%, at chest height, IN FRONT of the torso but BEHIND the gesturing hands.
  "chunky" flies in from the right with motion blur. "italics." blurs in below it.
OUT at 11.0s: a disintegration effect, where the letters break into fine white dust/smoke particles that drift
  up-right and fade over 8 frames.
SFX: whoosh in, sand-dissolve "shhh" on the exit.
```

### BEAT 10 · 11.15–12.95 · "Claude Code" brand reveal
```
ROOM: R5, desk/study. HARD CUT. Seated behind a wooden desk with hands on it, medium shot, centred, the hood
reaching ~Y 60%.
TEXT:
- "i've set" (11.40): small white bold sans, lowercase, height 2.5%, X 48–62%, Y 37%.
- "Claude Code" (11.55): rounded bold sans (Styrene / Inter SemiBold), orchid #A66BFF (palette keyword colour), height 5%, X 15–80%, Y 41%.
  BEHIND the head (the hood occludes the middle letters). Letter-by-letter assembly: each letter flies in from a
  random offset (±40px, rotation ±30°) and lands over 12 frames.
- 12.15: an orchid #A66BFF logo mark (12 spokes) pops in at the right end of "Code", spinning 180° → 0°
  with an overshoot.
- "i've set" exits at 12.35. "up to design" (12.40) appears top-left: small white bold sans, X 15–45%, Y 33%,
  then "all my" joins.
SFX: soft clicks as the letters land, a sparkle on the logo.
```

### BEAT 11 · 12.95–13.95 · "captions," with live type annotations
```
ROOM: R5, same shot.
TEXT:
- 12.95: "Claude Code" bursts into orchid and blush particles (they scatter outward and fade) as "captions," blurs in big:
  white serif italic (Instrument Serif Italic), height 6.5%, X 10–75%, Y 33–38%. "up to design all my" sits small
  above it at Y 31%.
- 13.30: TYPOGRAPHER OVERLAY draws on (6 frames, left → right): thin white hairlines at 80% opacity at the BASELINE
  and the X-HEIGHT of "captions,", with tiny tick marks. Tiny monospace labels (JetBrains Mono, 1% height):
  "X-HEIGHT" right of the top line, "BASELINE" right of the bottom line, and below the word "WGHT 644  TRACK +2".
- 13.40–13.60: the numbers COUNT DOWN live, "WGHT 644 → 540" and "TRACK +2 → +0", and the word's weight and
  letter-spacing visibly tighten to match (animate a variable font's weight axis, or crossfade weights).
- 13.80: the whole block drifts up-left by 4% and fades out at 13.95.
SFX: tiny UI ticks while the numbers count.
```

### BEAT 12 · 13.95–15.27 · Orbit callback + "head." ending
```
ROOM: R5. PUNCH-IN cut at 13.95: tighter medium close-up (scale 125%), with the picture light and frame visible
top-left. Subject gestures with both hands.
TEXT: white rounded bold sans, lowercase, height 3%. Same 3D orbit ring as Beat 2, now going the other way:
- "even" (14.00) appears above the head at X 45%, Y 18%.
- "the" and "words" (14.20) join, rising diagonally to the right.
- 14.40–14.80: the ring rotates, so the words swing down the LEFT side of the head and pass BEHIND it, shrinking and
  blurring ("even" goes tiny and blurred). "behind" (14.60) enters top-right at X 70%, Y 23%.
- "my" (15.00): small sans at X 33%, Y 27%.
- "head." (15.00): big serif italic (same as Beat 3, but WHITE), height 6%, X 40–70%, Y 24–29%, sitting directly
  above and slightly behind the hood. Blur-in over 5 frames, sharp at 15.2s. The video ends here so it loops back to the start.
SFX: whoosh around the ring, a soft final "thump" on "head."
```

---

## 3. Room / background prompts

Use these with an image or video generator for the plates, or as a background-replacement prompt in your editor.
Shared suffix for all of them: *"photoreal, shot on iPhone 15 Pro main camera, 9:16 vertical, eye-level, warm 2700K
practical lighting, moody, slight film grain, no people."*

```
R1 – CURTAIN ROOM
Floor-to-ceiling pleated amber/honey velvet curtains filling the whole background, warm light glowing through them
from behind, so the folds show bright gold ridges and dark brown valleys. A thin dark window-frame strip at the far
left. A large fiddle-leaf fig plant in silhouette at the bottom-right. Dark wood floor. Very warm, intimate,
low ambient light.
```
```
R2 – WHITE VOID
Seamless pure-white infinity cyclorama studio, no floor line, no shadows, even soft-box lighting, #F2F2F2.
(The subject is shown in high-contrast black and white.)
```
```
R3 – HALLWAY / DOOR WALL
A dark hallway wall in brown limewash/Venetian plaster with a mottled texture, a tall dark-stained panelled wooden
door with a brass lever handle on the right edge, a small vintage light switch on the wall, a warm light pool from a
ceiling fixture top-right fading into a deep vignette. Close framing: the wall fills the background.
```
```
R4 – LAMP-LIT LIVING ROOM
Moody living room with brown plaster walls. An open doorway centre-left leading to a warmly lit hallway with a wall
sconce. A glowing tiered mushroom table lamp (stacked opal-glass discs) on a side table at the right. A brown boucle
armchair with a chunky cream knit throw in the bottom-right foreground. A framed vintage anatomical face sketch on the
left wall. A Persian rug on a dark wood floor. Low ceiling, deep shadows, the lamp is the main light.
```
```
R5 – DESK STUDY
A dark cosy study with deep brown plaster walls and soft curved arch openings at the far left and right edges. A large
framed moody landscape painting (misty field at dusk) on the back wall, lit by a brass picture light. A low wooden
shelf at the left with a record collection, a turntable and a small glowing lamp. A rich dark walnut desk across the
bottom 20% of the frame (the subject sits behind it). Curved ceiling, low-key warm light.
```

### Room-swap execution prompt (for each room)
```
Replace my background with [R#]. Keep me pixel-identical. Match the camera's height, lens (~24–26mm) and perspective.
Track my camera's motion and apply it to the background. Relight me so the key light comes from the room's main
practical (curtains = backlight, lamp = right side, picture light = top-left), with a warm rim light on the hood.
Add a contact shadow under my feet or arms, 3px light wrap on my edges, and matched grain and black levels.
Then apply the global grade.
```

---

## 4. Text style library (save these as presets)

| Preset | Font (or close match) | Colour | Effect | Used in |
|---|---|---|---|---|
| SERIF-ITALIC | Instrument Serif Italic | #FFFFFF | blur-in | Wait, / switches up, / captions, |
| DISPLAY-SERIF | Playfair Display Black Italic | #111 on white, or #FFF | big blur-in behind head | behind my head? / head. |
| ROUNDED-ORBIT | SF Pro Rounded Bold / Nunito Black | #FFFFFF | 3D ring orbit, depth blur | how are these words going / even the words behind |
| STONE-CAPS | Anton + stone texture | #D8D8D8 | bevel, shadow, -8° tilt, debris | OH SH*T |
| SANS-BOLD | Inter Bold | #FFFFFF | slide/blur | every time / i've set / up to design all my |
| CONDENSED-CAPS | Bebas Neue / Anton | #F4F1EC | huge, behind head, 3D camera-tracked | I MOVE / BIG WHITE CAPITALS |
| NEON | Rounded bold | hot pink #FF5FA8 → orchid #A66BFF | 3-layer glow + room colour wash | glowing letters |
| CHUNKY-ITALIC | Inter Black Italic | #FFFFFF | fly-in, dust disintegrate out | chunky italics. |
| BRAND | Styrene / Inter SemiBold | orchid #A66BFF (or the active palette keyword colour) | letter assembly + spinning asterisk, particle burst out | Claude Code |
| ANNOTATION | JetBrains Mono | #FFFFFF 80% | hairlines + live counting numbers | X-HEIGHT / BASELINE / WGHT / TRACK |

---

## 5. Transitions used (in order)

| Time | Transition |
|---|---|
| 0.00 | White subject-matte flash (intro) |
| 1.55 | Hard cut to the white void (on "behind") |
| 2.75 | Hard cut to the hallway (on "OH") |
| 3.10 | Camera-shake lunge |
| 4.65 | Overexposure bloom flash |
| 8.40 | Whip-pan blur |
| 9.90–11.0 | Walk-in plus a digital push-in |
| 11.15 | Hard cut to the desk |
| 13.95 | Punch-in cut (125%) |
| 15.27 | Loop back to the start |

---

## 6. Reuse template (your own script)

```
Recreate this exact edit structure with MY script: [paste script].
Keep the 12-beat structure, rooms R1–R5, transitions and text presets. Map my lines like this:
- Hook question → orbiting words around my head in R1, payoff word on a hard cut to the white void with the bronze ribbon.
- Reaction → STONE-CAPS with debris and camera shake in R3, then an overexposure flash.
- Each line that names a style → render that line IN the style it names (neon, capitals, italics, etc.) in R4.
- Brand/tool mention → BRAND preset with letter assembly and the logo in R5.
- The word about design/type → ANNOTATION overlay with live-counting weight/tracking numbers.
- Closing line → orbit callback, ending on the same serif word as the hook so the video loops.
Most text goes BEHIND me via the cut-out. Something changes every 1–2s. Remove all pauses.
```
