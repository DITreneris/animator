"""The bite in Vale's evening (Tomas 27 Dec 15:38: no Ruby, the colours of this film): the Client of Toothgate cut out of the kiosk, the kiosk in Vale's violet, CRACK! in his neon's pink. bite(g): g = -12 ... 12, the crack at 0."""
import os, sys, math, cv2, cairo, numpy as np
import wom_03_props_v1 as K, wom_02_bite as BT
V = K.V; W, H = 1080, 1920; Z = 1.42; TUG = (.55, .75)

_r = {}


def shop(c):
    """whose bagel it is: three viewers took the man who bites for Benny."""
    for x in (120, 400): c.move_to(x, 190); c.line_to(x, 270); c.set_source_rgb(*K.INK); c.set_line_width(8); c.stroke()
    V.rr(c, 36, 264, 448, 208, 22); c.set_source_rgb(.98, .95, .88); c.fill_preserve(); c.set_source_rgb(*K.INK); c.set_line_width(10); c.stroke(); V.rr(c, 52, 280, 416, 176, 14); c.set_source_rgb(.80, .12, .18); c.set_line_width(5); c.stroke(); c.select_font_face("Lilita One")
    for t, z, y in (("BENNY'S", 88, 360), ("BAGELS", 88, 442)): c.set_font_size(z); e = c.text_extents(t); c.move_to(260 - e.width / 2 - e.x_bearing, y); c.set_source_rgb(.80, .12, .18); c.show_text(t)


def night(i):
    ink = cv2.dilate(np.uint8(i.max(2) < 70) * 255, np.ones((3, 3), np.uint8)); n, l, st, _ = cv2.connectedComponentsWithStats(np.uint8(ink == 0), connectivity=4)
    ids = {l[20, 20], l[400, 30], l[1880, 20], l[1880, 1070]}
    if "ref" in _r:                                                                       # a piece of the kiosk shut in between his arm, the bagel and the edge
        q, z = _r["ref"]; same = (z > 0) & (cv2.absdiff(i, q).max(2) < 40); cnt = np.bincount(l[same], minlength=n); ids |= {k for k in range(1, n) if st[k, 4] > 300 and cnt[k] > .6 * st[k, 4]}
    bg = cv2.dilate(np.uint8(np.isin(l, list(ids))), np.ones((3, 3), np.uint8)); _r.setdefault("ref", (i.copy(), bg.copy())); m = np.uint8(bg == 0); n, l, st, _ = cv2.connectedComponentsWithStats(cv2.erode(m, np.ones((13, 13), np.uint8)))
    fig = np.uint8(cv2.dilate(np.uint8(l == 1 + st[1:, 4].argmax()), np.ones((17, 17), np.uint8)) & m) * 255; fig[1500:] = np.where(bg[1500:] == 0, 255, 0); a = cv2.GaussianBlur(fig, (0, 0), 1.)[..., None] / 255.
    hole = cv2.dilate(fig, np.ones((15, 15), np.uint8)); s = cv2.inpaint(cv2.resize(i, (270, 480)), cv2.resize(hole, (270, 480)), 5, cv2.INPAINT_TELEA); back = np.where(hole[..., None] > 0, cv2.resize(s, (W, H), interpolation=cv2.INTER_CUBIC), i).astype(np.uint8)
    t = np.clip(cv2.cvtColor(back, 6).astype(np.float32) / 255 * 3.3, 0, 2.999); q = t.astype(int); f = (t - q)[..., None]; R = np.float32([[30, 16, 24], [92, 40, 62], [150, 70, 104], [170, 128, 176]]); back = cv2.GaussianBlur((R[q] * (1 - f) + R[q + 1] * f).astype(np.float32), (0, 0), 5) * .78
    return K.cv(cv2.warpAffine((back * (1 - a) + i * a).astype(np.uint8), np.float32([[Z, 0, 20], [0, Z, 800 - 640 * Z]]), (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE), shop)


def bite(g):
    if "ref" not in _r: night(BT.crack(1.))
    if g < 0: p = .75 * math.sin(math.pi * (g + 13) / 6.) if g < -7 else .3 + 1.05 * (max(0, g + 7) / 7.) ** 2 + (.1 if g % 2 else -.1); return night(BT.clench(max(0., p)))
    im = night(BT.crack(1 - .55 * math.exp(-g / 1.4) * math.cos(g * 1.3))); sh = 20 * math.exp(-g / 3.) * (-1) ** g; im = cv2.warpAffine(im, np.float32([[1, 0, sh], [0, 1, -sh * .7]]), (W, H), borderMode=cv2.BORDER_REPLICATE)
    if g < 1: return im
    v = 1 - (1 - min(1., g / 4.)) ** 3
    def f(c):
        for d in (-150, -118, -86, -54):
            A = math.radians(d); r = 14 * v; c.move_to(335 + (80 + r) * math.cos(A), 885 + (80 + r) * math.sin(A)); [c.line_to(335 + (138 + r) * math.cos(A + e), 885 + (138 + r) * math.sin(A + e)) for e in (-.1, .1)]; c.close_path(); c.set_source_rgb(1, .86, .3); c.fill_preserve(); c.set_source_rgb(*K.INK); c.set_line_width(7); c.stroke()
        c.translate(560, 1340); c.rotate(-.07); V.glow(c, 0, -70, 420, (1., .36, .58), .5 * v); c.select_font_face("Lilita One"); c.set_font_size(230 * (.6 + .4 * v)); e = c.text_extents("CRACK!"); c.move_to(-e.width / 2 - e.x_bearing, 0); c.text_path("CRACK!"); c.set_line_join(1)
        for w, col in ((36, K.INK), (14, (1., .45, .68))): c.set_source_rgb(*col); c.set_line_width(w); c.stroke_preserve()
        c.set_source_rgb(1, .95, .98); c.fill()
    return K.cv(im, f)
