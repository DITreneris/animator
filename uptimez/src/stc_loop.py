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


def bar4(k, f):
    t = clamp((f - ST[3] - 6) / 5.0)                       # her hand goes out in 5 frames, then nothing moves

    def pam(kk):
        kit.ARM_POSES["stc_reach_r"] = (-8, 0, 38, 52)      # out low across the desk: bent (FOLD 74-145), and under
                                                            # 40 degrees, past which the canon hand turns into a left one
        pam_talk(kk, *P.PAM_W, mix_pose("stand", "stc_reach_r", t, "_pam4"), "stare", look=(1, 0))
    P.stage(k, B.CAM_DOOR, behind=[pam], on_desk=[B.LAP_IDLE], pam=False)


# ------------------------------------------------------------------ 5  Nice. Shared. (224-307)
def bar5(k, f):
    d = f - ST[4]
    look = (0.9, -0.5) if d < 14 else ((-1.0, 0.0) if d < 39 else (0.0, 0.1))   # page; Pam; us, for the line
    held = {}

    def don(kk):
        hands_lr.figure()
        with canon_hands.people(right="grab"):
            kit.ARM_POSES["stc_hold"] = (-14, 40, 150, 38)      # hold_up bent: straight up fails FOLD
            o = dv.don(kk, 300, 960, 1.6, "stc_hold", "neutral", look=look)    # 80 lower than the board: room over his scalp for the box under the app's top zone
        held["o"] = o
        code = lip("DON") if on(f, ("DON", "Nice. Shared.")) else ""
        if code:
            kk.c.save(); kk.c.translate(*o["head"]); kk.c.scale(1.6, 1.6); im.don_mouth(kk, (0, 0), code); kk.c.restore()

    def pam(kk):
        kit.ARM_POSES["stc_reach_l"] = (-72, -40, 8, 0)
        hands_lr.figure()
        with canon_hands.people(left="quiet"):
            pm.pam(kk, 150, 585, 0.80, "stc_reach_l", "stare", look=(0.8, 0.4))
    S.don_office(k, actor=don, far=pam)
    hx, hy = held["o"]["hands"][1]
    don_holds_page(k, hx, hy, 1.6)
    if on(f, ("DON", "Nice. Shared.")):
        x, y = held["o"]["head"]
        r = 50 * 1.6
        say(k, "Nice. Shared.", (x, y, r), others=[(150, 372, 40)], above=(x, y - 0.98 * r),
            avoid=[(hx, hy - 60, hx + 130, hy + 90), (30, 300, 230, 470)], key="don5")   # the page; Pam behind the glass


def don_holds_page(k, hx, hy, s_):
    """The canon row for a sheet: `clutch` on its side edge (rules-hands-and-phones, "Holding an edge"), drawn the
    canon way: the page first with its left edge in the hand, then the clutch again on top at the rig's hand, turned
    to his real forearm (noir2_cast.clutch_to, 8 Dec), thumb under the edge on his body's side. The page sits beside
    the hand, not over it, so his forearm is seen going into the hand (lesson 150: a sheet that hides the wrist
    turns the hand into a stamp)."""
    import noir2_cast as nc
    el = [a for a in hands_lr.ARMS if a[0] == hands_lr._FRAME[0]][-1]  # his right arm, drawn last: (frame, sh, elbow, hand)
    c = k.c
    ex, ey = c.device_to_user(*el[2]); wx, wy = c.device_to_user(*el[3])
    d_ = (wx - ex, wy - ey)
    ps = 0.28
    pw = 460 * ps
    sc.page(k, hx + pw / 2 - 6 * s_, hy - 4 * s_, rot=0.03, s=ps)
    nc.clutch_to(k, hx, hy, 17 * s_, d_, 1, kit.PEOPLE["DON"]["skin"])


# ------------------------------------------------------------------ 6  backing up (308-363)
def bar6(k, f):
    cam = B.CAM_RUN
    don_at = P.to_screen(cam, *P.DON_DOOR)
    run_at = P.to_screen(cam, 768, 452, 0.60)
    pant = 3.0 * abs(math.sin((f - ST[5]) / 30.0 * math.pi * 2.2))
    got = {}

    def don(kk):
        R.contact(kk, don_at[0], don_at[1] + 2, 34 * 2.2)
        hands_lr.figure()
        with canon_hands.people():
            o = dv.don(kk, don_at[0], don_at[1], 0.60 * 2.2, "stand", "neutral", look=(-1, 0))
        got["don"] = o
        code = lip("DON") if on(f, ("DON", "Everything backed up?")) else ""
        if code:
            s_ = 0.60 * 2.2
            kk.c.save(); kk.c.translate(*o["head"]); kk.c.scale(s_, s_); im.don_mouth(kk, (0, 0), code); kk.c.restore()

    def rush(kk):
        X, F_, S_ = run_at
        R.contact(kk, X, F_ + 2, 30 * S_ / 0.6)
        hands_lr.figure()
        with canon_hands.people(right="fist"):
            o = rv.rush(kk, X, F_ + pant * 0.3, S_, "stand", "neutral", look=(1, -0.2))
        got["rush"] = o
        hx, hy = o["hands"][1]
        for i in range(5):
            kk.c.save(); kk.c.translate(hx + 2 + i * 1.5, hy + 4); kk.c.rotate(math.pi / 2 + 0.06 * (i - 2))
            P.printout(kk, 46 * S_ / 1.3, 0, 0, 0.42 * S_ / 1.3, seed=760 + i); kk.c.restore()
    P.stage(k, cam, on_desk=[B.LAP_IDLE], front=[don, rush], pam_face="stare", pam_look=(0.6, 0.6))
    if on(f, ("DON", "Everything backed up?")):
        x, y = got["don"]["head"]
        r = 50 * 0.60 * 2.2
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
