"""Approved. (E16): the camera map (21 Dec, camera audit v1: the room's master wide existed in seven versions, and two
near-same wides back to back are a jump cut).

One set of numbers per setup. A shot named here gets its setup's camera in the film (rv_film4_act1.render); a shot
not named keeps its own (closes, inserts, pushes). A cut between two setups changes size by >= 1.4x or changes
subject; within one setup the numbers are identical. The cut gate (rv_cut_gate) checks the result.
"""
SETUPS = {
    "W": (520, 400, 1.70),       # the master: Acts I, II, V (the floor, the throne, Father's chair)
    "W5": (500, 380, 1.50),      # 5.10: Don's palm on the throne, Father in his chair (5.9 is a cutaway on Father)
    "W6": (495, 382, 1.40),      # Act VI's throne group: Don at the throne's left, the robot, Father standing
    "WX": (480, 382, 1.30),      # 6.9's wide (6.7b 1.8 / 1.3 = 1.38): the set is ~760 units tall, so 1.27 is the widest
                                 # it holds (v2 at 1.05 showed the floor's lower edge as a grey band)
    "C61": (384, 405, 2.25),     # 6.1: Don and the robot in his throne (5.10 W5: 2.25 / 1.5 = 1.5); the portrait out
    "F9": (622, 372, 2.60),      # 5.9: Father alone in his chair (a cutaway; Don's move to the throne happens behind it)
    "D6": (390, 360, 2.60),      # Don and the screen, 6.4 (its push ends here) - 6.7
}
SHOT = {
    "1.1b1": "W", "1.1b2": "W", "1.2": "W", "1.4a": "W", "1.4b": "W", "2.1": "W", "2.3": "W", "5.2": "W",
    "5.9": "F9", "5.10": "W5", "6.1": "C61", "6.9": "WX",       # 6.7b keeps its two-shot (452, 360, 1.8): on W6 it was small, Pam half in, the logo cut
    "6.5": "D6", "6.6": "D6", "6.7": "D6",
}
ON = [True]
RUN_SIGN = -1                    # a run of shots on one setup drifts as ONE shot (a slow pull out over the run): a drift
                                 # per shot ended each at another size than the next began (a jump at every cut)
_RUNS = {}
RUN_LEN = {}                     # opt-in (E16 v11): sid -> its old length, so a re-timed shot leaves its run's drift (and
                                 # every other shot in the run) as before


def runs():
    """sid -> (offset into its run, run length) for runs of two or more consecutive shots on one setup"""
    if _RUNS:
        return _RUNS
    import importlib
    order = []
    for a in range(1, 8):
        m = importlib.import_module("rv_film4_act%d" % a)
        order += [(sid, RUN_LEN.get(sid, dur)) for sid, dur, _ in m.SHOTS]
    i = 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and SHOT.get(order[j + 1][0]) and SHOT.get(order[j + 1][0]) == SHOT.get(order[i][0]):
            j += 1
        if j > i and SHOT.get(order[i][0]):
            tot = sum(d for _, d in order[i:j + 1])
            off = 0.0
            for sid, d in order[i:j + 1]:
                _RUNS[sid] = (off, tot); off += d
        i = j + 1
    return _RUNS


NO_DRIFT = {"6.4", "6.9"}         # 6.9: a pull from 1.3 would show the floor's edge               # 6.4's own push lands exactly on D6, where 6.5 opens


def drift(L, sp, sid, t, dur):
    """the life layer's drift; within a run, continuous over the whole run"""
    if ON[0] and sid in NO_DRIFT:
        return sp
    r = runs().get(sid) if ON[0] else None
    if r is None:
        return L.drift(sp, sid, t, dur)
    keep = L.SIGN.get(sid)
    L.SIGN[sid] = RUN_SIGN
    if sid in RUN_LEN:                                    # a shot re-timed inside its run plays the run's old stretch
        t = t * RUN_LEN[sid] / max(dur, 1e-6)
    try:
        return L.drift(sp, sid, r[0] + t, r[1])
    finally:
        if keep is None:
            L.SIGN.pop(sid, None)
        else:
            L.SIGN[sid] = keep


def apply(sid, sp):
    if not ON[0] or sid not in SHOT or not isinstance(sp, dict) or "cam" not in sp:
        return sp
    sp = dict(sp)
    sp["cam"] = SETUPS[SHOT[sid]]
    return sp
