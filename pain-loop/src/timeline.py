#!/usr/bin/env python3
"""One clock for picture and sound: frame -> wheel position -> everything else.

The wheel makes three turns in 225 frames (7.5 s at 30 fps). Twice the machine runs as built:
the crank pin reaches its far point, the rope goes taut, the knife comes down on the finger, the
finger pulls the thread, the thread cocks the striker, and when the knife lets go the striker flies
back into the bell: the brain flinches and lets one drop fall. The finger is ivory; it is the brain
that hurts. The third time the wheel drags through the same stroke in slow motion and the brain
does not wait for it: it flinches while the blade is still on its way, the bell rings with nothing
striking it, the drop falls, and only then the finger ducks and the blade comes down on nothing.

Everything is computed from the frame number, by a small simulation run twice round the loop so
frame 225 is frame 0 in position and in speed.

    python3 src/timeline.py        # print the events
"""
import numpy as np

FPS, N, TURNS = 30, 225, 3
SLOW_AT, SLOW_W, SLOW_D = 159.0, 22.0, 0.86        # the third stroke: centre frame, half width, depth of the slow-down
HIT3 = 172.0                                       # frame at which the third stroke is at its deepest

WIN = 28.0                                         # rope taut within this many degrees of the far point
K_REST, K_FULL = 8.5, -5.16                        # knife angle, degrees: raised, and at the bottom of the stroke
K_TOUCH = -2.6                                     # knife angle at which the edge meets the resting finger
F_PER_K = 722.0 / 178.0                            # finger degrees per knife degree once they touch (lever arms)
F_DODGE, F_FLICK = 14.5, 0.0                       # finger: the duck and the twitch, degrees
S_PER_F = 1.55                                     # striker cock (degrees back) per finger degree
S_HIT = 8.0                                        # striker angle at which the ball meets the bell


def sstep(a, b, x):
    t = np.clip((np.asarray(x, float) - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


def _speed(c):
    x = ((np.asarray(c, float) - SLOW_AT + N / 2) % N - N / 2) / SLOW_W
    return 1 - SLOW_D * np.where(np.abs(x) < 1, np.cos(np.pi * x / 2) ** 2, 0.0)


_fine = np.arange(0, N + 1e-9, 0.02)
_cum = np.concatenate([[0], np.cumsum((_speed(_fine[:-1]) + _speed(_fine[1:])) / 2)])
_cum = _cum / _cum[-1] * TURNS
U0 = TURNS - float(np.interp(HIT3, _fine, _cum))   # so the third far point falls on HIT3


def turns(c):
    """Wheel position in turns; a whole number means the pin is at its far point."""
    c = float(c)
    k, r = divmod(c, N)
    return U0 + TURNS * k + float(np.interp(r, _fine, _cum))


def crossings():
    """Frames at which the pin passes the far point."""
    return [float(np.interp(k - U0, _cum, _fine)) for k in range(1, TURNS + 1)]


def pull(c):
    """0..1: how far the taut rope has drawn the knife down."""
    ph = (turns(c) % 1.0) * 360.0
    ph = min(ph, 360.0 - ph)
    if ph >= WIN:
        return 0.0
    w = np.radians(WIN)
    return float((np.cos(np.radians(ph)) - np.cos(w)) / (1 - np.cos(w)))


def knife(c):
    p = pull(c)
    p = p * p * (3 - 2 * p)
    return K_REST + (K_FULL - K_REST) * p


def _push(c):
    """Finger angle the knife forces at frame c (0 when they are apart)."""
    return max(0.0, (K_TOUCH - knife(c)) * F_PER_K)


def _simulate():
    X = crossings()
    # the third stroke: when the rope first goes taut the finger answers on its own
    t_a = X[2]
    while pull(t_a) > 0.02:
        t_a -= 0.25
    t_b = X[2]
    while pull(t_b) > 0.25:
        t_b += 0.25
    T_FLICK = t_a + 5.0

    def target(c):
        c = c % N
        flick = F_FLICK * sstep(T_FLICK, T_FLICK + 3, c) * (1 - sstep(T_FLICK + 3.5, T_FLICK + 5.0, c))
        duck = F_DODGE * sstep(T_FLICK + 4.5, T_FLICK + 8, c) * (1 - sstep(t_b + 5, t_b + 33, c))
        return float(flick + duck)

    SUB = 20
    w0, zeta = 2 * np.pi * 5.5 / FPS, 0.30             # the finger's own spring, per frame
    f, v = 0.0, 0.0
    F = np.zeros(2 * N * SUB)
    for i in range(2 * N * SUB):
        c = i / SUB
        a = -w0 * w0 * (f - target(c)) - 2 * zeta * w0 * v
        v += a / SUB
        f += v / SUB
        lo = _push(c)
        if lo > 0 and f < lo:
            f, v = lo, max(v, 0.0)
        F[i] = f
    F = F[N * SUB:]                                    # the second lap is the periodic one
    # releases: the finger comes up fast through one degree -> the striker flies
    rel = []
    for i in range(1, len(F)):
        if F[i - 1] >= 1.0 > F[i] and (F[i - 1] - F[i]) * SUB > 1.2:
            rel.append(i / SUB)
    return F, SUB, rel, dict(taut3=t_a, clear3=t_b, flick=T_FLICK)


_F, _SUB, RELEASES, MARKS = _simulate()
PHANTOM = MARKS["flick"]                               # third stroke: the brain flinches on its own
DINGS = sorted([(r + 1.6) % N for r in RELEASES] + [PHANTOM])   # the ball reaches the bell, or nothing does


def finger(c):
    i = (float(c) % N) * _SUB
    return float(np.interp(i, np.arange(len(_F)), _F, period=len(_F)))


def striker(c):
    """Degrees: negative = cocked back by the thread, +S_HIT = on the bell."""
    c = float(c) % N
    s = -S_PER_F * min(max(finger(c), 0.0), 6.0)
    for r in RELEASES:
        t = (c - r) % N
        if t < 26:
            fly = S_HIT * (t / 1.6) if t < 1.6 else S_HIT * np.exp(-(t - 1.6) / 2.2) * np.cos(2 * np.pi * (t - 1.6) / 9.0)
            s += fly * (1 - sstep(16, 26, t))
    return float(s)


def bell(c):
    """Degrees, positive = mouth swung to the right. Rings from each ding and is still again before the next."""
    c = float(c) % N
    b = 0.0
    for d in DINGS:
        t = (c - d) % N
        if t < 58:
            b += 9.0 * np.exp(-t / 17.0) * np.sin(2 * np.pi * t / 15.0) * (1 - sstep(44, 58, t))
    return float(b)


def brain(c):
    """0..1: the flinch. Two frames in, ten out, on every ding."""
    c = float(c) % N
    return float(max(sstep(0, 2.0, (c - d) % N) * (1 - sstep(2.5, 13.0, (c - d) % N)) for d in DINGS))


DROP_LIFE = 52.0                                       # frames from the ding until the last of the wet mark has dried


def drop(c):
    """Frames since the ding that let the current drop go, or None when there is none."""
    c = float(c) % N
    for d in DINGS:
        t = (c - d) % N
        if t < DROP_LIFE:
            return t
    return None


if __name__ == "__main__":
    X = crossings()
    print("start %.3f turns; far point at frames %s" % (U0, ", ".join("%.1f" % x for x in X)))
    print("third stroke: rope taut %.1f, twitch %.1f, clear %.1f" % (MARKS["taut3"], MARKS["flick"], MARKS["clear3"]))
    print("phantom ding (no striker) at %.1f" % PHANTOM)
    print("releases %s -> bell at %s" % (["%.1f" % r for r in RELEASES], ["%.1f (%.2f s)" % (d, d / FPS) for d in DINGS]))
    for c in (0, 224.999):
        print("frame %7.3f: turns %.4f knife %.3f finger %.3f striker %.3f bell %.3f" % (c, turns(c) % 1, knife(c), finger(c), striker(c), bell(c)))
    import sys
    if "-v" in sys.argv:
        for c in range(N):
            print("%3d  u %.3f  pull %.2f  knife %5.2f  finger %5.2f  striker %6.2f  bell %5.2f  brain %.2f  %s" % (c, turns(c) % 1, pull(c), knife(c), finger(c), striker(c), bell(c), brain(c), drop(c)))
