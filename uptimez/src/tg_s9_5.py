"""Raises for Everyone v5, shot 9 (Pam rises). Tomas 13 Dec: P2 ("2"), then B ("good") after two failed tug tries.
The hair pat (v4's POSE_PRIMP, no canon row; cold viewers 4/4 "scratching her head, oops", "on the phone") is cut.
She fixes herself for Don with the cardigan instead: both hands take the hem (row "Holding an edge" -> clutch, the
thumb under the edge on the body's side) and give it two short tugs down, a soft look at Don on the first, neutral
on the second, then the stare and her line at 23.6 as v4.
tg_sb is never edited: tg_anim5 maps panel 9 to s9() here; v4's tg_sb.s9 stays as it was."""
import math

import kit
from kit import ease, lerp
import tg_set as ts
import tg_sb as sb
import pam_tg as pt
import xmas_bubbles as xb

T_RISE0, T_TUG0, T_TUG1 = 22.1, 22.75, 23.8
TUGS = ((22.95, 0.26), (23.38, 0.26))       # (start, length) of each pull down
SOFT_UNTIL = 23.3                            # the soft look at Don, then neutral
PULL = 0.30                                  # how much of the elbow bend a full pull takes out (hands go down)


LEAN_MAX = 4.0                               # 13 Dec review P1 ("too static"): she leans toward Don (screen right)


def lean_at(t):
    """degrees about her feet: in over the soft look, back as she turns neutral (the rig has no head turn)."""
    if t < T_TUG0 or t >= T_TUG1:
        return 0.0
    if t < 23.05:
        return LEAN_MAX * ease((t - T_TUG0) / 0.30)
    if t < 23.4:
        return LEAN_MAX
    return LEAN_MAX * (1 - ease((t - 23.4) / 0.30))


def look_at(t):
    """the eyes: down (shy), up to Don, down again, then level for the stare."""
    if t < 22.92:
        return (0.3, 0.9)
    if t < 23.18:
        return (0.9, 0.2)
    if t < 23.4:
        return (0.4, 0.9)
    return (0.9, 0)


def pull_at(t):
    """0..1..0 over each tug: a fast pull down, a slower give back."""
    for t0, d in TUGS:
        x = (t - t0) / d
        if 0 <= x < 1:
            return ease(x / 0.35) if x < 0.35 else 1 - ease((x - 0.35) / 0.65)
    return 0.0


MODE = ["face"]                              # B (Tomas 13 Dec, "good" on tg5_s9_options.png): no hand gesture; the
#                                              soft look at Don and the blush carry the beat. "hem"/"lapel" kept only
#                                              to redraw the options sheet                             # attempt 1 "hem": v4's TUG at the hem (read as gripping the table edge:
#                                              in CAM9 the hem is the table's top line); attempt 2 "lapel": the
#                                              cardigan's front edges at her chest, pulled down straight
_H = kit.PEOPLE["PAM"]["h"]
_BT = -300 * _H + 78
LAPEL_X, LAPEL_Y, LAPEL_PULL = 16.0, 38.0, 10.0
_SOLVED = {}


def _lapel(p):
    import tg_a5 as A
    key = round(p, 3)
    if key not in _SOLVED:
        y = _BT + LAPEL_Y + LAPEL_PULL * p
        l1, l2 = A.solve((-40.0, _BT + 14), (-LAPEL_X, y), 0)
        r1, r2 = A.solve((40.0, _BT + 14), (LAPEL_X, y), 1)
        _SOLVED[key] = (l1, l2, r1, r2)
    return _SOLVED[key]


def _smooth(p):
    """option C: the right palm flat on her own front, sliding down it once (the left arm hangs)."""
    import tg_a5 as A
    key = ("s", round(p, 2))
    if key not in _SOLVED:
        r1, r2 = A.solve((40.0, _BT + 14), (18.0, _BT + 34 + 40 * p), 1)
        _SOLVED[key] = (-8.0, 0.0, r1, r2)
    return _SOLVED[key]


def tug_pose(p):
    if MODE[0] == "lapel":
        return _lapel(round(p * 10) / 10.0)
    a = pt.POSE_TUG
    return (a[0], a[1] * (1 - PULL * p), a[2], a[3] * (1 - PULL * p))


def _crease(c, x0, y0, x1, y1):
    c.move_to(x0, y0); c.line_to(x1, y1)


def tug_hands(k, p):
    """The canon clutch at the arms' real ends, the hem pulled taut between them while p > 0."""
    import canon_hands as ch
    import tg_canon
    hands = tg_canon.LAST["pam_hands"]
    if not hands:
        return
    c = k.c
    if p > 0.05:                             # tension: two short folds from each hand up toward the buttons
        c.save()
        c.set_source_rgba(0.42, 0.20, 0.06, 0.55 * min(1.0, p * 1.6)); c.set_line_width(2.2); c.set_line_cap(1)
        for side, (hx, hy) in zip((-1, 1), hands):
            for dx, dy in ((10, -14), (16, -6)):          # from the pulled edge up and out toward the shoulder
                _crease(c, hx + side * 6, hy - 4, hx + side * (6 + dx), hy - 4 + dy)
        c.stroke(); c.restore()
    for side, (hx, hy) in zip((-1, 1), hands):
        ch.clutch(k, hx, hy, 15 * tg_canon.W_F, pt.SKIN, side)


def s9(k, t, tl):
    rise = ease(sb.u(t, T_RISE0, 0.6))
    feet = lerp(sb.SEAT, ts.FEET + 8, rise)
    tugging = T_TUG0 <= t < T_TUG1 and MODE[0] != "face"
    if MODE[0] == "face" and T_TUG0 <= t < T_TUG1:
        pose, face = "stand", ("soft" if t < 23.4 else "neutral")      # v4's primp span soft, its tug span neutral
    elif t < T_TUG0:
        pose, face = "stand", "neutral"
    elif tugging:
        pose, face = tug_pose(pull_at(t)), ("soft" if t < SOFT_UNTIL else "neutral")
    else:
        pose, face = "stand", "stare"
    look = (0.9, 0.9) if face == "soft" else (0.9, 0)
    if MODE[0] == "face" and T_TUG0 <= t < T_TUG1:
        look = look_at(t)
    lean = lean_at(t) if MODE[0] == "face" else 0.0

    def body():
        if not tugging:
            c = k.c
            c.save(); c.translate(sb.X["pam"], feet); c.rotate(math.radians(lean)); c.translate(-sb.X["pam"], -feet)
            try:
                sb.pt.pam(k, sb.X["pam"], feet, 1.0, pose, face, look=look, seed=96)
            finally:
                c.restore()
            return
        old = kit.HAND[0]
        kit.HAND[0] = lambda *a, **kw: None          # the arm ends bare; the canon clutch goes on at its end
        try:
            sb.pt.pam(k, sb.X["pam"], feet, 1.0, pose, face, look=look, seed=96)
        finally:
            kit.HAND[0] = old
        tug_hands(k, pull_at(t))

    def draw():
        sb.room(k, t)
        ts.seated(k, body)
        ts.table(k, 1, props=False)
    sb.world(k, sb.CAM9, draw)
    if 23.6 <= t < 25.3:
        xb.speech(k, "You're a walking\npolicy violation.", sb.top(sb.CAM9, sb.X["pam"], ts.FEET + 8, sb.PAM_HY, 40), t, 23.6)


def s9_v3(k, t, tl):
    """the film's path (tg_sb.s9_v3, v4): s9, then v3's 💗 over her while she looks at Don (v2 times 22.8-23.5, gone
    before she speaks). In B the heart is the beat's caption: it now goes with the soft look, not a hair pat."""
    s9(k, t, tl)
    if 22.8 <= t < 23.5:
        hx, hy = ts.to_screen(sb.CAM9, sb.X["pam"] - 82, ts.FEET + 8 + sb.PAM_HY - 30)
        sb.reaction(k, "\U0001F497", hx, hy, t - 22.8, t0=0.05, hold=0.45, tint=sb.PINK, r=46)
