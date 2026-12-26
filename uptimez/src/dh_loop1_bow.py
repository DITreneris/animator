"""DADDY'S HOME loop 1, v10 (Tomas, 23 Dec: "meistro judesiai liko kampuoti ... pasitelkti savo gag ankstesni"):
the guard's bow over the coffee machine from Coming to the Meeting 3.3 (bld_office_sil.guard_lean) on the repairman, who is
the same rig (dh_cast._heavy). The legs stay as drawn, everything above the hip turns about the hip, his hanging hand with it.
  LEAN[sid]  degrees per drawing, + is toward the machine: wind-up, action, overshoot, settle (docs/rules-motion.md)
  sleeve     one round tapered arm instead of two straight pieces with a square elbow"""
import math

import kit

LEAN = {"7.1a": [-5, 6, 13, 9, 10, 10, 10], "7.1c": [3, -4, 7, 17, 13, 14, 14, 15, 14, 14, 15, 14], "7.4": [15, 5, -4, 1, 0, 0, 0, 0, 0, 0, 0],
        "7.6": [-7, 5, 0]}
DEG = [0.0]
ROUND = [False]
HIDE = [False]                                               # the leg pass draws no hand
REST = []                                                    # his hanging hand in the turned pass: laid again whole, over the leg


def hip(f, s, co):
    return f + co.HIP * s


def back(px, py, x, f, s, co):
    """an office point as it lies in the bowed body's own frame"""
    a = math.radians(DEG[0]); hy = hip(f, s, co); u, v = px - x, py - hy; return x + u * math.cos(a) - v * math.sin(a), hy + u * math.sin(a) + v * math.cos(a)


def bowed(k, x, f, s, co, draw):
    """draw(k) twice: the legs still, then the rest turned (his screen-left is the machine: + leans to the left)"""
    if not DEG[0]:
        return draw(k)
    c = k.c; hy = hip(f, s, co); leg = 58 * s
    c.save(); c.rectangle(x - leg, hy + 2, 2 * leg, -co.HIP * s - 20 * s); c.rectangle(x - 90 * s, f - 22 * s, 180 * s, 60 * s); c.clip(); HIDE[0] = True; draw(k); HIDE[0] = False; del REST[:]; c.restore()
    c.save(); c.translate(x, hy); c.rotate(-math.radians(DEG[0])); c.translate(-x, -hy)
    c.rectangle(x - 500, hy - 600, 1000, 600 + 20 * s); c.rectangle(x - 500, hy, 500 - leg, 95 * s); c.rectangle(x + leg, hy, 500 - leg, 95 * s); c.clip(); draw(k); c.restore()
    for a, m in REST[-2:]:
        c.save(); c.set_matrix(m); LAY[0](k, *a); c.restore()
    del REST[:]


LAY = [None]


def deg(sid, i):
    q = LEAN.get(sid); return 0.0 if q is None else float(q[min(i, len(q) - 1)])


def sleeve(k, x0, y0, xe, ye, x1, y1, w0, w1, col, lw):
    """shoulder, elbow, wrist as one curve through the elbow's inside: an outline, then the cloth"""
    n = 22; qx, qy = 2 * xe - (x0 + x1) / 2, 2 * ye - (y0 + y1) / 2; qx, qy = xe * 0.7 + qx * 0.3, ye * 0.7 + qy * 0.3; P = []
    for j in range(n + 1):
        u = j / n; a, b, d = (1 - u) ** 2, 2 * u * (1 - u), u * u
        tx, ty = 2 * (1 - u) * (qx - x0) + 2 * u * (x1 - qx), 2 * (1 - u) * (qy - y0) + 2 * u * (y1 - qy); m = math.hypot(tx, ty) or 1
        P.append((a * x0 + b * qx + d * x1, a * y0 + b * qy + d * y1, -ty / m, tx / m, (w0 + (w1 - w0) * u) / 2))
    c = k.c; c.new_path()
    for px, py, nx, ny, w in P:
        c.line_to(px + nx * w, py + ny * w)
    for px, py, nx, ny, w in reversed(P):
        c.line_to(px - nx * w, py - ny * w)
    c.close_path(); c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(*kit.INK); c.set_line_width(lw); c.set_line_join(1); c.stroke()
