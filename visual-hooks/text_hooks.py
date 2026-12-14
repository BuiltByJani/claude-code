#!/usr/bin/env python3
"""TEXT HOOKS: six animated on-screen text hooks for talking-head Reels.

Technique study of the "Text hooks you need to steal" reel (Dec 10, 2026).
Copy the technique, never the creator's footage, wording or colors.

  title    Big serif title + subtitle, then on your hand beat it snaps into a
           white title card with a colored subtitle pill.
  popup    One word pops up from nothing with a small overshoot (bounce).
  swipeup  The word flies up from the bottom with motion blur, timed to a
           swipe gesture on your phone.
  writeon  Handwritten words draw on line by line, as if your finger writes them.
  reveal   You walk across the frame and the word appears behind you as you pass.
  split    A two-word phrase splits: the first word slides off with motion blur
           as your hand pushes it, the other word stays.

Every hook takes your talking clip, lays the text on it and exports a
1080x1920, 30 fps H.264 MP4 with your audio (same output as the other hooks).

USAGE (one line per hook)
  python text_hooks.py title   --clip talk.mov --text "TEXT HOOKS" --sub "you need to steal!" --snap 0.6 --out title.mp4
  python text_hooks.py popup   --clip talk.mov --text "POP UP" --at 0.4 --out popup.mp4
  python text_hooks.py swipeup --clip talk.mov --text "SWIPE UP" --at 0.5 --out swipe.mp4
  python text_hooks.py writeon --clip talk.mov --text "WRITING|ON|SCREEN" --at 0.2 --dur 1.6 --out write.mp4
  python text_hooks.py reveal  --clip walk.mov --text "TEXT REVEAL" --empty empty.mov --out reveal.mp4
  python text_hooks.py split   --clip talk.mov --text "TEXT SPLIT" --at 0.2 --split 1.0 --out split.mp4

Shared options: --start/--end (trim the clip, seconds), --at (second the text
appears), --until (second it leaves, default: stays to the end), --y (height of
the text, 0 = top, 1 = bottom), --size (font px), --color (hex), --font (path
to a .ttf/.otf/.ttc). "|" in --text starts a new line.
"""
import argparse
import math
import os
import sys

import cv2
import numpy as np

from common import OUT_FPS, OUT_H, OUT_W, comp, iter_clip, person_mask, still, write_video

try:
    from PIL import Image, ImageDraw, ImageFont
except ImportError:  # pragma: no cover
    sys.exit("Pillow is missing. Run: pip install -r requirements.txt")


# ---------------------------------------------------------------- fonts

FONTS = {
    "serif": [  # tall elegant serif, like the reference
        "/Library/Fonts/PlayfairDisplay-Bold.ttf",
        os.path.expanduser("~/Library/Fonts/PlayfairDisplay-Bold.ttf"),
        "/System/Library/Fonts/Supplemental/Didot.ttc",
        "/System/Library/Fonts/Supplemental/Times New Roman Bold.ttf",
        "C:/Windows/Fonts/timesbd.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",
    ],
    "italic": [  # subtitle under the title
        "/System/Library/Fonts/Supplemental/Arial Bold Italic.ttf",
        "C:/Windows/Fonts/arialbi.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-BoldItalic.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-BoldOblique.ttf",
    ],
    "hand": [  # marker handwriting for writeon
        "/System/Library/Fonts/Supplemental/Chalkboard.ttc",
        "/System/Library/Fonts/Supplemental/MarkerFelt.ttc",
        "/System/Library/Fonts/Supplemental/Bradley Hand Bold.ttf",
        "C:/Windows/Fonts/segoepr.ttf",
        "C:/Windows/Fonts/comic.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    ],
}


def load_font(kind, size, override=None):
    for path in ([override] if override else []) + FONTS[kind]:
        if path and os.path.exists(path):
            return ImageFont.truetype(path, size)
    if override:
        sys.exit(f"Font not found: {override}")
    print(f"WARNING: no {kind} font found, using Pillow's default font.")
    return ImageFont.load_default(size)


def hex_rgb(h):
    h = h.lstrip("#")
    if len(h) != 6:
        sys.exit(f"Colors are 6-digit hex, like FFFFFF. Got: {h}")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


# ---------------------------------------------------------------- layers
# A layer is (premultiplied BGR float32, alpha float32), cropped to its content.

def text_layer(text, font, fill=(255, 255, 255), box=None, pad=(0.35, 0.18), radius=0.25, line_gap=0.12,
               max_w=OUT_W * 0.9):
    """Render text (lines split on '|') to a layer, optionally on a rounded box.

    Shrinks to fit max_w so long words never run off the sides of the frame.
    """
    lines = text.split("|")
    asc, desc = font.getmetrics()
    lh = asc + desc
    widths = [font.getlength(ln) for ln in lines]
    tw, th = int(max(widths)) + 2, int(lh * len(lines) + lh * line_gap * (len(lines) - 1))
    px, py = (int(lh * pad[0]), int(lh * pad[1])) if box else (int(lh * 0.1), int(lh * 0.1))
    img = Image.new("RGBA", (tw + 2 * px, th + 2 * py), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    if box:
        d.rounded_rectangle([0, 0, img.width - 1, img.height - 1], radius=int(lh * radius), fill=box + (255,))
    for i, (ln, w) in enumerate(zip(lines, widths)):
        d.text((px + (tw - w) / 2, py + i * lh * (1 + line_gap)), ln, font=font, fill=fill + (255,))
    if img.width > max_w:
        img = img.resize((int(max_w), max(1, int(img.height * max_w / img.width))), Image.LANCZOS)
    a = np.asarray(img, dtype=np.float32) / 255.0
    rgb, alpha = a[..., :3][..., ::-1], a[..., 3]
    return np.ascontiguousarray(rgb * alpha[..., None]), np.ascontiguousarray(alpha)


def place(layer, cx, cy, scale=1.0, opacity=1.0, blur_x=0, blur_y=0, crop=None):
    """Put a layer on a full 1080x1920 canvas centred at (cx, cy).

    crop: (x0, x1) fraction of the layer width to keep (for write-on wipes).
    """
    col, a = layer
    h, w = a.shape
    if crop is not None:
        x0, x1 = int(crop[0] * w), int(math.ceil(crop[1] * w))
        keep = np.zeros_like(a)
        keep[:, x0:x1] = 1
        col, a = col * keep[..., None], a * keep
    s = max(scale, 1e-3)
    M = np.float32([[s, 0, cx - s * w / 2], [0, s, cy - s * h / 2]])
    col = cv2.warpAffine(col, M, (OUT_W, OUT_H), flags=cv2.INTER_LINEAR)
    a = cv2.warpAffine(a, M, (OUT_W, OUT_H), flags=cv2.INTER_LINEAR)
    for length, horiz in ((int(blur_x), True), (int(blur_y), False)):
        if length > 1:  # directional motion blur
            k = np.full((1, length) if horiz else (length, 1), 1.0 / length, np.float32)
            col, a = cv2.filter2D(col, -1, k), cv2.filter2D(a, -1, k)
    return col * opacity, a * opacity


def merge(*placed):
    """Stack placed layers (first = bottom)."""
    col = np.zeros((OUT_H, OUT_W, 3), np.float32)
    a = np.zeros((OUT_H, OUT_W), np.float32)
    for c, al in placed:
        col = c + col * (1 - al[..., None])
        a = al + a * (1 - al)
    return col, a


def draw(frame, placed, shadow=0.45):
    """Composite a placed layer on a frame with a soft drop shadow (the reference look)."""
    col, a = placed
    if a.max() <= 0.001:
        return frame
    out = frame.astype(np.float32)
    if shadow > 0:
        sh = cv2.warpAffine(a, np.float32([[1, 0, 4], [0, 1, 8]]), (OUT_W, OUT_H))
        sh = cv2.GaussianBlur(sh, (0, 0), 14) * shadow
        out *= (1 - sh[..., None])
    out = col * 255.0 + out * (1 - a[..., None])
    return np.clip(out, 0, 255).astype(np.uint8)


# ---------------------------------------------------------------- easing

def clamp01(x):
    return min(1.0, max(0.0, x))


def ease_out_cubic(x):
    x = clamp01(x)
    return 1 - (1 - x) ** 3


def ease_out_back(x, k=1.9):
    """0 -> overshoot (~1.1) -> 1."""
    x = clamp01(x)
    return 1 + (k + 1) * (x - 1) ** 3 + k * (x - 1) ** 2


def ease_in_out(x):
    x = clamp01(x)
    return x * x * (3 - 2 * x)


def visible(t, a):
    """Opacity with a quick fade in at --at and fade out at --until."""
    o = clamp01((t - a.at) / 0.08)
    if a.until is not None:
        o *= clamp01((a.until - t) / 0.15)
    return o


def exit_amount(t, a, dur=0.18):
    """0 before the exit, rising to 1 over `dur` seconds before --until."""
    if a.until is None:
        return 0.0
    return clamp01((t - (a.until - dur)) / dur)


# ---------------------------------------------------------------- the six hooks

def hook_title(a):
    big = text_layer(a.text, load_font("serif", a.size, a.font), fill=hex_rgb(a.color), max_w=OUT_W * 0.9 / 1.12)
    card = text_layer(a.text, load_font("serif", int(a.size * 0.62), a.font), fill=hex_rgb(a.color), box=(255, 255, 255))
    sub_font = load_font("italic", int(a.size * 0.32))
    sub_plain = text_layer(a.sub, sub_font) if a.sub else None
    sub_pill = text_layer(a.sub, sub_font, box=hex_rgb(a.color), pad=(0.3, 0.08), radius=0.15) if a.sub else None
    cx, cy = OUT_W / 2, a.y * OUT_H
    gap = a.size * 0.62

    def overlay(t, frame):
        o = visible(t, a)
        intro = ease_out_back((t - a.at) / 0.22)          # title slams in from 1.12x
        k = ease_out_back((t - a.snap) / 0.22, 1.4)        # 0 before the hand beat, 1 after
        k0 = clamp01((t - a.snap) / 0.06)                  # crossfade weight
        layers = []
        if k0 < 1:
            s = 1.12 - 0.12 * intro
            layers.append(place(big, cx, cy, s, o * (1 - k0)))
            if sub_plain:
                layers.append(place(sub_plain, cx, cy + gap * 1.45, 1, o * (1 - k0)))
        if k0 > 0:
            layers.append(place(card, cx, cy, 0.7 + 0.3 * k, o * k0))
            if sub_pill:
                layers.append(place(sub_pill, cx, cy + gap * 1.2, 0.7 + 0.3 * k, o * k0))
        return merge(*layers)
    return overlay


def hook_popup(a):
    layer = text_layer(a.text, load_font("serif", a.size, a.font), fill=hex_rgb(a.color))
    cx, cy = OUT_W / 2, a.y * OUT_H

    def overlay(t, frame):
        if t < a.at:
            return None
        s = ease_out_back((t - a.at) / 0.28)
        e = exit_amount(t, a)
        return place(layer, cx, cy, s + 0.15 * e, visible(t, a), blur_x=40 * e)
    return overlay


def hook_swipeup(a):
    layer = text_layer(a.text, load_font("serif", a.size, a.font), fill=hex_rgb(a.color))
    cx, ty = OUT_W / 2, a.y * OUT_H
    sy = OUT_H + layer[1].shape[0]                         # starts below the frame
    fly = 0.35

    def overlay(t, frame):
        if t < a.at:
            return None
        u = (t - a.at) / fly
        y = sy + (ty - sy) * ease_out_cubic(u)
        speed = 3 * (1 - clamp01(u)) ** 2 * abs(sy - ty) / (fly * OUT_FPS)   # px per frame
        e = exit_amount(t, a, 0.2)                          # leaves the way it came: up
        y -= e * e * (ty + layer[1].shape[0])
        return place(layer, cx, y, 1, visible(t, a), blur_y=min(160, speed * 0.8 + 140 * e))
    return overlay


def hook_writeon(a):
    font = load_font("hand", a.size, a.font)
    lines = a.text.split("|")
    layers = [text_layer(ln, font, fill=hex_rgb(a.color)) for ln in lines]
    lh = max(l[1].shape[0] for l in layers) * 0.95
    top = a.y * OUT_H - lh * (len(lines) - 1) / 2
    chars = [max(1, len(ln.replace(" ", ""))) for ln in lines]
    per = a.dur / sum(chars)                               # seconds per letter
    starts = np.cumsum([0] + chars[:-1]) * per
    rng = np.random.default_rng(3)

    def overlay(t, frame):
        if t < a.at:
            return None
        o = visible(t, a)
        jx, jy = rng.normal(0, 0.8, 2)                     # tiny hand-drawn boil
        placed = []
        for i, (ly, st, n) in enumerate(zip(layers, starts, chars)):
            p = clamp01((t - a.at - st) / (n * per))
            if p <= 0:
                break
            placed.append(place(ly, OUT_W / 2 + jx, top + i * lh + jy, 1, o, crop=(0, p)))
        return merge(*placed) if placed else None
    return overlay


def hook_reveal(a):
    layer = text_layer(a.text, load_font("serif", a.size, a.font), fill=hex_rgb(a.color))
    cx, cy = OUT_W / 2, a.y * OUT_H
    w = layer[1].shape[1]
    soft = 40.0
    rightward = a.direction == "right"
    before = cx - w / 2 - soft if rightward else cx + w / 2 + soft   # edge before you reach the text
    after = cx + w / 2 + soft if rightward else cx - w / 2 - soft    # edge once you are past it
    plate = still(a.empty, at=0.5) if a.empty else None
    state = {"edge": None, "seen": False}
    xx = np.arange(OUT_W, dtype=np.float32)

    def edge_at(t, frame):
        if plate is None:                                   # timed wipe over --dur
            return before + (after - before) * ease_in_out((t - a.at) / a.dur), None
        m = person_mask(frame, plate, a.thresh)
        cols = np.nonzero(m > 0.5)[1]
        if len(cols) < 500:                                 # nobody in frame
            return (after if state["seen"] else before), m
        state["seen"] = True
        x = float(np.median(cols))                          # your body's centre line
        x = x if state["edge"] is None else 0.6 * state["edge"] + 0.4 * x
        if state["edge"] is not None:                       # never un-reveal: light changes or
            x = max(x, state["edge"]) if rightward else min(x, state["edge"])  # shadows after you exit
        state["edge"] = x
        return x, m

    def overlay(t, frame):
        if t < a.at:
            return None, None
        edge, mask = edge_at(t, frame)
        ramp = np.clip((edge - xx) / soft, 0, 1) if rightward else np.clip((xx - edge) / soft, 0, 1)
        col, al = place(layer, cx, cy, 1, visible(t, a))
        return (col * ramp[None, :, None], al * ramp[None, :]), mask
    return overlay


def hook_split(a):
    font = load_font("serif", a.size, a.font)
    words = a.text.replace("|", " ").split()
    if len(words) < 2:
        sys.exit('split needs two words, like --text "TEXT SPLIT"')
    first, rest = words[0], " ".join(words[1:])
    l1, l2 = text_layer(first, font, fill=hex_rgb(a.color)), text_layer(rest, font, fill=hex_rgb(a.color))
    space = font.getlength(" ")
    w1, w2 = l1[1].shape[1], l2[1].shape[1]
    total = w1 + space + w2
    x1 = OUT_W / 2 - total / 2 + w1 / 2
    x2 = OUT_W / 2 + total / 2 - w2 / 2
    cy = a.y * OUT_H
    slide = 0.3

    def overlay(t, frame):
        if t < a.at:
            return None
        o = visible(t, a)
        s = ease_out_back((t - a.at) / 0.25, 1.2)
        u = (t - a.split) / slide
        k = ease_out_cubic(u) if u > 0 else 0.0
        speed = 3 * (1 - clamp01(u)) ** 2 if 0 < u < 1 else 0
        out_x = x1 - k * (x1 + w1)                          # first word leaves to the left
        keep_x = x2 + (OUT_W / 2 - x2) * k if a.recenter else x2
        return merge(place(l1, out_x, cy, s, o * (1 - clamp01(u * 1.4 - 0.4)), blur_x=min(150, speed * 60)),
                     place(l2, keep_x, cy, s, o))
    return overlay


HOOKS = {"title": hook_title, "popup": hook_popup, "swipeup": hook_swipeup,
         "writeon": hook_writeon, "reveal": hook_reveal, "split": hook_split}

DEFAULTS = {  # size, y, color
    "title": (150, 0.22, "E8401C"),
    "popup": (150, 0.62, "FFFFFF"),
    "swipeup": (130, 0.33, "FFFFFF"),
    "writeon": (110, 0.52, "FFFFFF"),
    "reveal": (120, 0.68, "FFFFFF"),
    "split": (130, 0.56, "FFFFFF"),
}


# ---------------------------------------------------------------- main

def main():
    p = argparse.ArgumentParser(description="Animated text hooks", formatter_class=argparse.RawDescriptionHelpFormatter,
                                epilog=__doc__.split("USAGE", 1)[1])
    p.add_argument("hook", choices=sorted(HOOKS))
    p.add_argument("--clip", required=True, help="your talking (or walking) clip")
    p.add_argument("--text", required=True, help='words on screen, "|" = new line')
    p.add_argument("--out", default=None)
    p.add_argument("--start", type=float, default=0.0, help="trim: second of the clip to start from")
    p.add_argument("--end", type=float, default=None, help="trim: second of the clip to stop at")
    p.add_argument("--at", type=float, default=0.0, help="second (after --start) the text appears")
    p.add_argument("--until", type=float, default=None, help="second the text leaves (default: stays)")
    p.add_argument("--y", type=float, default=None, help="text height, 0 = top, 1 = bottom")
    p.add_argument("--size", type=int, default=None, help="font size in px (1080-wide frame)")
    p.add_argument("--color", default=None, help="hex color, e.g. FFFFFF")
    p.add_argument("--font", default=None, help="path to a .ttf/.otf/.ttc font")
    p.add_argument("--sub", default="", help="title: subtitle under the title")
    p.add_argument("--snap", type=float, default=0.6, help="title: second of your hand beat (card snaps in)")
    p.add_argument("--dur", type=float, default=1.6, help="writeon: seconds to write it all; reveal: wipe length without --empty")
    p.add_argument("--split", type=float, default=1.0, help="split: second the first word slides away")
    p.add_argument("--recenter", action="store_true", help="split: slide the remaining word to the centre")
    p.add_argument("--empty", default=None, help="reveal: empty plate (tripod) so the text follows you and sits behind you")
    p.add_argument("--direction", choices=["right", "left"], default="right", help="reveal: which way you walk")
    p.add_argument("--thresh", type=int, default=28, help="reveal: matte sensitivity (same as hooks 2 and 3)")
    a = p.parse_args()

    for path in (a.clip, a.empty):
        if path and not os.path.exists(path):
            sys.exit(f"File not found: {path}")
    size, y, color = DEFAULTS[a.hook]
    a.size, a.y, a.color = a.size or size, a.y if a.y is not None else y, a.color or color
    a.out = a.out or f"texthook_{a.hook}.mp4"
    if a.end is not None and a.end <= a.start:
        sys.exit("--end must be after --start")
    if a.until is not None and a.until <= a.at:
        sys.exit("--until must be after --at")
    if a.hook == "title" and a.snap < a.at:
        sys.exit("--snap must be at or after --at")
    if a.hook == "split" and a.split < a.at:
        sys.exit("--split must be at or after --at")
    if a.dur <= 0:
        sys.exit("--dur must be more than 0")

    overlay = HOOKS[a.hook](a)

    def frames():
        for i, f in enumerate(iter_clip(a.clip, a.start, a.end)):
            t = i / OUT_FPS
            if a.hook == "reveal":
                placed, mask = overlay(t, f)
                if placed is None:
                    yield f
                    continue
                out = draw(f, placed)
                yield comp(f, out, mask) if mask is not None else out   # you stay in front of the text
            else:
                placed = overlay(t, f)
                yield f if placed is None else draw(f, placed)

    dur = (a.end - a.start) if a.end is not None else None
    write_video(frames(), a.out, audio=[(a.clip, a.start, 0.0, dur)])


if __name__ == "__main__":
    main()
