"""The nod rig's sheet: a guard at rest and nodding, three depths (rig units 6 / 10 / 14), head and shoulders at the
office's medium (D') size, shown at 270 px; plus a strip of one nod in time (rig_nod.depth).

  python3 bld_nod_sheet.py  ->  ../series/bld_nod_v1_sheet.png  (and unnamed pairs /tmp/ctm_nod_X.png for the viewers)
"""
import os

import cairo
from PIL import Image, ImageDraw, ImageFont

import rv_board4_act1  # noqa: F401  (the board's setup: canon hands)
import kit
import rig_nod as RN

GS = 0.581672
Z = 1.82                                   # the office's D' zoom
DEPTHS = {"X": (6.0, 0.0), "Y": (6.0, 9.0), "Z": (10.0, 14.0)}   # (head drop, face slide) in rig units


def frame(n, dd, flip=False):
    drop, face = dd
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 540, 540)
    c = cairo.Context(s); c.set_source_rgb(0.33, 0.37, 0.46); c.paint()
    k = kit.Ctx(c, 0)
    c.translate(270, 640); c.scale(Z, Z)
    RN.guard(k, 0, 0, GS, n=n, drop=drop, face=face, flip=flip, seed=1610)
    s.flush()
    from rv_night_bp import _png
    im = _png(s) if s.get_height() == 960 else Image.frombuffer("RGBA", (540, 540), bytes(s.get_data()), "raw",
                                                                    "BGRA", 0, 1).convert("RGB")
    return im.resize((270, 270), Image.LANCZOS)


def main(out=os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "series", "bld_nod_v1_sheet.png")):
    f = ImageFont.truetype("DejaVuSans-Bold.ttf", 13); fs = ImageFont.truetype("DejaVuSans.ttf", 11)
    W = 20 + 3 * 290
    sh = Image.new("RGB", (W, 40 + 2 * 290 + 40 + 150 + 30), (246, 244, 238))
    d = ImageDraw.Draw(sh)
    d.text((20, 12), "the nod rig (rig_nod): rest over nod: X head only, Y head + face, Z deeper, at 270 px; the head drops at the neck, no tilt",
           fill=(0, 0, 0), font=f)
    for i, (vid, drop) in enumerate(DEPTHS.items()):
        x0 = 20 + i * 290
        a, b = frame(0, drop), frame(1, drop)
        sh.paste(a, (x0, 40)); sh.paste(b, (x0, 40 + 290))
        d.text((x0, 40 + 2 * 290 - 14), "%s · head %d, face %d units" % (vid, drop[0], drop[1]), fill=(0, 0, 0), font=fs)
        pair = Image.new("RGB", (560, 270), (255, 255, 255)); pair.paste(a, (0, 0)); pair.paste(b, (290, 0))
        pair.save("/tmp/ctm_nod_%s.png" % vid)
    # one nod in time, depth Y: 10 frames at 30 fps from t0
    y0 = 40 + 2 * 290 + 20
    d.text((20, y0), "one nod in time (depth Y, rig_nod.depth: down 0.14 s, hold 0.10, up 0.24), every 2nd frame at 30 fps",
           fill=(0, 0, 0), font=fs)
    for j in range(10):
        t = j * 2 / 30.0
        n = RN.depth(t, 0.0)
        im = frame(n, DEPTHS["Y"]).resize((86, 86), Image.LANCZOS)
        sh.paste(im, (20 + j * 88, y0 + 20))
        d.text((20 + j * 88, y0 + 110), "%.2f s n %.2f" % (t, n), fill=(60, 60, 60), font=fs)
    sh.save(out)
    print("wrote", out)


if __name__ == "__main__":
    main()
