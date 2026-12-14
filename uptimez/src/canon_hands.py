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
  7 quiet v8 (11 Dec, hands_v8_quiet.py): the resting hand, a relaxed curl, one outline with the wrist
  8 handle_grip at film size (13 Dec, edition 2026-12-13, hands_v13_handle.py): a grip narrower than HANDLE_SMALL_PX on
                     the device is drawn by v6 (one outline, the fingers one shape); v5b above it
  6 pinch v9.1 (1 Dec, hands_v9_pinch.py): hands_ps.draw(k, "pinch", ...) draws its grip; canon_hands.pinch(...,
                     pose="reach"|"grip"|"hold") draws the three poses of the job

Not covered, said and not hidden: a rig that draws its own hand without kit.arm (the Client's client_ps.hand, Mom's
and Noir 2's own `_hand`) is still a second hand system; an episode routes it to hands_ps from the episode (rules page,
"Read this"). The count in check() catches it: a hand the job list has and the log has not was drawn by something else.

Films that shipped never import this file and keep their drawing (the freeze rule). teardown() puts everything back.

  python3 canon_hands.py      the self-test: a planted old-rule pair must fail first, then the canon pair must pass
"""
import math
import contextlib

import kit

PHONE, HANDLE = "v4c", "v5b"                 # the class sheet's accepted rows a film opts in to
_SET = [None]
TAPER = [False]      # force the tapered arm on in any edition (sheets); editions from 2026-12-11b have it on


def _quiet(g):
    return "quiet" if g in ("relax", "relax_s") else g


# Editions (Tomas 11 Dec: "sutvarkyk"): a film that was approved keeps the canon it was drawn with. Its scripts call
# setup(edition="2026-12-10"); a new film calls setup() and gets CURRENT. A row accepted later is a new edition, never a
# change to an old one. What each edition draws, beyond 30 Nov's wiring (all of them have that):
EDITIONS = {
    "2026-12-10": {"quiet": "v6", "taper": False},   # every script that called setup() before 11 Dec
    "2026-12-11": {"quiet": "v8", "taper": False},   # quiet v8 (blind test 4/4); the taper waits for its own pick
    "2026-12-11b": {"quiet": "v8", "taper": True},   # + arm_taper (Tomas 11 Dec: "įeina"; sheet arm_taper_v1)
    "2026-12-13": {"quiet": "v8", "taper": True, "handle_small": True},   # + handle_grip v6 at film size (Tomas 13 Dec:
}                                                    # "A"; blind test 2/2, docs/hands-handle-grip-test-v6.md)
CURRENT = "2026-12-13"
HANDLE_SMALL_PX = 20.0   # a handle grip narrower than this, in px of a 540-wide frame, is drawn by v6 (hands_v13_handle)


def _frame_px(c, w):
    """the grip's width as the viewer sees it: device px scaled to a 540-wide frame (a film drawn at 2x for 1080, or a
    still drawn at 1080 and cropped, counts as 540); a surface narrower than 300 px (a sheet tile, a scratch) as is"""
    px = abs(c.user_to_device_distance(w, 0)[0])
    try:
        sw = c.get_group_target().get_width()
    except Exception:
        sw = 0
    return px * 540.0 / sw if sw >= 300 else px


def setup(phone=PHONE, handle=HANDLE, edition=None):
    if _SET[0]:
        if edition and _SET[0][5] != edition:
            raise RuntimeError("canon_hands: set up as edition %s, asked for %s in the same process" % (_SET[0][5], edition))
        return
    edition = edition or CURRENT
    ed = EDITIONS[edition]
    import hands_lr
    import hands_ps as hp
    import hands_v4 as hv
    if getattr(hv, "_ORIG", None):               # hands_lr must wrap first
        hv.disable()
    if TAPER[0] or ed["taper"]:                  # before hands_lr: it wraps whatever kit.arm is now
        import arm_taper
        arm_taper.enable()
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
    if ed["quiet"] == "v8":                             # 11 Dec (Tomas): quiet v8, the curl, blind test 4/4 over v6
        import hands_v8_quiet as q8
        hv.DRAW["quiet"] = q8.quiet_v8
    hp._wrist = h6.wrist
    hv.board_two = h6.board_two
    v5b = hv.handle_grip_v5b
    if ed.get("handle_small"):                          # 13 Dec (Tomas "A"): v6 for a grip at film size, v5b above it
        import hands_v13_handle as h13

        def handle_grip(c, x, y, w, ang, skin, arm=1, handle=None, part="all", ink=None):
            if _frame_px(c, w) < HANDLE_SMALL_PX:
                return h13.handle_grip_v6(c, x, y, w, ang, skin, arm, handle, part, ink)
            return v5b(c, x, y, w, ang, skin, arm, handle, part, ink)
        hv.handle_grip_v5b = handle_grip
    _SET[0] = (hp, keep, hv, all_v4c, rows + (v5b,), edition)


def teardown():
    if not _SET[0]:
        return
    import hands_lr
    hp, keep, hv, all_v4c, rows, _ed = _SET[0]
    hv.DRAW.clear(); hv.DRAW.update(rows[0])
    hp._wrist, hv.board_two = rows[1], rows[2]
    hv.handle_grip_v5b = rows[3]
    hp.reset = keep
    hv.ALL_V4C[0] = all_v4c
    hv.disable()
    hands_lr.teardown()
    import arm_taper
    arm_taper.disable()
    _SET[0] = None


def clutch(k, x, y, w, skin, arm):
    """Row clutch, with a side (arm: -1 the screen-left hand)."""
    import hands_v6
    return hands_v6.clutch(k, x, y, w, skin, arm)


def cuffed_wrist(k, hx, hy, w, d, part="front", toward=None, pull=0.0):
    """Row cuffed_wrist (Tomas, 11 Dec; silhouettes 2/2; v2 a ring after the review): a toy cuff round the wrist right
    behind the rig's hand, in two passes round the rig (part="back" before it, "front" after); its loop turns toward
    `toward` as `pull` goes 0..1. Returns the loop's centre; the chain is hands_cuff.chain (fixed links)."""
    import hands_cuff
    return hands_cuff.cuffed_wrist(k, hx, hy, w, d, part, toward, pull)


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


def sheet_hold(k, x, y, w, skin, d, arm, part="all"):
    """Row sheet_hold (14 Dec, Tomas): one hand on a sheet's side edge, the sheet seen from the front. (x, y) the
    wrist, d the forearm's direction, arm the thumb's side (hands_lr.side). Call with part="back", draw the sheet with
    its edge at sheet_edge(...), running on along d, then call with part="front" (the four fingers over its front)."""
    import hands_v14_sheet
    return hands_v14_sheet.sheet_hold(k.c, x, y, w, d, skin, arm, part)


def sheet_edge(x, y, w, d):
    """Where the sheet's edge crosses a sheet_hold hand whose wrist is at (x, y)."""
    import hands_v14_sheet
    return hands_v14_sheet.edge_point(x, y, w, d)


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



# ---------------------------------------------------------------- arms and holds (Prompt Telephone, Tomas 9 Dec)
# "Visi daiktų laikymai blogi" and "alkūnės, ar taip kas nors laiko?": three canon gaps behind one day of bad arms.
# grip(): wrap_palm attached at the arm's end, the thing across the forearm, its direction from the arm.
# arm_ik(): two fixed bones, the elbow LOW by default (lesson 262's ELBOW_RULE).
# tool_reach(): a thing out of reach is reached by a long tool across the fist, never by lifting the elbow.
# hands_lr.check_arms() gates the result: ELBOW (chicken wing) and FOLD (outside 74-145 degrees).

ELBOW_MIN, ELBOW_MAX = 74.0, 145.0          # the elbow's inner angle on a reach (lessons 262, 268)
ELBOW_MIN_ON_BODY = 40.0                    # a hand on its own chest, mouth or ear (the over-the-mouth row: bend <= 140)


def grip(hx, hy, w, d, flip=1):
    """Row wrap_palm, attached the canon way. (hx, hy): where the rig's arm ends; w: the hand's width there; d: the
    forearm's direction toward the hand. The wrist sits on the arm's end (hands_v6.wrap_wrist_anchor, inverted), the
    thing crosses the forearm (a fist holds across, never along), flip picks which end of the thing points 'up'.
    Returns (cx, cy, ang, w, side): wrap_palm(c, cx, cy, w, ang, skin, side, "back"), the thing along ang through
    (cx, cy), then "front"."""
    w = w * 0.8
    ang = math.atan2(d[1], d[0]) - flip * math.pi / 2
    ox, oy = flip * 1.30 * w, 0.06 * w
    a = ang - math.pi / 2
    return (hx - (ox * math.cos(a) - oy * math.sin(a)), hy - (ox * math.sin(a) + oy * math.cos(a)), ang, w, flip)


def arm_ik(shoulder, hand, l1, l2, elbow="low", side=1):
    """Two bones of FIXED length (of_scenes.ik2). elbow: "low" (the lower solution: the default, lesson 262) or "out"
    (away from the body, `side` = the arm's screen side; for akimbo and phones at the ear, lesson 268).
    A hand out of reach is pulled in to 0.97 of full length: shorten the travel, never stretch.
    Returns (elbow, hand) on screen."""
    sx, sy = shoulder
    dx, dy = hand[0] - sx, hand[1] - sy
    r = math.hypot(dx, dy) or 1e-6
    d = min(r, 0.97 * (l1 + l2))
    ux, uy = dx / r, dy / r
    a = (l1 * l1 - l2 * l2 + d * d) / (2 * d)
    h = math.sqrt(max(0.0, l1 * l1 - a * a))
    cands = [(sx + ux * a - uy * h * sg, sy + uy * a + ux * h * sg) for sg in (1, -1)]
    e = max(cands, key=(lambda p: p[1]) if elbow == "low" else (lambda p: p[0] * side))
    return e, (sx + ux * d, sy + uy * d)


def inner_angle(shoulder, elbow, hand):
    a = (shoulder[0] - elbow[0], shoulder[1] - elbow[1]); b = (hand[0] - elbow[0], hand[1] - elbow[1])
    n = math.hypot(*a) * math.hypot(*b) or 1e-6
    return math.degrees(math.acos(max(-1.0, min(1.0, (a[0] * b[0] + a[1] * b[1]) / n))))


def tool_reach(shoulder, l1, l2, tip, length, a1_range=(5.0, 60.0), flip=1, prev=None):
    """A target out of the arm's reach (a word high on a board): the elbow stays below the shoulder and by the side,
    the bend inside ELBOW_MIN..ELBOW_MAX, and a long tool held across the fist (a giant marker, a pointer) reaches it.
    Kit angles from straight down (+ = screen right); the arm on the screen-right side. Solves both bones for the
    tool's tip on `tip`; of the solutions, the one nearest `prev` (a1, a2): one target path, no pops.
    Returns (a1, a2, tip_error_px). Pick `length` so the error stays under a few px along the whole path."""
    best = None
    for i in range(111):
        a1 = a1_range[0] + (a1_range[1] - a1_range[0]) * i / 110
        r1 = math.radians(a1)
        ex, ey = shoulder[0] + math.sin(r1) * l1, shoulder[1] + math.cos(r1) * l1
        for j in range(143):
            a2 = (180.0 - ELBOW_MAX) + (ELBOW_MAX - ELBOW_MIN) * j / 142
            r12 = math.radians(a1 + a2)
            dd = (math.sin(r12), math.cos(r12))
            hx, hy = ex + dd[0] * l2, ey + dd[1] * l2
            ang = math.atan2(dd[1], dd[0]) - flip * math.pi / 2
            tx, ty = hx + length * math.cos(ang), hy + length * math.sin(ang)
            err = math.hypot(tx - tip[0], ty - tip[1])
            cost = err + (0.05 * (abs(a1 - prev[0]) + abs(a2 - prev[1])) if prev else 0.0)
            if best is None or cost < best[0]:
                best = (cost, a1, a2, err)
    return best[1], best[2], best[3]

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
    ok = arms_selftest() and ok
    print("self-test:", "pass" if ok else "FAIL %s" % res)
    return ok


def arms_selftest():
    """The 9 Dec faults as plants: each must be caught, and the fixes must pass."""
    sh, bone = (224.0, 664.0), 88.8
    plants = {
        "Pam's old marker arm (elbow up, over the shoulder)": arm_check(sh, (268, 587), (341, 638)),
        "Don's L slam (elbow at shoulder height)": arm_check(sh, (312, 670), (312, 758)),
        "a folded lump (inner 40)": arm_check(sh, (224, 753), (254, 670)),
        "Don's slam too near his body (elbow into the torso)": arm_check((267, 565), (301, 645), (216, 663), inward=1),
    }
    e, h = arm_ik(sh, (330, 700), bone, bone, "low")
    a1, a2, err = tool_reach(sh, bone, bone, (270, 241), 500.0)
    r1, r12 = math.radians(a1), math.radians(a1 + a2)
    el = (sh[0] + math.sin(r1) * bone, sh[1] + math.cos(r1) * bone)
    ha = (el[0] + math.sin(r12) * bone, el[1] + math.cos(r12) * bone)
    fixes = {"arm_ik low": arm_check(sh, e, h), "tool_reach to a word 420 px up": arm_check(sh, el, ha),
             "the slam landed further out": arm_check((267, 565), (241, 648), (156, 663), inward=1),
             "a palm on his own chest (hand inward, elbow out)": arm_check((230, 600), (205, 682), (284, 652), inward=1),
             "tool tip on target": [] if err < 3 else ["tip off by %.1f" % err]}
    ok = all(plants.values()) and not any(fixes.values())
    print("arms self-test:", "pass" if ok else "FAIL plants %s fixes %s" % (plants, fixes))
    return ok


def arm_check(shoulder, elbow, hand, inward=None):
    """One arm's faults (the rules in docs/rules-hands-and-phones.md, The arm): ELBOW, FOLD and TUCK.
    inward: +1 or -1, the screen x direction from this shoulder toward the body's middle (the other shoulder);
    None: not known, TUCK is not checked."""
    out = []
    bone = math.hypot(elbow[0] - shoulder[0], elbow[1] - shoulder[1]) or 1e-6
    if elbow[1] < shoulder[1] + 0.15 * bone and hand[1] > elbow[1] + 0.3 * bone:
        out.append("ELBOW: elbow at or over the shoulder, the hand hanging below it (a chicken wing)")
    if inward:
        hand_out = -(hand[0] - shoulder[0]) * inward                   # how far the hand is to the arm's own side
        elbow_in = (elbow[0] - shoulder[0]) * inward                   # how far the elbow is toward the body's middle
        if hand_out > 0.25 * bone and elbow_in > 0.15 * bone:
            out.append("TUCK: the hand out to the arm's side, the elbow %.0f px inside the shoulder (the upper arm "
                       "folds into the torso; move the target away from the body)" % elbow_in)
    ang = inner_angle(shoulder, elbow, hand)
    hanging = hand[1] > elbow[1] > shoulder[1] and abs(hand[0] - shoulder[0]) < 0.5 * bone
    on_body = math.hypot(hand[0] - shoulder[0], hand[1] - shoulder[1]) < 0.9 * bone
    lo = ELBOW_MIN_ON_BODY if on_body else ELBOW_MIN
    if ang < lo or (ang > ELBOW_MAX and not hanging):
        out.append("FOLD: elbow inner angle %.0f (canon %d-%d; a hand on its own body from %d; a straight hanging "
                   "arm excepted)" % (ang, ELBOW_MIN, ELBOW_MAX, ELBOW_MIN_ON_BODY))
    return out


if __name__ == "__main__":
    import sys
    sys.exit(0 if selftest() else 1)
