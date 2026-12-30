"""The Double Agent 15a (29 Dec, Tomas: "darom"): Don's and Sofia's canon faces (uptimez docs/don-faces-library-v2.md,
docs/sofia-library-v3.md; cut with animator's ps_sofia_faces.build) on this film's own heads, turning with them.

DON / SOF[segment of da_frame15] = [(from this frame of the segment, eyes, mouth or (closed, half, open), mirrored)]; a face
number alone is the whole face. While he talks (kit.MOUTH) the triple runs; without one the film's own talking mouth stays.
The drawing of Pick a Side's ps_don_faces.paste. Opt-in: ON[0]."""
import json
import os

import cairo

HERE = os.path.dirname(os.path.abspath(__file__))
DIR = os.path.join(HERE, "..", "the-double-agent", "faces")
HEAD_C, HEAD_W, LINE = (-1.9, -5.1), 96.2, 13.0            # the rig's head in its face's units; the mouth's side of the cut
EYES = 56 * 5                                               # Sofia: her eyes' line under the hair's
ON = [False]
SAY = (69, 70, 71)
DON = {
    "1.1h": [(0, 40, (69, 70, 71), 0), (52, 115, None, 0)],                          # "Robots are not allowed."; the robot answers
    "s1 1.1 from 0.6 s - 1.3": [(0, 91, None, 0), (9, 119, None, 0), (24, 119, None, 0), (33, 37, None, 0), (39, 48, None, 0), (48, 115, None, 0),
                                (69, 40, SAY, 0), (97, 92, None, 1)],                # the tape; it hits him; "I pay you!"
    "0.2": [(0, 40, SAY, 0), (64, 115, None, 0), (85, 40, SAY, 0)],                  # his rule: "Nobody crosses this line."; the robot's "Nobody?"; "Nobody!"
    "1.4": [(0, 117, None, 0), (14, 94, None, 0), (41, 94, (94, 70, 71), 0), (76, 94, None, 0)],   # "Forget them."
    "s1 1.5-1.5": [(0, 100, None, 0), (22, 111, None, 0), (36, 119, None, 0), (50, 38, None, 0)],  # off his shoe; no, on it
    "s2 2.1-2.1": [(0, 95, None, 0)],
    "2.2": [(0, 97, 45, 0), (42, 119, None, 0), (59, 53, None, 0), (78, 37, None, 1), (87, 40, None, 1)],   # at the glass behind them: "that's me!"; the photo falls; "An expense."
    "2.4": [(0, 121, None, 0), (14, 87, (87, 88, 89), 0), (68, 121, None, 0), (109, 75, (75, 76, 77), 0), (151, 111, None, 0)],
    "3.1": [(0, 97, None, 0), (4, 97, (97, 70, 45), 0), (45, 50, None, 0)],           # into his empty mug: "Pam! Coffee."
    "s3 3.3r-3.3r": [(0, 37, None, 0)],
    "3.4": [(0, 92, None, 1), (8, 99, None, 0), (20, 52, (72, 73, 74), 0), (64, 53, None, 0)],     # "Mom! That's for THEM!"
    "4.1": [(0, 96, None, 0), (16, 94, None, 0), (34, 92, None, 1)],                  # his coffee comes; it is a small one
    "s4 4.2-4.2": [(0, 122, None, 0), (16, 99, None, 0), (30, 100, None, 1), (62, 120, None, 0)],  # Father's face in the glass; the crown
    "5.2": [(0, 95, None, 0), (17, 101, None, 0), (45, 116, 72, 0), (52, 116, (116, 49, 47), 0), (78, 110, 116, 0), (82, 116, (116, 49, 47), 0)],  # "I'm fine."
}
SOF = {"1.4": [(0, 356, None, 0), (14, 342, None, 0)],                                 # her box tips over
       "2.2": [(0, 368, (368, 368, 314), 0), (27, 319, 368, 0), (30, 368, (368, 368, 314), 0), (36, 332, None, 1), (68, 356, None, 1)]}  # "Who's this?"; "An expense."
# (30 Dec, Tomas: "her smile climbs onto her eye") a talking mouth under big eyes: (who, eyes, mouth) -> how far down, its size
FIT = {("don", 52, 73): (4, .9), ("don", 52, 74): (5, .72), ("sofia", 368, 314): (3, .56)}
_S, _M, _E = {}, {}, [None]
LOG = []


def _cut(who, no):
    """a face's cut in two: the eyes and brows, the mouth"""
    key = who, no
    if key in _S:
        return _S[key]
    import cv2
    import numpy as np
    d = os.path.join(DIR, who)
    if who not in _M:
        _M[who] = json.load(open(os.path.join(d, "faces.json")))
    q = _M[who][str(no)]; im = cv2.imread(os.path.join(d, "%d.png" % no), -1)
    if who == "don":
        q = q["box"]; cut = q["cy"] + (LINE - HEAD_C[1]) * q["w"] / HEAD_W
    else:
        cut = q["y0"] + q["h"] * .66
    n, lab, _st, cen = cv2.connectedComponentsWithStats((im[..., 3] > (30 if who == "don" else 60)).astype(np.uint8))
    low = np.isin(lab, [i for i in range(1, n) if cen[i][1] > cut]).astype(np.uint8)
    low = cv2.dilate(low, np.ones((5, 5) if who == "don" else (7, 7), np.uint8)) > 0
    out = []
    for keep in (~low, low):
        v = im.astype(np.float32); v[~keep] = 0; v[..., :3] *= v[..., 3:] / 255
        v = np.ascontiguousarray(v.round().astype(np.uint8))
        out.append((cairo.ImageSurface.create_for_data(v, cairo.FORMAT_ARGB32, v.shape[1], v.shape[0]), v))
    _S[key] = out, q
    return _S[key]


def _paste(c, who, x, y, no, part, mir):
    P, q = _cut(who, no); c.save()
    if part == 0:
        _E[0] = no
    eyes = _E[0]                                              # the eyes just painted: their mouth's fit
    if who == "don":
        s = HEAD_W / q["w"]; c.translate(x + HEAD_C[0], y + HEAD_C[1]); at = q["cx"], q["cy"]
    else:
        s = 100.0 / q["w"]; c.translate(x, y); at = q["cx"], q["y0"] + EYES
    c.scale(-s if mir else s, s); c.translate(-at[0], -at[1])
    if part and (who, eyes, no) in FIT:
        dy, z = FIT[who, eyes, no]; import numpy as np; ys, xs = np.nonzero(P[1][1][..., 3] > 60)
        mx, my = (xs.min() + xs.max()) / 2, (ys.min() + ys.max()) / 2
        c.translate(mx, my + dy / s); c.scale(z, z); c.translate(-mx, -my)
    c.set_source_surface(P[part][0], 0, 0); c.get_source().set_filter(cairo.FILTER_BEST); c.paint(); c.restore()


def now(table):
    import da_frame15 as FR
    seg, i = FR.AT
    L = table.get(seg) if ON[0] else None
    if not L or i < L[0][0]:
        return None
    return [r for r in L if r[0] <= i][-1][1:] + (i,)


def _mouth(eyes, m, i, talking):
    """the mouth's face: a triple runs closed / half / open two frames each while he talks"""
    if not isinstance(m, tuple):
        return m or eyes
    return m[(2, 1, 2, 2, 1, 0, 2, 1)[(i // 2) % 8]] if talking else m[0]


def install():
    """last, over every other wrap of his rig and hers"""
    import don_ps as dp
    import kit
    import sofia_da as sd
    import sofia_ob as so
    import sofia_ss as ss
    import da_layouts as dl
    if getattr(dp.don, "_f15", False):
        return
    d0, s0 = dp.don, sd.sofia

    def don(k, x, feet, s=0.60, pose="stand", face="neutral", *a, **kw):
        import da_frame15 as FR
        f = now(DON) if s >= 0.4 else None
        knee = kw.get("knee", a[1] if len(a) > 1 else 0.0)
        shoes = ON[0] and s >= 0.4 and FR.AT[0] in SHOES and knee <= 0
        if f is None:
            o = d0(k, x, feet, s, pose, face, *a, **kw)
        else:
            eyes, m, mir, i = f; keep, talk = kit.face_draw, kit.MOUTH[0]

            def fd(k_, fx, fy, *fa, **fk):
                LOG.append((FR.AT[0], i, eyes, bool(talk)))
                _paste(k_.c, "don", fx, fy, eyes, 0, mir); _paste(k_.c, "don", fx, fy, _mouth(eyes, m, i, talk), 1, mir)
            kit.face_draw, kit.MOUTH[0] = fd, None
            try:
                o = d0(k, x, feet, s, pose, "neutral", *a, **kw)
            finally:
                kit.face_draw, kit.MOUTH[0] = keep, talk
        if shoes:                                           # his standing trousers ended in nothing
            c = k.c; c.save(); c.translate(x, feet); c.rotate(kw.get("lean", a[2] if len(a) > 2 else 0.0)); c.translate(-x, -feet)
            dl.don_shoes(k, x, feet, s); c.restore()
        return o
    don._f15 = True; dp.don = don

    def sofia(k, x, feet, s=1.0, pose="hold", face_kind="smile", *a, **kw):
        f = now(SOF)
        if f is None:
            return s0(k, x, feet, s, pose, face_kind, *a, **kw)
        eyes, m, mir, i = f; talk = kw.pop("mouth", None); of, og = so._face, ss.GLOSS[0]

        def fd(k_, fx, fy, *fa, **fk):
            _paste(k_.c, "sofia", fx, fy, eyes, 0, mir); _paste(k_.c, "sofia", fx, fy, _mouth(eyes, m, i, talk and talk != "M"), 1, mir)
        so._face = lambda o, sp: (lambda inner, blush, sp2=None: fd)
        ss.GLOSS[0] = False
        try:
            return s0(k, x, feet, s, pose, "smile", *a, **kw)
        finally:
            so._face, ss.GLOSS[0] = of, og
    sd.sofia = sofia


SHOES = {"0.2", "1.4", "s2 2.1-2.1", "2.4", "3.1", "4.1", "s4 4.2-4.2"}
