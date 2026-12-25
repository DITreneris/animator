"""One Star v32, 3.5 -> 3.5b: the Client's throw, three key poses on our rig (Tomas 21 Dec 17:14, "proceed":
his Gemini throw sequence, frames 1, 3 and 5; 6-8 dropped). The arm is the rig's (canon); only the hand is Gemini's.

  K1 fist by the head      = OS-C3 (pose (-8,0,135,60)), its cut as it is
  K2 wind-up, arm up       = pose (-8,0,165,0), the fist from Tomas's frame 3
  K3 release, open hand    = pose (-8,0,190,0), the open hand from his frame 5; the ball is ours (code), in the air

A Gemini frame's hand moves onto the rig by its watch: Gemini kept the figure's scale (the head lands to the pixel),
so the hand is turned so its forearm lies along the rig's, then its watch set on the rig's watch. The cut keeps the
pixels past the watch strap: the skin part joined to the palm, its outline, and (fist) whatever the fist closes on.

  python3 os32_throw.py   ->  customer-success/gemini32/throw/K*_check.png, throw_sheet.png
"""
import math
import os
import numpy as np
import cairo
import kit
from PIL import Image
from scipy import ndimage

import os32_gemini_work as G

OUT = os.path.join(os.path.dirname(__file__), "..", "customer-success", "gemini32", "throw")
HI = G.HI
CAM = (321.0315689002771, 356.2316928661495, 3.3879621295414686)   # OS-C3's frame: Tomas's frames were painted on it

# measured on Tomas's frames (1152x2048): the watch's centre, a point down the sleeve, the palm's centre, the ball box
KEYS = {
    "K2": dict(src="T3.png", pose=(-8, 0, 165, 0), watch=(1012, 645), sleeve=(1012, 800), palm=(1000, 520),
               fist=True, strap=40, slide=14, watch_on_top=True),
    "K3": dict(src="T5.png", pose=(-8, 0, 190, 0), watch=(812, 580), sleeve=(910, 860), palm=(720, 470),
               fist=False, ball=(590, 320, 705, 450), ball_at=(-6, -40)),
}


def rig_watch(pose):
    """the rig's hand, watch centre and forearm direction in frame pixels (1080x1920)"""
    import os32_set as O, os32_cams as OC, client_ob as CO
    from cand_bc import _d
    x, feet, _ = O.MARKS["client"]
    s = OC.scale("client", feet)
    ds = cairo.ImageSurface(cairo.FORMAT_ARGB32, 4, 4)
    o = CO.client(kit.Ctx(cairo.Context(ds), 0), x, feet, s, pose=pose, face="plain", badge=False)
    hx, hy = o["hands"][1]
    cx, cy, z = CAM
    fr = lambda wx, wy: ((270 + (wx - cx) * z) * HI, (480 + (wy - cy) * z) * HI)
    # elbow in the rig's own coordinates -> world, as client() places them
    bt = CO.SH[1] - 26
    ex_l = CO.SH[0] + _d(pose[2])[0] * CO.LN1
    ey_l = bt + 26 + _d(pose[2])[1] * CO.LN1
    ex, ey = x + (ex_l - 4) * s, feet + ey_l * s
    L = math.hypot(hx - ex, hy - ey)
    ux, uy = (hx - ex) / L, (hy - ey) / L
    wx, wy = hx - ux * (CO.HAND - 8) * s, hy - uy * (CO.HAND - 8) * s
    return fr(hx, hy), fr(wx, wy), (ux, uy), o


def transplant(key):
    p = KEYS[key]
    g = np.asarray(Image.open(os.path.join(OUT, p["src"])).convert("RGB"))
    H, W = g.shape[:2]
    gw = np.array(p["watch"], float); gs = np.array(p["sleeve"], float)
    gu = (gw - gs) / np.linalg.norm(gw - gs)                       # Gemini's forearm, toward the hand
    yy, xx = np.mgrid[0:H, 0:W]
    along = (xx - gw[0]) * gu[0] + (yy - gw[1]) * gu[1]
    sk = g.astype(int)
    skin = (sk[..., 0] > 195) & (sk[..., 1] > 140) & (sk[..., 2] > 100) & (sk[..., 0] - sk[..., 2] > 45) & (along > 30)
    lab, _ = ndimage.label(skin)
    ys_, xs_ = np.nonzero(lab)                                     # the skin part nearest the palm point
    i = np.argmin((xs_ - p["palm"][0]) ** 2 + (ys_ - p["palm"][1]) ** 2)
    assert (xs_[i] - p["palm"][0]) ** 2 + (ys_[i] - p["palm"][1]) ** 2 < 60 ** 2, "no skin near the palm point"
    seed = lab[ys_[i], xs_[i]]
    hand = lab == seed
    if p["fist"]:                                                   # a fist is skin in pieces (fingers over paper):
        hand = skin & ((xx - p["palm"][0]) ** 2 + (yy - p["palm"][1]) ** 2 < 115 ** 2)   # every piece round the palm                                                   # what the fist closes on is the fist's
        from scipy.spatial import ConvexHull
        from PIL import ImageDraw
        ys, xs = np.nonzero(hand)
        hull = ConvexHull(np.c_[xs, ys])
        im_ = Image.new("L", (W, H), 0)
        ImageDraw.Draw(im_).polygon([(int(xs[v]), int(ys[v])) for v in hull.vertices], fill=255)
        hand = np.asarray(im_) > 0
    else:
        hand = ndimage.binary_fill_holes(hand)
    m = ndimage.binary_dilation(hand, iterations=7) & (along > p.get("strap", 22))   # the outline round it, not the strap
    wall = np.median(g[max(0, p["palm"][1] - 260):p["palm"][1] - 180, p["palm"][0] - 40:p["palm"][0] + 40].reshape(-1, 3), 0)
    m &= np.abs(sk - wall).max(axis=2) > 22                          # the wall round the hand is ours, not Gemini's
    if p.get("ball"):
        b = p["ball"]; m[b[1]:b[3], b[0]:b[2]] &= hand[b[1]:b[3], b[0]:b[2]]   # Gemini's ball stays out
    # Gemini px -> work px: scale 1080/1152, turn Gemini's forearm onto the rig's, watch on watch
    (hx, hy), (wx, wy), (ux, uy), o = rig_watch(p["pose"])
    sc = 1080 / 1152
    wx, wy = wx - ux * p.get("slide", 0), wy - uy * p.get("slide", 0)   # (K2: the fist down onto the strap, as K1's)
    a = math.atan2(uy, ux) - math.atan2(gu[1], gu[0])
    ca, sa = math.cos(a) * sc, math.sin(a) * sc
    # forward: out = R*(in - gw) + rw ; PIL wants the inverse
    det = ca * ca + sa * sa
    ia, ib = ca / det, sa / det
    coeffs = (ia, ib, gw[0] - ia * wx - ib * wy, -ib, ia, gw[1] + ib * wx - ia * wy)
    rgba = np.dstack([g, (m * 255).astype(np.uint8)])
    moved = Image.fromarray(rgba, "RGBA").transform((540 * HI, 960 * HI), Image.AFFINE, coeffs, Image.BICUBIC)
    al = np.asarray(moved)[..., 3].astype(np.float32) / 255
    al = ndimage.gaussian_filter(al, 0.8)
    out = np.asarray(moved).copy(); out[..., 3] = (np.clip(al, 0, 1) * 255).astype(np.uint8)
    cut = Image.fromarray(out, "RGBA")
    cut.save(os.path.join(OUT, "%s_cut.png" % key))
    return cut, o


def frame(key):
    """the rig in the key's pose without its hands, the cut on top, the ball (K3: ours, in the air)"""
    import ctm_big_hands as BH
    G.POSES[key] = dict(G.POSES["OS-C3"], pose=KEYS[key]["pose"] if key in KEYS else G.POSES["OS-C3"]["pose"],
                        cam=CAM, prop=None)
    G.POSES[key].pop("_cam", None)
    base, o = G.work(key, OUT, hands=False)
    im = Image.frombuffer("RGBA", (540 * HI, 960 * HI), bytes(base.get_data()), "raw", "BGRA", 0, 1).convert("RGBA")
    cut, _ = transplant(key)
    im.alpha_composite(cut)
    if KEYS[key].get("watch_on_top"):                               # the rig's strap and watch back over the fist's
        (_, _), (wx, wy), (ux, uy), _o = rig_watch(KEYS[key]["pose"])   # cut edge (Gemini drew it over the strap)
        import os32_set as O, os32_cams as OC
        sz = OC.scale("client", O.MARKS["client"][1]) * CAM[2] * HI
        yy, xx = np.mgrid[0:960 * HI, 0:540 * HI]
        al_ = (xx - wx) * ux + (yy - wy) * uy; pe = (xx - wx) * -uy + (yy - wy) * ux
        keep = ((np.abs(al_) < 7.2 * sz) & (np.abs(pe) < 18.5 * sz)) | ((xx - wx) ** 2 + (yy - wy) ** 2 < (11.2 * sz) ** 2)
        b = np.asarray(Image.frombuffer("RGBA", (540 * HI, 960 * HI), bytes(base.get_data()), "raw", "BGRA", 0, 1)).copy()
        b[..., 3] = np.where(keep, 255, 0).astype(np.uint8)
        im.alpha_composite(Image.fromarray(b, "RGBA"))
    left = Image.open(os.path.join(OUT, "..", "OS-C3_cut.png")).convert("RGBA")   # the hanging hand: the same arm
    la = np.asarray(left).copy(); la[:, 540:, 3] = 0                                  # (-8, 0) as OS-C3, its cut
    im.alpha_composite(Image.fromarray(la, "RGBA"))
    if KEYS[key].get("ball_at"):                                    # the ball just left the fingers
        import os32_printout as PO
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 540 * HI, 960 * HI)
        c = cairo.Context(s); c.scale(HI, HI)
        import pt_room as R
        c.save(); R.view(c, *CAM)
        hx, hy = o["hands"][1]
        dx, dy = KEYS[key]["ball_at"]
        import os32_siteplan as SP; SP.ball(c, hx + dx, hy + dy, 7.5)
        c.restore()
        im.alpha_composite(Image.frombuffer("RGBA", (540 * HI, 960 * HI), bytes(s.get_data()), "raw", "BGRA", 0, 1))
    im.save(os.path.join(OUT, "%s_check.png" % key))
    return im


if __name__ == "__main__":
    import canon_enforce
    canon_enforce.setup(edition="2026-12-13")
    k1 = Image.open(os.path.join(OUT, "..", "OS-C3_check.png")).convert("RGB")
    ims = [k1] + [frame(k).convert("RGB") for k in ("K2", "K3")]
    srcs = [Image.open(os.path.join(OUT, n)).convert("RGB") for n in ("T1.png", "T3.png", "T5.png")]
    sh = Image.new("RGB", (540 * 3, 960 * 2 + 480), "white")
    for i, (a, b) in enumerate(zip(srcs, ims)):
        sh.paste(a.resize((540, 960)), (540 * i, 0)); sh.paste(b.resize((540, 960)), (540 * i, 960))
        sh.paste(b.resize((270, 480)), (540 * i + 135, 1920))
    sh.save(os.path.join(OUT, "throw_sheet.png"))
    print("ok")
