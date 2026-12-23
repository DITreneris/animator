"""Look sheet: Don, season 2, hybrid (the season looks grill of 21 Dec) with D79 (his faces Gemini on every shot).
Top row: E01's Gemini keys (STAND, WAVE, OPEN: the target); then the code rig (don_ps) with library v2 faces laid on
his head: stand + 75 PROUD, thumbs + 121 APPROVED, vest + 120 RISEN. Bottom row: the same at feed size.
The face lay-on here is a sheet stand-in for E16's rv_don_faces (not pushed to any animator branch on 21 Dec): the rig
draws its neutral face, the face disc is cleared to his skin, the cut is laid on by the head's measured width.
  python3 look_sheet_don_s2_v1.py <faces cut dir> <out.png>"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "..", "src"))
CUT, OUT = sys.argv[1], sys.argv[2]
import cairo, cv2, numpy as np
import canon_enforce as CE
CE.setup()
import kit
from kit import Ctx
import don_ps as D

GEM = os.path.join(HERE, "..", "split", "gemini")
WALL = (0.93, 0.89, 0.82)
SKIN = kit.PEOPLE["DON"]["skin"]
S = 2.3
POSES = [("stand", 75), ("thumbs", 121), ("vest", 120)]


def head_radius():
    """his head's half width at its centre row, measured on a drawing (rig units)."""
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, 600, 900)
    c = cairo.Context(surf); k = Ctx(c, 0); c.set_source_rgb(1, 1, 1); c.paint()
    o = D.don(k, 300, 860, 2.0, "stand", "neutral")
    im = np.ndarray((900, 600, 4), np.uint8, surf.get_data())[..., :3]
    hx, hy = int(o["head"][0]), int(o["head"][1])
    row = im[hy]
    skin = np.array([SKIN[2] * 255, SKIN[1] * 255, SKIN[0] * 255])
    xs = [x for x in range(600) if np.abs(row[x].astype(int) - skin).sum() < 40]
    return (max(xs) - min(xs)) / 2.0 / 2.0


def figure(pose, face_no, R):
    import don_s2
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, 760, 1500)
    c = cairo.Context(surf); k = Ctx(c, 0)
    c.set_source_rgb(*WALL); c.paint()
    c.set_source_rgb(0.80, 0.74, 0.66); c.rectangle(0, 1330, 760, 170); c.fill()
    don_s2.don(k, 380, 1360, S, pose, face_no, CUT)
    return np.ndarray((1500, 760, 4), np.uint8, surf.get_data())[..., :3].copy()


def main():
    R = head_radius()
    keys = []
    for n in ("stand", "waveR", "open"):
        g = cv2.imread(os.path.join(GEM, "e01_don_%s_gemini_v1.png" % n))
        keys.append(g)
    tiles = keys + [figure(p, f, R) for p, f in POSES]
    labels = ["E01 key: STAND", "E01 key: WAVE", "E01 key: OPEN", "code + 75 PROUD", "code + 121 APPROVED",
              "code + 120 RISEN"]
    H = 640
    row = []
    for t, l in zip(tiles, labels):
        t = cv2.resize(t, (int(t.shape[1] * H / t.shape[0]), H), interpolation=cv2.INTER_AREA)
        t = cv2.copyMakeBorder(t, 40, 8, 8, 8, cv2.BORDER_CONSTANT, value=(255, 255, 255))
        cv2.putText(t, l, (10, 28), cv2.FONT_HERSHEY_SIMPLEX, 0.65, (0, 0, 0), 2, cv2.LINE_AA)
        row.append(t)
    top = np.hstack(row)
    small = np.hstack([cv2.copyMakeBorder(cv2.resize(t, (int(t.shape[1] * 170 / t.shape[0]), 170),
                                                     interpolation=cv2.INTER_AREA), 30, 6, 6, 6,
                                          cv2.BORDER_CONSTANT, value=(255, 255, 255)) for t in tiles])
    cv2.putText(small, "feed size", (8, 22), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 0), 1, cv2.LINE_AA)
    small = cv2.copyMakeBorder(small, 0, 0, 0, max(0, top.shape[1] - small.shape[1]), cv2.BORDER_CONSTANT,
                               value=(255, 255, 255))[:, :top.shape[1]]
    cv2.imwrite(OUT, np.vstack([top, small]))
    print("head radius (rig units)", R)


if __name__ == "__main__":
    main()
