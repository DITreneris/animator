"""Covers for the Saved to Cloud loop (docs/rules-covers.md; /cover 11 Dec 2026). No old cover: three versions, each one
emotion, one conflict, one object, one headline. Drawn by the cut's own shot renderer (stc_cut2.frame) with a cover
camera and no bubbles, never a cropped film frame; the title on a plain wall; Lilita One.
Tomas 11 Dec: A (saved-to-cloud/stc_cover.png).
Usage: python3 thumb_stc.py OUT_DIR [--sheet]"""
import os
import sys
import cairo
import kit
import stc_cut2 as C
import stc_loop as L
import bp_set as bs
import stc_canon as sc

INK = (0.13, 0.11, 0.10)
W_ = (1, 1, 1)
RED = (0.90, 0.16, 0.14)
PINK = (0.93, 0.47, 0.55)
SKY = (0.60, 0.78, 0.94)
L.say = lambda *a, **k: None                            # no bubbles on a cover: the headline is the only words
C.L.say = L.say


def headline(c, lines, y, size, lw=22, gap=1.02):
    """thumb_dlx.headline: lines of (text, colour) runs, centred, white on a thick ink outline."""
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
                c.move_to(xx + (8 if pas == 0 else 0), y + (10 if pas == 0 else 0)); c.text_path(t)
                if pas == 0:
                    c.set_source_rgba(0, 0, 0, 0.35); c.fill()
                elif pas == 1:
                    c.set_source_rgb(*INK); c.set_line_width(lw); c.set_line_join(1); c.stroke()
                else:
                    c.set_source_rgb(*col); c.fill()
                xx += c.text_extents(t).x_advance
        y += (lines[li + 1][1] if li + 1 < len(lines) else sz) * 0.80 * gap


def new():
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1080, 1920)
    c = cairo.Context(surf); c.scale(2, 2)
    return surf, c, kit.Ctx(c, 0)


def shot(c, k, f, z, cx, cy, tx=270, ty=480):
    """The cut's own frame f through a cover camera: (cx, cy) of the shot at (tx, ty), zoom z."""
    c.save(); c.translate(tx, ty); c.scale(z, z); c.translate(-cx, -cy)
    C.frame(k, f)
    c.restore()


def plain_top(c, col, h, a_end=0.0):
    g = cairo.LinearGradient(0, 0, 0, h)
    g.add_color_stop_rgba(0, *col, 1.0); g.add_color_stop_rgba(0.78, *col, 1.0); g.add_color_stop_rgba(1, *col, a_end)
    c.set_source(g); c.rectangle(0, 0, 540, h); c.fill()


def cover_a():
    """A. Shock. Pam against the Cloud: her face at the moment 'Shared: everyone', her pink private page flying past."""
    surf, c, k = new()
    shot(c, k, 60, 1.50, 235, 560, 270, 560)
    c.save(); c.translate(415, 420); c.rotate(0.30)
    sc.page(k, 0, 0, s=0.50); c.restore()
    plain_top(c, bs.WALL, 250)
    c.identity_matrix()
    headline(c, [([("BLESS", W_)], 190), ([("YOU.", RED)], 210)], 380, 190)
    return surf


def cover_b():
    """B. Smug. Don against Pam: the boss she drew as a devil wears the horns, grinning; her doodle on his desk; she
    stares through the glass."""
    surf, c, k = new()
    shot(c, k, 230, 1.38, 360, 440, 300, 600)
    c.save(); c.translate(120, 760); c.rotate(-0.16)                      # her doodle, in front on his desk
    sc.page(k, 0, 0, s=0.46); c.restore()
    plain_top(c, bs.WALL, 250)
    c.identity_matrix()
    headline(c, [([("NICE.", W_)], 190), ([("SHARED.", RED)], 200)], 380, 190)
    return surf


def cover_c():
    """C. Dread. RUSH and Pam against the Cloud: it is stuffed with everything again, her page on it, and its eyes shut."""
    surf, c, k = new()
    shot(c, k, 490, 1.80, 380, 351, 270, 600)
    plain_top(c, bs.WALL, 250)
    c.identity_matrix()
    headline(c, [([("DON'T", W_)], 190), ([("SNEEZE.", RED)], 200)], 380, 190)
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
    for name, fn in COVERS:
        s = fn(); s.write_to_png(os.path.join(out, "stc_cover_%s.png" % name)); surfs.append((name, s))
    if with_sheet:
        sheet(surfs, os.path.join(out, "stc_cover_checks.png"))


if __name__ == "__main__":
    main(sys.argv[1], "--sheet" in sys.argv)
