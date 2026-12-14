"""Draw the traced hand in the film's style: flat skin (the macho's), the film's ink, the pen as a vector behind it."""
import sys, json, math, cairo
import os
import kit, cand_bc as cb
T = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "bc_pen_hand_trace.json")))
DROP = {0, 2, 3, 4, 6, 8, 10}   # wrist crumbs, the palm crease, the pen's leftovers by the thumb, the doubled left edge, specks
T["lines"] = [p for i, p in enumerate(T["lines"]) if i not in DROP]
# polish (13 Dec): the thumb's tip as one smooth curve, its pad on the pen's left edge (the traced tip had steps where
# the reference's pen crossed it); the left edge straight past the notch the sleeve strip left
o = T["outer"]
THUMB = [[206, 296], [207, 280], [204, 266], [196, 256], [183, 251], [168, 253], [155, 262], [143, 277], [131, 296],
         [119, 316], [108, 338]]
EDGE = [[86, 470], [94, 530], [101, 600], [121, 709]]
T["outer"] = o[:29] + THUMB + o[37:39] + EDGE + o[46:]
SKIN, INK = cb.M_SKIN, kit.INK
PEN, PEN_TIP = (0.45, 0.29, 0.62), (0.85, 0.85, 0.88)


def chaikin(p, n=2, closed=True):
    for _ in range(n):
        q = []
        m = len(p) if closed else len(p) - 1
        for i in range(m):
            a, b = p[i], p[(i + 1) % len(p)]
            q += [(0.75 * a[0] + 0.25 * b[0], 0.75 * a[1] + 0.25 * b[1]), (0.25 * a[0] + 0.75 * b[0], 0.25 * a[1] + 0.75 * b[1])]
        p = q
    return p


def path(c, pts):
    c.move_to(*pts[0])
    for p in pts[1:]:
        c.line_to(*p)
    c.close_path()


def hand(c):
    """In the reference's pixel units (the crop), wrist at the bottom."""
    (tx, ty), (bx, by) = T["pen"]
    ang = math.atan2(by - ty, bx - tx)
    L = math.hypot(bx - tx, by - ty) + 40            # on into the pads, hidden by them
    c.save(); c.translate(tx, ty); c.rotate(ang)
    c.set_line_cap(1)
    c.set_source_rgb(*INK); c.set_line_width(26); c.move_to(0, 0); c.line_to(L, 0); c.stroke()
    c.set_source_rgb(*PEN); c.set_line_width(17); c.move_to(14, 0); c.line_to(L, 0); c.stroke()
    c.set_source_rgb(*PEN_TIP); c.set_line_width(17); c.move_to(2, 0); c.line_to(14, 0); c.stroke()
    c.restore()
    path(c, chaikin(T["outer"], 3)); c.set_source_rgb(*SKIN); c.fill_preserve()
    c.set_source_rgb(*INK); c.set_line_width(9); c.set_line_join(1); c.stroke()
    c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
    for p in T["lines"]:
        path(c, chaikin(p, 1))
    c.set_source_rgb(*INK); c.fill_preserve(); c.set_line_width(3.5); c.stroke()   # inner lines as firm as the canon's
    c.set_fill_rule(cairo.FILL_RULE_WINDING)
    # the thumb's inner edge, where the pen had covered it in the reference: one stroke, the outline's width, one bend
    c.set_source_rgb(*INK); c.set_line_width(8); c.set_line_cap(1); c.set_line_join(1)
    c.move_to(197, 334); c.curve_to(204, 372, 196, 404, 178, 432); c.curve_to(170, 444, 166, 452, 168, 462); c.stroke()


def sheet(out):
    W, H = T["size"]
    big = cairo.ImageSurface(cairo.FORMAT_RGB24, W * 2 + 40, H + 70)
    c = cairo.Context(big); c.set_source_rgb(0.97, 0.96, 0.93); c.paint()
    c.set_source_rgb(0.1, 0.1, 0.1); c.select_font_face("Inter", 0, 1); c.set_font_size(20)
    c.move_to(14, 32); c.show_text("full size (the hand ~420 px)")
    c.save(); c.translate(0, 60); hand(c); c.restore()
    for i, s in enumerate((0.25, 0.12)):          # ~ film 540 close shot, ~ feed 270
        c.save(); c.translate(W + 40 + i * 230, 120); c.scale(s, s); hand(c); c.restore()
    c.move_to(W + 40, 100); c.set_font_size(16); c.show_text("~ film size      ~ phone 270")
    big.write_to_png(out)


if __name__ == "__main__":
    sheet(sys.argv[1])
