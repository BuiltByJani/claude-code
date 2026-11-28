# Full Editor Brief: Kinetic Captions + Room Changes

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


A complete, standalone list of everything in the reference reel, written as instructions for an AI video editor.
Reference: 15.3s, 9:16, 30fps. Use it alongside `edit-prompts.md` (the shot-by-shot timeline).

---

## PART A: Capability checklist (everything the editor needs to do)

### Cutting and pacing
- [ ] Cut on syllables: remove every breath and pause over 0.15s
- [ ] Change shot, scene or text style every 1–2.5s
- [ ] Hard cuts on key words ("behind my **head?**")
- [ ] Punch-ins / digital zoom (medium → close-up → extreme close-up)
- [ ] Slow digital push-in during a long take
- [ ] Handheld camera shake on reaction beats
- [ ] Overexposed white flash / bloom transition
- [ ] Smoky motion-blur whip transition (ECU → next scene)
- [ ] Blur-dissolve transitions

### Subject isolation
- [ ] Per-frame body cut-out of the person (hood, hair, fingers)
- [ ] Text placed **behind** the subject (subject in front, text in between, room behind)
- [ ] Mixed depth: some words behind the head, some in front
- [ ] Subject cut out onto a pure white background in black and white

### Room / environment changes (see Part B)
- [ ] Replace the room behind the subject while keeping the subject untouched
- [ ] Match lighting, colour, shadows and grain so it looks shot there
- [ ] Track background movement to match the camera (handheld, push-ins)
- [ ] Keep the outfit and person consistent across 4–5 different rooms
- [ ] White "infinity studio" void scene

### Colour
- [ ] Warm amber/tungsten grade, chocolate shadows, gold highlights, lifted blacks, grain
- [ ] Skin tones matched across all rooms
- [ ] B&W treatment for the studio shot
- [ ] Exposure dips and flashes timed to captions (scene darkens for "glowing letters")

### Captions / typography
- [ ] Word-by-word captions synced to the VO
- [ ] Each phrase in a different style that illustrates its own words
- [ ] 5 type families: serif italic, rounded sans, condensed caps, chunky bold italic, monospace labels
- [ ] Font morph mid-phrase (sans → serif italic)
- [ ] Glow/bloom text with a colour shift (white → electric blue)
- [ ] 3D text: perspective tilt, orbit around the head, extrusion, rotate-away exit
- [ ] Particle shatter on text
- [ ] Blur-in entrances (4–6 frames), motion-blur fly-out exits
- [ ] Depth-of-field on floating 3D words (far words blurred) with parallax drift
- [ ] Animated 3D bronze ribbon that wraps around and behind the subject
- [ ] Brand-coloured word plus logo mark ("Claude Code" in #A66BFF (orchid, from your palette) with an asterisk icon)
- [ ] Typographer annotation overlay (baseline and x-height hairlines, "WGHT 540 TRACK +0" labels)
- [ ] Persistent handle + Instagram glyph watermark, top-right, 40% opacity
- [ ] Keep everything inside the 9:16 safe zone

### Audio
- [ ] Continuous VO, loudness-normalised to about -14 LUFS
- [ ] Low music bed ducked under the voice
- [ ] Whoosh on each text fly-in
- [ ] Impact/boom on "OH SH*T"
- [ ] Riser into the flash transition
- [ ] Swoosh on the ribbon animation

---

## PART B: Changing the room

### The 5 environments in the reference

| # | Time | Room | Look |
|---|---|---|---|
| 1 | 0.0–1.6s | **Curtain room**: floor-to-ceiling gold velvet curtains, a fiddle-leaf plant on the right | Warm backlight glowing through the curtains, soft side light on the subject |
| 2 | 1.6–2.7s | **White void studio**: seamless pure-white background, no horizon | Subject in high-contrast B&W, no shadows on the background |
| 3 | 2.7–6.0s | **Dark hallway**: brown textured plaster walls, dark wood doors with brass handles | A single overhead warm light, deep vignette |
| 4 | 6.0–11.3s | **Lamp-lit living room**: textured walls, framed art, a mushroom table lamp, a boucle armchair with a knit throw, a Persian rug | The lamp as the key practical light, amber glow |
| 5 | 11.3s–end | **Desk / study**: dark walls, a framed landscape print lit by a picture light, a wooden desk in the foreground, a record shelf | Low-key, a warm picture light behind, subject lit from the front |

### Room-change workflow prompt (use for every room swap)
```
Replace the background of this clip with [ROOM DESCRIPTION] while keeping me exactly as I am.
1. Cut me out (body, hood, hair, hands) on every frame. Keep motion blur on fast-moving hands.
2. Generate or insert the new room at the same camera height, lens (~26mm phone wide) and angle as my footage.
   The floor line has to meet my feet naturally.
3. Track the original camera motion and apply it to the new background so it moves with the handheld shake and push-ins.
4. Relight me to match the room: key-light direction and colour temperature from the room's main light source,
   warm rim light on the hood edge, matching shadow softness.
5. Add a contact shadow under my feet and a soft shadow on any nearby wall.
6. Add 2–3px of light wrap from the background onto my edges so I don't look pasted on.
7. Match black levels, saturation, grain and sharpness between me and the background, then apply the
   global warm amber grade over both.
8. Keep my outfit, face and proportions identical to the other shots.
```

### Ready-to-use room prompts
```
ROOM 1 – CURTAIN ROOM: Tall gold/amber velvet curtains floor to ceiling filling the background, light glowing
through them from behind, a large fiddle-leaf fig plant on the right edge, warm dim interior. Side profile framing.

ROOM 2 – WHITE VOID: Seamless pure-white infinity studio (#FFFFFF), no visible floor line, no shadows.
Convert me to high-contrast black and white. Hard cut into this from Room 1 on the word "behind".

ROOM 3 – DARK HALLWAY: Narrow hallway with brown limewash/plaster textured walls, dark-stained wood doors with
brass handles, one warm overhead light, heavy vignette. Room for me to walk toward camera from a doorway.

ROOM 4 – LAMP-LIT LIVING ROOM: Moody living room, textured brown walls, framed vintage prints, a glowing mushroom
table lamp on a side table, a cream boucle armchair with a chunky knit throw, a Persian rug, wooden floor.
The lamp is the key light, warm 2700K.

ROOM 5 – DESK / STUDY: Dark study, deep brown walls, a framed moody landscape painting lit by a brass picture
light, a wooden desk in the foreground that I sit behind (desk edge at the bottom of frame), a record shelf
softly visible on the left. Low-key light, warm.
```

### Variation prompt (make your own room)
```
Keep the exact edit, captions and timing, but swap every room for [THEME, e.g. "minimal Japanese apartment",
"neon Tokyo alley at night", "sunlit Scandinavian loft"]. Keep 5 distinct rooms with one strong practical light
in each, and re-grade the whole video to suit the new theme instead of the amber grade.
Keep the white-void shot as is (it's the signature beat).
```

### Shooting tips for clean room swaps
- Film against a plain, evenly lit wall that's a different colour from your outfit (a grey or light wall with a dark hoodie is ideal).
- Keep your full silhouette in frame when you're walking. Don't let your feet clip the edge.
- Avoid hard shadows on the wall behind you. They're hard to remove.
- Shoot at 1080p 30fps or higher, and use a faster shutter for less motion blur on your hands (cleaner cut-out).
- Light yourself roughly from the direction the new room's lamp will be.

---

## PART C: Caption style presets (save as reusable styles)

| Preset | Font | Look | Animation |
|---|---|---|---|
| `serif-italic` | Instrument Serif Italic / Playfair Italic | White (or black on the white void), large | Blur-in, slight drift |
| `rounded-sans` | Inter / SF Pro Rounded, medium | Small white, lowercase | Word-by-word pop, 3D arc |
| `condensed-caps` | Bebas Neue / Anton | Huge, white, stacked lines | Scale 100→105%, rotate-away exit |
| `chunky-italic` | Inter Black Italic | Bold, white, chest height | Blur → snap sharp |
| `glow` | Rounded sans | White + heavy bloom, shifts to #4DA3FF | Glow ramps up, background dims 30% |
| `extruded-3d` | Heavy sans | Light grey, 3D depth | Motion-blur fly-in, particle shatter |
| `brand` | Medium sans | #A66BFF (orchid, from your palette) + asterisk logo | Fade-in, behind the head |
| `annotation` | JetBrains Mono, tiny | White hairlines + labels | Lines draw on left→right over 6 frames |
| `depth-scatter` | Mixed | Words at different Z-depths, far ones blurred | Slow parallax drift |

Rule: **match the preset to the meaning of the words.** Default placement is behind the subject.

---

## PART D: One master prompt (everything combined)

```
Edit my footage into a 15-second 9:16 kinetic-caption reel.
ROOMS: cut me out on every frame and place me in 5 environments in sequence: gold curtain room → white void studio
(B&W) → dark plaster hallway → lamp-lit living room with boucle chair → dark study behind a wooden desk. Relight
me to match each room, track the background to my camera motion, add contact shadows and light wrap, and keep my
outfit identical.
GRADE: warm amber tungsten, chocolate shadows, gold highlights, lifted blacks, grain.
CAPTIONS: word-by-word, synced to my VO. Every phrase gets a different style that illustrates its meaning
(glow, huge white condensed caps, chunky italics, serif italic, a font morph mid-phrase, 3D extruded text that
shatters into particles). Most text sits behind me via the cut-out. Blur-in entrances, motion-blur exits,
3D tilt/orbit. Add a bronze 3D ribbon wrapping around me on the white-void shot. Show the brand word in #A66BFF (orchid, from your palette) with
a logo mark, typographer baseline/x-height annotation lines on one word, and depth-of-field scattered 3D words at the end.
PACING: something changes every 1–2.5s. Hard cuts on key words, punch-ins, camera shake on the reaction,
an overexposed white flash transition, a smoky whip into the final scene. Remove all pauses.
AUDIO: VO -14 LUFS, ducked music bed, whooshes on text, an impact on the swear, a riser into the flash.
Watermark: handle + Instagram glyph top-right at 40%. Export 1080×1920 H.264 30fps.
```
