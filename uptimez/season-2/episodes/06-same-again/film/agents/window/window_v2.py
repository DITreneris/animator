"""E06 "Same Again": passers-by behind the shop window, v2 (opt-in; the film does not import it).

One street timeline for the whole 28.9 s. Every passer walks screen left -> right at a constant pace with a
4-drawing library walk cycle (NPC order 31 / crowd sheets: hands and legs are from the drawings, not code).
Street coordinates = window-plate coordinates (350 x 461 px, the glass of the 1080 wide at WX, WY), so every shot
that is a crop of the 1080 wide shows the same people at the same place at the same t.

    import window_v2 as WV2
    im = WV2.paste(im_1080, t, plate)      # plate = animatic_v16.plate (window_plate.png); k optional

paste() draws only where the frame still shows the street: pixels equal to the clean plate, or equal to the old
painted passer (the blue-jacket man baked into k02-k11, which it erases). Anyone in front of the glass is kept.
The buyer (k18, k12, k13) is not touched: no passer is on the glass 20.9-23.9 and his pixels never match the plate.
"""
import os
import numpy as np
import cv2

E06 = "/home/claude/e06g/"
SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "walks")   # copies of the library R walks
WX, WY = 0, 425                     # window plate position in the 1080x1920 wide (animatic_v16)
PW, PH = 350, 461                   # plate size
GLASS = (2, 346, 3, 458)            # x0, x1, y0, y1 of the glass inside the plate (same as the v16 mask)
MULLION = (156, 176)                # the glazing bar: people pass behind it
FEET_Y = 440                        # plate y of the feet (the pavement, a step behind the painted man's 430)
BODY_PX = 220                       # body height at 1080 (painted man was 330): small, background
TOL = 35

# who, cycle drawings per second (4 drawings = one step), glass entry time (left edge of the sprite at x=GLASS[0])
PEOPLE = {
    "green_coat_woman": dict(src="crowd green_coat_woman", dps=10),      # the current film passer
    "yoga_teacher":     dict(src="order 31 Mira", dps=12),             # "in a hurry"
    "mustard_man":      dict(src="order 31 Mr. Mustard", dps=10),
}
TIMELINE = [  # (glass entry s, who); exit is computed: entry + (glass width + sprite width) / pace
    (3.00, "green_coat_woman"),     # k03-k04: "Want to be found?" / "With FIND, they line up!"
    (6.95, "yoga_teacher"),         # k05 (after the mic CHIK, gone before the stain CHIK)
    (10.40, "mustard_man"),         # k06-k07
    (14.18, "green_coat_woman"),    # k08 (after the sleeve CHIK, gone before the k09 hold)
    (24.10, "yoga_teacher"),        # k12-k13, behind the buyer, after he is inside
]
# times when nobody may be on the glass: CHIK +-0.35, holds k09/k10 (gate --hold), the k11 air snip, the buyer's walk
BANS = [(-0.35, 0.35), (6.15, 6.85), (9.45, 10.15), (13.45, 14.15), (16.6, 19.8), (19.95, 20.65),
        (20.9, 23.9), (28.55, 29.25)]

_S = {}


def _load(name):
    if name in _S:
        return _S[name]
    fr = []
    for i in range(1, 5):
        a = cv2.imread(os.path.join(SRC, f"{name}__walk_R_0{i}.png"), cv2.IMREAD_UNCHANGED)
        fr.append(a)
    al1 = fr[0][..., 3] > 100
    ys, xs = np.nonzero(al1); body = ys.max() - ys.min()
    s = BODY_PX / body
    # step = heel to heel at contact (drawing 1): the two foot blobs on the bottom rows
    bot = al1[ys.max() - int(.04 * body):ys.max() + 1].any(0).astype(np.uint8)
    n, lab = cv2.connectedComponents(np.repeat(bot[None], 3, 0))
    blobs = sorted((np.nonzero(lab[0] == j)[0].min(), np.nonzero(lab[0] == j)[0].max()) for j in range(1, n))
    blobs = [b for b in blobs if b[1] - b[0] > 15]
    step = (blobs[-1][0] - blobs[0][0]) * s
    sc = [cv2.resize(f, None, fx=s, fy=s, interpolation=cv2.INTER_AREA) for f in fr]
    # common crop: union of alpha bboxes, so the canvas alignment (feet on the bottom row, torso aligned) is kept
    u = np.zeros(sc[0].shape[:2], bool)
    for f in sc:
        u |= f[..., 3] > 8
    ys, xs = np.nonzero(u)
    sc = [f[:ys.max() + 1, xs.min():xs.max() + 1].copy() for f in sc]
    dps = PEOPLE[name]["dps"]
    _S[name] = dict(fr=sc, w=sc[0].shape[1], h=sc[0].shape[0], step=step, dps=dps, v=step * dps / 4.0)
    return _S[name]


def crossing(t0, name):
    p = _load(name)
    return t0, t0 + (GLASS[1] - GLASS[0] + p["w"]) / p["v"]


def state(t):
    """[(name, drawing 0-3, sprite left x in plate coords)] for everyone on the glass at time t."""
    out = []
    t = t % 28.9 if t >= 28.9 else t
    for t0, name in TIMELINE:
        p = _load(name)
        a, b = crossing(t0, name)
        if not (a <= t < b):
            continue
        n = int((t - t0) * p["dps"] + 1e-6)               # drawings shown so far; the body holds with the drawing
        x = GLASS[0] - p["w"] + n * p["v"] / p["dps"]     # constant pace, stepped on the drawings (feet stay put)
        out.append((name, n % 4, int(round(x))))
    return out


def street(t, plate):
    """The plate with everyone on the street at t (plate coordinates)."""
    w = plate.copy()
    for name, i, x in state(t):
        p = _load(name); s = p["fr"][i]; sh_, sw = s.shape[:2]; y = FEET_Y - sh_
        # soft contact shadow on the pavement
        m = np.zeros(w.shape[:2], np.float32)
        cv2.ellipse(m, (x + sw // 2, FEET_Y - 2), (int(sw * 0.40), 5), 0, 0, 360, 1.0, -1)
        m = cv2.GaussianBlur(m, (0, 0), 3)[..., None] * 0.28
        w = (w * (1 - m)).astype(np.uint8)
        x0, x1 = max(0, x), min(PW, x + sw); y0 = max(0, y)
        if x1 <= x0:
            continue
        part = s[y0 - y:, x0 - x:x1 - x]; al = part[..., 3:] / 255.0
        r = w[y0:y0 + part.shape[0], x0:x1]
        w[y0:y0 + part.shape[0], x0:x1] = (part[..., :3] * al + r * (1 - al)).astype(np.uint8)
    w[:, MULLION[0]:MULLION[1]] = plate[:, MULLION[0]:MULLION[1]]   # the glazing bar stays in front
    return w


# the old passer painted into the k02-k11 drawings: where a frame pixel still equals him, it is street, not foreground
_G = {}


def _ghosts(plate):
    if "g" not in _G:
        names = ["e06_k02_shop_v1", "e06_k03_don_in_v3", "e06_k04_point_v5", "e06_k05_mic_v7", "e06_k06_stain_v6",
                 "e06_k07_rose_v4", "e06_k08_sleeve_v4", "e06_k09_knees_v4", "e06_k10_shorts_v4", "e06_k11_contract_v7"]
        gs, zone = [], np.zeros((PH, PW), np.uint8)
        for n in names:
            c = cv2.imread(E06 + n + ".png")[WY:WY + PH, WX:WX + PW]
            d = (np.abs(c.astype(int) - plate.astype(int)).max(2) >= TOL).astype(np.uint8)
            d[:, 240:] = 0; d[:, :50] = 0                       # the man lives in x 62-231
            zone |= d; gs.append(c.astype(np.int16))
        zone = cv2.dilate(zone, np.ones((5, 5), np.uint8))
        _G["g"] = (np.stack(gs), zone.astype(bool))
    return _G["g"]


def street_mask(reg, plate, ghosts=True):
    """True where the frame region shows the street (clean plate or, with ghosts, the old painted passer)."""
    g, zone = _ghosts(plate)
    if not ghosts:
        zone = np.zeros_like(zone)
    r = reg.astype(np.int16)
    bg = np.abs(r - plate.astype(np.int16)).max(2) < TOL
    yy, xx = np.nonzero(zone & ~bg)
    if len(yy):
        dg = np.abs(g[:, yy, xx] - r[yy, xx][None]).max(2).min(0)   # nearest of the ten drawings
        bg[yy[dg < TOL], xx[dg < TOL]] = True
    m = np.zeros_like(bg); x0, x1, y0, y1 = GLASS; m[y0:y1, x0:x1] = True
    # crumbs of the old passer's outline (resampled edges) inside his zone: small islands that touch nothing else
    fg = (~bg & m).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(fg, connectivity=8)
    small = [i for i in range(1, n) if st[i, 4] < 150]
    if small:
        isl = np.isin(lab, small)
        ly, lx = np.nonzero(isl)
        out_zone = np.bincount(lab[ly, lx][~zone[ly, lx]], minlength=n) > 0
        flip = isl & ~out_zone[lab]
        bg |= flip
    # what stands in front of the street in the plate (the door's frame, its handle, the window's outline) stays in front
    if "occ" not in _G:
        g = cv2.cvtColor(plate, cv2.COLOR_BGR2GRAY)
        _G["occ"] = cv2.dilate((g < 110).astype(np.uint8), np.ones((5, 5), np.uint8)).astype(bool)
    return bg & m & ~_G["occ"]


def paste(img, t, plate, k=None):
    """Draw the street at t into a 1080x1920 frame (in place and returned). Only street pixels are touched.
    k: the shot. k02-k11 (or None) also erase the old painted passer; k12, k13 (the buyer's shots) never do."""
    reg = img[WY:WY + PH, WX:WX + PW]
    bg = street_mask(reg, plate, ghosts=(k is None or 2 <= k <= 11))
    reg[bg] = street(t, plate)[bg]
    return img


def check_bans():
    bad = []
    for t0, name in TIMELINE:
        a, b = crossing(t0, name)
        for c0, c1 in BANS:
            if a < c1 and b > c0:
                bad.append((name, round(a, 2), round(b, 2), (c0, c1)))
    return bad


if __name__ == "__main__":
    for nme in PEOPLE:
        p = _load(nme)
        print(f"{nme:18s} w {p['w']} h {p['h']} step {p['step']:.1f}px pace {p['v']:.0f}px/s at 1080 "
              f"({p['dps']} drawings/s, {p['dps'] / 4:.2f} steps/s)")
    for t0, nme in TIMELINE:
        a, b = crossing(t0, nme); print(f"  {nme:18s} on the glass {a:5.2f}-{b:5.2f}")
    print("ban clashes:", check_bans())
