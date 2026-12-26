"""One Star v32, 4.3a (OS-C4) in code (Tomas 21 Dec 20:07, "proceed"): the Client pulls the torn piece out of his
pocket and lifts it into 4.3s (OS-C5). Gemini refused C4 three times; the hand is OS-C5's Gemini hand, its piece
ours (os32_printout.piece7 face="seven"), moved onto the rig's forearm by its watch (os32_throw.transplant's method).

  A  pocket  pose (-8, 0, 30, -70)  the hand at the jacket pocket, the piece's lower half still in it
  B  mid     pose (-8, 0, 30, 150)  lifting
  C  up      = OS-C5 (-8, 0, 140, 50)

One camera for the three: OS-C5's (the 4.3s close-up; 4.3a and 4.3s cut on the same framing).

  python3 os32_c4.py   ->  customer-success/gemini32/batch2/C4_*_check.png, OS-C4_code_sheet.png
"""
import math
import os
import numpy as np
import cairo
import kit
from PIL import Image
from scipy import ndimage

import os32_gemini_work as G
import os32_gemini_batch2 as B

OUT = os.path.join(os.path.dirname(__file__), "..", "customer-success", "gemini32", "batch2")
HI = G.HI
W, H = 540 * HI, 960 * HI
STRAP = 30      # frame px past the watch centre, toward the fingers
WALL = (230, 215, 186)
POCKET = (620, 1326, 840, 1600)   # (x0, y0, x1, y1) frame px: the jacket pocket under the flap
KEYS = {"A": (-8, 0, 30, -70), "B": (-8, 0, 30, 150), "C": (-8, 0, 140, 50)}


def rig_watch(pose, cam):
    """the rig's hand point, watch centre and forearm direction (toward the hand) in frame px, for a camera"""
    import os32_set as O, os32_cams as OC, client_ob as CO
    from cand_bc import _d
    x, feet, _ = O.MARKS["client"]
    s = OC.scale("client", feet)
    ds = cairo.ImageSurface(cairo.FORMAT_ARGB32, 4, 4)
    o = CO.client(kit.Ctx(cairo.Context(ds), 0), x, feet, s, pose=pose, face="plain", badge=False)
    hx, hy = o["hands"][1]
    cx, cy, z = cam
    fr = lambda wx, wy: np.array(((270 + (wx - cx) * z) * HI, (480 + (wy - cy) * z) * HI))
    bt = CO.SH[1] - 26
    ex = x + (CO.SH[0] + _d(pose[2])[0] * CO.LN1 - 4) * s
    ey = feet + (bt + 26 + _d(pose[2])[1] * CO.LN1) * s
    L = math.hypot(hx - ex, hy - ey)
    u = np.array(((hx - ex) / L, (hy - ey) / L))
    w = (hx - u[0] * (CO.HAND - 8) * s, hy - u[1] * (CO.HAND - 8) * s)
    return fr(hx, hy), fr(*w), u, o


def c5_layers(cam):
    """OS-C5's raised hand (its cut, round the raised hand point) and our piece, two RGBA layers in C5's frame"""
    cut = np.asarray(Image.open(os.path.join(OUT, "OS-C5_cut.png")).convert("RGBA")).copy()
    (hx, hy), _, _, o = rig_watch(KEYS["C"], cam)
    yy, xx = np.mgrid[0:H, 0:W]
    cut[..., 3] = np.where((xx - hx) ** 2 + (yy - hy) ** 2 < 230 ** 2, cut[..., 3], 0)   # only the raised hand
    _, w5, u5, _ = rig_watch(KEYS["C"], cam)                       # past the strap: the rig draws its own watch
    along = (xx - w5[0]) * u5[0] + (yy - w5[1]) * u5[1]            # (os32_throw's strap rule)
    cut[..., 3] = np.where(along > STRAP, cut[..., 3], 0)
    wall = np.array(WALL)                                          # Gemini's wall round the fingers is not the hand
    cut[..., 3] = np.where(np.abs(cut[..., :3].astype(int) - wall).max(axis=2) > 26, cut[..., 3], 0)
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)                                       # our piece, as OS-C5's prop
    c = cairo.Context(s); c.scale(HI, HI)
    import pt_room as R
    c.save(); R.view(c, *cam)
    B.p_piece(kit.Ctx(c, 0), {"hands": o["hands"]})
    c.restore()
    piece = Image.frombuffer("RGBA", (W, H), bytes(s.get_data()), "raw", "BGRA", 0, 1).convert("RGBA")
    return piece, Image.fromarray(cut, "RGBA")


def moved(lay, cam, pose):
    """C5's layer turned so its forearm lies along the pose's, its watch on the pose's watch"""
    _, w5, u5, _ = rig_watch(KEYS["C"], cam)
    _, wt, ut, _ = rig_watch(pose, cam)
    a = math.atan2(ut[1], ut[0]) - math.atan2(u5[1], u5[0])
    ca, sa = math.cos(a), math.sin(a)
    # out = R (in - w5) + wt  ->  in = R^-1 (out - wt) + w5
    coeffs = (ca, sa, w5[0] - ca * wt[0] - sa * wt[1], -sa, ca, w5[1] + sa * wt[0] - ca * wt[1])
    return lay.transform((W, H), Image.AFFINE, coeffs, Image.BICUBIC)


def frame(key, cam, lay):
    pid = "OS-C4_" + key
    G.POSES[pid] = dict(G.POSES["OS-C5"], pose=KEYS[key], cam=cam, prop=None)
    G.POSES[pid].pop("_cam", None)
    base, o = G.work(pid, OUT, hands=False)
    im = Image.frombuffer("RGBA", (W, H), bytes(base.get_data()), "raw", "BGRA", 0, 1).convert("RGBA")
    left = np.asarray(Image.open(os.path.join(OUT, "OS-C5_cut.png")).convert("RGBA")).copy()   # the hanging hand:
    (hx, hy), _, _, _ = rig_watch(KEYS["C"], cam)                                               # OS-C5's, the same arm
    yy, xx = np.mgrid[0:H, 0:W]
    left[..., 3] = np.where((xx - hx) ** 2 + (yy - hy) ** 2 < 230 ** 2, 0, left[..., 3])
    im.alpha_composite(Image.fromarray(left, "RGBA"))
    piece, hand = lay
    if key != "C":
        piece, hand = moved(piece, cam, KEYS[key]), moved(hand, cam, KEYS[key])
    if key == "A" and POCKET:                        # the piece's part below the flap's top edge is in the pocket
        pa = np.asarray(piece).copy()
        x0, y0, x1, y1 = POCKET
        pa[y0:y1, x0:x1, 3] = 0
        piece = Image.fromarray(pa, "RGBA")
    im.alpha_composite(piece); im.alpha_composite(hand)
    im.save(os.path.join(OUT, "OS-C4_%s_check.png" % key))
    return im


if __name__ == "__main__":
    import canon_enforce
    canon_enforce.setup(edition="2026-12-13")
    B.install()
    G.work("OS-C5", OUT, hands=False)
    cam = G.POSES["OS-C5"]["_cam"]
    lay = c5_layers(cam)
    ims = [frame(k, cam, lay).convert("RGB") for k in ("A", "B", "C")]
    sh = Image.new("RGB", (540 * 3, 960 + 480), "white")
    for i, im in enumerate(ims):
        sh.paste(im.resize((540, 960)), (540 * i, 0)); sh.paste(im.resize((270, 480)), (540 * i + 135, 960))
    sh.save(os.path.join(OUT, "OS-C4_code_sheet.png"))
    print("ok", cam)
