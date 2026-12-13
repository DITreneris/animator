"""PAM and the ROBOT, "Office Noir 5: The Red Thread", v1 (29 Nov, Tomas's /grill-me: the cabaret's act).
Not Pam-Cat (Tomas: Pam-Cat is for another film; here she is another character): PAM AS PIERROT, the sad clown who
loves without being loved (as she loves Don). The robot is the FAKIR who throws forks round her outline, and before
every throw its screen asks APPROVE?; Pam nods (canon: the robot needs human approval).
Tomas's picks (29 Nov): Pierrot, no cat's ears, one black tear; the robot in a turban with a silver stone.
Nothing in their rigs changes: pam_bc.pam draws Pam (Pierrot's costume swapped in for one call, as on4_cast.pam_cat
does), waiter_kit.robot draws the robot (its red tie swapped for a black one: the one red is Mom's yarn).
Usage: o = pierrot(k, x, feet, s, pose, face, look)   o = fakir(k, x, feet, s, pose, face, look, side)
       fork(k, x, y, ang, s, stuck=True)   board(k, x, feet, s)        python3 pam_on5.py [out]"""
import contextlib
import math
import sys
import cairo
import kit
import hands_ps as hp
import pam_bc as pb
import pam_mf as pm
import pam_xmas as px
import waiter_kit as wk
import on4_cast as c4
from kit import INK, Ctx, cut, ellipse

WHITE = (0.95, 0.95, 0.93)
WHITE_SHADE = (0.80, 0.80, 0.80)
PALE = (0.96, 0.94, 0.92)                                   # the face paint
SLIPPER = (0.08, 0.08, 0.09)
POM = (0.07, 0.07, 0.08)
TURBAN = (0.86, 0.85, 0.82)
TURBAN_D = (0.62, 0.61, 0.58)
SILVER = (0.84, 0.85, 0.89)
WOOD = (0.46, 0.36, 0.26)
WOOD_D = (0.30, 0.22, 0.15)
STEEL = (0.80, 0.82, 0.86)
BT, HY = pm.BT, pm.HY
V2 = [False]                                               # v2 (review 7.2, Tomas "tobulinam"): see the v2 notes in sheet()
V4 = [False]                                               # v4 (the hall cold tests, Tomas 29 Nov): the turban read as a miner's
                                                           # helmet: a tall white plume, thick wraps, cloth tails; the stone blue like
                                                           # the screen; the screen's face in blue (kept through the grey pass)
V3 = [False]                                               # v3 (second review 7.2, Tomas "tvarkom"): see sheet3()
HANDS5 = [0]                                               # 5.3 hands audit (Tomas 30 Nov "revise Pam and hands canon"): Pierrot
                                                           # records her arms (front_arm redraws one over the ruff, its cuff and
                                                           # hand with it); the fakir keeps its own hands (kit's, not hands_ps)
FEMALE_HAND = 15.0 / 17.0                                   # the class sheet: male 17, female 15
FORK_V2 = [False]                                          # props v2 (30 Nov review): the fork's head curved, a glint (props_on5)
FORK_S = [None]                                            # 5.3 v11 (Tomas: "suderink sakuciu proporcijas"): one fork size
TAIL5 = [False]                                            # the turban's tails short and tucked (see turban3)
ARMS = []                                                  # under HANDS5: (matrix, kit.arm args) per arm, screen-left first
_OWN_HAND = [None]                                         # the robot's hand hook (on5_hands.people() keeps kit's own here)
POSES = {
    "stand": ((-4, 0, 4, 0), ("relax_s", "relax_s")),
    "board": (pm.ik(-1, -92, BT + 2) + pm.ik(1, 92, BT + 2), ("palm", "palm")),     # at the board: arms out, still
    "bow": ((-8, 0) + pm.ik(1, 14, BT + 40), ("relax_s", "palm")),                  # a small bow, a hand to her heart
}


@contextlib.contextmanager
def _swap(*items):
    old = [(o, n, o[n] if isinstance(o, (dict, list)) else getattr(o, n)) for o, n, _ in items]
    for o, n, v in items:
        if isinstance(o, (dict, list)):
            o[n] = v
        else:
            setattr(o, n, v)
    try:
        yield
    finally:
        for o, n, v in old:
            if isinstance(o, (dict, list)):
                o[n] = v
            else:
                setattr(o, n, v)


def _pierrot_front(badge=True):
    """Pierrot's front: three big black pompoms down the middle, no lanyard, no badge."""
    def hook(k, name_, p, bt, seed):
        for i, by in enumerate((44, 82, 120)):
            r_ = 9.5 if V3[0] else 7.5
            ellipse(k, 0, bt + by, r_, r_, POM, seed + 90 + i, shadow=False, lw=1.4)
            k.c.set_source_rgba(1, 1, 1, 0.35); k.c.arc(-2, bt + by - 2.5, 2.2, 0, 2 * math.pi); k.c.fill()
    return hook


def ruff(k, hx, hy, s):
    """The big pleated collar under her chin (v2: 20 % bigger, each pleat shaded: cloth, not a star)."""
    c = k.c
    c.save(); c.translate(hx, hy + 52 * s); c.scale(s * (1.2 if V2[0] else 1.0), s * (1.2 if V2[0] else 1.0))
    n = 14
    c.new_path()
    for i in range(n + 1):
        a = math.pi * (0.05 + 0.90 * i / n)
        r = 58 if i % 2 == 0 else 44
        c.line_to(-math.cos(a) * r, math.sin(a) * r * 0.42)
    c.line_to(44, -4); c.line_to(-44, -4); c.close_path()
    c.set_source_rgb(*WHITE); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(2.2); c.stroke()
    c.set_source_rgb(*WHITE_SHADE); c.set_line_width(1.4)
    for i in range(1, n, 2):
        a = math.pi * (0.05 + 0.90 * i / n)
        c.move_to(-math.cos(a) * 10, 0); c.line_to(-math.cos(a) * 44, math.sin(a) * 44 * 0.42); c.stroke()
    if V2[0]:                                                     # the pleats' shadowed sides
        for i in range(0, n, 2):
            a0, a1 = math.pi * (0.05 + 0.90 * i / n), math.pi * (0.05 + 0.90 * (i + 1) / n)
            c.new_path(); c.move_to(-math.cos(a0) * 12, 2); c.line_to(-math.cos(a0) * 56, math.sin(a0) * 56 * 0.42)
            c.line_to(-math.cos(a1) * 44, math.sin(a1) * 44 * 0.42); c.close_path()
            c.set_source_rgba(*WHITE_SHADE, 0.6); c.fill()
    c.restore()


def tear(k, hx, hy, s, side=1):
    """One black tear under one eye (Tomas: black; red is Mom's yarn)."""
    c = k.c
    x, y = hx + side * 19 * s, hy + 22 * s
    c.new_path(); c.move_to(x, y - 6 * s); c.curve_to(x + 4 * s, y, x + 4 * s, y + 5 * s, x, y + 6 * s)
    c.curve_to(x - 4 * s, y + 5 * s, x - 4 * s, y, x, y - 6 * s); c.close_path()
    c.set_source_rgb(*INK); c.fill()


def skullcap(k, hx, hy, s):
    """Pierrot's small black skullcap on the crown; her own bob shows under it. v2: tipped to one side, wider, a white
    edge between it and her hair (it read as a topknot)."""
    c = k.c
    if V3[0]:                                                     # v3: cut to the head's curve, a small point, piping
        c.save(); c.translate(hx, hy); c.scale(s, s); c.rotate(-0.16)
        c.new_path(); c.arc(0, 0, 53, math.radians(205), math.radians(335))
        c.curve_to(40, -40, 14, -60, 4, -66); c.curve_to(-6, -62, -30, -52, -48, -22); c.close_path()
        c.set_source_rgb(*POM); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(2); c.stroke()
        c.set_source_rgb(*WHITE); c.set_line_width(3); c.new_path(); c.arc(0, 0, 52, math.radians(207), math.radians(333)); c.stroke()
        c.restore()
        return
    if V2[0]:                                                     # sits ON the crown (the hair's top), tipped
        c.save(); c.translate(hx + 6 * s, hy - 40 * s); c.scale(s, s); c.rotate(-0.20)
        c.new_path(); c.arc(0, 0, 34, math.pi, 2 * math.pi); c.close_path()
        c.set_source_rgb(*POM); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(2); c.stroke()
        c.set_source_rgb(*WHITE); c.set_line_width(3); c.move_to(-33, -1.5); c.line_to(33, -1.5); c.stroke()
        c.restore()
        return
    c.save(); c.translate(hx, hy - 46 * s); c.scale(s, s)
    if False:
        pass
    else:
        c.new_path(); c.arc(0, 8, 34, math.pi * 1.08, math.pi * 1.92); c.close_path()
        c.set_source_rgb(*POM); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(2); c.stroke()
    c.restore()


def _wide_legs(k, seed, stance=1.0):
    """v2: Pierrot's wide trousers, flaring to the floor in soft folds; black slippers with a pompom."""
    c = k.c
    H = px.HEM
    for o in (-1, 1):
        cut(k, [(o * 2, H - 6), (o * 34, H - 6), (o * 40, -10), (o * 4, -10)], WHITE, shadow=False, lw=1.8)
        c.set_source_rgb(*WHITE_SHADE); c.set_line_width(1.5)
        for f in (0.35, 0.7):
            c.move_to(o * (2 + 32 * f), H); c.curve_to(o * (6 + 30 * f), H * 0.6, o * (2 + 36 * f), H * 0.3, o * (4 + 36 * f), -12); c.stroke()
        ellipse(k, o * (26 if V3[0] else 22), -6, 21 if V3[0] else 16, 6.5 if V3[0] else 7, SLIPPER, seed + 70 + o, lw=2)
        ellipse(k, o * (42 if V3[0] else 32), -10, 4.5, 4.5, SLIPPER, seed + 72 + o, shadow=False, lw=1.2)


def sad(k, hx, hy, s):
    """v3: sadness, not boredom: the brows' inner ends up; her lips small, dark, the corners down."""
    c = k.c
    c.save(); c.translate(hx, hy); c.scale(s, s)
    c.set_source_rgb(*INK); c.set_line_width(3.2); c.set_line_cap(1)
    for sx in (-1, 1):
        c.move_to(sx * 8, -20); c.curve_to(sx * 14, -26, sx * 22, -25, sx * 30, -19); c.stroke()
    c.new_path(); c.move_to(-9, 31); c.curve_to(-4, 27, 4, 27, 9, 31); c.curve_to(4, 34, -4, 34, -9, 31); c.close_path()
    c.set_source_rgb(0.30, 0.24, 0.27); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(1.4); c.stroke()
    c.set_line_cap(0)
    c.restore()


def cuffs(k, o, s):
    """v3: Pierrot's wide frilled cuffs at the wrists (the sleeves' theatre)."""
    c = k.c
    dirs = list(hp.DIRS) if V4[0] else []
    for i, (hx_, hy_) in enumerate(o["hands"]):
        if V4[0] and i < len(dirs):                                # v4 (the hands audit): the cuff ON THE WRIST, across the
            (dx, dy), _arm = dirs[i]                               # forearm, behind the hand (over it, it read as a held card)
            n = math.hypot(dx, dy) or 1.0
            dx, dy = dx / n, dy / n
            bk = 9 if HANDS5[0] >= 3 else 20                            # HANDS5 (review 30 Nov): on the wrist, not a long wrist above it
            c.save(); c.translate(hx_ - dx * bk * s, hy_ - dy * bk * s); c.rotate(math.atan2(dy, dx) + math.pi / 2); c.scale(s, s)
        else:
            c.save(); c.translate(hx_, hy_ - 10 * s); c.scale(s, s)
        c.new_path()
        r_out, r_in = (11, 8) if HANDS5[0] >= 9 else (15, 10)     # v9: the frill hugs the wrist (a sleeve no wider than
        for i in range(9):                                         # the arm, the canon; the frill only just past it)
            a = 2 * math.pi * i / 8
            r = r_out if i % 2 == 0 else r_in
            c.line_to(math.cos(a) * r, math.sin(a) * r * 0.6)
        c.close_path(); c.set_source_rgb(*WHITE); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(1.6); c.stroke()
        c.restore()


def front_arm(k, i, s):
    """HANDS5: arm i's forearm drawn again on top (the hush: the forearm comes up over the ruff, so the hand does not
    grow out of the collar), then its frilled cuff on the wrist, then the hand. Needs the arms recorded (HANDS5)."""
    m, a, kw = ARMS[i]
    sx, sy, a1, a2, col, skin = a[:6]
    ln, w = kw.get("ln", 48), kw.get("w", 17)
    d = lambda t: (math.sin(math.radians(t)), math.cos(math.radians(t)))
    ex, ey = sx + d(a1)[0] * ln, sy + d(a1)[1] * ln
    hx, hy = ex + d(a1 + a2)[0] * ln, ey + d(a1 + a2)[1] * ln
    c = k.c
    c.save(); c.set_matrix(m)
    ang = math.atan2(hy - ey, hx - ex)
    nx, ny = -math.sin(ang) * w / 2, math.cos(ang) * w / 2
    cut(k, [(ex + nx, ey + ny), (hx + nx, hy + ny), (hx - nx, hy - ny), (ex - nx, ey - ny)], col, shadow=False, lw=2)
    c.new_path(); c.arc(ex, ey, w / 2 - 1.0, 0, 2 * math.pi); c.set_source_rgb(*col); c.fill()
    fx, fy = d(a1 + a2)                                           # the cuff across the wrist, behind the hand
    c.save(); c.translate(hx - fx * (9 if HANDS5[0] >= 3 else 20), hy - fy * (9 if HANDS5[0] >= 3 else 20)); c.rotate(math.atan2(fy, fx) + math.pi / 2)
    c.new_path()
    for j in range(9):
        t = 2 * math.pi * j / 8
        r = 15 if j % 2 == 0 else 10
        c.line_to(math.cos(t) * r, math.sin(t) * r * 0.6)
    c.close_path(); c.set_source_rgb(*WHITE); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(1.6); c.stroke()
    c.restore()
    px_, py_ = c.user_to_device(hx, hy)
    c.restore()
    hp.redraw_at(k, *c.device_to_user(px_, py_))


def wink(k, hx, hy, s, side=1):
    """v4 (5.3): one eye shut behind her glasses (side 1: screen-right), a happy closed arc and a cheek lift."""
    c = k.c
    c.save(); c.translate(hx, hy); c.scale(s, s)
    sx = 17 * side
    c.save(); c.new_path(); c.arc(sx, 4, 13.5, 0, 2 * math.pi); c.clip()
    c.set_source_rgb(*PALE); c.paint()
    c.restore()
    c.set_source_rgb(*INK); c.set_line_width(3); c.set_line_cap(1)
    c.new_path(); c.arc(sx, 9, 8, math.pi * 1.1, math.pi * 1.9); c.stroke()
    c.set_line_cap(0)
    c.restore()


def lids(k, hx, hy, s, amt=0.45):
    """v2: her lids half down (melancholy, not a smile), in the face paint."""
    c = k.c
    c.save(); c.translate(hx, hy); c.scale(s, s)
    for sx in (-17, 17):
        c.save(); c.new_path(); c.arc(sx, 4, 13.5, 0, 2 * math.pi); c.clip()
        ly = 4 - 13.5 + 27 * amt
        c.set_source_rgb(*PALE); c.rectangle(sx - 15, -12, 30, ly + 12); c.fill()
        c.set_source_rgb(*INK); c.set_line_width(2.6); c.move_to(sx - 14, ly + 1); c.line_to(sx + 14, ly - 1); c.stroke()
        c.restore()
    c.restore()


def pierrot(k, x, feet, s=0.54, pose="stand", face="neutral", look=(0, 0), seed=40, tear_=True, lean=0.0, calm=True, mouth=None):
    """Pam as Pierrot: white, loose, a ruff, three black pompoms, white face paint, a black skullcap, one black tear;
    her own glasses and bob (her features stay)."""
    p, gest = POSES.get(pose, (pose, ("relax_s", "relax_s")))
    skin = dict(kit.PEOPLE["PAM"])
    extra = [(px, "_legs", _wide_legs)] if V2[0] else []
    with _swap((kit.PEOPLE["PAM"], "body", WHITE), (kit.PEOPLE["PAM"], "skin", PALE), (pm, "PURPLE", WHITE),
               (pm, "PURPLE_DARK", WHITE_SHADE), (px, "TROUSERS", WHITE), (px, "TROUSERS_DARK", WHITE_SHADE),
               (px, "TRAINER", SLIPPER), (pm, "_costume", _pierrot_front), *extra):
        hp.reset(*gest)
        if HANDS5[0] >= 9:                                         # v9: the canon's female hand size (male 17, female 15)
            hk = kit.HAND[0]
            if hk is not None:
                kit.HAND[0] = lambda k_, hx_, hy_, w_, *a_: hk(k_, hx_, hy_, w_ * FEMALE_HAND, *a_)
        if HANDS5[0]:
            del ARMS[:]
            arm0 = kit.arm

            def rec(k_, *a, **kw):
                ARMS.append((k_.c.get_matrix(), a, kw))
                return arm0(k_, *a, **kw)
            kit.arm = rec
            try:
                o = pb.pam(k, x, feet, s, p, face, look, seed, glasses="low", brooch=False, badge=False, lean=lean, mouth=mouth)
            finally:
                kit.arm = arm0
        else:
            o = pb.pam(k, x, feet, s, p, face, look, seed, glasses="low", brooch=False, badge=False, lean=lean)
        hp.redraw_late(k)
        if HANDS5[0] >= 9 and hk is not None:
            kit.HAND[0] = hk
    hx, hy = o["head"]
    if V2[0] and calm:
        lids(k, hx, hy, s)
    if V3[0] and calm:
        sad(k, hx, hy, s)
        cuffs(k, o, s)
    ruff(k, hx, hy, s)
    skullcap(k, hx, hy, s)
    if tear_:
        tear(k, hx, hy, s, 1)
    return o


def _screen(orig):
    def screen_face(k, face, look=(0, 0), talk=0.0, side=1):
        if face != "approve":
            return orig(k, face, look, talk, side)
        c = k.c
        c.save()                                                # the screen is drawn unmirrored
        c.select_font_face("Inter", 0, 1); c.set_font_size(13); c.set_source_rgb(*wk.GLOW)
        e = c.text_extents("APPROVE?"); c.move_to(-e.x_advance / 2, 6); c.show_text("APPROVE?")
        c.restore()
    return screen_face


def _screen4(orig):
    """v4: APPROVE? with a face: two happy eyes over the word, all in the screen's blue."""
    def screen_face(k, face, look=(0, 0), talk=0.0, side=1):
        if face == "approved":                                  # 5.3 v6 (Tomas 30 Nov): after her catch, wide eyes, the word
            c = k.c                                             # turned APPROVED with a tick (approving what it did not see)
            c.set_source_rgb(*wk.GLOW)
            for ex in (-14, 14):
                c.new_path(); c.arc(ex, -9, 6.5, 0, 2 * math.pi); c.set_line_width(3.2); c.stroke()
                c.new_path(); c.arc(ex, -9, 2.4, 0, 2 * math.pi); c.fill()
            c.select_font_face("Inter", 0, 1); c.set_font_size(11.0)
            e = c.text_extents("APPROVED"); c.move_to(-e.x_advance / 2 - 5, 17); c.show_text("APPROVED")
            x0 = e.x_advance / 2 - 2
            c.set_line_width(2.6); c.set_line_cap(1); c.new_path(); c.move_to(x0, 12); c.line_to(x0 + 3.5, 16); c.line_to(x0 + 10, 7); c.stroke()
            c.set_line_cap(0)
            return
        if face != "approve":
            return orig(k, face, look, talk, side)
        c = k.c
        c.set_source_rgb(*wk.GLOW); c.set_line_width(4.5); c.set_line_cap(1)
        for ex in (-14, 14):
            c.new_path(); c.arc(ex, -8, 7, math.pi * 1.15, math.pi * 1.85); c.stroke()
        c.set_line_cap(0)
        c.select_font_face("Inter", 0, 1); c.set_font_size(13.2)
        e = c.text_extents("APPROVE?"); c.move_to(-e.x_advance / 2, 18); c.show_text("APPROVE?")
    return screen_face


def turban3(k, hx, hy, s):
    """v4: the turban made unmistakable: a fuller wrapped dome with thick diagonal folds, cloth tails falling from the
    knot to the shoulder, a blue stone (the screen's blue) in a dark setting, and a tall curling white plume."""
    c = k.c
    c.save(); c.translate(hx, hy - 34 * s); c.scale(s, s)
    c.new_path(); c.move_to(-52, 10); c.curve_to(-66, -30, -30, -66, 4, -64); c.curve_to(38, -62, 64, -34, 54, 8)
    c.curve_to(24, 20, -24, 20, -52, 10); c.close_path()
    c.set_source_rgb(*TURBAN); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(2.6); c.stroke()
    c.set_source_rgb(*TURBAN_D); c.set_line_width(4.2); c.set_line_cap(1)
    for (a, b) in (((-54, 2), (46, -46)), ((-50, -18), (56, -24)), ((-34, -48), (54, 6)), ((-58, -8), (14, -62))):
        c.move_to(*a); c.curve_to(a[0] + 30, a[1] - 16, b[0] - 30, b[1] + 16, *b); c.stroke()
    c.set_line_cap(0)
    cut(k, [(44, -6), (66, -18), (74, 8), (56, 16)], TURBAN, shadow=False, lw=2.2)          # the knot
    if TAIL5[0]:                                                   # TAIL5 (5.3 cold test 30 Nov: the long tails read as a third
        cut(k, [(56, 10), (72, 28), (66, 44), (56, 40), (58, 26), (50, 16)], TURBAN_D, shadow=False, lw=1.8)   # arm): two short
        cut(k, [(62, 12), (80, 26), (78, 40), (70, 38), (68, 26), (58, 18)], TURBAN, shadow=False, lw=1.8)     # tucked flaps
    else:
        cut(k, [(58, 10), (80, 46), (74, 92), (62, 90), (66, 50), (50, 16)], TURBAN_D, shadow=False, lw=1.8)   # tail 1, to the shoulder
        cut(k, [(64, 12), (92, 40), (90, 76), (80, 74), (80, 44), (58, 18)], TURBAN, shadow=False, lw=1.8)     # tail 2
    c.set_source_rgb(*INK); c.set_line_width(2.4)                                          # the plume's quill
    c.move_to(-2, -38); c.curve_to(-6, -80, 18, -110, 6, -150); c.stroke()
    c.new_path(); c.move_to(-2, -40); c.curve_to(-30, -80, -14, -120, 6, -152); c.curve_to(30, -118, 26, -80, -2, -40)
    c.close_path(); c.set_source_rgb(0.96, 0.96, 0.97); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(1.8); c.stroke()
    c.set_source_rgb(0.72, 0.72, 0.76); c.set_line_width(1.3)                              # its barbs
    for t in (0.2, 0.35, 0.5, 0.65, 0.8):
        yy = -40 - 112 * t; xx = -2 + 8 * math.sin(t * 3)
        c.move_to(xx, yy); c.line_to(xx - 12, yy + 8); c.stroke(); c.move_to(xx, yy); c.line_to(xx + 12, yy + 8); c.stroke()
    ellipse(k, -2, -24, 16, 18, (0.20, 0.20, 0.23), 2, shadow=False, lw=2.0)                # the setting
    ellipse(k, -2, -24, 11, 13, wk.GLOW, 1, shadow=False, lw=2.0)                           # the blue stone
    c.set_source_rgb(*wk.SCREEN); c.new_path(); c.arc(-2, -21, 5, 0, 2 * math.pi); c.fill()
    c.set_source_rgba(1, 1, 1, 0.95); c.new_path(); c.arc(-6, -29, 3, 0, 2 * math.pi); c.fill()
    c.restore()


def turban2(k, hx, hy, s):
    """v2: a wrapped turban: four uneven wraps, a knot at the side with a short tail, a big silver stone, a plume."""
    c = k.c
    c.save(); c.translate(hx, hy - 34 * s); c.scale(s, s)
    c.new_path(); c.move_to(-48, 10); c.curve_to(-58, -26, -26, -58, 4, -56); c.curve_to(34, -54, 58, -30, 50, 8)
    c.curve_to(22, 18, -22, 18, -48, 10); c.close_path()
    c.set_source_rgb(*TURBAN); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(2.4); c.stroke()
    c.set_source_rgb(*TURBAN_D); c.set_line_width(2.4)
    folds = (((-50, 4), (40, -44)), ((-46, -14), (52, -26)), ((-30, -42), (50, 4)), ((-54, -6), (10, -54))) if V3[0] else None
    if folds:                                                      # v3: diagonal wraps crossing over the front
        for (a, b) in folds:
            c.move_to(*a); c.curve_to(a[0] + 30, a[1] - 14, b[0] - 30, b[1] + 14, *b); c.stroke()
    else:
        for (a, b, h) in ((-50, 44, -6), (-44, 50, -22), (-36, 40, -38), (-20, 24, -50)):
            c.move_to(a, h + 6); c.curve_to(a + 30, h - 10, b - 30, h + 14, b, h - 2); c.stroke()
    cut(k, [(40, -4), (60, -14), (66, 8), (52, 14)], TURBAN, shadow=False, lw=2.0)          # the knot
    cut(k, [(56, 10), (70, 30), (60, 36), (50, 14)], TURBAN_D, shadow=False, lw=1.6)        # its tail
    if V3[0]:                                                      # a dark metal setting round the stone
        ellipse(k, -2, -22, 14, 16, (0.22, 0.22, 0.25), 2, shadow=False, lw=2.0)
    ellipse(k, -2, -22, 10, 12, SILVER, 1, shadow=False, lw=2.0)
    c.set_source_rgba(1, 1, 1, 0.95); c.arc(-5, -27, 3, 0, 2 * math.pi); c.fill()
    c.set_source_rgb(*INK); c.set_line_width(1.8)
    c.move_to(-2, -34); c.curve_to(6, -58, 20, -70, 26, -80); c.stroke()
    c.set_source_rgb(0.7, 0.7, 0.72); c.set_line_width(1.2)
    for t in (0.3, 0.5, 0.7, 0.9):
        px_, py_ = -2 + 28 * t, -34 - 46 * t
        c.move_to(px_, py_); c.line_to(px_ + 8, py_ + 2); c.stroke()
    c.restore()


def cape(k, x, feet, s, side=-1):
    """v2: a thin dark cape from the robot's shoulders, behind it (drawn first). v3: a high collar behind its head,
    the hem wider, a light edge all round (it merged with the dark)."""
    c = k.c
    sy = feet - 150 * s
    if V3[0]:
        pts = [(x - 46 * s, sy - 70 * s), (x - 30 * s, sy - 10 * s), (x - 52 * s, sy - 6 * s), (x - 96 * s, feet - 30 * s),
               (x + 96 * s, feet - 30 * s), (x + 52 * s, sy - 6 * s), (x + 30 * s, sy - 10 * s), (x + 46 * s, sy - 70 * s)]
        cut(k, pts, (0.14, 0.14, 0.16), shadow=False, lw=2)
        c.set_source_rgb(0.62, 0.62, 0.66); c.set_line_width(2.2)
        c.new_path(); c.move_to(*pts[0])
        for p_ in pts[1:]:
            c.line_to(*p_)
        c.close_path(); c.stroke()
        return
    cut(k, [(x - 52 * s, sy - 6 * s), (x + 52 * s, sy - 6 * s), (x + 74 * s, feet - 40 * s), (x - 74 * s, feet - 40 * s)],
        (0.14, 0.14, 0.16), shadow=False, lw=2)
    c.set_source_rgb(0.42, 0.42, 0.46); c.set_line_width(1.6)
    c.move_to(x + side * 70 * s, feet - 44 * s); c.line_to(x + side * 50 * s, sy - 2 * s); c.stroke()


def turban(k, hx, hy, s):
    """The fakir's turban on the screen head: wraps, a silver stone (gold is kept for the hoops, keys, trumpet)."""
    c = k.c
    c.save(); c.translate(hx, hy - 36 * s); c.scale(s, s)
    c.new_path(); c.move_to(-46, 6); c.curve_to(-52, -30, -20, -48, 0, -48); c.curve_to(20, -48, 52, -30, 46, 6)
    c.curve_to(20, 14, -20, 14, -46, 6); c.close_path()
    c.set_source_rgb(*TURBAN); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(2.2); c.stroke()
    c.set_source_rgb(*TURBAN_D); c.set_line_width(2)
    for (a, b) in ((-40, 34), (-30, 42), (-44, 18)):
        c.move_to(a, -12 - (a + 40) * 0.2); c.curve_to(a + 20, -30, b - 20, -14, b, -2); c.stroke()
    ellipse(k, 0, -14, 7, 8.5, SILVER, 1, shadow=False, lw=1.6)
    c.set_source_rgba(1, 1, 1, 0.9); c.arc(-2, -17, 2, 0, 2 * math.pi); c.fill()
    c.set_source_rgb(*INK); c.set_line_width(1.6)                 # a short plume, grey
    c.move_to(0, -22); c.curve_to(6, -44, 18, -54, 22, -62); c.stroke()
    c.restore()


THROW = (0.04, 0, 0, (-20, 0), (150, 40))                    # the front hand up and back, a fork in it
THROW2 = (-0.06, 0, 0, (-30, 0), (-150, -30))               # v2: the arm cocked back behind its head, the body leaning back


def fakir(k, x, feet, s=0.7, pose="stand", face="eager", look=(0, 0), side=-1, holding=True):
    """The robot as the fakir: the turban, a black bow tie, APPROVE? on its screen (face="approve"); pose THROW."""
    if V2[0] and not V4[0]:                                        # v4 (Tomas): no cape, the turban carries the fakir
        cape(k, x, feet, s, side)
    with _swap((wk, "TIE", (0.12, 0.12, 0.14)), (wk, "screen_face", (_screen4 if V4[0] else _screen)(wk.screen_face))):
        if HANDS5[0]:                                              # the robot keeps its own hands (the canon: claws are its rig's)
            hk = kit.HAND[0]; kit.HAND[0] = _OWN_HAND[0]
            try:
                o = wk.robot(k, x, feet, s, pose, face, look, side=side, badge=False)
            finally:
                kit.HAND[0] = hk
        else:
            o = wk.robot(k, x, feet, s, pose, face, look, side=side, badge=False)
    hx, hy = o["head"]
    (turban3 if V4[0] else turban2 if V2[0] else turban)(k, hx, hy, s)
    if holding:
        fx, fy = o["hands"][1]
        if V2[0]:                                                  # v2: held: the fork through the fist, its handle out behind
            import of_cast as oc
            a = math.pi + 0.35 if side < 0 else -0.35              # the tines toward Pam
            ca, sa = math.cos(a), math.sin(a)
            fs_ = FORK_S[0] or s * 1.1                             # FORK_S (5.3 v11): one fork size for every fork
            fork(k, fx - ca * 22 * s * fs_ / (s * 1.1), fy - sa * 22 * s * fs_ / (s * 1.1), a, fs_, stuck=False)
            oc.handle_grip(k, fx, fy, 22 * s, a, STEEL)
        else:
            fork(k, fx, fy, -2.0 if side < 0 else -1.1, s * 1.1, stuck=False)
    return o


def fork(k, x, y, ang, s=1.0, stuck=True):
    """A table fork; (x, y) its handle's end (held), or (stuck) the point where its tines go into the board."""
    c = k.c
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    if stuck:                                                     # into the board: the tines half in, the handle out
        c.translate(-58, 0)
    for col, w in ((INK, 6.5), (STEEL, 4)):
        c.set_source_rgb(*col); c.set_line_width(w); c.set_line_cap(1)
        c.move_to(0, 0); c.line_to(40, 0); c.stroke()
    if FORK_V2[0] and not stuck:
        import props_on5 as po
        (po.fork_head3 if FORK_V2[0] >= 3 else po.fork_head)(k)
        c.restore()
        return
    c.new_path(); c.move_to(40, -5); c.line_to(46, -7); c.line_to(46, 7); c.line_to(40, 5); c.close_path()
    c.set_source_rgb(*STEEL); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(1.4); c.stroke()
    if not stuck:
        for dy in (-6, -2, 2, 6):
            c.set_source_rgb(*INK); c.set_line_width(2.6); c.move_to(46, dy); c.line_to(60, dy); c.stroke()
            c.set_source_rgb(*STEEL); c.set_line_width(1.2); c.move_to(46, dy); c.line_to(60, dy); c.stroke()
    c.set_line_cap(0)
    c.restore()


def fork_stuck(k, x, y, s, ang=0.28):
    """v2: a fork thrown from stage right, stuck in the board: its tines' point at (x, y) (a dark puncture), the handle
    out to the right and a little down (every fork the same way), its shadow on the board."""
    c = k.c
    ca, sa = math.cos(ang), math.sin(ang)
    c.set_source_rgba(0, 0, 0, 0.28); c.set_line_width(3 * s); c.set_line_cap(1)
    c.move_to(x + 3 * s, y + 4 * s); c.line_to(x + 3 * s + ca * 50 * s, y + 4 * s + sa * 50 * s + 8 * s); c.stroke()
    c.set_line_cap(0)
    c.new_path(); c.arc(x, y, 4 * s, 0, 2 * math.pi); c.set_source_rgb(0.10, 0.07, 0.05); c.fill()
    fork(k, x + ca * 58 * s, y + sa * 58 * s, ang + math.pi, s, stuck=True)


def fork_stuck3(k, x, y, s, ang=0.42):
    """v3: the same fork as in its hand, bigger, stuck at an angle: the tines' tips in the board at (x, y) (four
    small punctures), the tines half showing, the handle out toward stage right; its shadow on the wood."""
    c = k.c
    ca, sa = math.cos(ang), math.sin(ang)
    c.set_source_rgba(0, 0, 0, 0.30); c.set_line_width(4 * s); c.set_line_cap(1)
    c.move_to(x + 6 * s, y + 6 * s); c.line_to(x + 6 * s + ca * 66 * s, y + 6 * s + sa * 66 * s + 14 * s); c.stroke()
    c.set_line_cap(0)
    for dy in (-6, -2, 2, 6):
        c.new_path(); c.arc(x - sa * dy * s, y + ca * dy * s, 1.6 * s, 0, 2 * math.pi); c.set_source_rgb(0.10, 0.07, 0.05); c.fill()
    c.save(); c.translate(x, y); c.rotate(ang + math.pi); c.scale(s, s)       # the whole fork, tips at the origin
    c.translate(-76 if FORK_V2[0] >= 3 else -60, 0)                  # (props v3: the longer tines)
    for col, w in ((INK, 6.5), (STEEL, 4)):
        c.set_source_rgb(*col); c.set_line_width(w); c.set_line_cap(1); c.move_to(0, 0); c.line_to(40, 0); c.stroke()
    if FORK_V2[0]:                                                 # props v2: the curved head; the tines into the holes
        import props_on5 as po
        (po.fork_head3 if FORK_V2[0] >= 3 else po.fork_head)(k)
        c.set_line_cap(0)
        c.restore()
        return
    c.new_path(); c.move_to(40, -5); c.line_to(46, -7); c.line_to(46, 7); c.line_to(40, 5); c.close_path()
    c.set_source_rgb(*STEEL); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(1.4); c.stroke()
    tip = 60 if HANDS5[0] >= 3 else 56                                 # HANDS5 (review 30 Nov): the tines run into their holes
    for dy in (-6, -2, 2, 6):
        c.set_source_rgb(*INK); c.set_line_width(2.6); c.move_to(46, dy); c.line_to(tip, dy); c.stroke()
        c.set_source_rgb(*STEEL); c.set_line_width(1.2); c.move_to(46, dy); c.line_to(tip, dy); c.stroke()
    c.set_line_cap(0)
    c.restore()


def outline_forks3(k, o, x, feet, s):
    """v3: seven forks, bigger, the same model, each with a clear gap (>= 26 units) from her outline."""
    hx, hy = o["head"]
    (lx, ly), (rx, ry) = o["hands"]
    pts = [(hx - 10 * s, hy - 120 * s), (hx - 150 * s, hy - 30 * s), (hx + 80 * s, hy - 70 * s), (lx - 60 * s, ly - 76 * s),
           (rx + 34 * s, ry - 52 * s), (x - 150 * s, feet - 160 * s), (x + 66 * s, feet - 150 * s)]
    for (fx, fy) in pts:
        fork_stuck3(k, fx, fy, s * 1.25)


def board3(k, x, feet, s, top=620):
    """v3: an old circus board: worn planks, knots, scratches, the edges darker; no painted ring. top: its height
    (opt-in, the hall v2: 470, less empty board over her head; 620 draws as before)."""
    import random
    c = k.c
    c.save(); c.translate(x, feet); c.scale(s, s)
    if top != 620:
        c.save(); c.rectangle(-240, -top, 480, top + 20); c.clip()
        c.translate(0, 0)
    cut(k, [(-220, -10), (220, -10), (220, -620), (-220, -620)], WOOD, shadow=False, lw=2.4)
    g = cairo.LinearGradient(-220, 0, 220, 0)
    g.add_color_stop_rgba(0, 0, 0, 0, 0.35); g.add_color_stop_rgba(0.2, 0, 0, 0, 0); g.add_color_stop_rgba(0.8, 0, 0, 0, 0)
    g.add_color_stop_rgba(1, 0, 0, 0, 0.35)
    c.set_source(g); c.rectangle(-220, -620, 440, 610); c.fill()
    c.set_source_rgb(*WOOD_D); c.set_line_width(1.8)
    for xx in range(-165, 220, 55):
        c.move_to(xx, -620); c.line_to(xx, -10); c.stroke()
    r = random.Random(17)
    for _ in range(9):                                               # knots
        kx, ky = r.uniform(-200, 200), r.uniform(-590, -40)
        c.save(); c.translate(kx, ky); c.scale(7, 4); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
        c.set_source_rgb(*WOOD_D); c.fill()
    c.set_source_rgba(0.75, 0.68, 0.56, 0.6); c.set_line_width(1.0)
    for _ in range(22):                                              # old scratches and holes
        kx, ky = r.uniform(-200, 200), r.uniform(-590, -40)
        c.move_to(kx, ky); c.line_to(kx + r.uniform(-14, 14), ky + r.uniform(-4, 4)); c.stroke()
        c.new_path(); c.arc(kx + 20, ky + 10, 1.4, 0, 2 * math.pi); c.set_source_rgba(0.1, 0.07, 0.05, 0.8); c.fill()
        c.set_source_rgba(0.75, 0.68, 0.56, 0.6)
    for sx in (-1, 1):
        cut(k, [(sx * 190, -10), (sx * 220, 0), (sx * 150, 0)], WOOD_D, shadow=False, lw=1.8)
    if top != 620:
        c.restore()
        c.set_source_rgb(*INK); c.set_line_width(2.4); c.move_to(-220, -top); c.line_to(220, -top); c.stroke()
    c.restore()


def real_tear(k, hx, hy, s):
    """v3: the real tear, beside the painted one: clear, a glint of light, half way down her cheek."""
    c = k.c
    x, y = hx - 20 * s, hy + 30 * s
    c.new_path(); c.move_to(x, y - 7 * s); c.curve_to(x + 5 * s, y, x + 5 * s, y + 6 * s, x, y + 7 * s)
    c.curve_to(x - 5 * s, y + 6 * s, x - 5 * s, y, x, y - 7 * s); c.close_path()
    c.set_source_rgba(0.88, 0.92, 0.98, 0.9); c.fill_preserve(); c.set_source_rgba(0.35, 0.38, 0.45, 0.9); c.set_line_width(1.0 * s); c.stroke()
    c.set_source_rgba(1, 1, 1, 1); c.arc(x - 1.6 * s, y - 1 * s, 1.5 * s, 0, 2 * math.pi); c.fill()
    c.set_source_rgba(0.88, 0.92, 0.98, 0.5); c.set_line_width(1.2 * s)
    c.move_to(x, y - 7 * s); c.curve_to(x + 1 * s, y - 14 * s, x - 1 * s, y - 18 * s, x, y - 22 * s); c.stroke()   # its wet trail


def fork_flying(k, x, y, s):
    """v2: the fork in the air, tines to the left (toward Pam), speed lines behind it."""
    fork(k, x + 60 * s, y, math.pi, s, stuck=False)
    c = k.c
    c.set_source_rgba(1, 1, 1, 0.7); c.set_line_width(2 * s); c.set_line_cap(1)
    for dy in (-8, 0, 8):
        c.move_to(x + 70 * s, y + dy * s); c.line_to(x + 120 * s, y + dy * s); c.stroke()
    c.set_line_cap(0)


def board(k, x, feet, s):
    """The thrower's board: a tall wooden panel on two feet, planks, a faded ring painted on it."""
    c = k.c
    c.save(); c.translate(x, feet); c.scale(s, s)
    W2 = 210 if V2[0] else 150
    cut(k, [(-W2, -10), (W2, -10), (W2, -600 if V2[0] else -560), (-W2, -600 if V2[0] else -560)], WOOD, shadow=False, lw=2.4)
    c.set_source_rgb(*WOOD_D); c.set_line_width(1.6)
    for xx in range(-W2 + 50, W2, 50):
        c.move_to(xx, -560); c.line_to(xx, -10); c.stroke()
    c.set_source_rgba(0.9, 0.88, 0.82, 0.25); c.set_line_width(10)
    c.arc(0, -300, 120, 0, 2 * math.pi); c.stroke()
    for sx in (-1, 1):
        cut(k, [(sx * 120, -10), (sx * 150, 0), (sx * 90, 0)], WOOD_D, shadow=False, lw=1.8)
    c.restore()


def outline_forks2(k, o, x, feet, s):
    """v2: the forks in an arc round her, a clear gap from her outline everywhere; each from stage right."""
    hx, hy = o["head"]
    (lx, ly), (rx, ry) = o["hands"]
    pts = [(hx - 20 * s, hy - 112 * s), (hx - 128 * s, hy - 40 * s), (hx + 62 * s, hy - 60 * s),          # the handles all
           (lx - 70 * s, ly - 66 * s), (rx + 22 * s, ry - 40 * s), (lx - 76 * s, ly + 62 * s), (rx + 22 * s, ry + 52 * s),
           (x - 140 * s, feet - 220 * s), (x + 62 * s, feet - 220 * s), (x - 130 * s, feet - 60 * s), (x + 56 * s, feet - 60 * s)]
    for (fx, fy) in pts:
        fork_stuck(k, fx, fy, s * 0.9)


def outline_forks(k, o, x, feet, s):
    """Forks round her outline: over her head, beside each hand and arm, at her waist and her ankles."""
    hx, hy = o["head"]
    (lx, ly), (rx, ry) = o["hands"]
    pts = [(hx - 54 * s, hy - 40 * s, -2.4), (hx, hy - 76 * s, -1.57), (hx + 54 * s, hy - 40 * s, -0.75),
           (lx - 26 * s, ly - 26 * s, -2.6), (rx + 26 * s, ry - 26 * s, -0.55),
           (lx - 10 * s, ly + 34 * s, 2.7), (rx + 10 * s, ry + 34 * s, 0.45),
           (x - 64 * s, feet - 190 * s, 3.1), (x + 64 * s, feet - 190 * s, 0.0),
           (x - 50 * s, feet - 30 * s, 3.0), (x + 50 * s, feet - 30 * s, 0.1)]
    for (fx, fy, a) in pts:
        fork(k, fx, fy, a + math.pi, s * 0.9)


# ---- the sheet ------------------------------------------------------------------------------------------------------
def sheet(out):
    import on5_board as ob
    import mom_on5 as m5
    import pam_on as pnoir
    PAPER = (0.95, 0.93, 0.88)

    def label(c, t, x, y, size=16, bold=True):
        c.select_font_face("Inter", 0, 1 if bold else 0); c.set_font_size(size); c.set_source_rgb(*INK)
        e = c.text_extents(t); c.move_to(x - e.x_advance / 2, y); c.show_text(t)

    def panel(w, h, draw):
        bg = cairo.ImageSurface(cairo.FORMAT_RGB24, w, h); cb = cairo.Context(bg)
        g = cairo.RadialGradient(w * 0.4, h * 0.3, 10, w * 0.4, h * 0.3, max(w, h))
        g.add_color_stop_rgb(0, 0.30, 0.30, 0.32); g.add_color_stop_rgb(1, 0.10, 0.10, 0.11); cb.set_source(g); cb.paint()
        fg = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h); cf = cairo.Context(fg)
        draw(Ctx(cf, 0), cf)
        ob.grey_layer(fg, ob.CHAR_G, accents=m5.ACCENTS5)
        cb.set_source_surface(fg, 0, 0); cb.paint()
        return bg

    W, H = 1700, 1560
    S = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(S)
    c.set_source_rgb(*PAPER); c.paint()
    label(c, "PAM (PIERROT) and THE ROBOT (THE FAKIR) in OFFICE NOIR 5  (v1, 29 Nov)", W / 2, 46, 26)
    label(c, "the cabaret's act: the robot throws forks round her outline; APPROVE? before every throw, Pam nods. "
          "No cat's ears (Pam-Cat is another film); one black tear; a black bow tie (the one red is Mom's yarn).", W / 2, 78, 14, False)

    def row(k, c):
        pnoir.pam_noir(k, 140, 600, 1.0, "stand", "neutral")                        # before: Noir's Pam
        pierrot(k, 420, 600, 1.0, "stand", "neutral")
        pierrot(k, 700, 600, 1.0, "bow", "knowing")
        fakir(k, 1000, 600, 1.15, "stand", "eager", side=-1, holding=False)
        fakir(k, 1300, 600, 1.15, THROW, "approve", side=-1)
        fakir(k, 1540, 600, 1.15, THROW, "eager", side=-1)
    c.set_source_surface(panel(1640, 640, row), 30, 100); c.paint()
    for x, t in ((140, "before: Pam in Noir"), (420, "Pierrot: the tear"), (700, "Pierrot: the knowing bow"),
                 (1000, "the fakir: turban"), (1300, "APPROVE?"), (1540, "the throw")):
        label(c, t, 30 + x, 768, 14)

    def act(k, c):
        board(k, 330, 680, 1.05)
        o = pierrot(k, 330, 668, 1.05, "board", "neutral")
        outline_forks(k, o, 330, 668, 1.05)
        fakir(k, 880, 668, 1.25, THROW, "approve", side=-1)
        fork(k, 620, 300, math.pi, 1.2, stuck=False)                                    # one in the air (6.1: it stops)
    c.set_source_surface(panel(1100, 700, act), 30, 800); c.paint()
    label(c, "5.1 the act: the forks outline her; the next waits for APPROVE?", 30 + 550, 1530, 14)
    rules = ["Rules this sheet keeps (v1)",
             "- Pam: her rig (pam_bc), Pierrot's costume",
             "  for one call; her glasses and bob stay",
             "- no cat's ears; one BLACK tear",
             "- the robot: waiter_kit, a turban, a silver",
             "  stone, a black tie (no second red)",
             "- APPROVE? on its screen before each throw",
             "- forks, not knives; they never touch her",
             "- gold only: hoops, keys, trumpet"]
    for i, r in enumerate(rules):
        c.select_font_face("Inter", 0, 1 if i == 0 else 0); c.set_font_size(16); c.set_source_rgb(*INK)
        c.move_to(1170, 860 + i * 30); c.show_text(r)
    S.write_to_png(out)


def sheet2(out, v=2):
    """v2 (the review 7.2, Tomas "tobulinam"; her tear goes to a close-up, Tomas): the forks in four states (held
    through a fist, flying, stuck with a puncture and a shadow, every one from stage right) and a clear gap round her;
    a wider board; the robot's grip (handle_grip), its arm cocked back, a wrapped turban with a knot and a big stone, a
    thin cape; Pam's skullcap tipped with a white edge, the ruff 20 % bigger and pleated, wide trousers, a real bow,
    her lids half down (melancholy); the tear in a close-up."""
    import on5_board as ob
    import mom_on5 as m5
    import pam_on as pnoir
    PAPER = (0.95, 0.93, 0.88)
    V2[0] = True
    V3[0] = v >= 3

    def label(c, t, x, y, size=16, bold=True):
        c.select_font_face("Inter", 0, 1 if bold else 0); c.set_font_size(size); c.set_source_rgb(*INK)
        e = c.text_extents(t); c.move_to(x - e.x_advance / 2, y); c.show_text(t)

    def panel(w, h, draw):
        bg = cairo.ImageSurface(cairo.FORMAT_RGB24, w, h); cb = cairo.Context(bg)
        g = cairo.RadialGradient(w * 0.4, h * 0.3, 10, w * 0.4, h * 0.3, max(w, h))
        g.add_color_stop_rgb(0, 0.30, 0.30, 0.32); g.add_color_stop_rgb(1, 0.10, 0.10, 0.11); cb.set_source(g); cb.paint()
        fg = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h); cf = cairo.Context(fg)
        draw(Ctx(cf, 0), cf)
        ob.grey_layer(fg, ob.CHAR_G, accents=m5.ACCENTS5)
        cb.set_source_surface(fg, 0, 0); cb.paint()
        return bg

    try:
        W, H = 1700, 1620
        S = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(S)
        c.set_source_rgb(*PAPER); c.paint()
        label(c, "PAM (PIERROT) and THE ROBOT (THE FAKIR) in OFFICE NOIR 5  (v%d, 29 Nov)" % v, W / 2, 46, 26)
        label(c, ("the forks in four states, a gap round her; the robot's fist on the fork, its arm cocked back, a wrapped "
               "turban, a cape; Pam's cap, ruff, wide trousers, a bow, her lids down; the tear in a close-up") if v < 3 else
              ("v3: seven bigger forks, one model, a gap round her; an old board, a spot, contact shadows; sad brows, dark "
               "lips, frilled cuffs, a cap cut to her head; the cape's collar and edge, diagonal wraps; the real tear beside "
               "the painted one"), W / 2, 78, 14, False)

        def row(k, c):
            pnoir.pam_noir(k, 130, 600, 1.0, "stand", "neutral")
            pierrot(k, 380, 600, 1.0, "stand", "neutral")
            pierrot(k, 630, 600, 1.0, "bow", "neutral", look=(0, 1), lean=4 if v >= 3 else 9)
            fakir(k, 920, 600, 1.15, "stand", "eager", side=-1, holding=False)
            fakir(k, 1200, 600, 1.15, (0.0, 0, 0, (-20, 0), (60, 40)), "approve", side=-1)
            fakir(k, 1480, 600, 1.15, THROW2, "eager", side=-1)
        c.set_source_surface(panel(1640, 640, row), 30, 100); c.paint()
        for x, t in ((130, "before: Pam in Noir"), (380, "Pierrot, the lids down"), (630, "Pierrot's bow"),
                     (920, "the fakir: turban, cape"), (1200, "APPROVE? (the fork held)"), (1480, "the throw: cocked back")):
            label(c, t, 30 + x, 768, 14)

        def act(k, c):
            if v >= 3:                                               # v3: the spot on her, the edges dark
                g = cairo.RadialGradient(330, 420, 40, 330, 420, 520)
                g.add_color_stop_rgba(0, 1, 1, 0.95, 0.30); g.add_color_stop_rgba(0.6, 1, 1, 0.95, 0.08); g.add_color_stop_rgba(1, 0, 0, 0, 0)
                c.save(); c.translate(330, 420); c.scale(1.0, 1.35); c.translate(-330, -420)
                c.set_source(g); c.arc(330, 420, 520, 0, 2 * math.pi); c.fill(); c.restore()
                board3(k, 330, 690, 1.0)
            else:
                board(k, 330, 690, 1.0)
            if v >= 3:                                               # contact shadows
                for (cx_, cy_, rw) in ((330, 680, 60), (900, 676, 46)):
                    c.save(); c.translate(cx_, cy_); c.scale(rw, 9); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
                    c.set_source_rgba(0, 0, 0, 0.5); c.fill()
            o = pierrot(k, 330, 676, 1.0, "board", "neutral")
            (outline_forks3 if v >= 3 else outline_forks2)(k, o, 330, 676, 1.0)
            fakir(k, 900, 676, 1.2, (0.0, 0, 0, (-20, 0), (60, 40)), "approve", side=-1)
            fork_flying(k, 600, 300, 1.1)
        c.set_source_surface(panel(1100, 720, act), 30, 800); c.paint()
        label(c, "5.1 the act: the forks round her outline; the next waits for APPROVE?", 30 + 550, 1546, 14)

        def states(k, c):
            import of_cast as oc
            fork(k, 40, 80, math.pi, 1.3, stuck=False); oc.handle_grip(k, 70, 80, 26, math.pi, STEEL)   # held
            fork_flying(k, 40, 200, 1.2)                                                                    # flying
            cut(k, [(10, 270), (300, 270), (300, 380), (10, 380)], WOOD, shadow=False, lw=2)
            (fork_stuck3 if v >= 3 else fork_stuck)(k, 90, 320, 1.2)                                     # stuck
        c.set_source_surface(panel(500, 400, states), 1170, 800); c.paint()
        label(c, "the fork: held, flying, stuck", 1170 + 250, 1222, 14)

        def close(k, c):
            o = pierrot(k, 250, 820, 2.6, "stand", "neutral")
            hx, hy = o["head"]
            tear(k, hx, hy, 2.6 * 1.4, 1)
            if v >= 3:
                real_tear(k, hx, hy, 2.6)
        c.set_source_surface(panel(500, 290, close), 1170, 1240); c.paint()
        label(c, "the tear, in a close-up", 1170 + 250, 1556, 14)
        S.write_to_png(out)
    finally:
        V2[0] = False
        V3[0] = False


if __name__ == "__main__":
    d = sys.argv[1] if len(sys.argv) > 1 else "../characters"
    sheet(d + "/uptimez-pam-robot-on5-v1-sheet.png")
    sheet2(d + "/uptimez-pam-robot-on5-v2-sheet.png")
    sheet2(d + "/uptimez-pam-robot-on5-v3-sheet.png", 3)
    print("ok")
