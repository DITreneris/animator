"""Day One v4: the coffee machine's prop sheet, v5 (after the outside review of 9 Dec). STILLS ONLY.
day1_machine_sheet.py (the first sheet) is kept.

The canon machine (dh_props.coffee_machine) is not redrawn. What v5 changes is the new part and the cause:
- the fist is 60 % bigger (radius 12 -> 19), wider than tall, four separate knuckles, the thumb on its side,
  a heavy wrist joint;
- the upper lever is 50 % thicker, the forearm is a pneumatic piston (sleeve + rod), the elbow 40 % bigger,
  the hatch 40 % wider, and the shoulder turns on one bolted axis that sits on the machine's top;
- ONE big button she really presses; the gauge climbs into the red and the right-hand cup hops at the hit;
- the strike comes down from the upper left and the knuckles overlap the hoop's rim by 3 units.
Two bones of fixed length (38 + 38) from a fixed shoulder, by IK; nothing stretches.

Usage: python3 day1_machine_sheet_v5.py [out_dir]   ->  day1_v4_machine_sheet_v5.png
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
from day1_machine_sheet import _quad, label

STEEL, STEEL_D = dh_props.STEEL, dh_props.STEEL_D
DARK = (0.20, 0.21, 0.24)
SHOULDER = (42, -147)                     # machine units, origin = its foot: the axis, on the top
L1 = L2 = 38.0
FIST_R = 19.0
BUTTON = (13, -99, 8)                     # the one big button, on the chrome panel, in her reach

MX = 108
JOIN_CAM = (162.5, 658, 540 / 190)        # x 67.5..257.5: the note whole, her badge still outside
HOOP = (sb.SOF_A[0] - 48, sb.SOF_A[1] - 300 * s4.H + 78 - 44 + 26 + s4.HOOP_R)
_d = s4.HOOP_R + FIST_R - 3               # knuckles 3 units over the rim
STRIKE = (HOOP[0] - _d * 0.94 - MX, HOOP[1] - _d * 0.34 - sb.COUNTER)
PRESS = (-97, 12, 8, 0)
# fist centres (machine units); gauge needle angle; cup lift; lamp
POSES = {"closed": (None, 2.6, 0, False), "pressed: pressure up": (None, 1.2, 0, True), "fist comes up": ((42, -166), 0.7, 0, True),
         "wind-up": ((22, -224), 0.45, 2, True), "frame 0": ((56, -200), 0.3, 3, True), "strike": (STRIKE, 0.12, 9, True)}


def solve(fist, punch=False, sign=None):
    """punch=True: the elbow that sends the forearm across, toward her (the strike); else the elbow up."""
    best = None
    for sign in ((-1, 1) if sign is None else (sign,)):
        dx, dy = fist[0] - SHOULDER[0], fist[1] - SHOULDER[1]
        d = max(1e-3, math.hypot(dx, dy))
        wx, wy = fist[0] - dx / d * FIST_R, fist[1] - dy / d * FIST_R
        for _ in range(16):                                # the wrist sits FIST_R behind the fist, on the forearm's line
            ex_, ey_ = wx - SHOULDER[0], wy - SHOULDER[1]
            dd = max(1e-3, min(L1 + L2 - 0.2, math.hypot(ex_, ey_)))
            h = math.sqrt(max(0.0, L1 * L1 - dd * dd / 4))
            ex = SHOULDER[0] + ex_ / 2 + sign * (-ey_ / dd) * h
            ey = SHOULDER[1] + ey_ / 2 + sign * (ex_ / dd) * h
            fd = max(1e-3, math.hypot(fist[0] - ex, fist[1] - ey))
            wx, wy = fist[0] - (fist[0] - ex) / fd * FIST_R, fist[1] - (fist[1] - ey) / fd * FIST_R
        score = (fist[0] - ex) if punch else -ey
        if best is None or score > best[2]:
            best = ((ex, ey), (wx, wy), score)
    return best[0], best[1]


def fist_draw(k, wrist, fist):
    """Steel fist, knuckles forward along the forearm: a palm block, FOUR separate fingers, the thumb on its side."""
    c = k.c
    a = math.atan2(fist[1] - wrist[1], fist[0] - wrist[0])
    flip = -1 if math.cos(a) < 0 else 1                    # the thumb stays on the lower side
    c.save(); c.translate(*fist); c.rotate(a); c.scale(1, flip)
    R = FIST_R
    cut(k, [(-R + 2, -15), (R - 12, -17), (R - 12, 15), (-R + 2, 13)], STEEL, shadow=False, lw=2.6)       # the back of the hand
    for i, yy in enumerate((-12.6, -4.2, 4.2, 12.6)):                                                  # four fingers, curled
        ellipse(k, R - 8, yy, 9.5, 4.9, STEEL, 950 + i, shadow=False, lw=2.2)
        c.set_source_rgb(*INK); c.set_line_width(1.4)
        c.move_to(R - 12, yy - 2.6); c.line_to(R - 12, yy + 2.6); c.stroke()                             # a joint line
    cut(k, [(-R + 7, 9), (R - 15, 12), (R - 9, 19), (R - 15, 24), (-R + 9, 21), (-R + 5, 15)], STEEL_D, shadow=False, lw=2.2)   # the thumb
    c.set_source_rgb(*INK)
    for bx, by in ((-R + 7, -9), (-R + 7, 4)):                                                           # rivets
        c.arc(bx, by, 1.6, 0, 2 * math.pi); c.fill()
    rect(k, -R - 5, -11, 8, 22, DARK, 955, shadow=False, lw=2.2)                                         # the cuff
    ellipse(k, -R - 8, 0, 8.5, 8.5, STEEL_D, 956, shadow=False, lw=2.2)                                  # the wrist joint
    c.set_source_rgb(*INK); c.arc(-R - 8, 0, 2.2, 0, 2 * math.pi); c.fill()
    c.restore()


THICK = [False]   # opt-in (Day One v4 Blueprint, cold test 9 Dec: the fist read 'detached'): thicker, darker links


def arm(k, fist, punch=False, sign=None):
    c = k.c
    if fist is None:
        rect(k, 22, -142, 39, 5, STEEL_D, 920, shadow=False, lw=1.8)             # the hatch, shut
        c.set_source_rgb(*INK); c.set_line_width(1.4); c.move_to(41.5, -142); c.line_to(41.5, -137); c.stroke()
        return None
    for sx, x0 in ((-1, 22), (1, 61)):                                           # two doors, flung open
        cut(k, [(x0, -141), (x0 + sx * 15, -156), (x0 + sx * 17, -153), (x0 + sx * 3, -138)], STEEL_D, shadow=False, lw=1.8)
    rect(k, 24, -143, 35, 6, (0.06, 0.06, 0.07), 921, shadow=False, lw=1.6)      # the opening
    if fist[1] > SHOULDER[1] - 30 and abs(fist[0] - SHOULDER[0]) < 8:           # still coming up: the fist alone
        fist_draw(k, (fist[0], fist[1] + 30), fist)
        rect(k, 24, -143, 35, 6, (0.06, 0.06, 0.07), 923, shadow=False, lw=1.6)
        return None
    (ex, ey), (wx, wy) = solve(fist, punch, sign)
    wj = (wx - (fist[0] - ex) / math.hypot(fist[0] - ex, fist[1] - ey) * 8,      # the forearm ends at the wrist joint
          wy - (fist[1] - ey) / math.hypot(fist[0] - ex, fist[1] - ey) * 8)
    cut(k, [(28, -141), (31, -152), (53, -152), (56, -141)], STEEL_D, shadow=False, lw=2.2)   # the turret it turns on
    T = 1.35 if THICK[0] else 1.0
    _quad(k, SHOULDER, (ex, ey), 18 * T, 15 * T, DARK, lw=2.6 * (1.25 if THICK[0] else 1))   # upper lever
    mid = (ex + (wj[0] - ex) * 0.58, ey + (wj[1] - ey) * 0.58)
    _quad(k, mid, wj, 7.5 * (1.9 if THICK[0] else 1), 7.5 * (1.9 if THICK[0] else 1), STEEL_D if THICK[0] else STEEL, lw=2.6 if THICK[0] else 2)   # the piston's rod
    _quad(k, (ex, ey), mid, 14 * T, 14 * T, DARK, lw=2.4 * (1.25 if THICK[0] else 1))   # its cylinder
    _quad(k, (mid[0] - (wj[0] - ex) * 0.04, mid[1] - (wj[1] - ey) * 0.04), mid, 16, 16, STEEL_D, lw=2)   # the gland
    ellipse(k, ex, ey, 10, 10, STEEL_D, 922, shadow=False, lw=2.4)               # the elbow
    c.set_source_rgb(*INK); c.arc(ex, ey, 2.6, 0, 2 * math.pi); c.fill()
    ellipse(k, SHOULDER[0], SHOULDER[1], 9, 9, STEEL, 924, shadow=False, lw=2.4)   # the axis
    c.set_source_rgb(*INK); c.arc(SHOULDER[0], SHOULDER[1], 2.6, 0, 2 * math.pi); c.fill()
    fist_draw(k, wj, fist)
    return (ex, ey), wj


def panel(k, needle, lamp_on, pressed=False):
    """Drawn over the canon machine: the big button, and the gauge and lamp at this beat (same shapes as the canon's)."""
    c = k.c
    bx, by, br = BUTTON
    ellipse(k, bx, by, br + 2.5, br + 2.5, STEEL_D, 960, shadow=False, lw=1.8)
    ellipse(k, bx, by + (1.5 if pressed else 0), br, br, (0.86, 0.14, 0.14) if not pressed else (0.62, 0.08, 0.08), 961, shadow=False, lw=2)
    ellipse(k, 36, -108, 13, 13, (0.96, 0.95, 0.90), 2205, shadow=False, lw=2)
    c.set_source_rgb(0.86, 0.14, 0.14); c.set_line_width(1.6); c.arc(36, -108, 10, -0.9, 0.2); c.stroke()
    c.set_source_rgb(*INK); c.set_line_width(2.6); c.set_line_cap(1)
    c.move_to(36, -108); c.line_to(36 + math.cos(needle) * 10, -108 - abs(math.sin(needle)) * 10); c.stroke()
    if lamp_on:
        ellipse(k, -38, -108, 7, 7, dh_props.RED, 2206, shadow=False, lw=1.8)
        c.set_source_rgba(*dh_props.RED, 0.35); c.arc(-38, -108, 13, 0, 2 * math.pi); c.fill()


def machine(k, x, base, needle=2.6, cup=0.0, lamp=False, pressed=False):
    dh_props.NOTE[0] = ("WAITING FOR", "APPROVAL", 10.5)
    dh_props.CUP_LIFT[0] = cup
    try:
        dh_props.coffee_machine(k, x, base, 1.0, "broken", t=0.0)
    finally:
        dh_props.NOTE[0] = ("OUT OF", "ORDER", 13.5)
        dh_props.CUP_LIFT[0] = 0.0
    c = k.c
    c.save(); c.translate(x, base); panel(k, needle, lamp, pressed); c.restore()


def shot(name, hit=False):
    fist, needle, cup, lamp = POSES[name]
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, 540, 960)
    c = cairo.Context(surf); c.set_source_rgb(1, 1, 1); c.paint()
    k = Ctx(c, 0)
    st = dict(sb.state(0.45))
    st.update(sof=sb.SOF_A, sof_pose="press", sof_face="surprised" if hit else "neutral", sof_look=(-1, 0.1 if hit else -0.6),
              cm="waiting", sof_named="press", sof_lag=(4, 0) if hit else (0, 0), don_mouth="", sof_mouth="",
              sof_blink=False, stream=False, rob_talk=0.0)
    old = av2.sf, dk.coffee_maker, s4.POSES["press"]
    av2.sf, s4.POSES["press"] = s4, PRESS
    dk.coffee_maker = lambda k_, x, y, s=1.0, state="waiting", **kw: machine(k_, MX, y, needle, cup, lamp, pressed=True)
    if hit:
        s4.HOOP_KICK[0] = (12, 5)
    c.save(); c.translate(270, 480); c.scale(JOIN_CAM[2], JOIN_CAM[2]); c.translate(-JOIN_CAM[0], -JOIN_CAM[1])
    try:
        out = av2.world(k, st)
    finally:
        av2.sf, dk.coffee_maker, s4.POSES["press"] = old
        s4.HOOP_KICK[0] = None
    c.save(); c.translate(MX, sb.COUNTER); arm(k, fist, punch=hit); c.restore()             # in front of her hair
    if hit:
        c.set_source_rgb(*INK); c.set_line_width(2.6); c.set_line_cap(1)
        px, py = HOOP[0] + 14, HOOP[1] + 20
        for a in (0.2, 0.75, 1.3):
            c.move_to(px + math.cos(a) * 8, py + math.sin(a) * 8); c.line_to(px + math.cos(a) * 20, py + math.sin(a) * 20); c.stroke()
    c.restore()
    grain(k, 0.06)
    return surf, out["sof"]["hands"][0]


def main(out):
    PW, PH, Z = 352, 600, 2.05
    names = list(POSES)
    W, H = 20 + len(names) * (PW + 12), 60 + PH + 40 + 250 + 70 + 960 + 30
    sheet = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(sheet); c.set_source_rgb(0.96, 0.95, 0.93); c.paint()
    label(c, "DAY ONE v4 · THE COFFEE MACHINE · sheet v5: bigger fist, piston arm, one button, the gauge and the cup", 20, 34, 22)
    for i, n in enumerate(names):
        fist, needle, cup, lamp = POSES[n]
        x0 = 20 + i * (PW + 12)
        c.save(); c.rectangle(x0, 60, PW, PH); c.clip()
        c.set_source_rgb(*kit.WALL); c.paint()
        c.translate(x0 + 128, 60 + PH - 36); c.scale(Z, Z)
        k = Ctx(c, 0)
        rect(k, -80, 0, 260, 12, (0.55, 0.40, 0.28), 940, shadow=False)
        machine(k, 0, 0, needle, cup, lamp, pressed=(i == 1))
        arm(k, fist, punch=(n == "strike"))
        c.restore()
        label(c, n, x0 + 6, 60 + PH + 24, 17)
        sil = cairo.ImageSurface(cairo.FORMAT_ARGB32, 200, 250)                  # the new part alone, 150-px-video scale
        cc = cairo.Context(sil); cc.set_source_rgb(1, 1, 1); cc.paint()
        cc.translate(60, 30 + 250 * 0.79 * 1.0); cc.scale(150 / 190, 150 / 190); cc.translate(0, 0)
        cc.translate(0, 0)
        arm(Ctx(cc, 0), fist, punch=(n == "strike"))
        a = np.frombuffer(sil.get_data(), np.uint8).reshape(250, 200, 4).copy()
        a[..., :3] = np.where((a[..., :3].min(axis=2) < 250)[..., None], 0, 255)
        s2 = cairo.ImageSurface.create_for_data(memoryview(a), cairo.FORMAT_ARGB32, 200, 250)
        c.set_source_surface(s2, x0, 60 + PH + 40); c.paint()
    label(c, "the new part alone as a flat shape, at the size it has in a 150-px-wide video", 20, 60 + PH + 40 + 250 + 20, 15)
    y1 = 60 + PH + 40 + 250 + 60
    (f0, hand), (fh, _) = shot("frame 0"), shot("strike", hit=True)
    for i, (s, t) in enumerate(((f0, "IN THE SHOT · frame 0"), (fh, "IN THE SHOT · the hit on her hoop"))):
        c.set_source_surface(s, 20 + i * 560, y1); c.paint(); label(c, t, 20 + i * 560, y1 - 12)
    label(c, "270 px wide", 20 + 2 * 560, y1 - 12); label(c, "150 px wide", 20 + 2 * 560 + 580, y1 - 12)
    for i, s in enumerate((f0, fh)):
        c.save(); c.translate(20 + 2 * 560 + i * 285, y1); c.scale(0.5, 0.5); c.set_source_surface(s, 0, 0); c.paint(); c.restore()
        c.save(); c.translate(20 + 2 * 560 + 580 + i * 162, y1); c.scale(150 / 540, 150 / 540); c.set_source_surface(s, 0, 0); c.paint(); c.restore()
    sheet.write_to_png(os.path.join(out, "day1_v4_machine_sheet_v5.png"))

    z = JOIN_CAM[2]
    f = (STRIKE[0] + MX, STRIKE[1] + sb.COUNTER)
    (ex, ey), (wx, wy) = solve(STRIKE, True)
    fa = math.degrees(math.atan2(STRIKE[1] - ey, STRIKE[0] - ex))
    print(f"strike: the forearm arrives at {fa:.0f} deg (0 = level to the right, 90 = straight down)")
    bend = math.degrees(math.acos(max(-1, min(1, ((SHOULDER[0] - ex) * (wx - ex) + (SHOULDER[1] - ey) * (wy - ey)) / (L1 * L2)))))
    to_hoop = math.hypot(HOOP[0] - f[0], HOOP[1] - f[1]) - s4.HOOP_R - FIST_R
    to_face = math.hypot(sb.SOF_A[0] - f[0], 628 - f[1]) - 50 - (FIST_R + 2)
    to_eye = math.hypot(sb.SOF_A[0] - 17 - f[0], 632 - f[1]) - 13 - (FIST_R + 2)
    print(f"strike: elbow bend {bend:.0f} deg; fist over the hoop's rim by {-to_hoop:.1f} units ({-to_hoop * z:.0f} px at 540)")
    print(f"fist edge -> face skin {to_face * z:.0f} px at 540 ({to_face * z / 2:.0f} at 270); -> eye {to_eye * z:.0f} px at 540 ({to_eye * z / 2:.0f} at 270)")
    print(f"fist {2 * FIST_R * z:.0f} px wide at 540, {2 * FIST_R * z * 150 / 540:.0f} px in a 150-px video; hoop {2 * s4.HOOP_R * z:.0f} px at 540")
    b = (BUTTON[0] + MX, BUTTON[1] + sb.COUNTER)
    print(f"her fingertip -> the button's centre: {math.hypot(hand[0] - b[0], hand[1] - b[1]):.1f} units (button radius {BUTTON[2]})")
    for n, p in POSES.items():
        if p[0] and not (p[0][1] > SHOULDER[1] - 30 and abs(p[0][0] - SHOULDER[0]) < 8):
            (ex, ey), (wx, wy) = solve(p[0])
            print(f"{n}: bones {math.hypot(ex - SHOULDER[0], ey - SHOULDER[1]):.1f} + {math.hypot(wx - ex, wy - ey):.1f}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "sofia-day-one"))
