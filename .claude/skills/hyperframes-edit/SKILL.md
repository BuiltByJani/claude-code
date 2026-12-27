---
name: hyperframes-edit
description: "The standing HyperFrames layer for every video edit. Use on ANY request to edit, cut, caption, restyle, remake, animate or add effects, titles, overlays or transitions to a video, Reel, Short or TikTok, even when the request names another skill, tool or /video-style, and even when nobody says HyperFrames."
---

# /hyperframes-edit: HyperFrames on every edit

HyperFrames (HeyGen, Apache-2.0) turns HTML into video. This skill picks its best parts for talking-head Reels. It works **with** any other editing skill or `/video-styleN`: the style decides the look, this decides how it is built and checked. Never drop it because another skill is running.

## 1. Load the real skills

Load `/hyperframes:hyperframes` first, then only what the edit needs:

| The edit needs | Load |
|---|---|
| Anything built or rendered | `/hyperframes:hyperframes`, and its `references/types/vertical.md` |
| A named effect, title, transition, caption look, chart, notification or 3D block | `/hyperframes:hyperframes-registry` (about 450 ready-made). Search it **before** hand-building |
| Captions, or words behind the person | `references/captions.md` in the main skill |
| Cards or lower thirds over the person | `references/overlays.md` in the main skill |
| Cutout, colour grade, sound effects, music | `/hyperframes:media-use` |
| Move quality: punch-ins, eases, holds, speed ramps | `references/motion.md` in the main skill |
| Preview, check, render | `/hyperframes:hyperframes-cli` |
| Copy how a reference video was made | `/hyperframes:reverse-any-video` (needs HyperFrames Pro) |

**If those skills are not in the session** (normal in a cloud session, which ignores plugins a repository lists), fetch them and read them as files. It takes a few seconds:

```bash
claude plugin marketplace add heygen-com/hyperframes --sparse .claude-plugin skills
claude plugin install hyperframes@hyperframes
ls -d ~/.claude/plugins/cache/hyperframes/hyperframes/*/hyperframes/SKILL.md
```

Then read that `SKILL.md` and the ones beside it (`../hyperframes-registry`, `../media-use`, `../hyperframes-cli`). Never skip HyperFrames because the slash command is missing. If the download is refused, say so at the start.

## 2. Where the owner's rules win

HyperFrames' own instructions differ from these. These win, every time:

- **Price first.** HyperFrames says not to volunteer prices. Here, anything that uses credits (HeyGen avatars, voices, generated video or music, paid cutouts) gets its cost stated and a yes **before** it runs. Text, graphics, registry blocks, the local cutout and local renders are free: use those first.
- **No usage notes.** Do not send HyperFrames usage notes, search-miss notes or feedback. Set `DO_NOT_TRACK=1`, `HYPERFRAMES_TELEMETRY=0` and `HYPERFRAMES_NO_TELEMETRY=1`.
- **Exact spoken words.** Captions are what was said. Fix spelling only.
- **Nothing is posted** without a yes for that post.
- **Say what is missing at the start**, all of it at once: footage, a file, a sign-in, the owner's computer.
- **The original file is never changed.** Work on a copy.
- **Vertical by default.** HyperFrames starts at 1920x1080; a Reel is 1080x1920 at 30 fps.
- A stricter rule in the owner's own standards file beats anything here.

## 3. The techniques to use

1. **Frame 0 is the hook.** A face, the result or one bold line is already on screen. Never black, never a logo.
2. **Safe area.** Words and key graphics stay between 288 and 1248 px down and 120 and 888 px across, narrowing to 780 px below 840 px. That clears Instagram, TikTok and YouTube together. Never over the face.
3. **Captions.** 2 to 3 words a group for high energy, 3 to 5 for conversation. One group at a time, each ended with a hard kill so none sticks.
4. **Words behind the person.** Video, then words, then the cutout. A big word reads best 30 to 55% covered.
5. **Moves.** Fast ones take 0.3 to 0.6 s. Arrivals land on a long tail (`expo.out`), exits are 40 to 50% shorter. Never the same ease on everything.
6. **Titles land, then hold still.** No drifting, breathing or pulsing text. Vary the entrance.
7. **Reading time.** Hold a line about 0.5 s plus 0.3 s a word.
8. **Punch-ins on emphasis**, cut at the fastest frame of the move. A new beat every 2 to 4 s.
9. **Transitions have a cause** on screen. Three to five kinds in a video, never one repeated.
10. **Sound effects match something visible**, one frame after the picture, 3 to 6 dB over the music. Rotate takes of a repeated sound.
11. **Grades and looks** go through `media-treatment`, never CSS filters.

Pick what serves this video. Using everything at once is the most common way an edit looks cheap.

## 4. Known traps

- Most registry blocks are landscape. Recompose or scale one into the safe area; never squeeze it.
- Every block arrives with sample words and sometimes sample logos, names or photos. Replace them all. If you can't, don't use the block.
- An overlay needs a transparent background or it hides the person. Render one frame and look.
- Only one render runs at a time per account. Let the second one wait; do not pass `--no-wait`.
- Footage with sparse keyframes freezes on seek: re-encode with `-g 30` first.
- Clip any graphic or caption that runs past the end of the video.

## 5. Before it is shown

1. `hyperframes check --json`: every error fixed, every warning read.
2. `hyperframes snapshot` at each caption, card and cut, and **look at the frames**.
3. Watch the finished file at phone size with sound. Check spelling against the audio, the first second, the face, the safe area and loudness (about -14 LUFS, true peak under -1 dBTP).
4. Fix what is wrong before the owner sees it. Report which HyperFrames parts were used, what was checked, and what was not.
