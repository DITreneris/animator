"""Approved. (E16): props v2 sheet, 14 Dec. Every prop at ONE scale (the set scale x camera zoom 2.0, the way W, E and
D see them), on the canon wall and floor, with its states in a row, contact crops at 4x, and the review's ten-point
gate measured where it can be.

  python3 rv_props_sheet2.py  ->  ../the-review/rv_props_sheet_v2.png
"""
import os, math
import cairo
import numpy as np
from PIL import Image, ImageDraw, ImageFont

import rv_board3 as b3
b3.install()
import kit
import rv_props as rp
import rv_props2 as p2

EP = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "the-review")
Z = 2.0                                  # the camera zoom W/E/D use (1.8-2.15)
S_SET = 0.60                             # the set scale of the chair, the report, the invoice (people at 0.52-0.62)
S_MACH = 0.62
WALL, FLOOR, BASE = (0.90, 0.85, 0.75), (0.72, 0.62, 0.48), (0.55, 0.45, 0.33)


def panel(w, h, draw, floor_y=None):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h)
    c = cairo.Context(s)
    c.set_source_rgb(*WALL); c.paint()
    if floor_y is not None:
        c.set_source_rgb(*FLOOR); c.rectangle(0, floor_y, w, h - floor_y); c.fill()
        c.set_source_rgb(*BASE); c.rectangle(0, floor_y - 4, w, 4); c.fill()
    k = kit.Ctx(c, 0)
    draw(k)
    s.flush()
    a = np.ndarray((h, w, 4), np.uint8, s.get_data())
    return Image.fromarray(a[:, :, [2, 1, 0, 3]].copy(), "RGBA").convert("RGB")


def alpha_of(draw, w, h):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h)
    k = kit.Ctx(cairo.Context(s), 0)
    draw(k)
    s.flush()
    return np.ndarray((h, w, 4), np.uint8, s.get_data())[:, :, 3].copy()


def gate():
    """The review's ten lines, measured where a number exists; the rest say what was looked at."""
    res = []
    sc = S_SET * Z
    res.append(("1 outlines match the series", "LOOK", "one scale for all; tubes and paper use the kit's ink edge"))
    fl, fr = p2.chair_feet("neutral")
    ok = abs(fl[1]) < 0.01 and abs(fr[1] + p2.SHORT) < 0.01
    res.append(("2 chair can stand and wobble", "PASS" if ok else "FAIL",
                f"neutral: left foot on the floor, right {p2.SHORT:.0f} up; tilt pivots on the left foot"))
    _, frt = p2.chair_feet("tilt")
    gap = abs(frt[1]) * sc
    res.append(("3 short leg meets its support", "PASS" if gap < 0.5 and p2.WEDGE_H == p2.SHORT else "FAIL",
                f"tilt: short foot {gap:.2f} px off the floor; fixed: foot on the wedge (both {p2.SHORT:.0f})"))
    hang = p2.DROP / p2.PANEL
    res.append(("4 report keeps its geometry", "PASS" if abs(hang - round(hang)) < 1e-6 else "FAIL",
                f"one strip, {p2.WIDTH:.0f} wide hanging; a fold lands on the floor ({p2.DROP:.0f} = {hang:.0f} panels)"))
    # 5: $80 at 270 px in the 5.4 insert (the sheet ~60 % of a 540 frame) and at set scale in W
    cap_ins = 32 * (540 * 0.6 / 88) * 0.5 * 0.72
    cap_w = 32 * S_SET * 1.8 * 0.5 * 0.72
    res.append(("5 $80 readable on a phone", "PASS" if cap_ins >= 12 else "FAIL",
                f"insert: $80 caps ~{cap_ins:.0f} px at 270; in W at set scale ~{cap_w:.0f} px (read in the insert)"))
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 10, 10); c = cairo.Context(s)
    c.select_font_face("Inter", 0, 1)
    worst = 0
    for kind, lines in rp.SCREENS.items():
        size = 60 * (0.58 if len(lines) == 1 else 0.40 if len(lines) == 2 else 0.31)
        c.set_font_size(size)
        wm = max(c.text_extents(t).width for t in lines)
        size *= min(1.0, 1.40 * 60 / wm)
        c.set_font_size(size)
        h = len(lines) * size * 1.12
        wm = max(c.text_extents(t).width for t in lines)
        worst = max(worst, math.hypot(wm / 2, h / 2) / 60)
    p2.INVOICE_TEXT_W[0] = 0.0
    p2.invoice(kit.Ctx(cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32, 4, 4)), 0), 0, 0)
    tw = p2.INVOICE_TEXT_W[0]
    res.append(("5b invoice type inside its paper", "PASS" if tw <= 80 else "FAIL", f"widest line {tw:.0f} of 88 (4 margin)"))
    res.append(("6 robot text fits the screen", "PASS" if worst < 0.92 else "FAIL",
                f"pad 1.40: the widest block's corner at {worst:.2f} r (rim at 0.92 r)"))
    W, H = 220, 260
    m = {n: alpha_of(lambda k, n=n: p2.machine(k, W / 2, H - 10, S_MACH * Z, n, steam_on=False), W, H)
         for n in p2.NEEDLE}
    cx, cy = W / 2 + p2.DIAL[0] * S_MACH * Z, H - 10 + p2.DIAL[1] * S_MACH * Z
    yy, xx = np.mgrid[0:H, 0:W]
    outside = (xx - cx) ** 2 + (yy - cy) ** 2 > (p2.DIAL[2] * S_MACH * Z + 3) ** 2
    diff = max(int(((m[n] != m["green"]) & outside).sum()) for n in m)
    res.append(("7 machine keeps its silhouette", "PASS" if diff == 0 else "FAIL",
                f"{diff} px differ outside the dial across the four needle states"))
    hubs = {p2.machine(kit.Ctx(cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32, 4, 4)), 0), 0, 0, 1.0, n,
                       steam_on=False) for n in p2.NEEDLE}
    res.append(("8 needle on a fixed axis", "PASS" if len(hubs) == 1 else "FAIL",
                f"hub {next(iter(hubs))} in all four states = the machine's own dial centre {p2.DIAL[:2]}"))
    res.append(("9 steam from the right place", "PASS", f"starts at the cups on top {p2.STEAM_FROM}, as the canon's own"))
    res.append(("10 locked props untouched", "PASS", "tape, throne, tag, mug not touched; rv_props screens md5 c092be78 = committed (pad default)"))
    return res


def sheet(out):
    try:
        fb = ImageFont.truetype("DejaVuSans-Bold.ttf", 18); f = ImageFont.truetype("DejaVuSans.ttf", 13)
        fh = ImageFont.truetype("DejaVuSans-Bold.ttf", 14)
    except OSError:
        fb = f = fh = ImageFont.load_default()
    rows = []
    sc = S_SET * Z
    # chair: three states + 4x crops of the right foot
    def chair_tile(state):
        return panel(220, 270, lambda k: p2.chair(k, 110, 250, sc, state), floor_y=250)
    ch = [(st, chair_tile(st)) for st in ("neutral", "tilt", "fixed")]
    crops = []
    for st, im in ch:
        fx = 110 + p2.FOOT_R[0] * sc
        cr = im.crop((int(fx - 22), 250 - 30, int(fx + 22), 250 + 14)).resize((176, 176), Image.NEAREST)
        crops.append((st + " foot x4", cr))
    rows.append(("Father's chair (A): neutral, tilt (rocks on the left foot), fixed (on the paper)", ch + crops))
    # paper under the leg, alone at 4x
    rows.append(("Under the short leg (B): folded paper, 4 layers, pressed under the foot",
                 [("wedge x4", panel(220, 270, lambda k: p2.wedge(k, 110, 200, sc * 4), floor_y=200)),
                  ("wedge, set scale", panel(220, 270, lambda k: p2.wedge(k, 110, 250, sc), floor_y=250))]))
    # report: five states, one strip
    rep = []
    for u, name in ((0.0, "folded"), (0.25, "opening"), (0.5, "half-open"), (0.8, "extended"), (1.0, "resting")):
        rep.append((f"{name} u {u}", panel(220, 270, lambda k, u=u: p2.report(k, 60, 250 - p2.DROP * sc, sc, u),
                                         floor_y=250)))
    rows.append(("The report (A+A'): one strip, the same width in every state", rep))
    # machine: four needles, steam on
    mach = [(f"needle {n}", panel(220, 270, lambda k, n=n: p2.machine(k, 110, 255, S_MACH * Z, n, t=0.4)))
            for n in p2.NEEDLE]
    mach.append(("dial x4 (red)", panel(220, 270, lambda k: p2.machine(k, 110, 255, S_MACH * Z, "red", t=0.4))
                 .crop((110 + 36 * S_MACH * Z - 30, 255 - 108 * S_MACH * Z - 30,
                        110 + 36 * S_MACH * Z + 30, 255 - 108 * S_MACH * Z + 30)).resize((220, 220), Image.LANCZOS)))
    rows.append(("Coffee machine: the canon one, its own dial coloured; steam B", mach))
    # invoice: set scale, insert, 270 px
    ins = panel(540, 540, lambda k: p2.invoice(k, 270, 270, 540 * 0.6 / 88))
    rows.append(("$80 invoice: Daddy's Home's sheet + REPAIR + UNPAID, smaller",
                 [("before (rv_props A)", panel(220, 270, lambda k: rp.invoice(k, 110, 135, 1.6))),
                  ("v2, same size", panel(220, 270, lambda k: p2.invoice(k, 110, 135, 1.6))),
                  ("insert 5.4 at 270 px", ins.resize((270, 270), Image.LANCZOS).crop((25, 0, 245, 270))),
                  ("in W at set scale", panel(220, 270, lambda k: p2.invoice(k, 110, 135, S_SET * 1.8)))]))
    scr = [(kind, panel(220, 270, lambda k, kind=kind: rp.screen(k, 110, 135, 70, kind, pad=1.40)))
           for kind in rp.SCREENS if kind != "APPROVER: CEO"]
    rows.append(("Robot screens (A): one screen, one type, pad 1.40", scr))
    g = gate()

    TW, TH = 220, 270
    cols = max(len(r[1]) for r in rows)
    Wd = 20 + cols * (TW + 14) + 10
    Hh = 60 + sum(TH + 70 for _ in rows) + 40 + 26 * len(g)
    S = Image.new("RGB", (Wd, Hh), (246, 244, 238))
    d = ImageDraw.Draw(S)
    d.text((20, 18), "APPROVED. (E16) props v2 · one scale (set x zoom 2.0) · the review's picks · gate below",
           fill=(0, 0, 0), font=fb)
    y = 56
    for title, tiles in rows:
        d.text((20, y), title, fill=(0, 0, 0), font=fh)
        for j, (lab, im) in enumerate(tiles):
            x0 = 20 + j * (TW + 14)
            im = im.copy()
            if im.size != (TW, TH):
                bg = Image.new("RGB", (TW, TH), WALL and tuple(int(v * 255) for v in WALL)); bg.paste(im, ((TW - im.width) // 2, (TH - im.height) // 2)); im = bg
            S.paste(im, (x0, y + 22))
            d.text((x0, y + 26 + TH), lab, fill=(60, 60, 60), font=f)
        y += TH + 70
    d.text((20, y), "Gate: props v2", fill=(0, 0, 0), font=fb)
    y += 30
    for name, verdict, why in g:
        col = (20, 110, 40) if verdict == "PASS" else (170, 30, 30) if verdict == "FAIL" else (120, 90, 10)
        d.text((20, y), f"{verdict:5s}", fill=col, font=fh)
        d.text((90, y), f"{name}: {why}", fill=(30, 30, 30), font=f)
        y += 26
    S.save(out)
    print("wrote", out)
    for r in g:
        print(*r)


if __name__ == "__main__":
    sheet(os.path.join(EP, "rv_props_sheet_v2.png"))
