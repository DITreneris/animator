"""Episode 15 on the hands canon (13 Dec, Tomas: "A. bring the canon files in"; 15b now, 15a right after).

The function check (da_15b_hands_by_function_v1.png) found 15b's hands drawn by episode 15's own library, hand_lib_v4
(Don, Pam, Mom, Father at the mug), and the Client's by episode 13's cartoon hand (client_ps.hand). The canon
(DITreneris/uptimez docs/rules-hands-and-phones.md, rule 6b: "the gate checks the function, not the job's name") names
both as not the canon. Here, opt-in, nothing drawn by default changes:

  setup()   canon_hands.setup() (the current edition: quiet v8, palm/fist v6, pinch v9.1, the tapered arm, hands_lr),
            then episode 15's two other hand systems routed to the canon's functions, at the same wrist, the same width
            and the same thumb side (hands_lr):
              hand_lib_v4.draw_lr: RELAXED -> quiet, PALM -> palm, FIST -> fist, GRAB -> grab, POINT -> point
                                   (hands_ps); PINCH -> canon_hands.pinch (v9.1, grip); CLUTCH -> canon_hands.clutch;
                                   CUP_GRIP -> hands_v4.handle_grip_v5b round the handle (the canon: "a mug is held by
                                   its handle (handle_grip)"), back of the hand before the mug, the fingers after it.
                                   SAUCER_SUPPORT stays the library's (a pending row, as episode 16 kept it).
              client_ps.hand:      through hands_ps, the rig's styles to the canon's rows (episode 16's CLIENT_CANON,
                                   animator main rv_hands.py, copied): fist -> quiet, point -> point, palm -> palm.
  LOG       every routed hand: (pose, row) for the stills sheet and the report.
"""
import math

ON = [False]
LOG = []
ROW = {"RELAXED": "quiet", "PALM": "palm", "FIST": "fist", "GRAB": "grab", "POINT": "point"}
CLIENT_ROW = {"fist": "quiet", "point": "point", "palm": "palm"}
_ORIG = {}
GRIP_W = 0.80                                                    # handle_grip_v5b's w for the library hand's w


def client_hand(k, hx, hy, w, skin, seed, d, side):
    """animator main rv_hands.client_hand (episode 16, 29 Nov), as it is there."""
    import client_ps
    import hands_ps as hp
    g = CLIENT_ROW.get(client_ps._STYLE.get("now", "fist"), "quiet")
    if skin == client_ps.OIL:
        skin = client_ps.HAND_OIL
    arm = 1 if hx > 0 else -1                                   # (the rig draws about its centre: the screen side)
    aim = client_ps._STYLE.get("aim_dev") if g == "point" else None
    if aim:                                                     # (as client_ps.hand: the hand turns at the wrist so the
        ax_, ay_ = k.c.device_to_user(*aim)                     # finger aims at the target; the canon: a fingertip aimed
        n_ = math.hypot(ax_ - hx, ay_ - hy) or 1.0              # down is point_t)
        d = ((ax_ - hx) / n_, (ay_ - hy) / n_)
        if d[1] > 0.35:
            g = "point_t"
    LOG.append(("client:" + client_ps._STYLE.get("now", "fist"), g))
    return hp.draw(k, g, hx, hy, w * 1.25, skin, d, arm)


def _routed(lib):
    def draw_lr(k, pose, x, y, d, w, skin, arm, obj=None, back_obj=None, reach=None):
        import hands_lr as lr
        import hands_ps as hp
        import hand_lib_v4 as hl
        if pose == "SAUCER_SUPPORT" or pose not in ROW and pose not in ("PINCH", "CLUTCH", "CUP_GRIP"):
            return lib(k, pose, x, y, d, w, skin, arm, obj=obj, back_obj=back_obj, reach=reach)
        ang = math.atan2(d[1], d[0])
        s = lr.side(arm, d)                                     # (the side the library would have used: the callers find
        if lr._SHOT[0] is not None:                             # their contacts with it)
            s = lr._SHOT[0].setdefault(lr._IDX[0], s)
        lr._IDX[0] += 1
        if pose == "CUP_GRIP":
            import hands_v4 as hv
            P = hl.to_screen("CUP_GRIP", x, y, ang, w, s, hl.contact("CUP_GRIP", "handle"))
            hw = GRIP_W * w
            # the handle stands upright (the axis straight down the screen); of the two hands, the one whose wrist
            # anchor is nearer the library's wrist (the arm runs into it)
            ga = math.pi / 2
            sa = min((1, -1), key=lambda a_: math.hypot(*(p_ - q_ for p_, q_ in zip(hv.wrist_anchor_v5b(P[0], P[1], hw, ga, a_), (x, y)))))
            hv.handle_grip_v5b(k.c, P[0], P[1], hw, ga, skin, arm=sa, part="back")
            if back_obj:
                back_obj(k)
            hv.handle_grip_v5b(k.c, P[0], P[1], hw, ga, skin, arm=sa, part="front")
            if obj:
                obj(k)
            LOG.append((pose, "handle_grip_v5b"))
            return ang, s
        if back_obj:
            back_obj(k)
        if pose == "PINCH":
            import canon_hands as ch
            ch.pinch(k, x, y, w, skin, d, arm, pose="grip")
            row = "pinch v9.1"
        elif pose == "CLUTCH":
            import canon_hands as ch
            ch.clutch(k, x + d[0] * 0.30 * w, y + d[1] * 0.30 * w, w, skin, arm)
            row = "clutch"
        else:
            row = ROW[pose]
            hp.draw(k, row, x, y, w, skin, d, arm)
        if obj:
            obj(k)
        LOG.append((pose, row))
        return ang, s
    return draw_lr


FUNC = []          # (13 Dec) hands drawn on a real pass by a non-canon function: the canon's FUNC rule (rv_hands, ep 16)
PENDING = ("SAUCER_SUPPORT",)


def _func_hooks():
    """the canon's gate checks the function (rules 6b): log every hand the library's own drawer, episode 13's Client hand
    or of_cast's cartoon hand draws on a real pass (not a measuring scratch, not a paused second pass)."""
    import hand_lib_v4 as hl
    import of_cast as oc
    import da_hand_gate as g
    raw = hl.draw

    def draw(k, pose, x, y, ang, w, skin, side=1, obj=None, back_obj=None):
        if pose not in PENDING and not g._IN_REDRAW[0] and g._real(k.c):
            FUNC.append("FUNC '%s' at (%d, %d) drawn by hand_lib_v4: not a canon function" % ((pose,) + tuple(int(v) for v in g._f(k.c, x, y))))
        return raw(k, pose, x, y, ang, w, skin, side, obj, back_obj)
    hl.draw = draw
    cart = oc.cartoon_hand

    def cartoon(k, hx, hy, w, skin, seed, d, side):
        if not g._IN_REDRAW[0] and g._real(k.c):
            FUNC.append("FUNC a hand at (%d, %d) drawn by of_cast.cartoon_hand: not a canon function" % tuple(int(v) for v in g._f(k.c, hx, hy)))
        return cart(k, hx, hy, w, skin, seed, d, side)
    oc.cartoon_hand = cartoon


def _gate_hp(g):
    """canon_hands.setup() re-enables hands_v4, which puts back the hands_ps.draw it saved before the episode's gate
    wrapped it: the gate's log of hands_ps hands, wrapped again round the canon's draw."""
    import hands_ps as hp
    inner = hp.draw
    if getattr(inner, "_da_gate", False):
        return

    def draw(k, gg, hx, hy, w, skin, d, arm):
        c = k.c
        if not g._IN_REDRAW[0] and g._real(c):
            ux, uy = c.user_to_device_distance(*d)
            n = math.hypot(ux, uy) or 1.0
            g.HANDS.append(dict(g=gg, at=g._f(c, hx, hy), d=(ux / n, uy / n), d_user=tuple(d), arm=arm,
                                w=w * c.get_matrix()[0] / g.S[0]))
        return inner(k, gg, hx, hy, w, skin, d, arm)
    draw._da_gate = True
    hp.draw = draw


def faults(found):
    """the episode gate's faults under the canon: JOB and AIR (the name count, which the canon replaced with FUNC, and
    which counts the library's job names) dropped; FUNC added; the arm rules (POLE, STRAIGHT, FOLD, ELBOW), THUMB and
    WRIST kept as they are."""
    out = [f for f in found if not (f.startswith("JOB") or f.startswith("AIR"))] + FUNC[:]
    del FUNC[:]
    return out


def setup():
    if ON[0]:
        return
    import canon_hands as ch
    import da_arms
    import hand_lib_v4 as hl
    import client_ps
    ch.setup()
    import da_hand_gate as g
    if g._ON[0]:
        _gate_hp(g)
        import kit
        import acts_ob as ac                                    # (the canon's tapered arm replaced kit.arm, and with it the
        kit.arm = g._wrap_arm(kit.arm)                          # gate's arm log: the robot's wrists, POLE, FOLD, ELBOW)
        ac.arm = g._wrap_arm(ac.arm)
        import hands_lr as lr                                   # (the canon: hands_lr.frame() before each frame; the gate's
        keep_reset = g.reset                                    # reset is the episode's "before each frame")

        def reset():
            keep_reset()
            lr.frame()
            last = lr._FRAME[0] - 1                             # (only this frame and the one before are compared: the
            lr.LOG[:] = [r for r in lr.LOG if r[0] >= last]     # rest is the frames gone, and the scratch passes of setup)
        g.reset = reset
        keep_rec = lr._record                                   # (a paused pass is a measuring probe or a second drawing

        def _record(k, *a):                                     # of a hand already logged: not a hand of the frame; the
            if g._IN_REDRAW[0]:                                 # probes of da_anim_s6.pinch_at paired with real hands)
                return
            keep_rec(k, *a)
        lr._record = _record
        enter, leave = g.paused.__enter__, g.paused.__exit__    # (and it takes no place in the frame's drawing order: the

        def _enter(self):                                       # probes moved every hand after them along, and inside a
            self._lr = (lr._IDX[0], dict(lr._SHOT[0]) if lr._SHOT[0] is not None else None)   # shot the sides followed
            enter(self)                                         # the wrong hands: 6.8 "two left hands")

        def _leave(self, *a):
            leave(self, *a)
            lr._IDX[0] = self._lr[0]
            if self._lr[1] is not None:
                lr._SHOT[0].clear(); lr._SHOT[0].update(self._lr[1])
        g.paused.__enter__, g.paused.__exit__ = _enter, _leave
        del lr.LOG[:]                                           # (setup's measuring passes are no frame)
    _func_hooks()
    da_arms._fix = lambda arm, d: arm                           # (episode 16's step 1: hands_lr decides the side, alone)
    _ORIG["draw_lr"], _ORIG["client"] = hl.draw_lr, client_ps.hand
    hl.draw_lr = _routed(hl.draw_lr)
    client_ps.hand = client_hand
    import da_set
    da_set.ROLL_CANON[0] = True                                 # (6.6: his fists round the roll were skin ovals: wrap_palm)
    ON[0] = True


# ---- shots (13 Dec: 0.1c, his pointing arm crossed level twice and the thumb jumped across the hand) ----------------
CUTS = {}   # (13 Dec, Tomas: the canon. No cut is declared to quiet a thumb: 0.1c gets a pose that does not cross level)


SHOTS = {}  # (the canon, "Anatomy first": hands_lr.shot() never holds a thumb on a hand that rises past level)


def shot(sid=None):
    """hands_lr.shot() round one shot of the episode: each hand keeps the side of its first drawing (the canon's
    hands_lr rule; without it a forearm crossing level turns the thumb across the hand in one frame)."""
    import contextlib
    import hands_lr as lr
    return lr.shot() if ON[0] and sid in SHOTS else contextlib.nullcontext()


def cut(sid, i):
    """Before frame i of shot sid (after the gate's reset): a new pose, the sides found again, no jump checked."""
    import hands_lr as lr
    last = _LAST.get(sid, -1) if i > 0 else -1                 # (a pass drawing every second frame still meets the cut)
    _LAST[sid] = i
    if ON[0] and i == 0:                                        # (a shot's first frame continues no frame: the last
        lr.CUTS.add(lr._FRAME[0])                               # frame before it is another shot's)
    if ON[0] and lr._SHOT[0] is not None and any(s_ == sid and last < c <= i for s_, c in CUTS):
        lr._SHOT[0].clear()
        lr.CUTS.add(lr._FRAME[0])


_LAST = {}
