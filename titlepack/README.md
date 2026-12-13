# BuiltByJani Title Pack (Remotion)
Your animated text styles, built once in code so they look identical every time:
- **WordSlam**: words slam in one by one from the camera with a 3-frame shake
- **FlyingWords**: a word flies past your head and slams on the wall behind you
- **LightbulbPop**: on your snap, a warm bulb pops above your head and a line types under it
- **Storyboard**: the example-video generator used on every Notion page

## On your Mac (one time)
1. Move this folder to `~/claude-code/creator-os/titlepack`
2. In Terminal: `cd ~/claude-code/creator-os/titlepack && npm install`
3. Preview: `npm run studio`  ·  Render with transparency: `npm run render:slam` (also `render:fly`, `render:bulb`)
Change the words in `props/*.json`. Renders are ProRes 4444 with alpha, so they drop straight into CapCut/DaVinci above or below your cut-out.
Fonts are bundled (Playfair Display, Anton, OFL licence, commercial use OK). Colours never red or orange.

---
**Nov 28 2026:** saved to GitHub from the Google Drive copy (titlepack-source.zip, Nov 27) so it can't get lost.
The copy on Jani's Mac (`~/claude-code/creator-os/titlepack`) is newer (it has the named palettes in `theme.ts`):
when the Mac is set up, commit that version over this one (newest wins). Added here: girly + pop accent colours
(barbiePink, bubblegum, lavender, babyBlue, cherry, petal, strawberry, hotPink, orchid, lilac, red, electricBlue,
emerald, white). Tested: type-check passes and WordSlam renders with `"accent":"barbiePink"`.
