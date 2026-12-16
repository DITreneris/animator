"""Coming to the Meeting, office v2: the two new guard poses as black silhouettes before any shot (rules: a gesture that
carries meaning, three variants side by side at 270 px, two cold viewers).

  I  "inspects the machine": the guard behind the desk leans over it (rotation about his feet), hands folded
  R  "a hand behind the machine": the guard behind the desk reaches; his hand goes behind the machine (hidden by it)

  python3 bld_office_sil.py  ->  ../series/bld_office_v2_silhouettes.png
"""
import math
import os

import cairo
import numpy as np
from PIL import Image, ImageDraw, ImageFont

import kit
import rv_board4_act1  # noqa: F401  (its setup: canon_enforce, the rows; the same machine as the board)
import dh_cast as dc
import rv_props2 as p2
import bp_set as bs

GS = 0.581672
MACH = (800, bs.TOP_FRONT - 8, 0.62)          # rv_set_bp.MARKS["machine"]
DESK_TOP = bs.TOP_FRONT
co = dc.co


def reach_pose(target_world, gx, feet, flip, side=1):
    """GUARD_POSE with one arm's hand at a world point (the other folded as the rig's)"""
    m = -1 if flip else 1
    tx = (target_world[0] - gx) / (m * GS)
    ty = (target_world[1] - feet) / GS
    g = list(dc.GUARD_POSE)
    if side == 1:
        g[2], g[3] = dc.ik(co.SH[0], co.BT + 26, tx, ty, co.LN1, co.LN2, 1)
    else:
        g[0], g[1] = dc.ik(-co.SH[0], co.BT + 26, tx, ty, co.LN1, co.LN2, -1)
    return tuple(g)


def guard_lean(k, x, feet, flip, lean_deg=0.0, pose=None, seed=1610, nod=0.0):
    """a bow at the hips: the legs as drawn, everything above the hip turned about the hip (two clipped passes; the
    upper pass overlaps the lower by 14 units so the jacket's hem covers the seam)"""
    c = k.c
    hip = feet + co.HIP * GS
    import rig_nod as RN
    g = lambda: RN.guard(k, x, feet, GS, n=nod, pose=pose, flip=flip, seed=seed)   # n 0: dc.guard itself
    c.save(); c.rectangle(x - 400, hip, 800, 600); c.clip()
    o = g()
    c.restore()
    c.save(); c.translate(x, hip); c.rotate(math.radians(lean_deg)); c.translate(-x, -hip)
    c.rectangle(x - 400, hip - 600, 800, 600 + 14); c.clip()
    g()
    c.restore()
    return o


def desk(k):
    c = k.c
    c.set_source_rgb(0, 0, 0)
    c.rectangle(640, DESK_TOP, 300, 12); c.fill()
    c.rectangle(650, DESK_TOP, 10, 90); c.fill(); c.rectangle(920, DESK_TOP, 10, 90); c.fill()


def tile(draw_back, draw_front=None, cam=(815, 300, 1.8)):
    """one 270 x 480 silhouette tile: the guard behind, then the desk and the machine over him (their real order)"""
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 540, 960)
    k = kit.Ctx(cairo.Context(s), 0)
    # each layer on its own surface (so the guard's pixels under the machine are not lost)
    def one(fn):
        s1 = cairo.ImageSurface(cairo.FORMAT_ARGB32, 540, 960)
        k1 = kit.Ctx(cairo.Context(s1), 0)
        k1.c.translate(270, 480); k1.c.scale(cam[2], cam[2]); k1.c.translate(-cam[0], -cam[1])
        fn(k1); s1.flush()
        return np.ndarray((960, s1.get_stride() // 4, 4), np.uint8, s1.get_data())[:, :540, 3].copy() > 30
    L = [one(draw_back), one(desk), one(lambda k_: p2.machine(k_, *MACH, steam_on=False))]
    im = np.full((960, 540), 255, np.uint8)
    im[L[0]] = 0; im[L[1]] = 150; im[L[2]] = 110
    return Image.fromarray(im).resize((270, 480), Image.LANCZOS)
    c = k.c
    c.translate(270, 480); c.scale(cam[2], cam[2]); c.translate(-cam[0], -cam[1])
    layers = []
    for fn in (draw_back, desk, lambda k_: p2.machine(k_, *MACH, steam_on=False)):
        s.flush()
        before = np.ndarray((960, s.get_stride() // 4, 4), np.uint8, s.get_data())[:, :540, 3].copy()
        fn(k)
        s.flush()
        after = np.ndarray((960, s.get_stride() // 4, 4), np.uint8, s.get_data())[:, :540, 3].copy()
        layers.append(after > 30)
    im = np.full((960, 540), 255, np.uint8)
    im[layers[0]] = 0                     # the guard: black
    im[layers[1]] = 150                   # the desk: grey, over him
    im[layers[2]] = 110                   # the machine: darker grey, over him
    return Image.fromarray(im).resize((270, 480), Image.LANCZOS)


GX, GF = 866, bs.BACK + 2
TARGETS = {"A": (806, MACH[1] - 50), "B": (810, MACH[1] - 112), "C": (830, MACH[1] - 20)}
VARIANTS = [
    ("I1", "inspects: bow 12 deg", lambda k: guard_lean(k, GX, GF, True, -12)),
    ("I2", "inspects: bow 22 deg", lambda k: guard_lean(k, GX, GF, True, -22)),
    ("I3", "inspects: bow 32 deg", lambda k: guard_lean(k, GX, GF, True, -32)),
    ("RA", "reach from a step away: the forearm goes behind the machine's side, the hand hidden", lambda k: dc.guard(
        k, 912, GF, GS, pose=reach_pose(TARGETS["A"], 912, GF, True), flip=True, seed=1610)),
    ("RB", "reach: hand over the top, into it", lambda k: dc.guard(
        k, 856, GF, GS, pose=reach_pose(TARGETS["B"], 856, GF, True), flip=True, seed=1610)),
    ("RC", "reach from a step away, bowing 12 deg", lambda k: guard_lean(
        k, 912, GF, True, -12, pose=reach_pose((TARGETS["A"][0] + 22, TARGETS["A"][1] - 10), 912, GF, True))),
]


def main(out=os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "series", "bld_office_v2_silhouettes.png")):
    tiles = [(vid, txt, tile(fn)) for vid, txt, fn in VARIANTS]
    W = 20 + len(tiles) * 286
    Sh = Image.new("RGB", (W, 560), (255, 255, 255))
    d = ImageDraw.Draw(Sh)
    f = ImageFont.truetype("DejaVuSans-Bold.ttf", 13)
    for i, (vid, txt, im) in enumerate(tiles):
        x0 = 20 + i * 286
        Sh.paste(im, (x0, 40))
        d.text((x0, 530), vid, fill=(0, 0, 0), font=f)
    d.text((20, 12), "office v2 · the guard behind the desk at the coffee machine · silhouettes at 270 px", fill=(0, 0, 0), font=f)
    Sh.save(out)
    for vid, txt, im in tiles:                     # unnamed tiles for the cold viewers
        im.save("/tmp/ctm_sil_%s.png" % vid)
    print("wrote", out)


if __name__ == "__main__":
    main()
