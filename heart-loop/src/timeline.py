#!/usr/bin/env python3
"""The film's clock: frame -> crank angle. Picture and sound both read it, so they cannot drift.

Five wheel turns in 225 frames. Two things bend the even 8 degrees a frame:

  effort   inside every turn the crank slows as it drags the rope through the squeeze and runs
           free afterwards (speed 0.65x at 165 deg, 1.35x opposite).
  the jam  on the fourth turn the crank stalls with the hand half closed (13 frames, trembling),
           then breaks free fast and eases back, so the fifth beat comes 32 frames after the
           fourth instead of 45. The speed at frame 225 equals the speed at frame 0.

deg(c) is degrees clockwise from 12 o'clock, unwrapped (it grows by 1800 over the loop).
"""
import numpy as np

FPS, TURN, TURNS = 30, 45, 5
N = TURN * TURNS
START = 66.0
EFFORT, SLOW_AT = 0.35, 165.0
JAM_U, JAM_LEN = 3.23, 13                      # where the crank sticks (in turns) and for how long
JAM_IN = 135 + (JAM_U - 3.0) * TURN            # frame it sticks at: 145.35
JAM_OUT = JAM_IN + JAM_LEN


def _turns(c):
    """Frame -> uniform turns, before the effort warp."""
    c = c % N
    if c <= JAM_IN:
        return c / TURN
    if c <= JAM_OUT:
        return JAM_U
    span = N - JAM_OUT
    x = (c - JAM_OUT) / span
    left = TURNS - JAM_U
    end = (1.0 / TURN) * span / left           # slope at the seam must equal the normal speed
    k = 0.33; m = end - 1 + k
    return JAM_U + left * (x + k * x * (1 - x) + m * x * (1 - x) * (1 - 2 * x))


def _effort(u):
    u0 = (SLOW_AT - START) / 360.0
    w = lambda v: v - EFFORT / (2 * np.pi) * np.sin(2 * np.pi * (v - u0))
    return w(u) - w(0.0)


def deg(c):
    loops, cc = divmod(c, N)
    u = _turns(cc)
    n = np.floor(u + 1e-9)
    d = START + 360.0 * (n + _effort(u - n)) + 1800.0 * loops
    if JAM_IN < cc < JAM_OUT:                  # straining against the stuck heart
        d += 1.4 * np.sin(2 * np.pi * (cc - JAM_IN) / 4.0) * np.sin(np.pi * (cc - JAM_IN) / JAM_LEN)
    return float(d)


def crossings(angle):
    """Frame times (float) in one loop at which the crank passes `angle` (mod 360)."""
    out = []
    fine = np.arange(0, N, 0.05)
    d = np.array([deg(float(t)) for t in fine])
    for k in range(TURNS + 1):
        target = angle + 360.0 * k
        i = np.where((d[:-1] < target) & (d[1:] >= target))[0]
        if len(i):
            out.append(float(fine[i[0] + 1]))
    return out


if __name__ == "__main__":
    print("closed (148 deg) at frames:", [round(t, 1) for t in crossings(148)])
    print("released (236 deg) at frames:", [round(t, 1) for t in crossings(236)])
    print("speed at 0: %.2f  at the seam: %.2f deg/frame" % (deg(1) - deg(0), deg(225) - deg(224)))
    print("monotone outside the jam:", all(deg(c + 1) > deg(c) for c in range(N) if not (JAM_IN - 1 < c < JAM_OUT)))
