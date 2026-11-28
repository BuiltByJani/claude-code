# AI Editor Prompt Library: Every Editing Style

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


A reusable library of paste-ready prompts for an AI video editor. It covers room and scene swaps, 3D captions,
sketch/hand-drawn effects, kinetic type, transitions, VFX, camera tricks, colour looks, sound and full-video recipes.
Replace anything in `{curly braces}` with your own choice.

---

## HOW TO PROMPT YOUR EDITOR (formula)

Every prompt works best with this shape:

```
AT {timestamp or word}: {what happens}
LOOK: {font / colour / material / style}
DEPTH: {behind me | in front of me | on a surface | in 3D space}
MOTION: {how it enters} → {how it holds} → {how it exits}
SOUND: {sfx}
```
Example: *"AT the word 'boom': giant hot-pink chrome 3D text 'BOOM' BEHIND me, slams in from the camera with shake, shatters out. SFX: impact."*

**Always run this first in any project:**
```
SETUP: 1080×1920, 30fps (60fps if there's fast motion). Make a per-frame cut-out of me (hair, hands, clothing)
and keep it as its own layer. Default layer order: background → effects/text → me → overlays/watermark.
Cut all pauses longer than 0.15s. Normalise the voice to -14 LUFS. Keep text out of the bottom 18% and right 12% (app UI).
```

---

# 1. ROOMS, SCENES and WORLDS

### 1.1 Background swap (base prompt)
```
Replace my background with {scene description}. Keep me untouched. Match the camera height, lens and perspective.
Track my camera's movement and apply it to the new background. Relight me to match the scene's main light
(direction + colour). Add a contact shadow, 2–3px light wrap on my edges, and matched grain, sharpness and black levels.
```

### 1.2 Scene library (paste into `{scene description}`)
```
- Cosy lamp-lit apartment: brown plaster walls, boucle chair, mushroom lamp, Persian rug, warm 2700K
- Minimal Japanese room: tatami, shoji screens, soft daylight, bonsai, beige and wood tones
- Neon city alley at night: wet asphalt reflections, pink/cyan signs, steam, rain
- Sunlit Scandinavian loft: white walls, oak floor, big windows, plants, morning sun beams
- Luxury penthouse: floor-to-ceiling windows, city skyline at dusk, marble, gold accents
- Brutalist concrete gallery: raw concrete, single skylight beam, minimal and cold
- Retro 70s den: wood panelling, orange shag carpet, lava lamp, CRT TV glow
- Pure white infinity studio (#F2F2F2), no shadows
- Pure black void with a single top spotlight
- Rooftop at golden hour: city haze, warm backlight, lens flare
- Forest clearing: god rays through fog, moss, dappled light
- Desert dunes at sunset: long shadows, orange sky
- Underwater: caustic light ripples, floating particles, blue-green tint
- Space station: window onto Earth, cool LED panels
- Old library: towering bookshelves, green banker lamps, dust in light beams
- Recording studio: acoustic panels, mixing desk, red "ON AIR" light
- Gaming setup: RGB strips, dark room, monitor glow on my face
- Café: window seat, rain outside, warm bokeh lights
- Mirror maze / infinite-reflection room
- Giant miniature world: me as a giant standing over a tiny city
```

### 1.3 Scene changes mid-shot (the room transforms around you)
```
AT {word}: transform the room behind me from {scene A} to {scene B} while I keep talking.
Style: {pick one}
- wipe: a soft vertical light-line sweeps left → right, revealing scene B
- dissolve-paint: scene B paints itself in with brush strokes
- pixel-sort: the background melts into sorted pixel streaks, then resolves into scene B
- build-up: furniture and objects of scene B pop in one by one with a bounce
- sketch-to-real: scene B first appears as a pencil line drawing, then fills with colour and becomes photoreal
- flip: the room rotates 180° on its vertical axis like a revolving wall
- time-lapse: the light changes from day → sunset → night over 2s
Relight me so I gradually match scene B.
```

### 1.4 One look, many rooms (consistency)
```
Use the same shot of me across {N} rooms: {list}. Each cut lands on a beat or key word.
Keep my outfit, framing and grade identical. Only the room and its lighting change. Hard cut, no transition.
```

### 1.5 Portal / doorway into another world
```
AT {time}: draw a glowing {shape: circle/door/rectangle} portal on the wall behind me (edge glow {colour},
swirling particles). Through it, show {scene B} with its own parallax. I step through it: cut seamlessly to me
standing inside scene B. SFX: whoosh + low hum.
```

### 1.6 Time, weather and seasons
```
Keep the same room but change it to {night / golden hour / storm / snowing / foggy / rainy window / autumn leaves}.
Update the sky, window light, shadows and colour temperature. Add {rain streaks / snow particles / fog layer}
at three depths (behind me, around me, in front of me) for realism.
```

### 1.7 Scene extension / reframe
```
Extend the frame beyond what I filmed: generate {more room / more sky / a wider street} to turn this
{close-up} into a {wide shot}. Then slowly zoom from the wide shot back into my original framing (fake drone pull-in).
```

### 1.8 Me as a sticker / cut-out on graphic worlds
```
Put my cut-out with a {white 12px sticker outline + drop shadow} on top of {a flat colour background / a notebook page /
a magazine collage / a map / a screenshot}. Let it wobble slightly as if stuck on with tape.
```

---

# 2. 3D CAPTIONS and TEXT IN SPACE

### 2.1 Text behind me (base)
```
Place "{text}" BEHIND me using my cut-out, so my head/body covers parts of the letters. {font}, {colour},
height {X}% of frame, centred behind my head. Blur-in over 5 frames, blur-out over 4.
```

### 2.2 Orbit ring around the head
```
Words "{phrase}" travel on an invisible tilted 3D ring circling my head. In front of me they're sharp and bright;
behind me they shrink, dim, blur and get hidden by my cut-out. 3–4 words are visible at once. Rotation direction: {left/right}.
```

### 2.3 Camera-tracked text (planted in the room)
```
Track the scene in 3D and pin "{text}" onto {the wall behind me / the floor / the ceiling / the table} as if
painted or mounted there. When the camera moves, the text keeps its perspective and parallax. Add a subtle shadow or
reflection on the surface so it sits in the room.
```

### 2.4 Text on the floor with real shadows
```
Lay "{TEXT}" flat on the floor in front of me as large 3D extruded letters (depth 20%, {material}).
Match the room's light so the letters cast shadows, and my feet occlude them as I walk over them.
```

### 2.5 Text wrapping around my body
```
"{text}" wraps around my {torso/arm/head} like a band: letters in front are visible and the part behind me is hidden.
The band slowly rotates. Follow my movement with body tracking.
```

### 2.6 Text I can interact with
```
AT {time}: "{text}" appears {next to me}. I {push / punch / grab / blow on / swipe} it, and it reacts with
{falls with physics / shatters / flies off-screen / scatters like leaves / bounces}. Sync the reaction to my hand's contact frame.
```

### 2.7 Physics text
```
"{text}" drops from the top of the frame as heavy 3D letters, bounces and piles up on {the floor/table/my shoulder}
with real gravity and collisions. SFX: thuds per letter.
```

### 2.8 Material library for 3D text (paste as `{material}`)
```
chrome mirror | brushed gold | glossy plastic (toy) | frosted glass with refraction | neon tube | chalk-stone with debris |
liquid metal | inflated balloon | knitted wool | ice with frost | molten lava | marble | holographic iridescent |
cardboard cut-out | LEGO-like bricks | jelly (wobbly) | wood | clouds/smoke | fire | grass/moss
```

### 2.9 Big-statement word slam
```
AT "{word}": the word fills 80% of the frame in {heavy condensed caps}, slams in from the camera (scale 300 → 100%)
with motion blur, 6 frames of camera shake and a white flash frame. It holds 0.5s, then explodes outward. SFX: impact boom.
```

### 2.10 Text replaced by objects
```
Instead of writing "{word}", show {the object/emoji/icon} as a 3D model that pops in next to my head, spins once and
disappears. Example: "money" → a gold coin stack, "idea" → a glowing bulb, "fast" → a speed-lines rocket.
```

---

# 3. KINETIC TYPOGRAPHY (caption styles)

### 3.1 Style = meaning (signature move)
```
For every line, render the caption IN the style the words describe:
"glowing" → neon glow (and wash the room in its colour) · "big" → huge caps · "tiny" → micro text · "italic" → italics ·
"heavy" → text sinks down · "light" → text floats up · "shaking" → text vibrates · "melting" → letters drip ·
"frozen" → ice-covered letters · "fire" → burning letters · "split" → word splits in half · "zoom" → text rushes at camera ·
"slow" → letters appear in slow motion · "glitch" → RGB-split glitch · "invisible" → text fades as it's spoken.
```

### 3.2 Word-by-word captions (clean base)
```
Captions word by word, 1–3 words on screen, synced to each syllable. {font}, white, {height 4%}, at {chest/head} level.
Key words in {accent colour} and 1.3× size. Pop-in: scale 80 → 105 → 100% over 4 frames.
```

### 3.3 Font roulette
```
Every phrase uses a different font from: serif italic, rounded bold sans, condensed caps, chunky black italic,
monospace, handwritten script. Never repeat two in a row.
```

### 3.4 Font morph
```
AT "{word}": the text morphs from {font A} into {font B} over 6 frames (blur crossfade, letters stretch between shapes).
```

### 3.5 Variable-font live annotation (designer look)
```
On "{word}" show typographer guides: hairlines at the baseline, x-height and cap-height, with tiny mono labels.
Show "WGHT {n}  TRACK {n}" below and animate the numbers counting while the font's weight and spacing change to match.
```

### 3.6 More caption animations (pick any)
```
- Typewriter: letters type on with a blinking cursor and key-click sound
- Scramble/decode: random characters cycle, then settle into the word
- Split-flap board: airport-style flipping letters
- Karaoke highlight: the full line is visible, each word lights up {colour} as it's spoken
- Stretch: letters stretch tall on emphasis, then snap back
- Wave: letters ripple up and down in sequence
- Stagger drop: letters fall in one by one with a bounce
- Mask reveal: text slides up from behind an invisible line
- Outline → fill: the stroke draws on, then the fill floods in
- Highlighter: a {yellow} marker swipe sweeps behind the key word
- Strike-through: a word gets crossed out and replaced
- Stacked justify: lines resize so they form a perfect block
- Glitch: RGB split, slice offsets, digital noise for 4 frames
- Liquid: letters wobble like jelly on entry
- Light sweep: a shine passes across metallic text
```

### 3.7 Disintegrating exits
```
Text exits by {turning to dust and drifting / shattering into shards / burning away from the edges /
melting down the screen / exploding into confetti / dissolving into pixels / blowing away like sand}.
```

---

# 4. SKETCH, DOODLE and HAND-DRAWN

### 4.1 Doodle overlays on footage
```
Add hand-drawn white marker doodles that animate on (stroke draw, 12fps "boiling" line wobble) around me:
{arrows pointing at my face / a crown on my head / sparkles / a scribble cloud / a lightning bolt / underlines /
a heart / question marks / a speech bubble saying "{text}"}. Lines look like real felt-tip, with slightly uneven pressure.
```

### 4.2 Scribble outline around me
```
Trace a wobbly hand-drawn outline around my body ({white/yellow}, 6px marker stroke, boiling at 12fps) that follows
me as I move. Optionally add 2–3 offset echo outlines in different colours.
```

### 4.3 Rotoscope line-art transform
```
AT {time}: turn me AND the room into an animated black-and-white pencil/ink line drawing (rotoscope style,
12fps, paper texture) for {duration}, then snap back to real footage on {word}.
```

### 4.4 Sketch-to-real reveal
```
Open on a rough pencil sketch of {the scene / me / the product} on paper. Lines draw themselves in, then watercolour
or real footage fills in from {left to right / the centre outward} until it's fully photoreal.
```

### 4.5 Whiteboard / notebook explainer
```
Put my cut-out on the right third of a {lined notebook page / whiteboard / graph paper / blackboard}. As I talk,
a hand-drawn {diagram / list / flowchart / graph} draws itself on the left in sync with my words. Stop-motion
12fps line jitter, marker-squeak sound.
```

### 4.6 Annotations and callouts
```
Circle {object} with a hand-drawn hot-pink (#FF5FA8) marker loop, draw an arrow to it and hand-write a label "{text}"
in {handwriting font}. Everything animates on in 8 frames. SFX: marker scribble.
```

### 4.7 Blueprint / technical mode
```
AT {time}: switch the frame to blueprint mode: blue background, white grid, the scene converted to white technical
line art, with dimension lines and measurements ("{text}") drawing on around me and {object}.
```

### 4.8 Chalk / crayon / paint styles
```
Restyle {the background / a section} as {chalk on blackboard / kids' crayon drawing / oil painting / watercolour /
comic book halftone with ink outlines / anime cel shading / claymation / paper cut-out collage / 8-bit pixel art}.
Keep my face recognisable. Transition in with a {brush wipe / paper tear}.
```

### 4.9 Drawn-on costumes and props
```
Draw animated doodle accessories on me that track my movement: {sunglasses / crown / halo / horns / wings / moustache /
cape / a guitar in my hands}. White marker style, boiling lines, they pop in with a scribble sound.
```

### 4.10 Paper and collage world
```
Turn the video into a collage: my cut-out with a torn-paper white border, a background of magazine clippings,
tape pieces, stamped dates, cut-out letters (ransom-note style) for captions, and a paper-grain overlay. Elements shake
slightly at 8fps like stop-motion.
```

---

# 5. TRANSITIONS

```
Use a {transition} between clip A and clip B at {time}:
- Match cut: line up {shape/motion/object} in A with the same one in B so it looks continuous
- Whip pan: fast horizontal blur (3 frames) out of A, into B in the same direction
- Hand-cover: my hand covers the lens at the end of A and moves away to reveal B
- Object mask: B is revealed through {a door / a passing person / a pillar} as it crosses the frame
- Zoom-through: push into {my eye / a mouth / a window / a phone screen} and come out into B
- Spin: 360° rotation blur on A into B
- Overexposure flash: +3 stops of bloom out of A and back down into B
- Light leak: warm film burn sweeps across
- Glitch: RGB split, slices, static for 4 frames
- Ink / liquid: black ink blooms over A and drains away to reveal B
- Paper tear: A tears away like paper, revealing B
- Page turn: A curls up like a book page
- Shape wipe: a {circle / star / logo} expands from {point} to reveal B
- Smoke / dust: A disperses into particles that re-form as B
- Jump-in: I jump at the end of A and land in B
- Clone wipe: copies of me walk across the frame to wipe from A to B
- Freeze + cut-out: freeze A, my cut-out pops out with a white outline, and B builds behind me
- Morph: A smoothly warps into B (face-to-face or object-to-object)
```

---

# 6. CAMERA and SPEED

```
- Punch-in on emphasis: scale 100 → 120% instantly on "{word}" (hard digital zoom), then back on the next sentence
- Slow push-in: 100 → 110% over the whole talking section
- Fake dolly zoom (vertigo): zoom in while my scale stays fixed, so the background stretches
- Speed ramp: normal → 20% slow-motion at {moment} → 300% fast → normal (60fps source preferred)
- Freeze frame: freeze on {moment}, desaturate the background, keep me in colour, add a label "{text}"
- 3D parallax photo: turn {still/frame} into a 2.5D scene with depth layers and a slow camera move
- Camera shake: {light / medium / violent} shake on {impact moment}, with motion blur
- Reverse: play {action} backwards for a magic effect
- Stutter / echo: repeat the last 4 frames 3 times on "{word}" for a stutter beat
- Split-screen: {2/3} versions of me side by side, each in a different room or outfit
- Picture-in-picture: {screen recording / reaction} in a rounded box at {position}
- Rotate-to-reframe: the camera rolls 90° as the scene changes
- Drone-style pull-out: start tight, extend the scene and pull out to a wide reveal
```

---

# 7. VFX and MAGIC

```
- Clones: duplicate me {3} times in the same room, each doing {different action}, with seamless masks
- Glow-matte flash: fill my silhouette with glowing white for 4 frames as a reveal or intro
- Teleport: I vanish in {smoke / pixels / a light flash} and reappear at {new spot or room}
- Levitate: lift {me / an object} off the ground with a soft shadow that stays below
- Hologram: {object/UI} floats over my hand, blue/cyan scanlines, flicker, light cast on my face
- Energy hands: {colour} energy crackles between my hands when I {gesture}
- Light trails: glowing streaks follow my hand movements
- Particle burst: {sparks / confetti / petals / dust / stars} explode from {point} on "{word}"
- Shatter: freeze and shatter the frame like glass, revealing the next shot
- Room colour wash: the whole scene tints {colour} for {duration} (e.g. matching a neon word)
- Invisibility: my body fades into the background, leaving only my clothes or hoodie
- Shrink/grow: scale me down to a tiny figure on the table, or up into a giant
- Elements: {fire / water / lightning / smoke / snow} wrapping around me
- Fake reflection: add a mirrored reflection of me in {the floor / a window}
- Depth-of-field: blur the background more (fake portrait mode) and shift focus on cue
- X-ray / thermal / night-vision vision modes for {duration}
- Screen-in-the-room: a floating TV/phone screen in 3D space playing {clip}, tracked into the room
```

---

# 8. MOTION GRAPHICS and OVERLAYS

```
- Floating UI card: rounded glassmorphism card (blur behind, white border 20%) with {stat / tweet / review / notification},
  sliding in next to my head, tracked to the scene
- 3D phone mockup: show {screen recording} inside a floating phone that rotates into view next to me
- Animated stat: number counts up {0 → 1,000,000} with an impact on the final digit
- Graph draw: a {line/bar} chart draws itself on beside me
- Progress bar: thin bar at the top showing video progress
- Map route: a dotted line animates across a map from {A} to {B}
- Logo/brand reveal: {logo} assembles from particles or letters, in brand colour {hex}
- Emoji/sticker pop: {emoji} pops in with a bounce and spin, then pops out
- Lower third: name/title bar slides in at the bottom-left (safe area)
- Comment bubble: a social-comment card "{text}" floats in as a reply-to-comment hook
- Checklist: items tick off one by one with check sounds
- Countdown: 3-2-1 big numbers with whoosh between
```

---

# 9. COLOUR LOOKS (paste as the grade)

```
WARM CINEMATIC: amber tungsten, chocolate shadows, gold highlights, lifted blacks, 35mm grain
TEAL & ORANGE: teal shadows, orange skin, high contrast, blockbuster look
CLEAN MINIMAL: neutral white balance, soft contrast, bright whites, slightly desaturated
MOODY DARK: crushed blacks, low saturation, one warm practical light, heavy vignette
NEON NIGHT: deep blue shadows, magenta/cyan highlights, bloom on lights
VINTAGE FILM: faded blacks, yellow-green tint, gate weave, dust and scratches, 24fps feel
Y2K / DIGICAM: cool tint, harsh flash look, slight overexposure, timestamp overlay
BLACK & WHITE: high-contrast monochrome, deep blacks, silver highlights
PASTEL DREAMY: soft pinks and blues, glow/halation, lifted shadows
ANIME: saturated colours, cel-shaded skin, bright sky blues, sparkle highlights
```

---

# 10. SOUND DESIGN

```
Add sound design:
- whoosh on every text or graphic entrance (panned in its direction)
- pop/click on small text, thud on big text, boom + sub-drop on slams
- riser before every major transition, impact on the cut
- glitch zaps on glitch effects, marker scribble on doodles, typewriter clicks on typed text
- neon hum on glow, sparkle on reveals, crumble on shatter/dust
- music: {genre} bed at -28dB, ducked under the voice, hits on cuts, a beat drop at {moment}
- cut to silence for 0.3s before the big reveal, then hit
```

---

# 11. HOOKS and STRUCTURES

### Hook formulas (first 2 seconds)
```
- Question hook with a visual answer: ask "{question}" while the effect that answers it is already happening
- Pattern interrupt: start mid-action with a slam word + shake
- "Wait…" reaction to an effect happening around me
- Before/after split: show the final result first, then "here's how"
- Impossible visual: text behind my head / clones / room changing in the very first frame
```

### Full-video structures
```
EXPLAINER (30–45s): hook effect → problem (moody grade) → 3 steps, each with a new room + caption style →
result reveal → loop line that matches the first frame.

SHOWCASE (15s, like the reference): hook question → hard cut to a white void on the payoff word → reaction with shake →
flash → each line rendered in its own style → brand reveal → closing line that echoes the hook so it loops.

STORYTIME (60s): talking head, background changes to illustrate each story location (sketch-to-real), doodles for
emotions, freeze frames on the twists.

PRODUCT/TOOL DEMO: me + 3D phone mockup, floating UI cards, stat counters, a logo reveal, before/after split.

LIST VIDEO ("5 things…"): big number slam per item, a new room per item, a checklist overlay, a progress bar.
```

---

# 12. COMBO RECIPES (whole looks in one prompt)

**A. Cinematic kinetic captions** (the reference style)
```
Warm cinematic grade. 5 different rooms via background swap, hard cuts on key words. Word-by-word captions,
each line in the style it describes, mostly BEHIND me. Orbit-ring words on the hook, camera-tracked wall text for big
caps, neon with a room colour wash, dust-dissolve exits, an overexposure flash and whip-pan transitions, loop ending.
```

**B. Sketchbook storyteller**
```
Notebook-paper world. My cut-out with a white sticker border. Every concept I mention draws itself as a doodle
next to me (boiling lines, 12fps). A scribble outline follows me. Handwritten captions with highlighter swipes.
Paper-tear transitions between sections. Marker and paper sounds.
```

**C. Neon future**
```
Neon night grade, city alley and then space-station rooms. Chrome and neon 3D captions orbiting me, hologram UI cards
over my hand, light trails on gestures, glitch transitions, synthwave bed.
```

**D. Clean creator / educational**
```
Clean minimal grade, white void and Scandinavian loft rooms. Rounded sans captions with key words in {brand colour},
floating glass UI cards, animated stats, a checklist, a progress bar, smooth zoom-through transitions.
```

**E. Chaotic meme energy**
```
High saturation, punch-ins on every joke, word slams with shake, emoji pops, a freeze frame with a "{label}" on the
punchline, a stutter echo, vine-boom impacts, record-scratch stops.
```

**F. Art-gallery transformation**
```
Same shot, but every 2s the whole frame restyles: photoreal → pencil sketch → watercolour → comic halftone →
claymation → back to real. Each switch uses a brush wipe. The captions change font to match each art style.
```

**G. Miniature giant**
```
Turn the room into a tiny diorama around me (tilt-shift blur, toy-like saturation). Tiny 3D captions stand on the table
like signs. Little animated cars or people move around my hands. Physics text falls and bounces off my hands.
```

---

# 13. SHOOTING CHECKLIST (makes every effect easier)

- Contrast between you and the wall (a dark outfit on a light wall, or the reverse), so the cut-out is clean
- Leave headroom and side room. That's where text and 3D elements go.
- Shoot 60fps for speed ramps and slow-motion. Use a fast shutter for cleaner hands.
- Even soft light, no hard shadows on the wall behind you (easier background swaps)
- Lock exposure and focus on your phone so they don't pump
- Film a few seconds of the empty room (a "clean plate") for clones and invisibility
- Act out the interactions (push, catch, point) with clear contact moments so effects can sync
- Keep your full body in frame for walking and floor-text shots
- Write the script so each line names a visual. The visuals then sell themselves.

---

# 14. MASTER "DO IT ALL" PROMPT (fill in and go)

```
Edit my footage into a {length}s 9:16 video.
STRUCTURE: {pick from section 11}
ROOMS: swap my background through {scene list}, relit and camera-tracked, changing on {key words}.
CAPTIONS: word by word, style = meaning, mostly BEHIND me. Use {3D materials} for big words, an orbit ring on the hook,
camera-tracked text on walls/floor, {exit style} exits.
SKETCH: add {doodles / scribble outline / sketch-to-real reveal / rotoscope section} at {moments}.
TRANSITIONS: {list from section 5}
CAMERA: punch-ins on emphasis, speed ramp at {moment}, shake on impacts.
VFX: {list from section 7}
GRADE: {look from section 9}
SOUND: full sound design per section 10, {music genre} bed.
END: the last line echoes the first frame so it loops.
Export 1080×1920 H.264, 30fps.
```
