"""PICK A SIDE v10: Don acts (Tomas, 28 Dec 13:40: "that he plays, not 3 faces through the whole film"). His canon faces (uptimez
docs/don-faces-library-v2.md, 94 cuts) on the rig's own head; every event changes the face, a reaction is several in a row.
FACES[shot] = [(from second, face, mirrored)]; face = n | (eyes n, (mouth closed, half, open)). install() last, after ps_life."""
import json, math, os
import cairo
DIR = os.path.join(os.environ.get("UPTIMEZ", "/home/claude/uptimez"), "the-blueprint/rough_work/pic_hands/don_gemini/library_v2/faces/cut")
HEAD_C, HEAD_W, LINE = (-1.9, -5.1), 96.2, 13.0             # rv_don_faces: the rig's head box in its face's units; the mouth's side
SAY = (69, 70, 71)
FACES = {
    "1.1": [(0, 117), (.40, 31), (.71, 93), (.97, 40), (1.21, 99), (1.42, 30), (1.61, 119)],
    "1.2a": [(0, 99), (.27, 57)], "1.3": [(0, 117), (.70, (95, SAY))], "1.4": [(0, (72, (72, 73, 74))), (1.35, (53, (72, 70, 71)))],
    "2.1": [(0, 100)], "2.2": [(0, 117), (.30, 101), (.42, 99), (.60, 65), (.90, 36), (1.32, 111), (1.72, 115, 1), (1.86, 114)],
    "2.3": [(0, (40, SAY))], "2.5": [(0, (96, (118, 45, 96))), (1.95, 114), (2.40, 110)],
    "2.5N": [(0, (96, (118, 45, 96))), (1.95, 114), (2.40, 110)], "2.10": [(0, (87, (87, 88, 88)))], "2.11": [(0, 111), (.60, 119)], "2.10R": [(0, (87, (87, 88, 88))), (.75, 94)], "3.1R": [(0, 94), (.40, 37), (.62, 49)], "3.2P": [(0, 49)],
    "3.4": [(0, (121, (121, 76, 76)))], "3.6": [(0, 121), (.7, 84)], "5.4C": [(0, 118, 1), (.40, 64), (1.25, 37), (2.95, 50)],
    "6.1E": [(0, (111, (111, 45, 107))), (1.95, 115, 1), (2.22, 115), (2.50, 114, 1), (3.15, 96), (4.05, 45), (4.93, 119), (5.25, 114), (5.70, 90, 1), (6.30, 53)],
    "6.1": [(0, (111, (111, 45, 107)))], "6.1b": [(0, 119)], "6.2": [(0, 31), (.45, 99), (.95, 117)]}
LIDS = {"flat": 103, "soft": 105, "sad": 110, "angry": 109}  # a held face's blink: brows like its own
BROW = {117: "flat", 75: "flat", 121: "flat", 40: "angry", 36: "angry", 95: "flat", 94: "flat", 53: "sad", 72: "sad", 90: "flat", 50: "sad", 110: None, 111: None, **{n: None for n in (37, 57, 99, 101, 115, 119, 30, 31, 49)}}
_M, _S = {}, {}
CODE = {}                                                    # ps_talk10: {"don": this drawing's mouth}


def _parts(no):
    """a face's cut in two: the eyes and brows, the mouth"""
    if no not in _S:
        import cv2, numpy as np
        if not _M:
            _M.update(json.load(open(os.path.join(DIR, "faces.json"))))
        q = _M[str(no)]["box"]; im = cv2.imread(os.path.join(DIR, "%d.png" % no), -1); n, lab, _s, cen = cv2.connectedComponentsWithStats((im[..., 3] > 30).astype(np.uint8)); low = np.zeros(im.shape[:2], np.uint8)
        for i in range(1, n):
            if (cen[i][1] - q["cy"]) * HEAD_W / q["w"] + HEAD_C[1] > LINE:
                low |= (lab == i).astype(np.uint8)
        low = cv2.dilate(low, np.ones((5, 5), np.uint8)) > 0; out = []
        for keep in (~low, low):
            v = im.astype(np.float32); v[~keep] = 0; v[..., :3] *= v[..., 3:] / 255; v = np.ascontiguousarray(v.round().astype(np.uint8)); s = cairo.ImageSurface.create_for_data(v, cairo.FORMAT_ARGB32, v.shape[1], v.shape[0]); out.append((s, v))
        _S[no] = out, q
    return _S[no]


def paste(c, x, y, no, part, mir, z=1.0):
    (e, m), q = _parts(no); s = HEAD_W / q["w"] * z; c.save(); c.translate(x + HEAD_C[0], y + HEAD_C[1]); c.scale(-s if mir else s, s); c.translate(-q["cx"], -q["cy"])
    c.set_source_surface((e, m)[part][0], 0, 0); c.get_source().set_filter(cairo.FILTER_BEST); c.paint(); c.restore()


def install():
    import ps_film as pf, ps_scenes as ps, ps_gem_hands as PG, don_ps as dp, ps_life, kit

    def now():
        L = FACES.get(PG.SID[0]); t = PG.T[0]
        if not L:
            return None
        i = max([j for j, r in enumerate(L) if t >= r[0] - 1e-6] or [0]); r = L[i]; end = L[i + 1][0] if i + 1 < len(L) else pf.DUR.get(PG.SID[0], r[0] + .9)
        return r[1], len(r) > 2, t - r[0], end - r[0], i
    d0 = dp.don

    def don(k, x, feet, s=.60, pose="stand", face="neutral", *a, **kw):
        f = now()
        if f is None:
            return d0(k, x, feet, s, pose, face, *a, **kw)
        no, mir, u, held, i = f; talk = isinstance(no, tuple); eyes, mouths = no if talk else (no, None); keep = kit.face_draw

        def fd(k_, fx, fy, *fa, **fk):
            c = k_.c; z = 1.06 if i and u < 2 / 15 - 1e-3 else 1.0; e = eyes; b = BROW.get(eyes, "soft")
            if held >= 1.0 and b and not (PG.SID[0] in pf.TIMING and pf.TIMING[PG.SID[0]].get("takes") and pf.part_at(PG.SID[0], PG.T[0]) is not None) and held * .55 <= u < held * .55 + 2 / 15 - 1e-3:
                e = LIDS[b]
            v = CODE.get("don"); paste(c, fx, fy, e, 0, mir, z)
            if v and v != "M":                                # talking: the series' own mouth shape for this sound (rules-lipsync 1)
                import iwry_mouths as im
                im.mouth(k_, fx + (-3 if mir else 1), fy + 26, v, kit.PEOPLE["DON"]["skin"], erase=(1, 1), seed=531)
            else:
                paste(c, fx, fy, eyes if not talk else mouths[0], 1, mir, z)
        kit.face_draw = fd
        try:
            return d0(k, x, feet, s, pose, "neutral", *a, **kw)
        finally:
            kit.face_draw = keep
    dp.don = don; m0 = pf.mouth

    def mouth(k, head, *a, **kw):
        return None if now() is not None and head == ps.LAST[0].get("don") else m0(k, head, *a, **kw)
    pf.mouth = mouth; lid0 = ps_life.lid; ps_life.lid = lambda who, sid, t: 0.0 if who == "don" and sid in FACES else lid0(who, sid, t)
