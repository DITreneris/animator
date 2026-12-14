"""Happy Compliance v12 covers (/cover, 14 Dec): three versions, each one emotion, one conflict, one object, 2-3
words; drawn with the film's rigs through hc_canon (canon hands, Pam's fury face, the HR lettering in its card), in
the film's room with its signs, bunting and lights off behind the title; the CENSORED bar drawn blank (an icon: the
word would compete with the headline). Title: Lilita One, as Secret Santa's covers (thumb_ss3.headline).

A  HAPPY COMPLIANCE.  The 0:01 joke: the bar slaps onto Don's boxers, Don shocked in front; the robot far too happy
                      behind him, Sofía and Pam disgusted.
B  NICE BALLS?        Sofía furious in front, her baubles barred by the robot's gripper; Don smug with the razor.
C  APPROVED.          Don grinning, thumb up, the green tick over his head; Pam behind him winding up the barred
                      bauble, furious; the robot pleased.
Usage: python3 cover_hc_v12.py OUTDIR
"""
import math
import os
import sys

import cairo

import kit
import hc_canon as hc
import hc_room as HR
import hc_scenes as H
import hc_stage2 as S
import hc_stage4 as J
import speech

INK = (0.13, 0.11, 0.10)
W2, H2 = 1080, 1920


def headline(c, txt, y, size=150, col=(1, 1, 1)):
    """thumb_ss3.headline: Lilita One, a dark outline and a soft drop shadow, centred, inside 980 px"""
    c.select_font_face("Lilita One"); c.set_font_size(size)
    e = c.text_extents(txt)
    while e.x_advance > 980:
        size -= 4; c.set_font_size(size); e = c.text_extents(txt)
    x = 540 - e.x_advance / 2
    c.move_to(x + 8, y + 10); c.text_path(txt); c.set_source_rgba(0, 0, 0, 0.35); c.fill()
    c.move_to(x, y); c.text_path(txt)
    c.set_source_rgb(*INK); c.set_line_width(22); c.set_line_join(1); c.stroke_preserve()
    c.set_source_rgb(*col); c.fill()


class Fr:
    """the little of hc_scenes.Frame that figure() uses: a context and the heads it records"""
    def __init__(self, c):
        self.c = c; self.k = kit.Ctx(c, 0); self.heads = {}; self.z = 1.0

    def head(self, who, out, sc):
        self.heads[who] = out["head"]


def stage(cam, draw, title, ty=400, tcol=(1, 1, 1)):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W2, H2)
    surf.set_device_scale(2, 2)
    c = cairo.Context(surf); c.set_source_rgb(1, 1, 1); c.paint()
    k = kit.Ctx(c, 0)
    cx, cy, z = cam
    keep = (HR.lights, HR.bs._fit)
    HR.lights = lambda *a, **kw: None                       # no string lights over the title
    HR.bs._fit = lambda *a, **kw: None                      # no wall signs or labels: the headline is the only words
    try:
        c.save(); HR.view(c, cx, cy, z)
        HR.room(k, xmas=True, censored=range(8), front=[lambda k_: draw(k_, Fr(k_.c))])
        c.restore()
    finally:
        HR.lights, HR.bs._fit = keep
    c.save(); c.scale(0.5, 0.5)                             # the title in 1080 px
    headline(c, title, ty)
    c.restore()
    return surf


def mark(name, x, feet):
    S.MARKS[name] = (x, feet)
    return name


def blank_bar(k, x, y, sc, rot):
    HR.bar(k, x, y, HR.BAR_HERO[0] * sc, HR.BAR_HERO[1] * sc, rot=rot, seed=1431, label=False)


def speed(c, x, y, ang, n=3, ln=40, gap=8):
    c.save(); c.set_source_rgba(*INK, 0.75); c.set_line_width(2.2); c.set_line_cap(1)
    for i in range(n):
        o = (i - (n - 1) / 2) * gap
        dx, dy = math.cos(ang), math.sin(ang)
        c.move_to(x - dy * o, y + dx * o); c.line_to(x - dy * o - dx * ln, y + dx * o - dy * ln); c.stroke()
    c.restore()


def don_open(k, x, f, face, look, pose=None):
    import don_xmas as dx
    sc = H._scale("DON", f)
    J.ROBE_SHUT[0] = False
    return J.don(k, x, f, sc, pose or dx.POSE_JAW, face, look, 0.0, ("handle_grip", "quiet")), sc


def cover_a():
    def draw(k, fr):
        H.figure(fr, "SOFIA", mark("cSOF", 500, 466), dict(face="horrified", look=(1, 0.3)), None, ())
        H.figure(fr, "ROBOT", mark("cROB", 628, 466), dict(pose="lock", face="eager", side=-1), None, ())
        out, sc = don_open(k, 562, 512, "shock", (0, 1))
        bx, by = 562 - 4 * sc, 512 - 92 * sc
        blank_bar(k, bx + 6 * sc, by - 6 * sc, sc * 1.25, -0.22)
        speed(k.c, bx + 46 * sc, by - 22 * sc, -0.9, ln=34 * sc)
    return stage((554, 338, 2.9), draw, "HAPPY COMPLIANCE.")


def cover_b():
    def draw(k, fr):
        import hc_robot_arm as ra
        H.figure(fr, "DON", mark("cDON", 530, 468), dict(face="smug", look=(-1, 0.4)), None, ("raised",))
        H.figure(fr, "SOFIA", mark("SOFIA_C", 448, 516), dict(face="furious", look=(1, 0)), None, ())
        sc = H._scale("SOFIA", 516)
        # her baubles barred, the robot's gripper still on the bar (from off the left edge)
        x0, f0 = S.MARKS["SOFIA"]
        dx_, dy_ = (ra.BAUBLES[0] - x0) * sc / H._scale("SOFIA", f0), (ra.BAUBLES[1] - f0) * sc / H._scale("SOFIA", f0)
        bx, by = 448 + dx_, 516 + dy_
        blank_bar(k, bx, by, sc * 1.05, 0.0)
        tip = (bx - HR.BAR_HERO[0] * sc * 0.55, by)
        ra.arm_T(k, tip, 0.0)
    return stage((478, 345, 2.9), draw, "NICE BALLS?")


def cover_c():
    def draw(k, fr):
        import pam_mf as pmf
        import sofia_xmas as sxm
        import hc_robot_arm as ra
        import pam_xmas3 as px
        H.figure(fr, "ROBOT", mark("cROB", 630, 464), dict(pose="stand", face="eager", side=-1), None, ())
        x, f = 486, 468
        sc = H._scale("PAM", f)
        hc.PAM_TOP[0] = 1                               # the cover: the near arm up, the barred bauble over her
        try:                                            # head between her and Don (inside the frame)
            with hc.jobs(PAM=("palm", "wrap_palm")):
                out = px.pam(k, x, f, sc, pose=(-8, 0) + pmf.ik(1, 62, pmf.BT - 72), face="fury", look=(1, 0),
                             mask="down")
        finally:
            hc.PAM_TOP[0] = 0
        hx, hy = out["hands"][1]
        sxm.ornament(k, hx, hy - 6 * sc, 17 * sc, 90)
        HR.bar(k, hx + 4 * sc, hy + 4 * sc, ra.BAR[0] * 0.42, ra.BAR[1] * 0.55, rot=0.25, seed=1434, label=False)
        H.figure(fr, "DON", mark("cDON", 584, 514), dict(face="pleased", look=(0, 0)), None, ("thumb",))
        tx, ty = 612, 514 - S.height("DON", 514) * 0.98
        c = k.c
        c.set_source_rgba(0.18, 0.66, 0.34, 0.5); c.set_line_width(1.6); c.set_line_cap(1)
        for a in range(8):
            aa = a * math.pi / 4
            c.move_to(tx + math.cos(aa) * 21, ty + math.sin(aa) * 21); c.line_to(tx + math.cos(aa) * 28, ty + math.sin(aa) * 28)
            c.stroke()
        kit.ellipse(k, tx, ty, 17, 17, (0.18, 0.66, 0.34), 77, shadow=False, lw=2.0)
        c.set_source_rgb(1, 1, 1); c.set_line_width(4.5)
        c.move_to(tx - 8, ty); c.line_to(tx - 2, ty + 7); c.line_to(tx + 9, ty - 7); c.stroke()
    return stage((562, 340, 2.9), draw, "APPROVED.")


def main(out):
    os.makedirs(out, exist_ok=True)
    S._measure(); speech.series_look(); hc.enable(); H._poses()
    try:
        for name, fn in (("A", cover_a), ("B", cover_b), ("C", cover_c)):
            fn().write_to_png(os.path.join(out, "hc_cover_v12_%s.png" % name))
    finally:
        hc.disable()


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "../happy-compliance")
