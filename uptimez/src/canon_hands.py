"""One way in to the canon's hands, for every new drawing script (30 Nov, hands canon audit v1).

Before this file each episode wired the canon itself (animator's da_hands, rv_hands, on5_hands), each a little
differently: one forgot hands_lr, one kept `relax`, one left kit's old hand on a rig. This is the same wiring, once:

  import canon_hands
  canon_hands.setup()                      # once per process, before anything is drawn
  with canon_hands.shot("2.3", jobs=4):    # one shot: hands keep their side, the gate runs at the end
      for t in times:
          canon_hands.frame()              # before each frame (frame(cut=True) for a new pose)
          with canon_hands.people():       # while people are drawn: every kit.arm ends in the canon's hand
              draw_frame(t)

What setup() does, in the order the rules page asks for it (docs/rules-hands-and-phones.md):
  1 left and right   hands_lr.setup(): the thumb on side arm x sign(sin a), each hand keeps its side through a shot
  2 the sheet        hands_v4.enable(phone="v4c", handle="v5b"): grab, pinch, fist, the phone and the handle as on
                     the class sheet (ACCEPTED in bp_hand_sheet_v4.py), every held phone v4c (ALL_V4C)
  3 rest is quiet    hands_ps.reset's default hand is `relax`, which is not a row of the table; here `relax` and
                     `relax_s` become `quiet`
  4 one hand         people(): kit.HAND is hands_ps.hand, so a rig's kit.arm ends in the canon's hand, not kit's ball
  5 the rows of 30 Nov (hands_v6.py, accepted by Tomas): `palm` and `fist` v6 through hands_ps.draw, the tapered
                     wrist, a `board_two` with a left and a right hand; and, called by name:
                     canon_hands.clutch(k, x, y, w, skin, arm) and canon_hands.wrap_palm(...) (a hold from the palm
                     side: use it where the hold must read; a side-on `grab` did not, in three versions)
  6 pinch v9.1 (1 Dec, hands_v9_pinch.py): hands_ps.draw(k, "pinch", ...) draws its grip; canon_hands.pinch(...,
                     pose="reach"|"grip"|"hold") draws the three poses of the job

Not covered, said and not hidden: a rig that draws its own hand without kit.arm (the Client's client_ps.hand, Mom's
and Noir 2's own `_hand`) is still a second hand system; an episode routes it to hands_ps from the episode (rules page,
"Read this"). The count in check() catches it: a hand the job list has and the log has not was drawn by something else.

Films that shipped never import this file and keep their drawing (the freeze rule). teardown() puts everything back.

  python3 canon_hands.py      the self-test: a planted old-rule pair must fail first, then the canon pair must pass
"""
import contextlib

import kit

PHONE, HANDLE = "v4c", "v5b"                 # the class sheet's accepted rows a film opts in to
_SET = [None]


def _quiet(g):
    return "quiet" if g in ("relax", "relax_s") else g


def setup(phone=PHONE, handle=HANDLE):
    if _SET[0]:
        return
    import hands_lr
    import hands_ps as hp
    import hands_v4 as hv
    if getattr(hv, "_ORIG", None):               # hands_lr must wrap first
        hv.disable()
    hands_lr.setup()
    hv.enable(phone=phone, handle=handle)
    all_v4c = hv.ALL_V4C[0]
    hv.ALL_V4C[0] = True
    keep = hp.reset

    def reset(left="quiet", right="quiet"):
        return keep(_quiet(left), _quiet(right))
    hp.reset = reset
    import hands_v6 as h6
    rows = (dict(hv.DRAW), hp._wrist, hv.board_two)
    hv.DRAW["palm"], hv.DRAW["fist"] = h6.palm, h6.fist
    import hands_v9_pinch as h9                         # 1 Dec (Tomas): pinch v9.1, blind test 2/2 over v8
    hv.DRAW["pinch"] = h9.pinch
    hp._wrist = h6.wrist
    hv.board_two = h6.board_two
    _SET[0] = (hp, keep, hv, all_v4c, rows)


def teardown():
    if not _SET[0]:
        return
    import hands_lr
    hp, keep, hv, all_v4c, rows = _SET[0]
    hv.DRAW.clear(); hv.DRAW.update(rows[0])
    hp._wrist, hv.board_two = rows[1], rows[2]
    hp.reset = keep
    hv.ALL_V4C[0] = all_v4c
    hv.disable()
    hands_lr.teardown()
    _SET[0] = None


def clutch(k, x, y, w, skin, arm):
    """Row clutch, with a side (arm: -1 the screen-left hand)."""
    import hands_v6
    return hands_v6.clutch(k, x, y, w, skin, arm)


def tap_insert(k, x, y, edge, w, skin, cuff=(0.20, 0.22, 0.30), arm=1):
    """Row tap_insert for an INSERT, v10 (Tomas, 8 Dec): the pad at (x, y), the hand's back, a cuffed stub out of the
    frame's edge. At film size the row is still hands_v4.tap_insert (point_t)."""
    import hands_v10_insert
    return hands_v10_insert.tap_insert_v10(k, x, y, edge, w, skin, cuff, arm)


def phone_insert(k, x, y, s, screen, skin, thumb=-1, cuff=(0.20, 0.22, 0.30), stub=True):
    """Row phone_grip for an INSERT, v5 (Tomas, 8 Dec): the palm at (x, y) as v4c, upright. At film size: v4c."""
    import hands_v10_insert
    return hands_v10_insert.phone_v5(k, x, y, s, screen, skin, thumb, cuff, stub)


def pinch(k, x, y, w, skin, d, arm, pose="grip", rim=False):
    """Row pinch v9.1 with its poses (1 Dec): "reach" (open, on the way), "grip" (on the thing), "hold" (the same
    contact, the wrist turned). rim=True draws a thin rim from the contact point outward (a sheet, a test); in a film
    the thing held is drawn by the film, its edge at the contact point (hands_v9_pinch.RIM_X along d from the hand)."""
    import hands_v9_pinch
    return hands_v9_pinch.draw(k.c, x, y, w, skin, d, arm, pose, rim)


def wrap_palm(c, x, y, w, ang, skin, arm=1, part="all", handle=None):
    """Row wrap_palm: "back" before the object, "front" after it (hands_v6.wrap_palm)."""
    import hands_v6
    return hands_v6.wrap_palm(c, x, y, w, ang, skin, arm, part, handle)


@contextlib.contextmanager
def people(left="quiet", right="quiet"):
    """kit.arm ends in the canon's hand while people are drawn."""
    import hands_ps as hp
    old = kit.HAND[0]
    kit.HAND[0] = hp.hand
    hp.reset(left, right)
    try:
        yield
    finally:
        kit.HAND[0] = old


def frame(cut=False):
    import hands_lr
    hands_lr.frame(cut=cut)


def faults(jobs=0, figures=None):
    """The canon's faults in what was drawn since the shot began. jobs: how many hands the shot's job list has.
    figures: hands per figure in drawing order ([2, 2]); hands_lr pairs hands by distance, and two people shoulder to
    shoulder pair one's right hand with the other's left, so each figure is then checked on its own."""
    import hands_lr
    log = []
    for r in hands_lr.LOG:                       # a hand drawn again on top (a prop under its fingers) is one hand
        if not any(q[0] == r[0] and abs(r[2][0] - q[2][0]) < 2 and abs(r[2][1] - q[2][1]) < 2 for q in log):
            log.append(r)
    out = []
    if figures:
        frames = {}
        for r in log:
            frames.setdefault(r[0], []).append(r)
        for rows in frames.values():
            i = 0
            for n, fig in zip(figures, range(len(figures))):
                out += ["figure %d: %s" % (fig, f[2]) for f in hands_lr.check(rows[i:i + n])]
                i += n
        out += [f[2] for f in hands_lr.check(log) if f[2].startswith("thumb changed")]
    else:
        out = [f[2] for f in hands_lr.check(log)]
    per_frame = {}
    for r in log:
        per_frame[r[0]] = per_frame.get(r[0], 0) + 1
    short = [f for f, n in per_frame.items() if n < jobs]
    if jobs and (short or not per_frame):
        out.append("%d canon hands drawn, the job list has %d (a hand drawn by something else)"
                   % (min(per_frame.values()) if per_frame else 0, jobs))
    return out


@contextlib.contextmanager
def shot(label, jobs=0, figures=None, strict=True):
    """One shot. Hands keep their side inside it; at its end the gate prints PASS or FAIL and, if strict, raises."""
    import hands_lr
    hands_lr.reset_log()
    hands_lr.frame(cut=True)
    with hands_lr.shot():
        yield
    bad = faults(jobs, figures)
    print("canon hands %s: %s" % (label, "PASS" if not bad else "FAIL"))
    for f in bad:
        print("    " + f)
    if strict and bad:
        raise AssertionError(bad)


def _pair(c, old=False):
    """Two forearms hanging a little apart, a hand on each: the pose that gave two left hands."""
    import math
    import hands_lr
    import hands_ps as hp
    k = kit.Ctx(c, 0)
    hands_lr.MODE[0] = "old" if old else "fix"
    try:
        for arm, x, a in ((-1, 80, 100), (1, 160, 80)):
            d = (math.cos(math.radians(a)), math.sin(math.radians(a)))
            hp.draw(k, "quiet", x, 120, 17, (0.96, 0.77, 0.66), d, arm)
    finally:
        hands_lr.MODE[0] = "fix"


def selftest():
    import cairo
    c = cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32, 240, 240))
    setup()
    res = {}
    for name, old, jobs in (("plant: the old thumb rule", True, 2), ("plant: one hand missing", False, 3),
                            ("the canon pair", False, 2)):
        try:
            with shot(name, jobs=jobs):
                _pair(c, old)
            res[name] = True
        except AssertionError:
            res[name] = False
    teardown()
    ok = (not res["plant: the old thumb rule"]) and (not res["plant: one hand missing"]) and res["the canon pair"]
    print("self-test:", "pass" if ok else "FAIL %s" % res)
    return ok


if __name__ == "__main__":
    import sys
    sys.exit(0 if selftest() else 1)
