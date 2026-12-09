"""Day One v4, STILLS ONLY (no animation yet): the new 0:01 gag and the loop join.

Gag A (Tomas, 9 Dec): Sofía presses BREW, a small arm comes out of the coffee maker and flicks her hoop
earring. The join sits in the middle of that arm's travel: the film's last frame is frame 0.

Framing of the join: x 85.5..257.5 of the set. It keeps one eye, the hoop, the BREW button and her pressing
arm, and leaves her badge outside the frame: the DAY 1 sticker (9:00) and the staff badge (17:00) are the
one thing on her that differs between the two ends, and both begin at x 261.

Usage: python3 day1_v4_stills.py [out_dir]   ->  day1_v4_join_stills.png, day1_v4_arm_variants.png
"""
import math
import os
import sys
import cairo
import kit
import sofia as sf
import day1_kit as dk
import day1_sb_v3 as sb
import day1_anim_v2 as av2
from kit import Ctx, cut, ellipse, rect, grain, INK

JOIN_CAM = (171.5, 658, 540 / 172)        # x 85.5..257.5, y 505..811
WIDE_CAM = (200, 700, 1.75)               # what the join frame leaves outside
HATCH = (147, 650)                        # on the coffee maker's right side, beside the screen
HOOP = (213, 660)                         # her screen-left hoop at SOF_A (sofia.py: x - 47, hy + 32)
TIP_REST = (150, 650)


def _quad(k, a, b, w, col, lw=2):
    ang = math.atan2(b[1] - a[1], b[0] - a[0])
    nx, ny = -math.sin(ang) * w / 2, math.cos(ang) * w / 2
    cut(k, [(a[0] + nx, a[1] + ny), (b[0] + nx, b[1] + ny), (b[0] - nx, b[1] - ny), (a[0] - nx, a[1] - ny)],
        col, shadow=False, lw=lw)


def _finger(k, wrist, tip, w=9.0):
    """The machine's hand: a round metal knuckle and ONE finger. Not a person's hand (no canon row)."""
    ang = math.atan2(tip[1] - wrist[1], tip[0] - wrist[0])
    kx, ky = tip[0] - math.cos(ang) * 13, tip[1] - math.sin(ang) * 13
    _quad(k, (kx, ky), (tip[0] - math.cos(ang) * 2.5, tip[1] - math.sin(ang) * 2.5), 5.2, dk.METAL, lw=1.8)
    ellipse(k, tip[0] - math.cos(ang) * 2.5, tip[1] - math.sin(ang) * 2.5, 2.6, 2.6, dk.METAL, 913, shadow=False, lw=1.8)
    ellipse(k, kx, ky, w * 0.62, w * 0.62, dk.METAL, 912, shadow=False, lw=2)


def arm_elbow(k, p):
    """Variant B: two bones of fixed length (26 + 26) and an elbow, like the robot's arm."""
    tx = TIP_REST[0] + (HOOP[0] - 9 - TIP_REST[0]) * p
    ty = TIP_REST[1] + (HOOP[1] - TIP_REST[1]) * p
    wx, wy = tx - 13, ty                                   # the knuckle
    L = 26.0
    dx, dy = wx - HATCH[0], wy - HATCH[1]
    d = max(1e-3, min(2 * L - 0.5, math.hypot(dx, dy)))
    h = math.sqrt(max(0.0, L * L - d * d / 4))
    mx, my = HATCH[0] + dx / 2, HATCH[1] + dy / 2
    ex, ey = mx - dy / d * h * -1, my - abs(dx) / d * h    # elbow up
    if d > 4:
        _quad(k, HATCH, (ex, ey), 8, dk.ROBOT_DARK)
        _quad(k, (ex, ey), (wx, wy), 7, dk.ROBOT_DARK)
        ellipse(k, ex, ey, 4.6, 4.6, dk.METAL, 911, shadow=False, lw=1.8)
    _finger(k, (ex, ey), (tx, ty))
    return tx, ty


def arm_rod(k, p):
    """Variant A: a straight telescopic rod."""
    tx = TIP_REST[0] + (HOOP[0] - 9 - TIP_REST[0]) * p
    ty = TIP_REST[1] + (HOOP[1] - TIP_REST[1]) * p
    n = 3
    for i in range(n):
        a = (HATCH[0] + (tx - 13 - HATCH[0]) * i / n, HATCH[1] + (ty - HATCH[1]) * i / n)
        b = (HATCH[0] + (tx - 13 - HATCH[0]) * (i + 1) / n, HATCH[1] + (ty - HATCH[1]) * (i + 1) / n)
        _quad(k, a, b, 9 - 2 * i, dk.ROBOT_DARK if i % 2 == 0 else dk.METAL)
    _finger(k, HATCH, (tx, ty))
    return tx, ty


def arm_scissor(k, p):
    """Variant C: a scissor (lazy-tongs) arm."""
    tx = TIP_REST[0] + (HOOP[0] - 9 - TIP_REST[0]) * p
    ty = TIP_REST[1] + (HOOP[1] - TIP_REST[1]) * p
    n = 4
    c = k.c
    for i in range(n):
        x0 = HATCH[0] + (tx - 13 - HATCH[0]) * i / n
        x1 = HATCH[0] + (tx - 13 - HATCH[0]) * (i + 1) / n
        y0 = HATCH[1] + (ty - HATCH[1]) * i / n
        y1 = HATCH[1] + (ty - HATCH[1]) * (i + 1) / n
        hgt = 9 * (1 - 0.55 * p)
        for s in (-1, 1):
            c.set_source_rgb(*INK); c.set_line_width(4.4); c.move_to(x0, y0 - s * hgt); c.line_to(x1, y1 + s * hgt); c.stroke()
            c.set_source_rgb(*dk.METAL); c.set_line_width(2.2); c.move_to(x0, y0 - s * hgt); c.line_to(x1, y1 + s * hgt); c.stroke()
    _finger(k, HATCH, (tx, ty))
    return tx, ty


ARMS = {"A rod": arm_rod, "B elbow": arm_elbow, "C scissor": arm_scissor}


def hatch(k, open_):
    if open_:
        rect(k, HATCH[0] - 5, HATCH[1] - 9, 7, 18, (0.08, 0.09, 0.11), 905, shadow=False, lw=1.6)
        cut(k, [(HATCH[0] + 2, HATCH[1] - 9), (HATCH[0] + 9, HATCH[1] - 15), (HATCH[0] + 11, HATCH[1] - 13),
                (HATCH[0] + 2, HATCH[1] - 6)], dk.MACHINE, shadow=False, lw=1.6)


def join_state(evening):
    """The picture at the join. evening=False: built from 9:00 (frame 0). evening=True: built from the 17:00
    state the film ends in (staff badge, mug from Pam, Don and the robot in their 17:00 places), with the
    machine reset and the light back to morning, i.e. what v4's last frame has to be."""
    s = dict(sb.state(24.9 if evening else 0.45))
    s.update(sof=sb.SOF_A, sof_pose="press", sof_face="neutral", sof_look=(-1, 0.35), cm="waiting", pour=0.0,
             overflow=0.0, train=None if not evening else s["train"], pressed=False)
    s.update(sof_named="press", sof_lag=(0, 0), don_mouth="", sof_mouth="", sof_blink=False, stream=False,
             rob_talk=0.0)
    return s


def draw(k, st, cam, p, arm=arm_elbow, hit=False):
    c = k.c
    st = dict(st)
    if hit:
        st.update(sof_face="surprised", sof_lag=(5, 0), sof_look=(-1, 0.1))
        sf.HOOP_KICK = (4, -15)                            # swung up and in on its hook
    c.save()
    c.translate(270, 480); c.scale(cam[2], cam[2]); c.translate(-cam[0], -cam[1])
    try:
        av2.world(k, st)
    finally:
        sf.HOOP_KICK = None
    hatch(k, p > 0.02)
    tip = arm(k, p) if p > 0.02 else None
    if hit and tip:                                        # the flick: three short rays off the hoop
        c.set_source_rgb(*INK); c.set_line_width(2.2); c.set_line_cap(1)
        hx, hy = HOOP[0] - 4, HOOP[1] + 6
        for a in (-0.9, -0.2, 0.5):
            c.move_to(hx + math.cos(a) * 16, hy + math.sin(a) * 16 - 16)
            c.line_to(hx + math.cos(a) * 25, hy + math.sin(a) * 25 - 16); c.stroke()
    c.restore()
    g = cairo.RadialGradient(270, 470, 300, 270, 470, 640)
    g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0.15, 0.08, 0.02, 0.14)
    c.set_source(g); c.paint()
    return tip


def still(st, cam, p, arm=arm_elbow, hit=False, scale=1.0):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, int(540 * scale), int(960 * scale))
    c = cairo.Context(surf)
    c.set_source_rgb(1, 1, 1); c.paint(); c.scale(scale, scale)
    k = Ctx(c, 0)
    draw(k, st, cam, p, arm, hit)
    grain(k, 0.06)
    return surf


def label(c, s, x, y, size=20):
    c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size)
    c.set_source_rgb(0.1, 0.1, 0.1); c.move_to(x, y); c.show_text(s)


def diff(a, b):
    import numpy as np
    x = np.frombuffer(a.get_data(), np.uint8).astype(float)
    y = np.frombuffer(b.get_data(), np.uint8).astype(float)
    return float(abs(x - y).mean()), float(abs(x - y).max())


def main(out):
    f0 = still(join_state(False), JOIN_CAM, 0.5)
    fh = still(join_state(False), JOIN_CAM, 1.0, hit=True)
    fl = still(join_state(True), JOIN_CAM, 0.5)
    w0 = still(join_state(False), WIDE_CAM, 0.5, scale=0.5)
    wl = still(join_state(True), WIDE_CAM, 0.5, scale=0.5)
    m, mx = diff(f0, fl)
    print(f"join: last frame vs frame 0, mean abs diff {m:.3f}, max {mx:.0f}")
    import numpy as np
    d = np.abs(np.frombuffer(f0.get_data(), np.uint8).astype(int) - np.frombuffer(fl.get_data(), np.uint8).astype(int)).reshape(960, 540, 4).max(2)
    ys, xs = np.where(d > 12)
    if len(xs):
        print("differs in", xs.min(), ys.min(), xs.max(), ys.max(), "pixels", len(xs))
    # gaps (set units -> px at 540 and at 270)
    z = JOIN_CAM[2]
    tip_hit = (HOOP[0] - 9, HOOP[1])
    face_edge = 260 - math.sqrt(50 ** 2 - (HOOP[1] - 628) ** 2)
    eye_edge = 260 - 17 - 10.5
    for name, g in (("fingertip at the hit -> cheek edge", face_edge - tip_hit[0]),
                    ("fingertip at the hit -> her eye", math.hypot(eye_edge - tip_hit[0], 632 - tip_hit[1])),
                    ("fingertip in frame 0 -> hoop", (HOOP[0] - 9 - TIP_REST[0]) * 0.5)):
        print(f"gap {name}: {g * z:.0f} px at 540, {g * z / 2:.0f} px at 270")

    W, H = 540 * 3 + 80 + 270, 960 + 70 + 480 + 50
    sheet = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(sheet); c.set_source_rgb(0.96, 0.95, 0.93); c.paint()
    for i, (s, t) in enumerate(((f0, "FRAME 0  (9:00, arm half-way)"), (fh, "0:00.4  the flick"),
                                (fl, f"LAST FRAME  (built from 17:00; diff to frame 0 = {m:.2f})"))):
        c.set_source_surface(s, 20 + i * 560, 50); c.paint(); label(c, t, 20 + i * 560, 34)
    for i, (s, t) in enumerate(((w0, "outside the frame, 9:00"), (wl, "outside the frame, 17:00"))):
        c.set_source_surface(s, 20 + 3 * 560, 50 + i * 520); c.paint(); label(c, t, 20 + 3 * 560, 34 + i * 520, 16)
    label(c, "at feed size (270 px wide)", 20, 960 + 100)
    for i, s in enumerate((f0, fh, fl)):
        c.save(); c.translate(20 + i * 290, 960 + 115); c.scale(0.5, 0.5); c.set_source_surface(s, 0, 0); c.paint(); c.restore()
    sheet.write_to_png(os.path.join(out, "day1_v4_join_stills.png"))

    # the machine's arm: three variants, the drawing and its flat silhouette, at 270 px
    W2, H2 = 3 * 290 + 20, 2 * 500 + 60
    sh = cairo.ImageSurface(cairo.FORMAT_ARGB32, W2, H2)
    c = cairo.Context(sh); c.set_source_rgb(0.96, 0.95, 0.93); c.paint()
    for i, (name, fn) in enumerate(ARMS.items()):
        s = still(join_state(False), JOIN_CAM, 1.0, arm=fn, hit=True)
        c.save(); c.translate(20 + i * 290, 40); c.scale(0.5, 0.5); c.set_source_surface(s, 0, 0); c.paint(); c.restore()
        label(c, name, 20 + i * 290, 28, 18)
        sil = cairo.ImageSurface(cairo.FORMAT_ARGB32, 540, 960)
        cc = cairo.Context(sil); cc.set_source_rgb(1, 1, 1); cc.paint()
        k = Ctx(cc, 0)
        cc.translate(270, 480); cc.scale(JOIN_CAM[2], JOIN_CAM[2]); cc.translate(-JOIN_CAM[0], -JOIN_CAM[1])
        fn(k, 1.0)
        import numpy as np
        a = np.frombuffer(sil.get_data(), np.uint8).reshape(960, 540, 4).copy()
        dark = (a[..., :3].min(axis=2) < 250)
        a[..., :3] = np.where(dark[..., None], 0, 255)
        sil2 = cairo.ImageSurface.create_for_data(memoryview(a), cairo.FORMAT_ARGB32, 540, 960)
        c.save(); c.translate(20 + i * 290, 550); c.scale(0.5, 0.5); c.set_source_surface(sil2, 0, 0); c.paint(); c.restore()
    label(c, "silhouette of the arm alone", 20, 540, 16)
    sh.write_to_png(os.path.join(out, "day1_v4_arm_variants.png"))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "sofia-day-one"))
