"""DADDY'S HOME loop 2, 9.4': CARD: the button is the HR card (too low: he lies over the robot's face); BALL: the yellow ball of its antenna.
 (Tomas, 24 Dec: the finger went into the robot's face): Father leans in, his arm comes up from the elbow, his finger presses the HR card like a button;
  the robot goes down on its wheel, springs back, and only then its screen turns green. His arm goes back.
  TIP: the fingertip, drawing by drawing: a point on the card plus (dx, dy); None: the arm hangs"""
import math

import numpy as np

import dh_act2 as AC
import dh_anim7_v8 as A7
import dh_cast as dc
import dh_don_faces as DF
import dh_gem_hands as GH
import dh_poses as dq
import dh_scenes as ds
import hands_ps as hp
import robot_mf as rm

FX = ds.FA1[0]
#        arm (upper, forearm from it)            robot: height, green
HANG = (8, 0)
CARD = dict(near=44.0, track=[("a", HANG), ("a", (-4, 12)), ("a", (-18, 38)), ("a", (-22, 62)), ("a", (-10, 58)), ("t", (-9, -10)), ("t", (-3, -5)), ("t", (0, 3)), ("t", (0, 6)), ("t", (0, 4)), ("t", (-7, -7)), ("a", (-14, 50)), ("a", (-12, 34)), ("a", (-4, 18)), ("a", (6, 4)), ("a", HANG)],
            step=[0, .15, .45, .8, 1, 1, 1, 1, 1, 1, 1, .95, .85, .75, .7, .7], robot=[1, 1, 1, 1, 1, 1, 1, .94, .90, .92, 1.07, 1.03, .98, 1, 1, 1], tilt=[0] * 16,
            keys=[(0, 0, 0, 1), (.10, -2, -3, 1.01), (.30, 6, 5, .99), (.50, 14, 8, .95), (.70, 15, 9, .93), (.84, 12, 6, .96), (1.05, 3, 2, 1), (1.34, 1, 3, 1)])
BALL = dict(near=12.0, track=[("a", HANG), ("a", (-3, 16)), ("a", (-16, 52)), ("a", (-20, 74)), ("t", (-20, -3)), ("t", (-12, -4)), ("t", (-14, -6)), ("t", (-6, -5)), ("t", (-6, -5)), ("t", (-6, -5)), ("a", (-14, 58)), ("a", (-12, 62)), ("a", (-16, 54)), ("a", (-2, 28)), ("a", (5, 6)), ("a", HANG)],
            step=[0, .1, .4, .8, 1, 1, 1, 1, 1, 1, 1, 1, .9, .8, .8, .8], robot=[1, 1, 1, 1, 1, 1, 1.02, .90, .84, .86, 1.09, 1.03, .98, 1, 1, 1], tilt=[0, 0, 0, 0, 0, 0, -2, 4, 6, 5, -5, 3, -1.5, 0, 0, 0],
            keys=[(0, 0, 0, 1), (.10, -2, -3, 1.01), (.33, 3, 4, 1), (.50, 2, 2, 1.005), (.60, 6, 9, .985), (.76, 6, 10, .985), (.86, 2, 1, 1.01), (1.05, 0, 0, 1), (1.34, 0, 2, 1)])
PLAN = [BALL]
GREEN = 10                                                   # the drawing its screen turns on: as it springs back
FINGER = 17.0                                                # wrist to fingertip


def _tip(fx, pose, bend):
    hx, hy = A7._father_hands((-8, 0) + pose)[1]; hx += fx - (ds.FA1[0] + A7.STEP[0]); a = math.radians(pose[0] + pose[1]); p = hx + FINGER * math.sin(a), hy + FINGER * math.cos(a)
    if not bend:
        return p
    b = AC.Bend((fx, ds.FA1[1]), (fx, ds.FA1[1] - 302 * ds.FS), bend); q = b.to(np.float64(p[0]), np.float64(p[1])); return float(q[0]), float(q[1])


def _solve(fx, bend, goal):
    best = min(((math.hypot(*(u - v for u, v in zip(_tip(fx, (a, f), bend), goal))) + 0.02 * abs(f - 60), a, f) for a in range(-40, 61, 2) for f in range(6, 131, 3)))
    return best


def _robot(k, o, h, green, tilt=0.0):
    x, y, s = A7.V7.da.RB[:3]; c = k.c; c.save(); c.translate(x, y); c.rotate(math.radians(tilt)); c.scale(1 + (1 - h) * 0.55, h); c.translate(-x, -y)
    try:
        r = dq.robot_state(k, x, y, s, "tick") if green else rm.robot(k, x, y, s, (0, 0, 0, (-8, 0), (8, 0)), "eager", (0, 0) if h == 1 else (-0.7, 0.5), 1)
    finally:
        c.restore()
    o["robot"] = r; return r


def press(k, box, t, tt, n):
    P = PLAN[0]; i = min(15, int(t * 12 + 1e-6)); c = k.c; c.save(); c.translate(16, -342)
    import dh_loop2 as Q
    Q.L.PEOPLE[0] = True
    try:
        h, q = P["robot"][i], math.radians(P["tilt"][i]); _robot(k, box, h, i >= GREEN, P["tilt"][i]); fx = FX + P["near"] * P["step"][i]; kind, v = P["track"][i]; bend = AC.pose("father", DF.T[0])
        if kind == "t":
            x, y = A7.V7.da.RB[:2]; up = 43.2 if P is CARD else 110.0; e, a, f = _solve(fx, bend, (x + up * h * math.sin(q) + v[0], y - up * h * math.cos(q) + v[1])); ERR.append(round(e, 1)); v = (a, f)
        hp.reset("relax", "point" if 1 <= i <= 13 else "relax"); dc.father(k, fx, ds.FA1[1], ds.FS, pose=(-8, 0) + tuple(v), face="talk", look=(1, 0.3 if 3 <= i <= 11 else 0)); hp.reset()
        hd = (fx, ds.FA1[1] - 302 * ds.FS); AC.V8a.father_mouth(k, hd, A7.sc.loud("9.4", tt))
    finally:
        Q.L.PEOPLE[0] = False; c.restore()


ERR = []


def install(Q):
    Q.OVER["9.4'"] = press; Q.ROBOT.discard("9.4'")
    AC.KEYS["9.4'"] = {"father": PLAN[0]["keys"]}
