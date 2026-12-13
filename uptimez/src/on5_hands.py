"""Office Noir 5: the hands by the canon (Tomas 29 Nov: "rankos ... vis dar ne pagal kanona" -> "tvarkom").

The canon is DITreneris/uptimez docs/rules-hands-and-phones.md (animator copy docs/rules-hands-and-phones.md). The
audit of 29 Nov found Noir 5's boards drawn past it: no hands_lr, `relax` from the rigs, Father on kit's old hand
(a ball), Sofia's evening glove ending in a ball, the guards' hands balls. setup() puts a board on the canon, the way
episode 16's rv_hands does (its episode-15 modules are not on this branch, so the gate here is our own, below):

  1 left and right   hands_lr.setup() (the canon's file, copied unchanged from uptimez src/hands_lr.py ffe10c7)
  2 the sheet        hands_v4.enable(phone="v4c", handle="v5b") by the caller, after setup()
  3 rest is quiet    hands_ps.reset turns `relax` / `relax_s` into `quiet`
  4 one hand         people(): kit.HAND = hands_ps.hand, so every kit.arm (Father, the Pierrot) ends in the canon's hand
  5 the gate         check(): the drawn hands logged by hands_lr, its own check (two left hands, a thumb away from
                     the body), and the count against the shot's job list (a hand missing from the log was drawn by
                     something else: a ball)
Not covered (said, not hidden): the Client's rig draws its own hand (client_ps), as in episodes 13-16; the robot's
claws are its rig's own. The guards' hands: pending row (silhouette test, 29 Nov).
"""
import contextlib
import kit

_SET = [False]


def setup():
    if _SET[0]:
        return
    import hands_lr
    import hands_ps as hp
    import hands_v4 as hv
    if getattr(hv, "_ORIG", None):
        hv.disable()
    hands_lr.setup()
    keep = hp.reset

    def reset(left="quiet", right="quiet"):
        q = lambda g_: "quiet" if g_ in ("relax", "relax_s") else g_
        return keep(q(left), q(right))
    hp.reset = reset
    hv.ALL_V4C[0] = True
    _SET[0] = True


@contextlib.contextmanager
def people(left="quiet", right="quiet"):
    """kit.arm ends in the canon's hand while people are drawn (4)."""
    import hands_ps as hp
    old = kit.HAND[0]
    kit.HAND[0] = hp.hand
    hp.reset(left, right)
    try:
        yield
    finally:
        kit.HAND[0] = old


def begin():
    import hands_lr
    del hands_lr.LOG[:]
    hands_lr.frame(cut=True)


def check(label, jobs, figures=None, exact=False):
    """jobs: the hands this shot draws through the canon (count). figures: hands per figure in drawing order (e.g.
    [2, 2]): the canon's check pairs hands by distance, and two people seated shoulder to shoulder pair one's right
    hand with the other's left (a false "thumb turned away"); each figure is then checked on its own. Raises on a
    fault."""
    import hands_lr
    log = []
    for r in hands_lr.LOG:                       # a hand drawn again on top (hands_ps.redraw_at: a prop under its fingers)
        if not any(abs(r[2][0] - q[2][0]) < 2 and abs(r[2][1] - q[2][1]) < 2 for q in log):   # is one hand, not a pair
            log.append(r)
    if figures:
        faults, i = [], 0
        for n in figures:
            faults += ["%s (figure %d): %s" % (label, i, f[2]) for f in hands_lr.check(log[i:i + n])]
            i += n
    else:
        faults = ["%s: %s" % (label, f[2]) for f in hands_lr.check(log)]
    if len(log) < jobs:
        faults.append("%s: %d canon hands drawn, the job list has %d (a hand drawn by something else)" % (label, len(log), jobs))
    if exact and len(log) > jobs:                # opt-in (5.3 audit, 30 Nov): a canon hand with no job, e.g. the robot's
        faults.append("%s: %d canon hands drawn, the job list has %d (a hand nobody owns: a rig with its own hands?)" % (label, len(log), jobs))
    print("hand gate %s: %d drawn, %s" % (label, len(log), "PASS" if not faults else "FAIL"))
    for f in faults:
        print("    " + f)
    assert not faults, faults
    return log


ACTIVE = [False]     # a board's CLI sets it for its canon-hands version (v4): the process then draws every hand by the canon


@contextlib.contextmanager
def scope(label, figures=None, jobs=0):
    """For the boards' v4: inside it hands are the canon's (if ACTIVE), and the gate runs at the end."""
    if not ACTIVE[0]:
        yield
        return
    import hands_lr
    import noir2_cast as n2
    import sofia_v4 as sv
    n2.HAND3[0] = True                           # Noir 2's Sofia in her gloves on the series' hand
    old_arm = sv._arm; sv._arm = _sofia_arm      # her trench sleeves (sofia_v4._arm): a ball and a red nail -> the canon's hand
    begin()
    try:
        with hands_lr.shot(), people():
            yield
    finally:
        sv._arm = old_arm
    check(label, jobs, figures)


SOFIA_HANDS = [("quiet", "quiet")]   # her (screen-left, screen-right) hands; None: another drawing makes that hand (a phone_grip)


def _sofia_arm(k, sx, sy, a1, a2, seed, ln=48, w=17):
    """sofia_v4._arm with the canon's hand at the wrist (hands_ps), not its ball and red nail tip."""
    import math
    import sofia_v4 as sv
    import hands_ps as hp
    from kit import cut
    d = lambda a: (math.sin(math.radians(a)), math.cos(math.radians(a)))
    ex, ey = sx + d(a1)[0] * ln, sy + d(a1)[1] * ln
    hx, hy = ex + d(a1 + a2)[0] * ln, ey + d(a1 + a2)[1] * ln
    for (ax, ay, bx, by), col in (((sx, sy, ex, ey), sv.BLOUSE), ((ex, ey, hx, hy), sv.SKIN)):
        ang = math.atan2(by - ay, bx - ax)
        nx, ny = -math.sin(ang) * w / 2, math.cos(ang) * w / 2
        cut(k, [(ax + nx, ay + ny), (bx + nx, by + ny), (bx - nx, by - ny), (ax - nx, ay - ny)], col, shadow=False, lw=2)
    ang = math.atan2(ey - sy, ex - sx)
    nx, ny = -math.sin(ang) * (w / 2 + 2), math.cos(ang) * (w / 2 + 2)
    cx, cy = ex - (ex - sx) * 0.12, ey - (ey - sy) * 0.12
    cut(k, [(cx + nx, cy + ny), (ex + nx, ey + ny), (ex - nx, ey - ny), (cx - nx, cy - ny)], sv.BLOUSE, shadow=False, lw=2)
    g = SOFIA_HANDS[0][0 if sx < 0 else 1]
    if g:
        hp.draw(k, g, hx, hy, w * 1.25, sv.SKIN, d(a1 + a2), -1 if sx < 0 else 1)
    return hx, hy
