"""Canon hand attempt v7 (Saved to Cloud, Tomas 10 Dec: "dvigubi riešai", review FAIL: "the wrist, the palm and the
thumb read as separate objects laid on each other"). Only the joint changes; the canon's wrist (hands_v6.wrist, the
arm's narrowest place) and each row's shape stay:
  - palm, fist: the block's edge across the wrist's mouth is hidden, the wrist's two lines run on to the block's edge:
    one outline for wrist and palm.
  - quiet: the mitten drawn first, the wrist over its base (one outline); the thumb a short ridge on the side
    hands_lr gives (a row of hands_v4.DRAW, so the canon's left-right rule reaches it), not an oval along the wrist.
Opt-in: enable() puts these into hands_v4.DRAW after canon_hands.setup(). Nothing else changes; disable() restores.
Waiting for the canon's process (bp_hand_sheet_v4 DRAWERS, bp_hand_compare, a blind test, Tomas's pick)."""
import math
import hands_ps as hp
import hands_v4 as hv
import hands_v6 as h6

INK = hp.INK
LW = hp.LW
WX0, WX1, WA, WB = -0.60, 0.10, 0.29, 0.22             # hands_v6.wrist: x0, x1 and the half widths there
_SAVED = {}


def _whalf(x):
    return WA + (WB - WA) * (x - WX0) / (WX1 - WX0)


def _mouth(c, w, skin, x_edge):
    """The wrist's mouth over the palm's edge at x_edge: skin between the wrist's lines, the lines run on to it."""
    h = _whalf(x_edge)
    c.new_path(); c.rectangle(x_edge - 0.09 * w, -(h - 0.045) * w, 0.17 * w, 2 * (h - 0.045) * w)
    c.set_source_rgb(*skin); c.fill()
    c.set_source_rgb(*INK); c.set_line_width(LW); c.set_line_cap(1)
    for sg in (-1, 1):
        c.new_path(); c.move_to((x_edge - 0.10) * w, sg * _whalf(x_edge - 0.10) * w); c.line_to(x_edge * w, sg * h * w); c.stroke()
    c.set_line_cap(0)


def palm(c, w, skin, arm):
    _SAVED["palm"](c, w, skin, arm)
    _mouth(c, w, skin, 0.0)


def fist(c, w, skin, arm):
    _SAVED["fist"](c, w, skin, arm)
    _mouth(c, w, skin, 0.02)


def quiet(c, w, skin, arm):
    s_ = h6._side(arm)
    hp._cap(c, [(0.36 * w, s_ * 0.22 * w), (0.62 * w, s_ * 0.30 * w)], 0.30 * w * 0.80, skin)   # the thumb: a ridge
    c.save(); c.translate(0.40 * w, 0); c.scale(0.56 * w, 0.40 * w)
    c.new_path(); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
    c.set_source_rgb(*skin); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(LW); c.stroke()
    for fy in (-0.12, 0.10):
        hp._crease(c, [(0.68 * w, -s_ * fy * w), (0.90 * w, -s_ * fy * w)], 1.3)
    xe = -0.04                                           # where the wrist's lines meet the mitten's outline
    h = _whalf(xe)
    c.new_path(); c.move_to(WX0 * w, -WA * w); c.line_to(xe * w, -h * w); c.line_to(xe * w, h * w); c.line_to(WX0 * w, WA * w)
    c.close_path(); c.set_source_rgb(*skin); c.fill()
    c.set_source_rgb(*INK); c.set_line_width(LW); c.set_line_cap(1)
    for sg in (-1, 1):
        c.new_path(); c.move_to(WX0 * w, sg * WA * w); c.line_to(xe * w, sg * h * w); c.stroke()
    c.set_line_cap(0)


def enable():
    if _SAVED:
        return
    _SAVED["palm"], _SAVED["fist"] = hv.DRAW["palm"], hv.DRAW["fist"]
    _SAVED["quiet"] = hv.DRAW.get("quiet")
    hv.DRAW["palm"], hv.DRAW["fist"], hv.DRAW["quiet"] = palm, fist, quiet


def disable():
    if not _SAVED:
        return
    hv.DRAW["palm"], hv.DRAW["fist"] = _SAVED["palm"], _SAVED["fist"]
    if _SAVED["quiet"] is None:
        hv.DRAW.pop("quiet", None)
    else:
        hv.DRAW["quiet"] = _SAVED["quiet"]
    _SAVED.clear()
