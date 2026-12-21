"""THE BIG BANG (episode 17), P7 segment 2: small life for held shots (21 Dec, Tomas: "proceed" on the polish list:
the roof opening 1.3 and the robot's 9.5 hold first).

Repo practice: every reaction is a take (lesson 525: anticipation, accent, settle, hold >= 0.5 s); holds stay alive
with blinks every 2-6 s and secondary motion (lesson 963); motion_gate M1 wants no still run over 30 frames.
Everything here draws over a finished key (540 px, cairo), with no new face and no redrawn hand:
- blink(): an eyelid over a rig's eye whites (the skin's own colour, the ink line at the lid), 0..1 closed;
- blink_curve(): a blink's shape in time (close 2 frames, hold, open 3), slow for a deadpan;
- puff(): a cartoon smoke cloud drawn as one cloud (all rims first, then the shade, then the light body), as 2.2's steam;
- wisp(): thin strands rising from a point (bb_shot13's wisp, any colour);
- dust(): soot specks settling in a blown room.
"""
import math
import random

import cairo

INK = (0.13, 0.10, 0.10)


def blink_curve(t, t0, close=2 / 30.0, hold=1 / 30.0, opn=3 / 30.0):
    """0 open .. 1 shut for a blink starting at t0"""
    u = t - t0
    if u < 0 or u > close + hold + opn:
        return 0.0
    if u < close:
        return u / close
    if u < close + hold:
        return 1.0
    v = (u - close - hold) / opn
    return 1.0 - v * v * (3 - 2 * v)


def blink(c, box, skin, k, ink=INK, lw=1.6):
    """an eyelid coming down over the eye whites in box (x, y, w, h at 540), k 0..1"""
    if k <= 0.02:
        return
    x, y, w, h = box
    cx, cy = x + w / 2.0, y + h / 2.0
    rx, ry = w / 2.0 + 1.2, h / 2.0 + 1.4
    lid = cy - ry + 2 * ry * k                               # the lid's edge, coming down
    c.save()
    c.translate(cx, cy); c.scale(rx, ry); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
    c.save(); c.clip()
    c.set_source_rgb(*skin); c.rectangle(x - 3, y - 3, w + 6, lid - (y - 3)); c.fill()
    c.restore()
    c.set_source_rgb(*ink); c.set_line_width(lw); c.set_line_cap(cairo.LINE_CAP_ROUND)
    yy = min(lid, cy + ry - 1)
    c.move_to(cx - rx + 0.5, yy); c.curve_to(cx - rx * 0.4, yy + 1.2 * k, cx + rx * 0.4, yy + 1.2 * k, cx + rx - 0.5, yy)
    c.stroke()


def _blob(c, x, y, r):
    c.arc(x, y, max(r, 0.5), 0, 2 * math.pi)


def puff(c, blobs, al=1.0, outl=(0.30, 0.30, 0.32), shade=(0.70, 0.71, 0.74), lite=(0.90, 0.90, 0.92)):
    """one cartoon cloud from blobs [(x, y, r)]: rims first, then the shade, then the light body"""
    if al <= 0.01 or not blobs:
        return
    c.push_group()
    for x, y, r in blobs:
        c.set_source_rgb(*outl); _blob(c, x, y, r + 1.6); c.fill()
    for x, y, r in blobs:
        c.set_source_rgb(*shade); _blob(c, x, y, r); c.fill()
    for x, y, r in blobs:
        c.set_source_rgb(*lite); _blob(c, x - r * 0.12, y - r * 0.18, r * 0.80); c.fill()
    c.pop_group_to_source(); c.paint_with_alpha(al)


def exhale(t, t0, at, toward=(-1.0, -0.6), dur=1.3, n=5, seed=3, dist=34.0, rmax=7.5):
    """the blobs of a smoke exhale from `at` starting t0: a quick push out, dragged to a stop, rising and swelling;
    returns (blobs, alpha)"""
    u = t - t0
    if u < 0 or u > dur:
        return [], 0.0
    rnd = random.Random(seed)
    out = []
    for i in range(n):
        d0 = i * 0.045                                       # the blobs leave one after another
        a = u - d0
        if a < 0:
            continue
        k = 6.0
        s = dist * (1 - math.exp(-k * a))                    # out fast, then drag
        x = at[0] + toward[0] * s + rnd.uniform(-3, 3) + 4 * math.sin(a * 5 + i)
        y = at[1] + toward[1] * s - 14 * a * a + rnd.uniform(-2, 2)
        r = 2.5 + rmax * (1 - math.exp(-3.0 * a)) + rnd.uniform(-0.8, 0.8)
        out.append((x, y, r))
    al = 1.0 if u < dur * 0.55 else max(0.0, 1 - (u - dur * 0.55) / (dur * 0.45))
    return out, al


def wisp(c, at, t, n=3, rise=40.0, lean=20.0, col=(0.62, 0.62, 0.66), al=0.85, lw=2.4, seed=0.0):
    """thin strands rising from at, leaning, fading up"""
    x0, y0 = at
    for k in range(n):
        ph = t * 1.3 + k * 2.1 + seed
        c.move_to(x0, y0)
        for i in range(1, 13):
            u = i / 12.0
            c.line_to(x0 + lean * u + 4.0 * math.sin(ph * 2.2 + u * 5.0) * u, y0 - rise * u)
        g = cairo.LinearGradient(x0, y0, x0, y0 - rise - 6)
        g.add_color_stop_rgba(0, col[0], col[1], col[2], al - 0.15 * k)
        g.add_color_stop_rgba(1, col[0], col[1], col[2], 0.0)
        c.set_source(g); c.set_line_width(max(0.8, lw - 0.5 * k)); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()


def dust(c, t, n=26, box=(0, 0, 540, 960), seed=17, col=(0.16, 0.14, 0.13)):
    """soot specks settling: each falls slowly and sways, wrapping round the box"""
    rnd = random.Random(seed)
    x0, y0, x1, y1 = box
    for i in range(n):
        x = rnd.uniform(x0, x1); y = rnd.uniform(y0, y1)
        v = rnd.uniform(18, 42); r = rnd.uniform(0.9, 2.1); ph = rnd.uniform(0, 6.28)
        yy = y0 + (y - y0 + v * t) % (y1 - y0)
        xx = x + 6 * math.sin(t * 1.7 + ph)
        c.set_source_rgba(col[0], col[1], col[2], 0.75)
        c.arc(xx, yy, r, 0, 2 * math.pi); c.fill()
