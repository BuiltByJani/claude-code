# Visual hooks for talking-head reels

One script per hook. Each one exports a 1080×1920, 30 fps H.264 MP4 with your audio, ready for Instagram or CapCut.

| Hook | Script | What you see |
|---|---|---|
| 1. The Orbit 360 | `hook1_orbit360.py` | The camera whips around from behind you with motion blur, eases onto your face, punches in, and you start talking |
| 2. Vanish | `hook2_vanish.py` | Your empty clothes lie on the couch. Your glasses float up, then your body fills in from the clothes outward with a glowing edge |
| 3. Sticker Peel | `hook3_sticker_peel.py` | You pop in as a die-cut sticker, then a white paper flap peels bottom to top and reveals you talking |
| 4-9. Text hooks | `text_hooks.py` | Six animated on-screen text hooks: title card snap, pop up, swipe up, write on screen, text reveal behind you, text split |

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
| 5-second test | add `--end 7.4` (Orbit 360, with `--land 2.4`) or `--talk-end 5` (Vanish, Sticker Peel) | Renders a short test before the full take. |

## Setup (once, on your computer)
```bash
# Mac
brew install ffmpeg python
# Windows
winget install ffmpeg Python.Python.3.12

pip install -r requirements.txt
```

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
