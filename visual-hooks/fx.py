#!/usr/bin/env python3
"""FX: the effects your Reel pages ask for, one command each.

Every effect reads your clip(s) and writes a 1080x1920, 30 fps MP4 with your
audio. Chain them: the --out of one is the --clip of the next.

  coldopen    Slow-motion hit (glass, splash, slam, drop): normal speed, then it
              slows to a crawl right on the hit with a push-in, then a hard cut.
  palm        Words sit ON your open palm and move with your hand (post. / close.).
              A word like 3:00:00 counts down.
  fingerpop   A word pops out of your fingertip when you point.
  flyword     A word flies past your head and slams on the wall BEHIND you.
              Add --crumble to make it fall apart later.
  screencard  Your screen recording floats beside you as a phone card, then flips away.
  bulb        A doodle lightbulb pops beside your head on your finger snap.
  clone       A second you, from a second take on the same tripod.
  shatter     The picture cracks like glass and the pieces fall away into the next shot.
  ramp        Lean-in speed ramp: you rush at the lens, it speeds up and punches in.
  snapchange  Snap your fingers, a puff of smoke, and you're in a different scene.
  bodywipe    Walk into the lens (--mode cover) or duck out of frame (--mode duck)
              and you come out in the next shot.
  stamp       Rubber-stamp words slam onto the frame (DELETED, MAY, JUNE 2...).
  pullback    Starts tight on your hands and pulls back to you.
  split       Then and now: two clips stacked, each with a date stamp.
  freeze      Freeze frame with words (PASS THE POTATOES) or a warm spotlight.
  zoomthrough Rush into a spot in the frame and come out in the next shot.
  whip        Whip-pan from one shot to the next.

USAGE
  python fx.py coldopen    --clip slow.mov --slow 6 --out cold.mp4
  python fx.py palm        --clip talk.mov --words "post.|close.|3:00:00" --out palm.mp4
  python fx.py fingerpop   --clip talk.mov --text "7 DAYS" --out pop.mp4
  python fx.py flyword     --clip talk.mov --text "2027" --at 0.6 --out fly.mp4
  python fx.py screencard  --clip talk.mov --screen screen.mov --at 0 --until 3 --out card.mp4
  python fx.py bulb        --clip talk.mov --out bulb.mp4
  python fx.py clone       --clip takeA.mov --b takeB.mov --empty plate.mov --out clone.mp4
  python fx.py shatter     --clip a.mov --next b.mov --at 1.0 --out shatter.mp4
  python fx.py ramp        --clip talk.mov --at 11.2 --out ramp.mp4
  python fx.py snapchange  --clip night.mov --next morning.mov --out snap.mp4
  python fx.py bodywipe    --clip walk.mov --next close.mov --mode cover --out wipe.mp4
  python fx.py stamp       --clip talk.mov --text "MAY|JUNE|JULY" --at "0,1.2,2.4" --out stamps.mp4
  python fx.py pullback    --clip wide4k.mov --from 2.6 --x 0.5 --y 0.75 --out pull.mp4
  python fx.py split       --clip then.mov --next now.mov --labels "OCT 20|NOV 23" --out split.mp4
  python fx.py freeze      --clip talk.mov --at 3.2 --hold 0.6 --text "PASS THE|POTATOES" --out freeze.mp4
  python fx.py zoomthrough --clip a.mov --next b.mov --at 2.0 --x 0.5 --y 0.4 --out zoom.mp4
  python fx.py whip        --clip a.mov --next b.mov --at 2.0 --out whip.mp4

Shared: --start/--end trim the first clip, --next-start/--next-end trim the
second, --color (hex), --size (font px), --font (path), --y (0 top, 1 bottom).
Leave --at out on palm, fingerpop, bulb, snapchange and bodywipe: they find
your hand, snap or move by themselves. Give --at only if they pick the wrong moment.
"""
import argparse
import math
import os
import re
import sys

import cv2
import numpy as np

from common import OUT_FPS, OUT_H, OUT_W, fit_9x16, iter_clip, still, write_video
from text_hooks import clamp01, draw, ease_in_out, ease_out_back, ease_out_cubic, hex_rgb, load_font, merge, place, \
    text_layer

RNG = np.random.default_rng(7)


# ---------------------------------------------------------------- small helpers

def times(s, n=None):
    """'1.2,2.4' -> [1.2, 2.4]."""
    if s is None or s == "":
        return []
    try:
        v = [float(x) for x in str(s).split(",") if x.strip()]
    except ValueError:
        sys.exit(f"Times are seconds separated by commas, like 1.2,2.4. Got: {s}")
    return v


def rotated(layer, angle):
    """Rotate a layer (col, alpha) by angle degrees, growing the canvas so nothing is cut off."""
    col, a = layer
    h, w = a.shape
    M = cv2.getRotationMatrix2D((w / 2, h / 2), -angle, 1.0)
    c, s = abs(M[0, 0]), abs(M[0, 1])
    nw, nh = int(h * s + w * c) + 2, int(h * c + w * s) + 2
    M[0, 2] += nw / 2 - w / 2
    M[1, 2] += nh / 2 - h / 2
    return cv2.warpAffine(col, M, (nw, nh)), cv2.warpAffine(a, M, (nw, nh))


def blend(f1, f2, k):
    return cv2.addWeighted(f1, 1 - k, f2, k, 0) if 0 < k < 1 else (f2 if k >= 1 else f1)


def zoom(frame, s, cx=0.5, cy=0.5):
    """Scale about a point (fractions of the frame), keeping the frame filled."""
    if abs(s - 1) < 1e-3:
        return frame
    M = np.float32([[s, 0, (1 - s) * cx * OUT_W], [0, s, (1 - s) * cy * OUT_H]])
    return cv2.warpAffine(frame, M, (OUT_W, OUT_H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)


def shake(frame, amt):
    if amt <= 0:
        return frame
    dx, dy = RNG.normal(0, amt, 2)
    return cv2.warpAffine(frame, np.float32([[1, 0, dx], [0, 1, dy]]), (OUT_W, OUT_H), borderMode=cv2.BORDER_REFLECT)


def native_frames(path, start=0.0, end=None):
    """All frames of a SHORT clip at its own frame rate (for slow motion), plus that fps."""
    cap = cv2.VideoCapture(path)
    if not cap.isOpened():
        sys.exit(f"Could not open {path}")
    fps = cap.get(cv2.CAP_PROP_FPS) or 30
    out = []
    while True:
        ok, f = cap.read()
        if not ok:
            break
        t = cap.get(cv2.CAP_PROP_POS_MSEC) / 1000
        if t < start - 1e-3:
            continue
        if end is not None and t > end:
            break
        out.append(fit_9x16(f))
    cap.release()
    if not out:
        sys.exit(f"No frames in {path} for that range.")
    return out, fps


def sample(frames, fps, s):
    """Frame at source time s seconds, blended between neighbours (smooth slow motion)."""
    x = min(max(s * fps, 0), len(frames) - 1)
    i = int(x)
    j = min(i + 1, len(frames) - 1)
    return blend(frames[i], frames[j], x - i)


def motion_peak(frames, fps):
    """Second with the biggest sudden change (the hit/splash/slam)."""
    small = [cv2.resize(cv2.cvtColor(f, cv2.COLOR_BGR2GRAY), (108, 192)).astype(np.float32) for f in frames]
    d = [0.0] + [float(np.abs(small[i] - small[i - 1]).mean()) for i in range(1, len(small))]
    d = np.convolve(d, np.ones(3) / 3, "same")
    rise = np.diff(d, prepend=d[0])
    return int(np.argmax(rise)) / fps


def font(a, kind="serif", scale=1.0):
    return load_font(kind, int(a.size * scale), a.font)


def clip_frames(a):
    return iter_clip(a.clip, a.start, a.end)


def clip_audio(a, offset=0.0):
    dur = (a.end - a.start) if a.end is not None else None
    return [(a.clip, a.start, offset, dur)]


def first_audio(a):
    """Audio of --clip up to the cut, then --next from its start."""
    return [(a.clip, a.start, 0.0, a.cut), (a.next, a.next_start, a.cut, None)]


def need(a, *names):
    for n in names:
        if getattr(a, n) in (None, ""):
            sys.exit(f"{a.fx} needs --{n.replace('_', '-')}")


# ---------------------------------------------------------------- effects

def fx_coldopen(a):
    frames, fps = native_frames(a.clip, a.start, a.end)
    real = len(frames) / fps
    hit = a.at if a.at is not None else motion_peak(frames, fps)
    print(f"Clip is {fps:.0f} fps; the hit is at {hit:.2f}s.")
    slow = a.slow / 100.0
    lead = min(a.lead, hit)           # seconds of real-time action before the hit
    n = int(round(a.len * OUT_FPS))
    out, s = [], hit - lead
    for i in range(n):
        t = i / OUT_FPS
        # speed: 100% until 0.08 s before the hit point, eases down to --slow, stays there
        k = ease_in_out((t - (lead - 0.08)) / 0.22)
        speed = 1 + (slow - 1) * k
        f = sample(frames, fps, min(s, real - 1 / fps))
        f = zoom(f, 1 + (a.push - 1) * ease_in_out(t / a.len), a.x, a.y)
        out.append(f)
        s += speed / OUT_FPS
    # cold opens are usually silent under music; --keep-audio keeps the real sound (slowed)
    audio = [(a.clip, a.start + hit - lead, 0.0, a.len, 1.0)] if a.keep_audio else []
    write_video(out, a.out, audio=audio)


def fx_palm(a):
    from track import Hands
    words = a.words.split("|")
    at = times(a.at)
    det = Hands()
    lays = {}
    st = {"next": 0, "open_run": 0, "closed_run": 0, "armed": True, "slots": [], "tidx": -1}

    def countdown(w, t_shown):
        m = re.fullmatch(r"(\d+):(\d\d):(\d\d)", w)
        if not m:
            return w
        total = int(m[1]) * 3600 + int(m[2]) * 60 + int(m[3]) - int(t_shown * 7)   # ticks fast so it reads as counting
        total = max(total, 0)
        return f"{total // 3600}:{total // 60 % 60:02d}:{total % 60:02d}"

    def new_slot(k, h, t):
        return {"k": k, "pos": h["palm"].copy(), "size": h["size"], "ang": h["angle"], "since": t, "miss": 0}

    def frames():
        for i, f in enumerate(clip_frames(a)):
            t = i / OUT_FPS
            opens = sorted((h for h in det(f, t) if h["open"]), key=lambda h: h["palm"][0])
            slots = st["slots"]
            if at:      # timed: word k shows on your biggest open palm from at[k] to at[k+1]
                k = max([j for j, x in enumerate(at) if x <= t], default=-1)
                if k != st["tidx"]:
                    st["tidx"] = k
                    slots.clear()
                if 0 <= k < len(words) and not slots and opens:
                    slots.append(new_slot(k, max(opens, key=lambda h: h["size"]), t))
            else:       # automatic: each new open palm gets the next word; two palms at once get one word each
                if opens:
                    st["open_run"], st["closed_run"] = st["open_run"] + 1, 0
                else:
                    st["open_run"], st["closed_run"] = 0, st["closed_run"] + 1
                    if st["closed_run"] >= 6:
                        st["armed"] = True
                if st["armed"] and st["open_run"] >= 4 and st["next"] < len(words):
                    n = min(len(opens), 2, len(words) - st["next"])
                    for h in opens[:n] if n == len(opens) else sorted(opens, key=lambda h: -h["size"])[:n]:
                        slots.append(new_slot(st["next"], h, t))
                        st["next"] += 1
                    slots.sort(key=lambda s: s["pos"][0])
                    for j, s in enumerate(slots):        # left hand on screen reads first
                        s["k"] = st["next"] - len(slots) + j
                    st["armed"] = False
            used = set()
            for s in slots:             # follow each word's own hand
                best = min(((float(np.linalg.norm(h["palm"] - s["pos"])), j) for j, h in enumerate(opens)
                            if j not in used), default=None)
                if best and best[0] < 2.5 * s["size"]:
                    h = opens[best[1]]
                    used.add(best[1])
                    s["pos"] = s["pos"] * 0.45 + h["palm"] * 0.55
                    s["size"] = s["size"] * 0.6 + h["size"] * 0.4
                    s["ang"] = s["ang"] * 0.7 + max(-35, min(35, h["angle"])) * 0.3
                    s["miss"] = 0
                else:
                    s["miss"] += 1
            slots[:] = [s for s in slots if s["miss"] <= 4]
            out = f
            for s in slots:
                w = countdown(words[s["k"]], t - s["since"])
                key = (w, int(s["size"] // 6))
                if key not in lays:
                    if len(lays) > 64:
                        lays.clear()
                    px = max(48, int(s["size"] * a.scale))
                    lays[key] = text_layer(w, load_font("serif", px, a.font), fill=hex_rgb(a.color))
                pop = ease_out_back((t - s["since"]) / 0.22)
                cx, cy = s["pos"]
                out = draw(out, place(rotated(lays[key], s["ang"]), cx, cy - s["size"] * 0.1, max(pop, 0.01)),
                           shadow=0.6)
            yield out

    write_video(frames(), a.out, audio=clip_audio(a))


def fx_fingerpop(a):
    from track import Hands
    det = Hands()
    lay = text_layer(a.text, font(a), fill=hex_rgb(a.color))
    at = times(a.at)
    st = {"t0": at[0] if at else None, "pos": None, "run": 0}

    def frames():
        for i, f in enumerate(clip_frames(a)):
            t = i / OUT_FPS
            hands = det(f, t) if st["t0"] is None or t - st["t0"] < 0.4 else []
            pt = next((h["tip"] for h in hands if h["pointing"]), None)
            if pt is None and hands and st["t0"] is not None:
                pt = hands[0]["tip"]
            if st["t0"] is None:
                st["run"] = st["run"] + 1 if pt is not None else 0
                if st["run"] == 4:
                    st["t0"] = t
                    print(f"Saw you point at {t:.2f}s.")
            if pt is not None and (st["t0"] is None or t - st["t0"] < 0.4):
                st["pos"] = pt if st["pos"] is None else st["pos"] * 0.5 + pt * 0.5
            if st["t0"] is None or t < st["t0"] or st["pos"] is None or (a.until and t > a.until):
                yield f
                continue
            u = t - st["t0"]
            s = ease_out_back(u / 0.3)
            x, y = st["pos"]
            y -= (lay[1].shape[0] * 0.75 + 30) * ease_out_cubic(u / 0.35)   # rises off the fingertip
            hw, hh = lay[1].shape[1] / 2 + 30, lay[1].shape[0] / 2 + 30     # never off the edge
            x, y = min(max(x, hw), OUT_W - hw), min(max(y, hh + 250), OUT_H - hh - 420)
            yield draw(f, place(lay, x, y, max(s, 0.01)))

    write_video(frames(), a.out, audio=clip_audio(a))


def shards(img_h, img_w, n, cx, cy):
    """Voronoi glass pieces (more, smaller pieces near the impact point)."""
    pts = []
    for _ in range(n):
        r = abs(RNG.normal(0, 0.35)) * max(img_w, img_h)
        th = RNG.uniform(0, 2 * math.pi)
        pts.append((min(img_w - 1, max(0, cx + r * math.cos(th))), min(img_h - 1, max(0, cy + r * math.sin(th)))))
    sub = cv2.Subdiv2D((0, 0, img_w, img_h))
    for p in pts:
        sub.insert((float(p[0]), float(p[1])))
    facets, centers = sub.getVoronoiFacetList([])
    out = []
    for poly, c in zip(facets, centers):
        poly = np.clip(np.array(poly, np.float32), [0, 0], [img_w - 1, img_h - 1])
        out.append((poly, np.array(c, np.float32)))
    return out


def shatter_frames(frame, behind, cx, cy, n_frames, pieces=70):
    """Crack for 4 frames, then the pieces fall and spin away revealing `behind` frames."""
    cells = shards(OUT_H, OUT_W, pieces, cx, cy)
    cracks = np.zeros((OUT_H, OUT_W), np.uint8)
    for poly, _ in cells:
        cv2.polylines(cracks, [poly.astype(np.int32)], True, 255, 2, cv2.LINE_AA)
    vel = []
    for poly, c in cells:
        d = c - np.array([cx, cy], np.float32)
        d /= (np.linalg.norm(d) + 1e-3)
        vel.append((d * RNG.uniform(6, 22) + RNG.normal(0, 3, 2), RNG.uniform(-9, 9)))
    out = []
    for i in range(n_frames):
        bg = behind(i)
        if i < 4:   # cracks spread out from the impact
            r = (i + 1) / 4 * max(OUT_W, OUT_H)
            m = np.zeros_like(cracks)
            cv2.circle(m, (int(cx), int(cy)), int(r), 255, -1)
            c = cv2.bitwise_and(cracks, m)
            f = frame.copy()
            f[c > 0] = (255, 255, 255)
            out.append(shake(f, 6 - i))
            continue
        k = i - 4
        canvas = bg.copy()
        for (poly, cen), (v, spin) in zip(cells, vel):
            g = 2.2 * k * k                                  # gravity
            dx, dy = v[0] * k, v[1] * k + g
            M = cv2.getRotationMatrix2D((float(cen[0]), float(cen[1])), spin * k, 1 - 0.012 * k)
            M[0, 2] += dx
            M[1, 2] += dy
            mask = np.zeros((OUT_H, OUT_W), np.uint8)
            cv2.fillPoly(mask, [poly.astype(np.int32)], 255)
            x0, y0, w, h = cv2.boundingRect(poly.astype(np.int32))
            if w < 2 or h < 2:
                continue
            piece_m = cv2.warpAffine(mask, M, (OUT_W, OUT_H))
            if piece_m.max() == 0:
                continue
            piece = cv2.warpAffine(frame, M, (OUT_W, OUT_H))
            edge = cv2.morphologyEx(piece_m, cv2.MORPH_GRADIENT, np.ones((3, 3), np.uint8))
            sel = piece_m > 127
            canvas[sel] = piece[sel]
            canvas[edge > 0] = np.clip(canvas[edge > 0].astype(np.int16) + 90, 0, 255).astype(np.uint8)
        out.append(canvas)
    return out


def fx_shatter(a):
    need(a, "at")
    a.cut = a.at
    cx, cy = a.x * OUT_W, a.y * OUT_H
    nxt = iter_clip(a.next, a.next_start, a.next_end) if a.next else iter_clip(a.clip, a.start + a.at, a.end)
    first = list(iter_clip(a.clip, a.start, a.start + a.at + 1 / OUT_FPS))
    frozen = first[-1]
    n_sh = int(0.7 * OUT_FPS)
    buf = []

    def behind(i):
        while len(buf) <= i:
            buf.append(next(nxt))
        return buf[i]

    def frames():
        yield from first[:-1]
        yield from shatter_frames(frozen, behind, cx, cy, n_sh)
        yield from buf[n_sh:]
        yield from nxt

    if a.next:
        audio = [(a.clip, a.start, 0.0, a.at), (a.next, a.next_start, a.at, None)]
    else:
        audio = clip_audio(a)
    write_video(frames(), a.out, audio=audio)


def fx_flyword(a):
    from track import Person
    plate = still(a.empty) if a.empty else None
    seg = Person(plate, a.thresh)
    lay = text_layer(a.text, font(a), fill=hex_rgb(a.color))
    at = times(a.at)[0] if a.at else 0.3
    fly = 0.32
    cx, cy = OUT_W / 2, a.y * OUT_H
    crumble = a.until

    def frames():
        crumb = None
        for i, f in enumerate(clip_frames(a)):
            t = i / OUT_FPS
            if t < at:
                yield f
                continue
            u = (t - at) / fly
            mask = seg(f)
            if crumble is not None and t >= crumble:
                if crumb is None:   # the wall text breaks into pieces once
                    crumb = (place(lay, cx, cy), shards(OUT_H, OUT_W, 40, cx, cy), t)
                (wcol, wal), cells, t0 = crumb
                k = (t - t0) * OUT_FPS
                bgc, bga = np.zeros_like(wcol), np.zeros_like(wal)
                for poly, cen in cells:
                    M = cv2.getRotationMatrix2D((float(cen[0]), float(cen[1])), (cen[0] - cx) * 0.02 * k, 1)
                    M[1, 2] += 1.1 * k * k
                    pm = np.zeros(f.shape[:2], np.float32)
                    cv2.fillPoly(pm, [poly.astype(np.int32)], 1.0)
                    pa = cv2.warpAffine(wal * pm, M, (OUT_W, OUT_H))
                    pc = cv2.warpAffine(wcol * pm[..., None], M, (OUT_W, OUT_H))
                    bgc = pc + bgc * (1 - pa[..., None])
                    bga = pa + bga * (1 - pa)
                placed = (bgc, bga)
                behind = draw(f, placed, shadow=0.2)
                yield (f.astype(np.float32) * mask[..., None] + behind.astype(np.float32) * (1 - mask[..., None])
                       ).astype(np.uint8)
                continue
            if u < 1:   # flying in from in front of the lens, over you
                e = ease_out_cubic(u)
                s = 4.0 - 3.0 * e
                y = cy + (OUT_H * 0.25) * (1 - e)
                out = draw(f, place(lay, cx, y, s, min(1, u * 3), blur_y=int(60 * (1 - e))))
                yield out if u < 0.55 else (f * mask[..., None] + out * (1 - mask[..., None])).astype(np.uint8)
                continue
            slam = max(0.0, 1 - (t - at - fly) * OUT_FPS / 3)       # 3-frame shake on the slam
            out = draw(f, place(lay, cx, cy, 1.0), shadow=0.35)
            out = (f * mask[..., None] + out * (1 - mask[..., None])).astype(np.uint8)   # you stay in front
            yield shake(out, 10 * slam)

    write_video(frames(), a.out, audio=clip_audio(a))


def rounded_card(img, w, radius=46, border=10):
    h = int(img.shape[0] * w / img.shape[1])
    img = cv2.resize(img, (w, h), interpolation=cv2.INTER_AREA)
    W, H = w + 2 * border, h + 2 * border
    col = np.zeros((H, W, 3), np.float32)
    col[:] = (0.08, 0.08, 0.08)
    col[border:border + h, border:border + w] = img / 255.0
    a = np.zeros((H, W), np.uint8)
    cv2.rectangle(a, (radius, 0), (W - radius, H), 255, -1)
    cv2.rectangle(a, (0, radius), (W, H - radius), 255, -1)
    for x, y in ((radius, radius), (W - radius, radius), (radius, H - radius), (W - radius, H - radius)):
        cv2.circle(a, (x, y), radius, 255, -1, cv2.LINE_AA)
    a = a.astype(np.float32) / 255.0
    return col * a[..., None], a


def fx_screencard(a):
    need(a, "screen")
    at = times(a.at)[0] if a.at else 0.0
    cap = cv2.VideoCapture(a.screen)
    if not cap.isOpened():
        sys.exit(f"Could not open {a.screen}")
    sfps = cap.get(cv2.CAP_PROP_FPS) or 30
    sframes = []
    while True:
        ok, fr = cap.read()
        if not ok:
            break
        sframes.append(fr)
    cap.release()
    w = int(OUT_W * a.width)
    cx = OUT_W * (1 - a.width / 2 - 0.035) if a.side == "right" else OUT_W * (a.width / 2 + 0.035)
    cy = OUT_H * a.y

    def frames():
        for i, f in enumerate(clip_frames(a)):
            t = i / OUT_FPS
            if t < at or (a.until and t > a.until + 0.3):
                yield f
                continue
            u = t - at
            sf = sframes[min(len(sframes) - 1, int(u * sfps))]
            card = rotated(rounded_card(sf, w), 4 if a.side == "right" else -4)
            s = ease_out_back(u / 0.3)
            sx = 1.0
            if a.until and t > a.until:                     # flips away
                sx = max(0.02, 1 - ease_in_out((t - a.until) / 0.3))
            col, al = card
            if sx < 1:
                nw = max(2, int(al.shape[1] * sx))
                col, al = cv2.resize(col, (nw, al.shape[0])), cv2.resize(al, (nw, al.shape[0]))
            yield draw(f, place((col, al), cx, cy, max(s, 0.01)), shadow=0.55)

    write_video(frames(), a.out, audio=clip_audio(a))


def bulb_layer(size, color):
    s = size
    img = np.zeros((int(s * 2.2), int(s * 2.2), 4), np.uint8)
    c = (int(s * 1.1), int(s * 1.0))
    col = tuple(int(x) for x in color[::-1]) + (255,)
    th = max(3, s // 14)
    cv2.circle(img, c, int(s * 0.42), (210, 245, 255, 120), -1, cv2.LINE_AA)       # warm glow fill
    cv2.circle(img, c, int(s * 0.42), col, th, cv2.LINE_AA)
    bx = int(s * 0.2)
    for k in range(3):                                                             # screw base
        y = int(c[1] + s * 0.48 + k * th * 1.6)
        cv2.line(img, (c[0] - bx, y), (c[0] + bx, y), col, th, cv2.LINE_AA)
    cv2.line(img, (c[0] - int(s * 0.1), c[1] + int(s * 0.1)), (c[0], c[1] - int(s * 0.12)), col, th, cv2.LINE_AA)
    cv2.line(img, (c[0], c[1] - int(s * 0.12)), (c[0] + int(s * 0.1), c[1] + int(s * 0.1)), col, th, cv2.LINE_AA)
    for k in range(7):                                                             # rays
        ang = math.radians(-180 + k * 30)
        r0, r1 = s * 0.56, s * 0.78
        p0 = (int(c[0] + r0 * math.cos(ang)), int(c[1] + r0 * math.sin(ang)))
        p1 = (int(c[0] + r1 * math.cos(ang)), int(c[1] + r1 * math.sin(ang)))
        cv2.line(img, p0, p1, col, th, cv2.LINE_AA)
    f = img.astype(np.float32) / 255.0
    al = f[..., 3]
    return f[..., :3] * al[..., None], al


def fx_bulb(a):
    from track import find_snap
    at = times(a.at)
    hits = at or [find_snap(a.clip, a.start, a.end)]
    lay = bulb_layer(int(a.size * 1.4), hex_rgb(a.color))
    cx, cy = a.x * OUT_W, a.y * OUT_H

    def frames():
        for i, f in enumerate(clip_frames(a)):
            t = i / OUT_FPS
            live = [h for h in hits if t >= h]
            if not live or (a.until and t > a.until):
                yield f
                continue
            u = t - max(live)
            s = ease_out_back(u / 0.25, 2.4) * (1 + 0.04 * math.sin(u * 9))
            glow = 0.8 + 0.2 * math.sin(u * 6)
            yield draw(f, place(lay, cx, cy, max(s, 0.01), glow), shadow=0.2)

    write_video(frames(), a.out, audio=clip_audio(a))


def fx_clone(a):
    need(a, "b")
    from common import person_mask
    plate = still(a.empty) if a.empty else None
    B = iter_clip(a.b, a.b_start, None)
    x0 = int(a.split * OUT_W)
    ramp = np.clip((np.arange(OUT_W) - (x0 - 40)) / 80.0, 0, 1).astype(np.float32)
    if a.side == "left":
        ramp = 1 - ramp
    seam = np.tile(ramp, (OUT_H, 1))

    def frames():
        for f in clip_frames(a):
            try:
                g = next(B)
            except StopIteration:
                yield f
                continue
            if plate is not None:      # the clone can even overlap you: cut out by the plate
                m = person_mask(g, plate, a.thresh) * np.maximum(seam, 0.0)
                m = np.maximum(m, seam * (person_mask(g, plate, a.thresh) > 0.5))
            else:
                m = seam
            yield (g * m[..., None] + f * (1 - m[..., None])).astype(np.uint8)

    write_video(frames(), a.out, audio=clip_audio(a))


def fx_ramp(a):
    need(a, "at")
    t0 = a.at - a.len / 2         # ramp window in clip seconds
    peak = a.peak / 100.0
    # source time covered by the window: integral of speed (1 -> peak -> 1, cosine)
    n_out = int(a.len * OUT_FPS / ((1 + peak) / 2))
    before = list(iter_clip(a.clip, a.start, a.start + t0)) if t0 > 0 else []
    src, sfps = native_frames(a.clip, a.start + t0, a.start + t0 + a.len * 2)
    out_ramp, s = [], 0.0
    for i in range(n_out):
        u = i / max(1, n_out - 1)
        sp = 1 + (peak - 1) * (0.5 - 0.5 * math.cos(2 * math.pi * u))
        f = sample(src, sfps, s)
        z = 1 + (a.push - 1) * ease_in_out(u * 1.6)
        out_ramp.append(zoom(f, z, a.x, a.y))
        s += sp / OUT_FPS
    covered = s
    after = iter_clip(a.clip, a.start + t0 + covered, a.end)
    z_end = a.push

    def frames():
        yield from before
        yield from out_ramp
        for k, f in enumerate(after):   # punch-in eases back out over 0.5 s
            z = 1 + (z_end - 1) * (1 - ease_in_out(k / (0.5 * OUT_FPS)))
            yield zoom(f, z, a.x, a.y)

    ramp_dur = n_out / OUT_FPS
    audio = [(a.clip, a.start, 0.0, max(t0, 0)),
             (a.clip, a.start + t0, t0, ramp_dur, covered / ramp_dur),
             (a.clip, a.start + t0 + covered, t0 + ramp_dur, None)]
    write_video(frames(), a.out, audio=audio)


def smoke_layer(u, cx, cy, seed=3):
    """Soft puff of smoke expanding and fading, u in 0..1."""
    rng = np.random.default_rng(seed)
    a = np.zeros((OUT_H // 4, OUT_W // 4), np.float32)
    n = 26
    for k in range(n):
        ang = rng.uniform(0, 2 * math.pi)
        dist = rng.uniform(0, 1) ** 0.6 * 520 * ease_out_cubic(u * 1.3)
        r = (90 + rng.uniform(0, 160)) * (0.35 + ease_out_cubic(u))
        x, y = cx + dist * math.cos(ang), cy + dist * math.sin(ang) * 0.85 - 120 * u
        cv2.circle(a, (int(x / 4), int(y / 4)), max(1, int(r / 4)), rng.uniform(0.5, 1.0), -1, cv2.LINE_AA)
    a = cv2.GaussianBlur(a, (0, 0), 9)
    a = cv2.resize(a, (OUT_W, OUT_H)) * (1 - ease_in_out((u - 0.45) / 0.55))
    a = np.clip(a * 1.6, 0, 1)
    col = np.ones((OUT_H, OUT_W, 3), np.float32) * np.array([0.93, 0.93, 0.95], np.float32)
    return col * a[..., None], a


def fx_snapchange(a):
    need(a, "next")
    from track import find_snap
    snap = times(a.at)[0] if a.at else find_snap(a.clip, a.start, a.end)
    a.cut = snap + 0.05
    cx, cy = a.x * OUT_W, a.y * OUT_H
    dur = 0.75

    def frames():

        for i, f in enumerate(iter_clip(a.clip, a.start, a.start + a.cut)):
            t = i / OUT_FPS

            yield f if t < snap else draw(f, smoke_layer((t - snap) / dur, cx, cy), shadow=0)
        for i, f in enumerate(iter_clip(a.next, a.next_start, a.next_end)):
            t = a.cut + i / OUT_FPS
            u = (t - snap) / dur
            yield draw(f, smoke_layer(u, cx, cy), shadow=0) if u < 1 else f

    write_video(frames(), a.out, audio=first_audio(a))


def sparkle_layer(xs, seed, strength):
    """Glitter along a moving edge: xs = list of (x, y) points."""
    rng = np.random.default_rng(seed)
    a = np.zeros((OUT_H, OUT_W), np.float32)
    for x, y in xs:
        for _ in range(3):
            px, py = int(x + rng.normal(0, 30)), int(y + rng.normal(0, 30))
            r = int(rng.uniform(3, 9))
            cv2.line(a, (px - r * 2, py), (px + r * 2, py), 1.0, 2, cv2.LINE_AA)
            cv2.line(a, (px, py - r * 2), (px, py + r * 2), 1.0, 2, cv2.LINE_AA)
            cv2.circle(a, (px, py), r // 2 + 1, 1.0, -1, cv2.LINE_AA)
    a = np.clip(cv2.GaussianBlur(a, (0, 0), 1.2) * 1.5, 0, 1) * strength
    col = np.ones((OUT_H, OUT_W, 3), np.float32) * np.array([0.85, 0.92, 1.0], np.float32)
    return col * a[..., None], a


def fx_bodywipe(a):
    need(a, "next")
    from track import Person
    plate = still(a.empty) if a.empty else None
    seg = Person(plate, a.thresh)
    if a.at:
        cut = times(a.at)[0]
    else:   # look for the moment you cover the lens / leave the frame
        cut, seen, i = None, False, 0
        for i, f in enumerate(clip_frames(a)):
            if i % 2:
                continue
            cover = float(seg(f).mean())
            seen = seen or cover > 0.08
            if a.mode == "cover" and cover > a.cover:
                cut = i / OUT_FPS
                break
            if a.mode == "duck" and seen and cover < 0.015:
                cut = i / OUT_FPS
                break
        if cut is None:
            sys.exit("Could not find the moment you " + ("filled the lens" if a.mode == "cover" else "ducked out")
                     + ". Give the second yourself with --at.")
        print(f"Cutting at {cut:.2f}s.")
    a.cut = cut

    def frames():
        for f in iter_clip(a.clip, a.start, a.start + cut):
            yield f
        for i, f in enumerate(iter_clip(a.next, a.next_start, a.next_end)):
            u = i / OUT_FPS / 0.35
            if u < 1 and a.glitter:
                y = OUT_H * (1 - ease_out_cubic(u)) if a.mode == "duck" else None
                pts = [(x, y if y is not None else OUT_H * RNG.uniform(0.1, 0.9))
                       for x in np.linspace(0, OUT_W, 40)] if a.mode == "duck" else \
                      [(OUT_W * ease_out_cubic(u) + RNG.normal(0, 20), yy) for yy in np.linspace(0, OUT_H, 50)]
                f = draw(f, sparkle_layer(pts, i, 1 - u), shadow=0)
            yield f

    write_video(frames(), a.out, audio=first_audio(a))


def stamp_layer(text, fnt, color, angle):
    lay = text_layer(text, fnt, fill=color)
    col, al = lay
    h, w = al.shape
    pad = int(h * 0.18)
    H, W = h + 2 * pad, w + 2 * pad
    box = np.zeros((H, W), np.uint8)
    th = max(6, h // 12)
    cv2.rectangle(box, (th, th), (W - th, H - th), 255, th, cv2.LINE_AA)
    a = box.astype(np.float32) / 255.0
    a[pad:pad + h, pad:pad + w] = np.maximum(a[pad:pad + h, pad:pad + w], al)
    grit = (RNG.random((H, W)) > 0.12).astype(np.float32)          # worn ink
    grit = cv2.GaussianBlur(grit, (3, 3), 0)
    a *= grit * 0.95
    c = np.zeros((H, W, 3), np.float32)
    c[:] = np.array(color[::-1], np.float32) / 255.0
    return rotated((c * a[..., None], a), angle)


def fx_stamp(a):
    words = a.text.split("|")
    ats = times(a.at) or [0.0]
    if len(ats) < len(words):
        ats += [ats[-1] + 1.2 * (k + 1) for k in range(len(words) - len(ats))]
    lays = [stamp_layer(w, font(a, "serif"), hex_rgb(a.color), a.angle + RNG.uniform(-3, 3)) for w in words]
    cx, cy = a.x * OUT_W, a.y * OUT_H

    def frames():
        for i, f in enumerate(clip_frames(a)):
            t = i / OUT_FPS
            k = max([j for j, x in enumerate(ats) if x <= t and j < len(words)], default=-1)
            if k < 0 or (a.until and t > a.until):
                yield f
                continue
            u = (t - ats[k]) * OUT_FPS
            s = 1.0 + 0.8 * max(0.0, 1 - u / 4)            # slams down in 4 frames
            out = draw(f, place(lays[k], cx, cy, s, 0.92 if u >= 4 else 0.6), shadow=0.25)
            yield shake(out, 9 if 4 <= u < 7 else 0)

    write_video(frames(), a.out, audio=clip_audio(a))


def fx_pullback(a):
    def frames():
        for i, f in enumerate(clip_frames(a)):
            u = i / OUT_FPS / a.len
            yield zoom(f, 1 + (a.from_ - 1) * (1 - ease_in_out(u)), a.x, a.y)

    write_video(frames(), a.out, audio=clip_audio(a))


def fx_split(a):
    need(a, "next")
    labels = (a.labels or "|").split("|") + [""]
    top, bot = clip_frames(a), iter_clip(a.next, a.next_start, a.next_end)
    lays = [text_layer(l, font(a, "serif", 0.5), fill=(255, 255, 255), box=hex_rgb(a.color), pad=(0.3, 0.1))
            if l else None for l in labels[:2]]
    half = OUT_H // 2

    def crop(f):          # keep the upper middle, where your face is
        y = int(OUT_H * 0.16)
        return f[y:y + half]

    def frames():
        lt = lb = None
        while True:
            ft, fb = next(top, None), next(bot, None)
            if ft is None and fb is None:
                return
            lt = ft if ft is not None else lt
            lb = fb if fb is not None else lb
            f = np.vstack([crop(lt if lt is not None else lb), crop(lb if lb is not None else lt)])
            cv2.line(f, (0, half), (OUT_W, half), (255, 255, 255), 6)
            pl = [place(l, 50 + l[1].shape[1] / 2, y) for l, y in
                  zip(lays, (OUT_H * 0.06, OUT_H * 0.56)) if l is not None]
            yield draw(f, merge(*pl)) if pl else f

    write_video(frames(), a.out, audio=clip_audio(a))


def fx_freeze(a):
    need(a, "at")
    lay = text_layer(a.text, font(a), fill=hex_rgb(a.color)) if a.text else None
    upto = list(iter_clip(a.clip, a.start, a.start + a.at + 1 / OUT_FPS))
    still_f = upto[-1]
    n = int(a.hold * OUT_FPS)
    yy, xx = np.mgrid[0:OUT_H, 0:OUT_W]
    spot = np.exp(-(((xx - a.x * OUT_W) / (OUT_W * 0.42)) ** 2 + ((yy - a.y * OUT_H) / (OUT_H * 0.3)) ** 2))
    warm = np.array([0.80, 0.93, 1.10], np.float32)

    def look(f, k):
        if not a.spotlight:
            return f
        g = f.astype(np.float32) * (0.45 + 0.75 * spot[..., None] * k + (1 - k) * 0.55)
        return np.clip(g * (1 + (warm - 1) * k), 0, 255).astype(np.uint8)

    def frames():
        yield from upto[:-1]
        for i in range(n):
            u = i / max(1, n - 1)
            f = look(still_f, ease_out_cubic(u * 3))
            if lay is not None:
                f = draw(f, place(lay, OUT_W / 2, a.text_y * OUT_H, ease_out_back(i / 7)))
            yield f
        for i, f in enumerate(iter_clip(a.clip, a.start + a.at, a.end)):
            k = 1 - clamp01(i / 6) if a.spotlight else 0
            yield look(f, k) if k > 0 else f

    audio = [(a.clip, a.start, 0.0, a.at), (a.clip, a.start + a.at, a.at + a.hold, None)]
    write_video(frames(), a.out, audio=audio)


def radial_blur(f, cx, cy, amount):
    if amount < 0.01:
        return f
    acc = f.astype(np.float32)
    steps = 6
    for k in range(1, steps):
        acc += zoom(f, 1 + amount * k / steps, cx / OUT_W, cy / OUT_H)
    return (acc / steps).astype(np.uint8)


def fx_zoomthrough(a):
    need(a, "next", "at")
    a.cut = a.at
    cx, cy = a.x * OUT_W, a.y * OUT_H
    n_in = int(0.25 * OUT_FPS)

    def frames():
        A = list(iter_clip(a.clip, a.start, a.start + a.at))
        lead = A[:-n_in] if len(A) > n_in else []
        yield from lead
        for i, f in enumerate(A[len(lead):]):
            u = (i + 1) / n_in
            yield radial_blur(zoom(f, 1 + 3 * u ** 2, a.x, a.y), cx, cy, 0.25 * u)
        for i, f in enumerate(iter_clip(a.next, a.next_start, a.next_end)):
            u = i / n_in
            if u < 1:
                f = radial_blur(zoom(f, 1 + 1.5 * (1 - ease_out_cubic(u))), OUT_W / 2, OUT_H / 2, 0.2 * (1 - u))
            yield f

    write_video(frames(), a.out, audio=first_audio(a))


def fx_whip(a):
    need(a, "next", "at")
    a.cut = a.at
    n = int(0.12 * OUT_FPS)

    def mblur(f, dx, length):
        M = np.float32([[1, 0, dx], [0, 1, 0]])
        f = cv2.warpAffine(f, M, (OUT_W, OUT_H), borderMode=cv2.BORDER_WRAP)
        k = np.full((1, max(1, int(length))), 1.0 / max(1, int(length)), np.float32)
        return cv2.filter2D(f, -1, k)

    def frames():
        A = list(iter_clip(a.clip, a.start, a.start + a.at))
        yield from A[:-n]
        for i, f in enumerate(A[-n:]):
            u = (i + 1) / n
            yield mblur(f, -OUT_W * 0.5 * u ** 2, 160 * u)
        for i, f in enumerate(iter_clip(a.next, a.next_start, a.next_end)):
            u = i / n
            yield mblur(f, OUT_W * 0.5 * (1 - u) ** 2, 160 * (1 - u)) if u < 1 else f

    write_video(frames(), a.out, audio=first_audio(a))


FX = {k[3:]: v for k, v in globals().items() if k.startswith("fx_")}


def main():
    p = argparse.ArgumentParser(description="Video effects for talking-head Reels",
                                formatter_class=argparse.RawDescriptionHelpFormatter,
                                epilog=__doc__.split("USAGE", 1)[1])
    p.add_argument("fx", choices=sorted(FX))
    p.add_argument("--clip", required=True, help="your main clip")
    p.add_argument("--out", default=None)
    p.add_argument("--start", type=float, default=0.0)
    p.add_argument("--end", type=float, default=None)
    p.add_argument("--next", default=None, help="the clip to cut to (shatter, snapchange, bodywipe, zoomthrough, whip, split)")
    p.add_argument("--next-start", type=float, default=0.0)
    p.add_argument("--next-end", type=float, default=None)
    p.add_argument("--at", default=None, help="second(s) it happens; commas for several")
    p.add_argument("--until", type=float, default=None, help="second it leaves (flyword: second it crumbles)")
    p.add_argument("--text", default="", help='words, "|" = new line (stamp: "|" = next stamp)')
    p.add_argument("--words", default="", help='palm: words for each palm, "|" between them')
    p.add_argument("--size", type=int, default=None, help="font px (default depends on the effect)")
    p.add_argument("--color", default="FFFFFF")
    p.add_argument("--font", default=None)
    p.add_argument("--x", type=float, default=0.5, help="0 left, 1 right")
    p.add_argument("--y", type=float, default=0.35, help="0 top, 1 bottom")
    p.add_argument("--empty", default=None, help="empty plate from the same tripod spot (sharper cut-out)")
    p.add_argument("--thresh", type=int, default=28)
    # effect-specific
    p.add_argument("--slow", type=float, default=6, help="coldopen: speed on the hit, %% of real time")
    p.add_argument("--lead", type=float, default=0.35, help="coldopen: real-time seconds before the hit")
    p.add_argument("--len", type=float, default=1.5, help="coldopen: length; ramp: seconds of the lean-in; pullback: seconds")
    p.add_argument("--push", type=float, default=1.15, help="coldopen/ramp: punch-in amount")
    p.add_argument("--keep-audio", action="store_true", help="coldopen: keep the real sound")
    p.add_argument("--scale", type=float, default=1.35, help="palm: word size relative to your palm")
    p.add_argument("--screen", default=None, help="screencard: your screen recording")
    p.add_argument("--side", choices=["right", "left"], default="right")
    p.add_argument("--width", type=float, default=0.34, help="screencard: card width, fraction of the frame")
    p.add_argument("--b", default=None, help="clone: take B (the clone)")
    p.add_argument("--b-start", type=float, default=0.0)
    p.add_argument("--split", type=float, default=0.5, help="clone: where the seam is, 0..1")
    p.add_argument("--peak", type=float, default=300, help="ramp: top speed %%")
    p.add_argument("--mode", choices=["cover", "duck"], default="cover", help="bodywipe")
    p.add_argument("--cover", type=float, default=0.8, help="bodywipe: how much of the frame you fill before the cut")
    p.add_argument("--no-glitter", dest="glitter", action="store_false")
    p.add_argument("--angle", type=float, default=-10, help="stamp: tilt")
    p.add_argument("--from", dest="from_", type=float, default=2.6, help="pullback: starting zoom")
    p.add_argument("--labels", default=None, help='split: "TOP LABEL|BOTTOM LABEL"')
    p.add_argument("--hold", type=float, default=0.6, help="freeze: seconds")
    p.add_argument("--text-y", type=float, default=0.78, help="freeze: text height")
    p.add_argument("--spotlight", action="store_true", help="freeze: warm spotlight")
    a = p.parse_args()

    for path in (a.clip, a.next, a.screen, a.b, a.empty):
        if path and not os.path.exists(path):
            sys.exit(f"File not found: {path}")
    if a.end is not None and a.end <= a.start:
        sys.exit("--end must be after --start")
    if a.fx == "palm" and not a.words:
        sys.exit('palm needs --words, like --words "post.|close."')
    if a.fx in ("fingerpop", "flyword", "stamp") and not a.text:
        sys.exit(f"{a.fx} needs --text")
    if a.fx in ("shatter", "ramp", "freeze", "zoomthrough", "whip") and a.at is not None:
        a.at = times(a.at)[0]
    a.size = a.size or {"flyword": 280, "stamp": 170, "freeze": 130, "split": 150, "bulb": 150}.get(a.fx, 150)
    a.out = a.out or f"fx_{a.fx}.mp4"
    FX[a.fx](a)


if __name__ == "__main__":
    main()
