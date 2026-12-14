"""Happy Compliance v12, stage 3: the robot's long arm in S6b (Tomas 14 Dec: S6b = B, the robot out of frame at its
tree mark, only its arm comes in). The hand is the canon's gripper (bp_hand_sheet._robot_grip); the arm is the new
job. Three silhouettes, black, for Tomas to pick (happy-compliance-hand-jobs-v1.md):

  A  the robot at its tree mark (x 184); a telescopic arm of three nested segments, straight, a little down;
  B  the robot rolled to x 237 (the last place out of frame) before S6b; two segments;
  C  as B, with one elbow: the arm rises, the gripper sets the bar on the baubles from above.

The gripper holds the hero bar (52 x 15) by its left end; the bar lies across both of Sofía's baubles.
v2 (Tomas 14 Dec, "proceed" after the repo search): A and B were invented (nested tubes) and are dropped. Two arms
the series has already shipped, each ending in the canon gripper (the gripper row came after both films):
  C2  Secret Santa v6's stamp arm (ss6_props.stamp_arm): from the frame's edge, one fixed elbow above the line, the
      robot's own grey with an ink outline (ss6_props.ARM), a joint ball;
  T   Office Noir 2's telescoping arm (noir2_cast.beggar, reach=True): one straight rod, silver on ink, three ring
      joints at 1/4, 1/2, 3/4 (noir2_cast.SILVER, SILVER_DARK).
Usage: python3 hc_robot_arm.py OUT.png
"""
import math
import sys
import cairo
import kit
import bp_hand_sheet as bh
import hc_room as HR
import hc_stage2 as S

S._measure()
SOF_X, SOF_F = S.MARKS["SOFIA"]
BAUBLES = (387.0, 391.4)            # the middle of her two baubles (sofia_xmas "hold2" at her mark; 14 Dec: mark 387, eye level A)
BAR = HR.BAR_HERO
S6B = [st for st in S.SETUPS if st[0] == "S6b"][0]


def robot_shoulder(rx):
    h = S.height("ROBOT", 458)
    return rx + 0.10 * h, 458 - 0.55 * h


def _seg(c, x0, y0, x1, y1, w, col):
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.set_source_rgb(*kit.INK); c.set_line_width(w + 1.6); c.move_to(x0, y0); c.line_to(x1, y1); c.stroke()
    c.set_source_rgb(*col); c.set_line_width(w); c.move_to(x0, y0); c.line_to(x1, y1); c.stroke()


def arm(k, variant, black=False):
    """Draws the arm, the gripper and the bar in room units. Returns nothing."""
    c = k.c
    metal = (0.08, 0.07, 0.07) if black else (0.62, 0.64, 0.68)
    gx, gy = BAUBLES[0] - BAR[0] / 2 + 2, BAUBLES[1]                      # the gripper at the bar's left end
    if variant == "A":
        sx_, sy_ = robot_shoulder(184.3)
        pts = [(sx_, sy_), (gx - 8, gy)]
        widths = (5.4, 4.4, 3.6)
    else:
        sx_, sy_ = robot_shoulder(237.0)
        if variant == "B":
            pts = [(sx_, sy_), (gx - 8, gy)]
            widths = (5.0, 4.0)
        else:
            ex, ey = (sx_ + gx) / 2, min(sy_, gy) - 42                     # one elbow, above
            pts = [(sx_, sy_), (ex, ey), (gx - 6, gy - 10)]
            widths = (5.0, 4.2)
    if variant in ("A", "B"):                                             # telescopic: nested, each thinner
        (x0, y0), (x1, y1) = pts
        n = len(widths)
        for i, w in enumerate(widths):
            a, b = i / n, (i + 1) / n + (0.04 if i < n - 1 else 0)
            _seg(c, x0 + (x1 - x0) * a, y0 + (y1 - y0) * a, x0 + (x1 - x0) * min(1, b), y0 + (y1 - y0) * min(1, b), w, metal)
            if i < n - 1:                                                 # the collar where one tube enters the next
                cx_, cy_ = x0 + (x1 - x0) * b, y0 + (y1 - y0) * b
                c.set_source_rgb(*((0.05, 0.05, 0.05) if black else (0.40, 0.42, 0.46)))
                c.arc(cx_, cy_, w * 0.62, 0, 2 * math.pi); c.fill()
        end, d = (x1, y1), math.atan2(y1 - y0, x1 - x0)
    else:
        (x0, y0), (ex, ey), (x1, y1) = pts
        _seg(c, x0, y0, ex, ey, widths[0], metal)
        _seg(c, ex, ey, x1, y1, widths[1], metal)
        c.set_source_rgb(*((0.05, 0.05, 0.05) if black else (0.40, 0.42, 0.46))); c.arc(ex, ey, 3.4, 0, 2 * math.pi); c.fill()
        end, d = (x1, y1), math.atan2(y1 - ey, x1 - ex)
    if black:
        c.set_source_rgb(0, 0, 0); c.rectangle(BAUBLES[0] - BAR[0] / 2, BAUBLES[1] - BAR[1] / 2, BAR[0], BAR[1]); c.fill()
    else:
        HR.bar(k, BAUBLES[0], BAUBLES[1], BAR[0], BAR[1], rot=0.0, seed=1433)
    c.save(); c.translate(*end); c.rotate(d)                             # the canon gripper, without its own arm
    f = 0.5 * (17 * 1.15 * S.height("ROBOT", 458) / S.H1["ROBOT"]) / 22.0      # the jaws about the bar's height
    c.scale(f, f)
    c.rectangle(1, -60, 120, 120); c.clip()
    if black:
        c.push_group(); bh._robot_grip(c, -6, 0); p = c.pop_group(); c.set_source_rgb(0, 0, 0); c.mask(p)
    else:
        bh._robot_grip(c, -6, 0)
    c.restore()


def panel_frame(variant, black_arm):
    name, size, (cx, cy), *_ = S6B
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 540, 960)
    c = cairo.Context(s); c.set_source_rgb(1, 1, 1); c.paint()
    k = kit.Ctx(c, 0)
    c.save(); HR.view(c, cx, cy, S.ZOOM[size])

    def sofia(k_):
        cc = k_.c
        cc.push_group(); S.RIG["SOFIA"](k_, SOF_X, SOF_F, S.height("SOFIA", SOF_F) / S.H1["SOFIA"]); p = cc.pop_group()
        cc.set_source_rgba(0.45, 0.43, 0.42, 1.0); cc.mask(p)
    HR.room(k, censored=range(8), front=[sofia, lambda k_: arm(k_, variant, black_arm)])
    c.restore()
    S.mock_app(c)
    c.set_source_rgba(*S.RED, 0.9); c.set_line_width(1.5)
    c.move_to(0, 720); c.line_to(540, 720); c.stroke(); c.rectangle(470, 380, 69, 480); c.stroke()
    return s


def sheet(path):
    W, H = 3 * 560 + 60, 1220
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(s); c.set_source_rgb(*S.PAPER); c.paint()
    S.label(c, "HAPPY COMPLIANCE v12 · S6b · the robot's arm: three silhouettes (the gripper is the canon's)", 30, 44, 24)
    S.label(c, "Black: the arm, the gripper, the hero bar. Grey: Sofía (her hands come at the line-up). "
               "Each: the shape alone, in S6b at 540, at 270.", 30, 72, 15, bold=False)
    notes = {"A": "A  at its tree mark (184): three nested tubes, straight",
             "B": "B  rolled to 237 first (out of frame): two tubes, straight",
             "C": "C  at 237, one elbow: the bar set on from above"}
    for i, v in enumerate("ABC"):
        x = 30 + i * 560
        S.label(c, notes[v], x, 110, 16)
        sh = cairo.ImageSurface(cairo.FORMAT_ARGB32, 520, 220)                        # the shape alone
        sc = cairo.Context(sh); sc.set_source_rgb(1, 1, 1); sc.paint()
        kk = kit.Ctx(sc, 0)
        sc.save(); sc.translate(260, 110); sc.scale(1.9, 1.9); sc.translate(-300, -380)
        arm(kk, v, black=True); sc.restore()
        S.paste(c, sh, x, 125)
        fr = panel_frame(v, True)
        S.paste(c, fr, x, 360, 405 * 0 + 360)                                         # 360 x 640
        c.set_source_rgb(*S.INK); c.set_line_width(1); c.rectangle(x, 360, 360, 640); c.stroke()
        S.paste(c, fr, x + 375, 360, 135)                                             # 270 px shown at half that again
        S.label(c, "at 540 (shown at 360)", x, 1020, 12, bold=False)
        S.label(c, "at 270 (shown at 135)", x + 375, 1020, 12, bold=False)
        small = cairo.ImageSurface(cairo.FORMAT_ARGB32, 270, 480)
        ss = cairo.Context(small); ss.scale(0.5, 0.5); ss.set_source_surface(fr, 0, 0)
        ss.get_source().set_filter(cairo.FILTER_GOOD); ss.paint()
        small.write_to_png(f"/tmp/hc_arm_{v}_270.png")
        fr.write_to_png(f"/tmp/hc_arm_{v}_540.png")
    s.write_to_png(path)


SS_ARM = (0.60, 0.62, 0.66)          # ss6_props.ARM
N2_SILVER, N2_SILVER_DARK = (0.84, 0.85, 0.88), (0.50, 0.52, 0.58)   # noir2_cast.SILVER, SILVER_DARK


def arm2(k, variant, black=False):
    """v2: C2 (Secret Santa's stamp arm) or T (Office Noir 2's telescope), the canon gripper, the hero bar."""
    c = k.c
    ink = (0, 0, 0) if black else kit.INK
    gx, gy = BAUBLES[0] - BAR[0] / 2 + 2, BAUBLES[1]
    sx_, sy_ = robot_shoulder(184.3)
    end = (gx - 7, gy)
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    if variant == "C2":                                     # ss6_props.stamp_arm: ink 9 / arm 5.8, one elbow above
        ex, ey = (sx_ + end[0]) / 2 + 6, min(sy_, end[1]) - 30
        for col, lw in ((ink, 5.6), ((0, 0, 0) if black else SS_ARM, 3.6)):
            c.set_source_rgb(*col); c.set_line_width(lw)
            c.new_path(); c.move_to(sx_, sy_); c.line_to(ex, ey); c.line_to(*end); c.stroke()
        kit.ellipse(k, ex, ey, 2.9, 2.9, (0, 0, 0) if black else (0.86, 0.87, 0.90), 44, shadow=False, lw=1.0)
        d = math.atan2(end[1] - ey, end[0] - ex)
    else:                                                   # noir2_cast.beggar(reach=True): ink 13 / silver 8.5, rings
        for col, lw in ((ink, 5.6), ((0, 0, 0) if black else N2_SILVER, 3.7)):
            c.set_source_rgb(*col); c.set_line_width(lw)
            c.new_path(); c.move_to(sx_, sy_); c.line_to(*end); c.stroke()
        for t in (0.25, 0.5, 0.75):
            jx, jy = sx_ + (end[0] - sx_) * t, sy_ + (end[1] - sy_) * t
            kit.ellipse(k, jx, jy, 3.2, 3.2, (0, 0, 0) if black else N2_SILVER_DARK, 22 + int(t * 8), shadow=False, lw=0.8)
        d = math.atan2(end[1] - sy_, end[0] - sx_)
    c.set_line_cap(cairo.LINE_CAP_BUTT); c.set_line_join(cairo.LINE_JOIN_MITER)
    if black:
        c.set_source_rgb(0, 0, 0); c.rectangle(BAUBLES[0] - BAR[0] / 2, BAUBLES[1] - BAR[1] / 2, BAR[0], BAR[1]); c.fill()
    else:
        HR.bar(k, BAUBLES[0], BAUBLES[1], BAR[0], BAR[1], rot=0.0, seed=1433)
    c.save(); c.translate(*end); c.rotate(d)
    f = 0.5 * (17 * 1.15 * S.height("ROBOT", 458) / S.H1["ROBOT"]) / 22.0
    c.scale(f, f); c.rectangle(1, -60, 120, 120); c.clip()
    if black:
        c.push_group(); bh._robot_grip(c, -6, 0); p_ = c.pop_group(); c.set_source_rgb(0, 0, 0); c.mask(p_)
    else:
        bh._robot_grip(c, -6, 0)
    c.restore()


def frame2(variant, black_arm, sofia_grey=True):
    name, size, (cx, cy), *_ = S6B
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 540, 960)
    c = cairo.Context(s); c.set_source_rgb(1, 1, 1); c.paint()
    k = kit.Ctx(c, 0)
    c.save(); HR.view(c, cx, cy, S.ZOOM[size])

    def sofia(k_):
        cc = k_.c
        cc.push_group(); S.RIG["SOFIA"](k_, SOF_X, SOF_F, S.height("SOFIA", SOF_F) / S.H1["SOFIA"]); p = cc.pop_group()
        cc.set_source_rgba(0.45, 0.43, 0.42, 1.0); cc.mask(p)
    HR.room(k, censored=range(8), front=[sofia, lambda k_: arm2(k_, variant, black_arm)])
    c.restore()
    S.mock_app(c)
    c.set_source_rgba(*S.RED, 0.9); c.set_line_width(1.5)
    c.move_to(0, 720); c.line_to(540, 720); c.stroke(); c.rectangle(470, 380, 69, 480); c.stroke()
    return s


def sheet2(path):
    W, H = 2 * (2 * 380 + 40) + 40, 1260
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(s); c.set_source_rgb(*S.PAPER); c.paint()
    S.label(c, "HAPPY COMPLIANCE v12 · S6b · the robot's arm v2: the two arms the series has shipped, with the canon gripper", 30, 44, 22)
    S.label(c, "Each: the shape alone (black) · in S6b at 540 as a silhouette · in its own colours at 540 · at 270. "
               "Grey: Sofía (her hands come at the line-up).", 30, 72, 14, bold=False)
    notes = {"C2": "C2  Secret Santa v6's stamp arm: from the edge, one fixed elbow, the robot's grey",
             "T": "T  Office Noir 2's telescope: one straight rod, three ring joints, silver"}
    for i, v in enumerate(("C2", "T")):
        x = 30 + i * (2 * 380 + 60)
        S.label(c, notes[v], x, 112, 15)
        sh = cairo.ImageSurface(cairo.FORMAT_ARGB32, 760, 200)
        sc = cairo.Context(sh); sc.set_source_rgb(1, 1, 1); sc.paint()
        kk = kit.Ctx(sc, 0)
        sc.save(); sc.translate(380, 110); sc.scale(2.4, 2.4); sc.translate(-290, -375)
        arm2(kk, v, black=True); sc.restore()
        S.paste(c, sh, x, 125)
        f_black = frame2(v, True); f_col = frame2(v, False)
        S.paste(c, f_black, x, 345, 360)
        S.paste(c, f_col, x + 380, 345, 360)
        for xx in (x, x + 380):
            c.set_source_rgb(*S.INK); c.set_line_width(1); c.rectangle(xx, 345, 360, 640); c.stroke()
        S.label(c, "silhouette at 540 (shown at 360)", x, 1005, 12, bold=False)
        S.label(c, "its colours at 540 (shown at 360)", x + 380, 1005, 12, bold=False)
        S.paste(c, f_col, x + 380, 1020, 120)
        S.label(c, "at 270 (shown at 120)", x + 510, 1110, 12, bold=False)
        f_col.write_to_png(f"/tmp/hc_arm2_{v}_540.png")
    s.write_to_png(path)


if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[2] == "v1":
        sheet(sys.argv[1])
    else:
        sheet2(sys.argv[1] if len(sys.argv) > 1 else "hc_robot_arm_silhouettes_v2.png")


T_END = (BAUBLES[0] - BAR[0] / 2 + 2 - 7, BAUBLES[1])    # arm2's end: the gripper's root when the bar is placed


def bar_held(tip):
    """Where the bar's middle is while the gripper holds it (arm2's geometry: tip 7 left of the bar's edge + 2)."""
    return tip[0] + 7 - 2 + BAR[0] / 2, tip[1]


def arm_T(k, tip, opn=0.0):
    """Shot 13 as motion (14 Dec): arm2's "T" telescope from the robot's shoulder to `tip`, the canon gripper at the
    tip with its two prongs spread by `opn` (0 shut on the bar, 1 open). The bar is drawn by the caller."""
    c = k.c
    sx_, sy_ = robot_shoulder(184.3)
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    for col, lw in ((kit.INK, 5.6), (N2_SILVER, 3.7)):
        c.set_source_rgb(*col); c.set_line_width(lw)
        c.new_path(); c.move_to(sx_, sy_); c.line_to(*tip); c.stroke()
    for t_ in (0.25, 0.5, 0.75):
        jx, jy = sx_ + (tip[0] - sx_) * t_, sy_ + (tip[1] - sy_) * t_
        kit.ellipse(k, jx, jy, 3.2, 3.2, N2_SILVER_DARK, 22 + int(t_ * 8), shadow=False, lw=0.8)
    d = math.atan2(tip[1] - sy_, tip[0] - sx_)
    c.set_line_cap(cairo.LINE_CAP_BUTT); c.set_line_join(cairo.LINE_JOIN_MITER)
    c.save(); c.translate(*tip); c.rotate(d)
    f = 0.5 * (17 * 1.15 * S.height("ROBOT", 458) / S.H1["ROBOT"]) / 22.0
    c.scale(f, f); c.rectangle(1, -80, 120, 160); c.clip()
    x, y = -6, 0                                             # bp_hand_sheet._robot_grip, the prongs spread by opn
    bh._arm(c, x, y, 120)
    c.rectangle(x + 14, y - 22, 36, 44); c.set_source_rgb(0.25, 0.27, 0.30); c.fill_preserve()
    c.set_source_rgb(*kit.INK); c.set_line_width(2.2); c.stroke()
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for sg in (-1, 1):
        y0, y1 = sg * (20 + 4 * opn), sg * (28 + 18 * opn)
        for col, lw in ((kit.INK, 12), (bh.METAL, 7)):
            c.set_source_rgb(*col); c.set_line_width(lw)
            c.move_to(x + 4, y + y0); c.line_to(x + 40, y + y1); c.stroke()
    c.restore()
