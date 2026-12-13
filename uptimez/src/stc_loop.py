"""Saved to Cloud as a loop on the canon (board v3, stc_timing: 9 bars, 40 beats of 14 frames, 560 frames, 18.7 s).
Every frame is a function of its number. The sets are stc_set (Blueprint lock v3, the window left of the front door,
Don's office from episode 15, outside); the staging is Prompt Telephone's (pt_loop.stage); the Cloud, the page and the
laptop's screens are stc_canon; the sneeze and the page's flight are stc_motion's (approved 10 Dec).
The seam: bar 9 ends in the window shot on the Cloud's held breath; frame 0 is ACHOO in the same shot.
Usage: python3 stc_loop.py SHEET.png   (a contact sheet; the video is rendered only on Tomas's word)"""
import json
import math
import os
import sys
import cairo
import da_layouts                                         # noqa: F401 (first: its arms set-up before any hands)
import kit
from kit import sfx
import canon_hands
import hands_lr
import don_v4 as dv
import pam_mf as pm
import rush_v3 as rv
import iwry_mouths as im
import pt_room as R
import pt_loop as P
import pt_canon_sheets as ls
import speech
import stc_canon as sc
import stc_set as S
import stc_motion as MO
import stc_board as B
import stc_timing as T

canon_hands.setup(edition="2026-12-10")                                       # the canon's one way in (rules-hands, 30 Nov): left and right
                                                          # mirrored (a hanging thumb toward the body), v6 wrist and rows
W, H = 540, 960
N = T.N
ST = T.STARTS
F = T.F
_G = [0]
LIP_LEAD = 2
try:
    _LIPS = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "stc_lips.json")))
except FileNotFoundError:
    _LIPS = {}
_PINS = {}


def clamp(t):
    return max(0.0, min(1.0, t))


def ease(t):
    t = clamp(t)
    return t * t * (3 - 2 * t)


def lip(who):
    seq = _LIPS.get(who)
    return seq[int(((_G[0] + LIP_LEAD) / 30.0) * 12) % len(seq)] if seq else ""


def scr(cam, x, y):
    return 270 + cam[2] * (x - cam[0]), 480 + cam[2] * (y - cam[1])


def say(k, words, head=None, others=(), name=None, above=None, avoid=(), key=None):
    """speech.draw (docs/rules-bubbles.md); the box measured on the line's first drawing and held."""
    import speech_gate
    top = speech.TOP_FIRST[0]
    speech.TOP_FIRST[0] = above is not None                # a bare scalp: try the box over it first (DLX's say)
    try:
        box, tip = speech.draw(k, words, head, others=list(others), name=name, above=above,
                               avoid=list(avoid) + [speech_gate.RAIL], pin=_PINS.get(key or words))
    finally:
        speech.TOP_FIRST[0] = top
    _PINS.setdefault(key or words, box)
    return box, tip


def on(f, line):
    """Is the line's box up at frame f: from its first syllable to one drawing (2 frames) after its last word."""
    for who, text, t0, fit in T.LINES:
        if text == line[1] and who == line[0]:
            a = int(t0 * 30)
            return a <= f < a + int(fit * 30) + 2
    return False


def papers(k, pts, s=0.55, seed=700, alpha=0.55):
    B.papers(k, pts, s, seed, alpha)


def falling(u, n=6, seed=0, x0=0, w=540, speed=520, s=0.55):
    """n white pages coming down through the frame at time u (s): each its own column, sway and turn."""
    out = []
    for i in range(n):
        ph = (i * 0.37 + seed * 0.11) % 1.0
        y = -80 + ((u * speed / 960.0 + ph) % 1.0) * 1120
        x = x0 + (i + 0.5) / n * w + 30 * math.sin(u * 2.6 + i * 1.7)
        out.append((x, y, 0.6 * math.sin(u * 1.9 + i)))
    return out


def reach_pose(name, who, side, tx, ty, other=(-8, 0)):
    """An arm pose by the canon's two bones with the elbow LOW (canon_hands.arm_ik, rules: "a rig's ik that always puts
    the elbow outward is not used for a hand in front of the body"): the hand of arm `side` at (tx, ty) in the rig's
    own units (feet at 0, x from the body's centre); the other arm hangs. Out of reach: pulled in, never stretched."""
    sy = -300 * kit.PEOPLE[who]["h"] + 78 + 14
    sh = (side * 40, sy)
    (ex, ey), (hx, hy) = canon_hands.arm_ik(sh, (tx, ty), 48, 48, elbow="low", side=side)
    a1 = math.degrees(math.atan2(ex - sh[0], ey - sh[1]))          # kit: 0 = down, +90 = screen right
    a2 = math.degrees(math.atan2(hx - ex, hy - ey)) - a1
    a2 = (a2 + 180) % 360 - 180
    kit.ARM_POSES[name] = ((a1, a2) + tuple(other)) if side < 0 else (tuple(other) + (a1, a2))
    return name


# ------------------------------------------------------------------ 1  ACHOO (0-55): the window shot, the seam
WIN_CLOUD = (223.2, 347.4, 84 * 1.95)                    # the Cloud in the window, in frame units (stc_set.CLOUD_IN)


def window_shot(k, face, puff, squash, page, lift=0.0):
    def inside(kk):
        x, y, w, h = S.WIN
        c = kk.c
        c.set_source_rgb(*sc.SKY); c.rectangle(x, y, w, h); c.fill()
        cx, cy, cw = S.CLOUD_IN
        sc.cloud(kk, cx, cy - (squash - 1) * cw * 0.3, cw, face, puff=puff, page=page, squash=squash, lift=lift, seed=62)
    S._cam(S.CAM_WIN, inside=inside)(k)


def bar1(k, f):
    face, w, h, _, _ = MO.cloud_pose(f)
    window_shot(k, face, w, h, page=f < MO.RELEASE)     # frame 0: still on its cheek (bar 9 ends with it there)
    u = f / 30.0
    burst = [(270 + (x - 270) * (0.3 + 2.4 * ease(f / 14.0)), 330 + (y - 330) * (0.3 + 1.6 * ease(f / 14.0)) + max(0, f - 14) * 9, r + f * 0.05)
             for x, y, r in ((120, 300, 0.6), (430, 280, -0.5), (200, 470, 1.0), (390, 520, -0.3), (300, 220, 0.2))]
    if f < 52:
        papers(k, burst, 0.5 + 0.5 * ease(f / 14.0))
    old = MO.CX, MO.CY, MO.S
    MO.CX, MO.CY, MO.S = WIN_CLOUD
    try:
        if f <= MO.IMPACT:
            MO.draw_page(k, f)
        elif f < 34:                                       # on the lens, then it peels off down and to the right
            t = ease((f - 18) / 16.0)
            c = k.c
            c.save(); c.translate(270 + 260 * t, 445 + 620 * t * t); c.rotate(-0.07 + 0.9 * t)
            sc.page(k, 0, 0, s=1.1 * 1.0)
            c.restore()
    finally:
        MO.CX, MO.CY, MO.S = old
    if f < 9:
        sfx(k, "ACHOO!", 150, 170, 78 if f < 2 else 70, rot=-0.10)
    if on(f, ("LAPTOP", "Bless you.")):
        say(k, "Bless you.", None, name="LAPTOP")


# ------------------------------------------------------------------ 2  paper rain (56-111)
CAM_DESK = B.CAM_DESK


def pam_talk(k, x, feet, s, pose="stand", face="stare", look=(0.9, 0.6), speak=False, left="quiet", right="quiet"):
    hands_lr.figure()
    R.contact(k, x, feet, 28)
    with canon_hands.people(left=left, right=right):
        kw = {"mouth": lip("PAM")} if speak and lip("PAM") else {}
        return pm.pam(k, x, feet, s, pose, face, look=look, **kw)


def bar2(k, f):
    u = (f - ST[1]) / 30.0
    got = {}

    def pam(kk):
        got["o"] = pam_talk(kk, *P.PAM_W, face="stare", look=(0.9, 0.6), speak=True)
    lap = P._laptop_world(lambda kk, *r: sc._status(kk, *r, "Shared: everyone", "ok"))
    P.stage(k, CAM_DESK, behind=[pam], on_desk=[lap], pam=False)
    papers(k, falling(u + 3.0, 6, 2, speed=380))
    t = clamp((f - ST[1]) / 30.0)                          # the pink page, high, on its way to Don's door
    if t < 1.0:
        c = k.c
        c.save(); c.translate(-40 + 620 * t, 140 + 60 * math.sin(t * 3.0)); c.rotate(0.3 + 0.8 * t)
        sc.private_file(k, 0, 0, 40, 71); c.restore()
    if on(f, ("PAM", "Nice. Shared.")):
        hx, hy = scr(CAM_DESK, *got["o"]["head"])
        say(k, "Nice. Shared.", (hx, hy, 50 * P.PAM_W[2] * CAM_DESK[2]))


# ------------------------------------------------------------------ 3  Don's desk (112-167)
LAND = 141


def bar3(k, f):
    if f >= 150:                                           # the insert: it is him
        c = k.c
        c.save(); c.translate(270, 480); c.scale(3.2, 3.2); c.translate(-160, -618)
        _office_page(k, 1.0)
        c.restore()
        return
    _office_page(k, clamp((f - ST[2]) / float(LAND - ST[2])))


def _office_page(k, t):
    S.don_office(k)
    c = k.c                                                # from his door (our left, high) down onto the desk
    x = -60 + (160 + 60) * ease(t)
    y = 260 + (618 - 260) * (t ** 1.6) - 40 * math.sin(t * math.pi)
    sq = 1.0 - 0.25 * ease((t - 0.7) / 0.3)                # lies down flat as it lands
    rot = 0.9 * (1 - t) - 0.16 * t + 0.15 * math.sin(t * 9) * (1 - t)
    c.save(); c.translate(x, y); c.scale(1.0, sq); c.rotate(rot)
    if t < 0.35:
        sc.private_file(k, 0, 0, 46, 71)
    else:
        sc.page(k, 0, 0, s=0.29)
    c.restore()


# ------------------------------------------------------------------ 4  too late (168-223)
def mix_pose(a, b, t, name="_m"):
    pa, pb = kit.ARM_POSES[a], kit.ARM_POSES[b]
    t = 0.0 if t < 0.14 else (1.0 if t > 0.86 else t)
    out = []
    for i in (0, 2):
        bend = abs(pb[i + 1]) > abs(pa[i + 1])
        wr = ease(t / 0.3) if bend else ease((t - 0.7) / 0.3)
        wu = ease((t - 0.3) / 0.7) if bend else ease(t / 0.7)
        out += [pa[i] + (pb[i] - pa[i]) * wu, pa[i + 1] + (pb[i + 1] - pa[i + 1]) * wr]
    kit.ARM_POSES[name] = tuple(out)
    return name


REACH4_N = [7.0]
REACH4_BEND = [2.0, 0.5]
GRAB4 = [15]


def bar4(k, f):
    t = ease(clamp((f - ST[3] - 5) / REACH4_N[0]))        # her hand goes out over 7 frames, then nothing moves

    def pam(kk, t=t):
        # v2, Tomas 10 Dec, option A (f107: "ranka sulindusi į kompą"; then "alkūnė ant kūno"): the shoulder and the elbow
        # each turn evenly from hanging to the reach, end to end. mix_pose snapped its ends (2 in-between frames: the
        # thumb jumped); a path for the hand by IK folded the elbow onto her body. The elbow bends ahead of the swing,
        # so the arm is never straight in the air (gate FOLD); the laptop is erased from her (pam_once): the forearm
        # goes up behind it and the open hand comes out over its top.
        reach_pose("_pam4_end", "PAM", 1, 122, -208)       # her hand out above the laptop, toward his door, by two bones
        pa, pb = kit.ARM_POSES["stand"], kit.ARM_POSES["_pam4_end"]
        te = clamp(REACH4_BEND[1] + t * REACH4_BEND[0]) if t > 0 else 0.0
        kit.ARM_POSES["_pam4"] = tuple(pa[:2]) + (pa[2] + (pb[2] - pa[2]) * t, pa[3] + (pb[3] - pa[3]) * te)
        pam_talk(kk, *P.PAM_W, "_pam4" if t > 0 else "stand", "stare", look=(1, 0),
                 right=("fist" if f - ST[3] >= GRAB4[0] else "palm") if t > 0 else "quiet")   # open as it reaches;
        # it closes on the air once the page has gone past (cold test 10 Dec: "grabbing it or pointing at Don?")

    def pam_once(kk):                                      # Pam drawn ONCE, after the desk and the laptop, so her arm goes
        import bp_set as bs_                               # over them; the desk still in front of her: she is clipped out
        c_ = kk.c                                          # of the desk's own shape (top, front, rail, legs), not of a band
        top, back, lip_b = bs_.TOP_FRONT, bs_.TOP_FRONT - bs_.TOP_D, bs_.TOP_FRONT + bs_.LIP   # across the frame
        x0, x1 = bs_.CX0 + 8, bs_.CX1 - 2
        c_.save(); c_.new_path()
        c_.rectangle(-2000, -2000, 6000, 6000)
        for pts in ([(bs_.CX0 + 10, top), (bs_.CX1 - 2, top), (bs_.CX1 - 8, back), (bs_.CX0 + 18, back)],
                    [(x0, top), (x1, top), (x1, lip_b), (x0, lip_b)],
                    [(x0 + 14, lip_b), (x1 - 14, lip_b), (x1 - 14, lip_b + 5), (x0 + 14, lip_b + 5)]) + tuple(
                    [(lx - 3, lip_b), (lx + 12, lip_b), (lx + 12, bs_.DESK_FEET), (lx - 3, bs_.DESK_FEET)]
                    for lx in (bs_.CX0 + 4, bs_.CX1 - 24)):
            c_.move_to(*pts[0])
            for q in pts[1:]:
                c_.line_to(*q)
            c_.close_path()
        c_.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c_.clip(); c_.set_fill_rule(cairo.FILL_RULE_WINDING)
        c_.push_group()
        pam(kk)
        c_.set_operator(cairo.OPERATOR_DEST_OUT)           # the monitor on the desk is in front of her too: its own
        bs_.s3.monitor(kk, 676, top - 10, 0.38)            # shape (bp_set._desk_things) erased from her, not redrawn
        B.LAP_IDLE(kk)                                     # v2: the laptop is in front of her too (her arm went over its
        c_.set_operator(cairo.OPERATOR_OVER)               # face, then was cut at the desk's back edge: "into the kompas")
        c_.pop_group_to_source(); c_.paint()
        c_.restore()
    P.stage(k, B.CAM_DOOR, on_desk=[B.LAP_IDLE, pam_once], pam=False)


# ------------------------------------------------------------------ 5  Nice. Shared. (224-307)
FLIP5 = [1]
HOLD5 = (-110.4, -201.5)                                           # the hand, forearm level, elbow in range
X5, F5, S5 = 362, 800, 1.3 # Don behind his desk, left of the gold photo; the
                                                                   # page in front of his chest, above the desk's top
def bar5(k, f):
    d = f - ST[4]
    look = (-0.9, -0.3) if d < 14 else ((-0.9, -0.5) if d < 39 else (0.0, 0.1))   # at the page; Pam (up left, behind the glass); us
    held = {}

    def don(kk):
        """One raised hand, a NEW hand drawn for this hold (Tomas 10 Dec: "padarysi naują"). He shows the page to us,
        so it is held the way a person shows a sheet: the thumb on its FRONT near the near edge, the palm and fingers
        behind it. Order: his rig with the right hand left out (its forearm ends at the wrist), the palm behind the
        page's edge, the page, then the thumb over the page's front. One hand on the wrist; the forearm runs into it
        from below (elbow low, two bones)."""
        reach_pose("stc_hold_n", "DON", -1, HOLD5[0], HOLD5[1])   # his screen-left arm; the forearm level, so the page stands upright across it
        got = {}
        keep = kit.HAND[0]
        hands_lr.figure()
        try:
            with canon_hands.people():
                base = kit.HAND[0]

                calls = []

                def hook(k_, hx, hy, w, skin, seed, d, side):
                    calls.append(1)                                # kit draws the screen-left arm first, then the
                    if len(calls) == 1:                            # right: the holding (screen-left) hand is the 1st call;
                        got["h"] = (hx, hy, d, w)                  # record it, draw nothing (the hold draws it)
                        return
                    return base(k_, hx, hy, w, skin, seed, d, side)
                kit.HAND[0] = hook
                o = dv.don(kk, X5, F5, S5, "stc_hold_n", "neutral", look=look)
        finally:
            kit.HAND[0] = keep
        held["o"] = o
        code = lip("DON") if on(f, ("DON", "Nice. Shared.")) else ""
        if code:
            kk.c.save(); kk.c.translate(*o["head"]); kk.c.scale(S5, S5); im.don_mouth(kk, (0, 0), code); kk.c.restore()
        hx, hy, d, w = got["h"]                                    # in his rig's own units (inside its transform)
        held["page"] = show_page(kk, o["hands"][0], d, S5, flip=FLIP5[0], arm=-1, ps=0.40)

    def pam(kk):                                                   # her hand still out from bar 4, toward his door
        hands_lr.figure()                                          # her hands hang: a hand of hers by the page's top
        with canon_hands.people():                                 # read as a second hand holding it (Tomas 10 Dec)
            pm.pam(kk, 236, 585, 0.80, "stand", "stare", look=(0.8, 0.4))
    S.don_office(k, actor=don, far=pam)
    if on(f, ("DON", "Nice. Shared.")):
        x, y = held["o"]["head"]
        r = 50 * S5
        say(k, "Nice. Shared.", (x, y, r), others=[(236, 372, 34)], above=(x, y - 0.98 * r),
            avoid=[held["page"], (196, 330, 272, 420)], key="don5")   # the page; Pam behind the glass


def show_page(k, hand, d, s_, flip=-1, arm=1, ps=0.26):
    """Tomas 10 Dec (the review he sent): the thumb on the page's FRONT, the other fingers BEHIND it; the wrist
    continues the forearm. One canon hand (wrap_palm, attached by canon_hands.grip at the rig's arm end; the rig's own
    hand not drawn), in two passes ("one hand, two passes"): the whole hand first, the page over it, then the same
    hand's thumb again on top. arm: the screen side of the holding arm; the page stands on that side of the hand.
    Returns the page's box on screen."""
    import hands_v6 as h6
    import hands_ps as hp
    c = k.c
    skin = kit.PEOPLE["DON"]["skin"]
    w0 = 17 * 1.15 * s_
    n = math.hypot(*d) or 1.0
    d = (d[0] / n, d[1] / n)
    cx, cy, ang, w, side = canon_hands.grip(hand[0], hand[1], w0, d, flip=flip)
    h6.wrap_palm(c, cx, cy, w, ang, skin, side, "all")            # the whole hand, behind the page
    pw, ph = 460 * ps, 380 * ps
    ex = cx - arm * 0.5 * w                                        # the page's near edge through the hand
    pcx, pcy = ex + arm * pw / 2, cy - ph * 0.28
    sc.page(k, pcx, pcy, rot=0.0, s=ps)
    c.save()                                                       # the same hand's thumb, second pass, on the front
    c.translate(cx, cy); c.rotate(ang - math.pi / 2); c.scale(1 if side > 0 else -1, 1)
    hp._cap(c, [(0.66 * w, -0.30 * w), (0.30 * w, -0.52 * w), (-0.02 * w, -0.49 * w)], 0.25 * w, skin)
    c.restore()
    return (pcx - pw / 2 - 4, pcy - ph / 2 - 4, pcx + pw / 2 + 4, pcy + ph / 2 + 4)


INK_ = kit.INK


# ------------------------------------------------------------------ 6  backing up (308-363)
RUN_X = 778                                              # RUSH's mark in bar 6 (world x)
def bar6(k, f):
    cam = B.CAM_RUN
    don_at = P.to_screen(cam, *P.DON_DOOR)
    run_at = P.to_screen(cam, RUN_X, 452, 0.60)
    pant = 3.0 * abs(math.sin((f - ST[5]) / 30.0 * math.pi * 2.2))
    got = {}

    def don(kk):
        R.contact(kk, don_at[0], don_at[1] + 2, 34 * cam[2])
        hands_lr.figure()
        with canon_hands.people():
            o = dv.don(kk, don_at[0], don_at[1], 0.60 * cam[2], "stand", "neutral", look=(-1, 0))
        got["don"] = o
        code = lip("DON") if on(f, ("DON", "Everything backed up?")) else ""
        if code:
            s_ = 0.60 * cam[2]
            kk.c.save(); kk.c.translate(*o["head"]); kk.c.scale(s_, s_); im.don_mouth(kk, (0, 0), code); kk.c.restore()

    def rush(kk):                                          # out of breath, empty hands (stc_hand_jobs_v1: no sheaf; a
        X, F_, S_ = run_at                                 # sheet hanging from one fist reads as glued, rules 145)
        R.contact(kk, X, F_ + 2, 30 * S_ / 0.6)
        hands_lr.figure()
        with canon_hands.people():
            o = rv.rush(kk, X, F_ + pant * 0.3, S_, "stand", "neutral", look=(1, -0.2))
        got["rush"] = o

    P.stage(k, cam, on_desk=[B.LAP_IDLE], front=[don, rush], pam_face="stare", pam_look=(0.6, 0.6))
    if on(f, ("DON", "Everything backed up?")):
        x, y = got["don"]["head"]
        r = 50 * 0.60 * cam[2]
        rx, ry = got["rush"]["head"]
        say(k, "Everything backed up?", (x, y, r), others=[(rx, ry, 50 * run_at[2] / 1.0 * 0.6 / 0.6)],
            above=(x, y - 0.98 * r), avoid=[(330, 120, 520, 220)])


# ------------------------------------------------------------------ 7  BACK UP ALL (364-433)
PRESS = ST[6] + 22


def bar7(k, f):
    if f < ST[6] + 14:                                    # the button, readable, before the hand comes
        P._lap_insert(k, lambda *r: sc.ui_button(k, *r))
        return
    pressed = f >= PRESS
    saved = on(f, ("LAPTOP", "Saved to cloud.")) or f >= int(T.LINES[4][2] * 30)
    a = ease((f - (ST[6] + 14)) / 8.0)                    # the hand comes in 8 frames and stays on the button

    def screen(*r):
        if saved:
            sc._status(k, *r, "Saved to cloud", "ok")
        else:
            sc.ui_button(k, *r, pressed=pressed, look=(0.6, 0.8))

    def hand(sx, sy, sw, sh, s_):
        bx, by, bw, bh = sx + sc.CARD[0] * s_, sy + sh - sc.CARD[1] * s_ + 6 * s_, sw - 2 * sc.CARD[0] * s_, sc.CARD[2] * s_
        tx, ty = bx + bw * 0.24, by + bh * 0.55 + 12
        return tx + (1 - a) * 14, ty + (1 - a) * 26, "point_t"
    B.ots(k, screen, hand, face="neutral")
    if PRESS <= f < PRESS + 8:
        sfx(k, "CLICK.", 120, 560, 50, rot=-0.08)


# ------------------------------------------------------------------ 8  full (434-503)
def bar8(k, f):
    u = (f - ST[7]) / 30.0
    puff = 1.36 + 0.03 * math.sin(u * math.pi * 1.2)

    def held(kk):
        papers(kk, ((92, 360, -0.6), (452, 330, 0.7), (180, 520, 2.6), (400, 540, -2.4), (270, 250, 0.1)), 0.8, alpha=0.9)
    S.outside(k, "full", puff, page=True, inside=held)
    if on(f, ("LAPTOP", "Storage: full.")):
        say(k, "Storage: full.", None, name="LAPTOP")
    elif on(f, ("RUSH", "Don't sneeze.")):
        say(k, "Don't sneeze.", None, name="RUSH")


# ------------------------------------------------------------------ 9  ah… ah… (504-559) -> frame 0
ROLL = (ST[8] + 24, ST[8] + 40)


def bar9(k, f):
    P_ = sc.POSE
    if ROLL[0] <= f < ROLL[1]:                             # the laptop's one eye-roll, after the punchline
        P._lap_insert(k, lambda *r: sc._status(k, *r, "Storage: full", "warn", look=MO.roll_look(f - ROLL[0])))
        return
    if f < ROLL[0]:
        t = ease((f - ST[8]) / 4.0)
        w, h = P_["full"][0] + (P_["in1"][0] - P_["full"][0]) * t, P_["full"][1] + (P_["in1"][1] - P_["full"][1]) * t
        window_shot(k, "tickle", w, h, page=True)
        if ST[8] + 2 <= f < ST[8] + 18:
            sfx(k, "ah…", 150, 250, 64, rot=-0.08)
        return
    t = ease((f - ROLL[1]) / 4.0)
    w, h = P_["in1"][0] + (P_["in2"][0] - P_["in1"][0]) * t, P_["in1"][1] + (P_["in2"][1] - P_["in1"][1]) * t
    window_shot(k, "tickle", w, h, page=True, lift=ease((f - ROLL[1] - 2) / 10.0))
    if ROLL[1] + 2 <= f:
        sfx(k, "ah…", 170, 230, 70, rot=-0.06)


BARS = (bar1, bar2, bar3, bar4, bar5, bar6, bar7, bar8, bar9)


def frame(k, f):
    f %= N
    _G[0] = f
    cuts = set(ST) | {150, ST[6] + 14, ROLL[0], ROLL[1]}
    hands_lr.frame(cut=f in cuts)                         # a new shot: no jump is checked across it
    i = max(j for j, s in enumerate(ST) if s <= f)
    k.c.set_source_rgb(1, 1, 1); k.c.paint()
    BARS[i](k, f)


def sheet(out, step=8):
    fs = list(range(0, N, step))
    tw, th, cols = 135, 240, 14
    rows = (len(fs) + cols - 1) // cols
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, cols * tw, rows * (th + 16))
    c = cairo.Context(surf); c.set_source_rgb(1, 1, 1); c.paint()
    for n, f in enumerate(fs):
        x, y = (n % cols) * tw, (n // cols) * (th + 16)
        c.save(); c.translate(x, y + 16); c.rectangle(0, 0, tw, th); c.clip(); c.scale(tw / 540.0, th / 960.0)
        frame(kit.Ctx(c, (f // 4) % 3), f); c.restore()
        c.set_source_rgb(0, 0, 0); c.select_font_face("Inter"); c.set_font_size(10)
        bar = max(j for j, s in enumerate(ST) if s <= f) + 1
        c.move_to(x + 3, y + 12); c.show_text("%d · b%d" % (f, bar))
    surf.write_to_png(out)


if __name__ == "__main__":
    sheet(sys.argv[1])
    print("hand faults:", hands_lr.check()[:8], "arm faults:", [a for a in hands_lr.check_arms()][:8])
