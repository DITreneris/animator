"""Prompt Telephone loop covers v1: three versions, each one emotion, one conflict, one object, one headline
(docs/rules-covers.md 0-2; lessons 45-48, 284). Drawn with the film's own rigs (don_v4, rush_v3, pam_mf, the canon
laptop) on a plain lit office wall: no wall signs, no words on the screen, no bands, no brand.
A  BOLD. NOT BALD.     Don outraged in front; the laptop's post is his own shining head; RUSH and Pam behind him.
B  A POST ABOUT ME.    Don moved to tears by it; the laptop rolls its eyes; RUSH in a panic behind.
C  DID YOU MEAN BALD?  RUSH in a panic at the laptop's question mark; Don shouting over his shoulder.
Usage: python3 thumb_pt_loop.py outdir [--sheet]
"""
import math
import os
import sys
import cairo
import kit
import pt_loop as P
from pt_loop import dv, rv, pm, ls

INK = (0.13, 0.11, 0.10)
WALL = P._bs.WALL
GOLD = P.GOLD
P._NOW[0] = 6 * P.BAR + 0.9                                    # a silent moment: no spoken mouth over the faces


def headline(c, txt, y, size=132, col=(1, 1, 1)):
    """thumb_ss3's headline: Lilita One, white on a thick ink outline."""
    c.select_font_face("Lilita One"); c.set_font_size(size)
    e = c.text_extents(txt)
    while e.x_advance > 980:
        size -= 4; c.set_font_size(size); e = c.text_extents(txt)
    x = 540 - e.x_advance / 2
    c.move_to(x + 8, y + 10); c.text_path(txt); c.set_source_rgba(0, 0, 0, 0.35); c.fill()
    c.move_to(x, y); c.text_path(txt)
    c.set_source_rgb(*INK); c.set_line_width(24); c.set_line_join(1); c.stroke_preserve()
    c.set_source_rgb(*col); c.fill()


def head_y(who, feet, s):
    return feet + (-300 * kit.PEOPLE[who]["h"] + 78 - 44) * s


def feet_for(who, hy, s):
    return hy - (-300 * kit.PEOPLE[who]["h"] + 78 - 44) * s


def wall(c, tint=(1.0, 0.96, 0.86), dim=0.0):
    """A plain wall with a pool of light behind the title and the faces (lesson 47)."""
    c.set_source_rgb(*WALL); c.paint()
    g = cairo.RadialGradient(270, 280, 40, 270, 360, 640)
    g.add_color_stop_rgba(0, *tint, 0.75); g.add_color_stop_rgba(0.55, *tint, 0.0); g.add_color_stop_rgba(1, 0.25, 0.2, 0.2, 0.38 + dim)
    c.set_source(g); c.paint()


def glint(c, x, y, r, rot=0.3):
    c.save(); c.translate(x, y); c.rotate(rot)
    c.move_to(0, -r)
    for i in range(1, 8):
        rr = r if i % 2 == 0 else r * 0.22
        c.line_to(rr * math.sin(i * math.pi / 4), -rr * math.cos(i * math.pi / 4))
    c.close_path(); c.set_source_rgb(*GOLD); c.fill_preserve()
    c.set_source_rgb(*INK); c.set_line_width(max(1.6, r * 0.07)); c.stroke(); c.restore()


def laptop(k, x, y, w, screen):
    """on the desk: its top runs off the frame's bottom and hides the legs (crop legs, never faces)"""
    yd = y + w * 0.62 + w * 0.05
    kit.cut(k, [(-20, yd), (560, yd), (560, 1200), (-20, 1200)], P._bs.TOP, shadow=False, lw=2.4)
    sx, sy, sw, sh = ls.laptop_body(k, x, y, w)
    k.c.save(); k.c.rectangle(sx, sy, sw, sh); k.c.clip()
    screen(sx, sy, sw, sh)
    k.c.restore()


def scr_bald(k):
    """the post: his own head, shining; no words (rule 1.5)"""
    def f(sx, sy, sw, sh):
        ls.don_photo(k, sx, sy, sw, sh)
        glint(k.c, sx + sw * 0.60, sy + sh * 0.20, sw * 0.13)
        glint(k.c, sx + sw * 0.30, sy + sh * 0.13, sw * 0.06, rot=0.1)
    return f


def scr_roll(k):
    def f(sx, sy, sw, sh):
        k.c.set_source_rgb(*ls.SCREEN); k.c.rectangle(sx, sy, sw, sh); k.c.fill()
        ls.face3(k, sx + sw / 2, sy + sh * 0.42, sw / 150, roll=1.0)
    return f


def scr_q(k):
    def f(sx, sy, sw, sh):
        c = k.c
        c.set_source_rgb(*ls.SCREEN); c.rectangle(sx, sy, sw, sh); c.fill()
        c.select_font_face("Lilita One"); c.set_font_size(sh * 0.95)
        e = c.text_extents("?")
        c.move_to(sx + sw / 2 - e.x_advance / 2, sy + sh * 0.84); c.text_path("?")
        c.set_source_rgb(0.75, 0.10, 0.10); c.fill()
    return f


def canvas(draw, title, tint=(1.0, 0.96, 0.86), dim=0.0, ty=440):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1080, 1920)
    c = cairo.Context(surf)
    c.save(); c.scale(2, 2)
    k = kit.Ctx(c, 0)
    wall(c, tint, dim)
    c.save(); c.translate(270, 250); c.scale(1.12, 1.12); c.translate(-270, -250 - 44)                                # the group up under the title: no empty band (rule 1.7)
    draw(k, c)
    c.restore()
    c.restore()
    headline(c, title, ty)
    return surf


def cover_a():
    def d(k, c):
        rv.rush(k, 118, feet_for("RUSH", 455, 1.55), 1.55, "panic", "frantic", look=(0.9, 0.1), seed=639)
        pm.pam(k, 416, feet_for("PAM", 470, 1.5), 1.5, "stand", "peer", look=(-1, 0))
        dv.don(k, 270, feet_for("DON", 430, 1.9), 1.9, "stand", "panic", look=(0, 0.5))
        laptop(k, 130, 612, 280, scr_bald(k))
    return canvas(d, "BOLD. NOT BALD.")


def cover_b():
    def d(k, c):
        rv.rush(k, 120, feet_for("RUSH", 470, 1.5), 1.5, "panic", "frantic", look=(0.9, 0.2), seed=639)
        dv.don(k, 300, feet_for("DON", 430, 1.9), 1.9, "pleased", "pleased", look=(0, 0.4), chin=1)
        hy = 430
        c.set_source_rgba(0.45, 0.8, 1.0, 0.7); c.set_line_width(5); c.set_line_cap(1)
        c.move_to(300 + 62, hy + 6); c.line_to(300 + 64, hy + 40); c.stroke()
        kit.cut(k, [(364, hy + 36), (373, hy + 54), (371, hy + 63), (364, hy + 67), (357, hy + 63), (355, hy + 54)],
                (0.45, 0.8, 1.0), shadow=False, lw=1.8)
        laptop(k, 60, 640, 250, scr_roll(k))
    return canvas(d, "A POST ABOUT ME.", tint=(1.0, 0.93, 0.72))


def cover_c():
    def d(k, c):
        dv.don(k, 400, feet_for("DON", 420, 2.0), 2.0, "stand", "panic", look=(-0.9, 0.5))
        rv.rush(k, 215, feet_for("RUSH", 470, 2.0), 2.0, "panic", "frantic", look=(0.2, 0.9), seed=639)
        laptop(k, 150, 650, 270, scr_q(k))
    return canvas(d, "DID YOU MEAN BALD?", dim=0.06)


COVERS = (("A", cover_a), ("B", cover_b), ("C", cover_c))


def sheet(surfs, path):
    """Checks sheet (rules-covers 2): each cover at 270 px with the grid crop marked, and at 120x213."""
    n = len(surfs)
    o = cairo.ImageSurface(cairo.FORMAT_RGB24, n * 300 + 30 + n * 140, 560); c = cairo.Context(o)
    c.set_source_rgb(0.16, 0.16, 0.18); c.paint()
    for i, (name, s) in enumerate(surfs):
        x = 20 + i * 300
        c.save(); c.translate(x, 40); c.scale(0.25, 0.25); c.set_source_surface(s, 0, 0); c.paint(); c.restore()
        c.set_source_rgba(1, 0.2, 0.2, 0.9); c.set_line_width(1.5); c.set_dash([6, 4])
        c.rectangle(x, 40 + 60, 270, 360); c.stroke(); c.set_dash([])
        c.set_source_rgb(1, 1, 1); c.set_font_size(18); c.move_to(x, 28); c.show_text(name + "  (grid crop dashed)")
        x2 = n * 300 + 30 + i * 140
        c.save(); c.translate(x2, 40); c.scale(120 / 1080.0, 120 / 1080.0); c.set_source_surface(s, 0, 0); c.paint(); c.restore()
        c.set_source_rgb(1, 1, 1); c.move_to(x2, 28); c.show_text(name + " 120 px")
    o.write_to_png(path)


def main(out, with_sheet=False):
    os.makedirs(out, exist_ok=True)
    surfs = []
    for n, f in COVERS:
        s = f(); s.write_to_png(os.path.join(out, "pt_loop_cover_v1%s.png" % n)); surfs.append((n, s))
    if with_sheet:
        sheet(surfs, os.path.join(out, "pt_loop_cover_v1_checks.png"))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else ".", "--sheet" in sys.argv)
