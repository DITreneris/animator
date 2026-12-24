"""NEW FACES, season 2 (On the House): work-frame rigs for the four new people (character grill of 22 Dec).

Tomas's picks: new faces first; each neighbour has one wish (to be noticed, D91) and one tic; built as OUR rig plus
Gemini (lesson 300: the first frame is ours, Gemini paints over it, never a frame without hands); Mr. Vale is the
scarf and the tablet; six poses + four faces per face; names in the docs only (D81: nothing on screen).

Every figure is an existing canon rig with colours and costume swapped in and put back (as host_s2 and dh_cast do), so
nothing older changes:
  benny  the baker     <- dh_cast.repairman (the Client's heavy rig): white jacket, flour apron, paper cap
  otto   Dr. Otto, the dentist (Tomas 22 Dec, replaces the tailor) <- kit.person: light-blue scrubs, head mirror, mask down, a too-white smile
  flora  the florist   <- host_s2.host (the series' female rig): headscarf, green apron, a sprig in the pocket
  vale   Mr. Vale      <- kit.person, Don's height, drawn narrower: slick black hair, charcoal suit, silk scarf
The hands stay the rigs' own quiet hands: props are drawn on the prop row, never in a hand (no new hand job before
its row, docs/rules-hands-and-phones.md). The faces are the rigs' neutral; Gemini paints the four faces per person.

  python3 new_faces_s2.py [out_dir]  ->  new_faces_s2_v2_lineup.png, new_faces_s2_v2_feed.png"""
import math
import os
import sys
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "..", "..", "src")
sys.path.insert(0, SRC)
_cwd = os.getcwd(); os.chdir(SRC)
import canon_enforce as CE
CE.setup()
import cairo
import kit
from kit import Ctx, INK, cut, ellipse, rect
import dh_cast as dc
import host_s2 as hs
import of_cast as oc
import don_ps
os.chdir(_cwd)

# ---- colours (one strong colour each, none of the main cast's: lesson 244) -----------------------------------------
FLOUR = (0.98, 0.97, 0.93)
FLOUR_D = (0.85, 0.83, 0.77)
APRON_B = (0.96, 0.93, 0.84)
BAKER_RED = (0.78, 0.18, 0.16)          # the kiosk's red (location pack 01_Bagels): his neckerchief

TAPE = (0.98, 0.80, 0.18)               # the tailor's tape: the brightest thing on him
WAIST = (0.38, 0.36, 0.42)
WAIST_D = (0.27, 0.25, 0.30)
SHIRT_O = (0.97, 0.96, 0.92)
HAIR_W = (0.94, 0.93, 0.90)
PIN_RED = (0.74, 0.12, 0.14)

SAGE = (0.42, 0.58, 0.40)
SAGE_D = (0.30, 0.44, 0.29)
SCARF_F = (0.96, 0.62, 0.66)
PETAL = (0.93, 0.27, 0.40)
LEAF = (0.27, 0.55, 0.27)

CHAR = (0.17, 0.17, 0.21)
CHAR_L = (0.26, 0.26, 0.31)
SILK = (0.18, 0.66, 0.70)                # his scarf: teal silk (no one in the cast wears it)
SILK_D = (0.10, 0.46, 0.50)
SILK_DOT = (0.98, 0.80, 0.30)
HAIR_B = (0.09, 0.08, 0.10)
HAIR_BL = (0.30, 0.30, 0.36)

hs.OPTIONS["FLORA"] = dict(name="FLORA", hair=(0.55, 0.36, 0.18), shade=(0.40, 0.25, 0.11), shine=(0.78, 0.56, 0.32),
                          skin=(0.86, 0.66, 0.50), lips=(0.74, 0.36, 0.36), lips_dark=(0.52, 0.20, 0.20),
                          suit=(0.96, 0.94, 0.88), suit_sh=(0.84, 0.81, 0.74), stud=(0.86, 0.62, 0.18))


# ---- BENNY, the baker ------------------------------------------------------------------------------------------------
def benny(k, x, feet, s, seed=2100):
    old = dc.SUIT, dc.SUIT_L
    dc.SUIT, dc.SUIT_L = FLOUR, FLOUR_D
    try:
        o = dc.repairman(k, x, feet, s, case=False, seed=seed)
    finally:
        dc.SUIT, dc.SUIT_L = old
    co = dc.co
    c = k.c
    c.save(); c.translate(x, feet); c.scale(s, s)
    bt, hip = co.BT, co.HIP
    # v2 (audit 22 Dec): a pear, not the Client's trapezoid: a belly wider than the chest
    ellipse(k, 0, hip - 18, 84, 70, FLOUR, seed + 1, lw=2.4)
    cut(k, [(-40, bt + 14), (40, bt + 14), (58, hip - 10), (52, hip + 70), (-52, hip + 70), (-58, hip - 10)], APRON_B, lw=2.2)   # the apron, bib to knee
    c.set_source_rgb(*INK); c.set_line_width(1.8)
    c.move_to(-40, bt + 26); c.line_to(-28, bt - 6); c.stroke(); c.move_to(40, bt + 26); c.line_to(28, bt - 6); c.stroke()
    rect(k, -22, hip - 6, 44, 30, APRON_B, seed + 3, shadow=False, lw=1.6)                         # the front pocket
    # v3 (Gemini take C, Tomas 22 Dec): a triangle neckerchief over the bib, the knot at the throat, two short ends
    cut(k, [(-34, bt - 8), (34, bt - 8), (0, bt + 40)], BAKER_RED, shadow=False, lw=1.8)
    for sx in (-1, 1):
        cut(k, [(sx * 4, bt - 2), (sx * 26, bt + 18), (sx * 18, bt + 24), (sx * 2, bt + 6)], BAKER_RED, shadow=False, lw=1.6)
    ellipse(k, 0, bt - 2, 7, 6, BAKER_RED, seed + 2, shadow=False, lw=1.6)
    c.set_source_rgba(1, 1, 1, 0.95)                                                               # v2: ONE flour handprint
    hx_, hy_ = 20, bt + 86
    c.save(); c.translate(hx_, hy_); c.rotate(-0.25)
    c.arc(0, 0, 11, 0, 2 * math.pi); c.fill()
    for i, (fx, ln) in enumerate(((-9, 13), (-3, 16), (3, 16), (9, 13))):
        c.save(); c.translate(fx, -8); c.rotate((fx) * 0.02); c.rectangle(-2.6, -ln, 5.2, ln); c.fill(); c.restore()
    c.save(); c.translate(-11, 2); c.rotate(-0.9); c.rectangle(-2.6, -12, 5.2, 12); c.fill(); c.restore()
    c.restore()
    c.restore()
    hx, hy = o["head"]
    c.save(); c.translate(hx, hy); c.scale(s, s)                                                  # the paper cap
    cut(k, [(-50, -40), (50, -40), (46, -64), (32, -88), (0, -96), (-32, -88), (-46, -64)], FLOUR, lw=2.2)
    rect(k, -54, -48, 108, 16, FLOUR_D, seed + 8, shadow=False, lw=1.8)
    c.restore()
    return o


def _two_pass(k, x, feet, s, h, draw, head_s=1.0, head_dx=0.0, lift=0.0, tilt=0.0, cut_dy=10.0):
    """kit.person drawn twice: the body as it is, the head (above the neck) scaled, slid and lifted at the neck.
    draw(k) draws the whole figure (with its own head extras); returns draw's result for the body pass."""
    c = k.c
    neck = feet + (-300 * h + 78) * s
    cy = neck - cut_dy * s
    c.save(); c.rectangle(-9999, cy, 99999, 99999); c.clip(); o = draw(k); c.restore()
    c.save()
    c.translate(x + head_dx * s, neck - lift * s); c.rotate(tilt); c.scale(head_s, head_s); c.translate(-x, -neck)
    c.rectangle(-9999, -99999, 99999, 99999 + cy - 0.5); c.clip()
    draw(k)
    c.restore()
    if lift:                                                                    # the longer neck, in skin
        p = o.get("skin")
    return o


# ---- the kit.person costumes (OTTO, VALE) ----------------------------------------------------------------------------
def _legs(k, trousers, shoe, hem=-112, seed=0):
    """kit.person is one shape to the floor; these two cast a jacket hem, trousers and shoes on it."""
    c = k.c
    for sx in (-1, 1):
        cut(k, [(sx * 2, hem), (sx * 44, hem), (sx * 46, -6), (sx * 6, -6)], trousers, shadow=False, lw=1.8)
        ellipse(k, sx * 26, -5, 24, 8, shoe, seed + sx, shadow=False, lw=1.6)


SCRUB = (0.60, 0.76, 0.92)              # Dr. Otto: light-blue scrubs (Benny owns white)
SCRUB_D = (0.44, 0.60, 0.78)
MASK = (0.86, 0.94, 0.98)
MIRROR = (0.86, 0.88, 0.92)
TEETH_W = (1.0, 1.0, 0.98)
SKIN_O = (0.93, 0.78, 0.66)
HAIR_O = (0.33, 0.22, 0.14)


def _otto_costume(k, name, p, bt, seed):
    """Dr. Otto (Tomas 22 Dec: the dentist replaces the tailor): a side-buttoned tunic, matching trousers."""
    c = k.c
    _legs(k, SCRUB, (0.95, 0.95, 0.95), hem=-104, seed=seed + 50)
    c.set_source_rgb(*SCRUB_D); c.set_line_width(1.8); c.move_to(-46, -108); c.line_to(46, -108); c.stroke()
    cut(k, [(-14, bt), (14, bt), (0, bt + 22)], SKIN_O, shadow=False, lw=1.6)   # a small V at the neck
    c.set_source_rgb(*SCRUB_D); c.set_line_width(2.0)                            # the tunic's side opening, three buttons
    c.move_to(22, bt + 4); c.line_to(22, -112); c.stroke()
    for i in range(3):
        ellipse(k, 28, bt + 30 + i * 34, 3.4, 3.4, (0.96, 0.96, 0.98), seed + i, shadow=False, lw=1.0)
    rect(k, -36, bt + 40, 24, 22, SCRUB_D, seed + 9, shadow=False, lw=1.4)       # chest pocket, a pen in it
    c.set_source_rgb(0.20, 0.30, 0.60); c.set_line_width(3); c.move_to(-28, bt + 42); c.line_to(-28, bt + 30); c.stroke()


def _otto_head(k, hx, hy, s):
    """The head mirror on its band, over his neat dark side-parted hair."""
    c = k.c
    c.save(); c.translate(hx, hy); c.scale(s, s)
    cut(k, [(-50, -20), (-46, -34), (46, -34), (50, -20)], (0.24, 0.24, 0.28), shadow=False, lw=1.6)
    ellipse(k, -16, -38, 17, 17, MIRROR, 2295, lw=2)
    ellipse(k, -16, -38, 5, 5, (0.30, 0.30, 0.34), 2296, shadow=False, lw=1.2)
    c.set_source_rgba(1, 1, 1, 0.9); c.arc(-23, -44, 3.5, 0, 2 * math.pi); c.fill()
    c.restore()


def _otto_face(k, hx, hy, s):
    """His own smile: too white, too wide (the brightest thing at 270 px); the mask down under the chin."""
    c = k.c
    c.save(); c.translate(hx, hy); c.scale(s, s)
    c.set_source_rgb(*SKIN_O); c.rectangle(-16, 20, 32, 14); c.fill()           # the rig's mouth, replaced
    cut(k, [(-22, 22), (22, 22), (18, 32), (0, 36), (-18, 32)], TEETH_W, shadow=False, lw=2)
    c.set_source_rgb(*INK); c.set_line_width(1.1)
    for dx in (-12, -6, 0, 6, 12):
        c.move_to(dx, 22.5); c.line_to(dx, 31 - abs(dx) * 0.2); c.stroke()
    c.set_source_rgba(1, 1, 1, 0.95)                                            # the sparkle
    c.move_to(26, 14); c.line_to(28, 20); c.line_to(34, 22); c.line_to(28, 24); c.line_to(26, 30)
    c.line_to(24, 24); c.line_to(18, 22); c.line_to(24, 20); c.close_path(); c.fill()
    cut(k, [(-34, 40), (34, 40), (28, 56), (-28, 56)], MASK, shadow=False, lw=1.8)   # the mask, down
    c.set_source_rgb(0.70, 0.80, 0.88); c.set_line_width(1.2)
    for yy in (45, 50):
        c.move_to(-28, yy); c.line_to(28, yy); c.stroke()
    c.restore()


OTTO_H = 1.0
OTTO_S = 1.0


def otto(k, x, feet, s, seed=2200):
    s = s * OTTO_S
    kit.PEOPLE["OTTO"] = dict(skin=SKIN_O, body=SCRUB, hair=HAIR_O, h=OTTO_H)
    old, old_face = kit.BADGE_HOOK, kit.face_draw
    kit.BADGE_HOOK = _otto_costume

    def face(k_, fx, fy, face_, look, glasses=False, seed=0):
        old_face(k_, fx, fy, "neutral", look, glasses=glasses, seed=seed)
        _otto_face(k_, 0, fy - 4, 1.0)
        _otto_head(k_, 0, fy - 4, 1.0)
    kit.face_draw = face
    try:
        o = kit.person(k, "OTTO", x, feet, s, seed=seed, badge=True)
    finally:
        kit.BADGE_HOOK, kit.face_draw = old, old_face; del kit.PEOPLE["OTTO"]
    return o


def _vale_costume(k, name, p, bt, seed):
    c = k.c
    _legs(k, CHAR, (0.05, 0.05, 0.06), hem=-96, seed=seed + 50)
    c.set_source_rgb(*CHAR_L); c.set_line_width(1.6); c.move_to(-46, -100); c.line_to(46, -100); c.stroke()
    cut(k, [(-3, -100), (3, -100), (0, -118)], CHAR_L, shadow=False, lw=1.4)          # v2: the jacket's vent
    for sx in (-1, 1):                                                                # v2: built shoulders
        cut(k, [(sx * 26, bt - 2), (sx * 58, bt + 4), (sx * 56, bt + 26), (sx * 30, bt + 18)], CHAR, shadow=False, lw=1.8)
    for sx in (-1, 1):                                                                # cuffs showing
        pass
    for sx in (-1, 1):                                                          # narrow lapels, a black shirt
        cut(k, [(sx * 2, bt + 70), (sx * 16, bt + 2), (sx * 30, bt + 4), (sx * 14, bt + 74)], CHAR_L, shadow=False, lw=1.6)
    cut(k, [(-14, bt + 2), (14, bt + 2), (2, bt + 70), (-2, bt + 70)], (0.06, 0.06, 0.08), shadow=False, lw=1.4)
    # the scarf: once round the neck, both ends down his left side, one longer (the mark on his card)
    cut(k, [(-30, bt - 6), (30, bt - 6), (32, bt + 10), (-32, bt + 10)], SILK, shadow=False, lw=1.8)
    cut(k, [(10, bt + 6), (30, bt + 4), (36, bt + 150), (18, bt + 156)], SILK, shadow=False, lw=1.8)
    cut(k, [(26, bt + 6), (40, bt + 8), (46, bt + 104), (32, bt + 110)], SILK_D, shadow=False, lw=1.8)
    c.set_source_rgb(*SILK_DOT)
    for px, py in ((-18, bt + 2), (2, bt + 2), (22, bt + 40), (26, bt + 90), (28, bt + 130), (38, bt + 60)):
        c.arc(px, py, 2.6, 0, 2 * math.pi); c.fill()
    c.set_source_rgb(*INK); c.set_line_width(1.4)                               # fringe
    for t in range(4):
        c.move_to(19 + t * 5, bt + 156 - t); c.line_to(19 + t * 5, bt + 166 - t); c.stroke()


VALE_THIN = 0.86


VALE_TALL = 1.08                         # v2 (audit, and Tomas's "tall"): 8 % over Don, still narrower than the Client
GREY_T = (0.62, 0.62, 0.66)


def _vale_hair(k, hx, hy, s):
    """v2: combed straight back, the line a little receded, two grey temples (no quiff, no anime)."""
    c = k.c
    c.save(); c.translate(hx, hy); c.scale(s, s)
    top = [(53 * math.cos(math.radians(a_)), -16 - 44 * math.sin(math.radians(a_))) for a_ in range(0, 181, 15)]
    cut(k, [(48, -6)] + top + [(-48, -6), (-44, -22), (-26, -36), (0, -40), (26, -36), (44, -22)], HAIR_B, shadow=False, lw=2)
    for sx in (-1, 1):
        cut(k, [(sx * 48, -6), (sx * 44, -22), (sx * 52, -26), (sx * 54, -8)], GREY_T, shadow=False, lw=1.6)
    c.set_source_rgba(*HAIR_BL, 0.9); c.set_line_width(2.0); c.set_line_cap(1)
    for dx in (-22, -8, 8, 22):
        c.move_to(dx * 0.9, -38); c.curve_to(dx * 0.95, -46, dx, -50, dx * 1.05, -54); c.stroke()
    c.set_source_rgb(*INK); c.set_line_width(3.2)                               # brows: one raised
    c.move_to(-26, -14); c.line_to(-10, -16); c.stroke(); c.move_to(10, -20); c.line_to(26, -24); c.stroke()
    cut(k, [(-3, 0), (5, 0), (8, 18), (-1, 20)], (0.88, 0.70, 0.62), shadow=False, lw=1.6)        # a long angular nose
    c.restore()


def vale(k, x, feet, s, seed=2300):
    s = s * VALE_TALL
    c = k.c

    def draw(k_):
        kit.PEOPLE["VALE"] = dict(skin=(0.94, 0.80, 0.72), body=CHAR, hair=HAIR_B, h=1.12)
        old = kit.BADGE_HOOK
        kit.BADGE_HOOK = _vale_costume
        c.save(); c.translate(x, 0); c.scale(VALE_THIN, 1.0); c.translate(-x, 0)
        try:
            o = kit.person(k_, "VALE", x, feet, s, face="neutral", seed=seed, badge=True)
            _vale_hair(k_, o["head"][0], o["head"][1], s)
        finally:
            c.restore()
            kit.BADGE_HOOK = old; del kit.PEOPLE["VALE"]
        return o
    o = _two_pass(k, x, feet, s, 1.12, draw, head_s=0.92, tilt=-0.04, cut_dy=8)   # a longer, narrower head, chin up
    return o


# ---- FLORA, the florist ----------------------------------------------------------------------------------------------
FLORA_HAIR_LONG = [True]     # v3 (Gemini take C, Tomas 22 Dec): the hair falls to the shoulders behind her


def flora(k, x, feet, s, seed=2400):
    c = k.c
    c.push_group()
    o = hs.host(k, x, feet, s, option="FLORA", face_kind="smile", seed=seed)
    fig = c.pop_group()
    if FLORA_HAIR_LONG[0]:
        hx0, hy0 = o["head"] if isinstance(o, dict) and "head" in o else (x, feet - 330 * s)
        c.save(); c.translate(hx0, hy0); c.scale(s, s)
        cut(k, [(-52, -20), (-60, 40), (-58, 78), (-30, 84), (30, 84), (58, 78), (60, 40), (52, -20)],
            hs.OPTIONS["FLORA"]["hair"], lw=2)
        c.restore()
    c.set_source(fig); c.paint()
    hx, hy = o["head"] if isinstance(o, dict) and "head" in o else (x, feet - 330 * s)
    c.save(); c.translate(x, feet); c.scale(s, s)
    bt = (hy - feet) / s + 70                                                   # under the chin
    wy = (bt + 20 - 100) / 2.0
    cut(k, [(-34, bt + 20), (34, bt + 20), (28, wy), (40, -100), (-40, -100), (-28, wy)], SAGE, lw=2.2)  # v2: shorter, a waist
    rect(k, -34, wy - 4, 68, 9, SAGE_D, seed + 3, shadow=False, lw=1.6)                           # the apron's tie
    cut(k, [(30, wy), (48, wy + 22), (40, wy + 26), (28, wy + 6)], SAGE_D, shadow=False, lw=1.4)
    c.set_source_rgb(*INK); c.set_line_width(1.8)
    c.move_to(-34, bt + 22); c.line_to(-22, bt - 2); c.stroke(); c.move_to(34, bt + 22); c.line_to(22, bt - 2); c.stroke()
    py0 = wy + 18
    rect(k, 4, py0, 26, 22, SAGE_D, seed + 4, shadow=False, lw=1.6)                             # the pocket, a sprig in it
    c.set_source_rgb(*LEAF); c.set_line_width(2.4)
    c.move_to(17, py0 + 2); c.line_to(13, py0 - 26); c.stroke()
    for lx, ly in ((10, py0 - 12), (20, py0 - 18)):
        ellipse(k, lx, ly, 5, 3, LEAF, seed + 6, shadow=False, lw=1.0)
    ellipse(k, 13, py0 - 30, 7, 7, PETAL, seed + 7, shadow=False, lw=1.2)
    c.restore()
    c.save(); c.translate(hx, hy); c.scale(s, s)                                                  # the headscarf, knot up
    cut(k, [(-48, -26), (-40, -52), (-14, -64), (14, -64), (40, -52), (48, -26), (30, -38), (-30, -38)], SCARF_F, lw=2)
    c.set_source_rgb(1, 1, 1)
    for px, py in ((-28, -46), (-6, -56), (16, -54), (34, -42)):
        c.arc(px, py, 2.5, 0, 2 * math.pi); c.fill()
    for sx in (-1, 1):                                                          # v2: the knot off centre
        cut(k, [(22, -58), (22 + sx * 14, -76), (22 + sx * 18, -66)], SCARF_F, shadow=False, lw=1.6)
    c.set_source_rgb(*INK); c.set_line_width(5.5); c.set_line_cap(1)            # v2: the one lock that won't stay straight
    c.move_to(-26, -30); c.curve_to(-40, -16, -18, -8, -30, 4); c.stroke()
    c.set_source_rgb(*hs.OPTIONS["FLORA"]["hair"]); c.set_line_width(3.2)
    c.move_to(-26, -30); c.curve_to(-40, -16, -18, -8, -30, 4); c.stroke()
    c.set_source_rgb(0.72, 0.48, 0.34)                                          # freckles
    for px, py in ((-20, 8), (-14, 12), (-24, 13), (16, 9), (22, 12), (14, 13)):
        c.arc(px, py, 1.4, 0, 2 * math.pi); c.fill()
    c.restore()
    return o


# ---- the prop row: one prop per face, the thing his tic or his sale is about ----------------------------------------
def prop_bagel(k, x, y, s=1.0, seed=2500):
    c = k.c; c.save(); c.translate(x, y); c.scale(s, s)
    ellipse(k, 0, 0, 30, 22, (0.82, 0.58, 0.30), seed, lw=2.2)
    ellipse(k, 0, -2, 9, 6, kit.WALL, seed + 1, shadow=False, lw=1.6)
    c.set_source_rgb(1, 1, 1)
    for px, py in ((-16, -8), (12, -12), (18, 4), (-10, 10)):
        c.arc(px, py, 1.6, 0, 2 * math.pi); c.fill()
    c.restore()


def prop_tape(k, x, y, s=1.0, seed=2510):
    """Dr. Otto's prop: the little dental mirror on its long handle."""
    c = k.c; c.save(); c.translate(x, y); c.scale(s, s); c.rotate(-0.5)
    rect(k, -40, -4, 62, 8, (0.80, 0.82, 0.86), seed, lw=1.8)
    c.set_source_rgb(0.80, 0.82, 0.86); c.set_line_width(3); c.move_to(22, 0); c.line_to(36, -4); c.stroke()
    ellipse(k, 44, -6, 10, 10, MIRROR, seed + 1, lw=1.8)
    c.set_source_rgba(1, 1, 1, 0.9); c.arc(41, -9, 3, 0, 2 * math.pi); c.fill()
    c.restore()


def prop_sign(k, x, y, s=1.0, seed=2520):
    """Flora's crooked sign: the thing she keeps straightening (no letters: a flower drawn on it)."""
    c = k.c; c.save(); c.translate(x, y); c.scale(s, s); c.rotate(0.14)
    rect(k, -34, -22, 68, 44, (0.96, 0.94, 0.86), seed, lw=2.2)
    c.set_source_rgb(*LEAF); c.set_line_width(2.4); c.move_to(0, 14); c.line_to(0, -2); c.stroke()
    ellipse(k, 0, -6, 9, 9, PETAL, seed + 1, shadow=False, lw=1.4)
    c.restore()


def prop_tablet(k, x, y, s=1.0, seed=2530):
    c = k.c; c.save(); c.translate(x, y); c.scale(s, s)
    rect(k, -30, -40, 60, 80, (0.12, 0.12, 0.14), seed, lw=2.2)
    rect(k, -25, -34, 50, 66, (0.96, 0.96, 0.98), seed + 1, shadow=False, lw=1.2)
    cut(k, [(-14, 18), (-14, -10), (0, -22), (14, -10), (14, 18)], SILK, shadow=False, lw=1.4)    # a picture, getting bigger
    c.restore()


CAST = [("BENNY", "the baker", "waves at people who don't see him", benny, 0.56),
        ("DR. OTTO", "the dentist", "looks at your teeth, not your eyes", otto, 0.54),
        ("FLORA", "the florist", "straightens crooked things", flora, 0.58),
        ("MR. VALE", "the ad man", "brushes off dust that isn't there", vale, 0.60)]
CONTRA = {"BENNY": "a giant nobody sees", "DR. OTTO": "smiles brightest, nobody books him",
          "FLORA": "fixes everything but her own curl", "MR. VALE": "nobody can find his agency"}


def lineup(Z, W, H, F, labels=True):
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    c = cairo.Context(surf); k = Ctx(c, 0)
    c.set_source_rgb(*kit.WALL); c.paint()
    c.set_source_rgb(*kit.FLOOR); c.rectangle(0, F, W, H - F); c.fill()
    step = W / 7.0
    don_ps.don(k, step * 0.55, F, 0.60 * Z)
    for i, (n, role, tic, fn, sc) in enumerate(CAST):
        fn(k, step * (1.6 + i * 1.15), F, sc * Z)
    oc.client(k, step * 6.35, F, 0.56 * Z, look=(-1, 0))
    if labels:
        kit.text(k, "DON (scale)", step * 0.55, F + 34, 20, INK, font=kit.MONO)
        for i, (n, role, tic, fn, sc) in enumerate(CAST):
            xx = step * (1.6 + i * 1.15)
            kit.text(k, n, xx, F + 34, 24, INK)
            kit.text(k, role, xx, F + 60, 17, INK, font=kit.MONO)
            kit.text(k, tic, xx, F + 82, 14, INK, font=kit.MONO)
            kit.text(k, CONTRA[n], xx, F + 102, 14, (0.55, 0.12, 0.12), font=kit.MONO)
        kit.text(k, "CLIENT (scale)", step * 6.35, F + 34, 20, INK, font=kit.MONO)
    return surf, k


def main(out_dir):
    surf, k = lineup(2.0, 2400, 1300, 1080)
    k.c.set_source_rgb(*INK)
    kit.text(k, "SEASON 2 · NEW FACES · work frames v2 (rig + costume; Gemini paints looks, faces, hands)", 1200, 50, 28, INK)
    kit.text(k, "the hands are the rigs' quiet hands; props on the shelf, never in a hand before its row",
             1200, 86, 17, INK, font=kit.MONO)
    for i, fn in enumerate((prop_bagel, prop_tape, prop_sign, prop_tablet)):
        fn(k, 2400 / 7.0 * (1.6 + i * 1.15), 190, 1.4)
    p1 = os.path.join(out_dir, "new_faces_s2_v2_lineup.png"); surf.write_to_png(p1)
    f2, _ = lineup(0.5, 600, 340, 320, labels=False)                            # feed size: canon wide shot, halved
    p2 = os.path.join(out_dir, "new_faces_s2_v2_feed.png"); f2.write_to_png(p2)
    print("wrote", p1, p2)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else HERE)


# ---- order 14: the heads work frame (heads first, audit 22 Dec) ------------------------------------------------------
HEAD_CROP = {"DON": 1.0, "BENNY": 1.05, "DR. OTTO": 1.0, "FLORA": 1.0, "MR. VALE": 1.0, "CLIENT": 1.05}


def _figure_head(name, fn, sc, Z=4.0):
    """one figure drawn alone at Z, cropped to head and shoulders around the rig's own head point."""
    import numpy as np
    W, H = 1400, 2400
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    c = cairo.Context(surf); k = Ctx(c, 0)
    c.set_source_rgb(*kit.WALL); c.paint()
    o = fn(k, W / 2, H - 40, sc * Z)
    hx, hy = o["head"]
    im = np.ndarray((H, W, 4), np.uint8, surf.get_data())[..., :3].copy()
    r = 120 * sc * Z * HEAD_CROP[name]                                          # half the tile, in canvas px
    x0, y0 = int(hx - r), int(hy - 1.05 * r)
    return im[max(0, y0):int(y0 + 2.4 * r), max(0, x0):int(x0 + 2 * r)]


def heads_sheet(out_work, out_ref):
    import cv2, numpy as np
    figs = [("DON", lambda k, x, f, s: don_ps.don(k, x, f, s), 0.60),
            ("BENNY", benny, 0.56), ("DR. OTTO", otto, 0.54), ("FLORA", flora, 0.58), ("MR. VALE", vale, 0.60),
            ("CLIENT", lambda k, x, f, s: oc.client(k, x, f, s, look=(0, 0)), 0.56)]
    tiles = {}
    for n, fn, sc in figs:
        t = _figure_head(n, fn, sc)
        tiles[n] = cv2.resize(t, (500, 600), interpolation=cv2.INTER_AREA)

    def row(names, title):
        bg = np.full((720, 520 * len(names) + 20, 3), (int(kit.WALL[2] * 255), int(kit.WALL[1] * 255), int(kit.WALL[0] * 255)), np.uint8)
        for i, n in enumerate(names):
            bg[40:640, 20 + i * 520:520 + i * 520] = tiles[n]
            cv2.putText(bg, n, (40 + i * 520, 690), cv2.FONT_HERSHEY_SIMPLEX, 1.2, (40, 30, 30), 2, cv2.LINE_AA)
        cv2.putText(bg, title, (20, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (40, 30, 30), 2, cv2.LINE_AA)
        return bg
    cv2.imwrite(out_work, row(["BENNY", "DR. OTTO", "FLORA", "MR. VALE"], "WORK FRAME: repaint these four heads"))
    cv2.imwrite(out_ref, row(["DON", "CLIENT"], "REFERENCE ONLY: the series' style (do not copy their faces)"))
    print("wrote", out_work, out_ref)


# ---- order 15: the bodies work frame (after the heads, 22 Dec) --------------------------------------------------------
def bodies_sheet(out_work, out_ref, Z=2.0):
    """the four new faces full length in the lineup's own positions and scales, no labels (one ground line), and a
    separate scale reference: Don and the Client at the same Z."""
    W, H, F = 2100, 1200, 1140
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    c = cairo.Context(surf); k = Ctx(c, 0)
    c.set_source_rgb(*kit.WALL); c.paint()
    c.set_source_rgb(*kit.FLOOR); c.rectangle(0, F, W, H - F); c.fill()
    for i, (n, role, tic, fn, sc) in enumerate(CAST):
        fn(k, 262 + i * 525, F, sc * Z)
    surf.write_to_png(out_work)
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, 1050, H)
    c = cairo.Context(surf); k = Ctx(c, 0)
    c.set_source_rgb(*kit.WALL); c.paint()
    c.set_source_rgb(*kit.FLOOR); c.rectangle(0, F, 1050, H - F); c.fill()
    don_ps.don(k, 262, F, 0.60 * Z)
    oc.client(k, 787, F, 0.56 * Z, look=(-1, 0))
    surf.write_to_png(out_ref)
    print("wrote", out_work, out_ref)


# ---- the library heads laid on the rigs (board stand-in, as look_sheet_don_s2_v1 does for Don) ----------------------
LIB = os.path.join(HERE, "new_faces_library")
# per face: (width of the laid head in rig units, dx, dy from the rig's head point, in rig units); measured on a sheet
LAY = {"benny": (140, 0, -20), "otto": (128, 0, -14), "flora": (150, 0, 4), "vale": (124, 0, -8)}
_LAY_CACHE = {}


# where each rig's own head ends, below its head point, in rig units: the body is drawn clipped under this line so the
# rig's own head and face never show under the laid head (Tomas 22 Dec: "seni nepanaikinti")
CHIN = {"benny": 46, "otto": 44, "flora": 40, "vale": 44}


def body_only(k, name, draw, x, feet, s):
    """draw a rig without its head: once into nothing to find its head point, then clipped below the chin line."""
    c = k.c
    c.push_group(); o = draw(); c.pop_group()
    cy = o["head"][1] + CHIN[name] * s
    c.save(); c.rectangle(-9999, cy, 99999, 99999); c.clip(); draw(); c.restore()
    return o


def figure(k, name, num, x, feet, s, flip=False):
    """a new face for boards: the rig's body (its head removed) and the picked library head <num> on it."""
    fns = {"benny": benny, "otto": otto, "flora": flora, "vale": vale}
    o = body_only(k, name, lambda: fns[name](k, x, feet, s), x, feet, s)
    ls = s * (VALE_TALL if name == "vale" else 1.0)
    lay_head(k, name, num, o["head"][0], o["head"][1], ls, flip)
    return o


def lay_head(k, name, num, hx, hy, s, flip=False):
    """paint library head <name>/<num>.png over the rig's head at (hx, hy), scaled by the rig's s."""
    import numpy as np, cv2
    key = (name, num)
    if key not in _LAY_CACHE:
        im = cv2.imread(os.path.join(LIB, name, "%02d.png" % num), cv2.IMREAD_UNCHANGED)
        a = im[..., 3:4].astype(np.float32) / 255.0
        pre = np.dstack([(im[..., :3] * a).astype(np.uint8), im[..., 3]])          # cairo wants premultiplied BGRA
        pre = np.ascontiguousarray(pre)
        surf = cairo.ImageSurface.create_for_data(memoryview(pre), cairo.FORMAT_ARGB32, pre.shape[1], pre.shape[0])
        _LAY_CACHE[key] = (surf, pre, im.shape[1])
    surf, _, w0 = _LAY_CACHE[key]
    wid, dx, dy = LAY[name]
    k_ = wid * s / w0
    c = k.c
    c.save(); c.translate(hx + dx * s, hy + dy * s)
    c.scale(-k_ if flip else k_, k_); c.translate(-w0 / 2, -w0 / 2)
    c.set_source_surface(surf, 0, 0); c.paint()
    c.restore()
