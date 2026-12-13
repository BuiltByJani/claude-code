---
name: color-grade
description: Professional colour grade for Jani's (@builtbyjani) Reels, checked with scopes so it is right every time. Use on EVERY edit before export (Jani, Nov 28: "when editing always make sure the color grade is perfect"), and whenever someone says color grade, grade, colour, warm it up, fix the colour, skin looks off, match the clips. Always allowed for every department.
---

# /color-grade — perfect every time

Jani's rule (Nov 28): the colour grade must be perfect on every edit. It is never skipped, never eyeballed only, and
always checked with scopes before export. Newest rule wins when notes disagree.

## The look
- **Default:** warm, honest, bright, clean. Real skin. Soft contrast. Never cold, grey, muddy or dark.
- **By formula:** raw confession = natural warm, minimal · dating/love = bright, soft pastel lift · grief/faith =
  warm, gentle, slightly lifted shadows, low saturation · callout = punchy contrast, warm · comeback = honest natural
  colour, no heavy look · "they told me NO" = a touch dimmer (never cold or crushed) for the NO, warm bloom for the win.
- **Girly finish (optional, subtle):** a hint of rose in the highlights (never in skin), matching the Reel's palette.
- **Never:** change skin tone, orange skin, green/magenta cast, crushed blacks, clipped whites, "teal and orange", halo.

## Steps (in this order)
1. **Measure each clip** (8-bit values):
   `ffmpeg -i clip.mov -vf "signalstats,metadata=print:file=-" -frames:v 30 -f null - 2>/dev/null | grep -E "YAVG|YMIN|YMAX|SATAVG|UAVG|VAVG" | sort | uniq -c | head`
   Targets: average luma YAVG 95-140 (face well lit), YMAX ≤ 250 (no clipping), YMIN ≥ 8, UAVG/VAVG close to 128
   (neutral; far off = colour cast), SATAVG roughly 25-55.
2. **Correct first (primary):** white balance, then exposure, then contrast.
   - White balance: `colortemperature=temperature=5600:mix=0.5` (warmer = lower K) or
     `colorbalance=rs=0.03:bs=-0.03` for small fixes.
   - Exposure/contrast: `eq=brightness=0.03:contrast=1.06:saturation=1.05:gamma=1.02`.
   - Lift shadows softly when faces sit dark: `curves=all='0/0.03 0.5/0.52 1/0.98'`.
3. **Protect skin:** check the vectorscope; skin must sit on the skin-tone line (between red and yellow, about
   11 o'clock). If it drifts, fix the cast, not the face. Never push saturation until skin turns orange.
4. **Add the look (secondary)** from "The look" above, gently (most looks are ±3-6% moves, not presets).
5. **Match every clip and room** so cuts don't jump: same white balance, same skin, same black level. Grade the
   hero clip first, then match the rest to it.
6. **Check with scopes before export** (render one frame per scene, before and after):
   `ffmpeg -ss 2 -i graded.mp4 -frames:v 1 -vf "split=3[a][b][c];[b]waveform=g=green:o=0.7,scale=1080:-1[w];[c]vectorscope=m=color3:g=color,scale=1080:-1[v];[a][w][v]vstack=3" scopes.png`
   Pass = face mid-tones in the upper-middle of the waveform, nothing flat-lined at the top, skin on the skin line,
   no cast, all scenes match. Look at the frame on a phone-sized view too.
7. **Save the grade** as a filter string (and an optional .cube LUT) in `exports/<job>/grade.txt` so it can be
   reused or changed ("warmer", "less pink") in seconds.

## Hand-off
Write in the EDD/edit notes: the grade per scene, the scope result (pass/fix), and anything that couldn't be fixed
(e.g. mixed daylight + lamp light: suggest a reshoot note for next time). /edit-qa fails any export without a scope
check.
