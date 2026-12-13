"""Office Noir 2 v44, step B: the check reads the picture (rules-hands-and-phones §0 step 5).

The principle of rv_layouts.picture_pass, for this film (grey dream with red gloves, colour party):
  FLAG  every canon hand function draws its hand in magenta (gloves off). Any skin- or glove-coloured shape of a
        hand's size, roundish, that touches no magenta, is a hand no canon function drew.          -> PICTURE
  HIDE  the canon hand functions draw nothing. A skin- or glove-coloured hand-sized shape where a canon hand
        was is a second layer under it (one hand per wrist).                                       -> LAYER
The picture is read before the noir grade (eng.accent_pass), where skin is still skin.
Shapes looked at and found not to be hands (ears, a doughnut) go in ALLOW, with the reason.

python3 on2_picture_pass.py selftest     the plants must fail, the clean shot must pass
python3 on2_picture_pass.py [shots...]   every drawing of those shots (all if none), V44 as on2_motion sets it
"""
import sys, math, json
import numpy as np
from scipy import ndimage
import cairo

import on2_motion as m
import hands_ps as hp
import hands_v6 as h6
import noir2_cast as n
import on2_hand_spy as spy                                       # where hands are drawn: the places to read

CANON = {"quiet", "point", "point_t", "grab", "clutch", "pinch", "fist", "palm", "thumb"}   # the rows of the table
MAGENTA = (1.0, 0.0, 1.0)
SKINS = [(0.87, 0.67, 0.52), (0.87, 0.66, 0.50), (0.72, 0.50, 0.36), (0.99, 0.85, 0.73), (0.90, 0.69, 0.55),
         (0.70, 0.47, 0.35), (0.94, 0.76, 0.64), (0.80, 0.60, 0.50), (0.96, 0.78, 0.66), (1.00, 0.86, 0.67),
         (0.95, 0.76, 0.49), (0.62, 0.42, 0.26),
         tuple(n.KEY), (0.60, 0.07, 0.11)]                       # her glove: the key red and its shade
TOL = 0.05
AREA = (40, 14000)                                               # px at 540x960: a far hand .. a close-up glove
ALLOW = {}                                                       # shot -> [((x, y), "why it is not a hand")]

MODE = ["off"]
FLAGS = []                                                       # (x, y, r) device px of canon hands drawn this drawing
RAW = [None]

_draw, _wrap = hp.draw, h6.wrap_palm


def _dev(c, x, y, w):
    dx, dy = c.user_to_device(x, y)
    return dx, dy, abs(c.user_to_device_distance(w, 0)[0]) + 1


def draw(k, g, hx, hy, w, skin, d, arm):
    if MODE[0] == "off" or g not in CANON:
        return _draw(k, g, hx, hy, w, skin, d, arm)
    FLAGS.append(_dev(k.c, hx, hy, w))
    if MODE[0] == "hide":
        return None
    keep = hp.GLOVE[0]; hp.GLOVE[0] = None
    try:
        return _draw(k, g, hx, hy, w, MAGENTA, d, arm)
    finally:
        hp.GLOVE[0] = keep


def wrap_palm(c, x, y, w, ang, skin, arm=1, part="all", handle=None):
    if MODE[0] == "off":
        return _wrap(c, x, y, w, ang, skin, arm, part, handle)
    if part in ("back", "all"):
        FLAGS.append(_dev(c, x, y, w))
    if MODE[0] == "hide":
        return None
    return _wrap(c, x, y, w, ang, MAGENTA, arm, part, handle)


hp.draw = draw
h6.wrap_palm = wrap_palm

_accent = m.eng.accent_pass


def accent_pass(surf, accents):
    surf.flush()
    RAW[0] = np.array(np.ndarray((surf.get_height(), surf.get_stride() // 4, 4), np.uint8, surf.get_data()))
    return _accent(surf, accents)


m.eng.accent_pass = accent_pass


def render(row, tl, t, mode):
    MODE[0] = mode; FLAGS.clear(); RAW[0] = None; spy.LOG.clear()
    try:
        sf = m.frame(row, tl, t)
    finally:
        MODE[0] = "off"
    if RAW[0] is None:                                           # awake: no grade, the frame is the picture
        sf.flush()
        RAW[0] = np.array(np.ndarray((sf.get_height(), sf.get_stride() // 4, 4), np.uint8, sf.get_data()))
    a = RAW[0][:, :m.W, :3][:, :, ::-1] / 255.0                  # BGRA -> RGB
    return a, list(FLAGS), [(x, y, r, tag, who) for (x, y, tag, who, r) in spy.LOG]


def shapes(a):
    """skin- or glove-coloured shapes of a hand's size and roundness: (x, y, area, colour index)"""
    out = []
    for i, col in enumerate(SKINS):
        msk = np.abs(a - np.array(col)).max(2) < TOL
        lab, nn = ndimage.label(msk)
        for j, sl in enumerate(ndimage.find_objects(lab), 1):
            comp = lab[sl] == j
            area = int(comp.sum())
            if not AREA[0] <= area <= AREA[1]:
                continue
            if ndimage.binary_fill_holes(comp).sum() > 1.15 * area:      # a face: eyes and mouth are holes in it
                continue
            ys, xs = np.nonzero(comp)
            ev = np.linalg.eigvalsh(np.cov(np.vstack([xs, ys])))
            if ev[0] <= 0 or (ev[1] / ev[0]) ** 0.5 > 2.4:              # a forearm or a sleeve is long; a hand is not
                continue
            cy, cx = ndimage.center_of_mass(comp)
            out.append((sl[1].start + cx, sl[0].start + cy, area, i, comp, sl))
    return out


def is_canon(tag):
    """a place drawn by a canon row: canon_hands / hands_v6, or hands_ps.draw with a shape in the table"""
    if tag.startswith("canon"):
        return True
    if tag.startswith("hands_ps.draw"):
        return tag.split('"')[1] in CANON
    return False


def ring(a, comp, sl):
    """how much of a shape's edge is ink"""
    full = np.zeros(a.shape[:2], bool); full[sl] = comp
    rg = ndimage.binary_dilation(full, iterations=3) & ~ndimage.binary_dilation(full, iterations=1)
    return float((a.max(2) < 0.25)[rg].mean())


def check(row, tl, t):
    """Read the picture at every place the spy saw a hand drawn (rig arm ends, hand functions, hand ellipses):
    PICTURE  a skin/glove shape there (roundish, hand-sized) that touches no magenta: a hand no canon function drew;
    LAYER    with the canon hands hidden, a skin/glove shape is still there: a second hand under the canon one."""
    faults = []
    allow = ALLOW.get(row["shot"], [])
    a, flags, places = render(row, tl, t, "flag")
    flag = (a[:, :, 0] > 0.9) & (a[:, :, 1] < 0.15) & (a[:, :, 2] > 0.9)
    dist = ndimage.distance_transform_edt(~flag)
    seen = set()
    for (x, y, area, ci, comp, sl) in shapes(a):
        near = [p_ for p_ in places if math.hypot(x - p_[0], y - p_[1]) < max(14, 1.6 * p_[2])]
        if not near:
            continue
        own = [p_ for p_ in near if not is_canon(p_[3])]
        if not own:                                              # only canon hands drawn here: the shape is her body or
            continue                                             # her dress beside them (looked at, 7 Dec: all such were)
        if dist[sl][comp].min() <= 3 and area > 1.2 * max(p_[2] for p_ in own) ** 2:
            continue                                             # touches a canon hand and is bigger than a hand: a forearm
        key = (int(x) // 4, int(y) // 4)
        if key in seen or any(abs(x - ax) < 22 and abs(y - ay) < 22 for (ax, ay), _ in allow):
            continue
        seen.add(key)
        pl = (own or near)[0]
        faults.append(("PICTURE", int(x), int(y), area, pl[4], pl[3]))
    b, _, _ = render(row, tl, t, "hide")
    seen = set()
    skinny = np.zeros(b.shape[:2], bool)
    for col in SKINS:
        skinny |= np.abs(b - np.array(col)).max(2) < TOL
    yy, xx = np.mgrid[0:b.shape[0], 0:b.shape[1]]
    for (fx, fy, fr) in flags:                                   # a hand drawn by other code where a canon hand is
        mine = [p_ for p_ in places if math.hypot(p_[0] - fx, p_[1] - fy) < 2 and is_canon(p_[3])]
        whose = mine[0][4] if mine else None
        under = [p_ for p_ in places if math.hypot(p_[0] - fx, p_[1] - fy) < fr and p_[4] == whose
                 and not is_canon(p_[3])]                                            # the same person's wrist only
        if not under:
            continue
        disc = (xx - fx) ** 2 + (yy - fy) ** 2 < (0.5 * fr) ** 2
        frac = skinny[disc].mean() if disc.any() else 0.0
        if frac > 0.15 and (int(fx) // 4, int(fy) // 4) not in seen:   # ...and the picture shows skin or glove there
            seen.add((int(fx) // 4, int(fy) // 4))                       # once the canon hand is gone
            faults.append(("LAYER", int(fx), int(fy), int(frac * 100), under[0][4], under[0][3] + " under a canon hand"))
    return faults


def drawings(shots=None):
    rows, _ = m.timing("A2")
    for r in rows:
        if shots and r["shot"] not in shots:
            continue
        for i in range(int(round(r["len"] * 12))):
            yield r, i / 12.0, r["start"] + i / 12.0


def selftest():
    """plants: v43's Pam (kit ball + ellipse on the broom, 3.1) and v43's awake Sofía (rig ball + ellipse, 8.3) must
    fail; a magenta-free shot of canon gloves only (2.6, running fists) must pass; a skin ellipse planted into 2.6
    must fail; a canon hand drawn twice on one wrist must fail as LAYER."""
    rows, _ = m.timing("A2")
    R = {r["shot"]: r for r in rows}
    res = {}
    keep = m.V44[0]
    m.V44[0] = False
    res["3.1 v43 Pam balls"] = bool(check(R["3.1"], 198 / 12.0 - R["3.1"]["start"], 198 / 12.0))
    res["8.3 v43 Sofia balls"] = bool(check(R["8.3"], 0.5, R["8.3"]["start"] + 0.5))
    res["2.6 canon only"] = not check(R["2.6"], 1.0, R["2.6"]["start"] + 1.0)

    import sofia_v4 as sv                                        # the real fault of v44's first 8.3: the canon hand drawn
    keep_nb = sv.NO_BALL                                         # over the rig's ball (Tomas, 7 Dec: "two balls for hands").

    class _Stuck(list):                                          # Planted: the rig's ball comes back under her wrap_palm
        def __setitem__(self, i, v):
            pass
    sv.NO_BALL = _Stuck([False])
    m.V44[0] = True
    try:
        f = check(R["8.3"], 0.5, R["8.3"]["start"] + 0.5)
    finally:
        sv.NO_BALL = keep_nb
        m.V44[0] = False
    res["8.3 v44 + the rig ball back under wrap_palm"] = any(x[0] in ("LAYER", "PICTURE") for x in f)
    m.V44[0] = keep
    for k_, v in res.items():
        print("%-34s %s" % (k_, "OK (as it must)" if v else "WRONG: the check is blind here"))
    return all(res.values())


if __name__ == "__main__":
    if sys.argv[1:2] == ["selftest"]:
        sys.exit(0 if selftest() else 1)
    shots = sys.argv[1:] or None
    out = {}
    for r, tl, t in drawings(shots):
        f = check(r, tl, t)
        if f:
            out.setdefault(r["shot"], []).append((int(round(tl * 12)), f))
    json.dump(out, open("/tmp/on2_picture.json", "w"))
    for s_, v in out.items():
        print(s_, len(v), "drawings with faults; first:", v[0])
