"""E01 Breaking: the DOWNTIME -> HQ pan before 1b (grill 21 Dec: "Pan DOWNTIME -> HQ before 1b", the film 43.1 s).
The canon building (src/bld_set.py, day; E17's establishing view, bb_establish.py) the morning after The Big Bang:
the 6th floor's blown pane (bb_establish.blown_pane), no one on the roof. Rendered at 4x (2160x3840) so the 0.8 s pan
is a crop window moving from the DOWNTIME sign on the corner up to the 6th floor. The smoke is painted (E17's lesson:
code smoke read as beads), on the work frame this writes.
  python3 e01_establish.py  -> /home/claude/gem_e01/est_e01_work_4x.png, est_e01_work.png (1080x1920)
"""
import os
import sys
import cairo

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "../../../src"))
import canon_enforce as ch  # noqa: E402
ch.setup()
import bld_set as B  # noqa: E402
import bb_establish as E  # noqa: E402


def work(scale=4):
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, 540 * scale, 960 * scale)
    s.set_device_scale(scale, scale)
    c = cairo.Context(s)
    B.scene(c, "day")
    E.blown_pane(c)
    return s


if __name__ == "__main__":
    os.makedirs("/home/claude/gem_e01", exist_ok=True)
    work(4).write_to_png("/home/claude/gem_e01/est_e01_work_4x.png")
    work(2).write_to_png("/home/claude/gem_e01/est_e01_work.png")


# ---- the smoke (Gemini, on est_e01_work.png) laid on the 4x render, and the pan -------------------------------------
GEM = os.path.join(HERE, "../../split/gemini/e01_est_smoke_gemini_v1.png")
PAN_LEN = 0.8


def smoke_layer():
    """(4x picture with the smoke, the smoke's alpha at 4x): only where Gemini's paint differs from our frame inside
    the smoke's region (the rest of its repaint is resampling noise); our lines stay ours."""
    import numpy as np, cv2
    w2 = cv2.imread("/home/claude/gem_e01/est_e01_work.png"); g = cv2.imread(GEM)
    d = (cv2.absdiff(g, w2).max(2) > 40).astype(np.uint8)
    d[560:] = 0; d[:, 640:] = 0                                   # the plume and the soot: top-left of the frame
    n, lab, st, _ = cv2.connectedComponentsWithStats(d)
    keep = np.zeros_like(d)
    for i in range(1, n):
        if st[i, 4] > 400:                                       # the plume, not stray edge pixels
            keep[lab == i] = 1
    keep = cv2.morphologyEx(keep, cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8))
    keep = cv2.dilate(keep, np.ones((5, 5), np.uint8))
    a = cv2.GaussianBlur(keep.astype(np.float32), (7, 7), 0)
    w4 = cv2.imread("/home/claude/gem_e01/est_e01_work_4x.png")
    g4 = cv2.resize(g, (2160, 3840), interpolation=cv2.INTER_CUBIC)
    a4 = cv2.resize(a, (2160, 3840), interpolation=cv2.INTER_LINEAR)[..., None]
    return w4, g4, a4


def pan(u, layers, drift=0.0):
    """u 0..1: the window from DOWNTIME on the corner (bottom right) to the smoking 6th floor (top left), eased;
    drift: the plume rises a little (px at 4x)."""
    import numpy as np, cv2
    w4, g4, a4 = layers
    if drift:
        M = np.float32([[1, 0, 0], [0, 1, -drift]])
        g4 = cv2.warpAffine(g4, M, (2160, 3840), borderMode=cv2.BORDER_REPLICATE)
        a4 = cv2.warpAffine(a4, M, (2160, 3840))[..., None]
    img = (g4 * a4 + w4 * (1 - a4)).astype(np.uint8)
    e = u * u * (3 - 2 * u)
    W, H = 1350, 2400
    x0 = 810 + (0 - 810) * e; y0 = 1440 + (0 - 1440) * e
    crop = img[int(y0):int(y0) + H, int(x0):int(x0) + W]
    return cv2.resize(crop, (1080, 1920), interpolation=cv2.INTER_AREA)


def pan_sheet():
    import numpy as np, cv2
    L = smoke_layer()
    fr = [pan(i / 23, L) for i in range(24)]          # no drift: a moving plume left its window
    tiles = [cv2.resize(f, (180, 320), interpolation=cv2.INTER_AREA) for f in fr[::2]]
    cv2.imwrite("/home/claude/out/e01_establish_pan_sheet_v1.png", np.hstack(tiles))
    cv2.imwrite("/home/claude/out/e01_establish_end_v1.png", fr[-1])
    cv2.imwrite("/home/claude/out/e01_establish_start_v1.png", fr[0])
