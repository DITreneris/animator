# E06: one shop door for the whole film (his note, 30 Dec: "durys, klientas").
# The right panel of the shop window is a full-height glass door in a grey metal frame, hinged on its right
# jamb (x 360) and opening into the shop, toward the camera. Closed in every wide shot, opened by the buyer in
# k18, open in k12 and k13 at the angle k12's own drawing had (free edge at x 482). Drawn in code at 1080.
import cv2, numpy as np
D = "/home/claude/e06g/"
X0, X1, YT, YB = 168, 360, 427, 1052          # doorway: mullion to right jamb, window top to the floor line
SILL = (886, 897)                              # the window's bottom bar, which the door replaces
OUT = (28, 34, 40); MET_L = (170, 166, 163); MET_D = (124, 113, 108)   # OUT: the set's own line colour (window frame, 7 px)
LW = 7
THETA_OPEN = np.degrees(np.arccos((X1 - 482) / (X1 - X0)))     # ~129 deg

_C = {}
def _street():
    """What is seen through the doorway: the window's own street, carried down to the floor as pavement."""
    if 'st' not in _C:
        b = cv2.imread(D + "bv/001.png"); wp = cv2.imread(D + "window_plate.png")   # window interior x 0-350, y 425-886
        st = b.copy()
        st[425:886, 0:350] = wp
        pave = wp[-40:-6, X0:X1 - 0].mean((0, 1)) if False else np.median(wp[-30:-8, 170:340].reshape(-1, 3), 0)
        sw = wp[-16:-8, X0 + 4:340].reshape(-1, 3).astype(np.float32)
        top = np.median(sw[sw.sum(1) > np.median(sw.sum(1)) - 30], 0)                      # the sidewalk's colour, joints left out
        lo = np.zeros((YB - 880, X1 - X0, 3), np.float32) + top
        g = np.linspace(0, 1, YB - 880)[:, None, None]; lo = lo * (1 - 0.06 * g)          # the pavement nearer, a shade darker
        jm = np.zeros(lo.shape[:2], np.uint8)
        for xj in (92.5, 161.5, 230.5, 299.5):                                             # the sidewalk's own joints (window plate, y 877), carried on down
            x0 = xj + 0.47 * 3 - X0; cv2.line(jm, (int(round(x0 * 4)), 0), (int(round((x0 + 0.47 * (YB - 880)) * 4)), (YB - 880) * 4), 1, 4, cv2.LINE_AA, 2)
        lo[jm > 0] *= 0.90
        st[880:YB, X0:X1] = lo.astype(np.uint8)
        _C['st'] = st
    return _C['st']

def _glass(img, m, k=0.20):
    o = img.astype(np.float32); t = np.array([250, 245, 235], np.float32)
    o[m] = o[m] * (1 - k) + t * k
    return o.astype(np.uint8)

def _pane(img, quad, s=1.0, front=None, tint=True):
    """Glass door in a metal frame on the quad (hinge-top, free-top, free-bottom, hinge-bottom)."""
    h, w = img.shape[:2]; q = np.array(quad, np.float32)
    full = np.zeros((h, w), np.uint8); cv2.fillConvexPoly(full, q.astype(np.int32), 1)
    o = _glass(img, full.astype(bool)) if tint else img.copy()
    W, H = 200, 630; src = np.float32([[0, 0], [W, 0], [W, H], [0, H]])
    M = cv2.getPerspectiveTransform(src, np.float32([q[1], q[0], q[3], q[2]]))   # x=0 at the free edge
    # the leaf is drawn like the window: one line round it in the set's colour, no metal, no shine
    fr = np.zeros((H, W), np.uint8); cv2.rectangle(fr, (0, 0), (W - 1, H - 1), 255, 12)
    a = cv2.warpPerspective(fr, M, (w, h), flags=cv2.INTER_LINEAR).astype(np.float32) / 255
    # the handle: a short bar near the free edge, filled with the set's grey, outlined
    hb = np.zeros((H, W), np.uint8); cv2.rectangle(hb, (16, 290), (30, 370), 255, -1)
    hf = cv2.warpPerspective(hb, M, (w, h), flags=cv2.INTER_LINEAR).astype(np.float32) / 255
    hk = cv2.dilate((hf > 0.5).astype(np.uint8), np.ones((5, 5), np.uint8)).astype(np.float32)
    hk = cv2.GaussianBlur(hk, (3, 3), 0)
    of = o.astype(np.float32)
    for m, c in ((hk, OUT), (cv2.GaussianBlur(hf, (3, 3), 0) * (hf > 0.5), (120, 118, 116)), (a, OUT)):
        of = of * (1 - m[..., None]) + np.array(c, np.float32) * m[..., None]
    o = of.astype(np.uint8)
    if front is not None: o[front] = img[front]
    return o

def quad(theta):
    th = np.radians(theta); sn = np.sin(th)
    xf = X1 - (X1 - X0) * np.cos(th)
    return [(X1, YT), (xf, YT), (xf, YB + 14 * sn), (X1, YB)]   # 1 Jan: the free edge no longer rises into the green header (it read as a line sticking out above the door)

def doorway(img, open_frac, keep=None):
    """Paint the doorway: the street through it, the sill gone, the floor threshold, the jambs."""
    o = img.copy(); st = _street()
    reg = np.zeros(img.shape[:2], bool); reg[YT:YB, X0 + 1:X1 - 3] = True
    if keep is not None: reg &= ~keep
    o[reg] = st[reg]
    if open_frac < 1.0:                                   # closed or opening: the glass that stays in the frame
        pass
    o[YB - 3:YB + 3, X0:X1] = OUT; o[YB - 9:YB - 3, X0 + 2:X1 - 2] = MET_L if keep is None else o[YB - 9:YB - 3, X0 + 2:X1 - 2]
    o[YT:YB, X0 - 6:X0 + 2] = OUT; o[YT:YB, X1 - 4:X1 + 4] = OUT       # jambs run to the floor
    return o

def closed(img, keep=None):
    """Every wide shot before the buyer: the door shut, flat in the window plane."""
    o = doorway(img, 0.0, keep)
    return _pane(o, quad(0.0), front=keep)

def at(img, theta, keep=None):
    o = doorway(img, 1.0, keep)
    return _pane(o, quad(theta), front=keep)

def theta_k18(t):
    """The buyer pushes the door at 22.80 and it swings open by 23.25 (ease out)."""
    u = np.clip((t - 22.80) / 0.45, 0, 1); u = 1 - (1 - u) ** 2
    return THETA_OPEN * u


# ---- placed in the film ----
def _ref():
    """The empty set at the door: window street up, the wall under the window, as bv/001 draws them."""
    if 'ref' not in _C:
        r = cv2.imread(D + "bv/001.png"); r[425:886, 0:350] = cv2.imread(D + "window_plate.png"); _C['ref'] = r
    return _C['ref']

def _lower(o):
    """The part of the doorway under the old sill: pavement seen through the glass (or the open door)."""
    st = _street(); o[SILL[0] - 6:YB, X0 + 1:X1 - 3] = st[SILL[0] - 6:YB, X0 + 1:X1 - 3]

def _jambs(o):
    o[YT:YB + 3, X0 - 6:X0 + 1] = OUT; o[YT:YB + 3, X1 - 4:X1 + 4] = OUT
    o[YB - 3:YB + 4, X0 - 6:X1 + 4] = OUT                                              # the floor line

def closed(img):
    """Wide shots before the buyer: the right window panel is a shut glass door down to the floor.
    Anyone standing in front of it (pixels unlike the empty wall) stays in front."""
    ref = _ref(); keep = np.zeros(img.shape[:2], bool)
    box = (slice(YT - 12, YB + 8), slice(X0 - 12, X1 + 12))
    keep[box] = np.abs(img[box].astype(int) - ref[box].astype(int)).max(2) > 38
    keep = cv2.morphologyEx(keep.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    keep = cv2.dilate(keep, np.ones((7, 7), np.uint8))
    n, l, st, _ = cv2.connectedComponentsWithStats(keep)
    # people in the shop reach below the window; passers-by outside stay inside the glass (they go behind the frame)
    keep = _solid(np.isin(l, [i for i in range(1, n) if st[i, 1] + st[i, 3] > SILL[0] + 4 and st[i, 4] > 150]))
    o = img.copy(); _lower(o); _jambs(o)
    lo = np.zeros(img.shape[:2], bool); lo[SILL[0] - 6:YB, X0 + 1:X1 - 3] = True
    o = _pane(o, quad(0.0), tint=False)
    o[keep] = img[keep]
    return o

def _solid(m):
    """A person's mask without the gaps where he crosses a dark bar of the set (the sill), holes filled."""
    m = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((31, 3), np.uint8))
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13)))
    c, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    f = np.zeros_like(m); cv2.drawContours(f, c, -1, 1, -1)
    return f.astype(bool)

def buyer_mask(img):
    f = img.astype(int)
    b = ((f[..., 0] > f[..., 2] + 15) & (f.max(2) < 160)) | ((f[..., 2] > 190) & (f[..., 2] - f[..., 0] > 45))
    return b

def k18(bvimg, t):
    """The buyer's walk-in drawing with its outline door replaced by ours, swinging open as he pushes."""
    ref = _ref()
    box = np.zeros(bvimg.shape[:2], bool); box[370:1075, 0:500] = True
    # the old outline door: long straight dark strokes that the empty set does not have; painted out first
    dark = ((bvimg.max(2) < 95) & box).astype(np.uint8) * 255
    ls = cv2.HoughLinesP(dark, 1, np.pi / 180, 80, minLineLength=150, maxLineGap=8)
    er = np.zeros(box.shape, np.uint8)
    if ls is not None:
        for x1, y1, x2, y2 in ls.reshape(-1, 4): cv2.line(er, (int(x1), int(y1)), (int(x2), int(y2)), 1, 9)
    er = er.astype(bool) & (np.abs(bvimg.astype(int) - ref.astype(int)).max(2) > 40)
    er &= ~cv2.dilate(buyer_mask(bvimg).astype(np.uint8), np.ones((15, 15), np.uint8)).astype(bool)   # his own suit edges are not the old door
    bvimg = cv2.inpaint(bvimg, er.astype(np.uint8), 5, cv2.INPAINT_TELEA) if er.any() else bvimg
    o = bvimg.copy()
    d = np.abs(bvimg.astype(int) - ref.astype(int)).max(2) > 40
    him = cv2.morphologyEx((d & box).astype(np.uint8), cv2.MORPH_OPEN, np.ones((11, 11), np.uint8))   # thin door lines go
    n, l, st, _ = cv2.connectedComponentsWithStats(him)
    him = np.isin(l, [i for i in range(1, n) if st[i, 4] > 500]).astype(np.uint8)
    him = _solid(cv2.dilate(him, np.ones((5, 5), np.uint8)))
    o[box & ~him] = ref[box & ~him]
    th = theta_k18(t)
    _lower(o); _jambs(o)
    o[him] = bvimg[him]                                   # he is outside the glass until the door is open
    o = _pane(o, quad(th), tint=False)
    o[him] = bvimg[him]                                   # 1 Jan: clear glass, he is seen whole through it and the door never cuts him
    return o

def _rect_lower():
    m = np.zeros((1920, 1080), bool); m[SILL[0] - 6:YB, X0 + 1:X1 - 3] = True; return m

def opened(img):
    """k12 and k13: their own drawn door out, ours at the same open angle; the buyer stays in front."""
    ref = _ref(); o = img.copy()
    box = np.zeros(o.shape[:2], bool); box[360:1125, 160:500] = True
    # the old door stands right of the man: everything from x 350 goes; just left of it only its grey metal
    box[:, :336] = False
    f = img.astype(int); grey = (f.max(2) - f.min(2) < 22) & (f.max(2) > 95)
    er = box.copy(); er[:, 336:350] &= grey[:, 336:350]
    er2 = np.zeros(box.shape, bool); er2[360:1125, 280:357] = True
    er2 &= (grey | ((f.min(2) > 175) & (f.max(2) - f.min(2) < 30))) & ~cv2.dilate(buyer_mask(img).astype(np.uint8), np.ones((9, 9), np.uint8)).astype(bool)
    er |= er2
    o[er] = ref[er]
    d = np.zeros(box.shape, np.uint8); d[360:1125, 150:352] = (np.abs(img[360:1125, 150:352].astype(int) - ref[360:1125, 150:352].astype(int)).max(2) > 40)
    d = cv2.morphologyEx(d, cv2.MORPH_OPEN, np.ones((7, 7), np.uint8)); n, l, st, _ = cv2.connectedComponentsWithStats(d)
    him = _solid(cv2.dilate(np.isin(l, [i for i in range(1, n) if st[i, 4] > 500]).astype(np.uint8), np.ones((5, 5), np.uint8)))
    f2 = o.astype(int); lw = np.zeros(box.shape, bool); lw[SILL[1]:YB - 2, 0:X0 - 6] = True          # wall under the left panel
    lw &= ~him & (f2.max(2) - f2.min(2) < 25); o[lw] = ref[lw]
    _lower(o); _jambs(o)
    o[him] = img[him]
    o = _pane(o, quad(THETA_OPEN), tint=False)
    o[him] = img[him]
    return o
