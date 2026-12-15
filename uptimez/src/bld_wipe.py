"""Coming to the Meeting 3.5: Pam wipes the coffee machine where the guards' hands were (15 Dec, Tomas: "darom PAM
šluostymą, skiriam tam dėmesio").

The job has no row in the canon's table. The nearest solved work:
  - row "Polishing a glass" (Office Noir 2 v44): the cloth hand is a `fist` with the cloth on the rim, going round it;
  - lesson "a gesture misread three times takes a prop" (Secret Santa v6.2): a rag bunched OVER the hand
    (`ss6_props.cloth`) says the action, hides the hand, and moves (the press goes round, the corner lags).
So, per HANDS.md: silhouettes first (three ways to hold the cloth, four in all), two cold viewers, then the shot.

Pam stands behind the desk; the machine sits on it in front of her (the set draws it over her), so what she can reach
and we can see is its TOP (the guard bowed over it in 3.3) and its left edge. Her reach measured (pam_mf at 0.62): the
shoulder ~25 units right of her x and 133 above her feet, the arm 59.5 long; she steps to x 718, beside the machine (at 745 it hid her arm).

  python3 bld_wipe.py  ->  ../series/bld_wipe_v1_silhouettes.png, /tmp/ctm_wipe_<id>.png (unnamed, for the viewers)
"""
import math
import os

import cairo
import numpy as np
from PIL import Image, ImageDraw, ImageFont

import rv_board4_act1  # noqa: F401  (the board's setup: canon hands, Pam's canon switches)
import kit
import hands_ps as hp
import pam_mf as pm
import rv_props2 as p2
import rv_set_bp as S
import bp_set as bs
import ss6_props as sp

PAM_X, PAM_F, PAM_S = 712, S.BACK, 0.62           # v1b: beside the machine, so her arm is seen (at 745 the machine
                                                  # hid it: a rag floating on the lid). v1c, in the shot: 732, so the
                                                  # lid is within reach with the elbow bent (at 718 the arm went
                                                  # straight: the arm gate's POLE, "an arm like a pole")
# v1e: 712 again, with the wrist lower (WRIST): at 732 the stroke's left end put her hand beside her own cheek ("a hand
# at the cheek reads as a phone call"); here her head ends ~14 units left of the stroke
MIN_BEND = 35                                     # degrees: the arm gate fails under 20 (da_hand_gate POLE)
MACH = S.MARKS["machine"]                        # (800, 332, 0.62)
TOP = (770, 234)
LID_Y = 231                                       # the lid's top line (world)
STROKE = 6.0                                      # the wipe's stroke along the lid (units each side): the hand moves,
                                                  # the rag with it (a thing held is locked to the hand)
WRIST = (772, 252)                                # v1d, in the shot: the wrist just behind the machine's left edge, the
                                                  # fingertips over the lid under the rag (at TOP the hand stood up
                                                  # above the lid, fingers in the air: "a raised hand with a flag")                                  # the machine's lid, its left half (world)
EDGE = (760, 262)                                 # its left edge, upper third
SERIES = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "series")


def _hands(pose, x=PAM_X, gest=("quiet", "quiet")):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 8, 8)
    k = kit.Ctx(cairo.Context(s), 0)
    hp.reset(*gest)
    return pm.pam(k, x, PAM_F, PAM_S, pose, "stare")["hands"]


def solve(target, x=PAM_X, left=(-8, 0)):
    """Pam's screen-right arm to a world point: the kit's two angles found on a grid, the elbow low (a2 >= 0)"""
    best = None
    for a1 in range(0, 181, 4):
        for a2 in range(MIN_BEND, 151, 4):
            hx, hy = _hands(left + (a1, a2), x)[1]
            e = math.hypot(hx - target[0], hy - target[1])
            if best is None or e < best[0]:
                best = (e, a1, a2)
    e, a1, a2 = best
    for b1 in range(a1 - 4, a1 + 5):                                   # refine by the degree
        for b2 in range(max(MIN_BEND, a2 - 4), a2 + 5):
            hx, hy = _hands(left + (b1, b2), x)[1]
            ee = math.hypot(hx - target[0], hy - target[1])
            if ee < best[0]:
                best = (ee, b1, b2)
    return left + (best[1], best[2]), best[0]


SIDE = (771, 296)                                 # the side variant: the wrist at the machine's left edge, shoulder high
MODE = ["lid"]                                    # "lid" (round 2's F) or "side" (the colour test)


SHOULDER = (PAM_X + 25, 285)                      # Pam's screen-right shoulder (measured: pam_mf at 0.62)
CHECK_SOFT = 0.8                                  # the second review (15 Dec): the red about 20 % down


def _soft_fill(c, path, ox):
    """ss6_props._rag_fill with the checks at CHECK_SOFT of their alpha (the shared one untouched)"""
    import kit as _k
    path(); c.set_source_rgb(*sp.CLOTH); c.fill()
    c.save(); path(); c.clip()
    c.set_source_rgba(*sp.CHECK, 0.85 * CHECK_SOFT); c.set_line_width(2.6)
    for i in range(-8, 9):
        c.move_to(i * 6 + ox, -50); c.line_to(i * 6 + ox + 10, 50); c.stroke()
    c.set_source_rgba(*sp.CHECK, 0.55 * CHECK_SOFT)
    for i in range(-8, 9):
        c.move_to(-50, i * 6); c.line_to(50, i * 6 - 4); c.stroke()
    c.restore()
    path(); c.set_source_rgb(*_k.INK); c.set_line_width(1.8); c.stroke()


RAG_UP = [4.0]
REDRAW = [True]                                   # the hand drawn again over the rag (False: the rag over the hand)
SHAPE = ["fist"]                                  # v3 colour test 2/2: the glass-polisher's cloth hand, a `fist`
                                                  # over the rag (the rag over a hidden hand: "a napkin on her wrist")                                  # her wiping hand's row                                    # how far up the forearm's line the rag's centre sits from the wrist


def rag_press(k, hand, ph=0.0, s=1.05):
    """v3 (Q kept as the base, the second review): the rag pressed flat on the machine's front under her open hand,
    its top edge square under the palm, the bottom free: a wavy hem and one corner hanging that lags the stroke.
    Drawn after the machine; her hand is drawn again over it (hands_ps.redraw_at: the fingers over the thing held)."""
    c = k.c
    hx, hy = hand
    dx, dy = hx - SHOULDER[0], hy - SHOULDER[1]
    n = math.hypot(dx, dy) or 1.0
    cx, cy = hx + dx / n * RAG_UP[0], hy + dy / n * RAG_UP[0]   # along the forearm's line from the wrist
    a = 2 * math.pi * ph
    lag = 3.5 * math.sin(a - 1.3)                              # the hem lags the vertical stroke
    c.save(); c.translate(cx, cy); c.scale(s, s)

    def body():
        c.new_path(); c.move_to(-15, -14); c.line_to(14, -15); c.line_to(15, 6)
        c.curve_to(9, 9 + lag * 0.3, 3, 7 - lag * 0.3, -2, 9); c.curve_to(-7, 11, -12, 8 + lag * 0.2, -15, 9)
        c.close_path()

    def corner():
        c.new_path(); c.move_to(-14, 6); c.line_to(-3, 8); c.line_to(-9 + lag, 24); c.close_path()
    _soft_fill(c, corner, 0)
    _soft_fill(c, body, 0)
    c.restore()


def wrist_at(ph):
    """the wrist along the stroke at a phase of the rub (one turn: right, back, left, back), a little lift at the ends"""
    a = 2 * math.pi * ph
    if MODE[0] == "side":                                   # up and down the side
        return (SIDE[0] - 1.0 * abs(math.sin(a)), SIDE[1] + STROKE * math.cos(a))
    return (WRIST[0] + STROKE * math.cos(a), WRIST[1] - 1.5 * abs(math.sin(a)))


def cloth_bunch(k, x, y, ph=0.0, s=0.85):
    """Secret Santa's rag bunched over the hand (ss6_props.cloth), at Pam's scale"""
    sp.cloth(k.c, x, y, s, ph)


def cloth_tail(k, x, y, ph=0.0, s=0.85):
    """a rag held in the fist, its loose end hanging below the hand and swinging with the rub (the glass-polisher's)"""
    c = k.c
    sw = 4 * math.sin(2 * math.pi * ph - 1.2)
    c.save(); c.translate(x, y); c.scale(s, s)
    c.new_path(); c.move_to(-8, 2); c.curve_to(-12, 14, -6 + sw, 26, -2 + sw * 1.4, 34)
    c.line_to(10 + sw * 1.4, 31); c.curve_to(9, 20, 10, 10, 8, 2); c.close_path()
    c.set_source_rgb(0.96, 0.95, 0.92); c.fill_preserve()
    c.set_source_rgb(*kit.INK); c.set_line_width(1.6); c.stroke()
    c.restore()


def cloth_flat(k, x, y, ph=0.0, s=0.85, ang=0.0):
    """a rag spread flat on the lid under an open hand (the palm presses it)"""
    c = k.c
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    c.new_path(); c.move_to(-22, -4); c.line_to(20, -7); c.line_to(24, 5); c.curve_to(10, 8, -8, 9, -24, 6); c.close_path()
    c.set_source_rgb(0.96, 0.95, 0.92); c.fill_preserve()
    c.set_source_rgb(*kit.INK); c.set_line_width(1.6); c.stroke()
    c.restore()


def rag_drape(k, x, y, ph=0.0, s=0.85, lid=False, rub=True):
    """v2 (round 1: the bunch read "a cloud, cauliflower, steam" 2/2; "make it flat, a corner hanging"): a kitchen rag
    laid flat over the back of the hand, straight edges, one corner hanging below and swinging with the rub. lid: it
    lies on the lid and hangs over its front edge instead of down the hand."""
    c = k.c
    a = 2 * math.pi * ph
    ox, oy = (3.0 * math.cos(a), 1.6 * math.sin(a)) if rub else (0.0, 0.0)   # rub=False: the hand moves it
    sw = 4.0 * math.sin(a - 1.2)                           # the corner lags
    c.save(); c.translate(x + ox * s, y + oy * s); c.scale(s, s)

    def body():
        c.new_path()
        if lid:
            c.move_to(-20, -6); c.line_to(16, -7); c.line_to(19, 2); c.line_to(-22, 3); c.close_path()
        else:
            c.move_to(-14, -12); c.line_to(12, -13); c.line_to(14, 9); c.line_to(-13, 10); c.close_path()

    def corner():
        c.new_path()
        if lid:
            c.move_to(-8, 2); c.line_to(10, 2); c.line_to(4 + sw, 22); c.close_path()
        else:
            c.move_to(-12, 8); c.line_to(6, 9); c.line_to(-4 + sw, 30); c.close_path()
    sp._rag_fill(c, corner, ox)
    sp._rag_fill(c, body, ox)
    c.restore()


# each variant: (id, text, target, hand shape, cloth fn drawn over or under the hand)
VARIANTS_R1 = [
    ("A", "the rag bunched over her hand on the lid (Secret Santa's)", TOP, "quiet", "over", cloth_bunch),
    ("B", "a fist on the lid, the rag's end hanging from it (the glass-polisher's)", TOP, "fist", "over", cloth_tail),
    ("C", "an open palm pressing a flat rag on the lid", TOP, "palm", "under", cloth_flat),
    ("D", "the rag bunched over her hand at the machine's left edge", EDGE, "quiet", "over", cloth_bunch),
]
VARIANTS = [                                     # round 2: flat, a corner hanging (fresh viewers)
    ("E", "a flat rag over her hand pressed on the machine's left edge, a corner hanging", EDGE, "quiet", "over",
     rag_drape),
    ("F", "a flat rag on the lid under her hand, a corner hanging over its front", TOP, "quiet", "over",
     lambda k, x, y, ph=0.0: rag_drape(k, x + 4, y + 2, ph, lid=True)),
    ("H", "a flat rag over her hand lower on the left edge (mid height), a corner hanging", (761, 285), "quiet",
     "over", rag_drape),
]


def layers(variant, cam, ph=0.0):
    """three masks on their own surfaces: Pam (with her hand), the rag, the machine and the desk"""
    vid, txt, target, shape, order, fn = variant
    pose, err = solve(target)
    hand = _hands(pose, gest=("quiet", shape))[1]

    def surf(draw):
        s1 = cairo.ImageSurface(cairo.FORMAT_ARGB32, 540, 960)
        k1 = kit.Ctx(cairo.Context(s1), 0)
        k1.c.translate(270, 480); k1.c.scale(cam[2], cam[2]); k1.c.translate(-cam[0], -cam[1])
        draw(k1); s1.flush()
        return np.ndarray((960, s1.get_stride() // 4, 4), np.uint8, s1.get_data())[:, :540, 3].copy() > 30

    def pam_(k1):
        hp.reset("quiet", shape)
        pm.pam(k1, PAM_X, PAM_F, PAM_S, pose, "stare")
    hx, hy = hand
    cl = surf(lambda k1: fn(k1, hx, hy + (6 if shape == "palm" else 0), ph))
    mach = surf(lambda k1: (p2.machine(k1, *MACH, steam_on=False),
                            k1.c.rectangle(640, bs.TOP_FRONT, 300, 12), k1.c.set_source_rgb(0, 0, 0), k1.c.fill()))
    pam = surf(pam_)
    return pam, cl, mach, order, err


def tile(variant, cam=(790, 300, 1.82), ph=0.0):
    pam, cl, mach, order, err = layers(variant, cam, ph)
    im = np.full((960, 540), 255, np.uint8)
    im[pam] = 0                                       # Pam: black
    im[mach] = 120                                    # the machine and the desk: in front of her (the set's order)
    if order == "under":
        im[cl] = 200
        im[pam & cl] = 0
    else:
        im[cl] = 200                                  # the rag: light grey, over her hand
    # her arm over the machine's top: the part of Pam above the lid is in front of nothing
    return Image.fromarray(im).resize((270, 480), Image.LANCZOS), err


def main():
    f = ImageFont.truetype("DejaVuSans-Bold.ttf", 13); fs = ImageFont.truetype("DejaVuSans.ttf", 11)
    W = 20 + len(VARIANTS) * 286
    sh = Image.new("RGB", (W, 600), (255, 255, 255))
    d = ImageDraw.Draw(sh)
    d.text((20, 12), "3.5 Pam wipes the machine, round 2: a flat rag with a corner hanging (Pam black, the rag light grey)",
           fill=(0, 0, 0), font=f)
    for i, v in enumerate(VARIANTS):
        im, err = tile(v)
        x0 = 20 + i * 286
        sh.paste(im, (x0, 40))
        d.text((x0, 528), v[0], fill=(0, 0, 0), font=f)
        d.text((x0, 548), v[1][:44], fill=(60, 60, 60), font=fs)
        d.text((x0, 562), v[1][44:88], fill=(60, 60, 60), font=fs)
        d.text((x0, 578), "reach error %.1f units" % err, fill=(60, 60, 60), font=fs)
        im.save("/tmp/ctm_wipe_%s.png" % v[0])
    out = os.path.join(SERIES, "bld_wipe_v2_silhouettes.png")
    sh.save(out)
    print("wrote", out)


if __name__ == "__main__":
    main()
