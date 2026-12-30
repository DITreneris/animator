"""The Double Agent 15a (30 Dec, the /animation check): "An expense.", "...For you?" and "Your rule, sweetheart." were said with one
held mouth (0-3 changes a line). Here the mouth opens on the take's own syllables, never three drawings the same; Pam starts at
what she hears, Mom leans in to him, twice. Opt-in: only while da_frame15.ON."""
import math

DRAW = 15                                                    # the film's drawings a second
_P = {}


def on():
    import da_frame15 as FR
    return FR.ON[0]


def flaps(v, sr):
    """[open?, ...] a drawing, from the take's level"""
    import numpy as np
    v = np.asarray(v, float); v = v if v.ndim == 1 else v.mean(1)
    st = sr / float(DRAW); lv = [float(np.sqrt(np.mean(v[int(j * st):int((j + 1) * st)] ** 2))) for j in range(int(math.ceil(len(v) / st)))]
    top = max(lv); says = [i for i, q in enumerate(lv) if q > .10 * top]
    if not says:
        return [False] * len(lv)
    a, b = says[0], says[-1]; out = [False] * len(lv)
    for i in range(a, b + 1):
        near = lv[max(a, i - 2):min(b, i + 2) + 1]
        out[i] = lv[i] > .10 * top and lv[i] >= sum(near) / len(near)
    out[a] = True
    for i in range(a + 2, b + 1):
        if out[i] == out[i - 1] == out[i - 2]:
            out[i] = not out[i]
    return out


def talk(key, start, t, load):
    if key not in _P:
        _P[key] = flaps(*load())
    n = int((t - start) * DRAW + 1e-3)
    return 0 <= n < len(_P[key]) and _P[key][n]


def pam_start(c, t, t0, x, f):
    """she jumps at the words: up in one drawing, down in three, then a little back from him"""
    n = int((t - t0) * DRAW + 1e-3)
    if n < 0:
        return
    dy, a = {0: (5, 0.0), 1: (-13, .05), 2: (-16, .07), 3: (-7, .06), 4: (3, .045)}.get(n, (0, .035))
    c.translate(x, f + dy); c.rotate(a); c.translate(-x, -f)


def mom_lean(t, st, second):
    """(turn, her size): she draws back, comes in at him on the rule, back again, closer on the sweetheart. Never toward the
    screen's left: her bubble hangs there"""
    n = int((t - st) * DRAW + 1e-3); m = int((t - second) * DRAW + 1e-3)
    if n < -3:
        return 0.0, 1.0
    if n < 0:
        return .05, .985
    if m < -2:
        return {0: (.02, 1.02), 1: (-.014, 1.06)}.get(n, (-.006, 1.045))
    if m < 0:
        return .055, 1.0
    return {0: (.02, 1.05), 1: (-.012, 1.085), 2: (-.008, 1.075), 5: (0.0, 1.05), 6: (-.008, 1.075)}.get(m, (-.006, 1.07))
