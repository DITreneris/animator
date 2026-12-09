"""Covers for the Downloads Expedition loop (docs/rules-covers.md; /cover 9 Dec 2026). No old cover: three versions,
each one emotion, one conflict, one object, one headline. Drawn with the film's own rigs and set (rush_dlx, kevin_v3,
dlx_set, the film's bars with a cover camera), never a film frame; Lilita One.
Usage: python3 thumb_dlx.py OUT_DIR [--sheet]"""
import math
import os
import sys
import cairo
import kit
from kit import file_sheet
import canon_hands
canon_hands.setup()
import hands_lr
import dlx_loop as L
import dlx_set as D
import rush_dlx as RX
import pam_mf as pm
import bp_set as bs

INK = (0.13, 0.11, 0.10)
W_ = (1, 1, 1)
RED = (0.90, 0.16, 0.14)
GOLD = (0.95, 0.74, 0.22)
L.BUBBLES[0] = False


def headline(c, lines, y, size, lw=22, gap=1.02):
    """thumb_pt_loop.headline2: lines of (text, colour) runs, centred, white on a thick ink outline."""
    c.select_font_face("Lilita One")
    for li, (runs, sz) in enumerate(lines):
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
        y += (lines[li + 1][1] if li + 1 < len(lines) else sz) * 0.80 * gap


def feet_for(who, hy, s):
    return hy - (-300 * kit.PEOPLE[who]["h"] + 78 - 44) * s


def wall(c, dim=0.10):
    c.set_source_rgb(*bs.WALL); c.paint()
    g = cairo.RadialGradient(270, 300, 40, 270, 380, 640)
    g.add_color_stop_rgba(0, 1.0, 0.96, 0.86, 0.75); g.add_color_stop_rgba(0.55, 1.0, 0.96, 0.86, 0.0)
    g.add_color_stop_rgba(1, 0.25, 0.2, 0.2, 0.38 + dim)
    c.set_source(g); c.paint()


def new():
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1080, 1920)
    c = cairo.Context(surf); c.scale(2, 2)
    return surf, c, kit.Ctx(c, 0)


def cover_a():
    """A. Exhausted. RUSH against the file: back from below with a beard to his chest, holding up the sheet; Pam behind
    him does not look up."""
    surf, c, k = new()
    wall(c)
    hands_lr.figure()
    with canon_hands.people():
        pm.pam(k, 452, feet_for("PAM", 600, 1.2), 1.2, "type", "stare", look=(-0.2, 0.9), badge=False)
    c.set_source_rgba(*bs.WALL, 0.28); c.rectangle(360, 0, 180, 960); c.fill()        # she is behind: a little paler
    kit.ARM_POSES["hold_l"] = (-62, -100, 8, 0)
    hands_lr.figure()
    with canon_hands.people(left="fist"):
        o = RX.rush_x(k, 262, feet_for("RUSH", 500, 2.2), 2.2, "hold_l", "dlx_after", beard=1, lamp=0.0, look=(0, 0))
    hx, hy = o["hands"][0]
    file_sheet(k, hx - 24, hy - 44, 176, 120, "", 7700, rot=-0.12)
    c.save(); c.translate(hx - 24, hy - 44); c.rotate(-0.12)
    kit.text(k, "(27)", 0, 12, 60, INK); c.restore()
    c.identity_matrix()
    headline(c, [([("FOUND THE", W_)], 128), ([("FINAL.", RED)], 230)], 360, 128)
    return surf


def cover_b():
    """B. A stare. RUSH against KEVIN: the lamp finds the intern who went down before him. Nobody moves."""
    surf, c, k = new()
    c.save(); c.translate(270, 560); c.scale(1.34, 1.34); c.translate(-270, -400)
    L._G[0] = L.STARTS[1] + 62
    L.bar2(k, 62)
    c.restore()
    g = cairo.LinearGradient(0, 0, 0, 330)                                            # the title's wall: the shaft's dark
    g.add_color_stop_rgba(0, 0.05, 0.05, 0.06, 0.96); g.add_color_stop_rgba(0.75, 0.05, 0.05, 0.06, 0.80); g.add_color_stop_rgba(1, 0.05, 0.05, 0.06, 0.0)
    c.set_source(g); c.rectangle(0, 0, 540, 330); c.fill()
    c.identity_matrix()
    headline(c, [([("IT'S IN", W_)], 150), ([("DOWNLOADS.", GOLD)], 176)], 390, 150)
    return surf


def cover_c():
    """C. Resigned. RUSH against the machine: the office shredder has his beard and is taking him down with it."""
    surf, c, k = new()
    c.save(); c.translate(270, 560); c.scale(1.12, 1.12); c.translate(-270, -540)
    L._G[0] = L.STARTS[7] + 44
    L.b8_shred(k, 44)
    c.restore()
    g = cairo.LinearGradient(0, 0, 0, 380)                                            # plain wall over the room's sign (rule 1.6)
    g.add_color_stop_rgba(0, *bs.WALL, 1.0); g.add_color_stop_rgba(0.8, *bs.WALL, 1.0); g.add_color_stop_rgba(1, *bs.WALL, 0.0)
    c.set_source(g); c.rectangle(0, 0, 540, 380); c.fill()
    c.identity_matrix()
    headline(c, [([("NEW", W_)], 170), ([("VERSION.", RED)], 190)], 390, 170)
    return surf


COVERS = (("A", cover_a), ("B", cover_b), ("C", cover_c))


def sheet(surfs, path):
    """Checks sheet (rules-covers 2): each cover at 270 px with the grid crop dashed and the app's bars boxed, and at 120x213."""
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
        hands_lr.reset_log()
        s = f(); s.write_to_png(os.path.join(out, "dlx_cover_v1%s.png" % n)); surfs.append((n, s))
        print(n, "hand/arm faults:", hands_lr.check(), [a[1][:50] for a in hands_lr.check_arms()])
    if with_sheet:
        sheet(surfs, os.path.join(out, "dlx_cover_v1_checks.png"))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else ".", "--sheet" in sys.argv)
