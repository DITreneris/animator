"""v5.3 (13 Dec, Tomas: "Sofijos YES ... didelė problema", "Dono ranka ... keista", "Bet mes turim kanoną?" -> "Taip").

The paddle hands, by the canon's rows (docs/rules-hands-and-phones.md):

- Sofía's YES: row "A hold that must read (a stick, a torch, a handle grabbed)" -> `wrap_palm`, attached the canon way
  (`canon_hands.grip`: the wrist on the end of her own arm, the stick ACROSS the forearm, "to aim the thing, move the
  arm"). Her arm is turned so the forearm runs almost level toward her head and the stick stands nearly upright:
  `back` (wrist and palm), the paddle, then `front` (fingers round it, thumb over). Her rig's ball is off for that
  arm only (sofia_v4.NO_BALL); her other hand is unchanged.
- Don's push, close-up (s_push_cu): row `press_two` (hands_v11_press, synced from uptimez 13 Dec): the hand from the
  frame's edge on his side, back of the hand, tapered wrist, forearm and cuff, both pads ON the paddle's top rim. His
  own rig arm stays down in that shot (one hand per wrist).

The canon is set up only around these draws (canon_hands.setup / teardown): no other hand in the film moves.
"""
import math
import canon_hands as ch
import hands_v11_press as h11
import sofia_bc as sb
import sofia_v4 as sf
import don_bc as db
import props_bc as props
import hands_ps as hp
import kit


def kit_null(k):
    import cairo
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, 4, 4)
    c = cairo.Context(surf); c.set_matrix(k.c.get_matrix())
    return kit.Ctx(c, k.boil)

ON = [True]
YES_UP = (-12, 24, 40, 130)        # D (Tomas): the same low hold as s_push, so the paddle waits under Don's hand
#       # s_true: elbow out by her hair, the forearm up and a little in
TRUE_CAM_DX = 105
TRUE_CAM_DY = -20
TRUE_CAM_Z = 1.15
TILT = [0.0]
PUSH_TILT = 0.55                    # radians the press turns the paddle away from him
DEBUG = [False]
MODE = ["fist"]                    # "fist": the stick along the forearm, a fist round it (the bottle row); "wrap": across
SOF_W = 15                         # her hand's width (the rig arm's width; the class sheet's female width)
PADDLE_POSE = (-12, 24, 120, 150)    # elbow out, the forearm nearly level toward her head: the stick across it stands up
PADDLE_DOWN = (-12, 24, 80, 190)    # pushed: the elbow drops, the forearm stays level, so the paddle goes down upright
PRESS_W = 64                       # Don's insert hand, screen px at 540 wide
PRESS_ANG = math.pi - 0.55         # from the right edge, down and in onto the rim
DON_CUFF = db.BLAZER
CU_CAM = (754, 586, 3.4)           # the close-up: the disc, her fist under it and his forearm in; his headset out
DON_W = 17
FINGER = 1.5
STEP = -55
FD = (-0.45, 0.89)                 # the index's line onto the rim: down and in
WRIST_MAX = 40
LOW = (-12, 24, 40, 130)           # s_push: the paddle at her shoulder, the disc by her chin ("unimpressed": no higher)
LOW_DOWN = (-12, 24, 18, 98)       # pushed down and out
                         # he leans in toward her as he stands


class canon:
    def __enter__(self):
        self.was = bool(ch._SET[0])
        if not self.was:
            ch.setup()

    def __exit__(self, *e):
        if not self.was:
            ch.teardown()


def _dir(a1, a2):
    f = math.radians(a1 + a2)
    return math.sin(f), math.cos(f)


def setup(A, B):
    if MODE[0] == "wrap":
        sb.POSES["paddle"] = PADDLE_POSE
    _sofia = sb.sofia
    _arm = sf._arm
    LAST = {}

    def sofia(k, x, feet, s=1.0, pose="stand", face_kind="neutral", look=(0, 0), lag=(0, 0), seed=7, badge=True,
              lean=0.0, mouth=None, sparkle=0.0, paddle=None, pen_drop=None, blush=None):
        if not (ON[0] and paddle):
            return _sofia(k, x, feet, s, pose, face_kind, look, lag, seed, badge, lean, mouth, sparkle, paddle, pen_drop,
                          blush)
        n = [0]
        ARM2 = {}

        def arm(*a, **kw):
            n[0] += 1
            if n[0] != 2:
                return _arm(*a, **kw)
            ARM2.update(m=a[0].c.get_matrix(), a=a, kw=kw)
            sf.NO_BALL[0] = True
            try:
                return _arm(*a, **kw)
            finally:
                sf.NO_BALL[0] = False
        sf._arm = arm
        try:
            out = _sofia(k, x, feet, s, pose, face_kind, look, lag, seed, badge, lean, mouth, sparkle, None, pen_drop,
                         blush)
        finally:
            sf._arm = _arm
        a = sb.POSES.get(pose) if isinstance(pose, str) else pose
        hx, hy = out["hands"][1]
        d = _dir(a[2], a[3])
        if MODE[0] == "fist" and a[2] > 120 and ARM2:              # raised over her head: the arm again, over her hair
            c = k.c; c.save(); c.set_matrix(ARM2["m"])
            sf.NO_BALL[0] = True
            try:
                _arm(*ARM2["a"], **ARM2["kw"])
            finally:
                sf.NO_BALL[0] = False
            c.restore()
        if MODE[0] == "fist":                                      # the rig's own paddle line, then the fist over it
            rr = 0.12 - TILT[0]
            props.paddle(k, hx + 1 * s, hy - 2 * s, 0.9 * s, rr, paddle, seed + 90)
            with canon():
                import hands_ps as hp
                hp.draw(k, "fist", hx, hy, SOF_W * s, sf.SKIN, d, 1)
            disc = (hx + 1 * s + math.sin(rr) * 52 * 0.9 * s, hy - 2 * s - math.cos(rr) * 52 * 0.9 * s)
            LAST.update(disc=disc, rim=k.c.user_to_device(disc[0] + 8 * s, disc[1] - 25 * s))
            out["disc"] = disc
            return out
        cx, cy, ang, w, side = ch.grip(hx, hy, SOF_W * s, d, flip=1)
        rot = ang + math.pi / 2                                    # the paddle's stick runs along ang, the disc at its far end
        if math.cos(rot) < 0:                                      # the disc up, never down
            ang += math.pi; rot += math.pi
        with canon():
            ch.wrap_palm(k.c, cx, cy, w, ang, sf.SKIN, side, "back")
            props.paddle(k, cx, cy, 0.9 * s, rot, paddle, seed + 90)
            ch.wrap_palm(k.c, cx, cy, w, ang, sf.SKIN, side, "front")
        disc = (cx + math.sin(rot) * 52 * 0.9 * s, cy - math.cos(rot) * 52 * 0.9 * s)
        LAST.update(disc=disc, rim=k.c.user_to_device(disc[0] + 8 * s, disc[1] - 25 * s))
        out["disc"] = disc
        return out
    sb.sofia = sofia

    S, X, SHOT, CUR, lerp, seg = A.S, A.X, A.SHOT, A.CUR, A.lerp, A.seg
    import don_mf as dm
    REST = dm.ik(-1, -24, db.BT + 108)                              # his screen-left arm as it rests (POSE_PEN's)

    def reach(x, feet, tip):
        """Don's screen-left arm, standing, down onto tip with the elbow low. The index comes down-left onto the rim
        (FD); the wrist bend toward the forearm is capped at WRIST_MAX degrees."""
        sh = (x - 40, feet + db.BT + 14)
        fd = FD
        for _ in range(4):                                         # the wrist where the finger as drawn ends on tip
            w_ = (tip[0] - fd[0] * FINGER * DON_W, tip[1] - fd[1] * FINGER * DON_W)
            e, h = ch.arm_ik(sh, w_, 48, 48, elbow="low")
            fa = math.atan2(h[1] - e[1], h[0] - e[0]); ta = math.atan2(FD[1], FD[0])
            bend = (ta - fa + math.pi) % (2 * math.pi) - math.pi
            bend = max(-math.radians(WRIST_MAX), min(math.radians(WRIST_MAX), bend))
            fd = (math.cos(fa + bend), math.sin(fa + bend))
        a1 = math.degrees(math.atan2(e[0] - sh[0], e[1] - sh[1]))
        a2 = math.degrees(math.atan2(h[0] - e[0], h[1] - e[1])) - a1
        return (a1, a2), fd

    def _push(k, f, rise=1.0, arm=1.0, close=False, base=None):
        """He stands behind the paddle: Don first, then Sofía and her paddle over his jacket, then his index on top."""
        sb.POSES["_a"] = lerp(LOW, LOW_DOWN, f)
        TILT[0] = PUSH_TILT * max(0.0, (f - 0.45) / 0.55)          # pressed on its rim, the paddle turns about her fist
        import bc_set as _bs
        _cb = _bs.ms.chair_back
        _bs.ms.chair_back = lambda kk, cx, *a, **kw: _cb(kk, cx - STEP * rise if cx == X["don"] else cx, *a, **kw)
        try:                                                        # his chair rolled back with him as he stood
            S.backdrop(k, 0.0, "proceed_looks" if CUR["t"] > SHOT["s_push"]["t0"] + 0.3 else "idle")
        finally:
            _bs.ms.chair_back = _cb
        ghost = kit_null(k)
        so = B.sofia(ghost, "_a", "unimpressed", look=(1, -0.2), paddle="YES")      # where the paddle will be
        dx, dy = so["disc"]
        tip = (dx + 4, dy - 25)                                     # the index pad on the disc's top rim
        x, feet = X["don"] - STEP * rise, S.SEAT - S.SEAT_DROP * rise
        (a1, a2), d = reach(x, feet, tip)
        if close:                                                   # the close-up's hand is the insert hand (press_two)
            arm = 0.0
        pose = lerp(REST, (a1, a2), arm) + db.POSE_PEN[2:]
        o = B.don_up(k, x, pose, "flat", feet=feet, look=(-1, 0.6), tense=True, board=None)
        hx, hy = o["hands"][0]
        B.sofia(k, "_a", "unimpressed", look=(0.7, -0.9) if close and f > 0.55 else (1, -0.2), paddle="YES")
        if DEBUG[0]:
            k.c.set_source_rgb(1, 0, 0); k.c.arc(tip[0], tip[1], 2, 0, 7); k.c.fill()
        if arm > 0.6:
            with canon():
                hp.draw(k, "point", hx, hy, DON_W, db.SKIN, d, -1)
        B.pam(k, face="peer")
        S.table(k, phone="still")
        LAST["tip"] = k.c.user_to_device(*tip)
        if close and base is not None:                              # the insert hand, in screen space, under the light
            c = k.c; c.save(); c.set_matrix(base)
            t_ = c.device_to_user(*LAST["tip"])
            with canon():
                h11.press_from_left(k, t_, db.SKIN, DON_CUFF, PRESS_W, 1, PRESS_ANG)
            c.restore()

    def a_push(k):
        d_ = CUR["d"]
        # the wide: he gets up and reaches for it; the press itself is the close-up's (the action carries over the cut)
        B.world(k, "sofia_don", lambda: _push(k, 0.0, rise=A.back(seg(0.05, 0.45)), arm=seg(0.35, 0.9)))

    def a_push_cu(k):
        f = 0.45 + 0.55 * seg(0.05, CUR["d"] * 0.6)
        base = k.c.get_matrix()
        B.world(k, CU_CAM, lambda: _push(k, f, close=True, base=base))
        B.HEADS.clear(); B.QA["faces"][:] = []
    A.ANIM["s_push"], A.ANIM["s_push_cu"] = a_push, a_push_cu

    # s_true: YES over her head. The elbow out beside her hair, the forearm up and in, so the arm (drawn over the hair)
    # never crosses her face; the camera a little right so the disc is whole in frame.
    sb.POSES["yes_up"] = YES_UP
    _true = A.ANIM["s_true"]

    def a_true(k):
        cam = B.CAM["sofia_say"]
        B.CAM["sofia_say"] = B.CAM["sofia_don"]                     # D1: the push's own two-shot, already approved
        say = B.SAY["s_true"]                                       # in that two-shot the frame's edge is on her left and
        B.SAY["s_true"] = (say[0], say[1], "T", say[3], {})        # Don on her right: the box over her, as Don's "T" at
        try:                                                        # the table (rules-bubbles: a face on either side)
            _true(k)
        finally:
            B.CAM["sofia_say"] = cam
            B.SAY["s_true"] = say
    A.ANIM["s_true"] = a_true
