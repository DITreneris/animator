"""PICK A SIDE v10: Sofia acts (Tomas, 28 Dec 14:26 "taip"): 15 of her 83 canon faces (uptimez docs/sofia-library-v3.md) on this film's own head:
only the eyes, brows and lips; hair, shields and suit stay. FACES[shot] = [(from second, face, mirrored)]. build() cuts them from the library's
cells (358 px, redrawn 5 x as flat colours); install() after ps_talk10."""
import json, math, os
import cairo
LIB = os.path.join(os.environ.get("UPTIMEZ", "/home/claude/uptimez"), "the-blueprint/rough_work/pic_hands/sofia_gemini/library_v3/faces/cut")
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "pick-a-side", "sofia_faces"); Z = 5
FACES = {"1.3": [(0, 304)], "1.4": [(0, 304), (2.2, 365)], "2.1T": [(0, 336), (1.10, 346)], "2.7": [(0, 336, 1), (.45, 363)], "2.9b": [(-99, 329), (-19.72, 360, 1), (-1, 329), (1.10, 322)], "3.2P": [(0, 353)],
         "5.3": [(0, 368), (2.50, 369)], "5.5S": [(0, 301), (1.13, 347)], "6.1E": [(0, 370), (2.50, 356, 1), (4.60, 332, 1)]}
USED = (301, 304, 322, 329, 332, 336, 346, 347, 353, 356, 363, 365, 368, 369, 370, 360, 318, 319)
SHUT = {347, 370}                                            # no blink on a wink or on shut eyes
_S = {}


def build(lib=LIB):
    import cv2, numpy as np
    os.makedirs(OUT, exist_ok=True); M = json.load(open(os.path.join(lib, "faces.json"))); meta = {}
    for n in USED:
        a = cv2.imread(os.path.join(lib, "%d.png" % n), -1); b = a[..., :3].astype(np.float32); x0, y0, w, h = M[str(n)]["box"]; H, W = b.shape[:2]
        p_ = b[y0 + 8:y0 + h, x0 + 30:x0 + w - 30].reshape(-1, 3); p_ = p_[(p_[:, 2] - p_[:, 0] > 50) & (p_[:, 1] > 130)]; sk = np.median(p_, 0); cols = np.float32([sk, (14, 16, 26), (255, 255, 255), (20, 14, 214), (30, 14, 110), (130, 218, 250)])      # skin, ink, white, red, dark red, hair
        d = np.stack([np.abs(b - c).sum(2) for c in cols], 2); d[..., 0] *= .8; cl = d.argmin(2); skin = (cl == 0).astype(np.uint8); num, lab, st, cen = cv2.connectedComponentsWithStats(skin); q_ = lab[y0 + 10:y0 + h, x0 + 20:x0 + w - 20]; main = np.bincount(q_[q_ > 0]).argmax()
        face = (lab == main).astype(np.uint8); full = np.zeros_like(face); cs, _ = cv2.findContours(face, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); cv2.drawContours(full, [max(cs, key=cv2.contourArea)], -1, 1, -1)
        keep = full.astype(bool) & (cl != 0)
        ink = (cl == 1).astype(np.uint8); thick = cv2.morphologyEx(ink, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (6, 6))); num, lab, st, cen = cv2.connectedComponentsWithStats(cv2.dilate(thick, np.ones((4, 4), np.uint8)))      # a brow drawn over her fringe: thicker than the hair's line
        for i in range(1, num if n in (304, 322) else 1):
            X, Y, ww, hh, ar = st[i]
            if x0 + 18 < X and X + ww < x0 + w - 18 and y0 - 32 < Y and Y + hh < y0 + h * .45 and ww > 32:
                keep |= (lab == i) & (thick > 0)
        num, lab, st, cen = cv2.connectedComponentsWithStats(cv2.dilate(keep.astype(np.uint8), np.ones((3, 3), np.uint8))); lowr = np.isin(lab, [i for i in range(1, num) if (cl[lab == i] == 3).sum() > 40 and cen[i][1] > y0 + h * .6]); fr = np.zeros((H, W, 5), np.float32)      # each pixel's share of the flat colours, so the redrawn edge is smooth
        for m, ids in ((~lowr, (0, 1, 2)), (lowr, (0, 3, 4, 2))):
            A = np.vstack([cols[list(ids)].T, np.full((1, len(ids)), 255.0)]); P = np.linalg.pinv(A); v = np.concatenate([b[m], np.full((m.sum(), 1), 255.0, np.float32)], 1) @ P.T; v = np.clip(v, 0, None); fr[m] = 0; tmp = np.zeros((m.sum(), 5), np.float32); tmp[:, list(ids)] = v / v.sum(1, keepdims=True); fr[m] = tmp
        kp = cv2.dilate(keep.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0; over = keep & ~full.astype(bool); fr[~kp] = (1, 0, 0, 0, 0); fr[over] = (0, 1, 0, 0, 0)
        big = cv2.resize(fr, (W * Z, H * Z), interpolation=cv2.INTER_CUBIC); big = cv2.GaussianBlur(big, (0, 0), 3.2); r = big.argmax(2); o = np.zeros((H * Z, W * Z, 4), np.uint8)
        for i, c in ((1, (18, 22, 34)), (2, (255, 255, 255)), (3, (31, 20, 214)), (4, (30, 16, 105))):
            o[r == i] = (*c, 255)
        o[..., 3] = cv2.GaussianBlur(o[..., 3], (0, 0), 1.0); ys, xs = np.nonzero((cl == 2) & keep); cv2.imwrite(os.path.join(OUT, "%d.png" % n), o); meta[n] = dict(cx=(x0 + w / 2) * Z, w=w * Z, y0=y0 * Z, h=h * Z, name=M[str(n)]["name"], eyes=float(np.median(ys)) * Z if len(ys) > 200 else None)
    # three brows run into the fringe's line in the paint: the same brow of a neighbour face in their place
    R = lambda n: cv2.imread(os.path.join(OUT, "%d.png" % n), -1)
    for n, src, box, to, flip, wipe in ((304, 365, (560, 440, 905, 620), (747, 462), 0, (600, 360, 905, 540)), (322, 365, (560, 440, 905, 620), (1078, 473), 1, (930, 360, 1300, 610)), (347, 356, (560, 440, 890, 610), (712, 547), 0, (560, 400, 880, 590))):
        o, q = R(n), R(src)[box[1]:box[3], box[0]:box[2]]; k, lab, st, cen = cv2.connectedComponentsWithStats((q[..., 3] > 60).astype(np.uint8)); j = min(range(1, k), key=lambda i: cen[i][1] if st[i][4] > 300 else 9e9); m = cv2.dilate((lab == j).astype(np.uint8), np.ones((5, 5), np.uint8)); X, Y, w, h, _a = st[j]; p = (q * m[..., None])[max(0, Y - 3):Y + h + 3, max(0, X - 3):X + w + 3]; p = p[:, ::-1] if flip else p
        z = o[wipe[1]:wipe[3], wipe[0]:wipe[2]]; k, lab, st, cen = cv2.connectedComponentsWithStats((z[..., 3] > 20).astype(np.uint8))
        for i in range(1, k):
            if st[i][1] + st[i][3] < z.shape[0] - 2:
                z[lab == i] = 0
        hh, ww = p.shape[:2]; y, x = to[1] - hh // 2, to[0] - ww // 2; t = o[y:y + hh, x:x + ww]; t[p[..., 3] > 0] = p[p[..., 3] > 0]; cv2.imwrite(os.path.join(OUT, "%d.png" % n), o)
    json.dump(meta, open(os.path.join(OUT, "faces.json"), "w"), indent=1); print({k: (v["eyes"] and round(v["eyes"] - v["y0"])) for k, v in meta.items()})


def parts(n):
    if n not in _S:
        import cv2, numpy as np
        if not _S:
            _S["m"] = json.load(open(os.path.join(OUT, "faces.json")))
        q = _S["m"][str(n)]; im = cv2.imread(os.path.join(OUT, "%d.png" % n), -1); k, lab, st, cen = cv2.connectedComponentsWithStats((im[..., 3] > 60).astype(np.uint8)); cut = q["y0"] + q["h"] * .66; low = np.zeros(im.shape[:2], bool); out = []
        for i in range(1, k):
            if cen[i][1] > cut:
                low |= lab == i
        low = cv2.dilate(low.astype(np.uint8), np.ones((7, 7), np.uint8)) > 0
        for m in (~low, low):
            v = im.astype(np.float32); v[~m] = 0; v[..., :3] *= v[..., 3:] / 255; v = np.ascontiguousarray(v.round().astype(np.uint8)); out.append((cairo.ImageSurface.create_for_data(v, cairo.FORMAT_ARGB32, v.shape[1], v.shape[0]), v))
        _S[n] = out, q
    return _S[n]


def paste(c, y, n, part, mir, z=1.0):
    """on the rig's head: its middle line, her eyes' line at y"""
    P, q = parts(n); s = 100.0 / q["w"] * z; c.save(); c.translate(0, y); c.scale(-s if mir else s, s); c.translate(-q["cx"], -(q["y0"] + EYES * Z)); c.set_source_surface(P[part][0], 0, 0); c.get_source().set_filter(cairo.FILTER_BEST); c.paint(); c.restore()


EYES = 56                                                    # her eyes' line under the hair's, in the library's px


def install():
    import ps_scenes as ps, ps_film as pf, ps_gem_hands as PG, ps_life, sofia_ob as so, sofia_ss as ss, iwry_mouths as im
    s0 = ps.sp.sofia; seen = {}

    def now():
        sid = PG.SID[0] if PG.SID[0] in FACES else REAL[0]; L = FACES.get(sid)
        if not L:
            return None
        t = PG.T[0]; i = max([j for j, r in enumerate(L) if t >= r[0] - 1e-6] or [0]); r = L[i]; end = L[i + 1][0] if i + 1 < len(L) else pf.DUR.get(sid, r[0] + .9); return r[1], len(r) > 2, t - r[0], end - r[0], i

    def sofia(k, *a, **kw):
        f = now()
        if f is None:
            return s0(k, *a, **kw)
        n, mir, u, held, i = f; v = kw.pop("mouth", None); of, og = so._face, ss.GLOSS[0]

        def fd(k_, x, y, kind, look, seed):
            c = k_.c; z = 1.05 if i and u < 2 / 15 - 1e-3 else 1.0; e = n; talk = pf.TIMING.get(PG.SID[0], {}).get("line") and "SOF" in pf.TIMING[PG.SID[0]]["line"]
            if held >= 1.2 and n not in SHUT and not talk and held * .6 <= u < held * .6 + 2 / 15 - 1e-3:
                e = 319
            c.save(); c.translate(x, 0); paste(c, y, e, 0, mir, z)
            if v and v != "M":
                c.save(); c.translate(0, y + 25); c.scale(.85, .85); im.mouth(k_, 0, 0, v, ss.SKIN, lip_col=ss.RED, inner=(.45, .06, .08), erase=(1, 1), seed=seed); c.restore()
            else:
                paste(c, y, n, 1, mir, z)
            c.restore()
        a = a[:4] + ("smile",) + a[5:] if len(a) > 4 else a; so._face = lambda o, sp: (lambda inner, blush, sp2=None: fd); ss.GLOSS[0] = False
        try:
            return s0(k, *a, **kw)
        finally:
            so._face, ss.GLOSS[0] = of, og
    ps.sp.sofia = sofia; lid0 = ps_life.lid; ps_life.lid = lambda who, sid, t: 0.0 if who == "sofia" and now() is not None else lid0(who, sid, t); d0 = pf.drawing

    def drawing(sid, t):                                      # a shot that lends its name to another for a hand's sake (5.5S, 6.1E as 5.6)
        REAL[0] = sid
        try:
            return d0(sid, t)
        finally:
            REAL[0] = None
    pf.drawing = drawing


REAL = [None]
if __name__ == "__main__":
    build()
