"""DADDY'S HOME loop 2, step 7b (Tomas's grill 4A, 5A, 6A): the cameras of the ten cuts that were too alike, Father's entrance, the search through the robot's eyes.
  the same person across a cut: one camera, or a short move of it instead of the cut; another person: at least x1.3 closer or wider
  install() after dh_loop2 is whole: frame() then asks cam(sid, second). CLOCK: the picture's own second where the camera moves (30 a second)"""
import dh_office2 as O2

A, W, H, Q, M = (O2.CAMS[n][0] if n in O2.CAMS else None for n in "AWHQM")
SOFIA_CU, SOFIA_CU2 = (616, 392, 3.10), (635, 392, 2.90)     # 2.1 with EXPENSES; 1.3, Pam behind her whole
DON_CU = (440, 392, 3.00)                                    # 10.3: his face, the price whole beside it
FATHER_IN = (110, 359, 3.00)                                 # the end of his entrance: between the two guards
FATHER_CU = (336, 392, 2.90)                                 # 11.1
PRESS = (203, 407, 2.70)                                     # 9.4': Father's face, his hand, the whole robot
WELCOME = (268, 384, 4.00)                                   # 9.5, 9.5': the robot alone, x1.5 closer than 9.4', Father just off the frame
STILL = {"2.1": SOFIA_CU, "1.3": SOFIA_CU2, "10.3": DON_CU, "11.1": FATHER_CU, "9.4'": PRESS, "9.5": WELCOME, "9.5'": WELCOME}
LEN = {"10.5a": 6, "10.6a": 4, "10.5b": 6, "10.6b": 5, "10.6d": 8}
PEEK = [(0.0, 0, 0), (.17, 0, 0), (.42, -24, .04), (.62, -26, .04), (.92, 20, .06), (1.6, 16, .10)]      # the robot's eyes, over 10.5b, 10.6b, 10.6d in one go: (second, to the side, closer)
START = {"10.5b": 0.0, "10.6b": 6 / 12.0, "10.6d": 11 / 12.0}
CLOCK = [None]


def ease(u):
    u = min(1.0, max(0.0, u)); return u * u * (3 - 2 * u)


def mix(a, b, e):
    """the zoom grows evenly, the middle goes with it"""
    z = a[2] * (b[2] / a[2]) ** e; w = e if a[2] == b[2] else (1 / a[2] - 1 / z) / (1 / a[2] - 1 / b[2]); return a[0] + (b[0] - a[0]) * w, a[1] + (b[1] - a[1]) * w, z


def moves():
    c = lambda n: O2.CAMS[n][0]
    return {"2.5'": (lambda t: mix(c("A"), c("W"), ease(t / 0.55))), "1.1": (lambda t: mix(c("Q"), SOFIA_CU2, ease((t - 0.04) / 0.36))),
            "9.2": (lambda t: mix(c("H"), FATHER_IN, 0.42 * (t / 1.0) ** 2)), "9.2'": (lambda t: mix(c("H"), FATHER_IN, 0.42 + 0.58 * (1 - (1 - min(1, t / 0.72)) ** 1.45))), **{q: (lambda t, q=q: peek(START[q] + t)) for q in START}}


def peek(t):
    p = [q for q in PEEK if q[0] <= t][-1]; n = ([q for q in PEEK if q[0] > t] or [p])[0]; e = ease((t - p[0]) / (n[0] - p[0])) if n is not p else 0; x, g = p[1] + (n[1] - p[1]) * e, p[2] + (n[2] - p[2]) * e; m = O2.CAMS["M"][0]
    return m[0] + x, m[1] - 60 * g, m[2] * (1 + g)


MOVE = ("2.5'", "1.1", "9.2", "9.2'", "10.5b", "10.6b", "10.6d")


def install(Q_):
    f0 = Q_.frame; mv = moves(); Q_.SETUP["2.2"] = "A"

    def frame(sid, i, *a, **kw):
        cam = STILL.get(sid) or (mv[sid](i / 12.0 if CLOCK[0] is None else CLOCK[0]) if sid in mv else None)
        if cam is None:
            return f0(sid, i, *a, **kw)
        n = Q_.SETUP[sid]; keep = O2.CAMS[n], O2.DO.CAMS[O2.PRE + n]; O2.CAMS[n] = O2.DO.CAMS[O2.PRE + n] = (cam, "moving")
        try:
            return f0(sid, i, *a, **kw)
        finally:
            O2.CAMS[n], O2.DO.CAMS[O2.PRE + n] = keep
    Q_.frame = frame


def count(sid, drawings):
    return int(round(drawings * 2.5)) if sid in MOVE else drawings


def picture(Q_, sid, j, hi=2):
    """picture j, 30 a second, of a shot whose camera moves; the drawing in it changes 12 a second"""
    CLOCK[0] = j / 30.0
    try:
        return Q_.frame(sid, int(j * 0.4 + 1e-6), hi)[0]
    finally:
        CLOCK[0] = None
