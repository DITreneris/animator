"""Office Noir 5: the props sheet v2 (outside review of v1, 30 Nov; Tomas: "tvarkom"). One row per prop:

  v1 (old, colour) | v2 (new, colour, its states) | v2 at about a medium shot's size, after the film's grey pass | the
  same at 270 px wide (the phone feed)

Each drawn by the function the film calls (props_on5 for v2). The grey pass is on5_board.grey_layer with the film's
accents (the one red, the antique gold), so what is left of a colour in the film shows.

  python3 on5_props_sheet_v2.py OUT.png
"""
import math
import sys
import cairo
import numpy as np
from kit import Ctx, INK

ROW_H, COL_W = 120, 210
FILM = 3.5                 # px at 1080 wide per prop unit in a medium shot (5.2: the bottle 1.5 x 0.52 x zoom 2.25 x 2)


def rows():
    import props_on5 as po
    import on5_board_b05 as b
    import mom_on5 as m5
    import don_on5 as dn
    import cabaret_on5 as cb
    import square_on5 as sq
    import pam_on5 as pm5
    import on4_cast as c4

    def fork_new(k, x, y, s):
        pm5.FORK_V2[0] = True
        try:
            pm5.fork(k, x - 32 * s, y, 0.0, s, stuck=False)
        finally:
            pm5.FORK_V2[0] = False
    return [
        ("yarn ball (new)", lambda k: None, lambda k: po.yarn_ball(k, 0, 0, 1.6), lambda k, s: po.yarn_ball(k, 0, 0, s)),
        ("knitting", lambda k: m5.knitting(k, -10, 0, 0.9), lambda k: po.knitting(k, -14, -8, 1.5),
         lambda k, s: po.knitting(k, -10, -6, s)),
        ("trumpet", lambda k: dn.trumpet(k, -40, 0, 0.6), lambda k: po.trumpet(k, -62, 0, 0.92, pressed=0),
         lambda k, s: po.trumpet(k, -66 * s, 0, s)),
        ("trumpet case + coins", lambda k: (k.c.translate(-sq.CASE_AT[0], -sq.CASE_AT[1] + 20), sq.case2(k.c)),
         lambda k: (po.case(k, -40, 34, 0.75, "open"), po.case(k, 58, 34, 0.55, "shut")), lambda k, s: po.case(k, 0, 30 * s, s)),
        ("poison + bow", lambda k: b.poison(k, 0, 32, 0.95, 0.0, True, bow=True),
         lambda k: (po.poison(k, -40, 36, 1.0), po.poison(k, 12, 30, 0.8, 0.0, cork_in=False, bow=True), po.poison(k, 60, -2, 0.8, 2.6, False, True)),
         lambda k, s: po.poison(k, 0, 24 * s, s)),
        ("cork", lambda k: b.cork_(k, 0, 0, 1.8), lambda k: (po.cork(k, -20, 0, 2.2), po.cork(k, 24, 0, 2.2, 1.1)),
         lambda k, s: po.cork(k, 0, 0, s)),
        ("glass", lambda k: b.glass_(k, 0, 22, 1.4),
         lambda k: (po.glass(k, -50, 30, 1.5, "full"), po.glass(k, 0, 30, 1.5, "tilted", -0.5), po.glass(k, 50, 30, 1.5, "empty")),
         lambda k, s: po.glass(k, 0, 18 * s, s)),
        ("Father's keys", lambda k: cb.keys(k, 0, -12, 0.9), lambda k: po.keys(k, 0, -40, 1.5),
         lambda k, s: po.keys(k, 0, -24 * s, s)),
        ("fork (head v2)", lambda k: pm5.fork(k, -40, 0, 0.0, 0.8, stuck=False), lambda k: fork_new(k, 0, 0, 1.4),
         lambda k, s: fork_new(k, 0, 0, s)),
        ("table lamp", lambda k: cb.table_lamp(k, 0, 26, 0.8), lambda k: (po.lamp(k, -30, 40, 1.3, True), po.lamp(k, 40, 40, 1.3, False)),
         lambda k, s: po.lamp(k, 0, 26 * s, s)),
        ("torch", lambda k: dn.torch(k, -20, 0, 0.5, 0.0, beam=False),
         lambda k: (po.torch(k, -84, -10, 1.0, 0.0, True, beam=60), po.torch(k, 10, 22, 0.9, 0.0, False)),
         lambda k, s: po.torch(k, -30 * s, 0, s)),
        ("beard", lambda k: dn.beard_loose(k, 0, 0, 0.5),
         lambda k: (po.beard(k, -58, -16, 0.9, 0, "on"), po.beard(k, 0, -16, 0.9, 0, "loose"), po.beard(k, 58, -6, 0.9, 0, "limp")),
         lambda k, s: po.beard(k, 0, -12 * s, s, 0, "on")),
        ("whistle", lambda k: c4.whistle(k.c, 0, 0, 1.2), lambda k: po.whistle(k, -20, 0, 2.0), lambda k, s: po.whistle(k, -18 * s, 0, s)),
    ]


def _film_cell(draw, wpx, hpx):
    """The prop at about film size on the set's grey, then the film's grey pass."""
    import on5_board as ob
    import mom_on5 as m5
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, wpx, hpx)
    c = cairo.Context(surf); c.set_source_rgb(0.42, 0.42, 0.44); c.paint()
    c.translate(wpx / 2, hpx / 2 + 4)
    draw(Ctx(c, 0), FILM / 2.0)                                  # the cell is drawn at half the 1080 frame's pixels
    ob.grey_layer(surf, ob.CHAR_G, 0.0, m5.ACCENTS5)
    return surf


def main(out, title=None, cols=None):
    import props_on5 as po
    items = rows()
    Z = 2
    W, H = int((COL_W * 3 + 120) * Z), int((ROW_H * len(items) + 50) * Z)
    sheet = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    c = cairo.Context(sheet); c.set_source_rgb(0.94, 0.93, 0.90); c.paint()
    c.scale(Z, Z)
    c.select_font_face("Inter", 0, 1); c.set_source_rgb(*INK); c.set_font_size(11)
    c.move_to(8, 16); c.show_text(title or "OFFICE NOIR 5 - THE PROPS v2 (30 Nov): three tones, the owner's character, the states the shots need")
    c.set_font_size(8.5)
    for i, t in enumerate(cols or ("v1 (old)", "v2 (new) and its states", "v2, medium shot, grey pass (1/2 of 1080)", "270 px")):
        c.move_to(8 + [0, COL_W, 2 * COL_W, 3 * COL_W][i] + 4, 36); c.show_text(t)
    notes = {r[0]: (r[1], r[2]) for r in po.SHEET}
    for i, (name, old, new, film) in enumerate(items):
        y0 = 42 + i * ROW_H
        for j, draw in enumerate((old, new)):
            x0 = 8 + j * COL_W
            c.save(); c.rectangle(x0, y0, COL_W - 6, ROW_H - 6); c.set_source_rgb(0.62, 0.62, 0.64); c.fill_preserve(); c.clip()
            c.translate(x0 + (COL_W - 6) / 2, y0 + 50)
            draw(Ctx(c, 0))
            c.restore()
        fs = _film_cell(film, int((COL_W - 6) * Z), int((ROW_H - 26) * Z))
        x0 = 8 + 2 * COL_W
        c.save(); c.translate(x0, y0); c.scale(1.0 / Z, 1.0 / Z); c.set_source_surface(fs, 0, 0); c.paint(); c.restore()
        small = cairo.ImageSurface(cairo.FORMAT_RGB24, fs.get_width() // 4, fs.get_height() // 4)   # 1080 -> 270
        cs = cairo.Context(small); cs.scale(0.25, 0.25); cs.set_source_surface(fs, 0, 0); cs.get_source().set_filter(cairo.FILTER_GOOD); cs.paint()
        c.save(); c.translate(8 + 3 * COL_W, y0); c.scale(1.0 / Z, 1.0 / Z); c.set_source_surface(small, 0, 0); c.paint(); c.restore()
        owner, states = notes.get(name, ("", ""))
        c.set_source_rgb(*INK); c.set_font_size(9); c.move_to(x0, y0 + ROW_H - 14); c.show_text("%s  (%s)" % (name, owner))
        c.set_font_size(6.4); c.move_to(x0, y0 + ROW_H - 5); c.show_text(states[:88])
    sheet.write_to_png(out)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "/tmp/on5_props_v2.png")
