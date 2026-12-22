"""E16 (21 Dec, Tomas: "darom serijoje išraiškų įvairovę"): Don's Gemini expressions 30-65 as face cut-outs on the
film's own Don (don_ps), the way his Gemini hands are laid: the rig draws the head, the face is the paint's.

  extract()  -> ../the-review/don_faces/gemini/cut/<n>.png (RGBA: the features inside the head, no skin, no outline,
                no scalp shine) + faces.json (the cell's head box)
  SCHEDULE   sid -> [(t0, t1, face no, mode)], mode "full" (the paint's whole face) or "upper" (the paint's eyes and
                brows, the film's own lip-synced mouth below MOUTH_LINE)
  install()  wraps don_ps.don once (outermost): only Don at s >= 0.4 (not the little Don on the robot's screen)
Opt-in: an empty SCHEDULE draws exactly as before."""
import json
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
DIR = os.path.join(HERE, "..", "the-review", "don_faces", "gemini")
SHEETS = (("don_faces_30-41.png", 30), ("don_faces_42-53.png", 42), ("don_faces_54-65.png", 54))
CELL = 362
SKIN = np.array([245, 198, 165])
# the rig's head in its face's own units (rv_don_face_base: face anchor -> head box, 4.2 device px per unit)
RIG_HEAD_C = (-1.9, -5.1)
RIG_HEAD_W = 96.2
MOUTH_LINE = 13.0                 # face units below the anchor (the eyes' line): the mouth's side of the cut
SCHEDULE = {}
CUR = [None]                      # (sid, t) set by the film's render
_SURF = {}
_META = {}
NAMES = {}


def _cells():
    """(sheet, number, box) for every face: the 4 x 3 sheets, then the 3 x 8 talking sheet (66-89, 21 Dec)"""
    out = []
    for fn, first in SHEETS:
        for i in range(12):
            r, cidx = divmod(i, 4)
            out.append((fn, first + i, (cidx * CELL, r * CELL, (cidx + 1) * CELL, (r + 1) * CELL), 30, SKIN))
    for fn, first, x0s, y0, dy, w, h in TALK_SHEETS:
        for row in range(8):
            for col in range(3):
                x0 = x0s[col]; yy = y0 + row * dy
                out.append((fn, first + row * 3 + col, (x0, yy, x0 + w, yy + h), 16, SKIN))
    for fn, first in BLINK_SHEETS:
        for i in range(12):
            r, cidx = divmod(i, 4)
            out.append((fn, first + i, (cidx * CELL, r * CELL, (cidx + 1) * CELL, r * CELL + 320), 30, SKIN))
    for fn, nos, skin in ROUND_SHEETS:                 # 90-101 v1a: round heads, 4 x 2, a paler skin
        for i, no in enumerate(nos):
            r, cidx = divmod(i, 4)
            out.append((fn, no, (cidx * 418, 30 + r * 470, (cidx + 1) * 418, 30 + r * 470 + 375), 24, np.array(skin)))
    for fn, nos in AUTO_SHEETS:                        # 21 Dec redo sheets: heads found by their skin, in reading order
        for no, box, skin in zip(nos, *_auto_boxes(fn)):
            out.append((fn, no, box, 30, skin))
    return out


def _auto_boxes(fn, pad=24):
    import cv2
    from scipy import ndimage
    im = cv2.imread(os.path.join(DIR, fn))[:, :, ::-1].astype(int)
    r, g, b = im[..., 0], im[..., 1], im[..., 2]
    sk = np.median(im[(r > 200) & (r - b > 45) & (r - b < 110) & (g > 160)], 0)
    m = np.abs(im - sk).max(2) < 30
    lab, n = ndimage.label(m)
    s = ndimage.sum(m, lab, range(1, n + 1))
    objs = ndimage.find_objects(lab)
    big = [objs[i] for i in range(n) if s[i] > 0.25 * s.max()]
    big.sort(key=lambda o: (o[0].start // 150, o[1].start))
    H, W = m.shape
    boxes = [(max(0, o[1].start - pad), max(0, o[0].start - pad), min(W, o[1].stop + pad), min(H, o[0].stop + pad)) for o in big]
    return boxes, [sk] * len(boxes)


# 93 and 99 of v1a were drawn as other faces (PLEASED GLANCE LEFT, SHOCK DOWN RIGHT): kept as 118 and 119
ROUND_SHEETS = [("don_faces_90-101_v1a.png", (90, 91, 92, 118, 119, 101, 94, 95), (254, 229, 207))]
AUTO_SHEETS = [("don_faces_69-89_redo_v1.png", (69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 84, 85, 86, 87, 88, 89)),
               ("don_faces_C2_v1.png", (93, 96, 97, 98, 99, 100, 105)),
               ("don_faces_C2_v2.png", (193, 196, 197, 198, 199, 200, 205)),     # the second take: 100 + its pick
               ("don_faces_extra_114-117.png", (114, 115, 116, 117))]            # unasked: drawn as 106-109


TALK_SHEETS = [("don_faces_66-89_v1.png", 66, (395, 660, 925), 128, 258, 210, 192)]
BLINK_SHEETS = [("don_faces_102-113_v1.png", 102)]


def extract(only=None):
    import cv2
    from scipy import ndimage
    os.makedirs(os.path.join(DIR, "cut"), exist_ok=True)
    p = os.path.join(DIR, "cut", "faces.json")
    meta = {int(k): v for k, v in json.load(open(p)).items()} if os.path.exists(p) else {}
    ims = {}
    for fn, no, (bx0, by0, bx1, by1), thr, skin in _cells():
        if only is not None and no not in only:
            continue
        if fn not in ims:
            ims[fn] = cv2.imread(os.path.join(DIR, fn))[:, :, ::-1].astype(int)
        im = ims[fn]
        if True:
            c = im[by0:by1, bx0:bx1]
            d = np.abs(c - skin).max(2)
            m = d < thr
            lab, n = ndimage.label(m)
            big = np.argmax(ndimage.sum(m, lab, range(1, n + 1))) + 1
            blob = ndimage.binary_opening(lab == big, iterations=3)
            pts = np.argwhere(blob)[:, ::-1].astype(np.int32)
            hull = np.zeros(blob.shape, np.uint8)
            cv2.fillConvexPoly(hull, cv2.convexHull(pts), 1)       # a mouth or a tongue at the chin breaks the skin
            head = hull.astype(bool)                                # blob: the head is its convex hull
            ys, xs = np.nonzero(head)
            x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
            inner = ndimage.binary_erosion(head, iterations=9)               # off the head's own outline
            grey = (np.abs(c[..., 0] - c[..., 1]) < 14) & (np.abs(c[..., 1] - c[..., 2]) < 14) & (c.max(2) > 85) & (c.max(2) < 190)
            edge = inner & ~ndimage.binary_erosion(head, iterations=22)      # the band along the outline: the headset
            feat = inner & (d > 22) & ~(grey & edge)
            lab2, n2 = ndimage.label(feat)                                  # and the outline's own stubs, left in the band
            for j in range(1, n2 + 1):
                comp = lab2 == j
                if (comp & ~edge).sum() < 0.15 * comp.sum():
                    feat &= ~comp
            hh = y1 - y0
            shine = (np.arange(c.shape[0])[:, None] < y0 + 0.33 * hh) & (c.min(2) > 185)   # the scalp's shine, and its rim
            shine = ndimage.binary_dilation(shine, iterations=3) & (np.arange(c.shape[0])[:, None] < y0 + 0.33 * hh) & (d < 60)
            feat &= ~shine
            feat = ndimage.binary_dilation(feat, iterations=1) & inner
            a = np.clip((d - 18) / 26.0, 0, 1) * feat
            a = cv2.GaussianBlur(a.astype(np.float32), (0, 0), 0.6) * inner
            rgba = np.dstack([c.astype(np.uint8), (a * 255).astype(np.uint8)])
            cv2.imwrite(os.path.join(DIR, "cut", "%d.png" % no), cv2.cvtColor(rgba, cv2.COLOR_RGBA2BGRA))
            meta[no] = dict(cx=float((x0 + x1) / 2), cy=float((y0 + y1) / 2), w=float(x1 - x0), h=float(hh))
    json.dump({str(k): v for k, v in sorted(meta.items())}, open(p, "w"), indent=1)
    return meta


def _surface(no):
    import cairo
    if no not in _SURF:
        p = os.path.join(DIR, "cut", "%d.png" % no)
        s = cairo.ImageSurface.create_from_png(p)
        _SURF[no] = s
        if not _META:
            _META.update({int(k): v for k, v in json.load(open(os.path.join(DIR, "cut", "faces.json"))).items()})
    return _SURF[no]


TALK_KEY = {None: 0, "M": 0, "F": 1, "U": 1, "C": 1, "E": 1, "A": 2, "O": 2}   # the lip-sync's viseme -> closed/half/open
MOUTH = [None]                    # this drawing's viseme for Don (set by talking())


def talking(code):
    """called by the film's render with Don's viseme: True when a Gemini talking face (mode "talk") takes it"""
    MOUTH[0] = code
    f = now()
    return f is not None and f[1].startswith("talk")


BLINKS = {}                       # sid -> [(t, blink face no)]: eyes shut for BLINK_LEN (21 Dec grill: holds >= 1 s only)
BLINK_LEN = 2 / 15.0              # one drawing on twos... two drawings at 15 a second


def now():
    """this instant's (face no, mode) for Don, or None; "talk": no is (closed, half, open), picked by the viseme"""
    if CUR[0] is None:
        return None
    sid, t = CUR[0]
    for tb, nb in BLINKS.get(sid, ()):
        if tb <= t < tb + BLINK_LEN:
            return nb, "full"
    for t0, t1, no, mode in SCHEDULE.get(sid, ()):
        if t0 <= t < t1:
            if isinstance(no, tuple):
                no = no[TALK_KEY.get(MOUTH[0], 1)]
                mode = "full" + mode[4:] if mode.startswith("talk") else mode
                return no, "talk" + mode[4:]
            return no, mode
    return None


def paste(k, x, y, no, mirror=False):
    """face no on the face anchor (x, y) of the rig's face frame; mirror: the paint flipped (his eyes to the other side)"""
    s = _surface(no)
    m = _META[no]
    c = k.c
    sc = RIG_HEAD_W / m["w"]
    c.save()
    c.translate(x + RIG_HEAD_C[0], y + RIG_HEAD_C[1]); c.scale(-sc if mirror else sc, sc); c.translate(-m["cx"], -m["cy"])
    import cairo
    c.set_source_surface(s, 0, 0); c.get_source().set_filter(cairo.FILTER_GOOD); c.paint()
    c.restore()


def install():
    import don_ps as dp
    import kit
    if getattr(dp.don, "_df", False):
        return
    inner = dp.don

    def don(k, x, feet, s=0.60, *a, **kw):
        f = now() if s >= 0.4 else None
        if f is None:
            return inner(k, x, feet, s, *a, **kw)
        no, mode = f
        mirror = mode.endswith("_m")
        mode = mode[:-2] if mirror else mode
        mode = "full" if mode == "talk" else mode
        keep = kit.face_draw

        def fd(k_, fx, fy, *fa, **fkw):
            if mode == "upper":                       # the film's mouth (lip-sync) below the line, nothing above it
                c = k_.c
                c.save(); c.rectangle(fx - 400, fy + MOUTH_LINE, 800, 400); c.clip()
                try:
                    keep(k_, fx, fy, *fa, **fkw)
                finally:
                    c.restore()
                k_.c.save()
                k_.c.rectangle(fx - 400, fy - 400, 800, 400 + MOUTH_LINE); k_.c.clip()
                paste(k_, fx, fy, no, mirror)
                k_.c.restore()
            else:
                paste(k_, fx, fy, no, mirror)
        kit.face_draw = fd
        a = list(a)                                   # the rig's own face extras (grin's mouth, chin) off: "neutral"
        if len(a) >= 2:
            a[1] = "neutral"
        elif "face" in kw:
            kw["face"] = "neutral"
        try:
            return inner(k, x, feet, s, *a, **kw)
        finally:
            kit.face_draw = keep
    don._df = True
    dp.don = don


if __name__ == "__main__":
    import sys
    only = {int(v) for v in sys.argv[1:]} or None
    print(len(extract(only)), "faces")


UP = 0.065
UP_OF = {116: 0.025}            # 116's brows sit close over its eyes


def compose(new, base, donor, part):
    """a face made of two paints (21 Dec): `base` with its eyes ("eyes") or its mouth ("mouth") taken from `donor`,
    the donor laid on the base's head box. Writes cut/<new>.png and its faces.json row (the base's box)."""
    import cv2
    cd = os.path.join(DIR, "cut")
    meta = {int(k): v for k, v in json.load(open(os.path.join(cd, "faces.json"))).items()}
    b = cv2.imread(os.path.join(cd, "%d.png" % base), cv2.IMREAD_UNCHANGED)
    d = cv2.imread(os.path.join(cd, "%d.png" % donor), cv2.IMREAD_UNCHANGED)
    mb, md = meta[base], meta[donor]
    s = mb["w"] / md["w"]
    M = np.float32([[s, 0, mb["cx"] - s * md["cx"]], [0, s, mb["cy"] - s * md["cy"]]])
    d = cv2.warpAffine(d, M, (b.shape[1], b.shape[0]), flags=cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0))
    W = mb["w"]
    white = (b[..., :3].min(2) > 230) & (b[..., 3] > 200)
    ys, xs = np.nonzero(white)
    top = int(mb["cy"] - mb["h"] / 2)
    ys_, xs_ = ys[ys < top + 0.75 * mb["h"]], xs[ys < top + 0.75 * mb["h"]]    # the eyes' whites, not the teeth
    ey0, ey1, ex0, ex1 = ys_.min(), ys_.max(), xs_.min(), xs_.max()
    reg = np.zeros(b.shape[:2], bool)
    if part == "eyes":
        up = UP_OF.get(base, UP)
        reg[max(0, int(ey0 - up * W)):int(ey1 + 0.05 * W), max(0, int(ex0 - 0.05 * W)):int(ex1 + 0.05 * W)] = True
    else:
        reg[int(ey1 + 0.06 * W):, :] = True
    out = b.copy()
    out[reg] = d[reg]
    cv2.imwrite(os.path.join(cd, "%d.png" % new), out)
    meta[new] = dict(mb)
    json.dump({str(k): v for k, v in sorted(meta.items())}, open(os.path.join(cd, "faces.json"), "w"), indent=1)


COMPOSED = {120: (116, 69, "mouth"), 121: (116, 70, "mouth"), 122: (116, 71, "mouth"),   # 1.4a: FAKE CONFIDENCE talking
            123: (75, 205, "eyes"),                                                       # PROUD blink with 75's brows
            124: (116, 205, "eyes"), 125: (92, 205, "eyes"), 126: (84, 205, "eyes")}      # blinks for 1.4a, 4.2b a, 5.10                                                       # PROUD blink with 75's brows


def compose_all():
    for new, (base, donor, part) in COMPOSED.items():
        compose(new, base, donor, part)
