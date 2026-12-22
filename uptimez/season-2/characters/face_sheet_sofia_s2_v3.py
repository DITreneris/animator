"""Faces route B check (the 22 Dec review's A/B/C sheet): the same pose, camera and framing; rows V1 (her rig's code
kinds), V2 (Gemini features laid on), V3 (route B: her code face driven by the Gemini face's parameters), V3 at 270.
  python3 face_sheet_sofia_s2_v3.py <out.png>"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, "..", "..", "src"))
OUT = sys.argv[1]
import cairo, cv2, numpy as np
import canon_enforce as CE
CE.setup()
import canon_hands as CH
CH.setup()
from kit import Ctx
import sofia_s2 as S2
import sofia_faces_s2 as SF
SF.install()

WALL = (0.93, 0.89, 0.82)
SET = [(300, "charm"), (311, "better"), (303, "deadpan"), (304, "sideeye")]     # (Gemini id, the V1 kind beside it)
S, FEET = 3.6, 1180


def frame(face=None, gem=None):
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, 540, 960)
    c = cairo.Context(surf); k = Ctx(c, 0)
    c.set_source_rgb(*WALL); c.paint()
    x = 270 + (540 - 540) * S / 4.0
    S2.sofia(k, x, FEET, S, None, face, (0, 0), (0, 0), 7, False, painted="W1_rest", gem_face_no=gem)
    return np.ndarray((960, 540, 4), np.uint8, surf.get_data())[..., :3].copy()


def lab(t, l):
    t = cv2.copyMakeBorder(t, 34, 6, 6, 6, cv2.BORDER_CONSTANT, value=(255, 255, 255))
    cv2.putText(t, l, (8, 24), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 0), 2, cv2.LINE_AA)
    return t


def main():
    rows = []
    for name, fn in (("V1 code", lambda g, kd: frame(kd)), ("V2 Gemini laid on", lambda g, kd: frame("deadpan", g)),
                     ("V3 route B", lambda g, kd: frame(SF.F(g)))):
        rows.append(np.hstack([lab(fn(g, kd)[40:560], "%s · %s" % (name, (kd if name.startswith("V1") else g)))
                               for g, kd in SET]))
    small = np.hstack([lab(cv2.resize(frame(SF.F(g)), (270, 480), interpolation=cv2.INTER_AREA), "V3 270 · %d" % g)
                       for g, _ in SET])
    small = cv2.copyMakeBorder(small, 0, 0, 0, rows[0].shape[1] - small.shape[1], cv2.BORDER_CONSTANT,
                               value=(255, 255, 255))
    cv2.imwrite(OUT, np.vstack(rows + [small]))


if __name__ == "__main__":
    main()
