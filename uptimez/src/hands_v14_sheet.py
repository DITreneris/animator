"""Row sheet_hold (14 Dec 2026, Tomas picked "Keturi pirštai ant lapo"): one hand holding a sheet up by its side edge,
the sheet seen from the front.

Why (animator, The Double Agent 15b, 14 Dec): `pinch` v9.1 was built for a thin rim (a tag, a temple, a strip seen
edge-on). On a sheet seen from the front the whole hand lies beside the page and only the pads touch its edge. Four cold
viewers of four (two rounds): "a fist butted against the edge, no fingers on the sheet, glued, a board". The same lesson
as press_two (13 Dec): the pads must lie ON the thing.

Two attempts, both drawn in two parts so that the sheet sits between the parts of the hand:
  thumb    part "back": wrist, palm and the four fingers (they go behind the sheet); the caller draws the sheet;
           part "front": the thumb lying on the sheet's front.
  fingers  part "back": wrist, palm and the thumb (behind the sheet); the sheet; part "front": the four fingers as one
           mitten over the sheet's front edge, their creases from w 10 (the female film hand is 12).
The frame is hands_ps.draw's: (0, 0) the wrist, +x along the forearm to the fingertips, s_ the thumb's side. The sheet's
edge crosses the hand at x = EDGE[attempt] * w; the sheet runs on from there along +x (the hold gate's rule: along the forearm).
The row is the `fingers` attempt (ROW below): Tomas's pick, 14 Dec. The blind test did not settle it
(docs/hands-sheet-hold-test-v1.md: `fingers` won round 1 2/2 and lost round 2 2/2 to `pinch`); what every answer agreed
on is that a hold reads when the sheet's edge sits between parts of the hand. `thumb` and `fingers2` stay as history."""
import math

import hands_ps as hp
import hands_v6 as h6
import hands_v9_pinch as h9

INK, LW = hp.INK, hp.LW
EDGE = {"thumb": 0.64, "fingers": 0.58, "fingers2": 0.66}   # where the sheet's edge crosses the hand, in hand units from the wrist


def _side(arm):
    return -1 if arm < 0 else 1


def _lw(w):
    return max(1.0, LW * min(1.0, w / 17.0))


def thumb_local(c, w, skin, arm, part):
    s_ = _side(arm)
    if part in ("back", "all"):
        h6.wrist(c, w, skin)
        h6._round_block(c, 0.36 * w, -0.40 * w, 1.06 * w, 0.34 * w, 0.20 * w, skin)       # the four, behind the sheet
        h6._round_block(c, 0.02 * w, -0.42 * w, 0.66 * w, 0.42 * w, 0.22 * w, skin)       # the palm
    if part in ("front", "all"):
        thb = [(0.16 * w, s_ * 0.30 * w), (0.56 * w, s_ * 0.31 * w), (0.90 * w, s_ * 0.24 * w), (1.14 * w, s_ * 0.10 * w)]
        h9._tapered(c, thb, 0.32 * w, 0.27 * w, INK, 2 * _lw(w))
        h9._tapered(c, thb, 0.32 * w, 0.27 * w, skin, 0.0)
        c.set_source_rgb(*skin)                                                           # its base runs into the palm
        c.new_path(); c.arc(0.20 * w, s_ * 0.24 * w, 0.15 * w, 0, 2 * math.pi); c.fill()


def fingers_local(c, w, skin, arm, part):
    s_ = _side(arm)
    if part in ("back", "all"):
        h6.wrist(c, w, skin)
        thb = [(0.14 * w, s_ * 0.28 * w), (0.48 * w, s_ * 0.34 * w), (0.78 * w, s_ * 0.30 * w)]   # behind the sheet
        h9._tapered(c, thb, 0.30 * w, 0.26 * w, INK, 2 * _lw(w))
        h9._tapered(c, thb, 0.30 * w, 0.26 * w, skin, 0.0)
        h6._round_block(c, 0.02 * w, -0.42 * w, 0.62 * w, 0.40 * w, 0.22 * w, skin)       # the palm
    if part in ("front", "all"):
        y0, y1 = (-0.44 * w, 0.24 * w) if s_ > 0 else (-0.24 * w, 0.44 * w)                # the four, away from the thumb
        h6._round_block(c, 0.34 * w, y0, 1.12 * w, y1, 0.20 * w, skin)
        c.set_source_rgb(*skin)                                                           # one piece with the palm
        c.rectangle(0.30 * w, y0 + 0.10 * w, 0.20 * w, (y1 - y0) - 0.20 * w); c.fill()
        if w >= 10:                                                                      # (14 Dec: from w 10, not 14: Pam's
            for q in (1, 2, 3):                                                          # film hand is w 12; without the
                yy = y0 + (y1 - y0) * q / 4.0                                            # lines two cold viewers of two read
                hp._crease(c, [(0.72 * w, yy), (1.06 * w, yy)], max(0.7, min(1.0, w / 15.0)))   # "a fist at the corner")


def fingers2_local(c, w, skin, arm, part):
    """Attempt 2 (blind test 14 Dec, 2/2 picked `fingers` over `thumb` and `pinch`; its faults: "a boxy comb, a glove",
    "no readable thumb", "the wrist joint cramped", "the detail dies at film size"). Four fingers of four lengths with
    round tips, one silhouette with the palm (outlines first, fills over them); the thumb's base a bump on the palm's
    thumb side, outside the sheet (its end is behind the sheet); more palm showing beside the edge; creases between the
    fingers from w >= 14, thin and short of the tips (without them the four read as a mitten, a fist again)."""
    s_ = _side(arm)
    lw = _lw(w)
    if part in ("back", "all"):
        h6.wrist(c, w, skin)
        hp._blob(c, 0.34 * w, s_ * 0.40 * w, 0.24 * w, 0.14 * w, skin, rot=s_ * 0.25)     # the thumb's base
        h6._round_block(c, 0.02 * w, -0.44 * w, 0.72 * w, 0.44 * w, 0.24 * w, skin)       # the palm
    if part in ("front", "all"):
        ys = [0.20, 0.00, -0.19, -0.36]                                                   # index (thumb side) ... little
        ends = [1.20, 1.26, 1.18, 1.04]
        th = [0.21, 0.21, 0.20, 0.18]
        fs = [[(0.52 * w, s_ * y * w), (e * w, s_ * (y * 0.92) * w)] for y, e in zip(ys, ends)]
        for col, extra in ((INK, 2 * lw), (skin, 0.0)):
            for f, t in zip(fs, th):
                h9._tapered(c, f, t * w, t * w, col, extra)
        c.set_source_rgb(*skin)                                                           # one piece with the palm
        y0, y1 = sorted((s_ * -0.42 * w, s_ * 0.26 * w))
        c.rectangle(0.44 * w, y0, 0.22 * w, y1 - y0); c.fill()
        if w >= 14:
            for a, b in zip(fs[:-1], fs[1:]):
                yy = (a[0][1] + b[0][1]) / 2
                hp._crease(c, [(0.78 * w, yy), (min(a[1][0], b[1][0]) - 0.04 * w, yy * 0.95)], 0.9)


ATTEMPTS = {"thumb": thumb_local, "fingers": fingers_local, "fingers2": fingers2_local}


ROW = "fingers"


def sheet_hold(c, x, y, w, d, skin, arm, part="all", attempt=None):
    """(x, y) the wrist, d the forearm's direction. Call with part="back", draw the sheet, call with part="front"."""
    c.save(); c.translate(x, y); c.rotate(math.atan2(d[1], d[0]))
    ATTEMPTS[attempt or ROW](c, w, skin, arm, part)
    c.restore()


def edge_point(x, y, w, d, attempt=None):
    """Where the sheet's edge crosses the hand: the sheet starts here and runs on along d."""
    n = math.hypot(*d) or 1.0
    e = EDGE[attempt or ROW]
    return (x + d[0] / n * e * w, y + d[1] / n * e * w)


# ---------------------------------------------------------------- the test sheet (blind: rows A, B, C, unnamed)
def _page(c, cx, cy, s, ang=0.04):
    c.save(); c.translate(cx, cy); c.rotate(ang); c.scale(s, s)
    top = [(-40 + i * 8, -60 + (3 if i % 2 else 0)) for i in range(11)]
    c.new_path(); c.move_to(*top[0])
    for p in top[1:] + [(40, 60), (-40, 60)]:
        c.line_to(*p)
    c.close_path(); c.set_source_rgb(0.97, 0.97, 0.95); c.fill_preserve()
    c.set_source_rgb(*INK); c.set_line_width(2.0 / s); c.stroke()
    c.set_source_rgb(0.15, 0.17, 0.22)
    c.select_font_face("sans-serif", 0, 1); c.set_font_size(13)
    for i, t in enumerate(("WITHOUT", "HIM")):
        e = c.text_extents(t); c.move_to(-e.width / 2, -8 + i * 22); c.show_text(t)
    c.set_source_rgb(0.70, 0.71, 0.74); c.set_line_width(2.4)
    for i, ww in enumerate((30, 24, 18)):
        c.new_path(); c.move_to(-30, 28 + i * 10); c.line_to(-30 + 2 * ww, 28 + i * 10); c.stroke()
    c.restore()


def _tile(c, ox, oy, z, which, w, skin, sleeve, ang, arm, black=False):
    """One hold in a 150 x 130 box (film units) at zoom z: a sleeve from the left, the hand, the sheet."""
    import cairo
    c.save(); c.translate(ox, oy); c.scale(z, z)
    d = (math.cos(ang), math.sin(ang))
    wx, wy = 52.0, 66.0 - 22.0 * math.sin(ang)                      # the wrist
    c.set_line_cap(1)                                               # the forearm: the canon's tapered sleeve, roughly
    for col, lw in ((INK, 0.66 * w + 2 * LW), (sleeve, 0.66 * w)):
        c.set_source_rgb(*col); c.set_line_width(lw)
        c.new_path(); c.move_to(wx - d[0] * 80, wy - d[1] * 80); c.line_to(wx - d[0] * 0.5 * w, wy - d[1] * 0.5 * w); c.stroke()
    c.set_line_cap(0)
    PS = 0.55
    if which == "pinch":
        px, py = wx + d[0] * 0.99 * w, wy + d[1] * 0.99 * w         # the pads on the edge (as the films draw it now)
        _page(c, px + 40 * PS - 2, py - 6, PS)
        h9.draw(c, wx, wy, w, skin, d, arm, "grip", rim=False)
    else:
        ex, ey = edge_point(wx, wy, w, d, which)
        sheet_hold(c, wx, wy, w, d, skin, arm, "back", which)
        _page(c, ex + 40 * PS, ey - 6, PS)
        sheet_hold(c, wx, wy, w, d, skin, arm, "front", which)
    c.restore()


def test_sheet(path, names=("thumb", "pinch", "fingers"), black=False):
    """Rows A, B, C (the order in names, unnamed on the picture); columns: level reach 4x, rising reach 4x, then both
    at film size (1x, a 540-wide frame) and at feed size (0.5x). Female hand (w 15) on a purple sleeve, male (17) white."""
    import cairo
    W, H = 150 * 4 * 2 + 150 * 2 + 75 * 2 + 60, 130 * 4 * len(names) + 40
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, int(W), int(H)); c = cairo.Context(surf)
    c.set_source_rgb(0.91, 0.87, 0.78); c.paint()
    FEM, MAL = (0.99, 0.86, 0.67), (0.96, 0.77, 0.67)
    for r, nm in enumerate(names):
        oy = 10 + r * 520
        c.set_source_rgb(0, 0, 0); c.select_font_face("sans-serif", 0, 1); c.set_font_size(34)
        c.move_to(12, oy + 44); c.show_text("ABC"[r])
        _tile(c, 50, oy, 4, nm, 15, FEM, (0.42, 0.27, 0.58), 0.0, -1)
        _tile(c, 50 + 600, oy, 4, nm, 17, MAL, (0.97, 0.97, 0.95), -0.60, 1)
        _tile(c, 50 + 1200, oy + 20, 1, nm, 15, FEM, (0.42, 0.27, 0.58), 0.0, -1)
        _tile(c, 50 + 1350, oy + 20, 1, nm, 17, MAL, (0.97, 0.97, 0.95), -0.60, 1)
        _tile(c, 50 + 1200, oy + 220, 0.5, nm, 15, FEM, (0.42, 0.27, 0.58), 0.0, -1)
        _tile(c, 50 + 1350, oy + 220, 0.5, nm, 17, MAL, (0.97, 0.97, 0.95), -0.60, 1)
    surf.write_to_png(path)
    return path


if __name__ == "__main__":
    import os
    import sys
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), "..", "the-blueprint", "rough_work",
                                                              "pic_hands", "sheet_hold_v1_blind.png")
    print(test_sheet(out))
