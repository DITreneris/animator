"""E02 Risen: E01's show dressing on E02's studio frames (title band, wall screen, clock, LIVE, the round rug, the stage floor),
all taken from E01's own key and e01_screen.py. dress(im, tag) works on any 1080x1920 frame with the studio camera of the 29-x keys.
The wall screen, the clock and the band hang in front of the window, so they stay up when the backdrop falls.
tag: "deceased" (E01 left it there) or "risen" (flips on Ruby's word)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); S2 = os.path.join(HERE, "..", "..")
sys.path.insert(0, os.path.join(HERE, "../01-breaking"))
import cv2, cairo, numpy as np
_a = sys.argv; sys.argv = [_a[0], "/tmp/e2/sk"]; sys.path.insert(0, HERE)
import e02_sketches_v2 as E                    # first: its rigs' setup must run before e01_screen's
sys.argv = _a
import e01_screen as SC
L = SC.L; W, H = 1080, 1920
KEY = cv2.imread(os.path.join(S2, "runway/e01_wipe_key_gemini_v1.png")); BAND = 241; SCREEN = (28, 264, 426, 502); CLOCK = (708, 283, 1041, 467)
Z, CX, DY = 1.08, 562, 62                      # a little closer and lower than the keys: E01's figure size, room for the band


def risen(k):
    x0, y0, x1, y1 = SC.BOX; w, h = x1 - x0, y1 - y0; sy = int(h * SC.STRIP_Y); s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h); c = cairo.Context(s)
    hb = (h - sy) * .52; c.set_source_rgb(.86, .62, .12); c.rectangle(0, sy, w, hb); c.fill(); SC._text(c, "RISEN", hb * .8, "Lilita One", 0, 0, w, sy + hb * .82, (1, 1, 1))
    k = k.copy(); k[y0:y1, x0:x1] = L.over(k[y0:y1, x0:x1].copy(), L.bgra(s, w, h)); return k


_d = SC.screen("deceased", KEY); TAGS = {"deceased": _d, "risen": risen(_d)}


def floor(im):
    """the plain carpet becomes E01's: a cream round rug with a gold ring on ruby red; shadows and outlines are kept (a ratio, not a paint)"""
    ref = np.median(im[1500:1800, 300:800].reshape(-1, 3), 0).astype(np.float32); f = im.astype(np.float32)
    k = f[..., 2] / ref[2]; near = np.abs(f - ref * k[..., None]).max(2); m = np.clip(1.5 - near / 16, 0, 1); m[:1262] = 0; m[k < .12] = 0; k = np.where(k > .9, 1 + (k - 1) * .25, k)
    col = np.empty((H, W, 3), np.uint8); col[:] = (38, 15, 173); col[1728:] = (24, 9, 118); e = lambda a, b, c, t=-1: cv2.ellipse(col, (540, 1392), (a, b), 0, 0, 360, c, t, cv2.LINE_AA)
    e(560, 238, (30, 30, 60)); e(556, 234, (110, 170, 215)); e(538, 222, (38, 15, 173)); e(530, 216, (205, 226, 240))
    ring = (cv2.dilate((m > .3).astype(np.uint8), np.ones((5, 5), np.uint8)) > 0) & (m < .9); ring[:1262] = False     # the old red left on the outlines
    f[..., 2] = np.where(ring, np.minimum(f[..., 2], 1.28 * np.maximum(f[..., 0], f[..., 1]) + 6), f[..., 2])
    m = m[..., None]; return np.clip(f * (1 - m) + col * np.minimum(k, 1.12)[..., None] * m, 0, 255).astype(np.uint8)


def dress(im, tag="deceased"):
    im = im[..., :3]; im = im if im.shape[0] == H else cv2.resize(im, (W, H), interpolation=cv2.INTER_CUBIC)
    im = cv2.warpAffine(im, np.float32([[Z, 0, 540 - CX * Z], [0, Z, DY]]), (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); im = floor(im)
    im[:BAND] = KEY[:BAND]
    for (x0, y0, x1, y1), src in ((SCREEN, TAGS[tag]), (CLOCK, KEY)):
        if src is KEY:                         # clock and LIVE: two boxes, the wall between them left out
            for a, b, c, d in ((708, 283, 1041, 418), (790, 420, 958, 467)): im[b:d, a:c] = src[b:d, a:c]
        else: im[y0:y1, x0:x1] = src[y0:y1, x0:x1]
    return im


def broadcast(im, tag):
    """what the office and hall TVs carry: the interview, 16:9, with the LIVE bug and the show's strap (DON · RISEN from script v4)"""
    y0 = 610; pic = im[y0:y0 + 608].copy(); s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, 608); c = cairo.Context(s)
    c.set_source_rgb(.78, .06, .15); c.rectangle(28, 24, 150, 62); c.fill(); SC._text(c, "LIVE", 44, "Inter", 1, 28, 178, 70, (1, 1, 1))
    c.set_source_rgb(*((.78, .10, .16) if tag == "deceased" else (.86, .62, .12))); c.rectangle(300, 500, 330, 84); c.fill(); SC._text(c, tag.upper(), 62, "Lilita One", 0, 300, 630, 564, (1, 1, 1))
    c.set_source_rgb(1, 1, 1); c.rectangle(150, 500, 150, 84); c.fill(); SC._text(c, "DON", 56, "Inter", 1, 150, 300, 562, L.INK); return L.over(pic, L.bgra(s, W, 608))


def set_tv(tag):
    """every TV drawn after this call shows the dressed interview (split_s2_v1 reads the picture's rows 470-1078)"""
    tv = np.zeros((H, W, 3), np.uint8); tv[470:1078] = broadcast(dress(E.calm, tag), tag); cv2.imwrite(E.STILL, tv)


def set_tv_don(line="", src=None):
    """the office TV on Don alone while he pitches: the LIVE bug, his line in the show's caption inside the picture"""
    D = dress(E.calm if src is None else src, "risen"); pic = cv2.resize(D[588:588 + 450, 280:1080], (W, 608), interpolation=cv2.INTER_CUBIC); s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, 608); c = cairo.Context(s)
    c.set_source_rgb(.78, .06, .15); c.rectangle(28, 24, 150, 62); c.fill(); SC._text(c, "LIVE", 44, "Inter", 1, 28, 178, 70, (1, 1, 1))
    if line:
        L.font(c, 60, "Inter", 1); e = c.text_extents(line); x = 540 - e.width / 2; c.set_source_rgb(.98, .96, .92); c.rectangle(x - 26, 486, e.width + 52, 96); c.fill()
        c.set_source_rgb(.68, .06, .15); c.rectangle(x - 40, 486, 14, 96); c.fill(); c.set_source_rgb(*L.INK); c.move_to(x - e.x_bearing, 554); c.show_text(line)
    tv = np.zeros((H, W, 3), np.uint8); tv[470:1078] = L.over(pic, L.bgra(s, W, 608)); cv2.imwrite(E.STILL, tv)


def caption(im, line, y=1330):
    """a live line in E01's caption: ink on cream, Inter bold 44"""
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s); L.font(c, 44, "Inter", 1); e = c.text_extents(line); x = 540 - e.width / 2
    c.set_source_rgb(.98, .96, .92); c.rectangle(x - 22, y - 52, e.width + 44, 74); c.fill(); c.set_source_rgb(.68, .06, .15); c.rectangle(x - 34, y - 52, 12, 74); c.fill()
    c.set_source_rgb(*L.INK); c.move_to(x - e.x_bearing, y); c.show_text(line); return L.over(im.copy(), L.bgra(s, W, H))


if __name__ == "__main__":
    cap = cv2.VideoCapture("/tmp/e2/R2_halo_v1.mp4"); fr = []
    while True:
        ok, f = cap.read()
        if not ok: break
        fr.append(f)
    P = [("E01", KEY), ("E02 dabar", E.calm), ("E02 siulymas", caption(dress(E.calm), "Don, was it a miracle?")), ("kai Ruby pasako Risen", dress(E.calm, "risen")), ("fonas nukrites", dress(fr[min(90, len(fr) - 1)], "risen"))]
    for i, (n, p) in enumerate(P): cv2.imwrite("/tmp/e2/look%d.png" % i, p)
    lab = lambda n, p: np.vstack([cv2.putText(np.full((60, 540, 3), 255, np.uint8), n, (12, 42), 0, 1.1, (0, 0, 0), 2, cv2.LINE_AA), cv2.resize(p[..., :3], (540, 960), interpolation=cv2.INTER_AREA)])
    cv2.imwrite("/home/claude/E02-gagai/E02_E01_nuotaika_v1.png", np.hstack([np.hstack([lab(n, p), np.full((1020, 16, 3), 255, np.uint8)]) for n, p in P]))
