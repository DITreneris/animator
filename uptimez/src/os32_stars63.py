"""One Star V33j (Tomas 23 Dec, "Penkios žvaigždės lipdukais", A): Pam fixes the rating. Top-down insert after she
turns her phone face down: the case's back shows one gold star and four empty outlines (the 1/5); she presses three
star stickers from a sheet (tap, tap, tap, a note each), the sheet is empty, she draws the fifth star with the pen
from 5.2, wobbly. Then Sofía: "Still one star." Opt-in: os32_anim.s6 calls frames(). python3 os32_stars63.py work"""
import math, os, sys
import cairo
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(HERE, "..", "customer-success", "gemini32", "inserts63")
W, H = 1080, 1920
INK, GOLD, CASE, WOOD = (0.16, 0.11, 0.09), (1.0, 0.78, 0.10), (0.26, 0.20, 0.36), (0.72, 0.58, 0.42)
SLOTS = [(300, 820 + i * 0) for i in range(5)]
CX, CY0, DY = 480, 640, 170            # the stars run down the case's back
SLOTS = [(CX, CY0 + i * DY) for i in range(5)]
R = 70
INK2 = (0.55, 0.90, 1.0)


def star_path(c, x, y, r, wob=0.0, seed=0):
    import random
    rnd = random.Random(seed)
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5
        rr = (r if i % 2 == 0 else r * 0.45) * (1 + wob * (rnd.random() - 0.5))
        pt = (x + math.cos(a) * rr, y + math.sin(a) * rr)
        (c.move_to if i == 0 else c.line_to)(*pt)
    c.close_path()


def base(c, stuck=1, sheet_left=3, pop=1.0):
    c.set_source_rgb(*WOOD); c.paint()
    c.set_source_rgba(0.55, 0.42, 0.30, 0.5); c.set_line_width(4)
    for y in range(40, H, 150):
        c.move_to(0, y); c.curve_to(300, y + 20, 700, y - 20, W, y + 10); c.stroke()
    # the phone case, back up
    x0, y0, w, h = 230, 420, 500, 980
    r = 60
    c.new_path(); c.arc(x0 + r, y0 + r, r, math.pi, 1.5 * math.pi); c.arc(x0 + w - r, y0 + r, r, 1.5 * math.pi, 0)
    c.arc(x0 + w - r, y0 + h - r, r, 0, 0.5 * math.pi); c.arc(x0 + r, y0 + h - r, r, 0.5 * math.pi, math.pi); c.close_path()
    c.set_source_rgb(*CASE); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
    c.rectangle(x0 + 30, y0 + 30, 90, 90); c.set_source_rgb(0.15, 0.12, 0.2); c.fill()       # the camera bump
    c.arc(x0 + 75, y0 + 75, 28, 0, 2 * math.pi); c.set_source_rgb(0.05, 0.05, 0.08); c.fill()
    import brand                                                   # V33m (cold test: whose rating?): the case is
    brand.lockup(c, x0 + 150, y0 + 38, 64, ink=(0.97, 0.96, 0.92))     # UptimeZ's, so the stars are the firm's 1/5
    for i, (x, y) in enumerate(SLOTS):
        if i < stuck:
            sticker(c, x, y, pop if i == stuck - 1 and i > 0 else 1.0)
        else:
            c.save(); star_path(c, x, y, R); c.set_dash([14, 10]); c.set_source_rgba(0.85, 0.82, 0.9, 0.9); c.set_line_width(5); c.stroke(); c.restore()
    # the sticker sheet, right
    sx, sy = 770, 1180
    c.rectangle(sx, sy, 260, 420); c.set_source_rgb(0.97, 0.96, 0.92); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    for j in range(3):
        if j < sheet_left:
            sticker(c, sx + 130, sy + 90 + j * 125, 0.75)
        else:
            c.save(); star_path(c, sx + 130, sy + 90 + j * 125, R * 0.75); c.set_source_rgba(0.6, 0.6, 0.6, 0.7); c.set_line_width(3); c.stroke(); c.restore()


def sticker(c, x, y, k):
    star_path(c, x, y, R * k); c.set_source_rgb(*GOLD); c.fill_preserve()
    c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    star_path(c, x - 8 * k, y - 8 * k, R * k * 0.35); c.set_source_rgba(1, 1, 1, 0.55); c.fill()


def _img(s):
    s.flush()
    a = np.ndarray((H, s.get_stride() // 4, 4), np.uint8, s.get_data())[:, :W]
    return Image.fromarray(np.dstack([a[..., 2], a[..., 1], a[..., 0]]).copy(), "RGB")


def drawn_star(c, x, y, u):
    """the fifth star drawn with the pen: u (0..1) of the stroke, wobbly; returns the pen tip"""
    pts = []
    import random
    rnd = random.Random(7)
    for i in range(11):
        a = -math.pi / 2 + i * 4 * math.pi / 5                          # a five-point star in one stroke
        rr = R * (1 + 0.18 * (rnd.random() - 0.5))
        pts.append((x + math.cos(a) * rr + rnd.uniform(-6, 6), y + math.sin(a) * rr + rnd.uniform(-6, 6)))
    seg = (len(pts) - 1) * max(0.0, min(1.0, u))
    n = int(seg); f = seg - n
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    tip = pts[n]
    if n < len(pts) - 1:
        p, q = pts[n], pts[n + 1]
        tip = (p[0] + (q[0] - p[0]) * f, p[1] + (q[1] - p[1]) * f)
    for col, lw in ((INK, 19), (INK2, 13)):                       # V33j polish: light cyan ink with a dark rim
        c.move_to(*pts[0])
        for p in pts[1:n + 1]:
            c.line_to(*p)
        c.line_to(*tip)
        c.set_source_rgb(*col); c.set_line_width(lw); c.stroke()
    return tip


if __name__ == "__main__" and sys.argv[1:2] == ["work"]:
    os.makedirs(D, exist_ok=True)
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    base(c, stuck=1, sheet_left=3)
    x, y = SLOTS[1]
    c.arc(x + 130, y + 120, 110, 0, 2 * math.pi); c.set_source_rgb(0.96, 0.80, 0.67); c.fill_preserve()   # a placeholder hand
    c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    c.move_to(x + 40, y + 20); c.line_to(x + 140, y + 100); c.set_line_width(40); c.set_source_rgb(0.96, 0.80, 0.67); c.stroke()
    c.move_to(x + 180, y + 190); c.line_to(1080, y + 40); c.line_to(1080, y + 330); c.line_to(x + 230, y + 260); c.close_path(); c.set_source_rgb(0.43, 0.30, 0.59); c.fill()
    _img(s).save(os.path.join(D, "S63_work.png")); print("work")


# ---- the insert (V33j) ----
STK = (468, 981)                        # the sticker under her finger in S63_cut (measured; Gemini pressed slot 2)
PRESS = ((4, 1), (12, 2), (20, 3))      # (frame the finger lands, slot)
DRAW0, DRAW1 = 30, 50                   # the pen draws the fifth star (slower than the stickers)
PEN_IN, LIFT, OUT = 4, 2, 6             # the pen hand slides in, lifts, leaves
N = DRAW1 + LIFT + OUT + 15             # then the five stars alone 0.5 s: 73 frames, 2.43 s
_C = {}


def _cuts():
    if not _C:
        import os32_write52 as WR
        a = np.asarray(Image.open(os.path.join(D, "S63_cut.png")).convert("RGBA")).copy()
        _C["full"] = Image.fromarray(a, "RGBA")
        g = a[..., :3].astype(int)
        gold = (g[..., 0] > 200) & (g[..., 1] > 150) & (g[..., 2] < 120) | (np.abs(g - [255, 236, 180]).sum(2) < 90)
        yy, xx = np.mgrid[0:H, 0:W]
        skin = (g[..., 0] > 200) & (g[..., 1] > 160) & (g[..., 2] > 120) & (g[..., 2] < 215) & (g[..., 0] - g[..., 2] > 35)
        nail = (g.min(2) > 215)
        sc = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); cc = cairo.Context(sc)
        star_path(cc, STK[0], STK[1], R * 1.15); cc.set_source_rgb(1, 1, 1); cc.fill()
        inside = np.ndarray((H, sc.get_stride() // 4, 4), np.uint8, sc.get_data())[:, :W, 0] > 128
        b = a.copy(); b[(gold & (xx < STK[0] + 80)) | (inside & ~skin & ~nail & (xx < STK[0] + 30)), 3] = 0   # the bare hand, its last sticker used
        _C["bare"] = Image.open(os.path.join(D, "S63_bare_cut.png")).convert("RGBA")   # Gemini 2: the same hand, no sticker
        _C["pen"] = WR._CUT[0] if WR._CUT else None
        if _C["pen"] is None:
            WR.frames.__globals__  # make the pen cut as 5.2 does
            c = Image.open(os.path.join(WR.D, "W52_cut.png")).convert("RGBA"); p = np.asarray(c).copy()
            p[(xx < WR.TIP[0] + 40) & (yy < WR.TIP[1] - 60), 3] = 0; p[(xx < WR.TIP[0] - 14), 3] = 0
            _C["pen"] = Image.fromarray(p, "RGBA")
        from scipy import ndimage
        p = np.asarray(_C["pen"]).copy(); q = p[..., :3].astype(int)
        edge = ndimage.binary_dilation(p[..., 3] < 128, iterations=6)
        p[edge & (q[..., 2] > 200) & (q.min(2) > 190), 3] = 0                   # the paper halo round the pen hand
        _C["pen"] = Image.fromarray(p, "RGBA")
    return _C


def drawn_start():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 8, 8); c = cairo.Context(s)
    return drawn_star(c, SLOTS[4][0], SLOTS[4][1], 0.0)


def _ease(u):
    u = max(0.0, min(1.0, u)); return u * u * (3 - 2 * u)


def still(i):
    """frame i of the insert: (image, label)"""
    import os32_write52 as WR
    cu = _cuts()
    stuck = 1 + sum(1 for f, _ in PRESS if i >= f + 1)
    since = min([i - f for f, _ in PRESS if i >= f + 1] or [9])
    pop = {1: 1.15, 2: 1.08}.get(since, 1.0)                         # the new sticker pops as it sticks
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    base(c, stuck=min(stuck, 4), sheet_left=3 - (stuck - 1), pop=pop)
    if i >= DRAW0:
        tip = drawn_star(c, *SLOTS[4], (i - DRAW0) / float(DRAW1 - DRAW0))
    else:
        tip = None
    im = _img(s).convert("RGBA")
    # where the sticker hand is
    hand, pos, lab = None, None, ""
    if i < DRAW0 - PEN_IN:
        keys = [(-2, (1150, SLOTS[1][1] - 40))]
        for f, k in PRESS:
            keys += [(f - 3, (SLOTS[k][0] + 20, SLOTS[k][1] - 26)), (f, SLOTS[k]), (f + 2, SLOTS[k]), (f + 4, (SLOTS[k][0] + 30, SLOTS[k][1] - 30))]
        keys += [(DRAW0 - PEN_IN, (1250, SLOTS[3][1]))]
        for (f0, p0), (f1, p1) in zip(keys, keys[1:]):
            if f0 <= i <= f1:
                u = _ease((i - f0) / float(max(1, f1 - f0)))
                pos = (p0[0] + (p1[0] - p0[0]) * u, p0[1] + (p1[1] - p0[1]) * u); break
        last_used = i >= PRESS[-1][0] + 1
        hand = cu["bare" if last_used else "full"]
        if pos is None:
            pos = keys[0][1]
        press = 5 if any(i == f + 1 for f, _ in PRESS) else 0           # a press, then the finger comes off
        im.alpha_composite(hand, (int(round(pos[0] - STK[0])), int(round(pos[1] - STK[1] + press))))
        lab = "stick %d" % (stuck - 1)
    elif i <= DRAW1 + LIFT + OUT:
        x0, y0 = drawn_start()
        if i < DRAW0:                                                    # slides in from the top right
            u = _ease((i - (DRAW0 - PEN_IN) + 1) / float(PEN_IN))
            t = (x0 + 320 * (1 - u), y0 - 260 * (1 - u) - 16 * u)
        elif i <= DRAW1:
            t = tip
        else:
            t = (tip[0], tip[1] - 16)
            if i > DRAW1 + LIFT:                                         # leaves to the top right, all the way out
                u = _ease((i - DRAW1 - LIFT) / float(OUT))
                t = (t[0] + 700 * u, t[1] - 900 * u)
        im.alpha_composite(cu["pen"], (int(round(t[0] - WR.TIP[0])), int(round(t[1] - WR.TIP[1]))))
        lab = "draw"
    else:
        lab = "five"
    return im.convert("RGB"), "%.2f 6.3s %s" % (i / 30.0, lab)


def frames():
    fr, lb = [], []
    for i in range(N):
        im, l = still(i); fr.append(im); lb.append(l)
    return fr, lb


if __name__ == "__main__" and sys.argv[1:2] == ["sheet"]:
    fr, lb = frames()
    pick = [3, 4, 5, 6, 12, 13, 21, 25, 27, 29, 34, 42, 50, 54, 58, 72]
    tw, th = 270, 480
    sh = Image.new("RGB", (tw * 8, (th + 24) * 2), "white")
    from PIL import ImageDraw
    d = ImageDraw.Draw(sh)
    for n, k in enumerate(pick):
        x, y = (n % 8) * tw, (n // 8) * (th + 24)
        sh.paste(fr[k].resize((tw, th)), (x, y)); d.text((x + 4, y + th + 4), "%d  %s" % (k, lb[k]), fill="black")
    sh.save("/tmp/let/s63_sheet.png"); print("sheet")
