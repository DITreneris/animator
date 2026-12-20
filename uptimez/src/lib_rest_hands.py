"""Rest hands from the cast library (uptimez the-blueprint/rough_work/pic_hands/<who>_gemini/library_v1, sheet D cell 1:
"rest at the sides"), cut out once and painted in place of the rig's quiet hand (one hand per wrist).

TRIAL, 19 Dec (E17 6.2, Tomas: "rankas jai dar irgi reikės sutvarkyti kaip ir Don"; "ieškom mūsų geriausių patirčių";
"aš prigeneravau tiek daug Pam rankų su Gemini, kad tikrai turim"). Not a canon row until Tomas says so.

    with lib_rest_hands.use("pam"):   # around the drawing of one person
        pm.pam(...)
"""
import contextlib
import math
import os

import cairo
import numpy as np
from PIL import Image
from scipy import ndimage

LIB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "uptimez", "the-blueprint",
                   "rough_work", "pic_hands")
if not os.path.isdir(LIB):
    LIB = "/home/claude/uptimez/the-blueprint/rough_work/pic_hands"
SRC = {"pam": "pam_gemini/library_v1/pam_library_D_basic.png", "don": "don_gemini/library_v1/don_library_D_basic.png"}
# the hand's box in the sheet (1254 px, cell D1 is the top-left 313 px), screen-left (-1) and screen-right (1)
BOX = {"pam": {-1: (66, 251, 108, 305), 1: (208, 251, 250, 305)},
       "don": {-1: (76, 238, 112, 290), 1: (204, 238, 240, 290)}}
EXCLUDE = {"pam": [((110, 70, 160), 120), ((90, 55, 140), 120), ((60, 40, 100), 90)],          # the purple cuff
           "don": [((40, 55, 95), 110), ((245, 243, 238), 40), ((230, 228, 222), 30)]}       # vest, white sleeve
BG = np.array([206, 211, 224])
SCALE = {"pam": 1.30, "don": 1.30}
SCALE_GEM = {"pam": 1.75, "don": 1.55}   # the paint's hands are bigger than the rig's quiet hand (as Gemini drew them)
TUCK = 0.35
LW_K = 0.085        # the rig's ink line over the hand width w (hands_ps LW 2.0 x s 0.6 at w 19.5)
INK = (0.16, 0.11, 0.09)          # how far the cut-out's wrist runs up under the sleeve, in hand widths       # cut-out width over the rig's hand width w
# 20 Dec (Tomas: "Gemini Pam ir Don"): the hands Gemini painted on 6.2's own frame replace the library cells. The paint
# moved the bodies, so each hand is cut out alone and laid at the rig's wrist as before (box in the band's px; Don's
# right hand is off the paint's edge: his left, mirrored).
GEM = {"pam": {-1: (445, 535, 515, 635, False), 1: (650, 535, 720, 635, False)},
       "don": {-1: (715, 440, 785, 540, False), 1: (715, 440, 785, 540, True)}}
GEM_SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "the-big-bang", "gemini",
                       "hands_6_2_gemini_band.png")
USE_GEM = [True]
_SURF = {}
WHO = [None]
LOG = []


GEM_PX = 1080 / 945.0     # the band's px to the film's device px (the paint is the 6.2 frame, 756 wide, at 1.25)


def _cut_gem(who, arm, tone):
    """the paint's own hand, pixel for pixel (fingers, the ink between them), recoloured flat: skin -> the rig's
    tone, ink -> INK; never vectorized (20 Dec: the vector redraw of the library cells merged the fingers into claws)"""
    x0, y0, x1, y1, mirror = GEM[who][arm]
    a = np.array(Image.open(GEM_SRC).convert("RGB")).astype(int)[y0:y1, x0:x1]
    if mirror:
        a = a[:, ::-1]
    skin = (a[:, :, 0] > 180) & (a[:, :, 0] - a[:, :, 2] > 35) & (a[:, :, 1] > 140) & (a.sum(2) > 585)
    lab, n = ndimage.label(skin)
    sz = ndimage.sum(skin, lab, range(1, n + 1)) if n else []
    skin = np.isin(lab, 1 + np.where(np.asarray(sz) > 25)[0])
    dark = a.sum(2) < 360
    ink = dark & ndimage.binary_dilation(skin, iterations=4)
    m = ndimage.binary_fill_holes(skin | ink)
    lab, n = ndimage.label(m)
    sz = ndimage.sum(m, lab, range(1, n + 1))
    m = lab == (1 + int(np.argmax(sz)))
    ink &= m
    U = 4
    big = lambda b: np.array(Image.fromarray((b * 255).astype(np.uint8)).resize((b.shape[1] * U, b.shape[0] * U),
                                                                             Image.BILINEAR)) / 255.0
    soft = lambda f: np.array(Image.fromarray(f.astype(np.float32)).resize((f.shape[1] * U, f.shape[0] * U),
                                                                            Image.BICUBIC))
    mA = soft(ndimage.gaussian_filter(m.astype(np.float32), 0.7))
    alpha = np.clip((ndimage.gaussian_filter(mA, 2.0) - 0.5) * 4 + 0.5, 0, 1)        # a smooth edge, not stairs
    dk = np.clip((520 - a.sum(2)) / 300.0, 0, 1) * ndimage.binary_dilation(m, iterations=1)   # how dark, not a cut
    iA = soft(dk)
    inkA = np.clip((ndimage.gaussian_filter(iA, 1.6) - 0.3) * 2.2, 0, 1)
    col = np.zeros(alpha.shape + (3,))
    for i in range(3):
        col[..., i] = tone[i] * (1 - inkA) + INK[i] * inkA
    hh, ww = alpha.shape
    rgba = np.zeros((hh, ww, 4), np.uint8)
    for i in range(3):
        rgba[..., i] = np.clip(col[..., 2 - i] * alpha * 255, 0, 255)
    rgba[..., 3] = np.clip(alpha * 255, 0, 255)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, ww, hh)
    np.ndarray((hh, surf.get_stride() // 4, 4), np.uint8, surf.get_data())[:, :ww] = rgba
    surf.mark_dirty()
    ys, xs = np.where(m)
    top = ys.min()
    wx = 0.5 * (xs[ys <= top + 3].min() + xs[ys <= top + 3].max())
    return surf, wx * U, top * U, None


def _cut(who, arm, tone=(0.96, 0.80, 0.68)):
    key = (who, arm, tuple(round(v, 3) for v in tone))
    if key in _SURF:
        return _SURF[key]
    if USE_GEM[0] and who in GEM:
        _SURF[key] = _cut_gem(who, arm, tone)
        return _SURF[key]
    if USE_GEM[0] and who in GEM:
        x0, y0, x1, y1, mirror = GEM[who][arm]
        a = np.array(Image.open(GEM_SRC).convert("RGB")).astype(int)[y0:y1, x0:x1]
        if mirror:
            a = a[:, ::-1]
    else:
        im = np.array(Image.open(os.path.join(LIB, SRC[who])).convert("RGB")).astype(int)
        x0, y0, x1, y1 = BOX[who][arm]
        a = im[y0:y1, x0:x1]
    skin = (a[:, :, 0] > 180) & (a[:, :, 0] - a[:, :, 2] > 35) & (a[:, :, 1] > 140)    # cream / pink skin
    if USE_GEM[0] and who in GEM:
        skin &= a.sum(2) > 585                       # the paint's floor is skin-coloured but darker
    lab, n = ndimage.label(skin)
    if n:
        sz = ndimage.sum(skin, lab, range(1, n + 1))
        skin = lab == (1 + int(np.argmax(sz)))
    skin = ndimage.binary_closing(skin, iterations=1)
    dark = a.sum(2) < 330                                                        # the ink line
    ring = ndimage.binary_dilation(skin, iterations=3) & ~skin
    m = skin | (ring & dark)
    m = ndimage.binary_fill_holes(m)
    m = ndimage.binary_opening(m, iterations=1)
    lab, n = ndimage.label(m)
    if n:
        sz = ndimage.sum(m, lab, range(1, n + 1))
        m = lab == (1 + int(np.argmax(sz)))
    ys, xs = np.where(m)
    top = ys.min()
    wx = 0.5 * (xs[ys <= top + 2].min() + xs[ys <= top + 2].max())   # the wrist: the middle of the top edge
    width = xs.max() - xs.min() + 1
    U = 6                                   # redrawn flat at 6x: the series' flat skin, one ink line, the finger lines
    import cv2
    src = np.array(Image.fromarray(a.astype(np.uint8)).resize((a.shape[1] * U, a.shape[0] * U), Image.LANCZOS)).astype(int)
    mf = np.array(Image.fromarray((m * 255).astype(np.uint8)).resize((m.shape[1] * U, m.shape[0] * U), Image.BILINEAR))
    shape = ndimage.gaussian_filter(mf / 255.0, U * 0.6) > 0.5
    shape = ndimage.binary_fill_holes(shape)
    sc = SCALE_GEM[who] if (USE_GEM[0] and who in GEM) else SCALE[who]
    lw = LW_K * width * U / sc                 # the rig's line at the size the cut-out is drawn
    inner = ndimage.binary_erosion(shape, iterations=int(lw * 1.6))
    ink = (src.sum(2) < 300) & inner
    ink = ndimage.binary_opening(ink, iterations=int(U * 0.4))
    lab, n = ndimage.label(ink)
    if n:
        sz = ndimage.sum(ink, lab, range(1, n + 1))
        ink = np.isin(lab, 1 + np.where(sz > (U * 2.5) ** 2)[0])
    from skimage.morphology import skeletonize          # the finger lines as lines, one ink width
    sk = skeletonize(ndimage.binary_fill_holes(ndimage.binary_closing(ink, iterations=U)))
    lab, n = ndimage.label(sk, structure=np.ones((3, 3)))
    if n:
        sz = ndimage.sum(sk, lab, range(1, n + 1))
        sk = np.isin(lab, 1 + np.where(sz > U * 3)[0])
    ink = ndimage.distance_transform_edt(~sk) <= lw * 0.42
    ink = ndimage.gaussian_filter(ink.astype(float), U * 0.3) > 0.5
    hh, ww = shape.shape
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, ww, hh)
    c = cairo.Context(surf)
    cs, _ = cv2.findContours(shape.astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    cnt = max(cs, key=cv2.contourArea)[:, 0, :].astype(float)
    k_ = max(3, int(U * 2.2))                              # smooth the outline
    cnt = np.array([cnt[(np.arange(i - k_, i + k_ + 1)) % len(cnt)].mean(0) for i in range(0, len(cnt), 2)])
    c.move_to(*cnt[0])
    for p_ in cnt[1:]:
        c.line_to(*p_)
    c.close_path()
    c.set_source_rgb(*tone[:3]); c.fill_preserve()
    c.set_source_rgb(*INK); c.set_line_width(lw); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
    ia = np.zeros((hh, ww, 4), np.uint8)
    ia[ink] = (int(INK[2] * 255), int(INK[1] * 255), int(INK[0] * 255), 255)
    isurf = cairo.ImageSurface(cairo.FORMAT_ARGB32, ww, hh)
    np.ndarray((hh, isurf.get_stride() // 4, 4), np.uint8, isurf.get_data())[:, :ww] = ia
    isurf.mark_dirty()
    c.set_source_surface(isurf, 0, 0); c.paint()
    surf.flush()
    wx, top, width = wx * U + U / 2, top * U, width * U
    _SURF[key] = (surf, wx, top, width)
    return _SURF[key]


def paint(k, who, hx, hy, w, d, arm, skin=(0.96, 0.80, 0.68)):
    surf, wx, top, width = _cut(who, 1 if arm >= 0 else -1, skin)
    c = k.c
    if width is None:                                  # a paint's hand: its own size, the paint's px -> device px
        dx, dy = c.user_to_device_distance(1, 0)
        s = GEM_PX / (4 * math.hypot(dx, dy))
    else:
        s = SCALE[who] * w / width
    a = math.atan2(d[1], d[0]) - math.pi / 2          # the cut-out hangs down (+y): turn it along the forearm
    c.save()
    c.translate(hx, hy); c.rotate(a); c.translate(0, -TUCK * w); c.scale(s, s); c.translate(-wx, -top)
    c.set_operator(cairo.OPERATOR_DEST_OVER)        # under the sleeve: the cuff covers the cut-out's top edge
    c.set_source_surface(surf, 0, 0); c.get_source().set_filter(cairo.FILTER_GOOD); c.paint()
    c.restore()
    LOG.append((who, arm, c.user_to_device(hx, hy), w))


@contextlib.contextmanager
def use(who, cx=None):
    """inside canon_hands.people(): the rig's quiet hand is replaced by the library cut-out. kit's last argument is the
    elbow's bend, not the side, so the hands are collected and painted when the person is done: the one further left
    on screen gets the screen-left cut-out (thumb toward the body on both)."""
    import kit
    old = kit.HAND[0]
    got = []

    def hand(k, hx, hy, w, skin, seed, d, arm, *a, **kw):
        got.append((k, k.c.get_matrix(), hx, hy, w, d, k.c.user_to_device(hx, hy)[0], skin))
    kit.HAND[0] = hand
    try:
        yield
    finally:
        kit.HAND[0] = old
        xs = sorted(g[6] for g in got)
        for k, m, hx, hy, w, d, dx, skin in got:
            side = -1 if (len(got) > 1 and dx == xs[0]) else (1 if len(got) > 1 else (-1 if (cx is not None and hx < cx) else 1))
            keep = k.c.get_matrix()
            k.c.set_matrix(m)
            paint(k, who, hx, hy, w, d, side, skin)
            k.c.set_matrix(keep)
