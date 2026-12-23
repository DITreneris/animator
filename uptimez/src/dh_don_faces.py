"""DADDY'S HOME loop 1: Don's faces from his Gemini library (plan step 3b; Tomas 22 Dec "trys taip"), laid on the film's own
Don the way rv_don_faces does in E16: the rig keeps his head, the paint has the brows, eyes and mouth. A speaking face is
(closed, half, open), picked by the take's loudness where the film drew its own mouth.
  build()   -> daddys-home/don_faces/<n>.png + faces.json: the faces used, from E16's cuts, each split into eyes and mouth
  install(shot) wraps ds.sb.don, dh_anim1.mouth and .fear; a shot not in SHOTS draws as before
  T[0] = the shot's time, set by the film"""
import json
import os

import cairo

import dh_anim1 as A
import dh_scenes as ds
import kit

HERE = os.path.dirname(os.path.abspath(__file__))
E16 = os.path.join(HERE, "..", "the-review", "don_faces", "gemini", "cut")
DIR = os.path.join(HERE, "..", "daddys-home", "don_faces")
HEAD_C, HEAD_W, LINE = (-1.9, -5.1), 96.2, 13.0             # rv_don_faces: the rig's head box in its face's units; the mouth's side
FAKE, PROUD, INVEST, BEG = (116, 209, 210), (75, 76, 76), (81, 82, 82), (72, 73, 74)     # half at most under heavy lids: open read as a sneer
EAGER = (207, 208, 96)                                     # glad of the visitor: a smile when shut
MOMLEFT, MOMUP = (201, 202, 203), (204, 205, 206)
COMPOSED = {201: (93, 72), 202: (93, 73), 203: (93, 74), 204: (34, 72), 205: (34, 70), 206: (34, 71), 207: (96, 118), 208: (96, 45), 209: (116, 70), 210: (116, 71)}      # new: (its eyes, its mouth)
# shot -> [(from second, face or triple, mirrored)]
SHOTS = {"0.2a": [(0, 111, 0)], "SIT": [(0, 111, 0)], "0.2a'": [(0, 114, 0)], "0.2b": [(0, 119, 0)], "0.2c": [(0, 116, 0)],
         "0.4": [(0, FAKE, 0)], "0.5b": [(0, 116, 0), (0.75, 114, 0)], "0.6": [(0, BEG, 0)], "0.7b": [(0, 119, 0)],
         "5.2": [(0, 118, 0)], "5.3": [(0, EAGER, 1)], "6.1": [(0, PROUD, 0)], "6.1'": [(0, PROUD, 0)], "6.1''": [(0, INVEST, 0)], "6.3": [(0, EAGER, 0)],
         "7.1a'": [(0, 99, 0)], "7.3": [(0, 117, 0)], "7.5": [(0, FAKE, 0)], "7.7": [(0, 69, 0)],
         "8.2": [(0, 50, 0)], "8.2'": [(0, MOMLEFT, 0)], "8.2''": [(0, MOMUP, 0)], "8.2'''": [(0, 38, 0)]}
# a face held 1 s or more, off its lines: shut eyes for two drawings (E16's grill): shot -> (second, the blink's eyes)
BLINKS = {"0.5b": (1.5, 104), "7.3": (0.66, 103), "6.3": (1.58, 105)}
BLINK_LEN = 2 / 12.0 - 1e-3
T = [0.0]
SHOT = [None]
_M, _S, _LAST = {}, {}, []


def _split(im, q):
    """(the eyes and brows, the mouth): a face's pieces by where each piece's middle is"""
    import cv2
    import numpy as np
    n, lab, _st, cen = cv2.connectedComponentsWithStats((im[..., 3] > 30).astype(np.uint8)); low = np.zeros(im.shape[:2], np.uint8)
    for i in range(1, n):
        if (cen[i][1] - q["cy"]) * HEAD_W / q["w"] + HEAD_C[1] > LINE:
            low |= (lab == i).astype(np.uint8)
    low = cv2.dilate(low, np.ones((5, 5), np.uint8)) > 0; e, m = im.copy(), im.copy(); e[low] = 0; m[~low] = 0
    return e, m


def build():
    import cv2
    os.makedirs(DIR, exist_ok=True); src = json.load(open(os.path.join(E16, "faces.json"))); out = {}
    for v in SHOTS.values():
        for _, f, _m in v:
            for n in (f if isinstance(f, tuple) else (f,)):
                e, m = COMPOSED.get(n, (n, n)); out[n] = dict(e=e, m=m)
                for x in {e, m}:
                    im = cv2.imread(os.path.join(E16, "%d.png" % x), -1); E_, M_ = _split(im, src[str(x)])
                    cv2.imwrite(os.path.join(DIR, "%d_eyes.png" % x), E_); cv2.imwrite(os.path.join(DIR, "%d_mouth.png" % x), M_); out["box%d" % x] = src[str(x)]
    for _t, x in BLINKS.values():
        im = cv2.imread(os.path.join(E16, "%d.png" % x), -1); out[x] = dict(e=x, m=x); out["box%d" % x] = src[str(x)]
        cv2.imwrite(os.path.join(DIR, "%d_eyes.png" % x), _split(im, src[str(x)])[0])
    json.dump({str(k): v for k, v in out.items()}, open(os.path.join(DIR, "faces.json"), "w"), indent=1); _M.clear(); _S.clear()


def now():
    r = None
    for t0, f, m in SHOTS.get(SHOT[0], ()):
        if T[0] >= t0 - 1e-6:
            r = f, m
    return r


def _paste(c, x, y, no, mirror, parts=("eyes", "mouth")):
    if not _M:
        _M.update(json.load(open(os.path.join(DIR, "faces.json"))))
    for part in parts:
        src = _M[str(no)][part[0]]; key = "%d_%s.png" % (src, part)
        if key not in _S:
            _S[key] = cairo.ImageSurface.create_from_png(os.path.join(DIR, key))
        m = _M["box%d" % src]; s = HEAD_W / m["w"]; c.save()
        c.translate(x + HEAD_C[0], y + HEAD_C[1]); c.scale(-s if mirror else s, s); c.translate(-m["cx"], -m["cy"])
        c.set_source_surface(_S[key], 0, 0); c.get_source().set_filter(cairo.FILTER_BEST); c.paint(); c.restore()


def install(shot):
    global SHOT
    SHOT = shot; don0, mouth0, fear0 = ds.sb.don, A.mouth, A.fear

    def don(k, x, feet, s=0.60, *a, **kw):
        f = now()
        if f is None or s < 0.4:
            return don0(k, x, feet, s, *a, **kw)
        face, mir = f; keep = kit.face_draw

        def fd(k_, fx, fy, *fa, **fk):
            talk = isinstance(face, tuple); _LAST[:] = [(k_.c.get_matrix(), fx, fy, face, mir)] if talk else [None]
            f0 = face[0] if talk else face; b = BLINKS.get(SHOT[0])
            if b and b[0] - 1e-6 <= T[0] < b[0] + BLINK_LEN:
                _paste(k_.c, fx, fy, b[1], mir, ("eyes",)); talk or _paste(k_.c, fx, fy, f0, mir, ("mouth",))
            else:
                _paste(k_.c, fx, fy, f0, mir, ("eyes",) if talk else ("eyes", "mouth"))
        a = list(a)
        if len(a) > 1:
            a[1] = "neutral"
        else:
            kw["face"] = "neutral"
        kit.face_draw = fd
        try:
            return don0(k, x, feet, s, *a, **kw)
        finally:
            kit.face_draw = keep

    def say(k, op):
        if _LAST and _LAST[0]:
            m, fx, fy, tri, mir = _LAST[0]; c = k.c; c.save(); c.set_matrix(m)
            _paste(c, fx, fy, tri[0 if op <= 0 else 1 if op < 0.75 else 2], mir, ("mouth",)); c.restore()

    def mouth(k, head, s, op):
        return mouth0(k, head, s, op) if now() is None else say(k, op)

    def fear(k, head, s, kind="o", op=0.0):
        return fear0(k, head, s, kind, op) if now() is None else say(k, op)
    import dh_poses as dq
    seated0 = dq.don_seated

    def don_seated(k, *a, **kw):                            # the freeze: the paint's own eyes, the film's wide ones off, its drop kept
        frz = kw.get("freeze") and now() is not None
        if not frz:
            return seated0(k, *a, **kw)
        e0 = dq.ellipse; dq.ellipse = lambda k_, x, y, rx, ry, col, sd, *b, **bw: None if 3260 <= sd <= 3301 else e0(k_, x, y, rx, ry, col, sd, *b, **bw)
        try:
            return seated0(k, *a, **kw)
        finally:
            dq.ellipse = e0
    dq.don_seated = don_seated
    ds.sb.don, A.mouth, A.fear = don, mouth, fear


if __name__ == "__main__":
    build()
