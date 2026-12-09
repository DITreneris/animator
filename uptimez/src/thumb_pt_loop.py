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


def laptop(k, x, y, w, screen, desk=0.67):
    """on the desk: its top runs off the frame's bottom and hides the legs (crop legs, never faces)"""
    yd = y + w * desk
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


# ---------------------------------------------------------------- v2 (9 Dec, an outside review of v1: A wins, polish it)
RED = (0.90, 0.16, 0.14)


def headline2(c, lines, y, size, lw=20, gap=1.02):
    """Lines of (text, colour) runs, centred; the review's accent: the one word the joke turns on in red."""
    c.select_font_face("Lilita One")
    for li, runs in enumerate(lines):
        sz = size if not isinstance(runs, tuple) else runs[1]
        runs = runs if not isinstance(runs, tuple) else runs[0]
        c.set_font_size(sz)
        w = sum(c.text_extents(t).x_advance for t, _ in runs)
        while w > 990:
            sz -= 4; c.set_font_size(sz); w = sum(c.text_extents(t).x_advance for t, _ in runs)
        x = 540 - w / 2
        for pas in (0, 1, 2):
            xx = x
            for t, col in runs:
                if pas == 0:
                    c.move_to(xx + 8, y + 10); c.text_path(t); c.set_source_rgba(0, 0, 0, 0.35); c.fill()
                elif pas == 1:
                    c.move_to(xx, y); c.text_path(t); c.set_source_rgb(*INK); c.set_line_width(lw); c.set_line_join(1); c.stroke()
                else:
                    c.move_to(xx, y); c.text_path(t); c.set_source_rgb(*col); c.fill()
                xx += c.text_extents(t).x_advance
        nxt = lines[li + 1][1] if li + 1 < len(lines) and isinstance(lines[li + 1], tuple) else sz
        y += nxt * 0.80 * gap


def cover_a2(lines, ty, size, up=96, scale=1.12):
    """A improved: Don 5 % bigger and Pam 10 % smaller (he is the centre); his eyes on the laptop, theirs on him; the
    post's head bigger with a stronger shine; no badges cut by the laptop; the wall's edges 12 % darker; the laptop's
    base inside the grid crop; BALD. in red."""
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1080, 1920)
    c = cairo.Context(surf)
    c.save(); c.scale(2, 2)
    k = kit.Ctx(c, 0)
    wall(c, dim=0.12)
    c.save(); c.translate(270, 250); c.scale(scale, scale); c.translate(-270, -250 - up)
    rv.rush(k, 104, feet_for("RUSH", 462, 1.5), 1.5, "panic", "frantic", look=(1.0, -0.1), seed=639, badge=False)
    pm.pam(k, 424, feet_for("PAM", 478, 1.35), 1.35, "stand", "peer", look=(-1, 0), badge=False)
    dv.don(k, 268, feet_for("DON", 426, 2.0), 2.0, "stand", "panic", look=(0, 1.0), badge=False, stain=False)

    def scr(sx, sy, sw, sh):
        c.set_source_rgb(0.72, 0.85, 0.95); c.rectangle(sx, sy, sw, sh); c.fill()
        c.save(); c.translate(sx + sw / 2, sy + sh * 0.62); c.scale(1.10, 1.10); c.translate(-(sx + sw / 2), -(sy + sh * 0.62))
        ls.don_photo(k, sx, sy, sw, sh)
        c.restore()
        glint(c, sx + sw * 0.64, sy + sh * 0.14, sw * 0.16)
        glint(c, sx + sw * 0.27, sy + sh * 0.14, sw * 0.08, rot=0.1)
        glint(c, sx + sw * 0.80, sy + sh * 0.42, sw * 0.05, rot=0.5)
    laptop(k, 122, 618, 296, scr, desk=0.26)                           # the desk's far edge higher: no trouser legs beside the laptop
    c.restore(); c.restore()
    headline2(c, lines, ty, size)
    return surf


W_ = (1, 1, 1)
A2 = (("A2a", lambda: cover_a2([[("BOLD. NOT ", W_), ("BALD.", RED)]], 392, 136)),
      ("A2b", lambda: cover_a2([([("BOLD. NOT", W_)], 150), ([("BALD.", RED)], 230)], 356, 140, up=4, scale=1.0)),
      ("A2c", lambda: cover_a2([[("I SAID ", W_), ("BOLD!", RED)]], 392, 150)))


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
        c.set_source_rgba(0.3, 0.6, 1, 0.8); c.set_line_width(1); c.rectangle(x, 40, 270, 60); c.rectangle(x, 40 + 418, 270, 62); c.stroke()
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
    s2 = [("A (v1)", surfs[0][1])]
    for n, f in A2:
        s_ = f(); s_.write_to_png(os.path.join(out, "pt_loop_cover_v2%s.png" % n)); s2.append((n, s_))
    if with_sheet:
        sheet(s2, os.path.join(out, "pt_loop_cover_v2_checks.png"))
    dict(s2)["A2b"].write_to_png(os.path.join(out, "..", "pt_loop_cover.png"))   # Tomas picked A2b (9 Dec): the cover


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else ".", "--sheet" in sys.argv)
