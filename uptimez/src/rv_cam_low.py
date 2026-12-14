"""Approved. (E16): camera LL, the low camera for 1.4a (Father's entrance), 14 Dec. Tomas: "daryk mažesnę kamerą
žemą" (lesson 6, docs/lessons.md 491: "a low angle for power"). In the flat canon room a low camera is a closer frame
whose centre sits low: the floor line rises toward the frame's middle, Father's head goes up near the title band, Don
on the floor is the foreground. Two framings on one sheet; the night grade and props v2 as the other cameras.
  python3 rv_cam_low.py  ->  ../the-review/rv_cam_LL_v1.png
"""
import os
import cairo
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import rv_night_bp as N            # installs rv_board3, the night, props v2
import rv_set_bp as S
import kit
import canon_hands

EP = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "the-review")
FATHER = (470, 480)                 # over Don's head and chest, one step behind him (Don's floor mark 560, 528)
DON = (560, 528)
CAMS = {"LL-a": (505, 425, 2.00), "LL-b": (520, 415, 1.85)}


def frame(name):
    cam = CAMS[name]
    S.PROPS_V2[0] = True; N.V2[0] = True
    try:
        base = N.night(cam)
    finally:
        S.PROPS_V2[0] = False; N.V2[0] = False
    boxes, sil = {}, np.zeros((960, 540), bool)
    for who, fn in (("Father", S._father(*FATHER, look=(0.6, 1.0))), ("Don", S._don_floor(*DON))):
        one = cairo.ImageSurface(cairo.FORMAT_ARGB32, 540, 960)
        k = kit.Ctx(cairo.Context(one), 0)
        k.c.save(); S.R.view(k.c, *cam)
        with canon_hands.people():
            fn(k)
        k.c.restore(); one.flush()
        a = np.ndarray((960, one.get_stride() // 4, 4), np.uint8, one.get_data())[:, :540, 3] > 20
        ys, xs = np.nonzero(a)
        if len(xs):
            boxes[who] = (int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max()))
        sil |= a
    base.flush()
    img = np.ndarray((960, base.get_stride() // 4, 4), np.uint8, base.get_data())[:, :540, :]
    img[sil, 0], img[sil, 1], img[sil, 2] = 196, 186, 180          # BGR: a light silhouette on the night room
    base.mark_dirty()
    faults = []
    for who, (x0, y0, x1, y1) in boxes.items():
        if x0 <= 1 or x1 >= 538:
            faults.append("%s cut at the %s edge" % (who, "left" if x0 <= 1 else "right"))
        if y0 < 0.05 * 960:
            faults.append("%s headroom %d px" % (who, y0))
    fy = boxes["Father"][1]
    note = "Father's head top y %d, his height %d px (%.0f %% of the frame)" % (
        fy, boxes["Father"][3] - fy, 100.0 * (boxes["Father"][3] - fy) / 960)
    a = np.ndarray((960, base.get_stride() // 4, 4), np.uint8, base.get_data())[:, :540, :]
    return Image.fromarray(a[:, :, [2, 1, 0]].copy(), "RGB"), boxes, faults, note


def sheet(out):
    tiles = [(n,) + frame(n) for n in CAMS]
    L = S.CAMS_V3["L"][0]
    tw, th = 405, 720
    Sh = Image.new("RGB", (20 + 3 * (tw + 20), 60 + th + 120), (246, 244, 238))
    d = ImageDraw.Draw(Sh)
    fb = ImageFont.truetype("DejaVuSans-Bold.ttf", 18); f = ImageFont.truetype("DejaVuSans.ttf", 13)
    d.text((20, 18), "APPROVED. (E16) camera LL v1 · 1.4a Father's entrance, low · night · the cast as light silhouettes",
           fill=(0, 0, 0), font=fb)
    S.PROPS_V2[0] = True; N.V2[0] = True
    try:
        ref = N._png(N.night(L))
    finally:
        S.PROPS_V2[0] = False; N.V2[0] = False
    items = [("L (v3, for comparison) %s" % (L,), ref, [], "")] + [("%s %s" % (n, CAMS[n]), im, fl, nt)
                                                                   for n, im, bx, fl, nt in tiles]
    for i, (lab, im, fl, nt) in enumerate(items):
        x0 = 20 + i * (tw + 20)
        Sh.paste(im.resize((tw, th), Image.LANCZOS), (x0, 56))
        d.text((x0, 56 + th + 8), lab, fill=(0, 0, 0), font=fb if i else f)
        d.text((x0, 56 + th + 34), nt, fill=(60, 60, 60), font=f)
        d.text((x0, 56 + th + 54), "; ".join(fl) or ("clean edges, headroom" if i else ""),
               fill=(170, 30, 30) if fl else (20, 110, 40), font=f)
    Sh.save(out)
    for n, im, bx, fl, nt in tiles:
        im.save("/tmp/rv_LL_%s.png" % n)
        print(n, CAMS[n], bx, fl, nt)


if __name__ == "__main__":
    sheet(os.path.join(EP, "rv_cam_LL_v1.png"))
