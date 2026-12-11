"""Saved to Cloud loop, cut 2 (shot list v1, Tomas 10 Dec "taip"): 22 shots on the same 560 frames. The sneeze first,
big; then what it did; then why. The pink page carries the cuts; the chaos moves, the people do not.
Drawing is stc_loop's (rigs, set, hands, bubbles); this file is the cut and the new motion.
Usage: python3 stc_cut2.py SHEET.png      (first, middle and last frame of every shot, 270 px; no video)"""
import contextlib
import json
import math
import os
import sys
import cairo
import kit
import stc_loop as L
import stc_timing as T
import stc_board6 as B6                                   # the board's cameras (Pam whole in the OTS and at the door)
import stc_open as OP
import stc_motion as MO
import stc_canon as sc
import stc_set as S
import stc_board as B
import pt_loop as P
import pt_room as R
import canon_hands
import hands_lr
from stc_horns import horns
from kit import sfx

N, F = 560, 1 / 30.0
ease, clamp = L.ease, L.clamp
T.LINES = [("LAPTOP", "Bless you.", 25 * F, 0.90),
           ("PAM", "Nice. Shared.", 54 * F, 1.05),
           ("DON", "Nice. Shared.", 236 * F, 0.95),
           ("DON", "Everything backed up?", 264 * F, 1.20),
           ("LAPTOP", "Saved to cloud.", 348 * F, 1.30),
           ("LAPTOP", "Storage: full.", 440 * F, 1.25),
           ("RUSH", "Don't sneeze.", 474 * F, 0.78)]
try:
    L._LIPS = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "stc_lips2.json")))
except FileNotFoundError:
    L._LIPS = {}
_on = L.on
_REAL = [0]
L.on = lambda f_, line: _on(_REAL[0], line)               # the reused bars are given their own frame numbers


def lerp(a, b, t):
    return a + (b - a) * t


def sheet_of(k, x, y, rot, s, pink=False):
    c = k.c
    c.save(); c.translate(x, y); c.rotate(rot)
    if pink:
        sc.private_file(k, 0, 0, 69 * s, 71 * s)
    else:
        L.papers(k, [(0, 0, 0)], s, alpha=0.92)
    c.restore()


def gust(k, f, lanes, speed=46, s=0.6, seed=0, direction=1):
    """Pages flying level through the frame (the sneeze came in by the window: nothing falls from the ceiling)."""
    for i, y in enumerate(lanes):
        ph = (i * 197 + seed * 61) % 760
        x = ((f * speed * (0.85 + 0.07 * (i % 4)) + ph) % 760) - 110
        if direction < 0:
            x = 540 - x
        sheet_of(k, x, y + 10 * math.sin(f * 0.5 + i), 0.25 * math.sin(f * 0.35 + i * 2.1), s)


# ------------------------------------------------------------------ 1  ACHOO, the page on the lens (0-20)
def s1(k, f, d):
    t = ease((d - 15) / 12.0)
    OP.frame(k, d, page_shift=(40 * t, 240 * t * t, 0.25 * t))


# ------------------------------------------------------------------ 2  the gust comes in by the window (21-41)
def s2(k, f, d):
    L.window_shot(k, "sniff", 1.04, 0.98, page=False)
    wx, wy = L.WIN_CLOUD[0], L.WIN_CLOUD[1]
    for i in range(7):
        t = (d / 16.0 + i * 0.17) % 1.25
        sheet_of(k, lerp(wx + 20, 640, t), lerp(wy + 10, 250 + i * 95, t) , 0.5 * math.sin(d * 0.4 + i), lerp(0.22, 0.85, min(1, t)))
    t = clamp(d / 19.0)                                    # the pink one: out of the window, across, gone at the right
    sheet_of(k, lerp(wx + 30, 620, t), lerp(wy + 20, 470, t) - 40 * math.sin(t * math.pi), 0.3 + 1.1 * t, lerp(0.35, 1.25, t), pink=True)
    if L.on(f, ("LAPTOP", "Bless you.")):
        L.say(k, "Bless you.", None, name="LAPTOP")


# ------------------------------------------------------------------ 3, 5, 14, 16  the laptop, close
def lap_cu(line, kind, look=lambda d: (0, 0), button=False, after=None):
    def shot(k, f, d):
        def screen(*r):
            if button:
                sc.ui_button(k, *r)
            else:
                sc._status(k, *r, line, kind, look=look(d))
        P._lap_insert(k, screen)
        if after:
            after(k, f, d)
    return shot


def s16_after(k, f, d):
    if d >= 7:                                             # the first page rising into the frame
        t = (d - 7) / 6.0
        k.c.save(); k.c.rectangle(0, 0, 540, 356); k.c.clip()   # up from behind the lid: never over its face
        sheet_of(k, 330, lerp(430, 250, t), 0.2 + 0.3 * t, 1.0)
        k.c.restore()


# ------------------------------------------------------------------ 4  Pam in the gust (56-83)
CAM4 = (710.7, 256.4, 3.74)


def pam_desk(k, f, cam, look, status, speak, behind_extra=()):
    got = {}

    def pam(kk):
        got["o"] = L.pam_talk(kk, *P.PAM_W, face="stare", look=look, speak=speak)
    lap = P._laptop_world(lambda kk, *r: sc._status(kk, *r, status, "ok"))
    P.stage(k, cam, behind=[pam] + list(behind_extra), on_desk=[lap], pam=False)
    hx, hy = L.scr(cam, *got["o"]["head"])
    return hx, hy, 50 * P.PAM_W[2] * cam[2]


def s4(k, f, d):
    t = ease((d - 5) / 14.0)                               # only her eyes move, slowly, to the screen
    hx, hy, r = pam_desk(k, f, CAM4, (0.9 * t, 0.6 * t), "Shared: everyone", True)
    lanes = [y for y in (50, 120, 190, 260, 325) if y < hy - 1.45 * r] + [935]   # over her head and along the floor: none
    gust(k, f, lanes, s=0.8)                                # across her, her hands or the laptop's face
    if L.on(f, ("PAM", "Nice. Shared.")):
        L.say(k, "Nice. Shared.", (hx, hy, r), key="pam4")


# ------------------------------------------------------------------ 6  her hand, too late (98-125)
def s6(k, f, d):
    L.bar4(k, L.ST[3] + d)
    t = clamp(d / 21.0)                                    # over her head, down past her hand, into his door
    x = lerp(-50, 470, t)
    y = 250 + 215 * ease((t - 0.25) / 0.5)                # over her head, not on it (cold test 10 Dec: "a hat")
    if x < 462:
        k.c.save(); k.c.rectangle(-100, 0, 562, 960); k.c.clip()
        sheet_of(k, x, y, 0.4 + 5.0 * t, lerp(0.75, 0.55, t), pink=True)
        k.c.restore()


# ------------------------------------------------------------------ 7-11  Don's office: the horns are on his desk
# (plan 10 Dec, after the cold test read the horns as magic; put-on pair test passed with both viewers, Tomas: "tinka").
# The horns stand on the desk beside where the page lands; he picks them up (one fist, the band's near end), holds them
# out to his side (pose 1 of the pair), cut, they are on (pose 2). Pam's palms on the glass and her hand from the edge
# are out.
PAGE = (85,) + B6.PAGE_ON_DESK[1:]                        # the page lands left of the horns: the doodle beside them
GLASS_X = 236
S5 = L.S5
GRAB = (245, 660)                                          # his fist on the band's near end, the band's ends on the top
HORN_OFF = (-52, 16)                                       # the band's centre from the fist, his units (pair test, mirrored)
SHOW = (-100, -232)                                         # pose 1: the band out to his side, horns outside his outline
WAY = (250, 622)                                          # the hand's way point above the desk's back edge
ELBOW_BLEND = [7, 6]                                       # from frame d, over n frames
DIP = 80                                                   # he bends to reach the top (reach: shoulder -244, 2 x 48)
REACH_BOX = (200, 652, 280, 705)                           # where his arm shows over the desk top (left of his body)
DESK_HORNS = [None]                                        # (cx, cy, shadow) drawn on the desk this frame, or None
DON_OVER_DESK = [None]
DESK_PAGE = [None]                                         # the page drawn on the desk before the horns (they stand nearer)                                     # actor drawn after the desk, clipped to the desk's back edge


def horns_at_fist(fx, fy):
    return fx + HORN_OFF[0] * S5, fy + HORN_OFF[1] * S5


def _desk_layer(orig):
    def photo22(k, *a, **kw):
        c = k.c
        if DESK_PAGE[0]:
            px, py, rot, s_ = DESK_PAGE[0]
            c.save(); c.translate(px, py); c.scale(1.0, 0.62); sc.page(k, 0, 0, rot=rot, s=s_); c.restore()
        if DESK_HORNS[0]:
            cx, cy, shadow = DESK_HORNS[0]
            if shadow:                                     # stc_horns_rest.on_desk's contact shadow
                c.set_source_rgba(0, 0, 0, 0.22)
                c.save(); c.translate(cx + 3 * S5, cy - 16 * S5 + 2 * S5); c.scale(58 * S5, 5 * S5)
                c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.fill()
            horns(k, (cx, cy), S5)                         # the object first, his fingers over it
        if DON_OVER_DESK[0]:
            x0, y0, x1, y1 = REACH_BOX
            c.save(); c.new_path()
            c.rectangle(-100, -100, 740, 100 + s8_top()); c.rectangle(x0, y0 - 1, x1 - x0, y1 - y0 + 1); c.clip()
            DON_OVER_DESK[0](k)
            c.restore()
            import hands_lr as _hl
            _hl.figure()                                   # the photo's little Don is his own figure
        c.save(); c.translate(PHOTO_DX[0], 0)              # grill 10 Dec, 2/5 A: the gold frame in front of his middle,
        out = orig(k, *a, **kw)                            # not where his left hand hangs ("he has no arms")
        c.restore()
        return out
    return photo22


def s8_top():
    import da_s8
    return da_s8.DESK_TOP_Y


S.dl.photo22 = _desk_layer(S.dl.photo22)

import hands_v7 as _h7                                     # hand attempt v7: one outline at the wrist joint
_h7.enable()
import rv_hands as _rvh                                    # the canon's arm (rules, "The arm": TAPER, episode 16): one
kit.ARM_FN[0] = _rvh.arm_tapered                           # cut-out, w + 3 at the shoulder to w - 4 at the wrist, so the
                                                           # sleeve is no wider than the wrist and no second outline runs
                                                           # beside it (Tomas 10 Dec, "dvigubi riešai")

_don_block = L.dv.don


def _don_cuffs(*a, **kw):
    """Don's two trouser legs and two shoes (don_v4 legs="cuffs", the Blueprint leg canon) in this cut: the shipped
    block read as "a beige box, no feet" (cold tests 10 Dec, three viewers of four). The legs table's `stand` row:
    the figure's own legs, no new drawing."""
    kw.setdefault("legs", DON_LEGS[0])
    return _don_block(*a, **kw)


DON_LEGS = ["cuffs"]
L.dv.don = _don_cuffs


def _chair_behind_him(orig):
    """His chair's back sits behind him, not out at his left: his arm out to that side read as coming from behind the
    chair, "too long" (cold test 10 Dec, both viewers)."""
    def chair(k, x, y, *a, **kw):
        if x == 336:                                       # third cold test: variant L's back over the desk read as "a
            kw["variant"] = CHAIR_V[0]                      # black box, a printer"; A's tufted back reads as a chair
        return orig(k, x + CHAIR_DX[0] if x == 336 else x, y, *a, **kw)
    return chair


CHAIR_DX = [34]
CHAIR_V = ["A"]
PHOTO_DX = [65]
import da_s8 as _s8
_s8.chair = _chair_behind_him(_s8.chair)


def desk_horns():
    """The horns standing on the desk (stc_horns_rest: the ends on the top), where he will grab them."""
    cx, cy = horns_at_fist(*GRAB)
    DESK_HORNS[0] = (cx, cy, True)


def pam_far(x, bob=0.0, look=(0.8, 0.4)):
    def pam(kk):
        hands_lr.figure()
        with canon_hands.people():
            L.pm.pam(kk, x, 585 + bob, 0.80, "stand", "stare", look=look)
    return pam


def office(k, drop, with_horns, chin=0.0, far=None, page=PAGE):
    got = {}

    def don(kk):
        hands_lr.figure()
        with canon_hands.people(), B6.don_as(chin=chin, with_horns=with_horns):
            code = L.lip("DON") if L.on(0, ("DON", "Nice. Shared.")) else ""
            face = "grin" if with_horns and not code else "neutral"   # third cold test (all six viewers): the small "o"
            got["o"] = L.dv.don(kk, L.X5, L.F5 + drop, L.S5, "stand", face, look=(0.0, 0.1))   # said nothing; he grins
            if code:
                kk.c.save(); kk.c.translate(*got["o"]["head"]); kk.c.scale(L.S5, L.S5)
                my = 4 + 28                                # cold test 10 Dec: the big open mouth under the horns read as
                kk.c.translate(0, my); kk.c.scale(MOUTH_S, MOUTH_S); kk.c.translate(0, -my)   # shock: smaller
                L.im.don_mouth(kk, (0, 0), code); kk.c.restore()
    DESK_PAGE[0] = page
    S.don_office(k, page=None, actor=don if drop is not None else None, far=far)
    return got["o"]["head"] if got else None


def s7(k, f, d):
    """The page in and down in one beat, beside the horns on his desk; behind the glass she runs in after it."""
    t = clamp(d / 13.0)
    run = ease(d / 15.0)
    bob = 6 * abs(math.sin(d * 0.9)) * (1 - run)
    desk_horns()
    S.don_office(k, far=pam_far(lerp(52, GLASS_X, run), bob, look=(0.9, 0.7)))
    c = k.c
    x = -60 + (PAGE[0] + 60) * ease(t)
    y = 260 + (618 - 260) * (t ** 1.6) - 40 * math.sin(t * math.pi)
    sq = 1.0 - 0.25 * ease((t - 0.7) / 0.3)
    rot = 0.9 * (1 - t) - 0.16 * t + 0.15 * math.sin(t * 9) * (1 - t)
    slip = 6 * ease((d - 15) / 4.0)                        # it lies down, then slips once more
    c.save(); c.translate(x + slip, y); c.scale(1.0, sq); c.rotate(rot)
    if t < 0.35:
        sc.private_file(k, 0, 0, 46, 71)
    else:
        sc.page(k, 0, 0, s=0.29)
    c.restore()
    if t > 0.6:                                            # the horns stand on the desk, nearer than the page lying
        cx, cy = horns_at_fist(*GRAB)                       # down: they stay over it (it hid one horn)
        horns(k, (cx, cy), S5)


def s8(k, f, d):
    L.bar3(k, 150 + min(d, 10))


def s9(k, f, d):
    z = 1.0 + 0.05 * d / 27.0                              # a slow push-in
    c = k.c
    desk_horns()
    c.save(); c.translate(8, 430); c.scale(z, z); c.translate(-8, -430)   # the page's left edge stays in frame
    with B6.don_as(chin=ease(d / 12.0)):
        L.bar5(k, L.ST[4] + min(d, 11))
    c.restore()


def _units(sx, sy, drop):
    """The target in his units, kept within 90 of his shoulder: the elbow's inner angle stays under 145 (gate FOLD)."""
    ux, uy = (sx - L.X5) / S5, (sy - L.F5 - drop) / S5
    shx, shy = -40, -300 * kit.PEOPLE["DON"]["h"] + 92
    dx, dy = ux - shx, uy - shy
    r = math.hypot(dx, dy)
    if r > 90:
        ux, uy = shx + dx * 90 / r, shy + dy * 90 / r
    return ux, uy


def s10(k, f, d):
    """He looks down at the horns, bends, grabs the band's near end, comes up and holds them out to his side (pair
    test, drawing 1). She stays at the glass, hands down."""
    import stc_horns_on as O
    if PICK_MODE[0] == "A":
        return s10_cut(k, f, d, O)
    hang = (L.X5 - 53 * S5, L.F5 - 148 * S5)               # his screen-left hand hanging, at drop 0
    show = (L.X5 + SHOW[0] * S5, L.F5 + SHOW[1] * S5)
    if d < 5:
        drop, fist, grip = 0.0, None, False
    elif d < 13:
        t = ease((d - 5) / 8.0)
        drop = DIP * ease((d - 5) / 4.0)                    # he bends first; the hand then has the reach
        if d < 9:                                          # over the desk's back edge and left of the photo first (it
            u = ease((d - 5) / 4.0)                        # went behind the photo: no hand for 5 frames), then down
            fist = (lerp(hang[0], WAY[0], u), lerp(hang[1] + drop * 0.5, WAY[1], u))
        else:
            u = ease((d - 9) / 4.0)
            fist = (lerp(WAY[0], GRAB[0], u), lerp(WAY[1], GRAB[1], u))
        grip = d >= 12
    elif d < 15:
        drop, fist, grip = DIP, GRAB, True
    elif d < 25:
        t = ease((d - 15) / 10.0)
        drop = DIP * (1 - t)
        fist = (lerp(GRAB[0], show[0], t), lerp(GRAB[1], show[1], t)); grip = True
    else:
        drop, fist, grip = 0.0, show, True
    look = (-0.8, 0.7) if d < 15 else ((-0.8, -0.1) if d >= 22 else (-0.8, 0.3))
    chin = 0.4 * ease((d - 27) / 6.0)
    if grip:
        cx, cy = horns_at_fist(*fist)
        DESK_HORNS[0] = (cx, cy, fist == GRAB)
    else:
        desk_horns()

    def don(kk):
        hands_lr.figure()
        name = "stand"
        if fist:
            tgt = _units(fist[0], fist[1], drop)
            low = O.pose("_pick_low", tgt, None)
            O.ELBOW_OUT[0] = True                          # reaching out and down, the elbow goes out (gate TUCK); it
            out = O.pose("_pick_out", tgt, None)           # comes back under as the hand gets to the band: the two
            O.ELBOW_OUT[0] = False                         # solutions' angles blended, the bones never stretched
            w = ease((d - ELBOW_BLEND[0]) / ELBOW_BLEND[1])
            name = L.mix_pose(out, low, w, "_pick")
        with canon_hands.people(left="fist" if grip else "quiet", right="quiet"), B6.don_as(chin=chin):
            L.dv.don(kk, L.X5, L.F5 + drop, S5, name, "neutral", look=look)
    DON_OVER_DESK[0] = don
    DESK_PAGE[0] = PAGE
    S.don_office(k, far=pam_far(GLASS_X, look=(0.9, 0.5)))


PICK_MODE = ["A"]                                          # A: a cut from the horns on the desk to them in his fist
CUT_AT = 8
MOUTH_S = 0.6
LOOK_HAND = (-72, -165)
LIFT = [12]                                                # 12: more and the forearm crosses level (the thumb flips)


def s10_cut(k, f, d, O):
    """Option A: he looks down at the horns on the desk (8 frames); cut: he holds them out to his side, his fist
    coming up the last bit (pair test, drawing 1). No reach over the desk."""
    if d < CUT_AT:
        desk_horns()

        def don(kk):
            hands_lr.figure()
            name = O.pose("_by_desk", LOOK_HAND, None)     # his left hand just left of the photo (it hid behind it)
            with canon_hands.people():
                L.dv.don(kk, L.X5, L.F5, S5, name, "neutral", look=(-0.8, 0.7))
        DON_OVER_DESK[0] = don
    else:
        t = ease((d - CUT_AT) / 8.0)
        fx = L.X5 + SHOW[0] * S5
        fy = L.F5 + (SHOW[1] + LIFT[0] * (1 - t)) * S5      # the last bit of the lift
        cx, cy = horns_at_fist(fx, fy)
        DESK_HORNS[0] = (cx, cy, False)
        chin = 0.4 * ease((d - 27) / 6.0)

        def don(kk):
            hands_lr.figure()
            name = O.pose("_pick", _units(fx, fy, 0), None)
            with canon_hands.people(left="fist", right="quiet"), B6.don_as(chin=chin):
                L.dv.don(kk, L.X5, L.F5, S5, name, "neutral", look=(-0.8, -0.1))
        DON_OVER_DESK[0] = don
    DESK_PAGE[0] = PAGE
    S.don_office(k, far=pam_far(GLASS_X, look=(0.9, 0.5)))


def s11(k, f, d):
    """Cut: the horns are on (pair test, drawing 2). Arms down, chin up, a small pleased bounce."""
    over = -10 * math.sin(clamp(d / 8.0) * math.pi)
    z, cx, cy = 1.18, 60, 520                    # the page on the desk stays inside the frame's left edge
    c = k.c
    c.save(); c.translate(cx, cy); c.scale(z, z); c.translate(-cx, -cy)
    hx, hy = office(k, over, True, chin=1.0, far=pam_far(GLASS_X, look=(0.9, 0.5)))
    c.restore()
    if L.on(f, ("DON", "Nice. Shared.")):
        x, y, r = cx + (hx - cx) * z, cy + (hy - cy) * z, 50 * L.S5 * z
        L.say(k, "Nice. Shared.", (x, y, r), above=(x, y - 2.3 * r), key="don11")


# ------------------------------------------------------------------ 12, 13  the question; RUSH sees the horns
def door(k, f, cam, rush_look, line):
    don_at = P.to_screen(cam, *P.DON_DOOR)
    run_at = P.to_screen(cam, L.RUN_X, 452, 0.60)
    pant = 5.0 * abs(math.sin(f / 30.0 * math.pi * 2.2))      # out of breath: his shoulders rise and fall
    got = {}

    def don(kk):
        R.contact(kk, don_at[0], don_at[1] + 2, 34 * cam[2])
        hands_lr.figure()
        s_ = 0.60 * cam[2]
        with canon_hands.people():
            o = L.dv.don(kk, don_at[0], don_at[1], s_, "stand", "neutral", look=(-1, 0))
        code = L.lip("DON") if (line and L.on(f, ("DON", "Everything backed up?"))) else ""
        if code:
            kk.c.save(); kk.c.translate(*o["head"]); kk.c.scale(s_, s_); L.im.don_mouth(kk, (0, 0), code); kk.c.restore()
        horns(kk, o["head"], s_)
        got["don"] = o

    def rush(kk):
        X, F_, S_ = run_at
        R.contact(kk, X, F_ + 2, 30 * S_ / 0.6)
        hands_lr.figure()
        with canon_hands.people():
            got["rush"] = L.rv.rush(kk, X, F_ + pant * 0.3, S_, "stand", "neutral", look=rush_look)
    P.stage(k, cam, on_desk=[B.LAP_IDLE], front=[don, rush], pam_face="stare", pam_look=(0.6, 0.6))
    if line and L.on(f, ("DON", "Everything backed up?")):
        x, y = got["don"]["head"]; r = 50 * 0.60 * cam[2]
        rx, ry = got["rush"]["head"]
        L.say(k, "Everything backed up?", (x, y, r), others=[(rx, ry, 50 * run_at[2])], above=(x, y - 2.35 * r), key="don12")
    return got


def s12(k, f, d):
    """RUSH already beside Don, out of breath (Tomas 10 Dec: the run off, A). He arrives by the cut; his breathing
    and his eyes going up to the horns move the shot."""
    door(k, f, B.CAM_RUN, (1, -0.2) if d < 16 else (1, -0.9), True)


def s13(k, f, d):
    if "y" not in _RUSH:                                    # his head's height in the room, from the shot before
        n_, m_, fr, ix = len(hands_lr.LOG), len(hands_lr.ARMS), hands_lr._FRAME[0], hands_lr._IDX[0]
        g = door(kit.Ctx(cairo.Context(cairo.ImageSurface(cairo.FORMAT_RGB24, 8, 8)), 0), 0, B.CAM_RUN, (1, 0), False)
        del hands_lr.LOG[n_:]; del hands_lr.ARMS[m_:]; hands_lr._FRAME[0] = fr; hands_lr._IDX[0] = ix
        _RUSH["y"] = B.CAM_RUN[1] + (g["rush"]["head"][1] - 480) / B.CAM_RUN[2]
    z = 5.6                                                # him alone: Pam and Don are whole or out, never cut
    cam = (L.RUN_X - 4, _RUSH["y"] + 10, z)
    look = (1, -0.9) if d < 8 else (-0.7, 0.3)             # at the horns; away. Nothing on his face.
    door(k, f, cam, look, False)


# ------------------------------------------------------------------ 15  the finger, the press (322-349)
PRESS = 336
_RUSH = {}


def s15(k, f, d):
    a = 0.55 + 0.45 * ease(d / 7.0)
    pressed = f >= PRESS
    down = 1.0 if pressed else 0.0

    def screen(*r):
        sc.ui_button(k, *r, pressed=pressed, look=(0.6, 0.8))

    def hand(sx, sy, sw, sh, s_):
        bx, by, bw, bh = sx + sc.CARD[0] * s_, sy + sh - sc.CARD[1] * s_ + 6 * s_, sw - 2 * sc.CARD[0] * s_, sc.CARD[2] * s_
        tx, ty = bx + bw * 0.24, by + bh * 0.55 + 12
        return tx - (1 - a) * 6 + (1 - down) * 1.6, ty - (1 - a) * 12 + (1 - down) * 3.2, "point_t"    # over it, then on it:
        # v2, cold test 10 Dec ("his arm stretches across the whole desk, rubbery"): it started below the desk's edge and
        # came up; now it hovers just over the button and comes down onto it
    B.ots(k, screen, hand, face="neutral")
    if PRESS <= f < PRESS + 8:
        sfx(k, "CLICK.", 120, 560, 50, rot=-0.08)


# ------------------------------------------------------------------ 17  the pages leave the laptop (364-391)
CAM17 = (716, 250, 3.0)


def s17(k, f, d):
    t = ease((d - 4) / 14.0)
    hx, hy, r = pam_desk(k, f, CAM17, (lerp(0.8, -0.9, t), lerp(0.5, -0.7, t)), "Saved to cloud", False)
    lx, ly = L.scr(CAM17, P.LAP_W[0] + 26, P.LAP_W[1] - 40)
    top = hy - 2.0 * r
    for i in range(6):                                     # up out of the screen, over her head, out at the left
        u = (d / 17.0 - i * 0.16)
        if 0 <= u <= 1.15:
            x = (1 - u) ** 2 * lx + 2 * (1 - u) * u * lx + u * u * -90
            y = (1 - u) ** 2 * ly + 2 * (1 - u) * u * (top - 60) + u * u * top
            sheet_of(k, x, y, 0.3 * math.sin(d * 0.4 + i), lerp(0.5, 0.85, min(1, u)))


# ------------------------------------------------------------------ 18, 19  out of the window; into the Cloud
def s18(k, f, d):
    L.window_shot(k, "full", 1.0 + 0.18 * ease(d / 27.0), 1.0, page=False)
    wx, wy = L.WIN_CLOUD[0], L.WIN_CLOUD[1]
    for i in range(7):
        u = d / 19.0 - i * 0.12
        if 0 <= u < 1.0:
            sheet_of(k, lerp(640, wx + 10, u), lerp(260 + i * 80, wy + 10, u), 0.5 * math.sin(d * 0.4 + i), lerp(0.85, 0.18, u))


HELD = ((92, 360, -0.6), (452, 330, 0.7), (180, 520, 2.6), (400, 540, -2.4), (270, 250, 0.1))


def cloud_full(k, puff, arrive=1.0, nose=False, tw=0.0):
    def held(kk):
        pts = [(lerp(270, x, arrive), lerp(880, y, arrive), r * arrive) for x, y, r in HELD]
        L.papers(kk, pts, 0.8, alpha=0.9)
    S.outside(k, "full", puff, page=True, inside=held)
    if nose:                                               # one sheet between its puffs, its corner on its nose
        sheet_of(k, 264 + tw, 368 + abs(tw), 0.78, 0.62)


def s19(k, f, d):
    cloud_full(k, 1.18 + 0.13 * ease(d / 12.0), arrive=ease(d / 11.0))


# ------------------------------------------------------------------ 20  full (434-475)
def s20(k, f, d):
    z = 1.0 + 0.03 * d / 41.0
    c = k.c
    c.save(); c.translate(270, 420); c.scale(z, z); c.translate(-270, -420)
    tw = 2.5 * math.sin(d * 1.6) if d > 32 else 0.0        # its nose twitches at the end
    cloud_full(k, 1.31 + 0.02 * math.sin(d * 0.2), nose=True, tw=tw)
    c.restore()
    if L.on(f, ("LAPTOP", "Storage: full.")):
        L.say(k, "Storage: full.", None, name="LAPTOP")


# ------------------------------------------------------------------ 21  at the window: "Don't sneeze." (476-503)
CAM21 = (-192, 300, 1.45)                              # grill 10 Dec: both whole; the next room's glass (world x 10+)
RUSH21, PAM21 = -150, -66                               # out of the frame (third cold test: "a second window cut off")


def s21(k, f, d):
    c = k.c
    got = {}

    def inside(kk):
        x, y, w, h = S.WIN
        kk.c.set_source_rgb(*sc.SKY); kk.c.rectangle(x, y, w, h); kk.c.fill()
        cx, cy, cw = S.CLOUD_IN
        sc.cloud(kk, cx, cy, cw, "full", puff=1.3, page=True, seed=62)
    c.save(); R.view(c, *CAM21)
    S.room(k, inside=inside)
    R.contact(k, RUSH21, 454, 30); R.contact(k, PAM21, 454, 28)
    hands_lr.figure()
    with canon_hands.people():
        o = L.rv.rush(k, RUSH21, 452, 0.60, "stand", "neutral", look=(-1, -0.8))
        code = L.lip("RUSH") if L.on(f, ("RUSH", "Don't sneeze.")) else ""
    hands_lr.figure()
    with canon_hands.people():
        L.pm.pam(k, PAM21, 452, 0.62, "stand", "stare", look=(0, 0.2))
    c.restore()
    if L.on(f, ("RUSH", "Don't sneeze.")):
        hx, hy = L.scr(CAM21, *o["head"])
        L.say(k, "Don't sneeze.", (hx, hy, 50 * 0.60 * CAM21[2]), key="rush21")


# ------------------------------------------------------------------ 22  ah... ah... -> frame 0 (504-559)
def s22(k, f, d):
    OP.frame(k, f - N)


SHOTS = [(0, s1), (21, s2), (42, lap_cu("Bless you.", "plain", look=lambda d: (lerp(-1, 1, ease(d / 11.0)), -0.3))),
         (56, s4), (84, lap_cu("Shared: everyone", "ok")), (98, s6), (126, s7), (147, s8), (161, s9), (189, s10),
         (224, s11), (266, s12), (294, s13), (308, lap_cu("", "", button=True)), (322, s15),
         (350, lap_cu("Saved to cloud", "ok", after=s16_after)), (364, s17), (392, s18), (420, s19), (434, s20),
         (476, s21), (504, s22)]
STARTS = [a for a, _ in SHOTS]


def frame(k, f):
    f %= N
    L._G[0] = f; _REAL[0] = f
    hands_lr.frame(cut=f in STARTS)
    DESK_HORNS[0] = None; DON_OVER_DESK[0] = None; DESK_PAGE[0] = None
    i = max(j for j, a in enumerate(STARTS) if a <= f)
    k.c.set_source_rgb(1, 1, 1); k.c.paint()
    SHOTS[i][1](k, f, f - STARTS[i])


def sheet(out, w=270):
    cols = 9
    ends = STARTS[1:] + [N]
    tiles = [(i, f) for i, (a, b) in enumerate(zip(STARTS, ends)) for f in (a, (a + b - 1) // 2, b - 1)]
    rows = (len(tiles) + cols - 1) // cols
    h = w * 16 // 9
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, cols * (w + 6), rows * (h + 22))
    c = cairo.Context(surf); c.set_source_rgb(1, 1, 1); c.paint()
    for n, (i, f) in enumerate(tiles):
        x, y = (n % cols) * (w + 6), (n // cols) * (h + 22)
        c.save(); c.translate(x, y + 18); c.rectangle(0, 0, w, h); c.clip(); c.scale(w / 540.0, w / 540.0)
        frame(kit.Ctx(c, (f // 4) % 3), f); c.restore()
        c.set_source_rgb(0, 0, 0); c.select_font_face("Inter", 0, 1); c.set_font_size(12)
        c.move_to(x + 3, y + 13); c.show_text("shot %d · f %d" % (i + 1, f))
    surf.write_to_png(out)


if __name__ == "__main__":
    sheet(sys.argv[1])
