"""Day One v4: the coffee machine's prop sheet. STILLS ONLY.

The canon machine (dh_props.coffee_machine, unchanged, its steam wand where it was) with one new part:
a hatch in its top, and out of it a mechanical arm with an elbow and a steel FIST (Tomas, 9 Dec).
Two bones of fixed length (38 + 38), solved by IK from the shoulder in the hatch; nothing stretches.

Usage: python3 day1_machine_sheet.py [out_dir]   ->  day1_v4_machine_sheet.png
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
from kit import Ctx, cut, ellipse, rect, grain, INK

STEEL, STEEL_D = dh_props.STEEL, dh_props.STEEL_D
DARK = (0.20, 0.21, 0.24)
SHOULDER = (42, -138)                     # machine units, origin = its foot; inside the hatch in the top
L1 = L2 = 38.0
FIST_R = 12.0
# fist centres, machine units. The strike is set per shot (the hoop); this is the sheet's.
POSES = {"closed": None, "peek": (43, -150), "wind-up": (30, -206), "frame 0": (66, -176), "strike": (86, -110)}


def _quad(k, a, b, w0, w1, col, lw=2):
    ang = math.atan2(b[1] - a[1], b[0] - a[0])
    nx, ny = -math.sin(ang), math.cos(ang)
    cut(k, [(a[0] + nx * w0 / 2, a[1] + ny * w0 / 2), (b[0] + nx * w1 / 2, b[1] + ny * w1 / 2),
            (b[0] - nx * w1 / 2, b[1] - ny * w1 / 2), (a[0] - nx * w0 / 2, a[1] - ny * w0 / 2)], col, shadow=False, lw=lw)


def solve(fist):
    """Elbow and wrist for a fist centre. The forearm arrives along the line elbow -> fist."""
    dx, dy = fist[0] - SHOULDER[0], fist[1] - SHOULDER[1]
    d = math.hypot(dx, dy)
    reach = L1 + L2 + FIST_R - 2
    if d > reach:                                          # out of reach: the fist stops short, the arm never stretches
        fist = (SHOULDER[0] + dx / d * reach, SHOULDER[1] + dy / d * reach); dx, dy, d = dx / d * reach, dy / d * reach, reach
    best = None
    for sign in (-1, 1):                                   # iterate: wrist = fist - dir(elbow->fist) * FIST_R
        wx, wy = fist[0] - dx / d * FIST_R, fist[1] - dy / d * FIST_R
        for _ in range(12):
            ex_, ey_ = wx - SHOULDER[0], wy - SHOULDER[1]
            dd = max(1e-3, min(L1 + L2 - 0.2, math.hypot(ex_, ey_)))
            h = math.sqrt(max(0.0, L1 * L1 - dd * dd / 4))
            mx, my = SHOULDER[0] + ex_ / 2, SHOULDER[1] + ey_ / 2
            ex, ey = mx + sign * (-ey_ / dd) * h, my + sign * (ex_ / dd) * h
            fd = math.hypot(fist[0] - ex, fist[1] - ey)
            wx, wy = fist[0] - (fist[0] - ex) / fd * FIST_R, fist[1] - (fist[1] - ey) / fd * FIST_R
        if best is None or ey < best[0][1]:                # the elbow that points up and away
            best = ((ex, ey), (wx, wy), fist)
    return best


def fist_draw(k, wrist, fist):
    """A steel fist: wider than the wrist, four knuckles, the thumb across the fingers (the canon fist's idea,
    in metal). Side-on, knuckles forward along the forearm."""
    c = k.c
    a = math.atan2(fist[1] - wrist[1], fist[0] - wrist[0])
    c.save(); c.translate(*fist); c.rotate(a)
    rect(k, -FIST_R - 5, -6.5, 7, 13, DARK, 931, shadow=False, lw=1.8)            # the cuff
    cut(k, [(-FIST_R + 1, -11), (FIST_R - 3, -12), (FIST_R + 1, -7), (FIST_R + 1, 8), (FIST_R - 3, 12), (-FIST_R + 1, 11)],
        STEEL, shadow=False, lw=2.4)                                              # the block
    c.set_source_rgb(*INK); c.set_line_width(1.6)
    for yy in (-6, 0, 6):                                                         # four fingers
        c.move_to(-1, yy); c.line_to(FIST_R + 1, yy); c.stroke()
    c.move_to(FIST_R - 4, -12); c.line_to(FIST_R - 4, 12); c.stroke()             # the knuckle line
    cut(k, [(-FIST_R + 3, 3), (4, 5), (5, 11), (-FIST_R + 3, 11)], STEEL_D, shadow=False, lw=1.8)   # the thumb, across
    c.set_source_rgb(*INK); c.arc(-FIST_R + 5, -6, 1.3, 0, 2 * math.pi); c.fill()  # a rivet
    c.restore()


def arm(k, fist):
    """Draws hatch, arm and fist in machine units (call inside the machine's transform)."""
    c = k.c
    if fist is None:
        rect(k, 28, -141, 28, 4, STEEL_D, 920, shadow=False, lw=1.6)             # the hatch, shut, flush in the top
        return None
    cut(k, [(28, -140), (24, -164), (28, -165), (33, -141)], STEEL_D, shadow=False, lw=1.8)   # its door, flipped up, on the left
    rect(k, 30, -142, 26, 6, (0.06, 0.06, 0.07), 921, shadow=False, lw=1.6)      # the opening
    if fist[1] > SHOULDER[1] - 30 and abs(fist[0] - SHOULDER[0]) < 8:           # still coming up: only the fist shows
        fist_draw(k, (fist[0], fist[1] + 20), fist)
        rect(k, 30, -142, 26, 6, (0.06, 0.06, 0.07), 923, shadow=False, lw=1.6)
        return None
    (ex, ey), (wx, wy), fist = solve(fist)
    _quad(k, SHOULDER, (ex, ey), 12, 10, DARK, lw=2.2)                           # upper arm
    _quad(k, (ex, ey), (wx, wy), 8, 7, STEEL, lw=2)                              # the piston: thinner, bright
    ellipse(k, ex, ey, 7, 7, STEEL_D, 922, shadow=False, lw=2)                   # the elbow, a bolted joint
    c.set_source_rgb(*INK); c.arc(ex, ey, 2, 0, 2 * math.pi); c.fill()
    fist_draw(k, (wx, wy), fist)
    return (ex, ey), (wx, wy), fist


def machine(k, x, base, s, fist, state="broken", note=("WAITING FOR", "APPROVAL", 10.5)):
    dh_props.NOTE[0] = note
    try:
        dh_props.coffee_machine(k, x, base, s, state, t=0.0)
    finally:
        dh_props.NOTE[0] = ("OUT OF", "ORDER", 13.5)
    c = k.c
    c.save(); c.translate(x, base); c.scale(s, s)
    out = arm(k, fist)
    c.restore()
    return out


# ---------------------------------------------------------------- in the shot
JOIN_CAM = (171.5, 658, 540 / 172)
MX = 108
HOOP = (sb.SOF_A[0] - 48, sb.SOF_A[1] - 300 * s4.H + 78 - 44 + 26 + s4.HOOP_R)
STRIKE = (HOOP[0] - 20 - MX, HOOP[1] - 17 - sb.COUNTER)   # down from the upper left, knuckles on the hoop's rim
PRESS = (-97, 12, 8, 0)


def shot(fist, hit=False):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, 540, 960)
    c = cairo.Context(surf); c.set_source_rgb(1, 1, 1); c.paint()
    k = Ctx(c, 0)
    st = dict(sb.state(0.45))
    st.update(sof=sb.SOF_A, sof_pose="press", sof_face="surprised" if hit else "neutral", sof_look=(-1, 0.1 if hit else -0.5),
              cm="waiting", sof_named="press", sof_lag=(4, 0) if hit else (0, 0), don_mouth="", sof_mouth="",
              sof_blink=False, stream=False, rob_talk=0.0)
    old = av2.sf, dk.coffee_maker, s4.POSES["press"]
    av2.sf, s4.POSES["press"] = s4, PRESS
    dk.coffee_maker = lambda k_, x, y, s=1.0, state="waiting", **kw: machine(k_, MX, y, 1.0, None)
    if hit:
        s4.HOOP_KICK[0] = (10, 4)
    c.save(); c.translate(270, 480); c.scale(JOIN_CAM[2], JOIN_CAM[2]); c.translate(-JOIN_CAM[0], -JOIN_CAM[1])
    try:
        av2.world(k, st)
    finally:
        av2.sf, dk.coffee_maker, s4.POSES["press"] = old
        s4.HOOP_KICK[0] = None
    c.save(); c.translate(MX, sb.COUNTER); arm(k, fist); c.restore()             # the arm is in front of her hair
    if hit:
        c.set_source_rgb(*INK); c.set_line_width(2.4); c.set_line_cap(1)
        px, py = HOOP[0] + 2, HOOP[1] - s4.HOOP_R - 6
        for a in (-1.5, -1.0, -0.5):
            c.move_to(px + math.cos(a) * 8, py + math.sin(a) * 8); c.line_to(px + math.cos(a) * 19, py + math.sin(a) * 19); c.stroke()
    c.restore()
    grain(k, 0.06)
    return surf


def label(c, s, x, y, size=20):
    c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size)
    c.set_source_rgb(0.1, 0.1, 0.1); c.move_to(x, y); c.show_text(s)


def main(out):
    PW, PH, Z = 420, 560, 2.4
    names = list(POSES)
    W, H = 20 + len(names) * (PW + 14), 60 + PH + 60 + 240 + 60 + 960 + 30
    sheet = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(sheet); c.set_source_rgb(0.96, 0.95, 0.93); c.paint()
    label(c, "DAY ONE v4 · THE COFFEE MACHINE · canon machine + a hatch in the top, an elbow arm, a steel fist", 20, 34, 22)
    for i, n in enumerate(names):
        x0 = 20 + i * (PW + 14)
        c.save(); c.rectangle(x0, 60, PW, PH); c.clip()
        c.set_source_rgb(*kit.WALL); c.paint()
        c.translate(x0 + 150, 60 + PH - 40); c.scale(Z, Z)
        k = Ctx(c, 0)
        rect(k, -80, 0, 260, 12, (0.55, 0.40, 0.28), 940, shadow=False)          # the counter top
        r = machine(k, 0, 0, 1.0, POSES[n])
        c.restore()
        label(c, n, x0 + 6, 60 + PH + 24, 18)
        # silhouette of the new part alone, at feed scale (1.57 = the join frame at 270 px)
        sil = cairo.ImageSurface(cairo.FORMAT_ARGB32, 200, 240)  # noqa
        cc = cairo.Context(sil); cc.set_source_rgb(1, 1, 1); cc.paint()
        cc.translate(40, 385); cc.scale(1.57, 1.57)
        arm(Ctx(cc, 0), POSES[n])
        a = np.frombuffer(sil.get_data(), np.uint8).reshape(240, 200, 4).copy()
        a[..., :3] = np.where((a[..., :3].min(axis=2) < 250)[..., None], 0, 255)
        s2 = cairo.ImageSurface.create_for_data(memoryview(a), cairo.FORMAT_ARGB32, 200, 240)
        c.set_source_surface(s2, x0, 60 + PH + 40); c.paint()
    label(c, "the new part alone, as a flat shape at feed size", 20, 60 + PH + 40 + 240 + 20, 15)
    y1 = 60 + PH + 60 + 240 + 50
    f0, fh = shot(POSES["frame 0"]), shot(STRIKE, hit=True)
    for i, (s, t) in enumerate(((f0, "IN THE SHOT · frame 0"), (fh, "IN THE SHOT · the hit on her hoop"))):
        c.set_source_surface(s, 20 + i * 560, y1); c.paint(); label(c, t, 20 + i * 560, y1 - 12)
    label(c, "at feed size", 20 + 2 * 560, y1 - 12)
    for i, s in enumerate((f0, fh)):
        c.save(); c.translate(20 + 2 * 560 + i * 290, y1); c.scale(0.5, 0.5); c.set_source_surface(s, 0, 0); c.paint(); c.restore()
    sheet.write_to_png(os.path.join(out, "day1_v4_machine_sheet.png"))
    z = JOIN_CAM[2]
    (ex, ey), (wx, wy), f = solve(STRIKE)
    bend = math.degrees(math.acos(max(-1, min(1, ((SHOULDER[0] - ex) * (wx - ex) + (SHOULDER[1] - ey) * (wy - ey)) / (L1 * L2)))))
    kn = (f[0] + MX + FIST_R + 1, f[1] + sb.COUNTER)
    cheek = sb.SOF_A[0] - math.sqrt(50 ** 2 - (kn[1] - 628) ** 2)
    print(f"strike: elbow bend {bend:.0f} deg (180 = a pole); knuckles -> cheek skin {(cheek - kn[0]) * z:.0f} px at 540, "
          f"{(cheek - kn[0]) * z / 2:.0f} px at 270; knuckles -> eye {math.hypot(230 - kn[0], 632 - kn[1]) * z:.0f} px at 540")
    for n, p in POSES.items():
        if p:
            (ex, ey), (wx, wy), f = solve(p)
            print(f"{n}: bones {math.hypot(ex - SHOULDER[0], ey - SHOULDER[1]):.1f} + {math.hypot(wx - ex, wy - ey):.1f}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "sofia-day-one"))
