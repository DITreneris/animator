"""THE HOST, season 2 (On the House): the TV host. New character, look sheet v1 (three options, Tomas picks).

Tomas, 16 Dec (/grill-me): a new woman TV host. E1 she reports on the explosion at the building's door and interviews
the Client (a romance starts); E2 she interviews Don and makes him a star; E3 she dines with the Client on the terrace
and Sofia spills wine on her; in the finale she reports the Client's arrest on air.

Built like sofia_da: the series' female rig (sofia_ob through sofia_da), colours and parts swapped in and put back, so
nothing older changes. What makes her NOT Sofia at phone size (lesson 244: similar colour and pattern read as the same
object): a jaw-length bob (no ponytail, no long hair), a dark hair colour, a different skin tone, her own lip colour,
small studs (no drops, no hoops, no pearls), no UptimeZ badge (she is not staff), a single strong suit colour.
The microphone is a prop sheet only: holding it is a hand job with no canon row yet, so no hand holds it on this sheet.

  o = host(k, x, feet, s, option="A", face_kind="smile", look=(0, 0), seed=7)
  python3 host_s2.py [out]  ->  ../season-2/characters/host_s2_v1_sheet.png"""
import math
import sys
import cairo
import kit
import sofia_v4 as sf
import sofia_ss as ss
import sofia_bc as sbc
import sofia_ob as so
import sofia_cs as scs
import sofia_dh as sdh
import sofia_fs
import sofia_ps
import sofia_da as sd
from kit import Ctx, INK, cut, ellipse

OPTIONS = {
    #       hair,               hair shade,          hair shine,          skin,                lips,                suit,                suit shade,          stud
    "A": dict(name="A  black bob, cobalt suit",
              hair=(0.13, 0.12, 0.14), shade=(0.07, 0.07, 0.08), shine=(0.36, 0.36, 0.42),
              skin=(0.93, 0.76, 0.64), lips=(0.66, 0.10, 0.30), lips_dark=(0.42, 0.05, 0.18),
              suit=(0.12, 0.30, 0.72), suit_sh=(0.08, 0.20, 0.52), stud=(0.86, 0.62, 0.18)),
    "B": dict(name="B  copper bob, emerald suit",
              hair=(0.70, 0.30, 0.13), shade=(0.50, 0.19, 0.08), shine=(0.92, 0.56, 0.32),
              skin=(0.95, 0.80, 0.70), lips=(0.80, 0.30, 0.30), lips_dark=(0.55, 0.15, 0.15),
              suit=(0.07, 0.45, 0.33), suit_sh=(0.04, 0.32, 0.23), stud=(0.86, 0.62, 0.18)),
    "C": dict(name="C  dark-brown bob, ivory suit",
              hair=(0.30, 0.18, 0.11), shade=(0.18, 0.10, 0.06), shine=(0.55, 0.38, 0.26),
              skin=(0.78, 0.56, 0.42), lips=(0.62, 0.20, 0.24), lips_dark=(0.40, 0.10, 0.13),
              suit=(0.95, 0.93, 0.87), suit_sh=(0.80, 0.77, 0.70), stud=(0.86, 0.62, 0.18)),
}

_HAIR_MODS = (sf, ss, sofia_fs, sd, sofia_ps)
_SKIN_MODS = (sf, ss, sbc, so, scs, sdh, sofia_fs)
_RED_MODS = (sf, ss, sbc, so, scs, sdh, sofia_fs)


def bob(k, o, seed=0):
    """The jaw-length bob, drawn BEHIND the head (rig units, before the rig): only the part outside the face shows.
    A side part over her left; the ends turn in under the jaw line, clear of the face."""
    hy = sofia_fs.HY
    back = [(0, hy - 60), (34, hy - 55), (58, hy - 38), (66, hy - 8), (66, hy + 28), (63, hy + 52), (54, hy + 62),
            (40, hy + 60), (36, hy + 40), (-36, hy + 40), (-40, hy + 60), (-54, hy + 62), (-63, hy + 52),
            (-66, hy + 28), (-66, hy - 8), (-58, hy - 38), (-34, hy - 55)]
    cut(k, back, o["hair"], shadow=False, lw=2.2)
    c = k.c
    c.set_source_rgb(*o["shade"]); c.set_line_width(2.0); c.set_line_cap(1)
    for sx in (-1, 1):                                       # one inner line per side: the bob's turn, not strands
        c.move_to(sx * 58, hy + 2); c.curve_to(sx * 60, hy + 26, sx * 56, hy + 44, sx * 46, hy + 54); c.stroke()


def fringe(k, o, seed=0):
    """The side part's sweep over the crown (drawn AFTER the rig's sleek cap): one shape, one shine."""
    hy = sofia_fs.HY
    sweep = [(-50, hy - 30), (-36, hy - 52), (-6, hy - 60), (28, hy - 56), (52, hy - 40), (58, hy - 22),
             (40, hy - 34), (12, hy - 40), (-18, hy - 36)]
    cut(k, sweep, o["hair"], shadow=False, lw=2.0)
    c = k.c
    c.set_source_rgb(*o["shine"]); c.set_line_width(4.0); c.set_line_cap(1)
    c.move_to(-26, hy - 48); c.curve_to(-4, hy - 54, 20, hy - 52, 36, hy - 42); c.stroke()


def _stud(o):
    def stud(k, x, y, lgx=0.0, spark=0.0, seed=0):
        ellipse(k, x, y + 4, 4.2, 4.2, o["stud"], seed, shadow=False, lw=1.5)
    return stud


def _no_strand(k, seed):
    pass


def _no_pearl(k, x, y, r, seed, lw=1.5):
    pass                                                     # no bracelet: no pearls anywhere on her


def _suit_blazer(o):
    def blazer(k, body_top, seed):
        old = sd.SUIT[:]
        sd.SUIT[0], sd.SUIT[1] = o["suit"], o["suit_sh"]
        try:
            sd._interview_blazer(k, body_top, seed)
        finally:
            sd.SUIT[0], sd.SUIT[1] = old
    return blazer


def host(k, x, feet, s=1.0, option="A", face_kind="smile", look=(0, 0), seed=7, pose="stand"):
    o = OPTIONS[option]
    saved = []
    def patch(mods, name, val):
        for m in mods:
            if hasattr(m, name):
                saved.append((m, name, getattr(m, name)))
                setattr(m, name, val)
    patch(_HAIR_MODS, "HAIR", o["hair"]); patch(_HAIR_MODS, "HAIR_SHADE", o["shade"]); patch(_HAIR_MODS, "HAIR_SHINE", o["shine"])
    patch(_SKIN_MODS, "SKIN", o["skin"])
    patch(_RED_MODS, "RED", o["lips"]); patch(_RED_MODS, "RED_DARK", o["lips_dark"])
    patch((so,), "drop", _stud(o)); patch((so,), "strand", _no_strand); patch((so,), "pearl", _no_pearl)
    patch((sbc,), "BLAZER", o["suit"]); patch((sbc,), "BLAZER_EDGE", o["suit_sh"])
    old_pony, old_v5, old_suit = sd.PONY[0], sd.LOOK_V5[0], sd.SUIT[:]
    sd.PONY[0] = False; sd.LOOK_V5[0] = False
    sd.SUIT[0], sd.SUIT[1] = o["suit"], o["suit_sh"]
    c = k.c
    try:
        c.save(); c.translate(x, feet); c.scale(s, s)
        bob(k, o, seed)
        c.restore()
        out = sd.sofia(k, x, feet, s, pose=pose, face_kind=face_kind, look=look, seed=seed, badge=False,
                       tablet_kind="none")
        c.save(); c.translate(x, feet); c.scale(s, s)
        fringe(k, o, seed)
        c.restore()
        return out
    finally:
        sd.PONY[0], sd.LOOK_V5[0] = old_pony, old_v5
        sd.SUIT[0], sd.SUIT[1] = old_suit
        for m, name, val in reversed(saved):
            setattr(m, name, val)


def microphone(k, x, y, s=1.0, ang=0.0, flag=(0.12, 0.30, 0.72), seed=0, silhouette=False):
    """A hand microphone with a square flag (no logo, no letters: the series has no real brands). Prop sheet only."""
    c = k.c
    c.save(); c.translate(x, y); c.rotate(math.radians(ang)); c.scale(s, s)
    if silhouette:
        c.set_source_rgb(0, 0, 0)
        c.arc(0, 0, 13, 0, 2 * math.pi); c.fill()
        c.rectangle(-11, 12, 22, 20); c.fill()
        c.move_to(-6, 30); c.line_to(6, 30); c.line_to(4, 92); c.line_to(-4, 92); c.close_path(); c.fill()
        c.restore(); return
    cut(k, [(-6, 30), (6, 30), (4, 92), (-4, 92)], (0.16, 0.16, 0.18), shadow=False, lw=1.8)        # the handle
    cut(k, [(-11, 12), (11, 12), (11, 32), (-11, 32)], flag, shadow=False, lw=1.8)                    # the flag
    ellipse(k, 0, 0, 13, 13, (0.62, 0.64, 0.68), seed, shadow=False, lw=1.8)                         # the grille
    c.set_source_rgb(0.40, 0.42, 0.46); c.set_line_width(1.0)
    for d in (-6, 0, 6):
        c.move_to(-9, d); c.line_to(9, d); c.stroke()
    c.restore()


def sheet(out="../season-2/characters/host_s2_v1_sheet.png"):
    import don_ps
    import client_ob
    import hands_v4 as hv
    import canon_enforce as ch
    import os
    ch.setup()
    os.makedirs(os.path.dirname(out), exist_ok=True)
    W, H = 1080, 1240
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W * 2, H * 2)
    c = cairo.Context(surf); c.scale(2, 2); k = Ctx(c, 0)
    c.set_source_rgb(0.93, 0.89, 0.82); c.paint()

    def t(x, y, s_, size=12, bold=0):
        c.select_font_face("Inter", 0, bold); c.set_font_size(size); c.set_source_rgb(0.15, 0.15, 0.18)
        c.move_to(x, y); c.show_text(s_)

    t(30, 40, "THE HOST · season 2 · look sheet v1 · three options, Tomas picks", 20, 1)
    t(30, 62, "The series' female rig (as sofia_da), colours and parts swapped: a jaw-length bob, dark hair, her own skin"
      " and lips, small studs, no badge, one suit colour.", 11)
    t(30, 78, "Not Sofia at phone size is the test (lesson 244). The microphone is a prop sheet only: no canon row for"
      " holding it yet, so no hand holds it here.", 11)
    hv.enable()
    F = 400
    c.set_source_rgb(0.45, 0.40, 0.34); c.set_line_width(1.5); c.move_to(20, F); c.line_to(W - 20, F); c.stroke()
    don_ps.don(k, 90, F, 0.60)
    client_ob.client(k, 235, F, 0.52, pose="stand", face="confident")
    sd.LOOK_V5[0] = True
    sd.sofia(k, 390, F, 0.47, pose="stand", tablet_kind="none")
    sd.LOOK_V5[0] = False
    for i, opt in enumerate("ABC"):
        host(k, 560 + i * 170, F, 0.47, option=opt)
    for x, s_ in ((90, "Don 0.60"), (235, "the Client 0.52"), (390, "Sofia (E16 look)"), (560, "HOST A"), (730, "HOST B"),
                  (900, "HOST C")):
        t(x - 40, F + 22, s_, 11, 1 if s_.startswith("HOST") else 0)
    for i, opt in enumerate("ABC"):
        t(560 + i * 170 - 75, F + 38, OPTIONS[opt]["name"][3:], 10)

    y2 = F + 70
    t(30, y2, "FACES (option A shown; every option has the same faces)", 13, 1)
    for i, (fk, lab) in enumerate((("smile", "on air"), ("tight", "professional smile"), ("interested", "listening"),
                                   ("caught", "caught (E3: the wine)"))):
        x = 140 + i * 240
        c.save(); c.rectangle(x - 100, y2 + 12, 200, 200); c.clip()
        host(k, x, y2 + 12 + 470, 1.3, option="A", face_kind=fk)
        c.restore()
        c.set_source_rgb(0.15, 0.15, 0.18); c.set_line_width(1); c.rectangle(x - 100, y2 + 12, 200, 200); c.stroke()
        t(x - 95, y2 + 230, lab, 11)

    y3 = y2 + 262
    t(30, y3, "AT PHONE SIZE (a 270 px frame): Sofia beside each option", 13, 1)
    c.save(); c.translate(40, y3 - 40); c.scale(0.5, 0.5)
    for i, opt in enumerate("ABC"):
        bx = 40 + i * 640
        sd.LOOK_V5[0] = True
        sd.sofia(k, bx + 100, 330, 0.47, pose="stand", tablet_kind="none")
        sd.LOOK_V5[0] = False
        host(k, bx + 260, 330, 0.47, option=opt)
    c.restore()
    for i, opt in enumerate("ABC"):
        t(60 + i * 320, y3 + 150, "Sofia | host " + opt, 11)

    y4 = y3 + 185
    t(30, y4, "PROP: the microphone (no logo, no letters)", 13, 1)
    for i, opt in enumerate("ABC"):
        microphone(k, 110 + i * 110, y4 + 60, 1.0, flag=OPTIONS[opt]["suit"])
        t(85 + i * 110, y4 + 175, "flag " + opt, 10)
    microphone(k, 470, y4 + 60, 1.0, silhouette=True)
    t(445, y4 + 175, "silhouette", 10)
    c.save(); c.translate(560, y4 + 40); c.scale(0.5, 0.5)
    microphone(k, 40, 40, 1.0, flag=OPTIONS["A"]["suit"])
    c.restore()
    t(545, y4 + 175, "270 px", 10)
    hv.disable()
    surf.write_to_png(out)
    print("wrote", out)


# ---- v2: HOST D, "the TV diva" (16 Dec, after the outside review of v1: "office colleagues, not a TV star") ----------
# Tomas, 16 Dec: pick the dress that suits a TV star (she will need several dresses, a make-up and a manicure rig later);
# her love for the Client is for the ratings, and she is drawn to a man who can fix cars; Don fascinates her like a rare
# insect, with no attraction; she likes Dad and melts for his money and influence.
# Dress: champagne gold. Apart from every cast colour (Sofía charcoal / E10 fuchsia, Pam purple, Mom teal and mustard,
# Father black and burgundy, the Client olive); it pops on the studio's navy panel; Father's gold is her colour (money);
# and the E3 wine shows on it without a second costume.
D = dict(name="D  the TV diva",
         hair=(0.60, 0.26, 0.15), shade=(0.40, 0.15, 0.08), shine=(0.88, 0.50, 0.30),
         skin=(0.93, 0.72, 0.56), lips=(0.71, 0.11, 0.31), lips_dark=(0.45, 0.05, 0.18),
         suit=(0.94, 0.82, 0.55), suit_sh=(0.78, 0.63, 0.34), stud=(0.86, 0.62, 0.18))
OPTIONS["D"] = D
DRESS_SPARK = (1.0, 0.96, 0.80)
BLUSH = (0.94, 0.48, 0.50)


def mane(k, o, seed=0):
    """Voluminous shoulder-length waves, the parting on her left: more hair on the swept side. Behind the head."""
    hy = sofia_fs.HY
    pts = [(-20, hy - 66), (14, hy - 70), (48, hy - 58), (74, hy - 30), (82, hy + 4), (80, hy + 38), (88, hy + 62),
           (78, hy + 92), (60, hy + 100), (54, hy + 80), (44, hy + 92), (34, hy + 70), (-34, hy + 70), (-44, hy + 88),
           (-58, hy + 92), (-70, hy + 74), (-66, hy + 48), (-74, hy + 22), (-70, hy - 10), (-60, hy - 40), (-44, hy - 60)]
    cut(k, pts, o["hair"], shadow=False, lw=2.3)
    c = k.c
    c.set_source_rgb(*o["shade"]); c.set_line_width(2.2); c.set_line_cap(1)
    for sx, x0 in ((1, 64), (-1, 56)):                       # two waves per side: the curl, not strands
        c.move_to(sx * x0, hy + 6); c.curve_to(sx * (x0 + 12), hy + 24, sx * (x0 - 4), hy + 44, sx * (x0 + 10), hy + 66); c.stroke()
    c.set_source_rgb(*o["shine"]); c.set_line_width(3.6)
    c.move_to(70, hy - 16); c.curve_to(78, hy + 6, 74, hy + 24, 80, hy + 44); c.stroke()


def wave(k, o, seed=0):
    """The swept wave from the side parting over the crown and down past her right temple (after the rig's cap).
    It stops above the brows: nothing covers the face."""
    hy = sofia_fs.HY
    pts = [(-24, hy - 62), (6, hy - 66), (36, hy - 58), (58, hy - 40), (66, hy - 18), (62, hy + 4), (54, hy - 12),
           (44, hy - 30), (24, hy - 42), (0, hy - 44), (-20, hy - 46), (-36, hy - 40), (-30, hy - 54)]
    cut(k, pts, o["hair"], shadow=False, lw=2.0)
    c = k.c
    c.set_source_rgb(*o["shine"]); c.set_line_width(4.2); c.set_line_cap(1)
    c.move_to(-14, hy - 56); c.curve_to(10, hy - 60, 36, hy - 52, 52, hy - 34); c.stroke()


def dress(o):
    """The fitted dress: thin straps, a V neckline with the collarbones, the bust and hips wider than the waist
    (an hourglass built on the rig's torso: nothing narrower than the body under it, so no seam shows)."""
    def draw(k, body_top, seed):
        bt = body_top
        c = k.c
        col, sh = o["suit"], o["suit_sh"]
        cut(k, [(-40, bt - 8), (40, bt - 8), (40, bt + 8), (0, bt + 44), (-40, bt + 8)], o["skin"], shadow=False, lw=1.4)
        c.set_source_rgb(*_darker(o["skin"], 0.85)); c.set_line_width(1.4); c.set_line_cap(1)
        for sx in (-1, 1):                                   # the collarbones
            c.move_to(sx * 6, bt + 2); c.curve_to(sx * 14, bt - 1, sx * 22, bt, sx * 28, bt + 3); c.stroke()
        right = [(28, bt + 6), (38, bt + 2), (49, bt + 30), (46, bt + 52), (34, bt + 80), (36, bt + 94), (55, bt + 126),
                 (48, bt + 150), (40, bt + 168), (37, bt + 176)]
        left = [(-px, py) for px, py in reversed(right)]
        cut(k, [(0, bt + 46)] + right + left, col, shadow=False, lw=2.2)
        for sx in (-1, 1):                                   # the thin straps
            cut(k, [(sx * 30, bt + 7), (sx * 33, bt - 10), (sx * 36, bt - 10), (sx * 37, bt + 4)], col, shadow=False, lw=1.4)
        c.set_source_rgb(*sh); c.set_line_width(1.8)
        c.move_to(-30, bt + 88); c.curve_to(-38, bt + 104, -42, bt + 122, -36, bt + 168); c.stroke()
        c.move_to(-20, bt + 40); c.curve_to(-14, bt + 52, -6, bt + 56, 0, bt + 58); c.stroke()
        c.move_to(20, bt + 40); c.curve_to(14, bt + 52, 6, bt + 56, 0, bt + 58); c.stroke()
        c.set_source_rgb(*DRESS_SPARK)
        for (px, py, r) in ((30, bt + 112, 2.2), (-22, bt + 70, 1.8), (16, bt + 140, 1.6), (38, bt + 26, 1.6)):
            c.arc(px, py, r, 0, 2 * math.pi); c.fill()
        for col_, lw in ((INK, 2.4), (o["stud"], 1.1)):      # a fine gold chain, the drop at the V
            c.set_source_rgb(*col_); c.set_line_width(lw)
            c.move_to(-16, bt - 4); c.curve_to(-12, bt + 16, -5, bt + 26, 0, bt + 30)
            c.curve_to(5, bt + 26, 12, bt + 16, 16, bt - 4); c.stroke()
        ellipse(k, 0, bt + 33, 3.2, 4.2, o["stud"], seed + 3, shadow=False, lw=1.3)
    return draw


def _darker(col, f):
    return tuple(v * f for v in col)


def _lips_full(o):
    def lips(k, x, my, w=13):
        """40 % fuller closed lips with gloss (the review's P0)."""
        w = w * 1.25
        c = k.c
        c.move_to(x - w, my)
        c.curve_to(x - w * 0.6, my - 8, x - w * 0.25, my - 9, x, my - 5)
        c.curve_to(x + w * 0.25, my - 9, x + w * 0.6, my - 8, x + w, my)
        c.curve_to(x + w * 0.6, my + 12, x - w * 0.6, my + 12, x - w, my)
        c.close_path()
        c.set_source_rgb(*o["lips"]); c.fill_preserve()
        c.set_source_rgb(*o["lips_dark"]); c.set_line_width(1.5); c.stroke()
        c.move_to(x - w + 1, my); c.curve_to(x - 4, my + 2, x + 4, my + 2, x + w - 1, my); c.stroke()
        c.set_source_rgb(1, 1, 1)
        c.save(); c.translate(x - 4, my + 5); c.scale(4, 1.5); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.fill()
    return lips


def blush(k, seed=0):
    hy = sofia_fs.HY
    c = k.c
    c.save(); c.set_source_rgba(*BLUSH, 0.32)
    for sx in (-1, 1):
        c.save(); c.translate(sx * 33, hy + 22); c.scale(10, 6); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.fill()
    c.restore()


def diva(k, x, feet, s=1.0, face_kind="smile", look=(0, 0), seed=7, pose="stand", silhouette=False):
    """HOST D. silhouette=True draws her black (the review's acceptance gate: known by the silhouette alone)."""
    o = D
    saved = []
    def patch(mods, name, val):
        for m in mods:
            if hasattr(m, name):
                saved.append((m, name, getattr(m, name)))
                setattr(m, name, val)
    patch(_HAIR_MODS, "HAIR", o["hair"]); patch(_HAIR_MODS, "HAIR_SHADE", o["shade"]); patch(_HAIR_MODS, "HAIR_SHINE", o["shine"])
    patch(_SKIN_MODS, "SKIN", o["skin"])
    patch(_RED_MODS, "RED", o["lips"]); patch(_RED_MODS, "RED_DARK", o["lips_dark"])
    patch((so,), "drop", _stud(o)); patch((so,), "strand", _no_strand); patch((so,), "pearl", _no_pearl)
    patch((sbc,), "BLAZER", o["skin"]); patch((sbc,), "BLAZER_EDGE", _darker(o["skin"], 0.8))   # bare arms
    patch((sd,), "_interview_blazer", dress(o)); patch((sd,), "WHITE", o["skin"]); patch((sd,), "WHITE_SHADE", _darker(o["skin"], 0.85))
    patch((sf,), "lips", _lips_full(o))
    patch((ss,), "TIGHTS", _darker(o["skin"], 0.96)); patch((ss,), "PUMPS", o["stud"])
    old_pony, old_v5, old_suit = sd.PONY[0], sd.LOOK_V5[0], sd.SUIT[:]
    sd.PONY[0] = False; sd.LOOK_V5[0] = False
    sd.SUIT[0], sd.SUIT[1] = o["skin"], _darker(o["skin"], 0.8)          # the rig's sleeves: bare arms
    c = k.c
    if silhouette:
        c.push_group()
    try:
        c.save(); c.translate(x, feet); c.scale(s, s)
        mane(k, o, seed)
        c.restore()
        out = sd.sofia(k, x, feet, s, pose=pose, face_kind=face_kind, look=look, seed=seed, badge=False,
                       tablet_kind="none")
        c.save(); c.translate(x, feet); c.scale(s, s)
        wave(k, o, seed)
        if face_kind in ("smile", "flirty", "wink"):
            blush(k, seed)
        c.restore()
        return out
    finally:
        if silhouette:
            pat = c.pop_group()
            c.save(); c.set_source_rgb(0, 0, 0); c.mask(pat); c.restore()
        sd.PONY[0], sd.LOOK_V5[0] = old_pony, old_v5
        sd.SUIT[0], sd.SUIT[1] = old_suit
        for m, name, val in reversed(saved):
            setattr(m, name, val)




# ---- v3 (16 Dec, after the outside review of v2, Tomas: "include the traits that fit") -------------------------------
# Taken: a narrower waist with the hips kept (an hourglass the arms do not hide), a lower sweetheart neckline, fuller
# glossy lips with a cupid's bow, almond eyes with heavier upper lids, the hem just above the knee, longer legs
# (the rig's own leg shear, opt-in), asymmetric hair (one side over her shoulder, the other tucked to show the ear and
# a bigger gold earring), a thin gold bracelet, a weight-on-one-leg stance, and her own eight faces.
# Not taken here: a longer neck and a narrower jaw (the rig's head and neck are shared; a change there is a rig change),
# the raspberry manicure (the canon hands have no nails: it is the manicure rig, later, as Tomas said).
EAR_GOLD = (0.90, 0.66, 0.18)
TEETH = (0.99, 0.98, 0.96)
MOUTH_IN = (0.42, 0.05, 0.12)
LEG_LIFT = 14                                                # the legs, 14 % longer (lift in rig units over a 100 leg)


def _almond(k, x, y, o, look, seed, lid=-3.0, wide=0.0, small=False):
    """One almond eye: corners at +-12, the outer corner lifted; the upper lid comes down to `lid` (heavier = larger)."""
    c = k.c
    top, bot = 12.5 + wide, 9.0 + wide * 0.6
    def path():
        c.move_to(x - o * 13, y + 1)
        c.curve_to(x - o * 6, y - top, x + o * 8, y - top - 1, x + o * 14, y - 3)
        c.curve_to(x + o * 8, y + bot, x - o * 6, y + bot, x - o * 13, y + 1)
        c.close_path()
    path(); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(2.0); c.stroke()
    lx, ly = look
    pr = 3.4 if small else 5.6
    px_, py_ = x + lx * 4, y + 1 + ly * 3
    c.save(); path(); c.clip()
    c.set_source_rgb(*INK); c.arc(px_, py_, pr, 0, 2 * math.pi); c.fill()
    c.set_source_rgb(1, 1, 1); c.arc(px_ + 1.7, py_ - 1.9, 1.5, 0, 2 * math.pi); c.fill()
    if lid > -top:                                           # the lid: skin over the top, its edge a heavy line
        c.set_source_rgb(*SKIN_NOW[0]); c.rectangle(x - 16, y - top - 4, 32, top + 4 + lid); c.fill()
    c.restore()
    c.set_source_rgb(*INK); c.set_line_width(4.0); c.set_line_cap(1)
    ly_ = max(lid, -top + 2)
    c.move_to(x - o * 12, y + 1)
    c.curve_to(x - o * 6, y + ly_ - 2, x + o * 6, y + ly_ - 3, x + o * 13, y - 3); c.stroke()
    c.set_line_width(3.2)                                    # the wing, lifted
    c.move_to(x + o * 12, y - 3); c.line_to(x + o * 20, y - 10); c.stroke()
    c.set_line_width(2.2)
    for ax, ln in ((4, 4.0), (8, 4.5), (11, 4.0)):            # three lashes on the lid
        u = (ax / 13.0) ** 2                                # on the lid's curve, from the middle to the lifted corner
        ay = y + (ly_ - 2.5) * (1 - u) - 3 * u
        c.move_to(x + o * ax, ay); c.line_to(x + o * (ax + 2.5), ay - ln); c.stroke()


def _brows(k, x, y, l0, l1, r0, r1):
    """Arched brows: (outer, inner) heights for each, relative to the eye line."""
    c = k.c
    c.set_source_rgb(*INK); c.set_line_width(3.6); c.set_line_cap(1)
    c.move_to(x - 28, y + l0); c.curve_to(x - 22, y + min(l0, l1) - 6, x - 14, y + min(l0, l1) - 5, x - 8, y + l1); c.stroke()
    c.move_to(x + 8, y + r1); c.curve_to(x + 14, y + min(r0, r1) - 5, x + 22, y + min(r0, r1) - 6, x + 28, y + r0); c.stroke()


def _lips_closed(k, x, my, w=17, up=0.0, tilt=0.0):
    """Full closed lips with a defined cupid's bow and gloss. up > 0 lifts the corners (a closed smile);
    tilt lifts the right corner only (asymmetric)."""
    c = k.c
    l, r = (x - w, my - up), (x + w, my - up - tilt)
    c.move_to(*l)
    c.curve_to(x - w * 0.6, my - 9, x - w * 0.25, my - 10, x, my - 6)
    c.curve_to(x + w * 0.25, my - 10, x + w * 0.6, my - 9, *r)
    c.curve_to(x + w * 0.55, my + 11 - up * 0.3, x - w * 0.55, my + 11 - up * 0.3, *l)
    c.close_path()
    c.set_source_rgb(*LIPS_NOW[0][0]); c.fill_preserve()
    c.set_source_rgb(*LIPS_NOW[0][1]); c.set_line_width(1.6); c.stroke()
    c.move_to(l[0] + 1, l[1]); c.curve_to(x - 5, my + 2 - up * 0.4, x + 5, my + 2 - up * 0.4, r[0] - 1, r[1]); c.stroke()
    if SOFT_GLOSS[0]:                                        # v5: one highlight only, the rig's own gloss line
        return
    c.set_source_rgb(1, 1, 1)
    c.save(); c.translate(x - 4, my + 5); c.scale(4.5, 1.6); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.fill()


def _smile_open(k, x, my, w=19, h=12, teeth=True):
    """The TV smile: wide, the upper teeth showing, full raspberry lips around it."""
    c = k.c
    def path():
        c.move_to(x - w, my - 6)
        c.curve_to(x - w * 0.5, my - 2, x + w * 0.5, my - 2, x + w, my - 6)
        c.curve_to(x + w * 0.85, my + h * 1.1, x - w * 0.85, my + h * 1.1, x - w, my - 6)
        c.close_path()
    path(); c.set_source_rgb(*MOUTH_IN); c.fill()
    if teeth:
        c.save(); path(); c.clip()
        c.set_source_rgb(*TEETH); c.rectangle(x - w, my - 6, 2 * w, 5.5); c.fill()
        c.restore()
    path(); c.set_source_rgb(*LIPS_NOW[0][0]); c.set_line_width(4.6); c.set_line_join(1); c.stroke()
    c.set_source_rgb(*LIPS_NOW[0][1]); c.set_line_width(1.2)
    c.move_to(x - w - 2, my - 5); c.line_to(x - w + 1, my - 2); c.stroke()
    c.move_to(x + w + 2, my - 5); c.line_to(x + w - 1, my - 2); c.stroke()
    c.set_source_rgba(1, 1, 1, 0.8); c.set_line_width(1.6); c.set_line_cap(1)
    c.move_to(x - 6, my + h - 1); c.line_to(x + 2, my + h - 1); c.stroke()


SKIN_NOW = [D["skin"]]
LIPS_NOW = [(D["lips"], D["lips_dark"])]
FACES_V3 = {
    # kind: (lid L, lid R, look extra, brows (lo, li, ro, ri), mouth, wide)
    "darling":   (-9, -9, None, (-20, -22, -20, -22), "open", 0.0),
    "sweetheart": (-9, "wink", None, (-24, -26, -20, -22), "closed_up", 0.0),
    "empathy":   (-9, -9, None, (-17, -30, -17, -30), "pout", 0.0),
    "scandal":   (-12, -12, None, (-27, -28, -27, -28), "grin", 1.5),
    "flirt":     (-3, -3, (0.6, 0.2), (-22, -24, -27, -26), "tilt", 0.0),
    "judge":     (-2, -2, None, (-16, -16, -32, -26), "closed_up", 0.0),
    "offair":    (-1, -1, (-0.7, 0.3), (-15, -15, -15, -15), "flat", 0.0),
    "onair":     (-11, -11, None, (-25, -27, -25, -27), "open_big", 1.0),
    "wine":      (-14, -14, None, (-26, -38, -26, -38), "shock", 2.5),
}


def face_v3(k, x, y, kind="darling", look=(0, 0), seed=0):
    """HOST D's own face: almond eyes, arched brows, full lips; her eight faces and E3's wine."""
    spec = FACES_V3.get(kind) or FACES_V3["darling"]
    ll, lr, extra, br, mouth, wide = spec
    lk = extra if extra is not None else look
    c = k.c
    for sx, lid in ((-17, ll), (17, lr)):
        o = -1 if sx < 0 else 1
        if lid == "wink":
            c.set_source_rgb(*INK); c.set_line_width(4); c.set_line_cap(1)
            c.arc(x + sx, y + 4, 10, math.pi * 1.15, math.pi * 1.85); c.stroke()
            c.set_line_width(3); c.move_to(x + sx + 9, y - 2); c.line_to(x + sx + 16, y - 8); c.stroke()
            continue
        _almond(k, x + sx, y, o, lk, seed + sx, lid=lid, wide=wide, small=(kind == "wine"))
    _brows(k, x, y, *br)
    my = y + 31
    if mouth == "open":
        _smile_open(k, x, my, 19, 12)
    elif mouth == "open_big":
        _smile_open(k, x, my, 23, 15)
    elif mouth == "closed_up":
        _lips_closed(k, x, my, 18, up=4)
    elif mouth == "pout":
        _lips_closed(k, x, my + 1, 13, up=-2)
    elif mouth == "grin":
        _lips_closed(k, x, my, 22, up=7)
    elif mouth == "tilt":
        _lips_closed(k, x + 1, my, 17, up=1, tilt=6)
    elif mouth == "flat":
        _lips_closed(k, x + 2, my, 15, up=-1)
    elif mouth == "shock":
        _smile_open(k, x, my + 1, 14, 16, teeth=True)


def mane_v3(k, o, seed=0):
    """Behind the head: big soft waves, long on her right (screen left), short and tucked on her left (screen right),
    so the ear and the earring show."""
    hy = sofia_fs.HY
    pts = [(-18, hy - 70), (20, hy - 72), (46, hy - 62), (62, hy - 44), (66, hy - 18), (62, hy + 6), (58, hy + 22),
           (52, hy + 26), (36, hy + 40), (-36, hy + 50), (-58, hy + 84), (-74, hy + 92), (-86, hy + 70), (-78, hy + 44),
           (-86, hy + 18), (-80, hy - 14), (-72, hy - 40), (-52, hy - 62)]
    cut(k, pts, o["hair"], shadow=False, lw=2.3)
    c = k.c
    c.set_source_rgb(*o["shade"]); c.set_line_width(2.2); c.set_line_cap(1)
    c.move_to(-66, hy - 10); c.curve_to(-78, hy + 12, -62, hy + 34, -76, hy + 60); c.stroke()


def lock_v3(k, o, body_top, seed=0):
    """In front: the long side's waves fall over her right shoulder (screen left), outside the face."""
    hy = sofia_fs.HY
    bt = body_top
    pts = [(-50, hy - 30), (-40, hy - 10), (-46, hy + 20), (-40, hy + 44), (-48, bt + 10), (-40, bt + 34),
           (-52, bt + 52), (-66, bt + 46), (-60, bt + 24), (-72, bt + 6), (-66, hy + 40), (-74, hy + 12), (-66, hy - 14)]
    cut(k, pts, o["hair"], shadow=False, lw=2.2)
    c = k.c
    c.set_source_rgb(*o["shine"]); c.set_line_width(3.6); c.set_line_cap(1)
    c.move_to(-58, hy - 8); c.curve_to(-64, hy + 16, -56, hy + 36, -60, bt + 12); c.stroke()
    c.set_source_rgb(*o["shade"]); c.set_line_width(2.0)
    c.move_to(-52, hy + 30); c.curve_to(-58, bt - 4, -50, bt + 20, -58, bt + 40); c.stroke()


def wave_v3(k, o, seed=0):
    """Over the crown: the side parting on her right, one soft wave sweeping across and down past her left temple,
    stopping above the brow."""
    hy = sofia_fs.HY
    pts = [(-26, hy - 64), (4, hy - 70), (34, hy - 62), (56, hy - 44), (64, hy - 22), (58, hy - 4), (50, hy - 20),
           (40, hy - 34), (20, hy - 42), (-2, hy - 46), (-22, hy - 44), (-40, hy - 36), (-36, hy - 52)]
    cut(k, pts, o["hair"], shadow=False, lw=2.0)
    c = k.c
    c.set_source_rgb(*o["shine"]); c.set_line_width(4.2); c.set_line_cap(1)
    c.move_to(-16, hy - 58); c.curve_to(10, hy - 64, 36, hy - 54, 52, hy - 34); c.stroke()
    c.set_source_rgb(*o["shade"]); c.set_line_width(2.0)
    c.move_to(-26, hy - 62); c.curve_to(-30, hy - 52, -34, hy - 46, -38, hy - 40); c.stroke()   # the parting


def earring_v3(k, o, seed=0):
    """The visible earring (screen right): a gold stud and a gold hoop drop, bigger than v2's studs."""
    hy = sofia_fs.HY
    ex, ey = 52, hy + 22
    c = k.c
    ellipse(k, ex, ey, 4.4, 4.4, EAR_GOLD, seed, shadow=False, lw=1.5)
    for col, lw in ((INK, 4.6), (EAR_GOLD, 2.6)):
        c.set_source_rgb(*col); c.set_line_width(lw)
        c.arc(ex, ey + 14, 10, 0, 2 * math.pi); c.stroke()


def dress_v3(o, shift=4.0):
    """The sweetheart dress: bare shoulders, a lower sweetheart line with the collarbones, the waist in, the hips out
    (shifted `shift` to her weight side), the hem just above the knee."""
    def draw(k, body_top, seed):
        bt = body_top
        c = k.c
        col, sh = o["suit"], o["suit_sh"]
        cut(k, [(-42, bt - 8), (42, bt - 8), (44, bt + 30), (-44, bt + 30)], o["skin"], shadow=False, outline=False)
        c.set_source_rgb(*_darker(o["skin"], 0.85)); c.set_line_width(1.4); c.set_line_cap(1)
        for sx in (-1, 1):
            c.move_to(sx * 6, bt + 2); c.curve_to(sx * 14, bt - 1, sx * 22, bt, sx * 30, bt + 4); c.stroke()
        f = shift
        right = [(0, bt + 34), (10, bt + 24), (24, bt + 22), (36, bt + 26), (45, bt + 34), (44, bt + 56),
                 (31, bt + 92), (31 + f, bt + 104), (53 + f, bt + 128), (50 + f, bt + 150), (40, bt + 168)]
        left = [(0, bt + 34), (-10, bt + 24), (-24, bt + 22), (-36, bt + 26), (-45, bt + 34), (-44, bt + 56),
                (-31, bt + 92), (-31 + f, bt + 104), (-49 + f, bt + 128), (-46 + f, bt + 150), (-36, bt + 168)]
        cut(k, right + list(reversed(left)), col, shadow=False, lw=2.2)
        c.set_source_rgb(*sh); c.set_line_width(1.8); c.set_line_cap(1)
        c.move_to(-28, bt + 96); c.curve_to(-40 + f, bt + 112, -44 + f, bt + 130, -34, bt + 164); c.stroke()
        c.move_to(-14, bt + 40); c.curve_to(-8, bt + 48, -3, bt + 50, 0, bt + 50); c.stroke()
        c.move_to(14, bt + 40); c.curve_to(8, bt + 48, 3, bt + 50, 0, bt + 50); c.stroke()
        c.set_source_rgb(*DRESS_SPARK)
        for (px, py, r) in ((32, bt + 116, 2.2), (-20, bt + 70, 1.8), (16, bt + 146, 1.6), (36, bt + 40, 1.6)):
            c.arc(px, py, r, 0, 2 * math.pi); c.fill()
        for col_, lw in ((INK, 2.4), (o["stud"], 1.1)):
            c.set_source_rgb(*col_); c.set_line_width(lw)
            c.move_to(-14, bt - 4); c.curve_to(-11, bt + 8, -5, bt + 14, 0, bt + 16)
            c.curve_to(5, bt + 14, 11, bt + 8, 14, bt - 4); c.stroke()
        ellipse(k, 0, bt + 19, 3.2, 4.2, o["stud"], seed + 3, shadow=False, lw=1.3)
    return draw


def diva_v3(k, x, feet, s=1.0, face_kind="darling", look=(0, 0), seed=7, pose="stand", silhouette=False, stance=True):
    """HOST D v3. stance: the weight on her left leg (screen right), the other foot out, the hips shifted."""
    o = D
    saved = []
    def patch(mods, name, val):
        for m in mods:
            if hasattr(m, name):
                saved.append((m, name, getattr(m, name)))
                setattr(m, name, val)
    patch(_HAIR_MODS, "HAIR", o["hair"]); patch(_HAIR_MODS, "HAIR_SHADE", o["shade"]); patch(_HAIR_MODS, "HAIR_SHINE", o["shine"])
    patch(_SKIN_MODS, "SKIN", o["skin"])
    patch(_RED_MODS, "RED", o["lips"]); patch(_RED_MODS, "RED_DARK", o["lips_dark"])
    patch((so,), "drop", lambda *a, **kw: None); patch((so,), "strand", _no_strand); patch((so,), "pearl", sd.gold_bead)
    patch((sbc,), "BLAZER", o["skin"]); patch((sbc,), "BLAZER_EDGE", _darker(o["skin"], 0.8))
    patch((sd,), "_interview_blazer", dress_v3(o, 4.0 if stance else 0.0))
    patch((sd,), "WHITE", o["skin"]); patch((sd,), "WHITE_SHADE", _darker(o["skin"], 0.85))
    patch((ss,), "face", face_v3)
    patch((ss,), "TIGHTS", _darker(o["skin"], 0.96)); patch((ss,), "PUMPS", o["stud"])
    old_legs, old_st = ss.LEGS[0], ss.STILETTO[0]
    ss.LEGS[0] = ((-6 if stance else 0, -LEG_LIFT), (10 if stance else 0, -LEG_LIFT))
    ss.STILETTO[0] = o["stud"]
    old_pony, old_v5, old_suit = sd.PONY[0], sd.LOOK_V5[0], sd.SUIT[:]
    sd.PONY[0] = False; sd.LOOK_V5[0] = False
    sd.SUIT[0], sd.SUIT[1] = o["skin"], _darker(o["skin"], 0.8)
    SKIN_NOW[0] = o["skin"]; LIPS_NOW[0] = (o["lips"], o["lips_dark"])
    fy = feet - LEG_LIFT * s                                 # the longer legs reach the floor: the body rides up
    c = k.c
    if silhouette:
        c.push_group()
    try:
        c.save(); c.translate(x, fy); c.scale(s, s)
        mane_v3(k, o, seed)
        c.restore()
        out = sd.sofia(k, x, fy, s, pose=pose, face_kind=face_kind, look=look, seed=seed, badge=False,
                       tablet_kind="none")
        c.save(); c.translate(x, fy); c.scale(s, s)
        wave_v3(k, o, seed)
        lock_v3(k, o, sofia_fs.BODY_TOP, seed)
        earring_v3(k, o, seed)
        if face_kind in ("darling", "sweetheart", "flirt", "onair", "scandal"):
            blush(k, seed)
        c.restore()
        return out
    finally:
        if silhouette:
            pat = c.pop_group()
            c.save(); c.set_source_rgb(0, 0, 0); c.mask(pat); c.restore()
        ss.LEGS[0], ss.STILETTO[0] = old_legs, old_st
        sd.PONY[0], sd.LOOK_V5[0] = old_pony, old_v5
        sd.SUIT[0], sd.SUIT[1] = old_suit
        for m, name, val in reversed(saved):
            setattr(m, name, val)


FACES_D = (("smile", "01 Camera Darling", (0, 0)), ("wink", "02 Oh, Sweetheart!", (0, 0)),
           ("eyebrow", "03 Fake Empathy", (0, 0)), ("surprised", "04 Scandal Excitement *", (0, 0)),
           ("flirty", "05 Flirt Mode", (0.5, 0)), ("knowing", "06 Silent Judgment", (0, 0)),
           ("unimpressed", "07 Off Air", (-0.6, 0.3)), ("smile", "08 Back On Air", (0, 0)))


def sheet_v2(out="../season-2/characters/host_s2_v2_sheet.png"):
    """HOST D after the outside review of v1 (16 Dec): the TV diva."""
    import don_ps
    import client_ob
    import dh_cast
    import hands_v4 as hv
    import canon_enforce as ch
    import os
    ch.setup()
    os.makedirs(os.path.dirname(out), exist_ok=True)
    W, H = 1080, 1420
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W * 2, H * 2)
    c = cairo.Context(surf); c.scale(2, 2); k = Ctx(c, 0)
    c.set_source_rgb(0.93, 0.89, 0.82); c.paint()

    def t(x, y, s_, size=12, bold=0, col=(0.15, 0.15, 0.18)):
        c.select_font_face("Inter", 0, bold); c.set_font_size(size); c.set_source_rgb(*col)
        c.move_to(x, y); c.show_text(s_)

    t(30, 40, "THE HOST · season 2 · look sheet v2 · HOST D, the TV diva", 20, 1)
    t(30, 62, "After the outside review of v1 (A-C read as office colleagues). Warm on air, cold off air. Copper waves, a"
      " champagne-gold fitted dress, bare shoulders, raspberry lips, gold.", 11)
    t(30, 78, "Dress: apart from every cast colour, it pops on the studio's navy panel, Father's gold is her colour, and the"
      " E3 wine shows on it. More dresses, make-up and manicure: later.", 11)
    hv.enable()
    F = 360
    c.set_source_rgb(0.45, 0.40, 0.34); c.set_line_width(1.5); c.move_to(20, F); c.line_to(W - 20, F); c.stroke()
    don_ps.don(k, 80, F, 0.60)
    dh_cast.father(k, 215, F, 0.62)
    client_ob.client(k, 350, F, 0.52, pose="stand", face="confident")
    sd.LOOK_V5[0] = True
    sd.sofia(k, 490, F, 0.47, pose="stand", tablet_kind="none")
    sd.LOOK_V5[0] = False
    diva(k, 630, F, 0.47)
    sd.LOOK_V5[0] = True
    c.push_group(); sd.sofia(k, 800, F, 0.47, pose="stand", tablet_kind="none"); pat = c.pop_group()
    c.save(); c.set_source_rgb(0, 0, 0); c.mask(pat); c.restore()
    sd.LOOK_V5[0] = False
    diva(k, 950, F, 0.47, silhouette=True)
    for x, s_ in ((80, "Don"), (215, "Father"), (350, "the Client"), (490, "Sofia (E16)"), (630, "HOST D"),
                  (800, "Sofia, black"), (950, "HOST D, black")):
        t(x - 34, F + 22, s_, 11, 1 if "HOST" in s_ else 0)
    t(745, F + 40, "the silhouette test (the review's gate 1)", 10)

    y2 = F + 70
    t(30, y2, "EIGHT FACES (the review's list; * = the nearest existing mouth, a new grin is still to draw)", 13, 1)
    for i, (fk, lab, lk) in enumerate(FACES_D):
        x = 95 + (i % 4) * 250
        yy = y2 + 14 + (i // 4) * 220
        c.save(); c.rectangle(x - 85, yy, 200, 190); c.clip()
        diva(k, x + 15, yy + 470, 1.3, face_kind=fk, look=lk)
        c.restore()
        c.set_source_rgb(0.15, 0.15, 0.18); c.set_line_width(1); c.rectangle(x - 85, yy, 200, 190); c.stroke()
        t(x - 80, yy + 206, lab, 11, 1 if i in (6, 7) else 0)

    y3 = y2 + 470
    t(30, y3, "E3, THE WINE: caught", 13, 1)
    c.save(); c.rectangle(60, y3 + 12, 200, 190); c.clip()
    diva(k, 175, y3 + 12 + 470, 1.3, face_kind="horrified")
    c.restore()
    c.set_source_rgb(0.15, 0.15, 0.18); c.set_line_width(1); c.rectangle(60, y3 + 12, 200, 190); c.stroke()

    t(320, y3, "AT PHONE SIZE (270 px): Sofia | HOST D, and HOST D on the studio's navy panel", 13, 1)
    c.save(); c.translate(320, y3 + 10); c.scale(0.5, 0.5)
    sd.LOOK_V5[0] = True
    sd.sofia(k, 80, 330, 0.47, pose="stand", tablet_kind="none")
    sd.LOOK_V5[0] = False
    diva(k, 210, 330, 0.47)
    c.set_source_rgb(0.10, 0.16, 0.38); c.rectangle(330, 40, 300, 330); c.fill()
    c.set_source_rgb(0.95, 0.70, 0.20)
    c.arc(480, 300, 70, math.pi, 2 * math.pi); c.fill()
    for a in range(5):
        an = math.pi + (a + 0.5) * math.pi / 5
        c.move_to(480 + 82 * math.cos(an), 300 + 82 * math.sin(an))
        c.line_to(480 + 130 * math.cos(an - 0.06), 300 + 130 * math.sin(an - 0.06))
        c.line_to(480 + 130 * math.cos(an + 0.06), 300 + 130 * math.sin(an + 0.06)); c.close_path(); c.fill()
    diva(k, 480, 360, 0.47)
    c.restore()
    t(470, y3 + 222, "panel colours: a stand-in for the proposals' studio, not the set", 10)

    y4 = y3 + 240
    t(30, y4, "PROP: the microphone (no logo, no letters), the flag in her lip colour", 13, 1)
    microphone(k, 110, y4 + 60, 1.0, flag=D["lips"])
    microphone(k, 230, y4 + 60, 1.0, silhouette=True)
    c.save(); c.translate(330, y4 + 40); c.scale(0.5, 0.5); microphone(k, 40, 40, 1.0, flag=D["lips"]); c.restore()
    t(85, y4 + 175, "colour", 10); t(205, y4 + 175, "silhouette", 10); t(320, y4 + 175, "270 px", 10)
    t(480, y4 + 40, "Later, each on its own sheet: more dresses, the make-up and manicure rig,", 11)
    t(480, y4 + 58, "the mic hold (a hand job with no canon row yet), the wine stain (a dress state).", 11)
    hv.disable()
    surf.write_to_png(out)
    print("wrote", out)


FACES_D3 = (("darling", "01 Camera Darling", (0, 0)), ("sweetheart", "02 Oh, Sweetheart!", (0, 0)),
            ("empathy", "03 Fake Empathy", (0, 0)), ("scandal", "04 Scandal Excitement", (0, 0)),
            ("flirt", "05 Flirt Mode", (0.5, 0)), ("judge", "06 Silent Judgment", (0, 0)),
            ("offair", "07 Off Air", (-0.6, 0.3)), ("onair", "08 Back On Air", (0, 0)))


def sheet_v3(out="../season-2/characters/host_s2_v3_sheet.png"):
    """HOST D v3 after the outside review of v2 (16 Dec): the traits that fit."""
    import don_ps
    import client_ob
    import dh_cast
    import hands_v4 as hv
    import canon_enforce as ch
    import os
    ch.setup()
    os.makedirs(os.path.dirname(out), exist_ok=True)
    W, H = 1080, 1420
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W * 2, H * 2)
    c = cairo.Context(surf); c.scale(2, 2); k = Ctx(c, 0)
    c.set_source_rgb(0.93, 0.89, 0.82); c.paint()

    def t(x, y, s_, size=12, bold=0, col=(0.15, 0.15, 0.18)):
        c.select_font_face("Inter", 0, bold); c.set_font_size(size); c.set_source_rgb(*col)
        c.move_to(x, y); c.show_text(s_)

    t(30, 40, "THE HOST · season 2 · look sheet v3 · HOST D, the TV diva", 20, 1)
    t(30, 62, "v3 after the review of v2: waist in, hips kept; a lower sweetheart line; legs 14 % longer, hem above the knee,"
      " gold stilettos; asymmetric waves", 11)
    t(30, 78, "(one side on the shoulder, the ear and a gold hoop on the other); her own face (almond eyes, heavier lids, full"
      " lips with a cupid's bow, an open TV smile);", 11)
    t(30, 94, "weight on one leg; a gold bracelet. Not here: a longer neck, a narrower jaw (rig changes), the manicure (its own"
      " rig, later).", 11)
    hv.enable()
    F = 360
    c.set_source_rgb(0.45, 0.40, 0.34); c.set_line_width(1.5); c.move_to(20, F); c.line_to(W - 20, F); c.stroke()
    don_ps.don(k, 80, F, 0.60)
    dh_cast.father(k, 215, F, 0.62)
    client_ob.client(k, 350, F, 0.52, pose="stand", face="confident")
    sd.LOOK_V5[0] = True
    sd.sofia(k, 490, F, 0.47, pose="stand", tablet_kind="none")
    sd.LOOK_V5[0] = False
    diva_v3(k, 630, F, 0.47)
    sd.LOOK_V5[0] = True
    c.push_group(); sd.sofia(k, 800, F, 0.47, pose="stand", tablet_kind="none"); pat = c.pop_group()
    c.save(); c.set_source_rgb(0, 0, 0); c.mask(pat); c.restore()
    sd.LOOK_V5[0] = False
    diva_v3(k, 950, F, 0.47, silhouette=True)
    for x, s_ in ((80, "Don"), (215, "Father"), (350, "the Client"), (490, "Sofia (E16)"), (630, "HOST D"),
                  (800, "Sofia, black"), (950, "HOST D, black")):
        t(x - 34, F + 22, s_, 11, 1 if "HOST" in s_ else 0)
    t(745, F + 40, "the silhouette test (the review's gate 1)", 10)

    y2 = F + 70
    t(30, y2, "EIGHT FACES, her own (07 to 08 is the switch: the same head, only the face changes)", 13, 1)
    for i, (fk, lab, lk) in enumerate(FACES_D3):
        x = 95 + (i % 4) * 250
        yy = y2 + 14 + (i // 4) * 220
        c.save(); c.rectangle(x - 85, yy, 200, 190); c.clip()
        diva_v3(k, x + 15, yy + 490, 1.3, face_kind=fk, look=lk)
        c.restore()
        c.set_source_rgb(0.15, 0.15, 0.18); c.set_line_width(1); c.rectangle(x - 85, yy, 200, 190); c.stroke()
        t(x - 80, yy + 206, lab, 11, 1 if i in (6, 7) else 0)

    y3 = y2 + 470
    t(30, y3, "E3, THE WINE: caught", 13, 1)
    c.save(); c.rectangle(60, y3 + 12, 200, 190); c.clip()
    diva_v3(k, 175, y3 + 12 + 490, 1.3, face_kind="wine")
    c.restore()
    c.set_source_rgb(0.15, 0.15, 0.18); c.set_line_width(1); c.rectangle(60, y3 + 12, 200, 190); c.stroke()

    t(320, y3, "AT PHONE SIZE (270 px): Sofia | HOST D, and HOST D on the studio's navy panel", 13, 1)
    c.save(); c.translate(320, y3 + 10); c.scale(0.5, 0.5)
    sd.LOOK_V5[0] = True
    sd.sofia(k, 80, 330, 0.47, pose="stand", tablet_kind="none")
    sd.LOOK_V5[0] = False
    diva_v3(k, 210, 330, 0.47)
    c.set_source_rgb(0.10, 0.16, 0.38); c.rectangle(330, 40, 300, 330); c.fill()
    c.set_source_rgb(0.95, 0.70, 0.20)
    c.arc(480, 300, 70, math.pi, 2 * math.pi); c.fill()
    for a in range(5):
        an = math.pi + (a + 0.5) * math.pi / 5
        c.move_to(480 + 82 * math.cos(an), 300 + 82 * math.sin(an))
        c.line_to(480 + 130 * math.cos(an - 0.06), 300 + 130 * math.sin(an - 0.06))
        c.line_to(480 + 130 * math.cos(an + 0.06), 300 + 130 * math.sin(an + 0.06)); c.close_path(); c.fill()
    diva_v3(k, 480, 360, 0.47)
    c.restore()
    t(470, y3 + 222, "panel colours: a stand-in for the proposals' studio, not the set", 10)

    y4 = y3 + 240
    t(30, y4, "PROP: the microphone (no logo, no letters), the flag in her lip colour", 13, 1)
    microphone(k, 110, y4 + 60, 1.0, flag=D["lips"])
    microphone(k, 230, y4 + 60, 1.0, silhouette=True)
    c.save(); c.translate(330, y4 + 40); c.scale(0.5, 0.5); microphone(k, 40, 40, 1.0, flag=D["lips"]); c.restore()
    t(85, y4 + 175, "colour", 10); t(205, y4 + 175, "silhouette", 10); t(320, y4 + 175, "270 px", 10)
    t(480, y4 + 40, "Later, each on its own sheet: more dresses, the make-up and manicure rig,", 11)
    t(480, y4 + 58, "the mic hold (a hand job with no canon row yet), the wine stain (a dress state),", 11)
    t(480, y4 + 76, "the pose library (a hand on the hip is a hand job: a canon row first).", 11)
    hv.disable()
    surf.write_to_png(out)
    print("wrote", out)



# ---- v4 (16 Dec, after the third outside review; Tomas: "įdedam nosį") ---------------------------------------------
# Taken: a nose (two lines: the bridge's side and the tip; like the Client and Father, she is not office cast); smooth
# hair (all three reviews read the polygon hair as a helmet): curved waves, less volume at the sides; smaller almond eyes
# with bigger pupils; no blush circles; a muted raspberry; a closed, slightly asymmetric base smile (the broad open smile
# only ON AIR); no wink. Kept: the champagne dress (Tomas's pick), the cast's head and neck (shared rig).
BERRY = ((0.62, 0.16, 0.29), (0.40, 0.08, 0.17))
IRIS = (0.42, 0.27, 0.16)
CONTOUR = (0.82, 0.55, 0.42)
SOFT_GLOSS = [False]
NOSE = (0.66, 0.42, 0.32)


def smooth(k, pts, fill, lw=2.2, closed=True, outline=True):
    """A closed Catmull-Rom curve through pts, filled, with the series' ink line: the paper cut-out with soft edges."""
    c = k.c
    n = len(pts)
    c.move_to(*pts[0])
    for i in range(n if closed else n - 1):
        p0, p1, p2, p3 = pts[(i - 1) % n], pts[i], pts[(i + 1) % n], pts[(i + 2) % n]
        c.curve_to(p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6,
                   p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6, p2[0], p2[1])
    if closed:
        c.close_path()
    c.set_source_rgb(*fill); c.fill_preserve() if outline else c.fill()
    if outline:
        c.set_source_rgb(*INK); c.set_line_width(lw); c.set_line_join(1); c.stroke()


def nose_v4(k, x, y):
    """Two lines: the bridge's shadow side, then the small tip turning up. Between the eyes and the mouth, nothing on
    the eyes or the lips."""
    c = k.c
    c.set_source_rgb(*NOSE); c.set_line_cap(1)
    c.set_line_width(2.0)
    c.move_to(x + 2.5, y + 5); c.curve_to(x + 4.5, y + 10, x + 5.5, y + 14, x + 5, y + 18); c.stroke()
    c.set_line_width(2.4)
    c.move_to(x - 4, y + 19.5); c.curve_to(x - 1, y + 21.5, x + 3, y + 21.5, x + 6, y + 18.5); c.stroke()


def _almond4(k, x, y, o, look, seed, lid=-3.0, wide=0.0, small=False):
    """v4: the almond 15 % smaller, the pupil bigger (less white)."""
    c = k.c
    top, bot = 10.5 + wide, 7.5 + wide * 0.6
    def path():
        c.move_to(x - o * 11, y + 1)
        c.curve_to(x - o * 5, y - top, x + o * 7, y - top - 1, x + o * 12, y - 3)
        c.curve_to(x + o * 7, y + bot, x - o * 5, y + bot, x - o * 11, y + 1)
        c.close_path()
    path(); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(1.8); c.stroke()
    lx, ly = look
    pr = 3.6 if small else (6.6 if SOFT_GLOSS[0] else 6.4)
    px_, py_ = x + lx * 3.5, y + 1 + ly * 2.5
    c.save(); path(); c.clip()
    if small or not SOFT_GLOSS[0]:
        c.set_source_rgb(*INK); c.arc(px_, py_, pr, 0, 2 * math.pi); c.fill()
    else:                                                    # v5: a warm brown iris with the pupil in it (the review's sketch)
        c.set_source_rgb(*IRIS); c.arc(px_, py_, pr, 0, 2 * math.pi); c.fill()
        c.set_source_rgb(*INK); c.set_line_width(1.2); c.arc(px_, py_, pr, 0, 2 * math.pi); c.stroke()
        c.arc(px_, py_, 3.0, 0, 2 * math.pi); c.fill()
    c.set_source_rgb(1, 1, 1); c.arc(px_ + 1.8, py_ - 2.0, 1.6, 0, 2 * math.pi); c.fill()
    if lid > -top:
        c.set_source_rgb(*SKIN_NOW[0]); c.rectangle(x - 15, y - top - 4, 30, top + 4 + lid); c.fill()
    c.restore()
    ly_ = max(lid, -top + 2)
    c.set_source_rgb(*INK); c.set_line_width(3.8); c.set_line_cap(1)
    c.move_to(x - o * 11, y + 1)
    c.curve_to(x - o * 5, y + ly_ - 2, x + o * 6, y + ly_ - 3, x + o * 12, y - 3); c.stroke()
    c.set_line_width(3.0)
    c.move_to(x + o * 11, y - 3); c.line_to(x + o * 18, y - 9); c.stroke()
    c.set_line_width(2.0)
    for ax, ln in ((5, 3.5), (8.5, 4.0), (11, 3.5)):
        u = (ax / 12.0) ** 2
        ay = y + (ly_ - 2.5) * (1 - u) - 3 * u
        c.move_to(x + o * ax, ay); c.line_to(x + o * (ax + 2.2), ay - ln); c.stroke()


def _brows4(k, x, y, l0, l1, r0, r1):
    """Longer, finer, arched brows."""
    c = k.c
    c.set_source_rgb(*INK); c.set_line_width(3.0); c.set_line_cap(1)
    c.move_to(x - 30, y + l0 + 2); c.curve_to(x - 24, y + min(l0, l1) - 6, x - 14, y + min(l0, l1) - 5, x - 7, y + l1); c.stroke()
    c.move_to(x + 7, y + r1); c.curve_to(x + 14, y + min(r0, r1) - 5, x + 24, y + min(r0, r1) - 6, x + 30, y + r0 + 2); c.stroke()


FACES_V4 = {
    # kind: (lid L, lid R, look, brows (lo, li, ro, ri), mouth, wide)
    "base":      (-5, -5, None, (-19, -22, -21, -24), "tilt", 0.0),          # her neutral: a closed, one-sided smile
    "darling":   (-6, -6, None, (-20, -23, -20, -23), "closed_wide", 0.0),
    "sweetheart": (-7, -7, (0.4, 0.2), (-23, -28, -23, -28), "closed_wide", 0.0),
    "empathy":   (-7, -7, (0, 0.3), (-17, -30, -17, -30), "pout", 0.0),
    "scandal":   (-9, -9, None, (-25, -27, -25, -27), "pressed_up", 0.5),
    "flirt":     (-2, -2, (0.6, 0.2), (-21, -23, -25, -25), "tilt", 0.0),
    "judge":     (-2, -2, None, (-16, -16, -30, -25), "still", 0.0),
    "offair":    (-1, -1, (-0.7, 0.3), (-15, -15, -15, -15), "flat", 0.0),
    "onair":     (-8, -8, None, (-22, -25, -22, -25), "open", 0.0),
    "wine":      (-12, -12, None, (-24, -34, -24, -34), "shock", 2.0),
}


def face_v4(k, x, y, kind="base", look=(0, 0), seed=0):
    spec = FACES_V4.get(kind) or FACES_V4["base"]
    ll, lr, extra, br, mouth, wide = spec
    lk = extra if extra is not None else look
    LIPS_NOW[0] = BERRY
    for sx, lid in ((-16, ll), (16, lr)):
        _almond4(k, x + sx, y, -1 if sx < 0 else 1, lk, seed + sx, lid=lid, wide=wide, small=(kind == "wine"))
    _brows4(k, x, y, *br)
    nose_v4(k, x, y)
    if SOFT_GLOSS[0]:                                        # v5: a cheekbone stroke each side, not a blush circle
        c = k.c
        c.set_source_rgba(*CONTOUR, 0.9); c.set_line_width(2.2); c.set_line_cap(1)
        for sx in (-1, 1):
            c.move_to(x + sx * 34, y + 12); c.line_to(x + sx * 26, y + 20); c.stroke()
    my = y + 32
    if mouth == "tilt":
        _lips_closed(k, x + 1, my, 15, up=1.5, tilt=4.5)
    elif mouth == "closed_wide":
        _lips_closed(k, x, my, 17, up=3.5)
    elif mouth == "pout":
        _lips_closed(k, x, my + 1, 12, up=-2)
    elif mouth == "pressed_up":
        _lips_closed(k, x, my, 18, up=5, tilt=2)
    elif mouth == "still":
        _lips_closed(k, x + 1, my, 14, up=0)
    elif mouth == "flat":
        _lips_closed(k, x + 2, my, 13, up=-1.5)
    elif mouth == "open":
        _smile_open(k, x, my, 18, 11)
    elif mouth == "shock":
        _smile_open(k, x, my + 1, 13, 15)


def mane_v4(k, o, seed=0):
    """Behind the head, smooth: Hollywood waves to the shoulder on her right (screen left), close and tucked on her left
    (screen right); less volume at the sides than v3."""
    hy = sofia_fs.HY
    pts = [(-10, hy - 66), (24, hy - 66), (48, hy - 54), (60, hy - 32), (60, hy - 6), (56, hy + 16), (46, hy + 30),
           (20, hy + 40), (-30, hy + 46), (-50, hy + 76), (-64, hy + 92), (-78, hy + 80), (-72, hy + 56), (-80, hy + 32),
           (-72, hy + 6), (-74, hy - 20), (-62, hy - 44), (-40, hy - 62)]
    smooth(k, pts, o["hair"], lw=2.3)
    c = k.c
    c.set_source_rgb(*o["shade"]); c.set_line_width(2.0); c.set_line_cap(1)
    c.move_to(-62, hy - 6); c.curve_to(-74, hy + 14, -58, hy + 34, -70, hy + 60); c.stroke()


def lock_v4(k, o, body_top, seed=0):
    """In front of her right shoulder (screen left): one smooth S-wave, outside the face."""
    hy = sofia_fs.HY
    bt = body_top
    pts = [(-50, hy - 26), (-42, hy - 4), (-48, hy + 24), (-42, hy + 46), (-50, bt + 14), (-44, bt + 36), (-56, bt + 50),
           (-66, bt + 40), (-62, bt + 18), (-70, hy + 46), (-64, hy + 18), (-70, hy - 8), (-62, hy - 26)]
    smooth(k, pts, o["hair"], lw=2.2)
    c = k.c
    c.set_source_rgb(*o["shine"]); c.set_line_width(3.4); c.set_line_cap(1)
    c.move_to(-57, hy - 10); c.curve_to(-62, hy + 14, -54, hy + 34, -58, bt + 10); c.stroke()


def wave_v4(k, o, seed=0):
    """Over the crown, smooth: the parting on her right, one wave across and down past her left temple, above the brow."""
    hy = sofia_fs.HY
    pts = [(-24, hy - 62), (6, hy - 68), (34, hy - 60), (54, hy - 42), (60, hy - 20), (54, hy - 6), (46, hy - 22),
           (34, hy - 34), (14, hy - 40), (-8, hy - 42), (-30, hy - 40), (-42, hy - 34), (-38, hy - 50)]
    smooth(k, pts, o["hair"], lw=2.0)
    c = k.c
    c.set_source_rgb(*o["shine"]); c.set_line_width(3.8); c.set_line_cap(1)
    c.move_to(-14, hy - 58); c.curve_to(10, hy - 62, 34, hy - 52, 48, hy - 34); c.stroke()
    c.set_source_rgb(*o["shade"]); c.set_line_width(1.8)
    c.move_to(-24, hy - 60); c.curve_to(-28, hy - 50, -32, hy - 44, -36, hy - 38); c.stroke()


def earring_v4(k, o, seed=0):
    """A small gold drop (the review: small drops, not a big hoop)."""
    hy = sofia_fs.HY
    ex, ey = 51, hy + 22
    c = k.c
    ellipse(k, ex, ey, 3.4, 3.4, EAR_GOLD, seed, shadow=False, lw=1.4)
    for col, lw in ((INK, 2.6), (EAR_GOLD, 1.2)):
        c.set_source_rgb(*col); c.set_line_width(lw); c.move_to(ex, ey + 3); c.line_to(ex, ey + 10); c.stroke()
    c.move_to(ex, ey + 9); c.curve_to(ex + 5, ey + 14, ex + 4, ey + 19, ex, ey + 20)
    c.curve_to(ex - 4, ey + 19, ex - 5, ey + 14, ex, ey + 9); c.close_path()
    c.set_source_rgb(*EAR_GOLD); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(1.3); c.stroke()


def diva_v4(k, x, feet, s=1.0, face_kind="base", look=(0, 0), seed=7, pose="stand", silhouette=False, stance=True):
    """HOST D v4: v3's body and dress with v4's face, nose, smooth hair and small drops."""
    saved = (face_v3, mane_v3, lock_v3, wave_v3, earring_v3, blush)
    g = globals()
    g["face_v3"], g["mane_v3"], g["lock_v3"], g["wave_v3"], g["earring_v3"], g["blush"] = (
        face_v4, mane_v4, lock_v4, wave_v4, earring_v4, lambda *a, **kw: None)
    try:
        return diva_v3(k, x, feet, s, face_kind=face_kind, look=look, seed=seed, pose=pose, silhouette=silhouette,
                       stance=stance)
    finally:
        g["face_v3"], g["mane_v3"], g["lock_v3"], g["wave_v3"], g["earring_v3"], g["blush"] = saved
        LIPS_NOW[0] = (D["lips"], D["lips_dark"])


def sheet_v4(out="../season-2/characters/host_s2_v4_sheet.png"):
    """One base character first (the review's gate): the full figure, the head at size, ON AIR / OFF AIR, the checks."""
    import don_ps
    import client_ob
    import dh_cast
    import hands_v4 as hv
    import canon_enforce as ch
    import os
    ch.setup()
    os.makedirs(os.path.dirname(out), exist_ok=True)
    W, H = 1080, 1160
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W * 2, H * 2)
    c = cairo.Context(surf); c.scale(2, 2); k = Ctx(c, 0)
    c.set_source_rgb(0.93, 0.89, 0.82); c.paint()

    def t(x, y, s_, size=12, bold=0):
        c.select_font_face("Inter", 0, bold); c.set_font_size(size); c.set_source_rgb(0.15, 0.15, 0.18)
        c.move_to(x, y); c.show_text(s_)

    t(30, 40, "THE HOST · season 2 · look sheet v4 · the base character", 20, 1)
    t(30, 62, "v4 after the third review: a nose (two lines, like the Client and Father); smooth Hollywood waves, less at"
      " the sides; smaller almond eyes, bigger pupils;", 11)
    t(30, 78, "no blush; muted raspberry; a closed one-sided base smile (the open smile only ON AIR); small gold drops."
      " Kept: the champagne dress, the shared head and neck.", 11)
    hv.enable()
    diva_v4(k, 190, 680, 1.55)
    t(120, 712, "the base, full figure", 12, 1)
    c.save(); c.rectangle(380, 110, 330, 330); c.clip()
    diva_v4(k, 545, 110 + 760, 2.45)
    c.restore()
    c.set_source_rgb(0.15, 0.15, 0.18); c.set_line_width(1); c.rectangle(380, 110, 330, 330); c.stroke()
    t(380, 458, "the base face: attractive without the smile", 12, 1)
    for i, (fk, lab) in enumerate((("onair", "ON AIR"), ("offair", "OFF AIR"))):
        x0 = 740 + i * 170
        c.save(); c.rectangle(x0, 110, 160, 160); c.clip()
        diva_v4(k, x0 + 80, 110 + 370, 1.2, face_kind=fk)
        c.restore()
        c.set_source_rgb(0.15, 0.15, 0.18); c.set_line_width(1); c.rectangle(x0, 110, 160, 160); c.stroke()
        t(x0 + 4, 288, lab, 12, 1)
    t(740, 310, "the switch: the same head,", 11)
    t(740, 326, "only the face changes", 11)
    F = 1010
    t(380, 500, "AT SERIES SCALE, AND THE SILHOUETTE", 13, 1)
    c.set_source_rgb(0.45, 0.40, 0.34); c.set_line_width(1.5); c.move_to(380, F); c.line_to(W - 20, F); c.stroke()
    dh_cast.father(k, 430, F, 0.62)
    client_ob.client(k, 545, F, 0.52, pose="stand", face="confident")
    sd.LOOK_V5[0] = True
    sd.sofia(k, 665, F, 0.47, pose="stand", tablet_kind="none")
    sd.LOOK_V5[0] = False
    diva_v4(k, 775, F, 0.47)
    sd.LOOK_V5[0] = True
    c.push_group(); sd.sofia(k, 900, F, 0.47, pose="stand", tablet_kind="none"); pat = c.pop_group()
    c.save(); c.set_source_rgb(0, 0, 0); c.mask(pat); c.restore()
    sd.LOOK_V5[0] = False
    diva_v4(k, 1010, F, 0.47, silhouette=True)
    for x, s_ in ((430, "Father"), (545, "the Client"), (665, "Sofia"), (775, "HOST"), (900, "Sofia"), (1010, "HOST")):
        t(x - 25, F + 22, s_, 11, 1 if s_ == "HOST" else 0)
    t(30, 760, "AT PHONE SIZE (270 px)", 13, 1)
    c.save(); c.translate(40, 770); c.scale(0.5, 0.5)
    sd.LOOK_V5[0] = True
    sd.sofia(k, 120, 330, 0.47, pose="stand", tablet_kind="none")
    sd.LOOK_V5[0] = False
    diva_v4(k, 280, 330, 0.47)
    c.set_source_rgb(0.10, 0.16, 0.38); c.rectangle(380, 40, 260, 330); c.fill()
    diva_v4(k, 510, 330, 0.47)
    c.restore()
    t(40, 960, "Sofia | HOST | HOST on navy", 11)
    hv.disable()
    surf.write_to_png(out)
    print("wrote", out)



# ---- v5 (16 Dec, Tomas: "darom visus tobulinimus": every improvement of the third review) --------------------------
# The review's palette (copper #984B32, ivory #F2E5CE, black #25252B, berry #9D294B, gold #C5A059); its outfit A: an
# ivory cropped blazer nipped at the waist, a V with no blouse, a high-waisted short black pencil skirt above the knee,
# black pointed heels; 35-45: a nose, a narrower chin (her own head shape), a neck 10 % longer (sofia_ss.NECK, opt-in,
# 0 draws as before: md5 of sofia_da's v5 sheet unchanged). Kept from v4: the face, the smooth waves, the small drops.
# The champagne dress stays as her evening costume (the review: "an alternative evening look"). Manicure: its own rig.
E = dict(name="E  ivory and black",
         hair=(0.60, 0.29, 0.20), shade=(0.40, 0.17, 0.10), shine=(0.86, 0.52, 0.34),
         skin=(0.93, 0.72, 0.56), lips=(0.62, 0.16, 0.29), lips_dark=(0.40, 0.08, 0.17),
         suit=(0.95, 0.90, 0.81), suit_sh=(0.80, 0.74, 0.62), stud=(0.77, 0.63, 0.35))
SKIRT_BLACK = ((0.15, 0.15, 0.17), (0.08, 0.08, 0.10))
NECK_UP = 8.0                                                # the neck, 8 rig units longer (about 10 % of the head-to-body gap + the head's overlap)


def _hy():
    return sofia_fs.HY - NECK_UP


def head_v5(orig):
    """sofia_ss's head is ellipse(k, 0, hy, 50, 50, SKIN, ...): hers is an oval with a narrower, longer chin."""
    def ellipse_(k, cx, cy, rx, ry, fill, seed, **kw):
        if rx == 50 and ry == 50 and tuple(fill) == tuple(E["skin"]):
            pts = []
            for i in range(48):
                a = 2 * math.pi * i / 48
                sx_, sy_ = math.cos(a), math.sin(a)
                taper = 1 - 0.22 * max(0.0, sy_) ** 1.6       # the chin narrows
                pts.append((cx + 47 * sx_ * taper, cy + (54 if sy_ > 0 else 49) * sy_))
            cut(k, pts, fill, **kw)
            return
        orig(k, cx, cy, rx, ry, fill, seed, **kw)
    return ellipse_


def outfit_v5(o):
    """The neck; the V (no blouse) with the necklace; the ivory cropped blazer, nipped at the waist; the black skirt
    from the waist (high-waisted) to above the knee, the hips rounded."""
    def draw(k, body_top, seed):
        bt = body_top
        c = k.c
        cut(k, [(-9, bt - 16 - NECK_UP), (9, bt - 16 - NECK_UP), (11, bt + 4), (-11, bt + 4)], o["skin"], shadow=False,
            outline=False)                                    # the neck under the head
        c.set_source_rgb(*INK); c.set_line_width(2.0)
        c.move_to(-9, bt - 12 - NECK_UP); c.line_to(-11, bt + 2); c.stroke()
        c.move_to(9, bt - 12 - NECK_UP); c.line_to(11, bt + 2); c.stroke()
        sk, sk_sh = SKIRT_BLACK
        skirt = [(-31, bt + 86), (31, bt + 86), (36, bt + 98), (48, bt + 122), (46, bt + 142), (41, bt + 162),
                 (-39, bt + 162), (-43, bt + 142), (-45, bt + 122), (-33, bt + 98)]
        cut(k, skirt, sk, shadow=False, lw=2.2)
        c.set_source_rgb(*sk_sh); c.set_line_width(1.8); c.set_line_cap(1)
        c.move_to(10, bt + 132); c.line_to(10, bt + 162); c.stroke()                 # the back vent, seen through
        cut(k, [(-24, bt - 6), (24, bt - 6), (0, bt + 50)], o["skin"], shadow=False, outline=False)    # the V
        c.set_source_rgb(*_darker(o["skin"], 0.85)); c.set_line_width(1.4)
        for sx in (-1, 1):
            c.move_to(sx * 5, bt + 1); c.curve_to(sx * 12, bt - 1, sx * 18, bt, sx * 22, bt + 2); c.stroke()
        col, sh = o["suit"], o["suit_sh"]
        for sx in (-1, 1):
            side = [(sx * 2, bt + 52), (sx * 22, bt - 6), (sx * 38, bt - 6), (sx * 52, bt + 2), (sx * 54, bt + 18),
                    (sx * 46, bt + 48), (sx * 33, bt + 84), (sx * 38, bt + 98), (sx * 2, bt + 96)]
            cut(k, side, col, shadow=False, lw=2.2)
            cut(k, [(sx * 2, bt + 52), (sx * 22, bt - 6), (sx * 30, bt - 6), (sx * 20, bt + 30)], sh, shadow=False,
                lw=1.6)                                       # the lapel
            c.set_source_rgb(*sh); c.set_line_width(1.6)
            c.move_to(sx * 28, bt + 56); c.curve_to(sx * 26, bt + 70, sx * 28, bt + 82, sx * 32, bt + 92); c.stroke()
        ellipse(k, 0, bt + 74, 3.6, 3.6, o["stud"], seed + 5, shadow=False, lw=1.3)   # one gold button at the waist
        for col_, lw in ((INK, 2.4), (o["stud"], 1.1)):
            c.set_source_rgb(*col_); c.set_line_width(lw)
            c.move_to(-12, bt - 4); c.curve_to(-9, bt + 8, -4, bt + 14, 0, bt + 16)
            c.curve_to(4, bt + 14, 9, bt + 8, 12, bt - 4); c.stroke()
        ellipse(k, 0, bt + 19, 2.8, 3.8, o["stud"], seed + 3, shadow=False, lw=1.2)
    return draw


def diva_v5(k, x, feet, s=1.0, face_kind="base", look=(0, 0), seed=7, pose="stand", silhouette=False, stance=True):
    """HOST v5: the ivory and black look on v4's face, with her own head and a longer neck."""
    o = E
    saved = []
    def patch(mods, name, val):
        for m in mods:
            if hasattr(m, name):
                saved.append((m, name, getattr(m, name)))
                setattr(m, name, val)
    patch(_HAIR_MODS, "HAIR", o["hair"]); patch(_HAIR_MODS, "HAIR_SHADE", o["shade"]); patch(_HAIR_MODS, "HAIR_SHINE", o["shine"])
    patch(_SKIN_MODS, "SKIN", o["skin"])
    patch(_RED_MODS, "RED", o["lips"]); patch(_RED_MODS, "RED_DARK", o["lips_dark"])
    patch((so,), "drop", lambda *a, **kw: None); patch((so,), "strand", _no_strand); patch((so,), "pearl", sd.gold_bead)
    patch((sbc,), "BLAZER", o["suit"]); patch((sbc,), "BLAZER_EDGE", o["suit_sh"])
    patch((sd,), "_interview_blazer", outfit_v5(o))
    patch((sd,), "WHITE", o["skin"]); patch((sd,), "WHITE_SHADE", _darker(o["skin"], 0.85))
    patch((ss,), "face", face_v4)
    patch((ss,), "ellipse", head_v5(ss.ellipse))
    patch((ss,), "TIGHTS", _darker(o["skin"], 0.96)); patch((ss,), "PUMPS", SKIRT_BLACK[0])
    old = (ss.LEGS[0], ss.STILETTO[0], ss.NECK[0], ss.SKIRT)
    ss.LEGS[0] = ((-6 if stance else 0, -LEG_LIFT), (10 if stance else 0, -LEG_LIFT))
    ss.STILETTO[0] = SKIRT_BLACK[0]
    ss.NECK[0] = NECK_UP
    old_pony, old_v5, old_suit = sd.PONY[0], sd.LOOK_V5[0], sd.SUIT[:]
    sd.PONY[0] = False; sd.LOOK_V5[0] = False
    sd.SUIT[0], sd.SUIT[1] = o["suit"], o["suit_sh"]          # the rig's sleeves: the blazer's ivory
    SKIN_NOW[0] = o["skin"]; LIPS_NOW[0] = BERRY
    SOFT_GLOSS[0] = True
    fy = feet - LEG_LIFT * s
    c = k.c
    if silhouette:
        c.push_group()
    try:
        c.save(); c.translate(x, fy); c.scale(s, s); c.translate(0, -NECK_UP)
        mane_v4(k, o, seed)
        c.restore()
        out = sd.sofia(k, x, fy, s, pose=pose, face_kind=face_kind, look=look, seed=seed, badge=False,
                       tablet_kind="none")
        c.save(); c.translate(x, fy); c.scale(s, s)
        c.save(); c.translate(0, -NECK_UP); wave_v4(k, o, seed); earring_v4(k, o, seed); c.restore()
        lock_v4(k, o, sofia_fs.BODY_TOP + NECK_UP, seed)    # the lock still falls onto the shoulder
        c.restore()
        return out
    finally:
        if silhouette:
            pat = c.pop_group()
            c.save(); c.set_source_rgb(0, 0, 0); c.mask(pat); c.restore()
        ss.LEGS[0], ss.STILETTO[0], ss.NECK[0], ss.SKIRT = old
        sd.PONY[0], sd.LOOK_V5[0] = old_pony, old_v5
        sd.SUIT[0], sd.SUIT[1] = old_suit
        for m, name, val in reversed(saved):
            setattr(m, name, val)
        LIPS_NOW[0] = (D["lips"], D["lips_dark"])
        SOFT_GLOSS[0] = False


def sheet_v5(out="../season-2/characters/host_s2_v5_sheet.png"):
    """The base character, every improvement of the third review; the evening dress beside it."""
    import client_ob
    import dh_cast
    import hands_v4 as hv
    import canon_enforce as ch
    import os
    ch.setup()
    os.makedirs(os.path.dirname(out), exist_ok=True)
    W, H = 1080, 1300
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W * 2, H * 2)
    c = cairo.Context(surf); c.scale(2, 2); k = Ctx(c, 0)
    c.set_source_rgb(0.93, 0.89, 0.82); c.paint()

    def t(x, y, s_, size=12, bold=0):
        c.select_font_face("Inter", 0, bold); c.set_font_size(size); c.set_source_rgb(0.15, 0.15, 0.18)
        c.move_to(x, y); c.show_text(s_)

    def box(x, y, w, h):
        c.set_source_rgb(0.15, 0.15, 0.18); c.set_line_width(1); c.rectangle(x, y, w, h); c.stroke()

    t(30, 40, "THE HOST · season 2 · look sheet v5 · the base character", 20, 1)
    t(30, 62, "Every improvement of the third review: ivory cropped blazer, black high-waisted pencil skirt, black heels;"
      " 35-45 (a nose, a narrower chin, a longer neck);", 11)
    t(30, 78, "smooth copper waves, smaller almond eyes, no blush, berry lips, a closed one-sided smile; small gold drops."
      " The champagne dress becomes her evening look.", 11)
    hv.enable()
    diva_v5(k, 190, 700, 1.55)
    t(120, 730, "the base, full figure", 12, 1)
    c.save(); c.rectangle(380, 110, 330, 330); c.clip()
    diva_v5(k, 545, 110 + 790, 2.45)
    c.restore(); box(380, 110, 330, 330)
    t(380, 458, "the base face: attractive without the smile", 12, 1)
    for i, (fk, lab) in enumerate((("onair", "ON AIR"), ("offair", "OFF AIR"))):
        x0 = 740 + i * 170
        c.save(); c.rectangle(x0, 110, 160, 160); c.clip()
        diva_v5(k, x0 + 80, 110 + 385, 1.2, face_kind=fk)
        c.restore(); box(x0, 110, 160, 160)
        t(x0 + 4, 288, lab, 12, 1)
    t(740, 310, "the switch: the same head, only the face changes", 11)
    t(740, 350, "EVENING (the champagne dress, v3/v4)", 12, 1)
    diva_v4(k, 830, 700, 0.95)
    t(30, 930, "AT SERIES SCALE,", 13, 1); t(30, 948, "AND THE SILHOUETTE", 13, 1)
    F = 1000
    c.set_source_rgb(0.45, 0.40, 0.34); c.set_line_width(1.5); c.move_to(20, F); c.line_to(W - 20, F); c.stroke()
    dh_cast.father(k, 420, F, 0.62)
    client_ob.client(k, 540, F, 0.52, pose="stand", face="confident")
    sd.LOOK_V5[0] = True
    sd.sofia(k, 665, F, 0.47, pose="stand", tablet_kind="none")
    sd.LOOK_V5[0] = False
    diva_v5(k, 775, F, 0.47)
    sd.LOOK_V5[0] = True
    c.push_group(); sd.sofia(k, 900, F, 0.47, pose="stand", tablet_kind="none"); pat = c.pop_group()
    c.save(); c.set_source_rgb(0, 0, 0); c.mask(pat); c.restore()
    sd.LOOK_V5[0] = False
    diva_v5(k, 1010, F, 0.47, silhouette=True)
    for x, s_ in ((420, "Father"), (540, "the Client"), (665, "Sofia"), (775, "HOST"), (900, "Sofia"), (1010, "HOST")):
        t(x - 25, F + 22, s_, 11, 1 if s_ == "HOST" else 0)
    t(30, 1070, "AT PHONE SIZE (270 px): Sofia | HOST | HOST on the studio's navy", 13, 1)
    c.save(); c.translate(40, 1080); c.scale(0.5, 0.5)
    sd.LOOK_V5[0] = True
    sd.sofia(k, 120, 330, 0.47, pose="stand", tablet_kind="none")
    sd.LOOK_V5[0] = False
    diva_v5(k, 280, 330, 0.47)
    c.set_source_rgb(0.10, 0.16, 0.38); c.rectangle(380, 40, 260, 330); c.fill()
    diva_v5(k, 510, 330, 0.47)
    c.restore()
    hv.disable()
    surf.write_to_png(out)
    print("wrote", out)



# ---- v6 (16 Dec, the fourth review, Tomas: "tvarkom"): less, not more --------------------------------------------
# Lips 20 % narrower and 25 % slimmer, no white stroke (sofia_ss.GLOSS, opt-in); the lower face narrower; no cheek
# strokes; a finer nose; softer lashes and brows; the head 5 % smaller (the review asked 8: she must still stand beside
# the cast); the neck longer (14 rig units, from 8); round, narrower shoulders on the blazer; the waist in; rounder
# hips; the skirt shorter; less hair on the crown.
V6 = [False]
HEAD_S = 0.95
NECK_V6 = 14.0
LEG_V6 = 20                                                  # the skirt looks shorter on a longer leg: the rig's own skirt ends at
                                                             # bt + 162, so hers must cover it to there


def _lips6(k, x, my, w=17, up=0.0, tilt=0.0):
    """v6 lips: the shape of _lips_closed at 80 % width and 75 % height, one parting line, no highlight."""
    c = k.c
    w = w * 0.8
    l, r = (x - w, my - up), (x + w, my - up - tilt)
    c.move_to(*l)
    c.curve_to(x - w * 0.6, my - 6.5, x - w * 0.25, my - 7.5, x, my - 4.5)
    c.curve_to(x + w * 0.25, my - 7.5, x + w * 0.6, my - 6.5, *r)
    c.curve_to(x + w * 0.55, my + 8 - up * 0.3, x - w * 0.55, my + 8 - up * 0.3, *l)
    c.close_path()
    c.set_source_rgb(*BERRY[0]); c.fill_preserve()
    c.set_source_rgb(*BERRY[1]); c.set_line_width(1.4); c.stroke()
    c.move_to(l[0] + 1, l[1]); c.curve_to(x - 4, my + 1.5 - up * 0.4, x + 4, my + 1.5 - up * 0.4, r[0] - 1, r[1]); c.stroke()


def _almond6(k, x, y, o, look, seed, lid=-3.0, wide=0.0, small=False):
    """v4's almond with the iris, finer lines: a thinner lid, two short lashes."""
    c = k.c
    top, bot = 10.5 + wide, 7.5 + wide * 0.6
    def path():
        c.move_to(x - o * 11, y + 1)
        c.curve_to(x - o * 5, y - top, x + o * 7, y - top - 1, x + o * 12, y - 3)
        c.curve_to(x + o * 7, y + bot, x - o * 5, y + bot, x - o * 11, y + 1)
        c.close_path()
    path(); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(1.6); c.stroke()
    lx, ly = look
    px_, py_ = x + lx * 3.5, y + 1 + ly * 2.5
    c.save(); path(); c.clip()
    if small:
        c.set_source_rgb(*INK); c.arc(px_, py_, 3.6, 0, 2 * math.pi); c.fill()
    else:
        c.set_source_rgb(*IRIS); c.arc(px_, py_, 6.4, 0, 2 * math.pi); c.fill()
        c.set_source_rgb(*INK); c.set_line_width(1.1); c.arc(px_, py_, 6.4, 0, 2 * math.pi); c.stroke()
        c.arc(px_, py_, 2.9, 0, 2 * math.pi); c.fill()
    c.set_source_rgb(1, 1, 1); c.arc(px_ + 1.8, py_ - 2.0, 1.5, 0, 2 * math.pi); c.fill()
    if lid > -top:
        c.set_source_rgb(*SKIN_NOW[0]); c.rectangle(x - 15, y - top - 4, 30, top + 4 + lid); c.fill()
    c.restore()
    ly_ = max(lid, -top + 2)
    c.set_source_rgb(*INK); c.set_line_width(3.0); c.set_line_cap(1)
    c.move_to(x - o * 11, y + 1)
    c.curve_to(x - o * 5, y + ly_ - 2, x + o * 6, y + ly_ - 3, x + o * 12, y - 3); c.stroke()
    c.set_line_width(2.4)
    c.move_to(x + o * 11, y - 3); c.line_to(x + o * 16, y - 7); c.stroke()
    c.set_line_width(1.6)
    for ax, ln in ((8, 2.8), (11, 2.6)):
        u = (ax / 12.0) ** 2
        ay = y + (ly_ - 2.0) * (1 - u) - 3 * u
        c.move_to(x + o * ax, ay); c.line_to(x + o * (ax + 2.0), ay - ln); c.stroke()


def _brows6(k, x, y, l0, l1, r0, r1):
    c = k.c
    c.set_source_rgb(*INK); c.set_line_width(2.4); c.set_line_cap(1)
    c.move_to(x - 29, y + l0 + 2); c.curve_to(x - 23, y + min(l0, l1) - 4, x - 14, y + min(l0, l1) - 3, x - 7, y + l1); c.stroke()
    c.move_to(x + 7, y + r1); c.curve_to(x + 14, y + min(r0, r1) - 3, x + 23, y + min(r0, r1) - 4, x + 29, y + r0 + 2); c.stroke()


def _nose6(k, x, y):
    c = k.c
    c.set_source_rgb(*NOSE); c.set_line_cap(1)
    c.set_line_width(1.5)
    c.move_to(x + 2.5, y + 7); c.curve_to(x + 4, y + 11, x + 4.8, y + 14, x + 4.3, y + 17); c.stroke()
    c.set_line_width(1.8)
    c.move_to(x - 2.5, y + 18.8); c.curve_to(x, y + 20.2, x + 2.6, y + 20, x + 4.8, y + 17.8); c.stroke()


def face_v6(k, x, y, kind="base", look=(0, 0), seed=0):
    """v4's faces (FACES_V4) at 95 % about the face centre, drawn finer."""
    spec = FACES_V4.get(kind) or FACES_V4["base"]
    ll, lr, extra, br, mouth, wide = spec
    lk = extra if extra is not None else look
    c = k.c
    c.save(); c.translate(x, y); c.scale(HEAD_S, HEAD_S); c.translate(-x, -y)
    for sx, lid in ((-16, ll), (16, lr)):
        _almond6(k, x + sx, y, -1 if sx < 0 else 1, lk, seed + sx, lid=lid, wide=wide, small=(kind == "wine"))
    _brows6(k, x, y, *br)
    _nose6(k, x, y)
    my = y + 31
    if mouth == "tilt":
        _lips6(k, x + 1, my, 15, up=1.5, tilt=3.5)
    elif mouth == "closed_wide":
        _lips6(k, x, my, 17, up=3)
    elif mouth == "pout":
        _lips6(k, x, my + 1, 12, up=-1.5)
    elif mouth == "pressed_up":
        _lips6(k, x, my, 18, up=4, tilt=1.5)
    elif mouth == "still":
        _lips6(k, x + 1, my, 14, up=0)
    elif mouth == "flat":
        _lips6(k, x + 2, my, 13, up=-1)
    elif mouth == "open":
        LIPS_NOW[0] = BERRY
        _smile_open(k, x, my, 15, 9)
    elif mouth == "shock":
        LIPS_NOW[0] = BERRY
        _smile_open(k, x, my + 1, 11, 13)
    c.restore()


def head_v6(orig):
    """v5's oval at 95 %, the lower face narrower still."""
    def ellipse_(k, cx, cy, rx, ry, fill, seed, **kw):
        if rx == 50 and ry == 50 and tuple(fill) == tuple(E["skin"]):
            pts = []
            for i in range(56):
                a = 2 * math.pi * i / 56
                sx_, sy_ = math.cos(a), math.sin(a)
                taper = 1 - 0.30 * max(0.0, sy_) ** 1.4
                pts.append((cx + 45.5 * HEAD_S / 0.95 * 0.95 * sx_ * taper, cy + (53 if sy_ > 0 else 47) * sy_))
            cut(k, pts, fill, **kw)
            return
        orig(k, cx, cy, rx, ry, fill, seed, **kw)
    return ellipse_


def mane_v6(k, o, seed=0):
    """v4's mane with less on the crown."""
    hy = sofia_fs.HY
    pts = [(-10, hy - 60), (22, hy - 60), (44, hy - 50), (56, hy - 30), (57, hy - 6), (53, hy + 16), (44, hy + 30),
           (20, hy + 40), (-30, hy + 46), (-50, hy + 76), (-64, hy + 92), (-78, hy + 80), (-72, hy + 56), (-79, hy + 32),
           (-70, hy + 6), (-70, hy - 20), (-58, hy - 42), (-38, hy - 57)]
    smooth(k, pts, o["hair"], lw=2.3)
    c = k.c
    c.set_source_rgb(*o["shade"]); c.set_line_width(2.0); c.set_line_cap(1)
    c.move_to(-60, hy - 6); c.curve_to(-72, hy + 14, -56, hy + 34, -68, hy + 60); c.stroke()


def wave_v6(k, o, seed=0):
    """v4's wave, flatter on the crown."""
    hy = sofia_fs.HY
    pts = [(-24, hy - 56), (6, hy - 61), (32, hy - 55), (50, hy - 40), (56, hy - 20), (50, hy - 6), (43, hy - 22),
           (32, hy - 33), (13, hy - 39), (-8, hy - 41), (-29, hy - 39), (-40, hy - 33), (-36, hy - 46)]
    smooth(k, pts, o["hair"], lw=2.0)
    c = k.c
    c.set_source_rgb(*o["shine"]); c.set_line_width(3.4); c.set_line_cap(1)
    c.move_to(-12, hy - 53); c.curve_to(10, hy - 57, 32, hy - 48, 45, hy - 32); c.stroke()
    c.set_source_rgb(*o["shade"]); c.set_line_width(1.8)
    c.move_to(-24, hy - 54); c.curve_to(-28, hy - 46, -31, hy - 41, -35, hy - 36); c.stroke()


def outfit_v6(o):
    """v5's outfit: the blazer's shoulders narrower and sloping from the neck, the waist in; the skirt with rounded hips,
    shorter."""
    def draw(k, body_top, seed):
        bt = body_top
        c = k.c
        cut(k, [(-8, bt - 18 - NECK_V6), (8, bt - 18 - NECK_V6), (10, bt + 4), (-10, bt + 4)], o["skin"], shadow=False,
            outline=False)
        c.set_source_rgb(*INK); c.set_line_width(2.0)
        c.move_to(-8, bt - 14 - NECK_V6); c.line_to(-10, bt + 2); c.stroke()
        c.move_to(8, bt - 14 - NECK_V6); c.line_to(10, bt + 2); c.stroke()
        sk, sk_sh = SKIRT_BLACK
        smooth(k, [(-31, bt + 86), (0, bt + 86), (31, bt + 86), (40, bt + 100), (49, bt + 120), (47, bt + 138),
                   (41, bt + 163), (0, bt + 163), (-39, bt + 163), (-45, bt + 138), (-47, bt + 120), (-38, bt + 100)],
               sk, lw=2.2)
        c.set_source_rgb(*sk_sh); c.set_line_width(1.8); c.set_line_cap(1)
        c.move_to(10, bt + 136); c.line_to(10, bt + 163); c.stroke()
        cut(k, [(-23, bt - 6), (23, bt - 6), (0, bt + 50)], o["skin"], shadow=False, outline=False)
        c.set_source_rgb(*_darker(o["skin"], 0.85)); c.set_line_width(1.4)
        for sx in (-1, 1):
            c.move_to(sx * 5, bt + 1); c.curve_to(sx * 12, bt - 1, sx * 18, bt, sx * 22, bt + 2); c.stroke()
        col, sh = o["suit"], o["suit_sh"]
        for sx in (-1, 1):
            side = [(sx * 2, bt + 52), (sx * 21, bt - 7), (sx * 30, bt - 6), (sx * 39, bt - 2), (sx * 45, bt + 6),
                    (sx * 47, bt + 20), (sx * 43, bt + 46), (sx * 31, bt + 82), (sx * 36, bt + 96), (sx * 2, bt + 94)]
            cut(k, side, col, shadow=False, lw=2.2)
            cut(k, [(sx * 2, bt + 52), (sx * 21, bt - 7), (sx * 28, bt - 6), (sx * 19, bt + 30)], sh, shadow=False, lw=1.6)
            c.set_source_rgb(*sh); c.set_line_width(1.6)
            c.move_to(sx * 27, bt + 56); c.curve_to(sx * 25, bt + 70, sx * 27, bt + 80, sx * 31, bt + 90); c.stroke()
        ellipse(k, 0, bt + 72, 3.4, 3.4, o["stud"], seed + 5, shadow=False, lw=1.3)
        for col_, lw in ((INK, 2.2), (o["stud"], 1.0)):
            c.set_source_rgb(*col_); c.set_line_width(lw)
            c.move_to(-11, bt - 4); c.curve_to(-8, bt + 8, -4, bt + 14, 0, bt + 16)
            c.curve_to(4, bt + 14, 8, bt + 8, 11, bt - 4); c.stroke()
        ellipse(k, 0, bt + 19, 2.6, 3.6, o["stud"], seed + 3, shadow=False, lw=1.2)
    return draw


def diva_v6(k, x, feet, s=1.0, face_kind="base", look=(0, 0), seed=7, pose="stand", silhouette=False, stance=True):
    o = E
    saved = []
    def patch(mods, name, val):
        for m in mods:
            if hasattr(m, name):
                saved.append((m, name, getattr(m, name)))
                setattr(m, name, val)
    patch(_HAIR_MODS, "HAIR", o["hair"]); patch(_HAIR_MODS, "HAIR_SHADE", o["shade"]); patch(_HAIR_MODS, "HAIR_SHINE", o["shine"])
    patch(_SKIN_MODS, "SKIN", o["skin"])
    patch(_RED_MODS, "RED", o["lips"]); patch(_RED_MODS, "RED_DARK", o["lips_dark"])
    patch((so,), "drop", lambda *a, **kw: None); patch((so,), "strand", _no_strand); patch((so,), "pearl", sd.gold_bead)
    patch((sbc,), "BLAZER", o["suit"]); patch((sbc,), "BLAZER_EDGE", o["suit_sh"])
    patch((sd,), "_interview_blazer", outfit_v6(o))
    patch((sd,), "WHITE", o["skin"]); patch((sd,), "WHITE_SHADE", _darker(o["skin"], 0.85))
    patch((ss,), "face", face_v6)
    patch((ss,), "ellipse", head_v6(ss.ellipse))
    patch((ss,), "TIGHTS", _darker(o["skin"], 0.96)); patch((ss,), "PUMPS", SKIRT_BLACK[0])
    old = (ss.LEGS[0], ss.STILETTO[0], ss.NECK[0], ss.GLOSS[0])
    ss.LEGS[0] = ((-6 if stance else 0, -LEG_V6), (10 if stance else 0, -LEG_V6))
    ss.STILETTO[0] = SKIRT_BLACK[0]
    ss.NECK[0] = NECK_V6
    ss.GLOSS[0] = False
    old_pony, old_v5, old_suit = sd.PONY[0], sd.LOOK_V5[0], sd.SUIT[:]
    sd.PONY[0] = False; sd.LOOK_V5[0] = False
    sd.SUIT[0], sd.SUIT[1] = o["suit"], o["suit_sh"]
    SKIN_NOW[0] = o["skin"]
    fy = feet - LEG_V6 * s
    hy = sofia_fs.HY
    c = k.c
    if silhouette:
        c.push_group()
    try:
        c.save(); c.translate(x, fy); c.scale(s, s); c.translate(0, -NECK_V6)
        c.translate(0, hy); c.scale(HEAD_S, HEAD_S); c.translate(0, -hy)
        mane_v6(k, o, seed)
        c.restore()
        out = sd.sofia(k, x, fy, s, pose=pose, face_kind=face_kind, look=look, seed=seed, badge=False,
                       tablet_kind="none")
        c.save(); c.translate(x, fy); c.scale(s, s)
        c.save(); c.translate(0, -NECK_V6); c.translate(0, hy); c.scale(HEAD_S, HEAD_S); c.translate(0, -hy)
        wave_v6(k, o, seed); earring_v4(k, o, seed)
        c.restore()
        lock_v4(k, o, sofia_fs.BODY_TOP + NECK_V6 - 2, seed)
        c.restore()
        return out
    finally:
        if silhouette:
            pat = c.pop_group()
            c.save(); c.set_source_rgb(0, 0, 0); c.mask(pat); c.restore()
        ss.LEGS[0], ss.STILETTO[0], ss.NECK[0], ss.GLOSS[0] = old
        sd.PONY[0], sd.LOOK_V5[0] = old_pony, old_v5
        sd.SUIT[0], sd.SUIT[1] = old_suit
        for m, name, val in reversed(saved):
            setattr(m, name, val)
        LIPS_NOW[0] = (D["lips"], D["lips_dark"])


def sheet_v6(out="../season-2/characters/host_s2_v6_sheet.png"):
    """The base character, every improvement of the third review; the evening dress beside it."""
    import client_ob
    import dh_cast
    import hands_v4 as hv
    import canon_enforce as ch
    import os
    ch.setup()
    os.makedirs(os.path.dirname(out), exist_ok=True)
    W, H = 1080, 1300
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W * 2, H * 2)
    c = cairo.Context(surf); c.scale(2, 2); k = Ctx(c, 0)
    c.set_source_rgb(0.93, 0.89, 0.82); c.paint()

    def t(x, y, s_, size=12, bold=0):
        c.select_font_face("Inter", 0, bold); c.set_font_size(size); c.set_source_rgb(0.15, 0.15, 0.18)
        c.move_to(x, y); c.show_text(s_)

    def box(x, y, w, h):
        c.set_source_rgb(0.15, 0.15, 0.18); c.set_line_width(1); c.rectangle(x, y, w, h); c.stroke()

    t(30, 40, "THE HOST · season 2 · look sheet v6 · the base character", 20, 1)
    t(30, 62, "v6 after the fourth review, less not more: lips 20 % narrower and 25 % slimmer, no white stroke; a narrower"
      " lower face; no cheek strokes; a finer nose; softer lashes and brows;", 11)
    t(30, 78, "the head 5 % smaller; a longer neck; round, narrower shoulders; the waist in; rounder hips; the skirt shorter"
      " on longer legs; less hair on the crown. Outfit and colours as v5.", 11)
    hv.enable()
    diva_v6(k, 190, 700, 1.55)
    t(120, 730, "the base, full figure", 12, 1)
    c.save(); c.rectangle(380, 110, 330, 330); c.clip()
    diva_v6(k, 545, 110 + 790, 2.45)
    c.restore(); box(380, 110, 330, 330)
    t(380, 458, "the base face: attractive without the smile", 12, 1)
    for i, (fk, lab) in enumerate((("onair", "ON AIR"), ("offair", "OFF AIR"))):
        x0 = 740 + i * 170
        c.save(); c.rectangle(x0, 110, 160, 160); c.clip()
        diva_v6(k, x0 + 80, 110 + 385, 1.2, face_kind=fk)
        c.restore(); box(x0, 110, 160, 160)
        t(x0 + 4, 288, lab, 12, 1)
    t(740, 310, "the switch: the same head, only the face changes", 11)
    t(740, 350, "EVENING (the champagne dress, v3/v4)", 12, 1)
    diva_v4(k, 830, 700, 0.95)
    t(30, 930, "AT SERIES SCALE,", 13, 1); t(30, 948, "AND THE SILHOUETTE", 13, 1)
    F = 1000
    c.set_source_rgb(0.45, 0.40, 0.34); c.set_line_width(1.5); c.move_to(20, F); c.line_to(W - 20, F); c.stroke()
    dh_cast.father(k, 420, F, 0.62)
    client_ob.client(k, 540, F, 0.52, pose="stand", face="confident")
    sd.LOOK_V5[0] = True
    sd.sofia(k, 665, F, 0.47, pose="stand", tablet_kind="none")
    sd.LOOK_V5[0] = False
    diva_v6(k, 775, F, 0.47)
    sd.LOOK_V5[0] = True
    c.push_group(); sd.sofia(k, 900, F, 0.47, pose="stand", tablet_kind="none"); pat = c.pop_group()
    c.save(); c.set_source_rgb(0, 0, 0); c.mask(pat); c.restore()
    sd.LOOK_V5[0] = False
    diva_v6(k, 1010, F, 0.47, silhouette=True)
    for x, s_ in ((420, "Father"), (540, "the Client"), (665, "Sofia"), (775, "HOST"), (900, "Sofia"), (1010, "HOST")):
        t(x - 25, F + 22, s_, 11, 1 if s_ == "HOST" else 0)
    t(30, 1070, "AT PHONE SIZE (270 px): Sofia | HOST | HOST on the studio's navy", 13, 1)
    c.save(); c.translate(40, 1080); c.scale(0.5, 0.5)
    sd.LOOK_V5[0] = True
    sd.sofia(k, 120, 330, 0.47, pose="stand", tablet_kind="none")
    sd.LOOK_V5[0] = False
    diva_v6(k, 280, 330, 0.47)
    c.set_source_rgb(0.10, 0.16, 0.38); c.rectangle(380, 40, 260, 330); c.fill()
    diva_v6(k, 510, 330, 0.47)
    c.restore()
    hv.disable()
    surf.write_to_png(out)
    print("wrote", out)



# ---- v7 (16 Dec, the fifth review, Tomas: "padarom ir tada klausiam") --------------------------------------------
# Between v5 and v6, not past either: a soft oval with a shorter, rounder chin and the cheeks' fullness back (no cheek
# lines); the eyes' outer corners and the brows' arches softer; a softer cupid's bow; rounder shoulders; a true pencil
# skirt (straight sides, no shorts); her own calves under the hem (the rig's leg, reshaped only for her).
def _almond7(k, x, y, o, look, seed, lid=-3.0, wide=0.0, small=False):
    c = k.c
    top, bot = 10.5 + wide, 7.5 + wide * 0.6
    def path():
        c.move_to(x - o * 11, y + 1)
        c.curve_to(x - o * 5, y - top, x + o * 7, y - top - 0.5, x + o * 12, y - 1.5)
        c.curve_to(x + o * 7, y + bot, x - o * 5, y + bot, x - o * 11, y + 1)
        c.close_path()
    path(); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(1.6); c.stroke()
    lx, ly = look
    px_, py_ = x + lx * 3.5, y + 1 + ly * 2.5
    c.save(); path(); c.clip()
    if small:
        c.set_source_rgb(*INK); c.arc(px_, py_, 3.6, 0, 2 * math.pi); c.fill()
    else:
        c.set_source_rgb(*IRIS); c.arc(px_, py_, 6.4, 0, 2 * math.pi); c.fill()
        c.set_source_rgb(*INK); c.set_line_width(1.1); c.arc(px_, py_, 6.4, 0, 2 * math.pi); c.stroke()
        c.arc(px_, py_, 2.9, 0, 2 * math.pi); c.fill()
    c.set_source_rgb(1, 1, 1); c.arc(px_ + 1.8, py_ - 2.0, 1.5, 0, 2 * math.pi); c.fill()
    if lid > -top:
        c.set_source_rgb(*SKIN_NOW[0]); c.rectangle(x - 15, y - top - 4, 30, top + 4 + lid); c.fill()
    c.restore()
    ly_ = max(lid, -top + 2)
    c.set_source_rgb(*INK); c.set_line_width(3.0); c.set_line_cap(1)
    c.move_to(x - o * 11, y + 1)
    c.curve_to(x - o * 5, y + ly_ - 2, x + o * 6, y + ly_ - 2.5, x + o * 12, y - 1.5); c.stroke()
    c.set_line_width(2.2)
    c.move_to(x + o * 11.5, y - 1.5); c.line_to(x + o * 15, y - 4); c.stroke()     # a shorter, flatter wing
    c.set_line_width(1.6)
    for ax, ln in ((8, 2.6), (11, 2.4)):
        u = (ax / 12.0) ** 2
        ay = y + (ly_ - 2.0) * (1 - u) - 1.5 * u
        c.move_to(x + o * ax, ay); c.line_to(x + o * (ax + 2.0), ay - ln); c.stroke()


def _brows7(k, x, y, l0, l1, r0, r1):
    c = k.c
    c.set_source_rgb(*INK); c.set_line_width(2.4); c.set_line_cap(1)
    c.move_to(x - 28, y + l0 + 1); c.curve_to(x - 22, y + min(l0, l1) - 2, x - 14, y + min(l0, l1) - 2, x - 7, y + l1); c.stroke()
    c.move_to(x + 7, y + r1); c.curve_to(x + 14, y + min(r0, r1) - 2, x + 22, y + min(r0, r1) - 2, x + 28, y + r0 + 1); c.stroke()


def _lips7(k, x, my, w=17, up=0.0, tilt=0.0):
    """v6's lips with a softer cupid's bow."""
    c = k.c
    w = w * 0.8
    l, r = (x - w, my - up), (x + w, my - up - tilt)
    c.move_to(*l)
    c.curve_to(x - w * 0.6, my - 5.8, x - w * 0.25, my - 6.4, x, my - 5.0)
    c.curve_to(x + w * 0.25, my - 6.4, x + w * 0.6, my - 5.8, *r)
    c.curve_to(x + w * 0.55, my + 8 - up * 0.3, x - w * 0.55, my + 8 - up * 0.3, *l)
    c.close_path()
    c.set_source_rgb(*BERRY[0]); c.fill_preserve()
    c.set_source_rgb(*BERRY[1]); c.set_line_width(1.4); c.stroke()
    c.move_to(l[0] + 1, l[1]); c.curve_to(x - 4, my + 1.5 - up * 0.4, x + 4, my + 1.5 - up * 0.4, r[0] - 1, r[1]); c.stroke()


def face_v7(k, x, y, kind="base", look=(0, 0), seed=0):
    spec = FACES_V4.get(kind) or FACES_V4["base"]
    ll, lr, extra, br, mouth, wide = spec
    lk = extra if extra is not None else look
    c = k.c
    c.save(); c.translate(x, y); c.scale(HEAD_S, HEAD_S); c.translate(-x, -y)
    for sx, lid in ((-16, ll), (16, lr)):
        _almond7(k, x + sx, y, -1 if sx < 0 else 1, lk, seed + sx, lid=lid, wide=wide, small=(kind == "wine"))
    _brows7(k, x, y, *br)
    _nose6(k, x, y)
    my = y + 31
    if mouth == "tilt":
        _lips7(k, x + 1, my, 15, up=1.5, tilt=3.5)
    elif mouth == "closed_wide":
        _lips7(k, x, my, 17, up=3)
    elif mouth == "pout":
        _lips7(k, x, my + 1, 12, up=-1.5)
    elif mouth == "pressed_up":
        _lips7(k, x, my, 18, up=4, tilt=1.5)
    elif mouth == "still":
        _lips7(k, x + 1, my, 14, up=0)
    elif mouth == "flat":
        _lips7(k, x + 2, my, 13, up=-1)
    elif mouth == "open":
        LIPS_NOW[0] = BERRY
        _smile_open(k, x, my, 15, 9)
    elif mouth == "shock":
        LIPS_NOW[0] = BERRY
        _smile_open(k, x, my + 1, 11, 13)
    c.restore()


def head_v7(orig):
    """A soft oval: the cheeks full, the chin shorter and round (between v5 and v6)."""
    def ellipse_(k, cx, cy, rx, ry, fill, seed, **kw):
        if rx == 50 and ry == 50 and tuple(fill) == tuple(E["skin"]):
            pts = []
            for i in range(56):
                a = 2 * math.pi * i / 56
                sx_, sy_ = math.cos(a), math.sin(a)
                taper = 1 - 0.15 * max(0.0, sy_) ** 2.4
                pts.append((cx + 46 * sx_ * taper, cy + (50 if sy_ > 0 else 46) * sy_))
            cut(k, pts, fill, **kw)
            return
        orig(k, cx, cy, rx, ry, fill, seed, **kw)
    return ellipse_


def outfit_v7(o, legs):
    """v6's outfit: rounder shoulders, a straight pencil skirt, and her calves below the hem.
    legs: the rig's ((dx, lift), (dx, lift)) so the calves follow the same shear as the rig's legs."""
    base = outfit_v6(o)
    def draw(k, body_top, seed):
        bt = body_top
        c = k.c
        tights = _darker(o["skin"], 0.96)
        for i, sx_ in enumerate((-14, 14)):                 # her calves, over the rig's straight legs, under the hem
            ldx, llift = legs[i]
            c.save(); c.transform(cairo.Matrix(1, 0, ldx / 100.0, 1 - llift / 100.0, ldx, -llift))
            cut(k, [(sx_ - 7.0, -74), (sx_ + 7.0, -74), (sx_ + 8.6, -42), (sx_ + 6.0, -26), (sx_ + 4.2, -13),
                    (sx_ - 4.2, -13), (sx_ - 5.8, -26), (sx_ - 7.8, -42)], tights, shadow=False, lw=1.8)
            c.restore()
        old = smooth
        def pencil(k_, pts, fill, lw=2.2, closed=True, outline=True):
            if tuple(fill) == tuple(SKIRT_BLACK[0]):          # the pencil skirt: straight sides, not a rounded tub
                cut(k_, [(-31, bt + 86), (31, bt + 86), (40, bt + 102), (44, bt + 120), (42, bt + 163),
                         (-40, bt + 163), (-42, bt + 120), (-38, bt + 102)], fill, shadow=False, lw=lw)
                return
            old(k_, pts, fill, lw, closed, outline)
        g = globals()
        g["smooth"] = pencil
        try:
            base(k, body_top, seed)
        finally:
            g["smooth"] = old
        col, sh = o["suit"], o["suit_sh"]
        for sx in (-1, 1):                                    # the shoulder's round cap over v6's line
            c.save()
            c.move_to(sx * 30, bt - 6); c.curve_to(sx * 40, bt - 5, sx * 46, bt + 2, sx * 47, bt + 16)
            c.line_to(sx * 41, bt + 16); c.line_to(sx * 30, bt + 4); c.close_path()
            c.set_source_rgb(*col); c.fill()
            c.move_to(sx * 30, bt - 6); c.curve_to(sx * 40, bt - 5, sx * 46, bt + 2, sx * 47, bt + 16)
            c.set_source_rgb(*INK); c.set_line_width(2.2); c.stroke()
            c.restore()
    return draw


def diva_v7(k, x, feet, s=1.0, face_kind="base", look=(0, 0), seed=7, pose="stand", silhouette=False, stance=True):
    legs = ((-6 if stance else 0, -LEG_V6), (10 if stance else 0, -LEG_V6))
    saved = (face_v6, head_v6, outfit_v6)
    g = globals()
    old_outfit = outfit_v6
    g["face_v6"], g["head_v6"] = face_v7, head_v7
    g["outfit_v6"] = lambda o: outfit_v7(o, legs)
    import types
    # outfit_v7 calls outfit_v6 for the base: give it the original
    def outfit_v7_bound(o, legs_=legs):
        g["outfit_v6"] = old_outfit
        try:
            return outfit_v7(o, legs_)
        finally:
            pass
    g["outfit_v6"] = outfit_v7_bound
    try:
        return diva_v6(k, x, feet, s, face_kind=face_kind, look=look, seed=seed, pose=pose, silhouette=silhouette,
                       stance=stance)
    finally:
        g["face_v6"], g["head_v6"], g["outfit_v6"] = saved



def sheet_v7(out="../season-2/characters/host_s2_v7_sheet.png"):
    """The portrait first (the review): v5, v6, v7 heads side by side; v7's full figure; the checks."""
    import hands_v4 as hv
    import canon_enforce as ch
    import os
    ch.setup()
    os.makedirs(os.path.dirname(out), exist_ok=True)
    W, H = 1080, 1120
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W * 2, H * 2)
    c = cairo.Context(surf); c.scale(2, 2); k = Ctx(c, 0)
    c.set_source_rgb(0.93, 0.89, 0.82); c.paint()

    def t(x, y, s_, size=12, bold=0):
        c.select_font_face("Inter", 0, bold); c.set_font_size(size); c.set_source_rgb(0.15, 0.15, 0.18)
        c.move_to(x, y); c.show_text(s_)

    def box(x, y, w, h):
        c.set_source_rgb(0.15, 0.15, 0.18); c.set_line_width(1); c.rectangle(x, y, w, h); c.stroke()

    t(30, 40, "THE HOST · season 2 · look sheet v7 · the portrait first", 20, 1)
    t(30, 62, "v7 after the fifth review, between v5 and v6: a soft oval, a shorter round chin, the cheeks full again (no"
      " lines); softer eye corners and brows; a softer cupid's bow;", 11)
    t(30, 78, "rounder shoulders; a straight pencil skirt; her own calves. Nose, hair, jewellery, colours unchanged.", 11)
    hv.enable()
    for i, (fn, lab) in enumerate(((diva_v5, "v5"), (diva_v6, "v6"), (diva_v7, "v7"))):
        x0 = 30 + i * 350
        c.save(); c.rectangle(x0, 100, 330, 330); c.clip()
        fn(k, x0 + 165, 100 + 800, 2.45)
        c.restore(); box(x0, 100, 330, 330)
        t(x0 + 4, 450, lab + (" (new)" if lab == "v7" else ""), 13, 1)
    diva_v7(k, 200, 1060, 1.45)
    t(150, 1090, "v7, full figure", 12, 1)
    for i, (fk, lab) in enumerate((("onair", "ON AIR"), ("offair", "OFF AIR"))):
        x0 = 420 + i * 170
        c.save(); c.rectangle(x0, 490, 160, 160); c.clip()
        diva_v7(k, x0 + 80, 490 + 385, 1.2, face_kind=fk)
        c.restore(); box(x0, 490, 160, 160)
        t(x0 + 4, 668, lab, 12, 1)
    t(420, 720, "AT PHONE SIZE (270 px): Sofia | v7 | v7 on navy", 13, 1)
    c.save(); c.translate(420, 730); c.scale(0.5, 0.5)
    sd.LOOK_V5[0] = True
    sd.sofia(k, 120, 330, 0.47, pose="stand", tablet_kind="none")
    sd.LOOK_V5[0] = False
    diva_v7(k, 280, 330, 0.47)
    c.set_source_rgb(0.10, 0.16, 0.38); c.rectangle(380, 40, 260, 330); c.fill()
    diva_v7(k, 510, 330, 0.47)
    c.restore()
    c.push_group(); diva_v7(k, 900, 1010, 0.47); pat = c.pop_group()
    c.save(); c.set_source_rgb(0, 0, 0); c.mask(pat); c.restore()
    t(860, 1040, "silhouette", 11)
    hv.disable()
    surf.write_to_png(out)
    print("wrote", out)


def people_card(out="../season-2/characters/host_s2_people_test_v1.png"):
    """For 2-3 people who have not seen the work: three faces, letters only, one question. The order is shuffled
    (A = v6, B = v7, C = v5) so the newest is not always last; the key is in the file name's sidecar, not on the card."""
    import hands_v4 as hv
    import canon_enforce as ch
    ch.setup()
    W, H = 1080, 560
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W * 2, H * 2)
    c = cairo.Context(surf); c.scale(2, 2); k = Ctx(c, 0)
    c.set_source_rgb(0.95, 0.94, 0.92); c.paint()

    def t(x, y, s_, size=12, bold=0):
        c.select_font_face("Inter", 0, bold); c.set_font_size(size); c.set_source_rgb(0.15, 0.15, 0.18)
        c.move_to(x, y); c.show_text(s_)

    t(30, 46, "Which one looks like a TV star?", 24, 1)
    hv.enable()
    for i, (fn, lab) in enumerate(((diva_v6, "A"), (diva_v7, "B"), (diva_v5, "C"))):
        x0 = 30 + i * 350
        c.save(); c.rectangle(x0, 80, 330, 400); c.clip()
        fn(k, x0 + 165, 80 + 860, 2.45)
        c.restore()
        c.set_source_rgb(0.15, 0.15, 0.18); c.set_line_width(1); c.rectangle(x0, 80, 330, 400); c.stroke()
        t(x0 + 150, 520, lab, 26, 1)
    hv.disable()
    surf.write_to_png(out)
    with open(out.replace(".png", "_key.txt"), "w") as f:
        f.write("A = v6, B = v7, C = v5 (shuffled so the newest is not last)\n")
    print("wrote", out)



# ---- v7 looks (16 Dec, Tomas: "B ruošiam variantus su kitais auskarais, kitomis suknelėmis, rekvizitais, savo laidos
# fone"). B = v7 is the base. Each look is the same rig and face; only the earring, the outfit and what is around her
# change. Nothing is held in a hand yet: a held mic, cards or a glass is a hand job and needs its own canon row first.
SHOW = dict(panel=(0.27, 0.10, 0.22), panel_sh=(0.18, 0.06, 0.15), bulb=(1.0, 0.86, 0.48), gold=(0.77, 0.63, 0.35),
            name=("DOWNTIME", "LIVE"))                       # the show's colour and its working name (not picked)


def _ear_at(seed=0):
    return 51, sofia_fs.HY + 22


def ear_stud(k, o, seed=0):
    ex, ey = _ear_at()
    ellipse(k, ex, ey + 2, 4.2, 4.2, EAR_GOLD, seed, shadow=False, lw=1.4)
    k.c.set_source_rgb(1, 0.95, 0.75); k.c.arc(ex - 1.2, ey + 0.8, 1.2, 0, 2 * math.pi); k.c.fill()


def ear_hoop(k, o, seed=0):
    ex, ey = _ear_at()
    c = k.c
    for col, lw in ((INK, 4.4), (EAR_GOLD, 2.4)):
        c.set_source_rgb(*col); c.set_line_width(lw); c.new_path(); c.arc(ex, ey + 10, 9, 0, 2 * math.pi); c.stroke()


def ear_pearl(k, o, seed=0):
    ex, ey = _ear_at()
    c = k.c
    ellipse(k, ex, ey, 3.0, 3.0, EAR_GOLD, seed, shadow=False, lw=1.3)
    for col, lw in ((INK, 2.4), (EAR_GOLD, 1.1)):
        c.set_source_rgb(*col); c.set_line_width(lw); c.move_to(ex, ey + 3); c.line_to(ex, ey + 8); c.stroke()
    ellipse(k, ex, ey + 13, 5.4, 6.0, (0.97, 0.95, 0.90), seed + 1, shadow=False, lw=1.4)
    c.set_source_rgb(1, 1, 1); c.arc(ex - 1.8, ey + 11, 1.6, 0, 2 * math.pi); c.fill()


def ear_bar(k, o, seed=0):
    ex, ey = _ear_at()
    ellipse(k, ex, ey, 3.0, 3.0, EAR_GOLD, seed, shadow=False, lw=1.3)
    cut(k, [(ex - 2.2, ey + 3), (ex + 2.2, ey + 3), (ex + 2.2, ey + 27), (ex - 2.2, ey + 27)], EAR_GOLD, shadow=False,
        lw=1.3)


def ear_chandelier(k, o, seed=0):
    ex, ey = _ear_at()
    c = k.c
    ellipse(k, ex, ey, 3.2, 3.2, EAR_GOLD, seed, shadow=False, lw=1.3)
    cut(k, [(ex, ey + 4), (ex + 9, ey + 14), (ex, ey + 26), (ex - 9, ey + 14)], EAR_GOLD, shadow=False, lw=1.4)
    cut(k, [(ex, ey + 9), (ex + 4.5, ey + 14), (ex, ey + 20), (ex - 4.5, ey + 14)], (0.62, 0.16, 0.29), shadow=False,
        lw=1.0)
    for dx in (-6, 0, 6):
        for col_, lw in ((INK, 2.0), (EAR_GOLD, 0.9)):
            c.set_source_rgb(*col_); c.set_line_width(lw)
            c.move_to(ex + dx * 0.4, ey + 24); c.line_to(ex + dx, ey + 27 + (3 if dx == 0 else 0)); c.stroke()
        ellipse(k, ex + dx, ey + 29 + (3 if dx == 0 else 0), 1.8, 1.8, EAR_GOLD, seed, shadow=False, lw=1.0)


EARRINGS7 = dict(drop=("gold drop (base)", earring_v4), stud=("gold stud", ear_stud), hoop=("small gold hoop", ear_hoop),
                 pearl=("pearl drop", ear_pearl), bar=("gold bar", ear_bar), chandelier=("evening chandelier",
                                                                                         ear_chandelier))


def _calves(k, o, legs):
    c = k.c
    tights = _darker(o["skin"], 0.96)
    for i, sx_ in enumerate((-14, 14)):
        ldx, llift = legs[i]
        c.save(); c.transform(cairo.Matrix(1, 0, ldx / 100.0, 1 - llift / 100.0, ldx, -llift))
        cut(k, [(sx_ - 7.0, -74), (sx_ + 7.0, -74), (sx_ + 8.6, -42), (sx_ + 6.0, -26), (sx_ + 4.2, -13),
                (sx_ - 4.2, -13), (sx_ - 5.8, -26), (sx_ - 7.8, -42)], tights, shadow=False, lw=1.8)
        c.restore()


def _neck(k, o, bt):
    c = k.c
    cut(k, [(-8, bt - 18 - NECK_V6), (8, bt - 18 - NECK_V6), (10, bt + 4), (-10, bt + 4)], o["skin"], shadow=False,
        outline=False)
    c.set_source_rgb(*INK); c.set_line_width(2.0)
    c.move_to(-8, bt - 14 - NECK_V6); c.line_to(-10, bt + 2); c.stroke()
    c.move_to(8, bt - 14 - NECK_V6); c.line_to(10, bt + 2); c.stroke()


def dress7(o, spec, legs):
    """One knee-length dress on her v7 silhouette. spec: col, sh, neck (v / square / boat / wrap), belt, spark, stain."""
    col, sh = spec["col"], spec["sh"]
    def draw(k, body_top, seed):
        bt = body_top
        c = k.c
        _calves(k, o, legs)
        _neck(k, o, bt)
        R = [(21, bt - 7), (34, bt - 6), (43, bt + 0), (47, bt + 14), (45, bt + 34), (38, bt + 60), (31, bt + 84),
             (38, bt + 100), (43, bt + 120), (42, bt + 163)]
        pts = R + [(-x_, y_) for x_, y_ in reversed(R)]
        cut(k, pts, col, shadow=False, lw=2.2)
        c.set_source_rgb(*sh); c.set_line_width(1.8); c.set_line_cap(1)
        c.move_to(-12, bt + 100); c.curve_to(-14, bt + 125, -13, bt + 145, -12, bt + 163); c.stroke()     # a fold
        c.move_to(34, bt + 30); c.curve_to(28, bt + 50, 25, bt + 68, 26, bt + 82); c.stroke()              # the side seam
        neck = spec["neck"]
        skin_sh = _darker(o["skin"], 0.85)
        c.set_line_width(2.0)
        if neck == "v":
            cut(k, [(-20, bt - 7), (20, bt - 7), (0, bt + 40)], o["skin"], shadow=False, outline=False)
            c.set_source_rgb(*INK); c.move_to(-20, bt - 7); c.line_to(0, bt + 40); c.line_to(20, bt - 7); c.stroke()
        elif neck == "square":
            cut(k, [(-21, bt - 7), (21, bt - 7), (20, bt + 20), (-20, bt + 20)], o["skin"], shadow=False, outline=False)
            c.set_source_rgb(*INK); c.move_to(-21, bt - 7); c.line_to(-20, bt + 20); c.line_to(20, bt + 20)
            c.line_to(21, bt - 7); c.stroke()
        elif neck == "boat":
            cut(k, [(-30, bt - 7), (30, bt - 7), (24, bt + 3), (0, bt + 8), (-24, bt + 3)], o["skin"], shadow=False,
                outline=False)
            c.set_source_rgb(*INK); c.move_to(-31, bt - 6); c.curve_to(-16, bt + 9, 16, bt + 9, 31, bt - 6); c.stroke()
        elif neck == "wrap":
            cut(k, [(-21, bt - 7), (21, bt - 7), (6, bt + 46)], o["skin"], shadow=False, outline=False)
            c.set_source_rgb(*INK); c.move_to(-21, bt - 7); c.curve_to(-10, bt + 20, 0, bt + 36, 6, bt + 46)
            c.curve_to(14, bt + 60, 24, bt + 74, 31, bt + 84); c.stroke()
            c.move_to(21, bt - 7); c.line_to(6, bt + 46); c.stroke()
            c.set_source_rgb(*sh); c.set_line_width(1.6)
            for d in (0, 10):
                c.move_to(31, bt + 84 + d); c.curve_to(24, bt + 100 + d, 20, bt + 120 + d, 22, bt + 150); c.stroke()
        if neck in ("v", "square", "wrap"):
            c.set_source_rgb(*skin_sh); c.set_line_width(1.4)
            for sx in (-1, 1):
                c.move_to(sx * 5, bt + 1); c.curve_to(sx * 12, bt - 1, sx * 16, bt, sx * 19, bt + 2); c.stroke()
        if spec.get("chain", True) and neck in ("v", "wrap"):
            for col_, lw in ((INK, 2.2), (o["stud"], 1.0)):
                c.set_source_rgb(*col_); c.set_line_width(lw)
                c.move_to(-11, bt - 4); c.curve_to(-8, bt + 8, -4, bt + 14, 0, bt + 16)
                c.curve_to(4, bt + 14, 8, bt + 8, 11, bt - 4); c.stroke()
            ellipse(k, 0, bt + 19, 2.6, 3.6, o["stud"], seed + 3, shadow=False, lw=1.2)
        if spec.get("belt"):
            cut(k, [(-31, bt + 80), (31, bt + 80), (32, bt + 89), (-32, bt + 89)], spec["belt"], shadow=False, lw=1.8)
            cut(k, [(-5, bt + 79), (5, bt + 79), (5, bt + 90), (-5, bt + 90)], o["stud"], shadow=False, lw=1.4)
        if spec.get("spark"):
            c.set_source_rgb(*DRESS_SPARK)
            for i in range(26):
                px_ = -36 + (i * 37) % 72
                py_ = bt + 12 + (i * 53) % 146
                c.arc(px_, py_, 1.3, 0, 2 * math.pi); c.fill()
        c.set_source_rgba(1, 1, 1, 0.35); c.set_line_width(3.0)                                    # the sheen
        c.move_to(-30, bt + 104); c.curve_to(-34, bt + 120, -34, bt + 136, -32, bt + 150); c.stroke()
        if spec.get("stain"):                                         # E3: the wine across the bodice and the skirt
            wine = (0.42, 0.06, 0.16)
            smooth(k, [(-6, bt + 30), (8, bt + 26), (18, bt + 36), (14, bt + 50), (22, bt + 62), (10, bt + 70),
                       (-2, bt + 60), (-14, bt + 52)], wine, lw=1.4)
            for dx, y0, ln in ((10, bt + 70, 26), (-2, bt + 62, 40), (18, bt + 64, 14)):
                c.set_source_rgb(*wine); c.set_line_width(4.0); c.set_line_cap(1)
                c.move_to(dx, y0); c.line_to(dx + 1, y0 + ln); c.stroke()
                c.arc(dx + 1, y0 + ln + 2, 3.0, 0, 2 * math.pi); c.fill()
    return draw


def trench7(o, spec, legs):
    """The field coat (E1 at the building's door): camel, belted, the collar up, over a black top."""
    col, sh = spec["col"], spec["sh"]
    def draw(k, body_top, seed):
        bt = body_top
        c = k.c
        _calves(k, o, legs)
        _neck(k, o, bt)
        R = [(18, bt - 8), (36, bt - 6), (45, bt + 2), (48, bt + 16), (46, bt + 40), (39, bt + 66), (35, bt + 84),
             (42, bt + 104), (48, bt + 140), (47, bt + 168)]
        cut(k, R + [(-x_, y_) for x_, y_ in reversed(R)], col, shadow=False, lw=2.2)
        cut(k, [(-17, bt - 7), (17, bt - 7), (0, bt + 44)], SKIRT_BLACK[0], shadow=False, lw=1.8)     # the black top
        for sx in (-1, 1):
            cut(k, [(sx * 17, bt - 10), (sx * 28, bt - 9), (sx * 30, bt + 14), (sx * 6, bt + 56), (sx * 2, bt + 52)],
                sh, shadow=False, lw=1.8)                                                             # the lapels
            for by in (bt + 64, bt + 100, bt + 120):
                ellipse(k, sx * 13, by, 3.0, 3.0, (0.30, 0.22, 0.14), seed + by, shadow=False, lw=1.1)
        c.set_source_rgb(*INK); c.set_line_width(1.8)
        c.move_to(4, bt + 56); c.line_to(6, bt + 168); c.stroke()                                    # the coat's front
        cut(k, [(-36, bt + 80), (36, bt + 80), (37, bt + 90), (-37, bt + 90)], sh, shadow=False, lw=1.8)       # the belt
        cut(k, [(-6, bt + 78), (6, bt + 78), (6, bt + 92), (-6, bt + 92)], sh, shadow=False, lw=1.6)
        c.set_source_rgb(*INK); c.set_line_width(1.4); c.rectangle(-3, bt + 81, 6, 8); c.stroke()
        c.set_source_rgb(*sh); c.set_line_width(1.6)
        c.move_to(-36, bt + 140); c.line_to(-38, bt + 166); c.stroke()
        c.move_to(30, bt + 30); c.curve_to(24, bt + 50, 22, bt + 66, 24, bt + 78); c.stroke()
    return draw


OUTFITS7 = {
    "suit":      dict(label="ivory suit (base)", use="the studio, daytime", fn="suit"),
    "emerald":   dict(label="emerald sheath", use="ON AIR, her show", fn=dress7, col=(0.08, 0.42, 0.33),
                      sh=(0.04, 0.28, 0.22), neck="square", sleeve="same", belt=None),
    "cobalt":    dict(label="cobalt wrap", use="E2, interviewing Don", fn=dress7, col=(0.12, 0.30, 0.66),
                      sh=(0.07, 0.19, 0.46), neck="wrap", sleeve="same", belt=None),
    "champagne": dict(label="champagne cocktail", use="E3, the terrace dinner", fn=dress7, col=(0.90, 0.80, 0.56),
                      sh=(0.74, 0.62, 0.38), neck="boat", sleeve="skin", spark=True, chain=False),
    "stained":   dict(label="champagne, after the spoon", use="E3, Sofia's accident", fn=dress7,
                      col=(0.90, 0.80, 0.56), sh=(0.74, 0.62, 0.38), neck="boat", sleeve="skin", spark=True,
                      chain=False, stain=True),
    "trench":    dict(label="camel trench", use="E1, the report at the door", fn=trench7, col=(0.76, 0.58, 0.36),
                      sh=(0.60, 0.43, 0.24), sleeve="same"),
    "berry":     dict(label="berry belted dress", use="finale, the arrest on air", fn=dress7, col=(0.55, 0.13, 0.26),
                      sh=(0.38, 0.07, 0.17), neck="v", sleeve="same", belt=SKIRT_BLACK[0]),
}


def diva_look(k, x, feet, s=1.0, outfit="suit", ear="drop", face_kind="base", look=(0, 0), seed=7, pose="stand",
              silhouette=False, stance=True):
    """v7 (B) in any look of OUTFITS7 with any earring of EARRINGS7."""
    legs = ((-6 if stance else 0, -LEG_V6), (10 if stance else 0, -LEG_V6))
    g = globals()
    names = ("face_v6", "head_v6", "outfit_v6", "earring_v4", "E")
    saved = {n: g[n] for n in names}
    spec = OUTFITS7[outfit]
    o2 = dict(saved["E"])
    if spec["fn"] != "suit":
        if spec["sleeve"] == "skin":
            o2["suit"], o2["suit_sh"] = o2["skin"], _darker(o2["skin"], 0.85)
        else:
            o2["suit"], o2["suit_sh"] = spec["col"], spec["sh"]
    def builder(o):
        g["outfit_v6"] = saved["outfit_v6"]
        if spec["fn"] == "suit":
            return outfit_v7(o, legs)
        return spec["fn"](o, spec, legs)
    g["face_v6"], g["head_v6"], g["outfit_v6"] = face_v7, head_v7, builder
    g["earring_v4"], g["E"] = EARRINGS7[ear][1], o2
    try:
        return diva_v6(k, x, feet, s, face_kind=face_kind, look=look, seed=seed, pose=pose, silhouette=silhouette,
                       stance=stance)
    finally:
        for n in names:
            g[n] = saved[n]


# ---- the props (not in the hand yet) ----
def cue_cards(k, x, y, s=1.0, seed=0):
    c = k.c
    c.save(); c.translate(x, y); c.scale(s, s)
    cut(k, [(-24, -30), (22, -34), (26, 30), (-20, 34)], (0.96, 0.95, 0.90), shadow=False, lw=1.8)
    cut(k, [(-28, -34), (20, -36), (22, 30), (-26, 32)], (0.99, 0.98, 0.95), shadow=False, lw=1.8)
    c.set_source_rgb(0.55, 0.55, 0.58); c.set_line_width(1.6)
    for i in range(5):
        c.move_to(-20, -22 + i * 10); c.line_to(12 - (i % 2) * 8, -23 + i * 10); c.stroke()
    cut(k, [(-28, -34), (20, -36), (20.4, -26), (-27.6, -24)], SHOW["panel"], shadow=False, lw=1.4)
    c.restore()


def earpiece(k, x, y, s=1.0, seed=0):
    c = k.c
    c.save(); c.translate(x, y); c.scale(s, s)
    c.set_source_rgb(*INK); c.set_line_width(2.6)
    c.move_to(0, 6)
    for i in range(6):
        c.curve_to(10, 10 + i * 9, -10, 14 + i * 9, 0, 18 + i * 9)
    c.stroke()
    c.set_source_rgb(0.86, 0.80, 0.72); c.set_line_width(1.2)
    c.move_to(0, 6)
    for i in range(6):
        c.curve_to(10, 10 + i * 9, -10, 14 + i * 9, 0, 18 + i * 9)
    c.stroke()
    ellipse(k, 0, 0, 7, 8, (0.90, 0.84, 0.76), seed, shadow=False, lw=1.6)
    c.restore()


def wine_glass(k, x, y, s=1.0, seed=0, full=True):
    c = k.c
    c.save(); c.translate(x, y); c.scale(s, s)
    if full:
        cut(k, [(-13, -34), (13, -34), (11, -24), (0, -14), (-11, -24)], (0.48, 0.06, 0.16), shadow=False, outline=False)
    c.set_source_rgba(0.85, 0.92, 0.96, 0.5)
    c.move_to(-16, -56); c.curve_to(-16, -30, -10, -14, 0, -12); c.curve_to(10, -14, 16, -30, 16, -56); c.close_path()
    c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(1.8); c.stroke()
    c.move_to(0, -12); c.line_to(0, 22); c.stroke()
    c.move_to(-14, 24); c.curve_to(-6, 20, 6, 20, 14, 24); c.stroke()
    c.restore()


def compact(k, x, y, s=1.0, seed=0):
    c = k.c
    c.save(); c.translate(x, y); c.scale(s, s)
    ellipse(k, 0, 0, 22, 22, SHOW["gold"], seed, shadow=False, lw=1.8)
    ellipse(k, 0, 0, 15, 15, (0.88, 0.92, 0.95), seed, shadow=False, lw=1.4)
    cut(k, [(28, -6), (52, -6), (52, 6), (28, 6)], SKIRT_BLACK[0], shadow=False, lw=1.6)     # the lipstick
    cut(k, [(52, -5), (62, -4), (64, 0), (62, 4), (52, 5)], BERRY[0], shadow=False, lw=1.4)
    c.restore()


def mug_live(k, x, y, s=1.0, seed=0):
    c = k.c
    c.save(); c.translate(x, y); c.scale(s, s)
    c.set_source_rgb(*INK); c.set_line_width(4.0); c.new_path(); c.arc(17, 0, 9, -1.3, 1.3); c.stroke()
    cut(k, [(-16, -18), (16, -18), (14, 18), (-14, 18)], SHOW["panel"], shadow=False, lw=1.8)
    c.select_font_face("Lilita One", 0, 0); c.set_font_size(9); c.set_source_rgb(*SHOW["bulb"])
    c.move_to(-10, 4); c.show_text("LIVE")
    c.restore()


def mic_stand(k, x, base, s=1.0, seed=0):
    c = k.c
    c.save(); c.translate(x, base); c.scale(s, s)
    c.set_source_rgb(*INK); c.set_line_width(3.0)
    c.move_to(0, 0); c.line_to(0, -120); c.stroke()
    ellipse(k, 0, 0, 22, 5, (0.20, 0.20, 0.22), seed, shadow=False, lw=1.6)
    c.restore()
    microphone(k, x, base - 128 * s, 0.7 * s, ang=0, flag=SHOW["panel"], seed=seed)


# ---- her show: DOWNTIME redressed (D5) ----
def studio(k, x0, y0, w, h, seed=0):
    """The DOWNTIME cafe as her studio (D5): the cafe's wall and window behind; the rolling panel (the show's colour,
    a ring of bulbs, the name); two lights; two chairs and a low table; the ON AIR light. A sketch for the set page,
    not the set."""
    c = k.c
    c.save(); c.rectangle(x0, y0, w, h); c.clip(); c.translate(x0, y0)
    c.set_source_rgb(0.86, 0.74, 0.58); c.rectangle(0, 0, w, h); c.fill()                       # the cafe's wall
    c.set_source_rgb(0.72, 0.58, 0.42)
    for i in range(0, w, 24):
        c.rectangle(i, 0, 2, h * 0.62); c.fill()
    cut(k, [(14, 40), (w * 0.26, 40), (w * 0.26, h * 0.42), (14, h * 0.42)], (0.70, 0.84, 0.92), shadow=False, lw=2.4)
    c.set_source_rgb(0.55, 0.20, 0.12); c.rectangle(0, h * 0.62, w, h * 0.38); c.fill()           # the floor
    c.set_source_rgb(0.45, 0.15, 0.09)
    for i in range(-h, w, 40):
        c.move_to(i, h); c.line_to(i + h * 0.38, h * 0.62); c.set_line_width(1.2); c.stroke()
    px0, px1, py0, py1 = w * 0.14, w * 0.86, h * 0.08, h * 0.64                                 # the rolling panel
    cut(k, [(px0, py0), (px1, py0), (px1, py1), (px0, py1)], SHOW["panel"], shadow=False, lw=2.6)
    for wx in (px0 + 14, px1 - 14):
        ellipse(k, wx, py1 + 6, 7, 7, (0.20, 0.20, 0.22), seed, shadow=False, lw=1.6)
    cx, cy, r = w / 2, h * 0.26, w * 0.27
    c.set_source_rgb(*SHOW["panel_sh"]); c.arc(cx, cy, r, 0, 2 * math.pi); c.fill()
    for i in range(28):
        a = 2 * math.pi * i / 28
        c.set_source_rgb(*SHOW["bulb"]); c.arc(cx + r * math.cos(a), cy + r * math.sin(a), 3.4, 0, 2 * math.pi)
        c.fill()
    c.select_font_face("Lilita One", 0, 0)
    for txt, size, dy in ((SHOW["name"][0], w * 0.11, -4), (SHOW["name"][1], w * 0.15, w * 0.14)):
        c.set_font_size(size); e = c.text_extents(txt)
        c.move_to(cx - e.width / 2 - e.x_bearing, cy + dy); c.text_path(txt)
        c.set_source_rgb(*SHOW["bulb"]); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(1.4); c.stroke()
    cut(k, [(w * 0.40, 10), (w * 0.60, 10), (w * 0.60, 32), (w * 0.40, 32)], (0.78, 0.10, 0.12), shadow=False, lw=2)
    c.set_font_size(13); c.set_source_rgb(1, 0.92, 0.88); e = c.text_extents("ON AIR")
    c.move_to(w / 2 - e.width / 2 - e.x_bearing, 26); c.show_text("ON AIR")
    for lx, flip in ((22, 1), (w - 22, -1)):                                                    # the two lights
        c.set_source_rgba(1, 0.95, 0.78, 0.18)
        c.move_to(lx, h * 0.30); c.line_to(lx + flip * w * 0.55, h * 0.78); c.line_to(lx + flip * w * 0.20, h * 0.86)
        c.close_path(); c.fill()
        c.set_source_rgb(*INK); c.set_line_width(2.6); c.move_to(lx, h * 0.30); c.line_to(lx, h * 0.74); c.stroke()
        for d in (-12, 12):
            c.move_to(lx, h * 0.74); c.line_to(lx + d, h * 0.78); c.stroke()
        cut(k, [(lx - 12, h * 0.26), (lx + 12, h * 0.26), (lx + 16 * flip, h * 0.33), (lx - 4 * flip, h * 0.35)],
            (0.22, 0.22, 0.24), shadow=False, lw=1.8)
    for chx, flip in ((w * 0.22, 1), (w * 0.78, -1)):                                           # the two chairs
        cut(k, [(chx - 34, h * 0.60), (chx + 34, h * 0.60), (chx + 38, h * 0.78), (chx - 38, h * 0.78)],
            SHOW["gold"], shadow=False, lw=2.2)
        cut(k, [(chx - 40, h * 0.70), (chx + 40, h * 0.70), (chx + 40, h * 0.80), (chx - 40, h * 0.80)],
            _darker(SHOW["gold"], 0.85), shadow=False, lw=2.2)
    cut(k, [(w * 0.40, h * 0.76), (w * 0.60, h * 0.76), (w * 0.58, h * 0.79), (w * 0.42, h * 0.79)],
        (0.20, 0.14, 0.10), shadow=False, lw=2)                                                 # the low table
    c.set_source_rgb(*INK); c.set_line_width(3); c.move_to(w / 2, h * 0.79); c.line_to(w / 2, h * 0.86); c.stroke()
    mug_live(k, w * 0.45, h * 0.74, 0.6, seed)
    mug_live(k, w * 0.55, h * 0.74, 0.6, seed)
    c.restore()


def sheet_v7_looks(out="../season-2/characters/host_s2_v7_looks_sheet.png"):
    import hands_v4 as hv
    import canon_enforce as ch
    ch.setup()
    W, H = 1080, 1560
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W * 2, H * 2)
    c = cairo.Context(surf); c.scale(2, 2); k = Ctx(c, 0)
    c.set_source_rgb(0.93, 0.89, 0.82); c.paint()

    def t(x, y, s_, size=12, bold=0):
        c.select_font_face("Inter", 0, bold); c.set_font_size(size); c.set_source_rgb(0.15, 0.15, 0.18)
        c.move_to(x, y); c.show_text(s_)

    def box(x, y, w, h):
        c.set_source_rgb(0.15, 0.15, 0.18); c.set_line_width(1); c.rectangle(x, y, w, h); c.stroke()

    t(30, 40, "THE HOST · season 2 · v7 (B) looks · wardrobe, earrings, props, her show", 20, 1)
    t(30, 62, "The same rig and face in every look; only the outfit, the earring and the room change. All for picking:"
      " nothing here is locked.", 11)
    hv.enable()
    looks = (("suit", "drop"), ("emerald", "stud"), ("cobalt", "hoop"), ("champagne", "chandelier"),
             ("stained", "chandelier"), ("trench", "stud"), ("berry", "bar"))
    t(30, 92, "1  OUTFITS (each with its earring, and where it is worn)", 13, 1)
    for i, (oname, ear) in enumerate(looks):
        x0 = 20 + i * 150
        diva_look(k, x0 + 75, 470, 0.88, outfit=oname, ear=ear, face_kind="offair" if oname == "stained" else "base",
                  stance=(i % 2 == 0))
        spec = OUTFITS7[oname]
        t(x0 + 4, 494, spec["label"], 10.5, 1)
        t(x0 + 4, 509, spec["use"], 9.5)
    t(30, 552, "2  EARRINGS (the v7 suit, the same face)", 13, 1)
    for i, ear in enumerate(("drop", "stud", "hoop", "pearl", "bar", "chandelier")):
        x0 = 30 + i * 172
        c.save(); c.rectangle(x0, 566, 160, 160); c.clip()
        c.set_source_rgb(0.97, 0.95, 0.91); c.paint()
        diva_look(k, x0 + 34, 566 + 575, 1.75, ear=ear)
        c.restore(); box(x0, 566, 160, 160)
        t(x0 + 4, 744, EARRINGS7[ear][0], 11, 1)
    t(30, 790, "3  HER SHOW: DOWNTIME redressed (D5), 9:16", 13, 1)
    sx0, sy0, sw, sh_ = 30, 804, 400, 711
    studio(k, sx0, sy0, sw, sh_)
    c.save(); c.rectangle(sx0, sy0, sw, sh_); c.clip()
    diva_look(k, sx0 + sw * 0.5, sy0 + sh_ * 0.97, 1.05, outfit="emerald", ear="stud", face_kind="onair")
    mic_stand(k, sx0 + sw * 0.74, sy0 + sh_ * 0.97, 1.0)
    c.restore(); box(sx0, sy0, sw, sh_)
    sx1 = 450
    studio(k, sx1, sy0, 200, 356)
    c.save(); c.rectangle(sx1, sy0, 200, 356); c.clip()
    diva_look(k, sx1 + 100, sy0 + 345, 0.52, outfit="cobalt", ear="hoop", face_kind="onair")
    c.restore(); box(sx1, sy0, 200, 356)
    t(sx1, sy0 + 372, "the same set, cobalt (E2)", 10.5, 1)
    t(670, 820, "4  PROPS (beside her: in the hand later)", 13, 1)
    microphone(k, 700, 850, 0.9, flag=SHOW["panel"])
    t(682, 952, "mic", 10)
    cue_cards(k, 785, 890, 1.0)
    t(765, 952, "cue cards", 10)
    earpiece(k, 870, 860, 1.0)
    t(856, 952, "earpiece", 10)
    wine_glass(k, 960, 905, 1.0)
    t(940, 952, "wine (E3)", 10)
    compact(k, 700, 1010, 0.9)
    t(680, 1050, "compact, lipstick", 10)
    mug_live(k, 830, 1010, 1.2)
    t(808, 1050, "the show mug", 10)
    mic_stand(k, 960, 1030, 0.6)
    t(938, 1050, "desk mic", 10)
    notes = ["WHAT IS NEW HERE",
             "· Seven looks on one rig: suit, emerald,",
             "  cobalt, champagne (+ wine stain), trench, berry.",
             "· Six earrings; the drop stays the base.",
             "· Her show's colour: deep plum with gold bulbs",
             "  (every dress reads on it, cobalt too).",
             "· The show's name DOWNTIME LIVE is a working",
             "  name: yours to pick.",
             "",
             "NOT YET",
             "· Hands on props (mic, cards, glass): each is a",
             "  hand job; it needs a canon row first.",
             "· The make-up and manicure rig.",
             "· The set page for DOWNTIME inside (K5)."]
    for i, ln in enumerate(notes):
        t(670, 1200 + i * 18, ln, 11, 1 if ln.isupper() else 0)
    hv.disable()
    surf.write_to_png(out)
    print("wrote", out)



# ---- 16 Dec, Tomas: the host is RUBY; her show is GOOD MORNING, RUBY! (locked). "Your morning. Her version."
# The ON AIR smile was a "vampire" smile (a straight thin band of teeth under heavy lips): now an American TV smile,
# the upper teeth a full row following the lip, the corners up, the lower lip full under it.
STAR_CLEAN = [False]                                        # v2: no tooth gaps, no corner marks
RUBY = dict(red=(0.68, 0.07, 0.16), red_sh=(0.46, 0.04, 0.11), gold=(0.86, 0.72, 0.44), gold_sh=(0.66, 0.52, 0.28),
            cream=(0.97, 0.92, 0.84), cream_sh=(0.88, 0.80, 0.68))
STAR_SMILE = [False]


def _smile_star(k, x, my, w=17.0, big=1.0):
    c = k.c
    lips, lips_dk = BERRY
    w = w * (1.0 + 0.08 * big)
    my = my - 2
    cy = my - 4                                   # the corners, up
    open_h = 9.5 * big
    def top_edge(start=True):
        if start:
            c.move_to(x - w, cy)
        c.curve_to(x - w * 0.55, my + 1.5, x + w * 0.55, my + 1.5, x + w, cy)
    def bottom_back(depth):
        c.curve_to(x + w * 0.7, my + depth, x - w * 0.7, my + depth, x - w, cy)
    # the lower lip (under everything)
    c.move_to(x - w + 1, cy + 1); c.curve_to(x - w * 0.7, my + open_h + 1, x + w * 0.7, my + open_h + 1, x + w - 1, cy + 1)
    c.curve_to(x + w * 0.62, my + open_h + 6, x - w * 0.62, my + open_h + 6, x - w + 1, cy + 1); c.close_path()
    c.set_source_rgb(*lips); c.fill_preserve(); c.set_source_rgb(*lips_dk); c.set_line_width(1.4); c.stroke()
    # the opening
    top_edge(); bottom_back(open_h); c.close_path()
    c.set_source_rgb(*MOUTH_IN); c.fill()
    c.save(); top_edge(); bottom_back(open_h); c.close_path(); c.clip()
    top_edge()                                    # the upper teeth: a full row along the lip
    c.curve_to(x + w * 0.6, my + 9 * big, x - w * 0.6, my + 9 * big, x - w, cy); c.close_path()
    c.set_source_rgb(*TEETH); c.fill()
    c.set_source_rgb(0.86, 0.84, 0.82); c.set_line_width(0.9)
    for tx in ((-0.5, 0.0, 0.5) if not STAR_CLEAN[0] else ()):   # three faint gaps, no more
        c.move_to(x + tx * w, my); c.line_to(x + tx * w, my + 6.5 * big); c.stroke()
    c.move_to(x - w * 0.5, my + open_h + 2)       # the lower teeth: a sliver
    c.curve_to(x - w * 0.3, my + open_h - 4, x + w * 0.3, my + open_h - 4, x + w * 0.5, my + open_h + 2)
    c.close_path(); c.set_source_rgb(*TEETH); c.fill()
    c.restore()
    # the upper lip: thin, a soft bow, along the teeth
    c.move_to(x - w - 1, cy)
    c.curve_to(x - w * 0.6, my - 7, x - w * 0.25, my - 7.8, x, my - 5.8)
    c.curve_to(x + w * 0.25, my - 7.8, x + w * 0.6, my - 7, x + w + 1, cy)
    c.curve_to(x + w * 0.55, my + 1.5, x - w * 0.55, my + 1.5, x - w - 1, cy); c.close_path()
    c.set_source_rgb(*lips); c.fill_preserve(); c.set_source_rgb(*lips_dk); c.set_line_width(1.4); c.stroke()
    c.set_source_rgba(1, 1, 1, 0.55); c.set_line_width(1.6); c.set_line_cap(1)
    c.move_to(x - 4, my + open_h - 1.2); c.line_to(x + 1, my + open_h - 1.2); c.stroke()  # the lower lip's shine
    c.set_source_rgb(*_darker(SKIN_NOW[0], 0.86)); c.set_line_width(1.2); c.set_line_cap(1)  # the cheeks lift
    for sx in ((-1, 1) if not STAR_CLEAN[0] else ()):
        c.move_to(x + sx * (w + 2), cy - 4); c.curve_to(x + sx * (w + 4), cy - 2, x + sx * (w + 4), cy + 1,
                                                        x + sx * (w + 3), cy + 2); c.stroke()


_face_v7_plain = face_v7


def face_v7_star(k, x, y, kind="base", look=(0, 0), seed=0):
    if kind != "onair":
        return _face_v7_plain(k, x, y, kind=kind, look=look, seed=seed)
    # the eyes and brows of ON AIR, a closed mouth slot, then the star smile on top
    spec = FACES_V4["onair"]
    ll, lr, extra, br, mouth, wide = spec
    lk = extra if extra is not None else look
    c = k.c
    c.save(); c.translate(x, y); c.scale(HEAD_S, HEAD_S); c.translate(-x, -y)
    for sx, lid in ((-16, ll), (16, lr)):
        _almond7(k, x + sx, y, -1 if sx < 0 else 1, lk, seed + sx, lid=lid, wide=wide)
    _brows7(k, x, y, *br)
    _nose6(k, x, y)
    _smile_star(k, x, y + 31)
    c.restore()


def ruby(k, x, feet, s=1.0, outfit="suit", ear="drop", face_kind="base", **kw):
    """RUBY: v7 (B) with the star smile ON AIR."""
    g = globals()
    old = g["face_v7"]
    g["face_v7"] = face_v7_star
    try:
        return diva_look(k, x, feet, s, outfit=outfit, ear=ear, face_kind=face_kind, **kw)
    finally:
        g["face_v7"] = old


def sunrise_logo(k, x, y, r, seed=0, ink=True):
    """The show's new symbol: a half sun rising out of a line, seven rays; gold on ruby."""
    c = k.c
    c.save(); c.translate(x, y)
    for i in range(7):
        a = math.pi + math.pi * (i + 0.5) / 7
        c.save(); c.rotate(a)
        cut(k, [(r * 1.18, -r * 0.09), (r * 1.62, 0), (r * 1.18, r * 0.09)], RUBY["gold"], shadow=False,
            lw=1.4 if ink else 0, outline=ink)
        c.restore()
    c.new_path(); c.arc(0, 0, r, math.pi, 2 * math.pi); c.close_path()
    c.set_source_rgb(*RUBY["gold"]); c.fill_preserve()
    if ink:
        c.set_source_rgb(*INK); c.set_line_width(1.8); c.stroke()
    c.new_path()
    c.set_source_rgb(*RUBY["red"]); c.arc(0, 0, r * 0.55, math.pi, 2 * math.pi); c.close_path(); c.fill()
    c.set_source_rgb(*RUBY["gold"]); c.set_line_width(r * 0.12); c.move_to(-r * 1.7, r * 0.08); c.line_to(r * 1.7, r * 0.08)
    c.stroke()
    c.restore()


def _txt_c(c, cx, y, txt, size, col, font="Lilita One", stroke=None):
    c.select_font_face(font, 0, 1 if font == "Inter" else 0); c.set_font_size(size)
    e = c.text_extents(txt)
    c.move_to(cx - e.width / 2 - e.x_bearing, y); c.text_path(txt)
    c.set_source_rgb(*col); c.fill_preserve()
    if stroke:
        c.set_source_rgb(*stroke[0]); c.set_line_width(stroke[1]); c.stroke()
    else:
        c.new_path()


def ruby_mug(k, x, y, s=1.0, seed=0):
    c = k.c
    c.save(); c.translate(x, y); c.scale(s, s)
    c.set_source_rgb(*INK); c.set_line_width(4.4); c.new_path(); c.arc(17, 0, 9, -1.3, 1.3); c.stroke()
    c.set_source_rgb(*RUBY["gold"]); c.set_line_width(2.2); c.new_path(); c.arc(17, 0, 9, -1.3, 1.3); c.stroke()
    cut(k, [(-16, -18), (16, -18), (14, 18), (-14, 18)], RUBY["red"], shadow=False, lw=1.8)
    sunrise_logo(k, 0, -2, 5.2, ink=False)
    _txt_c(c, 0, 12, "RUBY", 8.5, RUBY["gold"])
    c.restore()


def studio_ruby(k, x0, y0, w, h, seed=0, clock="06:59", ticker="BREAKING NEWS", crawl="RUBY LOOKS AMAZING TODAY"):
    """GOOD MORNING, RUBY! A prestige American morning show: ruby red, champagne gold, warm cream; the city at sunrise
    through a panoramic window; two elegant chairs and a coffee table; the news screen with its BREAKING NEWS band;
    a digital clock; her own mugs. The perfect smile in front, the chaos behind it (to come, per episode)."""
    c = k.c
    c.save(); c.rectangle(x0, y0, w, h); c.clip(); c.translate(x0, y0)
    c.set_source_rgb(*RUBY["cream"]); c.rectangle(0, 0, w, h); c.fill()
    # the panoramic window: the sky at sunrise, the sun, the city
    wx0, wx1, wy0, wy1 = 0, w, h * 0.17, h * 0.55
    sky = cairo.LinearGradient(0, wy0, 0, wy1)
    sky.add_color_stop_rgb(0, 0.98, 0.80, 0.66); sky.add_color_stop_rgb(0.55, 0.99, 0.66, 0.46)
    sky.add_color_stop_rgb(1, 1.0, 0.86, 0.60)
    c.set_source(sky); c.rectangle(wx0, wy0, wx1 - wx0, wy1 - wy0); c.fill()
    sx_, sy_ = w * 0.62, wy1 - (wy1 - wy0) * 0.30
    for rr, a in ((w * 0.30, 0.18), (w * 0.20, 0.28)):
        c.set_source_rgba(1, 0.95, 0.70, a); c.arc(sx_, sy_, rr, 0, 2 * math.pi); c.fill()
    c.set_source_rgb(1.0, 0.86, 0.42); c.arc(sx_, sy_, w * 0.10, 0, 2 * math.pi); c.fill()
    import random
    rnd = random.Random(31)
    bx = -4
    while bx < w:                                        # the city: two layers of towers
        bw = rnd.uniform(w * 0.05, w * 0.11); bh = rnd.uniform(0.25, 0.70) * (wy1 - wy0)
        c.set_source_rgb(0.80, 0.56, 0.52); c.rectangle(bx, wy1 - bh, bw, bh); c.fill()
        bx += bw + rnd.uniform(0, 3)
    bx = -10
    while bx < w:
        bw = rnd.uniform(w * 0.06, w * 0.13); bh = rnd.uniform(0.12, 0.45) * (wy1 - wy0)
        c.set_source_rgb(0.60, 0.34, 0.36); c.rectangle(bx, wy1 - bh, bw, bh); c.fill()
        c.set_source_rgba(1, 0.92, 0.66, 0.8)
        for wy_ in range(int(wy1 - bh + 6), int(wy1 - 4), 9):
            for wx_ in range(int(bx + 4), int(bx + bw - 4), 7):
                if rnd.random() < 0.35:
                    c.rectangle(wx_, wy_, 3, 4); c.fill()
        bx += bw + rnd.uniform(1, 5)
    c.set_source_rgb(*RUBY["gold"])                       # the window's gold mullions
    for i in range(1, 5):
        c.rectangle(w * i / 5 - 2.5, wy0, 5, wy1 - wy0); c.fill()
    c.rectangle(0, wy0 - 4, w, 8); c.fill(); c.rectangle(0, wy1 - 4, w, 8); c.fill()
    c.set_source_rgb(*INK); c.set_line_width(2.2)
    c.move_to(0, wy0 - 4); c.line_to(w, wy0 - 4); c.stroke(); c.move_to(0, wy1 + 4); c.line_to(w, wy1 + 4); c.stroke()
    # the header: ruby, the sunrise logo, the name, the line
    c.set_source_rgb(*RUBY["red"]); c.rectangle(0, 0, w, wy0 - 4); c.fill()
    c.set_source_rgb(*RUBY["red_sh"]); c.rectangle(0, wy0 - 12, w, 8); c.fill()
    sunrise_logo(k, w * 0.5, h * 0.062, w * 0.075)
    _txt_c(c, w * 0.5, h * 0.112, "GOOD MORNING, RUBY!", w * 0.085, RUBY["cream"], stroke=(INK, 1.4))
    _txt_c(c, w * 0.5, h * 0.140, "Your morning. Her version.", w * 0.036, RUBY["gold"], font="Inter")
    # the news screen (left) with its BREAKING NEWS band, the digital clock (right)
    tx0, ty0, tw, th = w * 0.05, h * 0.21, w * 0.40, h * 0.16
    cut(k, [(tx0, ty0), (tx0 + tw, ty0), (tx0 + tw, ty0 + th), (tx0, ty0 + th)], (0.10, 0.10, 0.14), shadow=False, lw=2.4)
    c.set_source_rgb(0.20, 0.30, 0.52); c.rectangle(tx0 + 4, ty0 + 4, tw - 8, th * 0.62); c.fill()
    c.set_source_rgb(0.86, 0.88, 0.92)                    # a headline picture: a podium and a flag, no words
    c.rectangle(tx0 + tw * 0.40, ty0 + th * 0.30, tw * 0.20, th * 0.36); c.fill()
    c.rectangle(tx0 + tw * 0.70, ty0 + th * 0.12, 2, th * 0.50); c.fill()
    c.set_source_rgb(*RUBY["red"]); c.rectangle(tx0 + tw * 0.70 + 2, ty0 + th * 0.12, tw * 0.12, th * 0.12); c.fill()
    c.set_source_rgb(*RUBY["red"]); c.rectangle(tx0 + 4, ty0 + th * 0.66, tw - 8, th * 0.17); c.fill()
    _txt_c(c, tx0 + tw * 0.5, ty0 + th * 0.79, ticker, th * 0.13, (1, 1, 1), font="Inter")
    c.set_source_rgb(1, 1, 1); c.rectangle(tx0 + 4, ty0 + th * 0.83, tw - 8, th * 0.14); c.fill()
    c.select_font_face("Inter", 0, 1); fs_ = th * 0.10; c.set_font_size(fs_)
    fs_ = min(fs_, fs_ * (tw - 16) / c.text_extents(crawl).width)
    _txt_c(c, tx0 + tw * 0.5, ty0 + th * 0.94, crawl, fs_, (0.12, 0.12, 0.16), font="Inter")
    cx0, cy0, cw, chh = w * 0.62, h * 0.24, w * 0.32, h * 0.075
    cut(k, [(cx0, cy0), (cx0 + cw, cy0), (cx0 + cw, cy0 + chh), (cx0, cy0 + chh)], (0.10, 0.10, 0.14), shadow=False,
        lw=2.4)
    _txt_c(c, cx0 + cw * 0.5, cy0 + chh * 0.78, clock, chh * 0.72, (1.0, 0.30, 0.30), font="Inter")
    cut(k, [(cx0 + cw * 0.3, cy0 + chh + 4), (cx0 + cw * 0.7, cy0 + chh + 4), (cx0 + cw * 0.7, cy0 + chh + 18),
            (cx0 + cw * 0.3, cy0 + chh + 18)], RUBY["red"], shadow=False, lw=1.6)
    _txt_c(c, cx0 + cw * 0.5, cy0 + chh + 15, "LIVE", 11, (1, 1, 1), font="Inter")
    # the wall under the window, the floor
    c.set_source_rgb(*RUBY["cream_sh"]); c.rectangle(0, wy1 + 4, w, h * 0.66 - wy1); c.fill()
    c.set_source_rgb(*RUBY["gold"]); c.rectangle(0, h * 0.66 - 6, w, 6); c.fill()
    fl = cairo.LinearGradient(0, h * 0.66, 0, h)
    fl.add_color_stop_rgb(0, *RUBY["red"]); fl.add_color_stop_rgb(1, *RUBY["red_sh"])
    c.set_source(fl); c.rectangle(0, h * 0.66, w, h * 0.34); c.fill()
    c.set_source_rgba(1, 0.85, 0.70, 0.22)                 # the window's shine on the floor
    c.move_to(w * 0.25, h * 0.66); c.line_to(w * 0.75, h * 0.66); c.line_to(w * 0.90, h); c.line_to(w * 0.10, h)
    c.close_path(); c.fill()
    # two elegant chairs: cream with gold legs, turned in; the round gold coffee table with her mugs
    for chx, flip in ((w * 0.17, 1), (w * 0.83, -1)):
        seat_y = h * 0.74
        for lx in (-26, 24):
            c.set_source_rgb(*INK); c.set_line_width(4.6); c.move_to(chx + lx, seat_y + 10)
            c.line_to(chx + lx * 1.15, seat_y + 44); c.stroke()
            c.set_source_rgb(*RUBY["gold"]); c.set_line_width(2.4); c.move_to(chx + lx, seat_y + 10)
            c.line_to(chx + lx * 1.15, seat_y + 44); c.stroke()
        smooth(k, [(chx - 40 * flip, seat_y - 4), (chx - 44 * flip, seat_y - 60), (chx - 20 * flip, seat_y - 78),
                   (chx + 18 * flip, seat_y - 70), (chx + 22 * flip, seat_y - 10)], RUBY["cream"], lw=2.2)
        smooth(k, [(chx - 40, seat_y - 6), (chx + 40, seat_y - 6), (chx + 42, seat_y + 12), (chx - 42, seat_y + 12)],
               RUBY["cream_sh"], lw=2.2)
    tbx, tby = w * 0.5, h * 0.80
    c.set_source_rgb(*INK); c.set_line_width(5); c.move_to(tbx, tby); c.line_to(tbx, tby + 40); c.stroke()
    c.set_source_rgb(*RUBY["gold"]); c.set_line_width(3); c.move_to(tbx, tby); c.line_to(tbx, tby + 40); c.stroke()
    ellipse(k, tbx, tby + 41, 22, 5, RUBY["gold_sh"], seed, shadow=False, lw=1.6)
    ellipse(k, tbx, tby, 52, 10, RUBY["gold"], seed, shadow=False, lw=2.2)
    ruby_mug(k, tbx - 18, tby - 18, 0.75)
    ruby_mug(k, tbx + 18, tby - 18, 0.75)
    c.restore()


def sheet_ruby(out="../season-2/characters/host_s2_ruby_sheet.png"):
    import hands_v4 as hv
    import canon_enforce as ch
    ch.setup()
    W, H = 1080, 1500
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W * 2, H * 2)
    c = cairo.Context(surf); c.scale(2, 2); k = Ctx(c, 0)
    c.set_source_rgb(0.93, 0.89, 0.82); c.paint()

    def t(x, y, s_, size=12, bold=0):
        c.select_font_face("Inter", 0, bold); c.set_font_size(size); c.set_source_rgb(0.15, 0.15, 0.18)
        c.move_to(x, y); c.show_text(s_)

    def box(x, y, w, h):
        c.set_source_rgb(0.15, 0.15, 0.18); c.set_line_width(1); c.rectangle(x, y, w, h); c.stroke()

    t(30, 40, "RUBY · GOOD MORNING, RUBY! (locked) · the smile and the studio", 20, 1)
    t(30, 62, "\"Your morning. Her version.\" Usually a show greets the viewers; here the whole world greets Ruby."
      " A prestige American morning show, chaos under a perfect smile.", 11)
    hv.enable()
    t(30, 92, "1  THE ON AIR SMILE: before (\"vampire\") and now (American, the teeth show)", 13, 1)
    for i, (fn, lab) in enumerate(((diva_look, "before"), (ruby, "now: ON AIR"), (ruby, "now: base (closed)"))):
        x0 = 30 + i * 240
        c.save(); c.rectangle(x0, 106, 225, 225); c.clip()
        c.set_source_rgb(0.97, 0.95, 0.91); c.paint()
        fn(k, x0 + 100, 106 + 830, 2.6, face_kind="base" if "closed" in lab else "onair")
        c.restore(); box(x0, 106, 225, 225)
        t(x0 + 4, 348, lab, 12, 1)
    c.save(); c.rectangle(750, 106, 300, 225); c.clip()
    c.set_source_rgb(0.97, 0.95, 0.91); c.paint()
    for j, s_ in enumerate((0.33, 0.47)):
        ruby(k, 810 + j * 120, 106 + 215, s_, face_kind="onair")
    c.restore(); box(750, 106, 300, 225)
    t(754, 348, "the smile at phone sizes", 12, 1)
    t(30, 392, "2  THE STUDIO, 9:16 (ivory suit, ON AIR)", 13, 1)
    sx0, sy0, sw, sh_ = 30, 406, 420, 747
    studio_ruby(k, sx0, sy0, sw, sh_)
    c.save(); c.rectangle(sx0, sy0, sw, sh_); c.clip()
    ruby(k, sx0 + sw * 0.5, sy0 + sh_ * 0.99, 1.02, face_kind="onair")
    c.restore(); box(sx0, sy0, sw, sh_)
    t(470, 392, "the empty set", 12, 1)
    studio_ruby(k, 470, 406, 240, 427)
    box(470, 406, 240, 427)
    t(730, 392, "emerald on the set", 12, 1)
    studio_ruby(k, 730, 406, 240, 427, clock="07:00")
    c.save(); c.rectangle(730, 406, 240, 427); c.clip()
    ruby(k, 730 + 120, 406 + 422, 0.58, outfit="emerald", ear="stud", face_kind="onair")
    c.restore(); box(730, 406, 240, 427)
    t(470, 870, "3  THE SYMBOL AND HER MUG", 13, 1)
    c.set_source_rgb(*RUBY["red"]); c.rectangle(470, 884, 240, 150); c.fill()
    sunrise_logo(k, 590, 960, 34)
    _txt_c(c, 590, 1010, "GOOD MORNING, RUBY!", 20, RUBY["cream"], stroke=(INK, 1.0))
    ruby_mug(k, 840, 960, 2.2)
    notes = ["WHAT IS NEW",
             "· The smile: a full upper row of teeth along the lip, the",
             "  corners up, a thin upper lip, a full lower lip.",
             "· The studio: ruby, champagne gold, cream; the city at",
             "  sunrise through the window; two chairs, the gold table,",
             "  her mugs; the news screen with BREAKING NEWS (the crawl:",
             "  RUBY LOOKS AMAZING TODAY); the clock 06:59 and LIVE.",
             "· The sunrise symbol: a half sun with seven rays.",
             "",
             "FOR YOU TO DECIDE",
             "· D5 said the studio is DOWNTIME redressed. This set is a",
             "  real studio. Keep D5 (DOWNTIME dressed as this), or a set",
             "  of its own?",
             "· Chaos per episode: what is breaking behind her (the",
             "  screen, the clock, the crawl are its places)."]
    for i, ln in enumerate(notes):
        t(470, 1090 + i * 18, ln, 11, 1 if ln.isupper() else 0)
    hv.disable()
    surf.write_to_png(out)
    print("wrote", out)



# ---- Ruby v2 (16 Dec, the review of the Ruby sheet, Tomas: "improve") -------------------------------------------------
# The smile is no longer the mouth alone: in ON AIR the lower lids lift and the cheeks rise; the teeth are one clean row.
# Six expressions; the emerald dress shaped; the studio flat (no gradients), the header ~30 % lower, Ruby ~70 % taller in
# the wide, the LIVE plate a switch, and three fixed shots (WIDE / MEDIUM / CLOSE). Hands and the bent knee are not here:
# they are hand and leg jobs with their own rows.
def _smile_star2(k, x, my, w=17.0, big=1.0):
    """The star smile, clean: one upper row with no gaps, no marks at the corners."""
    STAR_CLEAN[0] = True
    try:
        _smile_star(k, x, my, w, big)
    finally:
        STAR_CLEAN[0] = False


def _almond_r(k, x, y, o, look, seed, lid=-3.0, wide=0.0, small=False, lift=0.0):
    """v7's eye; lift > 0 raises the lower lid (a smile that reaches the eyes)."""
    _almond7(k, x, y, o, look, seed, lid=lid, wide=wide, small=small)
    if lift <= 0:
        return
    c = k.c
    top, bot = 10.5 + wide, 7.5 + wide * 0.6
    c.save()
    c.move_to(x - o * 11, y + 1)
    c.curve_to(x - o * 5, y - top, x + o * 7, y - top - 0.5, x + o * 12, y - 1.5)
    c.curve_to(x + o * 7, y + bot, x - o * 5, y + bot, x - o * 11, y + 1)
    c.close_path(); c.clip()
    c.move_to(x - o * 12, y + 2); c.curve_to(x - o * 4, y + bot - lift - 1, x + o * 5, y + bot - lift - 1, x + o * 13, y)
    c.line_to(x + o * 13, y + bot + 4); c.line_to(x - o * 12, y + bot + 4); c.close_path()
    c.set_source_rgb(*SKIN_NOW[0]); c.fill()
    c.restore()
    c.set_source_rgb(*INK); c.set_line_width(1.5); c.set_line_cap(1)
    c.move_to(x - o * 9, y + bot - lift * 0.5); c.curve_to(x - o * 4, y + bot - lift - 1, x + o * 5, y + bot - lift - 1,
                                                          x + o * 10, y + 1)
    c.stroke()


FACES_RUBY = {
    # kind: (lid L, lid R, look, brows (lo, li, ro, ri), mouth, wide, lift)
    "onair":    (-4, -4, None, (-23, -27, -23, -27), "star", 0.0, 3.5),       # 01 the TV smile, the eyes smile too
    "offair":   (-0.5, -0.5, (-0.7, 0.3), (-15, -15, -15, -15), "flat", 0.0, 0.0),   # 02 gone at once, cold
    "empathy":  (-5, -5, (0, 0.2), (-16, -32, -16, -32), "soft", 0.0, 1.5),   # 03 fake empathy
    "rage":     (0.0, 0.0, None, (-31, -10, -31, -10), "star", 0.0, 4.0),     # 04 controlled rage: the smile stays
    "breaking": (-13, -13, None, (-32, -35, -32, -35), "shock", 2.0, 0.0),    # 05 breaking news
    "dead":     (1.5, 1.5, (0, 0), (-14, -14, -14, -14), "line", 0.0, 0.0),  # 06 deadpan, into the lens
    "base":     (-5, -5, None, (-19, -22, -21, -24), "tilt", 0.0, 0.0),
}
RUBY_LABELS = (("onair", "01 ON AIR"), ("offair", "02 OFF AIR"), ("empathy", "03 FAKE EMPATHY"),
               ("rage", "04 CONTROLLED RAGE"), ("breaking", "05 BREAKING NEWS"), ("dead", "06 DEADPAN"))


BLINK = [None]    # opt-in (19 Dec, HERO SAVES TWO v2.2): a lid value for both eyes, e.g. 7 closed, 1 half
TALK = [None]     # opt-in (19 Dec, HERO SAVES TWO): a viseme code draws a speaking mouth in face_ruby; None/"X" = as before
VISEMES = ("X", "M", "A", "E", "O", "U", "F", "C", "L")


def _talk_mouth(k, x, my, v):
    """Ruby's speaking mouths, from her TV smile (BERRY lips, as the star smile; widths near the star's): M closed
    (m/b/p), A wide open, E wide and low, O round, U small round (w/oo), F teeth on the lip (f/v), C a small open (most
    consonants), L open with the tongue up."""
    keep = LIPS_NOW[0]
    LIPS_NOW[0] = BERRY
    try:
        if v == "M":
            _lips7(k, x, my, 17, up=2.5)
        elif v == "A":
            _smile_open(k, x, my + 1, 18, 14)
        elif v == "E":
            _smile_open(k, x, my, 20, 7)
        elif v == "O":
            _smile_open(k, x, my + 1, 11, 12, teeth=False)
        elif v == "U":
            _smile_open(k, x, my + 1, 8, 8, teeth=False)
        elif v == "F":
            _smile_open(k, x, my, 16, 4)
        elif v == "L":
            _smile_open(k, x, my, 16, 10)
            c = k.c; c.set_source_rgb(0.80, 0.36, 0.42); c.arc(x, my + 2, 4.5, 3.14159, 0); c.fill()
        else:
            _smile_open(k, x, my, 17, 6)
    finally:
        LIPS_NOW[0] = keep


def face_ruby(k, x, y, kind="base", look=(0, 0), seed=0):
    ll, lr, extra, br, mouth, wide, lift = FACES_RUBY.get(kind) or FACES_RUBY["base"]
    if BLINK[0] is not None:                            # opt-in: a blink frame (the lid as a number; None draws as before)
        ll = lr = BLINK[0]
    lk = extra if extra is not None else look
    c = k.c
    c.save(); c.translate(x, y); c.scale(HEAD_S, HEAD_S); c.translate(-x, -y)
    for sx, lid in ((-16, ll), (16, lr)):
        _almond_r(k, x + sx, y, -1 if sx < 0 else 1, lk, seed + sx, lid=lid, wide=wide, lift=lift)
    _brows7(k, x, y, *br)
    _nose6(k, x, y)
    my = y + 31
    if TALK[0] and TALK[0] != "X":                      # opt-in: a speaking mouth (default None draws as before)
        _talk_mouth(k, x, my, TALK[0])
        c.restore()
        return
    if mouth == "star":
        _smile_star2(k, x, my)
    elif mouth == "flat":
        _lips7(k, x + 2, my, 13, up=-1)
    elif mouth == "soft":
        _lips7(k, x, my, 15, up=2.5)
    elif mouth == "tilt":
        _lips7(k, x + 1, my, 15, up=1.5, tilt=3.5)
    elif mouth == "line":
        _lips7(k, x, my + 1, 15, up=0)
    elif mouth == "shock":
        LIPS_NOW[0] = BERRY
        _smile_open(k, x, my + 1, 11, 13)
    c.restore()


def _emerald2(k_o, spec, legs):
    """The emerald dress, shaped: a sweetheart neckline, princess seams, a thin gold belt at the waist."""
    base = dress7(k_o, dict(spec, neck="none", chain=False), legs)
    o = k_o
    def draw(k, body_top, seed):
        base(k, body_top, seed)
        bt = body_top
        c = k.c
        col, sh = spec["col"], spec["sh"]
        c.move_to(-25, bt - 7); c.line_to(25, bt - 7); c.line_to(24, bt + 10)
        c.curve_to(22, bt + 30, 6, bt + 32, 0, bt + 22)
        c.curve_to(-6, bt + 32, -22, bt + 30, -24, bt + 10); c.close_path()
        c.set_source_rgb(*o["skin"]); c.fill()
        c.set_source_rgb(*INK); c.set_line_width(2.0)
        c.move_to(-24, bt + 2); c.line_to(-24, bt + 10); c.curve_to(-22, bt + 30, -6, bt + 32, 0, bt + 22)
        c.curve_to(6, bt + 32, 22, bt + 30, 24, bt + 10); c.line_to(24, bt + 2); c.stroke()
        c.set_source_rgb(*_darker(o["skin"], 0.85)); c.set_line_width(1.4)
        for sx in (-1, 1):
            c.move_to(sx * 5, bt + 1); c.curve_to(sx * 12, bt - 1, sx * 16, bt, sx * 19, bt + 2); c.stroke()
        c.set_source_rgb(*sh); c.set_line_width(1.8); c.set_line_cap(1)
        for sx in (-1, 1):                                    # the princess seams: bust, waist in, out to the hem
            c.move_to(sx * 17, bt + 20); c.curve_to(sx * 13, bt + 50, sx * 12, bt + 70, sx * 13, bt + 82)
            c.curve_to(sx * 15, bt + 110, sx * 18, bt + 140, sx * 19, bt + 163); c.stroke()
        cut(k, [(-31, bt + 81), (31, bt + 81), (31.5, bt + 86), (-31.5, bt + 86)], RUBY["gold"], shadow=False, lw=1.4)
        for sx in (-1, 1):                                    # a shadow at the waist's sides (the shape)
            cut(k, [(sx * 38, bt + 58), (sx * 31, bt + 82), (sx * 26, bt + 80), (sx * 33, bt + 56)], sh, shadow=False,
                outline=False)
    return draw


OUTFITS7["emerald2"] = dict(label="emerald, shaped", use="ON AIR, her show", fn=_emerald2, col=(0.08, 0.42, 0.33),
                            sh=(0.04, 0.28, 0.22), neck="none", sleeve="same")


def ruby2(k, x, feet, s=1.0, outfit="suit", ear="drop", face_kind="base", **kw):
    g = globals()
    old = g["face_v7"]
    g["face_v7"] = face_ruby
    try:
        return diva_look(k, x, feet, s, outfit=outfit, ear=ear, face_kind=face_kind, **kw)
    finally:
        g["face_v7"] = old


def studio_ruby2(k, w=540, h=960, seed=0, live=True, clock="06:59", ticker="BREAKING NEWS",
                 crawl="RUBY LOOKS AMAZING TODAY", picture=True, screens=True):
    """The studio in its own 540x960 world, flat colours. Layers that change per gag are arguments: live (the LIVE
    plate on/off), clock, ticker, crawl, picture (the screen's headline picture)."""
    c = k.c
    c.save(); c.rectangle(0, 0, w, h); c.clip()
    c.set_source_rgb(*RUBY["cream"]); c.rectangle(0, 0, w, h); c.fill()
    hh = h * 0.12                                              # the header, ~30 % lower than v1
    wy0, wy1 = hh + 4, h * 0.52
    for i, col in enumerate(((0.98, 0.82, 0.68), (0.99, 0.72, 0.52), (1.0, 0.84, 0.60))):   # the sky in three bands
        c.set_source_rgb(*col); c.rectangle(0, wy0 + (wy1 - wy0) * i / 3, w, (wy1 - wy0) / 3 + 1); c.fill()
    sx_, sy_ = w * 0.70, wy1 - (wy1 - wy0) * 0.28
    c.set_source_rgb(1.0, 0.90, 0.66); c.arc(sx_, sy_, w * 0.16, 0, 2 * math.pi); c.fill()
    c.set_source_rgb(1.0, 0.82, 0.40); c.arc(sx_, sy_, w * 0.09, 0, 2 * math.pi); c.fill()
    import random
    rnd = random.Random(31)
    bx = -4
    while bx < w:
        bw = rnd.uniform(w * 0.05, w * 0.11); bh = rnd.uniform(0.25, 0.70) * (wy1 - wy0)
        c.set_source_rgb(0.84, 0.62, 0.56); c.rectangle(bx, wy1 - bh, bw, bh); c.fill()
        bx += bw + rnd.uniform(0, 3)
    bx = -10
    while bx < w:
        bw = rnd.uniform(w * 0.06, w * 0.13); bh = rnd.uniform(0.12, 0.42) * (wy1 - wy0)
        c.set_source_rgb(0.62, 0.36, 0.38); c.rectangle(bx, wy1 - bh, bw, bh); c.fill()
        c.set_source_rgb(1, 0.90, 0.62)
        for wy_ in range(int(wy1 - bh + 6), int(wy1 - 4), 9):
            for wx_ in range(int(bx + 4), int(bx + bw - 4), 7):
                if rnd.random() < 0.35:
                    c.rectangle(wx_, wy_, 3, 4); c.fill()
        bx += bw + rnd.uniform(1, 5)
    c.set_source_rgb(*RUBY["gold"])
    for i in range(1, 5):
        c.rectangle(w * i / 5 - 2.5, wy0, 5, wy1 - wy0); c.fill()
    c.rectangle(0, wy1 - 4, w, 8); c.fill()
    c.set_source_rgb(*INK); c.set_line_width(2.2); c.move_to(0, wy1 + 4); c.line_to(w, wy1 + 4); c.stroke()
    c.set_source_rgb(*RUBY["red"]); c.rectangle(0, 0, w, hh); c.fill()                  # the header
    c.set_source_rgb(*RUBY["gold"]); c.rectangle(0, hh, w, 4); c.fill()
    c.set_source_rgb(*INK); c.set_line_width(2.0); c.move_to(0, hh + 4); c.line_to(w, hh + 4); c.stroke()
    sunrise_logo(k, w * 0.12, hh * 0.62, w * 0.055)
    _txt_c(c, w * 0.56, hh * 0.56, "GOOD MORNING, RUBY!", w * 0.068, RUBY["cream"], stroke=(INK, 1.2))
    _txt_c(c, w * 0.56, hh * 0.86, "Your morning. Her version.", w * 0.030, RUBY["gold"], font="Inter")
    if screens:                                                    # off when a broadcast layer covers them
        tx0, ty0, tw, th = w * 0.03, h * 0.14, w * 0.36, h * 0.12        # the news screen (a layer)
        cut(k, [(tx0, ty0), (tx0 + tw, ty0), (tx0 + tw, ty0 + th), (tx0, ty0 + th)], (0.10, 0.10, 0.14), shadow=False, lw=2.4)
        c.set_source_rgb(0.20, 0.30, 0.52); c.rectangle(tx0 + 4, ty0 + 4, tw - 8, th * 0.62); c.fill()
        if picture:
            c.set_source_rgb(0.86, 0.88, 0.92)
            c.rectangle(tx0 + tw * 0.40, ty0 + th * 0.28, tw * 0.20, th * 0.38); c.fill()
            c.rectangle(tx0 + tw * 0.70, ty0 + th * 0.12, 2, th * 0.50); c.fill()
            c.set_source_rgb(*RUBY["red"]); c.rectangle(tx0 + tw * 0.70 + 2, ty0 + th * 0.12, tw * 0.12, th * 0.12); c.fill()
        c.set_source_rgb(*RUBY["red"]); c.rectangle(tx0 + 4, ty0 + th * 0.66, tw - 8, th * 0.17); c.fill()
        _txt_c(c, tx0 + tw * 0.5, ty0 + th * 0.79, ticker, th * 0.13, (1, 1, 1), font="Inter")
        c.set_source_rgb(1, 1, 1); c.rectangle(tx0 + 4, ty0 + th * 0.83, tw - 8, th * 0.14); c.fill()
        c.select_font_face("Inter", 0, 1); fs_ = th * 0.10; c.set_font_size(fs_)
        fs_ = min(fs_, fs_ * (tw - 16) / c.text_extents(crawl).width)
        _txt_c(c, tx0 + tw * 0.5, ty0 + th * 0.94, crawl, fs_, (0.12, 0.12, 0.16), font="Inter")
        cx0, cy0, cw, chh = w * 0.66, h * 0.15, w * 0.30, h * 0.065       # the clock (a layer), the LIVE plate (a switch)
        cut(k, [(cx0, cy0), (cx0 + cw, cy0), (cx0 + cw, cy0 + chh), (cx0, cy0 + chh)], (0.10, 0.10, 0.14), shadow=False,
            lw=2.4)
        _txt_c(c, cx0 + cw * 0.5, cy0 + chh * 0.78, clock, chh * 0.72, (1.0, 0.30, 0.30), font="Inter")
        lp = [(cx0 + cw * 0.25, cy0 + chh + 5), (cx0 + cw * 0.75, cy0 + chh + 5), (cx0 + cw * 0.75, cy0 + chh + 25),
              (cx0 + cw * 0.25, cy0 + chh + 25)]
        cut(k, lp, RUBY["red"] if live else (0.30, 0.28, 0.28), shadow=False, lw=1.8)
        _txt_c(c, cx0 + cw * 0.5, cy0 + chh + 21, "LIVE", 15, (1, 1, 1) if live else (0.52, 0.50, 0.50), font="Inter")
    c.set_source_rgb(*RUBY["cream_sh"]); c.rectangle(0, wy1 + 4, w, h * 0.64 - wy1); c.fill()
    c.set_source_rgb(*RUBY["gold"]); c.rectangle(0, h * 0.64 - 6, w, 6); c.fill()
    c.set_source_rgb(*RUBY["red"]); c.rectangle(0, h * 0.64, w, h * 0.36); c.fill()        # the floor, flat
    c.set_source_rgb(*RUBY["red_sh"]); c.rectangle(0, h * 0.90, w, h * 0.10); c.fill()
    for chx, flip in ((w * 0.13, 1), (w * 0.88, -1)):                                     # the chairs
        seat_y = h * 0.73
        for lx in (-26, 24):
            c.set_source_rgb(*INK); c.set_line_width(4.6); c.move_to(chx + lx, seat_y + 10)
            c.line_to(chx + lx * 1.15, seat_y + 44); c.stroke()
            c.set_source_rgb(*RUBY["gold"]); c.set_line_width(2.4); c.move_to(chx + lx, seat_y + 10)
            c.line_to(chx + lx * 1.15, seat_y + 44); c.stroke()
        smooth(k, [(chx - 40 * flip, seat_y - 4), (chx - 44 * flip, seat_y - 60), (chx - 20 * flip, seat_y - 78),
                   (chx + 18 * flip, seat_y - 70), (chx + 22 * flip, seat_y - 10)], RUBY["cream"], lw=2.2)
        smooth(k, [(chx - 40, seat_y - 6), (chx + 40, seat_y - 6), (chx + 42, seat_y + 12), (chx - 42, seat_y + 12)],
               RUBY["cream_sh"], lw=2.2)
    tbx, tby = w * 0.70, h * 0.79                                                         # the table, her mugs
    c.set_source_rgb(*INK); c.set_line_width(5); c.move_to(tbx, tby); c.line_to(tbx, tby + 40); c.stroke()
    c.set_source_rgb(*RUBY["gold"]); c.set_line_width(3); c.move_to(tbx, tby); c.line_to(tbx, tby + 40); c.stroke()
    ellipse(k, tbx, tby + 41, 22, 5, RUBY["gold_sh"], seed, shadow=False, lw=1.6)
    ellipse(k, tbx, tby, 50, 10, RUBY["gold"], seed, shadow=False, lw=2.2)
    ruby_mug(k, tbx - 18, tby - 18, 0.8)
    ruby_mug(k, tbx + 20, tby - 18, 0.8)
    c.restore()


RUBY_X, RUBY_FEET, RUBY_S = 216, 952, 1.75                     # her mark in the studio world
SHOTS = dict(wide=(270, 480, 1.0), medium=(240, 600, 1.6), close=(232, 472, 2.2))


def ruby_shot(k, x0, y0, w, h, shot="wide", face="onair", outfit="suit", ear="drop", **layers):
    """One of the three fixed shots of the studio, drawn into the box (x0, y0, w, h) (9:16)."""
    c = k.c
    fx, fy, z = SHOTS[shot]
    c.save(); c.rectangle(x0, y0, w, h); c.clip()
    c.translate(x0, y0); c.scale(w / 540.0, h / 960.0)
    c.translate(270, 480); c.scale(z, z); c.translate(-fx, -fy)
    studio_ruby2(k, **layers)
    ruby2(k, RUBY_X, RUBY_FEET, RUBY_S, outfit=outfit, ear=ear, face_kind=face)
    c.restore()
    c.set_source_rgb(0.15, 0.15, 0.18); c.set_line_width(1); c.rectangle(x0, y0, w, h); c.stroke()


def sheet_ruby2(out="../season-2/characters/host_s2_ruby_v2_sheet.png"):
    import hands_v4 as hv
    import canon_enforce as ch
    ch.setup()
    W, H = 1080, 1480
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W * 2, H * 2)
    c = cairo.Context(surf); c.scale(2, 2); k = Ctx(c, 0)
    c.set_source_rgb(0.93, 0.89, 0.82); c.paint()

    def t(x, y, s_, size=12, bold=0):
        c.select_font_face("Inter", 0, bold); c.set_font_size(size); c.set_source_rgb(0.15, 0.15, 0.18)
        c.move_to(x, y); c.show_text(s_)

    t(30, 40, "RUBY v2 · GOOD MORNING, RUBY! · the three shots, six faces, the LIVE switch", 20, 1)
    t(30, 62, "After the review: the smile reaches the eyes, one clean row of teeth; the studio flat, the header lower,"
      " Ruby bigger; the shaped emerald dress. Hands and the bent knee: their own rows.", 11)
    hv.enable()
    for i, (shot, lab) in enumerate((("wide", "WIDE"), ("medium", "MEDIUM"), ("close", "CLOSE-UP"))):
        x0 = 30 + i * 345
        ruby_shot(k, x0, 84, 330, 587, shot=shot)
        t(x0 + 4, 692, lab, 13, 1)
    t(30, 736, "THE SIX FACES", 13, 1)
    for i, (fk, lab) in enumerate(RUBY_LABELS):
        x0 = 30 + i * 172
        c.save(); c.rectangle(x0, 748, 160, 160); c.clip()
        c.set_source_rgb(0.97, 0.95, 0.91); c.paint()
        ruby2(k, x0 + 72, 748 + 610, 1.9, face_kind=fk)
        c.restore()
        c.set_source_rgb(0.15, 0.15, 0.18); c.set_line_width(1); c.rectangle(x0, 748, 160, 160); c.stroke()
        t(x0 + 4, 926, lab, 11, 1)
    t(30, 968, "THE GAG: LIVE on / LIVE off (MEDIUM)", 13, 1)
    ruby_shot(k, 30, 980, 260, 462, shot="medium", face="onair", live=True)
    ruby_shot(k, 300, 980, 260, 462, shot="medium", face="offair", live=False)
    t(34, 1462, "LIVE on: 01 ON AIR", 11, 1); t(304, 1462, "LIVE off: 02 OFF AIR", 11, 1)
    t(590, 968, "THE EMERALD, SHAPED", 13, 1)
    c.save(); c.rectangle(590, 980, 200, 462); c.clip()
    c.set_source_rgb(0.97, 0.95, 0.91); c.paint()
    ruby2(k, 690, 1430, 1.05, outfit="emerald2", ear="stud", face_kind="onair")
    c.restore()
    c.set_source_rgb(0.15, 0.15, 0.18); c.set_line_width(1); c.rectangle(590, 980, 200, 462); c.stroke()
    notes = ["CHANGED", "· the smile: the lower lids up (the eyes", "  smile too), one clean row of teeth",
             "· six faces (the review's list)", "· emerald: sweetheart line, princess", "  seams, a thin gold belt",
             "· the studio: flat colours, header", "  -30 %, Ruby ~70 % taller, the table", "  beside her",
             "· layers: LIVE on/off, clock, ticker,", "  crawl, the screen's picture", "",
             "NOT HERE", "· a hand at the waist (a hand row)", "· the bent knee (a legs row)",
             "· new props: teleprompter, camera,", "  clip mic, the guest's Ruby mug", "",
             "OPEN", "· D5: DOWNTIME or her own studio", "  (decide at E04/E08)"]
    for i, ln in enumerate(notes):
        t(808, 990 + i * 18, ln, 11, 1 if ln.isupper() else 0)
    hv.disable()
    surf.write_to_png(out)
    print("wrote", out)



# ---- Ruby work frames for Gemini (16 Dec, Tomas: "Paruošk darbinių kadrų lentelę, 4") -----------------------------------
# P2, P3, P4, P8 of season-2/characters/ruby-poses-v1.md: the four poses on rows that exist. Her arms by the rig's own IK
# (cand_bc.ik, as sofia_da.with_board), the prop placed at the hand; Gemini repaints the hands (and the ruby nails) with
# the prop, the cut-out goes back at the rig's hand anchor. MEDIUM shot, 1080x1920 each.
def _bt():
    return -300 * sf.H + 78


WORK_POSES = {
    # name: (her right hand = screen left target, her left hand = screen right target) in rig units; None = hanging
    "P2": ((-12, 22), None),
    "P3": ((-64, 24), None),
    "P4": ((-16, 48), (46, 98)),
    "P8": (None, (22, 58)),
}
HANG = ((-8, 0), (8, 0))


def ruby_pose(k, x, feet, s, pname, outfit="suit", ear="drop", face_kind="onair"):
    """Ruby in a work pose: the arms by IK to WORK_POSES, then the prop at the hand. Returns the hand points."""
    from cand_bc import ik
    bt = _bt()
    tl, tr = WORK_POSES[pname]
    a = []
    for side, tgt, hang in ((-1, tl, HANG[0]), (1, tr, HANG[1])):
        a += list(ik(side * 39, bt + 14, tgt[0], tgt[1] + bt, 48, 48, side) if tgt else hang)
    for m in (sbc, ss):
        m.POSES["_ruby"] = tuple(a)
    try:
        out = ruby2(k, x, feet, s, outfit=outfit, ear=ear, face_kind=face_kind, pose="_ruby")
    finally:
        for m in (sbc, ss):
            m.POSES.pop("_ruby", None)
    fy = feet - LEG_V6 * s
    c = k.c
    def at(tgt):
        return x + tgt[0] * s, fy + (bt + tgt[1]) * s
    if pname == "P2":
        hx, hy = at(tl); microphone(k, hx + 2 * s, hy - 32 * s, 0.55 * s, ang=0, flag=RUBY["red"])
    elif pname == "P3":
        hx, hy = at(tl); microphone(k, hx - 10 * s, hy - 28 * s, 0.55 * s, ang=-20, flag=RUBY["red"])
    elif pname == "P4":
        hx, hy = at(tl); microphone(k, hx + 2 * s, hy - 30 * s, 0.55 * s, ang=0, flag=RUBY["red"])
        hx, hy = at(tr); cue_cards(k, hx + 8 * s, hy - 4 * s, 0.62 * s)
    elif pname == "P8":
        hx, hy = at(tr); wine_glass(k, hx, hy - 2 * s, 0.62 * s)
    return out


def terrace_plain(k, w=540, h=960):
    """A plain dusk terrace for P8's work frame (the real terrace set is on uptimez-the-big-bang-v4, not here)."""
    c = k.c
    for i, col in enumerate(((0.20, 0.22, 0.42), (0.42, 0.30, 0.48), (0.86, 0.52, 0.42))):
        c.set_source_rgb(*col); c.rectangle(0, h * 0.18 * i, w, h * 0.18 + 1); c.fill()
    c.set_source_rgb(0.30, 0.20, 0.26); c.rectangle(0, h * 0.54, w, h * 0.46); c.fill()
    c.set_source_rgb(*INK); c.set_line_width(5)
    c.move_to(0, h * 0.50); c.line_to(w, h * 0.50); c.stroke()
    for i in range(0, w + 1, 54):
        c.move_to(i, h * 0.50); c.line_to(i, h * 0.62); c.stroke()


def work_frame(pname, out, outfit="suit", face="onair"):
    import canon_enforce as ch
    ch.setup()
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, 1080, 1920)
    c = cairo.Context(surf); k = Ctx(c, 0)
    c.scale(2, 2)
    fx, fy, z = SHOTS["medium"]
    c.translate(270, 480); c.scale(z, z); c.translate(-fx, -fy)
    if pname == "P8":
        terrace_plain(k)
    else:
        studio_ruby2(k)
    ruby_pose(k, RUBY_X, RUBY_FEET, RUBY_S, pname, outfit=outfit, face_kind=face)
    surf.write_to_png(out)
    return out


WORK_SPECS = (("P2", "the mic at her chin", "suit", "onair"),
              ("P3", "the mic held out to a guest", "suit", "onair"),
              ("P4", "cue cards at the hip, the mic", "suit", "onair"),
              ("P8", "wine glass by the stem (E3)", "champagne", "onair"))


def work_board(out_dir="../season-2/characters/ruby_work"):
    import os
    os.makedirs(out_dir, exist_ok=True)
    paths = [work_frame(p, f"{out_dir}/ruby_work_{p}.png", outfit=o, face=f) for p, _, o, f in WORK_SPECS]
    W, H = 1180, 700
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W * 2, H * 2)
    c = cairo.Context(surf); c.scale(2, 2)
    c.set_source_rgb(0.93, 0.89, 0.82); c.paint()
    def t(x, y, s_, size=12, bold=0):
        c.select_font_face("Inter", 0, bold); c.set_font_size(size); c.set_source_rgb(0.15, 0.15, 0.18)
        c.move_to(x, y); c.show_text(s_)
    t(30, 38, "RUBY · work frames for Gemini (hands, props, ruby nails) · 4 poses on existing canon rows", 18, 1)
    for i, ((p, lab, _, _), path) in enumerate(zip(WORK_SPECS, paths)):
        x0 = 30 + i * 285
        img = cairo.ImageSurface.create_from_png(path)
        c.save(); c.translate(x0, 60); c.scale(270 / 1080, 480 / 1920); c.set_source_surface(img, 0, 0); c.paint()
        c.restore()
        c.set_source_rgb(0.15, 0.15, 0.18); c.set_line_width(1); c.rectangle(x0, 60, 270, 480); c.stroke()
        t(x0, 562, p + "  " + lab, 12, 1)
        t(x0, 580, "ruby_work_" + p + ".png (1080x1920)", 10)
    t(30, 620, "Each file goes to Gemini alone with the prompt of ruby-poses-v1.md and its pose line; the rig's hands are"
      " placeholders.", 11)
    t(30, 638, "The cut-out comes back with its prop, at the rig's hand anchor (as the Client's mug, Father's invoice,"
      " Sofia's card).", 11)
    surf.write_to_png(f"{out_dir}/ruby_work_board.png")
    print("wrote", out_dir)



# ---- Ruby gag work frames (16 Dec, Tomas: "paruošk darbinius gag"): the LIVE-gag and studio-gag poses picked from the
# Gemini pose library (season-2/characters/ruby_gemini/), on our rig. Same route as P2-P8: Gemini repaints the hands.
WORK_POSES.update({
    "G1": (None, (30, -20)),        # the coffee sip: the RUBY mug at her lips, her left hand on its handle
    "G2": ((-4, 50), None),         # the watch check: her right wrist across the chest
    "G3": (None, (112, 22)),         # the teleprompter: her left index toward the screen
    "G4": (None, (70, -4)),         # OK at ON AIR: her left hand up beside her face, out from it (row 32's arm)
    "G5": ((-56, -6), (20, -16)),   # off air: the hand mirror up in her right, the lipstick at her lips in her left
    "P7": (None, (14, 44)),         # the palm on her own chest (row palm, bt+44)
})


def watch(k, x, y, s=1.0):
    c = k.c
    c.save(); c.translate(x, y); c.scale(s, s)
    cut(k, [(-3, -9), (3, -9), (3, 9), (-3, 9)], RUBY["gold_sh"], shadow=False, lw=1.2)
    ellipse(k, 0, 0, 6, 6, RUBY["gold"], 0, shadow=False, lw=1.4)
    ellipse(k, 0, 0, 4, 4, (1, 0.98, 0.94), 0, shadow=False, lw=0.8)
    c.set_source_rgb(*INK); c.set_line_width(0.8); c.move_to(0, 0); c.line_to(0, -3); c.move_to(0, 0); c.line_to(2, 1)
    c.stroke()
    c.restore()


def teleprompter(k, x, y, s=1.0):
    """A studio prompter on a stand: a dark hood, a screen with grey lines (no words), the stand to the floor."""
    c = k.c
    c.save(); c.translate(x, y); c.scale(s, s)
    c.set_source_rgb(*INK); c.set_line_width(5); c.move_to(40, 34); c.line_to(40, 260); c.stroke()
    cut(k, [(-4, -40), (92, -46), (92, 36), (-4, 30)], (0.14, 0.14, 0.17), shadow=False, lw=2.2)
    cut(k, [(4, -32), (84, -36), (84, 26), (4, 22)], (0.22, 0.26, 0.34), shadow=False, lw=1.4)
    c.set_source_rgb(0.80, 0.84, 0.90); c.set_line_width(3)
    for i, ln in enumerate((60, 48, 64, 40)):
        c.move_to(12, -22 + i * 12); c.line_to(12 + ln, -22 + i * 12); c.stroke()
    c.restore()


def on_air_sign(k, x, y, s=1.0):
    c = k.c
    c.save(); c.translate(x, y); c.scale(s, s)
    cut(k, [(-34, -14), (34, -14), (34, 14), (-34, 14)], (0.78, 0.10, 0.12), shadow=False, lw=2)
    _txt_c(c, 0, 7, "ON AIR", 17, (1, 0.92, 0.88), font="Inter")
    c.restore()


def hand_mirror(k, x, y, s=1.0):
    """A gold hand mirror, the handle down to (x, y)."""
    c = k.c
    c.save(); c.translate(x, y); c.scale(s, s)
    cut(k, [(-3.5, 0), (3.5, 0), (4, -30), (-4, -30)], RUBY["gold"], shadow=False, lw=1.6)
    ellipse(k, 0, -50, 17, 22, RUBY["gold"], 0, shadow=False, lw=1.8)
    ellipse(k, 0, -50, 12, 16, (0.86, 0.92, 0.96), 0, shadow=False, lw=1.2)
    c.restore()


def lipstick(k, x, y, s=1.0, ang=-30):
    c = k.c
    c.save(); c.translate(x, y); c.rotate(math.radians(ang)); c.scale(s, s)
    cut(k, [(-4, 0), (4, 0), (4, 16), (-4, 16)], RUBY["gold"], shadow=False, lw=1.3)
    cut(k, [(-3.4, -10), (3.4, -12), (3.4, 0), (-3.4, 0)], RUBY["red"], shadow=False, lw=1.2)
    c.restore()


_ruby_pose_v1 = ruby_pose


def ruby_pose(k, x, feet, s, pname, outfit="suit", ear="drop", face_kind="onair"):
    """v1's poses as before; the gags add their props."""
    if not pname.startswith("G") and pname != "P7":
        return _ruby_pose_v1(k, x, feet, s, pname, outfit=outfit, ear=ear, face_kind=face_kind)
    bt = _bt()
    tl, tr = WORK_POSES[pname]
    fy = feet - LEG_V6 * s
    def at(tgt):
        return x + tgt[0] * s, fy + (bt + tgt[1]) * s
    if pname == "G3":                                  # the prompter behind her hand
        hx, hy = at(tr); teleprompter(k, hx + 6 * s, hy - 10 * s, 0.42 * s)
    if pname == "G4":
        hx, hy = at(tr); on_air_sign(k, hx + 20 * s, hy - 62 * s, 0.9 * s)
    out = _ruby_pose_v1.__wrapped__(k, x, feet, s, pname, outfit, ear, face_kind) if hasattr(_ruby_pose_v1, "__wrapped__") \
        else _pose_only(k, x, feet, s, pname, outfit, ear, face_kind)
    if pname == "G1":
        hx, hy = at(tr); ruby_mug(k, hx - 20 * s, hy + 2 * s, 0.9 * s)
    elif pname == "G2":
        hx, hy = at(tl); watch(k, hx - 8 * s, hy - 3 * s, 0.9 * s)
    elif pname == "G5":
        hx, hy = at(tl); hand_mirror(k, hx, hy - 4 * s, 0.85 * s)
        hx, hy = at(tr); lipstick(k, hx - 8 * s, hy - 6 * s, 0.9 * s, ang=-55)
    return out


def _pose_only(k, x, feet, s, pname, outfit, ear, face_kind):
    from cand_bc import ik
    bt = _bt()
    tl, tr = WORK_POSES[pname]
    a = []
    for side, tgt, hang in ((-1, tl, HANG[0]), (1, tr, HANG[1])):
        a += list(ik(side * 39, bt + 14, tgt[0], tgt[1] + bt, 48, 48, side) if tgt else hang)
    for m in (sbc, ss):
        m.POSES["_ruby"] = tuple(a)
    try:
        return ruby2(k, x, feet, s, outfit=outfit, ear=ear, face_kind=face_kind, pose="_ruby")
    finally:
        for m in (sbc, ss):
            m.POSES.pop("_ruby", None)


GAG_SHOT = {"G3": (290, 606, 1.36), "G4": (255, 602, 1.4)}   # a looser medium where the prop sits wide


GAG_SPECS = (("G1", "the coffee sip, the RUBY mug", "suit", "base", True),
             ("G2", "the watch check (running late)", "suit", "offair", True),
             ("G3", "a finger to the teleprompter", "suit", "onair", True),
             ("G4", "OK at ON AIR", "suit", "onair", True),
             ("G5", "off air: mirror and lipstick", "suit", "offair", False),
             ("P7", "the palm on her chest (\"me?\")", "suit", "onair", True))


def gag_board(out_dir="../season-2/characters/ruby_work"):
    import os
    import canon_enforce as ch
    os.makedirs(out_dir, exist_ok=True)
    paths = []
    for p, _, o, f, live in GAG_SPECS:
        ch.setup()
        surf = cairo.ImageSurface(cairo.FORMAT_RGB24, 1080, 1920)
        c = cairo.Context(surf); k = Ctx(c, 0)
        c.scale(2, 2)
        fx, fy, z = GAG_SHOT.get(p, SHOTS["medium"])
        c.translate(270, 480); c.scale(z, z); c.translate(-fx, -fy)
        studio_ruby2(k, live=live)
        ruby_pose(k, RUBY_X, RUBY_FEET, RUBY_S, p, outfit=o, face_kind=f)
        path = f"{out_dir}/ruby_work_{p}.png"
        surf.write_to_png(path); paths.append(path)
    W, H = 1180, 1300
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W * 2, H * 2)
    c = cairo.Context(surf); c.scale(2, 2)
    c.set_source_rgb(0.93, 0.89, 0.82); c.paint()
    def t(x, y, s_, size=12, bold=0):
        c.select_font_face("Inter", 0, bold); c.set_font_size(size); c.set_source_rgb(0.15, 0.15, 0.18)
        c.move_to(x, y); c.show_text(s_)
    t(30, 38, "RUBY · gag work frames for Gemini (hands, props, ruby nails)", 18, 1)
    for i, ((p, lab, _, _, _), path) in enumerate(zip(GAG_SPECS, paths)):
        x0 = 30 + (i % 4) * 285; y0 = 60 + (i // 4) * 620
        img = cairo.ImageSurface.create_from_png(path)
        c.save(); c.translate(x0, y0); c.scale(270 / 1080, 480 / 1920); c.set_source_surface(img, 0, 0); c.paint()
        c.restore()
        c.set_source_rgb(0.15, 0.15, 0.18); c.set_line_width(1); c.rectangle(x0, y0, 270, 480); c.stroke()
        t(x0, y0 + 502, p + "  " + lab, 12, 1)
        t(x0, y0 + 520, "ruby_work_" + p + ".png", 10)
    surf.write_to_png(f"{out_dir}/ruby_work_gags_board.png")
    print("wrote gags")



# ---- Ruby's season-2 hand poses (16 Dec, Tomas: "paliekam laikrodį ... ruošiam visas rankų pozas, kurių reikės 2
# sezonui"). Picked from his two Gemini pose sheets (ruby_gemini/ruby_gemini_poses_A24.png, _B30.png). Each pose is a
# work frame of OUR Ruby (rig, face, outfit, set) with the arms by IK, the props at the hands, and her gold watch on her
# right wrist always (Tomas: the watch stays). Gemini repaints the hands only; we put our face back where it kept it.
def sheet_paper(k, x, y, s=1.0, w=44, h=58, ang=0.0):
    c = k.c
    c.save(); c.translate(x, y); c.rotate(math.radians(ang)); c.scale(s, s)
    cut(k, [(-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2)], (0.99, 0.99, 0.97), shadow=False, lw=1.8)
    c.set_source_rgb(0.60, 0.60, 0.64); c.set_line_width(1.6)
    c.move_to(-w / 2 + 6, -h / 2 + 8); c.line_to(w / 2 - 6, -h / 2 + 8); c.stroke()
    c.set_source_rgb(*RUBY["red"]); c.set_line_width(3.0)
    c.move_to(-w / 2 + 6, -h / 2 + 16); c.line_to(w / 2 - 10, -h / 2 + 16); c.stroke()
    c.set_source_rgb(0.70, 0.70, 0.74); c.set_line_width(1.4)
    for i in range(5):
        c.move_to(-w / 2 + 6, -h / 2 + 26 + i * 6); c.line_to(w / 2 - 6 - (i % 2) * 8, -h / 2 + 26 + i * 6); c.stroke()
    c.restore()


def _phone_at(k, x, y, s):
    import of_cast
    of_cast.phone(k, x, y, s * 0.42, screen=None, ang=-15, face_out=False)


# id: label, L / R targets (L = screen-left = her right hand; rig units from body_top; None hangs), face, outfit, set,
#     live, props [(hand, prop)], first use, hand job row, status, the Gemini source, the pose line
R_POSES = [
    ("R01", "mic at her chin", (-12, 22), None, "onair", "suit", "studio", True, [("L", "mic")], "all", "wrap_palm",
     "painted", "B P2a", "her right hand holds the microphone upright at her chin, fingers round the handle, the elbow down; the left hand hangs relaxed"),
    ("R02", "mic held out to a guest", (-12, 30), (96, 30), "onair", "suit", "studio", True, [("R", "mic_out")], "E1, E2",
     "wrap_palm", "painted", "B P3", "her left arm reaches out to the side at chest height holding the microphone toward the guest, fingers round the handle; the right hand at her waist"),
    ("R03", "mic, cue cards at the hip", (-12, 22), (46, 92), "onair", "suit", "studio", True, [("L", "mic"), ("R", "cards")],
     "studio", "wrap_palm + sheet_hold", "painted", "B P4", "her right hand holds the microphone at her chin; her left hand on her hip holds three white cue cards by their edge, the elbow out"),
    ("R04", "mic, presenting with an open palm", (-12, 22), (100, 36), "onair", "suit", "studio", True, [("L", "mic")],
     "E1, E2, recaps", "wrap_palm + palm", "frame", "A P6 / B P10", "her right hand holds the microphone at her chin; her left arm out to the side, the palm open and up, presenting the guest"),
    ("R05", "mic, one finger up (breaking)", (-12, 22), (52, -4), "breaking", "suit", "studio", True, [("L", "mic")],
     "recaps, finale", "wrap_palm + point", "frame", "A P8 / B P11", "her right hand holds the microphone at her chin; her left hand up beside her shoulder, the index finger straight up, the other fingers curled"),
    ("R06", "mic, OK sign", (-12, 22), (64, -6), "onair", "suit", "studio", True, [("L", "mic")], "LIVE gag",
     "wrap_palm + OK (new row)", "frame", "A P12 / B P12", "her right hand holds the microphone at her chin; her left hand up beside her face and out from it, an OK sign: thumb and index tip in a ring, three fingers up"),
    ("R07", "mic, thumbs up", (-12, 22), (58, 8), "onair", "suit", "studio", True, [("L", "mic")], "E2 (Don)",
     "wrap_palm + thumb", "frame", "A P11 / B P13", "her right hand holds the microphone at her chin; her left hand at shoulder height, a thumbs-up, the fingers curled"),
    ("R08", "mic, hand on the hip", (-12, 22), (46, 86), "base", "suit", "studio", True, [("L", "mic")], "studio",
     "wrap_palm + hip (new row)", "frame", "A P5", "her right hand holds the microphone at her chin; her left hand on her hip, knuckles on the hip, the elbow out"),
    ("R09", "\"Good morning!\" wave", None, (62, -14), "onair", "suit", "studio", True, [], "the opening",
     "palm, row 32's arm (new row: wave)", "frame", "A P10 / B P19", "her left hand up beside her face and out from it, the palm open to the camera, a small wave; the right hand hangs relaxed"),
    ("R10", "shocked palms (the wine)", (-62, -16), (62, -16), "breaking", "stained", "terrace", True, [], "E3",
     "palm x2", "frame", "A P9 / B P9", "both hands raised to shoulder height, palms open toward the camera, fingers spread; she looks down at the red wine stain on her dress"),
    ("R11", "arms crossed (off air)", (30, 60), (-30, 56), "offair", "suit", "studio", False, [], "LIVE gag",
     "arms crossed (new row)", "frame", "A P13 / B P15", "her arms crossed over her waist, each hand on the other arm above the elbow, the fingers on the sleeve"),
    ("R12", "a finger at her chin (Don, the odd insect)", (22, 64), (10, -6), "dead", "suit", "studio", True, [], "E2",
     "point + arm across (new row)", "frame", "A P14 / B P14", "her left index finger at her chin, thinking; her right forearm across her waist under the left elbow"),
    ("R13", "the watch check", (-4, 50), None, "offair", "suit", "studio", True, [], "LIVE gag",
     "quiet (wrist turned)", "frame", "A P15 / B P20", "her right forearm across her chest, the wrist turned up, she looks at the gold watch on it; the left hand hangs relaxed"),
    ("R14", "the coffee sip", None, (30, -20), "base", "suit", "studio", True, [("R", "mug")], "the morning show",
     "handle_grip", "frame", "A P16", "her left hand holds the red RUBY mug by its handle at her lips, she sips; the right hand hangs relaxed"),
    ("R15", "wine glass, a hand on the table", (-14, 30), (60, 120), "onair", "champagne", "terrace", True,
     [("L", "wine")], "E3", "grab (stem) + palm", "painted (studio)", "A P17 / B P8", "her right hand holds a red-wine glass by the stem in front of her chest; her left hand rests flat on the table beside her"),
    ("R16", "lipstick and the mirror (off air)", (-56, -6), (20, -16), "offair", "suit", "studio", False,
     [("L", "mirror"), ("R", "lipstick")], "LIVE gag", "clutch + pinch (new row)", "frame", "A P18", "her right hand holds a gold hand mirror up by its handle at face height; her left hand holds a ruby lipstick by its gold case at her lips"),
    ("R17", "a call, the hand on the hip", (-46, -34), (46, 86), "base", "suit", "studio", False, [("L", "phone")],
     "Father, the producer", "phone_grip at the ear + hip", "frame", "A P21", "her right hand holds a dark phone at her ear, the elbow out; her left hand on her hip, the elbow out"),
    ("R18", "heart hands", (-8, 40), (8, 40), "onair", "suit", "studio", True, [], "E1 end, the Client",
     "heart (new row)", "frame", "A P24 / B P29", "both hands at her chest make a heart: the fingertips touching at the top, the thumbs touching at the bottom"),
    ("R19", "shh", None, (6, -20), "base", "suit", "studio", False, [], "the romance, off air",
     "point at her own lips (new row)", "frame", "B P28", "her left index finger upright against her lips, shh; the right hand hangs relaxed"),
    ("R20", "\"no comment\": stop palm", (-12, 30), (58, -10), "rage", "suit", "studio", True, [("L", "mic")],
     "finale, Sofia", "wrap_palm + palm", "frame", "B P27", "her right hand holds the microphone at her chest; her left hand up toward the camera, the palm flat and open, stop"),
    ("R21", "blowing a kiss", None, (30, -14), "onair", "suit", "studio", True, [], "sign-off, the Client",
     "palm at the lips (new row)", "frame", "B P18", "her left hand just off her lips, the palm up and open toward the camera, blowing a kiss; the right hand hangs relaxed"),
    ("R22", "reading the sheet (breaking)", (-24, 54), (24, 54), "breaking", "suit", "studio", True, [("B", "sheet")],
     "finale: the arrest", "board_two", "frame", "A P7 / B P16", "both hands hold a printed sheet in front of her chest by its upper corners, the thumbs on the front"),
    ("R23", "a laugh behind her hand, the mic", (-12, 40), (8, -16), "onair", "suit", "studio", True, [("L", "mic_low")],
     "E2 (Don's jokes)", "wrap_palm + palm over the mouth", "frame", "B P17", "her right hand holds the microphone at her chest; her left hand covers her mouth, laughing, the fingers together"),
    ("R24", "the palm on her chest (\"me?\")", None, (14, 44), "onair", "suit", "studio", True, [], "Father's money",
     "palm (row, bt+44)", "frame", "G P7", "her left palm flat on her own chest, the fingers together, flattered; the right hand hangs relaxed"),
    ("R25", "both hands over the mouth (delight)", (-8, -18), (8, -18), "breaking", "suit", "studio", True, [],
     "Father's money", "palm x2 over the mouth (new row)", "frame", "B P24", "both hands over her mouth, the fingers together, delighted; the eyes wide"),
]


def _forearm_angle(tgt, side):
    from cand_bc import ik
    bt = _bt()
    if tgt is None:
        return HANG[0 if side < 0 else 1][0]
    a1, a2 = ik(side * 39, bt + 14, tgt[0], tgt[1] + bt, 48, 48, side)
    return a1 + a2


def draw_r_pose(k, x, feet, s, spec):
    rid, lab, tl, tr, face, outfit, sett, live, props, *_ = spec
    from cand_bc import ik
    bt = _bt()
    a = []
    for side, tgt, hang in ((-1, tl, HANG[0]), (1, tr, HANG[1])):
        a += list(ik(side * 39, bt + 14, tgt[0], tgt[1] + bt, 48, 48, side) if tgt else hang)
    for m in (sbc, ss):
        m.POSES["_ruby"] = tuple(a)
    try:
        out = ruby2(k, x, feet, s, outfit=outfit, ear="drop", face_kind=face, pose="_ruby")
    finally:
        for m in (sbc, ss):
            m.POSES.pop("_ruby", None)
    (lx, ly), (rx, ry) = out["hands"]
    t = math.radians(a[0] + a[1])                    # her right forearm: the watch, always (Tomas)
    wx, wy = lx - math.sin(t) * 12 * s, ly - math.cos(t) * 12 * s
    k.c.save(); k.c.translate(wx, wy); k.c.rotate(math.radians(90) - t); watch(k, 0, 0, 0.9 * s); k.c.restore()
    for hand, prop in props:
        hx, hy = (lx, ly) if hand == "L" else (rx, ry)
        if prop == "mic":
            microphone(k, hx + 2 * s, hy - 32 * s, 0.55 * s, ang=0, flag=RUBY["red"])
        elif prop == "mic_low":
            microphone(k, hx + 2 * s, hy - 30 * s, 0.55 * s, ang=10, flag=RUBY["red"])
        elif prop == "mic_out":
            microphone(k, hx + 12 * s, hy - 26 * s, 0.55 * s, ang=25, flag=RUBY["red"])
        elif prop == "cards":
            cue_cards(k, hx + 8 * s, hy - 4 * s, 0.62 * s)
        elif prop == "mug":
            ruby_mug(k, hx - 20 * s, hy + 2 * s, 0.9 * s)
        elif prop == "wine":
            wine_glass(k, hx, hy - 2 * s, 0.62 * s)
        elif prop == "mirror":
            hand_mirror(k, hx, hy - 4 * s, 0.85 * s)
        elif prop == "lipstick":
            lipstick(k, hx - 8 * s, hy - 6 * s, 0.9 * s, ang=-55)
        elif prop == "phone":
            _phone_at(k, hx + 2 * s, hy - 10 * s, s)
        elif prop == "sheet":
            sheet_paper(k, (lx + rx) / 2, (ly + ry) / 2 + 22 * s, 1.15 * s)
    return out


def terrace_table(k, w=540, h=960):
    terrace_plain(k, w, h)
    c = k.c
    ty = 952 - 35 + (_bt() + 120) * RUBY_S + 6                # the table top at R15's resting hand
    cut(k, [(300, ty), (540, ty), (540, ty + 14), (300, ty + 14)], (0.96, 0.95, 0.92), shadow=False, lw=2.2)


def r_frame(spec, out):
    import canon_enforce as ch
    ch.setup()
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, 1080, 1920)
    c = cairo.Context(surf); k = Ctx(c, 0)
    c.scale(2, 2)
    fx, fy, z = SHOTS["medium"]
    if spec[0] in ("R02", "R04"):
        fx, fy, z = 290, 606, 1.36                  # a looser medium: the arm out stays in frame
    c.translate(270, 480); c.scale(z, z); c.translate(-fx, -fy)
    if spec[6] == "terrace":
        terrace_plain(k)
    else:
        studio_ruby2(k, live=spec[7])
    draw_r_pose(k, RUBY_X, RUBY_FEET, RUBY_S, spec)
    if spec[0] == "R15":                             # the table under her left hand, in front of her
        rx = RUBY_X + 60 * RUBY_S; ry = RUBY_FEET - LEG_V6 * RUBY_S + (_bt() + 126) * RUBY_S
        cut(k, [(rx - 40, ry), (rx + 120, ry), (rx + 120, ry + 12), (rx - 40, ry + 12)], (0.96, 0.95, 0.92),
            shadow=False, lw=2.2)
        c.set_source_rgb(*INK); c.set_line_width(5); c.move_to(rx + 40, ry + 12); c.line_to(rx + 40, 960); c.stroke()
    surf.write_to_png(out)
    return out


def r_board(out_dir="../season-2/characters/ruby_work_s2"):
    import os
    os.makedirs(out_dir, exist_ok=True)
    paths = [r_frame(sp, f"{out_dir}/ruby_{sp[0]}.png") for sp in R_POSES]
    cols, tw, th = 7, 150, 267
    rows = (len(paths) + cols - 1) // cols
    W, H = 30 + cols * (tw + 10) + 20, 80 + rows * (th + 56)
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W * 2, H * 2)
    c = cairo.Context(surf); c.scale(2, 2)
    c.set_source_rgb(0.93, 0.89, 0.82); c.paint()
    def t(x, y, s_, size=12, bold=0):
        c.select_font_face("Inter", 0, bold); c.set_font_size(size); c.set_source_rgb(0.15, 0.15, 0.18)
        c.move_to(x, y); c.show_text(s_)
    t(30, 36, "RUBY · season 2 hand poses · 25 work frames (our rig, her watch, the right face)", 17, 1)
    t(30, 56, "painted = Gemini already painted it on a frame; frame = ready for Gemini.", 11)
    for i, (sp, path) in enumerate(zip(R_POSES, paths)):
        x0 = 30 + (i % cols) * (tw + 10); y0 = 70 + (i // cols) * (th + 56)
        img = cairo.ImageSurface.create_from_png(path)
        c.save(); c.translate(x0, y0); c.scale(tw / 1080, th / 1920); c.set_source_surface(img, 0, 0); c.paint()
        c.restore()
        c.set_source_rgb(0.15, 0.15, 0.18); c.set_line_width(1); c.rectangle(x0, y0, tw, th); c.stroke()
        t(x0, y0 + th + 14, sp[0] + "  " + sp[12], 10.5, 1)
        lab = sp[1] if len(sp[1]) < 30 else sp[1][:28] + "…"
        t(x0, y0 + th + 28, lab, 9)
        t(x0, y0 + th + 41, sp[9] if len(sp[9]) < 30 else sp[9][:28] + "…", 9)
    surf.write_to_png(f"{out_dir}/ruby_s2_poses_board.png")
    print("wrote", out_dir)


if __name__ == "__main__":
    if sys.argv[1:2] == ["v1"]:
        sheet(*sys.argv[2:])
    elif sys.argv[1:2] == ["v2"]:
        sheet_v2(*sys.argv[2:])
    elif sys.argv[1:2] == ["v3"]:
        sheet_v3(*sys.argv[2:])
    elif sys.argv[1:2] == ["v4"]:
        sheet_v4(*sys.argv[2:])
    elif sys.argv[1:2] == ["v5"]:
        sheet_v5(*sys.argv[2:])
    elif sys.argv[1:2] == ["v6"]:
        sheet_v6(*sys.argv[2:])
    elif sys.argv[1:2] == ["s2poses"]:
        r_board(*sys.argv[2:])
    elif sys.argv[1:2] == ["gags"]:
        gag_board(*sys.argv[2:])
    elif sys.argv[1:2] == ["work"]:
        work_board(*sys.argv[2:])
    elif sys.argv[1:2] == ["ruby2"]:
        sheet_ruby2(*sys.argv[2:])
    elif sys.argv[1:2] == ["ruby"]:
        sheet_ruby(*sys.argv[2:])
    elif sys.argv[1:2] == ["looks"]:
        sheet_v7_looks(*sys.argv[2:])
    elif sys.argv[1:2] == ["people"]:
        people_card(*sys.argv[2:])
    else:
        sheet_v7(*sys.argv[1:])
