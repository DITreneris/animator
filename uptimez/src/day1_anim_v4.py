"""How Sofía Survived Day One, v4 ROUGH CUT (540x960). Loop v3 (day1_anim_v2.py) is untouched.

What v4 is (Tomas, 9 Dec):
- a physical first joke by 0:01, WITH ITS CAUSE ON SCREEN (Tomas, 9 Dec, after rough cut 1 opened on the fist:
  "net nesimato, kad Sofia kazka padaro"): frame 0 is her hand going to the button; she presses at 0:00.03,
  the lamp goes red, the hatch opens, the fist comes up, cocks and knocks her hoop earring at 0:00.77;
- a seamless join on that reaching hand: at the end the note drops back, her hand jumps away and goes to the
  button again; the last frame is one step before frame 0 (the partition slides shut and the light turns back
  to morning ON SCREEN, during the note's drop, not in the last frames);
- canon looks: Sofía = sofia_v4, Don = don_v4, Pam = pam_mf without the chain (pam_fs), the machine =
  dh_props.coffee_machine. The robot is the Day One desk robot (DON 2.0);
- she wears the DAY 1 sticker to the end; clock cards at the top; no mug at 17:00;
- the approved coffee: the machine lifts its own note and pours; the note drops back before she can take the cup.

Time map (30 fps):  0 .. OPEN_N            the opening = day1_motion_test_v4 frames 31..85
                    (the motion test's timing is tightened here so the contact lands inside the first second)
                    OPEN_N .. MID_END      loop v3's 3.0 s .. 23.6 s, staging and bubbles as they were
                    MID_END .. E2_END      the approved cup, the note drops back
                    E2_END .. N            day1_motion_test_v4 frames 0..31, drawn from the 17:00 state
Usage: python3 day1_anim_v4.py out.mp4 [v3.mp4 for its voices]     /     python3 day1_anim_v4.py --check
"""
import math, os, subprocess, sys
import cairo
import numpy as np
import kit, pt42, anim
import sofia_v4 as s4
import don_v4, pam_mf, pam_fs, dh_props
import day1_kit as dk
import day1_sb_v3 as sb
import day1_anim_v2 as av2
import day1_machine_sheet_v5 as m
import day1_motion_test_v4 as mt
from kit import Ctx, rect, ellipse, grain, INK
from day1_motion_test import ez

FPS = 30
# press 3, hatch 6, fist up 7-11, wind-up to 19, held to 23, strike 23-25 (contact on 25), back in by 42
mt.PRESS_F, mt.OPEN_F, mt.UP0, mt.UP1, mt.WIND1, mt.ANT1, mt.HIT, mt.HOLD1, mt.REC1, mt.RET1 = 3, 6, 7, 11, 19, 23, 26, 28, 34, 42
mt.RELEASE0, mt.RELEASE1, mt.INS0, mt.INS1, mt.END0 = 7, 10, 23, 32, 50
mt.CUPS[0] = ()                                             # no spare cup on top: the steam is the machine's
mt.CAM_IN = (m.HOOP[0] - 10, m.HOOP[1] - 8, 4.4)            # closer on the hoop (rough cut 1: 60-65 % named it)
OPEN_F0, OPEN_F1 = 2, 77                                    # motion-test frames used as the opening: from the reaching hand
OPEN_N = OPEN_F1 - OPEN_F0                                  # 75 frames
V3_T0, V3_T1 = 3.0, 23.6
# v3's time, with the dead beats cut (Tomas, 9 Dec: "kerpam"): after "I approve everything.", before "Pam?",
# after "Can you help me?", the robot's lead-in and the hold after its "Pam?"
KEEP = [(3.0, 5.1), (5.6, 7.3), (7.6, 14.0), (14.4, 14.5), (14.9, 16.3), (16.8, 23.6)]
MID_T = [a + i / FPS for a, b in KEEP for i in range(int(round((b - a) * FPS)))]
MID_N = len(MID_T)
MID_END = OPEN_N + MID_N
# it pours | the approval train drives off WITH the button (seen whole, on its track) | only then: she reaches, the note drops
INS_N = 22
E2W, E2_HOLD = 36, 15                                       # her last shot, and the hold on her face for "Eww."
E1_N, E2_N, TAIL_N = 20, INS_N + E2W + E2_HOLD, OPEN_F0
SLAM_F = MID_END + 20 + INS_N + int(round(0.45 * E2W))      # the note starts down; it lands 3 frames later                      # the tail: her hand starts for the button again
E1_END, E2_END = MID_END + E1_N, MID_END + E1_N + E2_N
N = E2_END + TAIL_N
DURATION = N / FPS

MACH = dict(state="waiting", flap=0.0)
_person0 = pt42._orig_person


def person(k, name, x, feet, s=1.0, pose="stand", face="neutral", seed=1, look=(0, 0), seated=False, badge=True):
    if name == "DON":
        return don_v4.don(k, x, feet, s, pose=pose, face=face, look=look, seed=seed)
    if name == "PAM":
        with pam_fs.look(sleeves=False):
            return pam_mf.pam(k, x, feet, s, pose=pose, face=face, look=look, seed=seed)
    return _person0(k, name, x, feet, s, pose, face, seed, look, seated, badge)


def machine(k, x, y, s=1.0, state="waiting", **kw):
    """THE machine, one drawing for the whole film (9 Dec: the opening and the end drew it with two functions and it
    was two machines). The same parts everywhere, in this order: the canon machine, its note (taped, or flipped up
    when approved), the panel the opening uses (button, gauge, red lamp: day1_machine_sheet_v5.panel) and the fist's
    hatch, shut. The opening still draws through day1_motion_test_v4, which uses these same functions and adds the arm."""
    ok = MACH["state"] == "approved" or state == "approved"
    dh_props.CUP_XS[0] = mt.CUPS[0]
    dh_props.NOTE[0] = ("WAITING FOR", "APPROVAL", 10.5)
    try:
        dh_props.coffee_machine(k, m.MX, y, 1.0, "ok" if ok else "broken", t=kw.get("t", 0.4))
    finally:
        dh_props.CUP_XS[0] = (-30, 4); dh_props.NOTE[0] = ("OUT OF", "ORDER", 13.5)
    c = k.c
    c.save(); c.translate(m.MX, y)
    if ok:                                                  # the note on its tape: flap 1 = flipped right up
        fl = MACH["flap"]
        h = 34 * (1 - fl) + 7 * fl
        c.save(); c.translate(4, -55); c.rotate(-0.07 * (1 - fl))
        rect(k, -40, 0 if fl < 1 else -11, 80, h, (0.99, 0.98, 0.92), 2290, shadow=False, lw=1.6)
        c.set_source_rgba(0.85, 0.80, 0.55, 0.9); c.rectangle(-9, -4, 18, 8); c.fill()
        c.restore()
    m.panel(k, 1.4 if ok else 2.6, False, False)            # the same button and gauge as the opening; the lamp is the canon's
    c.restore()
    c.save(); c.translate(m.MX + mt.DX, y); m.arm(k, None); c.restore()     # the hatch, shut, where the fist lives


# ---------------------------------------------------------------- the middle: v3's state and shots, v4's drawing
_sb_state0 = sb.state


def sb_state(t):
    s = _sb_state0(t)
    s["sof_badge"] = "day1"
    s["pam_mug"] = 18.8 <= t < 19.4                         # the mug is in Pam's hand before it is in hers
    if s["sof"] == sb.SOF_B:
        s["sof"] = SOF_B4                                   # closer to Don's partition: the two-shot can be tighter
    if 18.8 <= t < 19.6:
        s["pam_pose"] = PAM_GIVE                           # her arm goes TO Sofía, at chest height: the mug never crosses a face
    s["don_press_am"] = 10.5 <= t < 11.0                    # the first DING: his hand IS on the button (nobody saw who pressed)
    if 9.6 <= t < 10.3:
        s["pam_pose"] = "point_l"                          # she is still pointing as the partition slides: one shot
    if t >= 20.2:                                           # 17:00: no mug
        s["sof_mug"] = False
        if s["sof_pose"] == "mug":
            s["sof_pose"] = "stand"
    return s


def world(k, st):
    """day1_anim_v2._world with the canon looks. Changes: persons, the machine, her folder stays when she holds the
    mug, the mug is handed over."""
    c = k.c
    PAM, ROB, DON, DESK_TOP = sb.PAM, sb.ROB, sb.DON, sb.DESK_TOP
    rect(k, -400, -400, 1600, 1060, kit.WALL, 100, shadow=False, outline=False)
    rect(k, -400, 660, 1600, 900, kit.FLOOR, 101, shadow=False)
    rect(k, -400, 650, 1600, 16, (0.62, 0.5, 0.36), 102, shadow=False, lw=2)
    pt42.wall_sign(k, 470, 380, 30)
    px, pf = st["pam"]
    if px == PAM[0]:
        person(k, "PAM", px, pf, 1.0, pose=st["pam_pose"], face=st["pam_face"], look=st["pam_look"], seed=44)
        kit.desk(k, 640, DESK_TOP, 170, 731)
        rect(k, 646, DESK_TOP + 24, 158, 106, (0.55, 0.40, 0.28), 732)
        dk.thermos(k, 676, DESK_TOP + 2)
    else:
        kit.desk(k, 640, DESK_TOP, 170, 731)
        rect(k, 646, DESK_TOP + 24, 158, 106, (0.55, 0.40, 0.28), 732)
    tx, ty, trx, tryy = sb.TRACK
    if st["part"] > 0.5:
        dk.railway(k, tx, ty, trx, tryy, front=False)
    rbx, rbf = st["rob"]
    rob = None
    if st["don_x"] != DON[0]:
        sb.shadow(k, st["don_x"], DON[1] + 2, 50, 9)
    robot = lambda: dk.robot(k, rbx, rbf, 1.0, st["rob_pose"], st["rob_eyes"], look=st["rob_look"], tilt=st["rob_tilt"],
                             talk=st["rob_talk"], paper=st["rob_paper"], badge="DON 2.0")
    if rbf == ROB[1]:
        rob = robot()
    c.save()
    dx = st["don_x"]
    c.translate(dx, DON[1]); c.rotate(st["don_tilt"]); c.translate(-dx, -DON[1])
    # the pressing arm is drawn later, in front of the desk: the rig's own left arm is then NOT drawn (9 Dec: three arms)
    press = st.get("don_press_am") or st["don_press"]
    old_fn = kit.ARM_FN[0]
    side = 1 if st.get("don_press_am") else -1             # in the morning the button stops by his right hand
    def one_arm(k_, sx, sy, a1, a2, col, skin, seed, ln=48, w=17):
        if sx * side > 0:
            d = lambda a: (math.sin(math.radians(a)), math.cos(math.radians(a)))
            return sx + (d(a1)[0] + d(a1 + a2)[0]) * ln, sy + (d(a1)[1] + d(a1 + a2)[1]) * ln
        kit.ARM_FN[0] = old_fn
        try:
            return kit.arm(k_, sx, sy, a1, a2, col, skin, seed, ln, w)
        finally:
            kit.ARM_FN[0] = one_arm
    if press:
        kit.ARM_FN[0] = one_arm
    try:
        don = person(k, "DON", dx, DON[1], 1.0, pose=st["don_pose"], face=st["don_face"], look=st["don_look"], seed=500)
    finally:
        kit.ARM_FN[0] = old_fn
    c.restore()
    kit.desk(k, 320, DESK_TOP, 200, 501)
    rect(k, 326, DESK_TOP + 24, 188, 116, (0.55, 0.40, 0.28), 502)
    if rbf != ROB[1]:
        sb.shadow(k, rbx, rbf + 2, 56, 10)
        rob = robot()
    btn = None
    if st["part"] > 0.5:
        dk.railway(k, tx, ty, trx, tryy, front=True)
        if st["train"] is not None:
            btn = dk.train(k, tx, ty, trx, tryy, st["train"], button_y=DESK_TOP - 16, pressed=st["pressed"], plaque=True)
    if st.get("don_press_am") and btn is not None:          # two bones from his shoulder down onto the button
        p = kit.PEOPLE["DON"]
        sx_, sy_ = st["don_x"] + 40, DON[1] - 300 * p["h"] + 78 + 14
        ddx, ddy = btn[0] - 6 - sx_, btn[1] - 12 - sy_
        dist = min(95.0, math.hypot(ddx, ddy))
        a0 = math.degrees(math.atan2(ddx, ddy)); b0 = math.degrees(math.acos(dist / 96.0))
        kit.arm(k, sx_, sy_, a0 + b0, -2 * b0, don_v4.SHIRT, p["skin"], 508)
    if st["don_press"]:
        p = kit.PEOPLE["DON"]
        body_top = DON[1] - 300 * p["h"] + 78
        kit.arm(k, st["don_x"] - 40, body_top + 14, sb.DON_PRESS_ARM[0], sb.DON_PRESS_ARM[1], don_v4.SHIRT, p["skin"], 509)
    if st["part"] < 1:
        off = 520 * anim.ease(st["part"])
        dk.partition(k, 315 + off, 640 + off, 640, 860)
    dk.counter(k, -60, 200, sb.COUNTER)
    dk.coffee_maker(k, sb.CM_X, sb.COUNTER, 1.0, st["cm"])    # the opening swaps in its own (gauge, lamp, cup hop)
    def pam_front():
        sb.shadow(k, px, pf + 2)
        pam = person(k, "PAM", px, pf, 1.0, pose=st["pam_pose"], face=st["pam_face"], look=st["pam_look"], seed=44)
        hx, hy = pam["hands"][1]
        dk.thermos(k, hx + 6, hy + 30)
        return pam["hands"][0]
    handing = bool(st.get("pam_mug")) and px != PAM[0]      # the handover: her arm is drawn in front of Sofía
    if px != PAM[0] and not handing:
        pam_front()
    sx, sfeet = st["sof"]
    sb.shadow(k, sx, sfeet + 2, 44, 9)
    named = st["sof_named"]
    folder = "tuck" if named in ("stand", "tuck", "mug") and sx != sb.SOF_A[0] else ("offer" if named == "offer" else "none")
    face = st["sof_face"]
    if av2.OPEN.get(st.get("sof_mouth", ""), 0) > 0.5:      # rough-cut talk: an open mouth on the loud phonemes
        face = "curious"
    sof = av2.sf.sofia(k, sx, sfeet, 1.0, st["sof_pose"], face, look=st["sof_look"], lag=st["sof_lag"], seed=7, folder=folder)
    if st["sof_mug"]:
        hx, hy = sof["hands"][1]
        dk.mug(k, hx + 4, hy + 8, 1.0, steam=1.0)
    if handing:
        pam_hand = pam_front()
        dk.mug(k, pam_hand[0] - 6, pam_hand[1] + 8, 1.0, steam=1.0)
    return {"don": don, "rob": rob, "sof": sof, "btn": btn}


SOF_B4 = (300, 930)
PAM_GIVE = anim.key((-58, -6, 8, 0))
V3_CAMS = {t0: cam for t0, t1, cam, bub, ding in sb.SHOTS}
CAMS = {3.0: (362, 630, 2.15),                              # Sofía and Don, both big; the partition is a strip, not half the frame
        5.6: (482, 515, 2.35), 7.6: (482, 513, 2.4),        # Don and the robot: faces in the upper middle
        # the wide: Don, the robot and Pam pointing; Sofía is out of it, so they can be a third bigger; then the push-in
        9.0: lambda t: (anim.lerp(585, 478, sb.u(t, 10.0, 0.55)), anim.lerp(660, 640, sb.u(t, 10.0, 0.55)), anim.lerp(1.3, 1.6, sb.u(t, 10.0, 0.55))),
        11.6: (300, 668, 3.4),                              # her eyebrow, at her new mark
        12.2: (440, 618, 2.1),                              # heads lower: the 9:05 card has the wall above Don
        18.8: (535, 640, 1.8), 20.2: lambda t: (345, 640, 2.0) if t < 21.9 else (310, 640, 2.0), 22.8: (520, 585, 2.0)}
SIDES = {3.0: "up"}                                         # "I approve everything." goes above Don: Sofía now stands where it was
SHOTS = []
for t0, t1, cam, bub, ding in sb.SHOTS:
    if t0 == 9.0:
        continue                                            # Pam's single is folded into the wide: she points, it slides
    if t0 == 9.6:
        t0 = 9.0
    if t0 in SIDES:
        bub = [(b0, b1, txt, who, SIDES[t0]) for b0, b1, txt, who, side in bub]
    SHOTS.append((t0, t1, CAMS.get(t0, cam), bub, ding))
MID = [(t0, t1, av2.make_shot(t0, t1, cam, bub, ding)) for t0, t1, cam, bub, ding in SHOTS if V3_T0 <= t0 < V3_T1]


class Looks:
    """Everything that makes v3's code draw v4, for the length of one frame."""
    def __enter__(self):
        self.old = (av2.sf, dk.coffee_maker, pt42._orig_person, av2._world, sb.state, list(sb.CARDS), kit.PEOPLE["DON"]["body"])
        av2.sf, dk.coffee_maker, pt42._orig_person, av2._world, sb.state = mt.SofProxy, machine, person, world, sb_state
        # top left: clear of the bubbles and of Don. 9:02 sits lower, over the wall above Sofía: Don's bubble has the top
        sb.CARDS[:] = [(t0, lbl, (135, 300) if t0 == 3.0 else (135, 150)) for t0, lbl, _ in sb.CARDS if t0 > 0]
        kit.PEOPLE["DON"]["body"] = don_v4.SHIRT
        return self

    def __exit__(self, *a):
        av2.sf, dk.coffee_maker, pt42._orig_person, av2._world, sb.state = self.old[:5]
        sb.CARDS[:] = self.old[5]; kit.PEOPLE["DON"]["body"] = self.old[6]


def grade(surf, w):
    if w > 0:
        c = cairo.Context(surf); c.set_operator(cairo.OPERATOR_MULTIPLY)
        c.set_source_rgb(1.0, 1 - 0.07 * w, 1 - 0.17 * w); c.paint()


def card(surf, text, u):
    c = cairo.Context(surf); k = Ctx(c, 0)
    sc = max(0.02, anim.back_out(min(1.0, u / 0.18), 2.0))
    c.save(); c.translate(270, 150); c.rotate(-0.05); c.scale(sc, sc)
    c.select_font_face(kit.FONT); c.set_font_size(76); e = c.text_extents(text)
    rect(k, -e.x_advance / 2 - 24, -54, e.x_advance + 48, 92, (1, 1, 1), 1400, lw=3)
    c.move_to(-e.x_advance / 2, 27); c.set_source_rgb(*INK); c.show_text(text); c.restore()


EVENING = dict(sof_badge="day1", sof_mug=False, train=None, pressed=False, don_press=False, pour=0.0, overflow=0.0)


def end_wide(k, u, boil):
    """E2: she reaches for the poured cup; the note drops back; her hand jumps away. u: 0..1 over the shot."""
    part = 1.0 if u < 0.45 else 1 - ez((u - 0.45) / 0.5)     # the partition shuts while the note drops: a ramp, not a snap
    st = dict(_sb_state0(24.9)); st.update(EVENING, part=part)
    drop = u >= 0.45
    slam = min(1.0, max(0.0, (u - 0.45) / 0.09))            # the note slaps down over three frames, the lamp dies with it
    MACH.update(state="waiting" if slam >= 1 else "approved", flap=1.0 - slam)
    reach = (-78, 8, 8, 0)
    if not drop:
        pose = tuple(a + (b - a) * ez(u / 0.4) for a, b in zip(mt.REST, reach)); lean = -0.10 * ez(u / 0.4)
        face, look = "smile", (-1, 0.6)
    else:
        v = ez((u - 0.5) / 0.15)
        pose = tuple(a + (b - a) * v for a, b in zip(reach, mt.DOWN)); lean = -0.10 * (1 - v)
        face, look = ("surprised" if u < 0.86 else ("eyebrow" if u < 0.94 else "neutral")), (-1, 0.5 if u < 0.94 else 0.4)
    st.update(sof=sb.SOF_A, sof_pose="press", sof_named="press", sof_face=face, sof_look=look, sof_lag=(0, 0), cm="waiting",
              don_mouth="", sof_mouth="", sof_blink=False, stream=False, rob_talk=0.0)
    mt.LEAN[0] = lean
    oldp = s4.POSES["press"]; s4.POSES["press"] = pose
    c = k.c
    c.save(); c.translate(270, 480); c.scale(mt.CAM[2], mt.CAM[2]); c.translate(-mt.CAM[0], -mt.CAM[1])
    try:
        av2.world(k, st)
    finally:
        s4.POSES["press"] = oldp; mt.LEAN[0] = 0.0; MACH.update(state="waiting", flap=0.0)
    c.restore()
    return part


def train_leaves(k, v):
    """The cause of the lost cup: the approval train drives on and takes the button out from under Don's hand."""
    st = dict(av2.state(23.5))
    go = ez(max(0.0, (v - 0.18) / 0.82)) ** 1.5              # a beat with his hand still on it, then it pulls away
    # it backs out to the right, across in front of him; his arm stays where the button was, pressing air
    st.update(train=sb.TRAIN_5PM - 1.45 * go, pressed=v < 0.12, don_press=True, don_pose=sb.DON_PRESS, don_mouth="", sof_mouth="",
              rob_look=(0.3 + 0.7 * go, 0.8), rob_eyes="wide" if v > 0.3 else "neutral")    # the robot watches it go
    cam = (552, 728, 2.0)                                   # Don, his hand, the track and the train with the button on its pole
    c = k.c
    c.save(); c.translate(270, 480); c.scale(cam[2], cam[2]); c.translate(-cam[0], -cam[1])
    av2.world(k, st)
    c.restore()


def end_close(k, u):
    """E1: close on the machine. The lamp goes green, the note flips up, it pours."""
    c = k.c
    c.set_source_rgb(*kit.WALL); c.paint()
    MACH.update(state="approved", flap=ez(u / 0.25))
    c.save(); c.translate(270, 480); c.scale(3.0, 3.0); c.translate(-m.MX, -700)
    rect(k, -400, 640, 1600, 16, (0.62, 0.5, 0.36), 102, shadow=False, lw=2)
    dk.counter(k, -60, 200, sb.COUNTER)
    machine(k, 0, sb.COUNTER, t=u * 1.5)
    c.restore()
    MACH.update(state="waiting", flap=0.0)


def frame(f, surf):
    """Film frame f -> surf (540x960)."""
    with Looks():
        if f < OPEN_N:
            mt.frame(OPEN_F0 + f, surf)                    # no 9:00 card: 9:02 follows at once, and frame 0 must be clean
            return
        if f >= E2_END:                                     # the fist comes up again, from the 17:00 state
            g = f - E2_END
            mt.BASE_T[0] = 24.9; mt.EXTRA[0] = dict(EVENING, part=0.0)
            try:
                mt.frame(g, surf)
            finally:
                mt.BASE_T[0] = 0.45; mt.EXTRA[0] = {}
            return
        c = cairo.Context(surf); c.set_source_rgb(1, 1, 1); c.paint()
        boil = int(f / FPS * 12) % 3
        k = Ctx(c, boil)
        if f >= E1_END:
            g = f - E1_END
            w = 1 - ez(max(0.0, g - INS_N) / (E2_N - INS_N))    # evening back to morning over her whole last shot
            if g < INS_N:
                train_leaves(k, g / INS_N)
            else:
                g2 = g - INS_N
                h0 = 30                                     # hold here: the note is down, her hand is back, her mouth is open
                end_wide(k, (g2 if g2 < h0 else (h0 if g2 < h0 + E2_HOLD else g2 - E2_HOLD)) / E2W, boil)
            grain(k, 0.06); grade(surf, w); return
        if f >= MID_END:
            end_close(k, (f - MID_END) / E1_N); grain(k, 0.06); grade(surf, 1.0); return
        raw = MID_T[f - OPEN_N]
        t = math.floor(raw * 12) / 12.0
        av2.RAW_T = raw
        for t0, t1, fn in MID:
            if t0 <= raw < t1:
                tq = max(t, t0)
                fn(k, tq, tq - t0)
                break
        grain(k, 0.06)


def mid_still(raw, v3cam=False):
    """One still of the middle at v3 time raw; v3cam=True draws it with loop v3's camera, for the before/after sheet."""
    global SOF_B4
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, 540, 960)
    c = cairo.Context(surf); c.set_source_rgb(1, 1, 1); c.paint(); k = Ctx(c, 0)
    keep = SOF_B4
    if v3cam:
        SOF_B4 = sb.SOF_B                                   # v3's mark too
    av2._base.cache_clear()
    with Looks():
        av2.RAW_T = raw
        for t0, t1, cam, bub, ding in SHOTS:
            if t0 <= raw < t1:
                fn = av2.make_shot(t0, t1, V3_CAMS[9.6 if t0 == 9.0 else t0] if v3cam else cam, bub, ding)
                fn(k, raw, raw - t0)
    SOF_B4 = keep; av2._base.cache_clear()
    grain(k, 0.06)
    return surf


def stills(out):
    picks = [(4.2, "I approve everything."), (6.4, "Trained it myself."), (8.4, "Pam?"), (9.4, "Pam points, the partition slides"),
             (10.75, "the approval train, DING"), (11.9, "her eyebrow"), (13.2, "Can you help me?"), (19.1, "Pam hands her the mug"),
             (19.8, "she has it")]
    tw, th = 240, 427
    W, H = 20 + len(picks) * (tw + 10), 60 + 2 * (th + 34)
    sh = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(sh); c.set_source_rgb(0.96, 0.95, 0.93); c.paint()
    c.select_font_face("Inter", 0, 1); c.set_source_rgb(0.1, 0.1, 0.1)
    c.set_font_size(18); c.move_to(20, 28); c.show_text("DAY ONE v4 · the middle, reframed. Top row: loop v3's camera. Bottom row: v4's camera (Sofía's 9:02 mark moved 70 toward Don).")
    for i, (t, lbl) in enumerate(picks):
        for r, v3 in enumerate((True, False)):
            s = mid_still(t, v3cam=v3)
            x, y = 20 + i * (tw + 10), 44 + r * (th + 34)
            c.save(); c.translate(x, y); c.scale(tw / 540, tw / 540); c.set_source_surface(s, 0, 0); c.paint(); c.restore()
            c.set_font_size(12); c.set_source_rgb(0.1, 0.1, 0.1); c.move_to(x, y + th + 14); c.show_text(("v3  " if v3 else "v4  ") + lbl)
    sh.write_to_png(os.path.join(out, "day1_v4_middle_reframed.png"))
    print(f"middle {MID_N / FPS:.2f} s (was {V3_T1 - V3_T0:.2f}); film {DURATION:.2f} s")


def check():
    """The join: the film's last frame + 1 would be frame 0. Draw frame 0 from 9:00 and the 17:00 tail's end pose."""
    a = cairo.ImageSurface(cairo.FORMAT_ARGB32, 540, 960); z = cairo.ImageSurface(cairo.FORMAT_ARGB32, 540, 960)
    frame(0, a)
    with Looks():
        mt.BASE_T[0] = 24.9; mt.EXTRA[0] = dict(EVENING, part=0.0)
        try:
            mt.frame(OPEN_F0, z)
        finally:
            mt.BASE_T[0] = 0.45; mt.EXTRA[0] = {}
    d = np.abs(np.frombuffer(a.get_data(), np.uint8).astype(int) - np.frombuffer(z.get_data(), np.uint8).astype(int))
    print(f"join: the tail drawn on to frame 0's pose vs frame 0: mean {d.mean():.3f}, max {d.max()}")
    # the machine itself: at rest after the opening vs at rest after the note has dropped back (same boil drawing)
    fa = OPEN_N - 3
    fb = next(f for f in range(E2_END - 1, E1_END, -1) if int(f / FPS * 12) % 3 == int((OPEN_F0 + fa) / FPS * 12) % 3)   # the opening boils on its own frame count
    pa = cairo.ImageSurface(cairo.FORMAT_ARGB32, 540, 960); pb = cairo.ImageSurface(cairo.FORMAT_ARGB32, 540, 960)
    frame(fa, pa); frame(fb, pb)
    A = np.frombuffer(pa.get_data(), np.uint8).reshape(960, 540, 4)[440:760, 0:205].astype(int)
    B = np.frombuffer(pb.get_data(), np.uint8).reshape(960, 540, 4)[440:760, 0:205].astype(int)
    dm = np.abs(A - B).max(2)
    print(f"the machine at rest, opening (frame {fa}) vs end (frame {fb}): mean {dm.mean():.3f}, pixels over 24: {(dm > 24).sum()}")
    print(f"frames {N} = {DURATION:.2f} s; opening {OPEN_N}, middle {MID_N}, approved cup {E1_N}+{E2_N}, tail {TAIL_N}")
    print(f"press at frame {mt.PRESS_F - OPEN_F0} = {(mt.PRESS_F - OPEN_F0) / FPS:.2f} s; contact at frame {mt.HIT - 1 - OPEN_F0} = {(mt.HIT - 1 - OPEN_F0) / FPS:.2f} s")
    b = cairo.ImageSurface(cairo.FORMAT_ARGB32, 540, 960); frame(N - 1, b)
    d2 = np.abs(np.frombuffer(a.get_data(), np.uint8).astype(int) - np.frombuffer(b.get_data(), np.uint8).astype(int))
    print(f"the real last frame vs frame 0 (one step of her hand apart): mean {d2.mean():.3f}")


if __name__ == "__main__":
    if sys.argv[1] == "--check":
        check(); sys.exit(0)
    if sys.argv[1] == "--stills":
        stills(sys.argv[2]); sys.exit(0)
    out = sys.argv[1]
    cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", "540x960", "-r", "30", "-i", "-"]
    if len(sys.argv) > 2 and sys.argv[2].endswith(".wav"):  # the film's own mix (sound_day1_v5.py)
        cmd += ["-i", sys.argv[2], "-map", "0:v", "-map", "1:a", "-c:a", "aac", "-b:a", "192k"]
    elif len(sys.argv) > 2:                                 # v3's voices for the middle, cut and moved to their new time
        fc = "".join(f"[1:a]atrim={a}:{b},asetpts=PTS-STARTPTS[s{i}];" for i, (a, b) in enumerate(KEEP))
        fc += "".join(f"[s{i}]" for i in range(len(KEEP))) + f"concat=n={len(KEEP)}:v=0:a=1,adelay={int(OPEN_N / FPS * 1000)}:all=1,apad=whole_dur={DURATION}[a]"
        cmd += ["-i", sys.argv[2], "-filter_complex", fc, "-map", "0:v", "-map", "[a]", "-c:a", "aac", "-b:a", "160k"]
    cmd += ["-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709",
            "-color_trc", "bt709", "-vf", "scale=out_color_matrix=bt709", "-t", str(DURATION), out]
    ff = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, 540, 960)
    for f in range(N):
        frame(f, surf); surf.flush(); ff.stdin.write(bytes(surf.get_data()))
    ff.stdin.close(); ff.wait()
    check()
