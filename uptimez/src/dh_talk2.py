"""DADDY'S HOME loop 2 (plan step 5): the mouths that did not move. Table of plan section 3: Don, Pam, Sofia and Mom speak by the film's own code;
here Father on his standing body (the canon's mouth shapes over each take's voiced spans, closed when he is silent) and the robot (its open box as
tall as the voice is loud, the smile back in the gaps; under the green tick too). 10.4a': his real eyebrow goes up.
  install(); now(sid, t) before each drawing"""
import math

import acting
import dh_anim
import dh_anim3_v8 as A3
import dh_anim7_v8 as A7
import dh_anim8 as V8a
import dh_anim8_v8 as A8
import dh_cast as dc
import dh_poses as dq
import dh_scenes as ds
import iwry_mouths as im
import kit
import robot_mf as rm

SPAN = {"9.4": [(0.02, 0.20, "A"), (0.30, 0.94, "MCUFC")],                                            # Approved.
        "10.2": [(0.04, 0.34, "CU"), (0.50, 0.78, "CEC"), (1.26, 1.40, "EC"), (1.58, 2.14, "FACC"), (2.28, 2.62, "ECE"), (2.74, 3.14, "CEC")],      # You said it finds anything.
        "10.4a": [(0.04, 0.66, "CUUC"), (1.18, 1.78, "FAAC"), (1.88, 2.78, "MAMACE")]}                 # Good. Find. My money.
FATHER = {"9.4'": (A7, "9.4"), "10.2": (A8, "10.2"), "10.4a": (A8, "10.4a"), "10.4a'": (A8, "10.4a")}
ROBOT = {"3.2": (A3, "3.2"), "9.3": (A7, "9.3"), "9.5": (A7, "9.5"), "9.5'": (A7, "9.5"), "9.5''": (A7, "9.5")}
BOT, CODE = [0.0], [None]


def _sc(m):
    return getattr(m, "sc", None) or m.V7


def _t0(m, sid):
    return (m.T0 if hasattr(m, "T0") else m.sc.T0)[sid]


def now(sid, t):
    BOT[0], CODE[0] = 0.0, None
    if sid in ROBOT:
        m, q = ROBOT[sid]; s = _sc(m); BOT[0] = acting.loud(s.WAV[q], dh_anim.SR, _t0(m, sid) + t - s.AT[q])
    if sid in FATHER:
        m, q = FATHER[sid]; CODE[0] = acting.code(SPAN[q], _t0(m, sid) + t - _sc(m).AT[q]) or "M"


def father_mouth(k, hd, _open=0.0):
    c = k.c; c.save(); c.translate(hd[0], hd[1]); c.scale(ds.FS, ds.FS)
    kit.ellipse(k, 0, 30.5, 13, 10.5, dc.SKIN_F, 7701, shadow=False, lw=0, outline=False); im.mouth(k, 0, 28, CODE[0] or "M", dc.SKIN_F, erase=(1, 1), seed=7700); c.restore()


def robot_state(real):
    def f(k, x, feet, s, state="rec"):
        if state != "tick":
            return real(k, x, feet, s, state)
        o = real(k, x, feet, s, "idle"); sx, sy = o["screen"]; r = 50 * s; c = k.c                     # the tick a little up and smaller: room for its mouth
        kit.ellipse(k, sx, sy, 0.80 * r, 0.62 * r, (0.06, 0.20, 0.10), 3251, shadow=False, lw=1.6); c.set_source_rgb(0.25, 0.90, 0.40); c.set_line_width(0.13 * r); c.set_line_cap(1); c.set_line_join(1)
        c.move_to(sx - 0.26 * r, sy - 0.17 * r); c.line_to(sx - 0.07 * r, sy + 0.02 * r); c.line_to(sx + 0.29 * r, sy - 0.37 * r); c.stroke()
        if BOT[0] > 0.05:
            w, h = 0.34 * r, (0.08 + 0.24 * BOT[0]) * r; c.rectangle(sx - w / 2, sy + 0.20 * r, w, h); c.fill()
        else:
            c.set_line_width(0.075 * r); c.arc(sx, sy + 0.12 * r, 0.22 * r, 0.2 * math.pi, 0.8 * math.pi); c.stroke()
        return o
    return f


def install():
    A7.V7.father_mouth = A8.V8.father_mouth = V8a.father_mouth = father_mouth; rs = rm.screen
    rm.screen = lambda k, state, look=(0, 0), talk=0.0, side=1, seed=0, t=0.0: rs(k, state, look, BOT[0] or talk, side, seed, t)
    dq.robot_state = robot_state(dq.robot_state); real = A8.sc.DRAW["10.4a"]

    def brow(s, k, o, t, tt, n):
        """the film drew a second brow on his hair: the face is lower on this rig; now the rig's own left brow, up in two drawings"""
        f0, up = dc.father, dc.BROW_ARCH[0]; dc.BROW_ARCH[0] = t < 1 / 12 - 1e-6
        dc.father = lambda *a, **kw: f0(*a, **dict(kw, face="brow"))
        try:
            real(s, k, o, t, tt, n)
        finally:
            dc.father = f0; dc.BROW_ARCH[0] = up
    A8.sc.DRAW["10.4a'"] = brow
