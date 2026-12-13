"""Secret Santa covers v3: three versions, each one emotion, one conflict, one object, max three words.

Tomas 7 Dec on v2: no hook, face too big, seven labels, black band, weak emotion, a black bar that reads as a bug.
Built with the film's own rigs (pam_ss, robot_ss, don_ss, ss_set) on the office wall; no printed tags.
A  HR SAID NO.     Pam aghast, the HR stamp slamming down on her heart-wrapped present.
B  LOVE DETECTED.  The robot's red alarm screen in front, Pam behind it hugging her present.
C  HE GOT APPROVED. Don preening over his present with the robot's green tick; Pam glaring at him.
Usage: python3 thumb_ss3.py outdir
"""
import os
import sys
import cairo
import kit
import ss_anim  # noqa: F401  (the full-animation fixes)
import ss_set as S
import pt42
import pam_ss as ps
import don_ss as ds
import robot_ss as rs

X, FEET = S.POS, S.FEET
INK = (0.13, 0.11, 0.10)


def headline(c, txt, y, size=120, col=(1, 1, 1)):
    c.select_font_face("Lilita One"); c.set_font_size(size)
    e = c.text_extents(txt)
    while e.x_advance > 980:
        size -= 4; c.set_font_size(size); e = c.text_extents(txt)
    x = 540 - e.x_advance / 2
    c.move_to(x + 8, y + 10); c.text_path(txt); c.set_source_rgba(0, 0, 0, 0.35); c.fill()
    c.move_to(x, y); c.text_path(txt)
    c.set_source_rgb(*INK); c.set_line_width(22); c.set_line_join(1); c.stroke_preserve()
    c.set_source_rgb(*col); c.fill()


def held_present(k, x, w=56):
    """Her red present resting on her clasped hands (POSE_SHY hands sit about FEET-128)."""
    S.present(k, x, FEET - 116, w, w * 0.8, S.RED, S.GOLD, 966)


def stage(cam, draw, title, tcol=(1, 1, 1), ty=395, dim=0.0):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1080, 1920)
    c = cairo.Context(surf)
    c.save(); c.scale(2, 2)
    k = kit.Ctx(c, 0)
    c.save(); S.with_cam(c, cam)
    keep, keep2 = S.santa_sign, pt42.wall_sign                  # no wall signs: the headline is the only words
    S.santa_sign = pt42.wall_sign = lambda *a, **kw: None
    S.backdrop(k, t=0.4)
    S.santa_sign, pt42.wall_sign = keep, keep2
    if dim:                                                     # the wall darkened behind the cast
        c.save(); c.identity_matrix(); c.set_source_rgba(0.08, 0.06, 0.08, dim); c.paint(); c.restore()
    draw(k, c)
    c.restore(); c.restore()
    headline(c, title, ty, col=tcol)
    return surf


def cover_a():
    px = X["pam"]
    def d(k, c):
        ps.pam(k, px, FEET, 1.0, ps.POSE_SHY, "approve", look=(0, -1), lean=-4)
        held_present(k, px + 2, 66)
        rs.stamp_prop(k, px + 10, FEET - 166, 1.6, "down", 0.42, 7)     # tilted right: the handle clear of her mouth
        rs.impact_lines(c, px + 10, FEET - 166, 2, 1.6)
    return stage((px + 8, FEET - 222, 2.3), d, "HR SAID NO.")


def cover_b():
    rx, px = X["robot"], X["robot"] + 128
    def d(k, c):
        ps.pam(k, px, FEET - 4, 1.0, ps.POSE_SHY, "approve", look=(-1, -0.2), lean=-8)
        S.present(k, px + 2, FEET - 120, 50, 40, S.RED, S.GOLD, 966)
        rs.robot(k, rx, FEET, 1.0, "stand", "personal", look=(1, 0))
    return stage((rx + 62, FEET - 215, 2.1), d, "LOVE DETECTED.", tcol=(1.0, 0.86, 0.86))


def cover_c():
    dx, px, rx = X["don"], X["don"] + 165, X["don"] - 88
    def d(k, c):
        rs.robot(k, rx, S.FEET_BACK, 0.9, "stand", "tick")
        ds.don(k, dx, FEET, 1.0, "stand", "smug", look=(1, -0.2), shades="down", lean=6)
        S.present(k, dx, FEET - 118, 56, 46, S.GREEN if hasattr(S, "GREEN") else S.RED, S.GOLD, 967)
        ps.pam(k, px, FEET, 1.0, ps.POSE_SHY, "approve", look=(-1, 0), lean=-10)
        held_present(k, px + 2, 50)
    return stage((dx + 40, FEET - 205, 1.6), d, "HE GOT APPROVED.")


def crossed_heart(c, x, y, r, col):
    """B2's robot screen: one big heart under a red no-sign, no words (review: the screen text is
    unreadable at 120 px and competes with the headline)."""
    import math
    c.save(); c.translate(0, 2)
    h = r * 1.05
    c.move_to(0, h * 0.75)
    c.curve_to(-h * 1.3, -h * 0.1, -h * 0.6, -h * 1.0, 0, -h * 0.35)
    c.curve_to(h * 0.6, -h * 1.0, h * 1.3, -h * 0.1, 0, h * 0.75)
    c.close_path(); c.set_source_rgb(1.0, 0.45, 0.55); c.fill()
    R = h * 1.25
    c.set_source_rgb(*col); c.set_line_width(R * 0.22)
    c.arc(0, 0, R, 0, 2 * math.pi); c.stroke()
    c.move_to(-R * 0.71, -R * 0.71); c.line_to(R * 0.71, R * 0.71); c.stroke()
    c.restore()


def cover_b2():
    """B improved per the 7 Dec review: LOVE DENIED., white, higher; camera 30 % closer, cut at the waist;
    the screen a crossed-out heart; no garland or lights; the wall darkened; her eyes on the robot."""
    rx, px = X["robot"], X["robot"] + 118
    keep = (rs.magnifier_heart, rs.rm._lines, S.paper_chains, S.fairy_lights)
    rs.magnifier_heart = lambda c, x, y, r, col: crossed_heart(c, x, y, r * 1.45, col)
    rs.rm._lines = lambda *a, **kw: None
    S.paper_chains = S.fairy_lights = lambda *a, **kw: None

    def d(k, c):
        ps.pam(k, px, FEET - 4, 1.0, ps.POSE_SHY, "approve", look=(-1, 0.1), lean=-8)
        S.present(k, px + 2, FEET - 120, 52, 42, S.RED, S.GOLD, 966)
        rs.robot(k, rx, FEET, 1.0, "stand", "personal", look=(1, 0))
    try:
        surf = stage((rx + 50, FEET - 228, 2.6), d, "LOVE DENIED.", ty=405, dim=0.22)
    finally:
        rs.magnifier_heart, rs.rm._lines, S.paper_chains, S.fairy_lights = keep
    return surf


def main(out):
    os.makedirs(out, exist_ok=True)
    for n, f in (("A", cover_a), ("B", cover_b), ("C", cover_c), ("B2", cover_b2)):
        f().write_to_png(os.path.join(out, f"ss_cover_v3{n}.png"))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else ".")
