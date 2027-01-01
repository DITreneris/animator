"""Don's hands act (31 Dec, Tomas: "kodėl Don visą laiką rankos priklijuotos ... kaip stagaras"). Since the arms were drawn anew on 28 Dec he
stood through his own lines with both arms down and only his body leant. The library's D sheet has sixteen arms on his own rig; here each
line gets one or two of them, pose to pose: the arm gives a little the other way, one in-between, the cell a touch too far, the cell.
  state(td, keys)   keys: (second, cell) in order; "rest" = the arm down again -> what da_canon_arms.ACT wants, None = as the shot has it
Biblioteka: don_library_D_basic D8 palm, D9 chest, D11 finger, D12 thumb, D15 fist, D6 point."""
import math

MID = {"rest": (-6, -4), "chest": (-10, 117), "thumb": (-10, 108), "finger": (-31, -172), "palm": (-8, -72), "wave": (-30, -178)}   # upper arm, forearm: degrees from straight down, his screen-left arm
OVER = {"chest": .07, "thumb": -.10, "finger": .10, "palm": .10, "rest": 0.0}


def state(td, keys, side=-1):
    cur, prev, t0 = None, "rest", 0.0
    for s, c in keys:
        if td >= s - 1e-3:
            prev, cur, t0 = cur or "rest", c, s
    if cur is None:
        return None
    n = int(round((td - t0) * 15)); q = 1 if side < 0 else -1
    if n == 0:                                               # the other way first
        return dict(whole=prev, turn=(-.09 if prev == "rest" else .06) * (q if prev == "rest" else 1))
    if n == 1:
        a, b = MID[prev], MID[cur]; m = (a[0] + b[0]) / 2 - 8, (a[1] + b[1]) / 2 if abs(a[1] - b[1]) < 200 else 178
        return dict(p="hang" if "rest" in (prev, cur) else "palm", a=(m[0] * q, m[1] * q))
    if cur == "rest":
        return None if n > 2 else dict(whole="rest", turn=.04 * q)
    return dict(whole=cur, turn=OVER[cur] * {2: 1.0, 3: .35}.get(n, 0.0))


# shot -> {side: keys}, seconds in the shot as drawn
KEYS = {"5.4": {-1: [(.60, "chest"), (1.53, "finger"), (3.06, "rest")]},   # "Pam is my ... double agent."
        "7.2": {-1: [(1.93, "thumb")]},                                       # "Approved."
        "0.1b": {1: [(3.66, "palm")]}}                                        # "With who?"
CLUB = [(1.40, (-14, -4)), (1.47, (-40, -95)), (1.53, (-62, -172)), (1.67, (-60, -166)), (1.93, (-66, -178)), (2.00, (-60, -159)), (2.13, (-60, -166)), (2.33, (-66, -178)), (2.40, (-60, -160)), (2.53, (-60, -166))]


def club(td):
    """"I'm not fine.": the broken armrest goes up in his fist, and is shaken at them twice"""
    a = [q for t, q in CLUB if t <= td + 1e-3]
    return dict(p="grip", a=a[-1], under=_piece) if a else None


def _piece(k, hd, fa):
    import da_s8r as R
    import dh_props as P
    import kit
    c = k.c; z = R.THRONE[2] / R.DON[2]; c.save(); c.translate(*hd); c.rotate(fa - math.pi / 2); c.scale(z, z); c.translate(-94, 170)
    kit.cut(k, [(80, -112), (84, -122), (87, -108), (91, -120), (94, -107), (98, -112), (100, -168), (88, -172)], P.GOLD, shadow=False, lw=2.2)
    kit.cut(k, [(72, -178), (114, -178), (116, -160), (74, -160)], P.LEATHER, shadow=False, lw=2.2); c.restore()


def set_(sid, td, acts=None):
    import da_canon_arms as CA
    CA.ACT.clear()
    for side, keys in (KEYS.get(sid) or {}).items():
        s = state(td, keys, side)
        if s:
            CA.ACT[(sid[:3], side)] = s
    for side, s in (acts or {}).items():
        if s:
            CA.ACT[(sid[:3], side)] = s


# ---- the pose gate ----------------------------------------------------------------------------------------------------------------------
def gate(poses, lines):
    """poses: (second, his two arms' poses); lines: (from, to, words). A line of his in which neither arm changes its pose fails"""
    out = []
    for a, b, w in lines:
        q = {p for t, p in poses if a - .25 <= t <= b}
        if len(q) < 2:
            out.append("STIFF %r: one pose of both arms for %.1f s" % (w, b - a))
    return out
