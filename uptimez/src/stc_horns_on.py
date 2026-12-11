"""Don puts the horns on: three silhouettes at film size for the cold viewers (hand jobs table, 10 Dec).
A: both fists at the band's ends by his temples; B: the band held in front of his chest; C: one fist at the band's end.
Usage: python3 stc_horns_on.py OUT_SIL.png OUT_COLOUR.png"""
import sys
import cairo
import numpy as np
from PIL import Image, ImageDraw
import stc_loop as L                                      # first: its hands set-up
import kit
import canon_hands
import hands_lr
import don_v4 as dv
from stc_horns import horns

S5 = L.S5
H = kit.PEOPLE["DON"]["h"]
SH_Y = -300 * H + 92                                      # his shoulder, in his units
HEAD_Y = -300 * H + 78 - 44                               # his head's centre


def pose(name, left, right):
    """left/right: (x, y) targets in his units, or None (hanging)."""
    a = kit.ARM_POSES["stand"]
    out = list(a)
    for side, tgt in ((-1, left), (1, right)):
        if tgt is None:
            continue
        if ELBOW_OUT[0]:                                  # elbows out to the sides (canon arm_ik "out")
            import math as _m
            sh = (side * 40, SH_Y)
            (ex, ey), (hx, hy) = canon_hands.arm_ik(sh, tgt, 48, 48, elbow="out", side=side)
            a1 = _m.degrees(_m.atan2(ex - sh[0], ey - sh[1])); a2 = (_m.degrees(_m.atan2(hx - ex, hy - ey)) - a1 + 180) % 360 - 180
            p = (a1, a2, a1, a2)
        else:
            L.reach_pose("_t", "DON", side, *tgt)
            p = kit.ARM_POSES["_t"]
        if side < 0:
            out[0], out[1] = p[0], p[1]
        else:
            out[2], out[3] = p[2], p[3]
    kit.ARM_POSES[name] = tuple(out)
    return name


VARIANTS = {
    "A": dict(left=(-50, -318), right=(50, -318), band="head", hands=("fist", "fist")),
    "B": dict(left=(-52, -170), right=(52, -170), band="chest", hands=("fist", "fist")),   # the band's ends in his fists
    "C": dict(left=None, right=(50, -318), band="head", hands=("quiet", "fist")),
}


ELBOW_OUT = [False]


def draw(k, x, feet, v):
    cfg = VARIANTS[v]
    ELBOW_OUT[0] = (v == "B")
    hands_lr.frame(cut=True); hands_lr.figure()
    with canon_hands.people(left=cfg["hands"][0], right=cfg["hands"][1]):
        o = dv.don(k, x, feet, S5, pose("_on" + v, cfg["left"], cfg["right"]), "neutral", look=(0, 0.1))
    if cfg["band"] == "head":
        horns(k, o["head"], S5)
    else:
        c = k.c
        hx, hy = o["head"]
        horns(k, (hx, hy + (-170 + 16 - HEAD_Y) * S5), S5)   # held low at his chest: the band's ends (+-52, -16) in his fists
    return o


def main(sil_out, col_out):
    tiles_s, tiles_c = [], []
    for v in "ABC":
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 540, 960)
        c = cairo.Context(s); k = kit.Ctx(c, 0)
        draw(k, 270, 900, v)
        a = np.frombuffer(s.get_data(), np.uint8).reshape(960, 540, 4)
        sil = Image.fromarray(np.where(a[:, :, 3] > 120, 0, 255).astype(np.uint8)).convert("RGB")
        s.write_to_png("/tmp/stc/_on.png")
        col = Image.new("RGB", (540, 960), "white"); im = Image.open("/tmp/stc/_on.png"); col.paste(im, (0, 0), im)
        tiles_s.append(sil.crop((0, 120, 540, 960)).resize((270, 420), Image.LANCZOS))
        tiles_c.append(col.crop((0, 120, 540, 960)).resize((270, 420), Image.LANCZOS))
    for tiles, out in ((tiles_s, sil_out), (tiles_c, col_out)):
        sheet = Image.new("RGB", (3 * 290, 450), "white"); d = ImageDraw.Draw(sheet)
        for i, t in enumerate(tiles):
            sheet.paste(t, (i * 290, 26)); d.text((i * 290 + 4, 6), "ABC"[i], fill="black")
        sheet.save(out)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])


# ------------------------------------------------------------------ test 2 (10 Dec): the pair, passed by both viewers
NEAR = (98, -246)                                         # his fist at the band's near end, out to his side
BAND_C = (150, -230)                                      # the band's centre (its ends +-52, 16 above it)


def pair(sil_out, col_out):
    """1: the band held out to his side in one fist, the other arm hanging; 2: the horns on, both arms hanging."""
    import don_v4 as dv_
    tiles_s, tiles_c = [], []
    for step in (1, 2):
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 540, 960); k = kit.Ctx(cairo.Context(s), 0)
        hands_lr.frame(cut=True); hands_lr.figure()
        if step == 1:
            name = pose("_show", None, NEAR)
            with canon_hands.people(left="quiet", right="fist"):
                o = dv_.don(k, 240, 900, S5, name, "neutral", look=(0.6, -0.2))
            hx, hy = o["head"]
            horns(k, (hx + BAND_C[0] * S5, hy + (BAND_C[1] - HEAD_Y) * S5), S5)
        else:
            with canon_hands.people():
                o = dv_.don(k, 240, 900, S5, "stand", "neutral", look=(0, 0.1), chin=1)
            horns(k, o["head"], S5)
        a = np.frombuffer(s.get_data(), np.uint8).reshape(960, 540, 4)
        tiles_s.append(Image.fromarray(np.where(a[:, :, 3] > 120, 0, 255).astype(np.uint8)).convert("RGB").crop((0, 120, 540, 960)).resize((270, 420), Image.LANCZOS))
        s.write_to_png("/tmp/stc/_p.png"); im = Image.open("/tmp/stc/_p.png"); bg = Image.new("RGB", (540, 960), "white"); bg.paste(im, (0, 0), im)
        tiles_c.append(bg.crop((0, 120, 540, 960)).resize((270, 420), Image.LANCZOS))
    for tiles, out in ((tiles_s, sil_out), (tiles_c, col_out)):
        sh = Image.new("RGB", (2 * 290, 450), "white"); d = ImageDraw.Draw(sh)
        for i, t in enumerate(tiles):
            sh.paste(t, (i * 290, 26)); d.text((i * 290 + 4, 6), "%d" % (i + 1), fill="black")
        sh.save(out)
