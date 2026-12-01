"""Office Noir 5: every prop on one sheet, each at a readable size (Tomas 30 Nov: "reikes rekvizitu list serijos"). Each cell is
drawn by the prop's own function, the one the film calls; the table is office-noir-5-props-v1.md.

  python3 on5_props_sheet.py OUT.png
"""
import math
import sys
import cairo
from kit import Ctx, INK

S = 1.0          # the props at the size they have beside a figure at scale 0.5, then the whole sheet x 2.4
Z = 2.4


def cells():
    import on5_board_b05 as b
    import umbrella_on5 as u
    import mom_on5 as m5
    import don_on5 as dn
    import cabaret_on5 as cb
    import square_on5 as sq
    import pam_on5 as pm5
    import on4_cast as c4
    return [
        ("umbrella, shut", "umbrella_on5.furled (v2; Mom's grip: hands_v4 handle_grip v5b)", lambda k: u.furled(k, 0, 18, -math.pi / 2 + 0.25, 0.42)),
        ("umbrella, open: the board", "umbrella_on5.open_three(stage 2): photos, red threads to Don", lambda k: u.open_three(k, 0, 10, 0.32, 1.0, 2)),
        ("knitting + yarn", "mom_on5.knitting, mom_on5.yarn (THE red)", lambda k: (m5.knitting(k, -10, 0, 0.8), m5.yarn(k, [(10, 4), (28, 14), (40, 30)]))),
        ("trumpet (gold)", "don_on5.trumpet", lambda k: dn.trumpet(k, -30, 0, 0.55)),
        ("trumpet case + coins", "square_on5.case2 (silver coins)", lambda k: (k.c.translate(-sq.CASE_AT[0], -sq.CASE_AT[1] + 20), sq.case2(k.c))),
        ("POISON + bow (new)", "on5_board_b05.poison(bow=True): Santa's gift 4.3, 5.2", lambda k: b.poison(k, 0, 30, 0.95, 0.0, cork=True, bow=True)),
        ("cork", "on5_board_b05.cork_", lambda k: b.cork_(k, 0, 0, 1.6)),
        ("glass", "on5_board_b05.glass_ (new: one function)", lambda k: b.glass_(k, 0, 22, 1.4)),
        ("Father's keys (gold)", "cabaret_on5.keys", lambda k: cb.keys(k, 0, -10, 0.9)),
        ("fork", "pam_on5.fork / fork_stuck3 (one size: x 1.9 of Pam)", lambda k: pm5.fork(k, -36, 0, 0.0, 0.6, stuck=False)),
        ("table lamp", "cabaret_on5.table_lamp", lambda k: cb.table_lamp(k, 0, 24, 0.8)),
        ("torch", "don_on5.torch (beam off here)", lambda k: dn.torch(k, -20, 0, 0.5, 0.0, beam=False)),
        ("beard, loose", "don_on5.beard_loose", lambda k: dn.beard_loose(k, 0, 0, 0.5)),
        ("whistle", "on4_cast.whistle (Noir 4)", lambda k: c4.whistle(k.c, 0, 0, 1.2)),
    ]


def main(out):
    cw, ch, cols = 150, 130, 4
    items = cells()
    rows = (len(items) + cols - 1) // cols
    W, H = int(cw * cols * Z), int((ch * rows + 40) * Z)
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    c = cairo.Context(surf)
    c.set_source_rgb(0.94, 0.93, 0.90); c.paint()
    c.scale(Z, Z)
    c.select_font_face("Inter", 0, 1); c.set_font_size(11); c.set_source_rgb(*INK)
    c.move_to(8, 18); c.show_text("OFFICE NOIR 5 - THE PROPS (each drawn by the function the film calls; sizes for reading, the film sizes are in the table)")
    for i, (name, fn, draw) in enumerate(items):
        x0, y0 = (i % cols) * cw, 40 + (i // cols) * ch
        c.save(); c.rectangle(x0 + 3, y0 + 3, cw - 6, ch - 6); c.set_source_rgb(0.62, 0.62, 0.64); c.fill_preserve()
        c.set_source_rgb(0.40, 0.40, 0.42); c.set_line_width(0.6); c.stroke(); c.restore()
        c.save(); c.rectangle(x0 + 3, y0 + 3, cw - 6, ch - 34); c.clip()
        c.translate(x0 + cw / 2, y0 + 52)
        try:
            draw(Ctx(c, 0))
        except Exception as e:                                   # said, not hidden
            c.restore(); c.save(); c.set_source_rgb(0.6, 0, 0); c.move_to(x0 + 8, y0 + 50); c.set_font_size(8)
            c.show_text("ERROR: %s" % str(e)[:40])
        c.restore()
        c.set_source_rgb(*INK); c.set_font_size(9.5); c.move_to(x0 + 8, y0 + ch - 20); c.show_text(name)
        c.set_font_size(6.2); c.set_source_rgb(0.18, 0.18, 0.2); c.move_to(x0 + 8, y0 + ch - 9); c.show_text(fn[:62])
    surf.write_to_png(out)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "/tmp/on5_props_v1.png")
