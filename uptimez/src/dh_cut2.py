"""DADDY'S HOME loop 2, step 7b (Tomas's grill, 24 Dec): the camera goes from Don past the robot to the throne in one move; Sofia already sits in it and Mom wipes it round her.
  "4.0"   the wipe on camera V: Runway's work frame, and our own drawing of it         pan(u)  the same picture with the camera on its way, u 0..1
  python3 dh_cut2.py OUT"""
import math
import os
import sys

import cv2
import numpy as np

import dh_act2 as AC
import dh_anim3_v8 as A3
import dh_gem_hands as GH
import dh_don_faces as DF
import dh_mom2 as M2
import dh_mom_hands as MH
import dh_office2 as O2
import dh_props as dp
import dh_scenes as ds
import hands_ps as hp

FROM, TO = (172, 346, 2.45), (403, 429, 2.15)               # 3.5's camera, the wipe's: a little right of 4.1's, the robot whole or out
WITH_DON = [False]
SHIFT = 18                                                  # throne and Mom further from the robot: she stood on him
STEP = [-34]                                                # a step off, so the arm she wipes is seen


def wipe(k, box, t, tt, n):
    import dh_loop2 as Q
    if WITH_DON[0]:
        GH.SHOT[0] = "3.5"; DF.T[0] = 1.6; Q._robot(k, box, "3.5"); Q.r_proud(k, box, 1.6, Q.T0("3.5") + 1.6, n); GH.SHOT[0] = "4.0"; DF.T[0] = t; AC.AT.clear(); MH.use("4.0"); M2.face("4.0", t)
    c = k.c; c.save(); c.translate(Q.TH - 452 + SHIFT, Q.DY); Q.L.PEOPLE[0] = True
    try:
        dp.ceo_chair(k, A3.THR, A3.CH[1], A3.CH[2]); hp.reset("palm", "palm"); A3.throned(k, A3.THR, A3.CH[1], A3.CH[2], "smile", (-0.6, 0)); mx = A3.MOMX; A3.MOMX = mx + STEP[0]; A3.mom_e(k, box, Q.T0("4.1"), n, (0.8, 0.2))
    finally:
        A3.MOMX = mx; Q.L.PEOPLE[0] = False; c.restore()


def reach(n):
    """her hand's circle on the throne's arm, eight drawings round; n % 8 == 0 is the work frame's pose"""
    a = 2 * math.pi * n / 8; return 95 - 5 * math.cos(a), -209 + 5 * math.sin(a)


PAN, TALK = 22, 84                                           # pictures at 30 a second: the camera's way; her words
SPEED = 1.25                                                 # Runway's take, a little quicker
EYES = [(0, (-0.6, 0)), (9, (0, 0)), (12, (-1, 0)), (20, (-0.5, 0.9)), (28, (0, 0))]      # Sofia: at Mom, at us ("fired"), at Mom, down at the chair, at us
STOP = 26                                                    # the drawing of the talk at which her hand stops: "that chair"


def talk(k, box, t, tt, n):
    """4.1: she wipes on and talks; at the last words her hand stops and Sofia's eyes leave her for us"""
    import dh_loop2 as Q
    i = int(t * 12 + 1e-6); c = k.c; c.save(); c.translate(Q.TH - 452 + SHIFT, Q.DY); Q.L.PEOPLE[0] = True; mx, cd = A3.MOMX, A3.code; A3.code = lambda q, _t: cd(q, tt); MH.SPEC[0] = dict(MH.SHOTS["4.0"], Rarm=M2.low(1, *reach(min(i, STOP))))
    try:
        dp.ceo_chair(k, A3.THR, A3.CH[1], A3.CH[2]); hp.reset("palm", "palm"); A3.throned(k, A3.THR, A3.CH[1], A3.CH[2], "smile", [q for a, q in EYES if i >= a][-1]); A3.MOMX = mx + STEP[0]; A3.mom_e(k, box, Q.T0("4.1"), n, (0.8, 0.2))
    finally:
        A3.MOMX, A3.code = mx, cd; Q.L.PEOPLE[0] = False; c.restore()


def install():
    import dh_loop2 as Q
    O2.CAMS["V0"] = (TO, "the wipe"); O2.DO.CAMS[O2.PRE + "V0"] = (TO, "the wipe"); Q.SETUP["4.0"] = Q.SETUP["4.1"] = "V0"; Q.IN_DRAWING.add("4.0"); A3.T0.setdefault("4.0", A3.T0["4.1"]); Q.OVER["4.0"] = wipe; Q.OVER["4.1"] = talk
    MH.SHOTS["4.0"] = dict(L="rest", Rarm=M2.low(1, *reach(0)), name="wipe", R="flat", over=True); MH.SHOTS["4.1"] = MH.SHOTS["4.1 rest"] = MH.SHOTS["4.0"]
    M2.FACES["4.0"] = [(0, (32, 2, 32))]; M2.FACES["4.1"] = [(0, (32, 2, 32)), (1.0, (37, 9, 37)), (1.9, (49, 3, 17))]
    AC.KEYS["4.0"] = {"mom": [(0, 7, 6, 1), (1, 7, 6, 1)]}
    AC.KEYS["4.1"] = {"mom": [(0, 7, 6, 1), (.25, 7, 1, 1), (.55, 7, 9, 1), (.85, 7, 5, 1), (1.25, 7, 2, 1), (1.6, 7, 6, 1), (2.05, 7, 7, 1), (2.8, 7, 4, 1)]}


def eased(u):
    return u + (u * u * (3 - 2 * u) - u) * 0.6


def closer(e):
    """dh_wipe2.push said as a camera: the last framing (100, 0, x1.32) of the wipe's picture"""
    import dh_wipe2 as W
    z = 1 + (W.END[2] - 1) * e; x, y = W.END[0] * e, W.END[1] * e; q = 2 * TO[2]; return TO[0] + (x + 540 / z - 540) / q, TO[1] + (y + 960 / z - 960) / q, TO[2] * z


def under(cam, f):
    keep = O2.CAMS["V0"], O2.DO.CAMS[O2.PRE + "V0"]; O2.CAMS["V0"] = O2.DO.CAMS[O2.PRE + "V0"] = (cam, "moving")
    try:
        return f()
    finally:
        O2.CAMS["V0"], O2.DO.CAMS[O2.PRE + "V0"] = keep


def take_in(path, work):
    """the end of Runway's take: she leans in to look and comes back to the work frame's pose. From the frame nearest that pose before the lean"""
    import dh_wipe2 as W
    F = W.take(path, work); box = (slice(300, 900), slice(80, 620)); d = [float(np.abs(f[box].astype(int) - F[0][box]).mean()) for f in F]; a = 24 + int(np.argmin(d[24:44])); print("the take from frame", a, "off by", round(d[a], 2), "end", round(d[-1], 2)); return F[a:]


def wiping(F, speed=SPEED):
    m = int(round(len(F) / 24.0 / speed * 30)); return [F[min(len(F) - 1, int(round(j * 0.8 * speed)))] for j in range(m)]


def talking(j, n0, N, hi=2):
    """picture j of her words; n0 pictures of the wipe before it, N in both"""
    import dh_loop2 as Q, dh_loop2_say as SY
    cam = closer(eased((n0 + j) / N)); SY.GROW[0] = cam[2] / 1.95
    try:
        return under(cam, lambda: Q.frame("4.1", int(j * 0.4 + 1e-6), hi)[0])
    finally:
        SY.GROW[0] = 1.0


def boxes(n0):
    """each of her two lines: one box for all its pictures, under the lowest chin; left of the hand that wipes"""
    import cairo, json
    import dh_loop2 as Q, dh_loop2_say as SY, speech
    from kit import Ctx
    seen = {}; bub = Q.BUB[0]
    for j in range(0, TALK):
        def note(k, sid, tt, n, name, hi):
            text = SY.LINES["4.1"][1](tt)
            if text:
                (px, py), _z = SY.S.HEADS["mom"]; b = AC.AT["mom"]; o = 47.1 * SY.GROW[0]; u = b.to(np.float64(b.nx), np.float64(b.y - b.h + o * hi)); seen.setdefault(text, []).append((float(u[0]) / hi, float(u[1]) / hi))
        Q.BUB[0] = note; talking(j, n0, n0 + TALK - 1.0, 1)
    Q.BUB[0] = bub; T = json.load(open(SY.TABLE)); k = Ctx(cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32, 4, 4)), 0); speech.series_look()
    for text, v in seen.items():
        _r, _s, _f, w, h = speech._metrics(k, text, False, 172); y = max(q[1] for q in v) + 6; T["4.1|" + text] = dict(box=[18.5, round(y, 1), round(18.5 + w, 1), round(y + h, 1)], off=[0.0, 47.1], row=172, place="below", moved=1); print(text, T["4.1|" + text]["box"], "chin", round(min(q[1] for q in v)), round(max(q[1] for q in v)))
    T.pop("4.1'|...for sitting in that chair.", None); json.dump(T, open(SY.TABLE, "w"), indent=1); SY._FIX.clear()


def shots(path, work):
    """"PAN", "4.0", "4.1": pictures at 30 a second"""
    import dh_wipe2 as W
    n = PAN * 12 // 30 + 1; out = {"PAN": [pan((j + 1) / float(PAN), int(j * 0.4) - n) for j in range(PAN)]}; F = wiping(take_in(path, cv2.imread(work))); N = len(F) + TALK - 1.0
    out["4.0"] = [W.push(f, j / N) for j, f in enumerate(F)]; boxes(len(F)); out["4.1"] = [O2.arr(talking(j, len(F), N)) for j in range(TALK)]; return out


def pan(u, i=0, hi=2):
    """one move, eased at both ends"""
    import dh_loop2 as Q
    e = u * u * u * (u * (6 * u - 15) + 10); cam = tuple(a + (b - a) * e for a, b in zip(FROM, TO)); keep = O2.CAMS["V0"], O2.DO.CAMS[O2.PRE + "V0"]; WITH_DON[0] = True; MH.SHOTS["4.0"]["Rarm"] = M2.low(1, *reach(i))
    O2.CAMS["V0"] = (cam, "pan"); O2.DO.CAMS[O2.PRE + "V0"] = (cam, "pan")
    try:
        return O2.arr(Q.frame("4.0", 0, hi)[0])
    finally:
        O2.CAMS["V0"], O2.DO.CAMS[O2.PRE + "V0"] = keep; WITH_DON[0] = False; MH.SHOTS["4.0"]["Rarm"] = M2.low(1, *reach(0))


if __name__ == "__main__":
    import dh_loop2 as Q
    o = sys.argv[1]; os.makedirs(o, exist_ok=True); cv2.imwrite(o + "/work.png", O2.arr(Q.frame("4.0", 0, 2)[0]))
    cv2.imwrite(o + "/don.png", O2.arr(Q.frame("3.5", 8, 2)[0]))
    cv2.imwrite(o + "/pan.png", np.hstack([cv2.resize(pan(j / 7.0), (405, 720), interpolation=cv2.INTER_AREA) for j in range(8)]))
