# Visual hooks for talking-head reels

One script per hook. Each one exports a 1080×1920, 30 fps H.264 MP4 with your audio, ready for Instagram or CapCut.

| Hook | Script | What you see |
|---|---|---|
| 1. The Orbit 360 | `hook1_orbit360.py` | The camera whips around from behind you with motion blur, eases onto your face, punches in, and you start talking |
| 2. Vanish | `hook2_vanish.py` | Your empty clothes lie on the couch. Your glasses float up, then your body fills in from the clothes outward with a glowing edge |
| 3. Sticker Peel | `hook3_sticker_peel.py` | You pop in as a die-cut sticker, then a white paper flap peels bottom to top and reveals you talking |
| 4-9. Text hooks | `text_hooks.py` | Six animated on-screen text hooks: title card snap, pop up, swipe up, write on screen, text reveal behind you, text split |
| 10-29. Effects | `fx.py` | Twenty effects that react to you: words on your palms, words off your fingertip, glass shatter, slow-mo cold open, speed ramp, duck/walk-through wipe, stamps, freeze frame, screen card, clone, lightbulb snap and more. Hand and body tracking by Google MediaPipe (Apache-2.0, github.com/google-ai-edge/mediapipe) |

## 📌 Command pin

Every hook code's command and what it does. When a hook code is added or changed, its row is added here and on the Notion page "Command Pin: visual hook codes" the same day.

| Hook | Command | What it does |
|---|---|---|
| Orbit 360 | `python hook1_orbit360.py --clip orbit.mov --land 2.4 --out hook1.mp4` | Speeds up the camera swing round you with motion blur, lands on your face, punches in, then plays your talking take with audio. `--land` = second the camera stops in front of you. |
| Vanish | `python hook2_vanish.py --empty empty.mov --clothes clothes.mov --glasses glasses.mov --talking talk.mov --out hook2.mp4` | Opens on your empty clothes, glasses float up, then your body fills in from the clothes with a glowing edge. `--glasses` is optional. |
| Sticker Peel | `python hook3_sticker_peel.py --empty empty.mov --talking talk.mov --out hook3.mp4` | You pop in as a die-cut sticker, then a paper flap peels bottom to top and reveals you talking. |
| Text: Title snap | `python text_hooks.py title --clip talk.mov --text "TEXT HOOKS" --sub "you need to steal!" --snap 0.6 --out title.mp4` | Big serif title + subtitle; on your hand beat (`--snap`) it snaps into a white title card with a colored subtitle pill. |
| Text: Pop Up | `python text_hooks.py popup --clip talk.mov --text "POP UP" --at 0.4 --out popup.mp4` | The word pops up from nothing with a small bounce at `--at`. Open your hands as it lands. |
| Text: Swipe Up | `python text_hooks.py swipeup --clip talk.mov --text "SWIPE UP" --at 0.5 --out swipe.mp4` | The word flies up from the bottom with motion blur. Swipe up on your phone at `--at`. |
| Text: Write On | `python text_hooks.py writeon --clip talk.mov --text "WRITING\|ON\|SCREEN" --at 0.2 --dur 1.6 --out write.mp4` | Handwritten words draw on line by line while your finger "writes" in the air. `\|` = new line. |
| Text: Reveal | `python text_hooks.py reveal --clip walk.mov --empty empty.mov --text "TEXT REVEAL" --out reveal.mp4` | You walk across the frame and the word appears behind you as you pass (tripod + empty plate). Without `--empty` it is a timed wipe. |
| Text: Split | `python text_hooks.py split --clip talk.mov --text "TEXT SPLIT" --at 0.2 --split 1.0 --out split.mp4` | The first word slides off with motion blur as your hand pushes it at `--split`; the other word stays. |
| Text options | `--until 3` · `--y 0.3` · `--size 120` · `--color FFFFFF` · `--font /path/font.ttf` · `--start/--end` | When the text leaves, its height, size, color, font, and trimming the clip. |
| FX: Cold open | `python fx.py coldopen --clip slowmo.mov --out coldopen.mp4` | Opens on your 240 fps clip: real speed until the hit, then drops to 6% speed on the hit with a slow push-in. The hit is found automatically (biggest motion). `--slow 6` speed %, `--lead 0.35` seconds before the hit, `--len 1.5` length, `--keep-audio` keeps the real sound. |
| FX: Words on palms | `python fx.py palm --clip talk.mov --words "post.\|close." --out palm.mp4` | Each time you open a palm to camera a word sits on it and follows your hand. Two palms at once = one word each, left to right. A word like `3:00:00` counts down. `--at "1.2,2.4"` forces the times, `--scale 1.35` word size vs your palm. |
| FX: Finger pop | `python fx.py fingerpop --clip talk.mov --text "7 DAYS" --out finger.mp4` | Point up and the word grows and rises off your fingertip. Found automatically; `--at 1.5` forces it, `--until 3` removes it. |
| FX: Fly-by word | `python fx.py flyword --clip talk.mov --text "2027" --at 0.4 --until 3.6 --out fly.mp4` | The word flies past your head and slams behind you with a shake, then crumbles at `--until`. `--y 0.2` height, `--empty empty.mov` sharper cut-out. |
| FX: Glass shatter | `python fx.py shatter --clip talk.mov --at 2.0 --next next.mov --out shatter.mp4` | The frame cracks, then breaks into falling glass revealing the next clip. `--x/--y` impact point (where your fist or the ball hits). |
| FX: Screen card | `python fx.py screencard --clip talk.mov --screen screen.mov --at 0.3 --until 3.5 --out card.mp4` | Your screen recording pops in as a rounded phone card beside you and flips away at `--until`. `--side left`, `--width 0.34`. Stand slightly to the other side. |
| FX: Lightbulb | `python fx.py bulb --clip talk.mov --out bulb.mp4` | A doodle lightbulb pops above your head on your finger snap (heard automatically) or `--at 1.0`. `--x 0.75 --y 0.2` position, `--color F2C94C`. |
| FX: Clone | `python fx.py clone --clip takeA.mov --b takeB.mov --empty empty.mov --out clone.mp4` | Two takes of you side by side in one shot. `--split 0.5` where the seam is, `--b-start` lines up take B. Tripod. |
| FX: Speed ramp | `python fx.py ramp --clip talk.mov --at 2.0 --out ramp.mp4` | Lean-in ramp: speeds up to `--peak 300`% with a punch-in (`--push 1.15`) for `--len` seconds, then back to normal. |
| FX: Snap change | `python fx.py snapchange --clip outfit1.mov --next outfit2.mov --out snap.mp4` | Snap your fingers (heard automatically, or `--at`) and a smoke puff covers the cut to the next clip. |
| FX: Body wipe / duck | `python fx.py bodywipe --clip walk.mov --next next.mov --mode duck --out wipe.mp4` | You walk into the lens (`cover`) or duck out of frame (`duck`) and the cut hides behind your body with a glitter edge. Cut found automatically; `--at` forces it, `--no-glitter`. |
| FX: Stamp | `python fx.py stamp --clip talk.mov --text "DELETED\|MAY" --at "0,1.2" --color C0392B --out stamp.mp4` | Rubber-stamp words slam onto the frame with a shake, one per time. `--angle -10` tilt. |
| FX: Pull back | `python fx.py pullback --clip talk.mov --from 2.6 --out pull.mp4` | Starts zoomed in on a detail (`--x/--y`) and pulls out to the full shot. |
| FX: Then / now split | `python fx.py split --clip then.mov --next now.mov --labels "OCT 20\|NOV 23" --out split.mp4` | Two clips stacked top and bottom with labels. |
| FX: Freeze frame | `python fx.py freeze --clip talk.mov --at 2.0 --hold 0.8 --text "PASS THE\|POTATOES" --spotlight --out freeze.mp4` | Freezes on `--at` with text and a warm spotlight; the sound pauses too, then it carries on. |
| FX: Zoom through | `python fx.py zoomthrough --clip a.mov --next b.mov --at 2.0 --out zoom.mp4` | Rushes into the frame with radial blur and comes out in the next clip. |
| FX: Whip | `python fx.py whip --clip a.mov --next b.mov --at 2.0 --out whip.mp4` | Whip-pan blur from one clip into the next. Turn your head or the phone fast on `--at`. |
| FX options | `--start/--end` · `--next-start/--next-end` · `--size` · `--color FFFFFF` · `--font` · `--x 0.5 --y 0.35` · `--thresh` | Trim either clip, text size/colour/font, position (0 to 1 across/down), cut-out sensitivity. |
| 5-second test | add `--end 7.4` (Orbit 360, with `--land 2.4`) or `--talk-end 5` (Vanish, Sticker Peel) | Renders a short test before the full take. |

## Setup (once, on your computer)
```bash
# Mac
brew install ffmpeg python
# Windows
winget install ffmpeg Python.Python.3.12

pip install -r requirements.txt
```
`fx.py` also needs `mediapipe` (in requirements). Its two hand/body models (8 MB) download once to `~/.cache/visual-hooks` the first time an effect needs them.

## The rule that makes or breaks it
The code can't fake footage. Hooks 2 and 3 cut you out by comparing each frame with an empty shot of the same spot, so:
- **Tripod, every time.** If the phone moves even a few millimetres between the empty shot and the talking take, the cut-out breaks.
- **Lock exposure and focus.** On iPhone, long-press the screen until you see AE/AF LOCK. Auto-exposure shifting is the #1 reason a cut-out fails.
- **Use steady light.** Window light changing behind a cloud will break the cut-out. Use a lamp or a ring light.
- **Don't wear the same colour as the wall behind you.**
- **Film every plate as VIDEO, not a photo.** Photo mode frames the shot differently, so the cut-out won't line up. HEIC photos won't open at all.
- **Turn HDR Video off** (Settings > Camera > Record Video > HDR Video). HDR footage comes out washed out.
- Auto FPS / low-light variable frame rate is fine: the scripts keep your audio in sync with it.

## Shot list
**Hook 1 (Orbit 360):** one continuous take. Start with the phone behind your shoulder, walk it in a half-circle around you at chest height, stop in front of you, hold 1 second, then talk. Film at 60 fps.
```bash
python hook1_orbit360.py --clip orbit.mp4 --land 2.4 --out hook1.mp4
```
`--land` is the second where the camera stops in front of you.

**Hook 2 (Vanish):** all four shots from the same tripod position.
1. `empty.mp4`: the empty couch, 3 s
2. `clothes.mp4`: your outfit laid out where you sit, glasses on top, 3 s
3. `glasses.mp4` (optional): hang the glasses on clear fishing line from above the frame at face height, then let go so they drop onto the clothes. No hand in the shot, and the drop must happen in the first 1.2 s. The script reverses it so they float up.
4. `talk.mp4`: you, in that outfit, in that spot, talking within the first second
```bash
python hook2_vanish.py --empty empty.mp4 --clothes clothes.mp4 --glasses glasses.mp4 --talking talk.mp4 --out hook2.mp4
```

**Hook 3 (Sticker Peel):** two shots from the same tripod position: `empty.mp4` (3 s) and `talk.mp4`.
```bash
python hook3_sticker_peel.py --empty empty.mp4 --talking talk.mp4 --out hook3.mp4
```

## If something looks off
| Problem | Fix |
|---|---|
| Parts of you are missing or see-through | `--thresh 18` |
| Background blotches show around you | `--thresh 38` |
| "Could not find you against the empty plate" | The tripod moved or the light changed. Reshoot the empty plate right before the talking take. |
| The effect is too slow or too fast | Hook 1: `--ramp`. Hook 2: `--reveal`. Hook 3: `--peel` and `--intro` |
| You want to trim your talking take | `--talk-start` and `--talk-end` (hooks 2 and 3), or `--end` (hook 1) |

Memory use stays under about 1 GB however long the take is, because frames are streamed straight into the encoder.

Add text and captions in CapCut after export. The scripts leave the frame clean so your caption style stays yours.
