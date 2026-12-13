"""Day One v4, STILLS ONLY (no animation yet): the new 0:01 gag and the loop join, with the CANON Sofía
(sofia_v4.py, the office look) and the CANON coffee machine (dh_props.coffee_machine, the front desk's).
Don, Pam and the robot are still the film's own drawings here.

Gag A (Tomas, 9 Dec): Sofía presses a button, the machine's own steam wand whips out and flicks her hoop
earring. No new part is added to the machine. The join sits in the middle of the wand's swing: the film's
last frame is frame 0.

Framing of the join: x 85.5..257.5 of the set. One eye, the hoop, her pressing arm and the machine's
panel stay in; her badge stays out (the DAY 1 sticker at 9:00 and the staff badge at 17:00 both begin at
x 261, and they are the one thing on her that differs between the two ends).

Usage: python3 day1_v4_canon_stills.py [out_dir]   ->  day1_v4_canon_stills.png
"""
import math
import os
import sys
import cairo
import numpy as np
import kit
import sofia_v4 as s4
import dh_props
import day1_kit as dk
import day1_sb_v3 as sb
import day1_anim_v2 as av2
from kit import Ctx, grain, INK

JOIN_CAM = (171.5, 658, 540 / 172)
WIDE_CAM = (200, 700, 1.75)
MX, MS = 108, 1.0                         # the machine's foot on the counter, and its scale
PIVOT = (MX + 46 * MS, sb.COUNTER - 88 * MS)          # where the wand leaves the body
WAND = 55 * MS
HOOP = (sb.SOF_A[0] - 48, sb.SOF_A[1] - 300 * s4.H + 78 - 44 + 26 + s4.HOOP_R)   # her screen-left hoop
A_REST = math.atan2(52, -6)               # the canon wand at rest: almost straight down
A_HIT = math.atan2(HOOP[1] + 3 - PIVOT[1], HOOP[0] - s4.HOOP_R - PIVOT[0])
PRESS = (-97, 12, 8, 0)                   # her arm to the right-hand button


def wand(k, p):
    """The canon steam wand (ink 5, steel 2.6, a slight bow), swung about its top. p: 0 rest .. 1 the flick."""
    c = k.c
    a = A_REST + (A_HIT - A_REST) * p
    tx, ty = PIVOT[0] + math.cos(a) * WAND, PIVOT[1] + math.sin(a) * WAND
    nx, ny = -math.sin(a), math.cos(a)
    bow = 7 * (1 - p)
    c1 = (PIVOT[0] + (tx - PIVOT[0]) * 0.35 - nx * bow, PIVOT[1] + (ty - PIVOT[1]) * 0.35 - ny * bow)
    c2 = (PIVOT[0] + (tx - PIVOT[0]) * 0.7 - nx * bow, PIVOT[1] + (ty - PIVOT[1]) * 0.7 - ny * bow)
    for col, lw in ((INK, 5 * MS), (dh_props.STEEL, 2.6 * MS)):
        c.set_source_rgb(*col); c.set_line_width(lw); c.set_line_cap(1)
        c.move_to(*PIVOT); c.curve_to(c1[0], c1[1], c2[0], c2[1], tx, ty); c.stroke()
    return tx, ty


def machine(k, x, y, s=1.0, state="waiting", pour=0.0, overflow=0.0, **kw):
    """Stands in for day1_kit.coffee_maker: the canon machine. waiting = the taped note; approved = it runs."""
    dh_props.WAND[0] = False
    dh_props.NOTE[0] = ("WAITING FOR", "APPROVAL", 10.5)
    try:
        dh_props.coffee_machine(k, MX, y, MS, "ok" if state == "approved" else "broken", t=0.0)
    finally:
        dh_props.WAND[0] = True
        dh_props.NOTE[0] = ("OUT OF", "ORDER", 13.5)


def join_state(evening):
    """evening=False: built from 9:00 (frame 0). evening=True: built from the 17:00 state the film ends in
    (staff badge, Don and the robot in their 17:00 places), the machine waiting again, the light back to morning."""
    s = dict(sb.state(24.9 if evening else 0.45))
    s.update(sof=sb.SOF_A, sof_pose="press", sof_face="neutral", sof_look=(-1, 0.35), cm="waiting", pour=0.0,
             overflow=0.0, pressed=False, sof_mug=False)
    s.update(sof_named="press", sof_lag=(0, 0), don_mouth="", sof_mouth="", sof_blink=False, stream=False, rob_talk=0.0)
    return s


def draw(k, st, cam, p, hit=False):
    c = k.c
    st = dict(st)
    if hit:
        st.update(sof_face="surprised", sof_lag=(4, 0), sof_look=(-1, 0.2))
        s4.HOOP_KICK[0] = (11, -5)                         # swung about its hook, about 50 degrees
    old = av2.sf, dk.coffee_maker, s4.POSES["press"]
    av2.sf, dk.coffee_maker, s4.POSES["press"] = s4, machine, PRESS
    c.save()
    c.translate(270, 480); c.scale(cam[2], cam[2]); c.translate(-cam[0], -cam[1])
    try:
        av2.world(k, st)
    finally:
        av2.sf, dk.coffee_maker, s4.POSES["press"] = old
        s4.HOOP_KICK[0] = None
    tip = wand(k, p)
    if hit:                                                # three short rays, outside the hoop, on the wall side
        c.set_source_rgb(*INK); c.set_line_width(2.4); c.set_line_cap(1)
        for a in (-2.5, -2.0, -1.5):
            c.move_to(tip[0] + math.cos(a) * 9, tip[1] + math.sin(a) * 9)
            c.line_to(tip[0] + math.cos(a) * 19, tip[1] + math.sin(a) * 19); c.stroke()
    c.restore()
    g = cairo.RadialGradient(270, 470, 300, 270, 470, 640)
    g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0.15, 0.08, 0.02, 0.14)
    c.set_source(g); c.paint()


def still(st, cam, p, hit=False, scale=1.0):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, int(540 * scale), int(960 * scale))
    c = cairo.Context(surf)
    c.set_source_rgb(1, 1, 1); c.paint(); c.scale(scale, scale)
    k = Ctx(c, 0)
    draw(k, st, cam, p, hit)
    grain(k, 0.06)
    return surf


def label(c, s, x, y, size=20):
    c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size)
    c.set_source_rgb(0.1, 0.1, 0.1); c.move_to(x, y); c.show_text(s)


def main(out):
    f0 = still(join_state(False), JOIN_CAM, 0.55)
    fh = still(join_state(False), JOIN_CAM, 1.0, hit=True)
    fl = still(join_state(True), JOIN_CAM, 0.55)
    w0 = still(join_state(False), WIDE_CAM, 0.55, scale=0.5)
    wh = still(join_state(False), WIDE_CAM, 1.0, hit=True, scale=0.5)
    d = np.abs(np.frombuffer(f0.get_data(), np.uint8).astype(int) - np.frombuffer(fl.get_data(), np.uint8).astype(int))
    print(f"join: last frame vs frame 0, mean abs diff {d.mean():.3f}, max {d.max()}")
    z = JOIN_CAM[2]
    tip = (PIVOT[0] + math.cos(A_HIT) * WAND, PIVOT[1] + math.sin(A_HIT) * WAND)
    cheek = sb.SOF_A[0] - math.sqrt(50 ** 2 - (tip[1] - 628) ** 2)
    eye = (sb.SOF_A[0] - 17 - 13, 632)
    for name, g in (("wand tip at the flick -> cheek skin", cheek - tip[0]),
                    ("wand tip at the flick -> her eye", math.hypot(eye[0] - tip[0], eye[1] - tip[1])),
                    ("wand tip -> hoop rim (negative = inside the ring)", math.hypot(HOOP[0] - tip[0], HOOP[1] - tip[1]) - s4.HOOP_R)):
        print(f"gap {name}: {g * z:.0f} px at 540, {g * z / 2:.0f} px at 270")

    W, H = 540 * 3 + 80 + 270, 960 + 70 + 480 + 50
    sheet = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(sheet); c.set_source_rgb(0.96, 0.95, 0.93); c.paint()
    for i, (s, t) in enumerate(((f0, "FRAME 0  (9:00, the wand mid-swing)"), (fh, "0:00.4  the flick"),
                                (fl, f"LAST FRAME  (built from 17:00; diff to frame 0 = {d.mean():.2f})"))):
        c.set_source_surface(s, 20 + i * 560, 50); c.paint(); label(c, t, 20 + i * 560, 34)
    for i, (s, t) in enumerate(((w0, "wider, frame 0"), (wh, "wider, the flick"))):
        c.set_source_surface(s, 20 + 3 * 560, 50 + i * 520); c.paint(); label(c, t, 20 + 3 * 560, 34 + i * 520, 16)
    label(c, "at feed size (270 px wide)", 20, 960 + 100)
    for i, s in enumerate((f0, fh, fl)):
        c.save(); c.translate(20 + i * 290, 960 + 115); c.scale(0.5, 0.5); c.set_source_surface(s, 0, 0); c.paint(); c.restore()
    sheet.write_to_png(os.path.join(out, "day1_v4_canon_stills.png"))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "sofia-day-one"))
