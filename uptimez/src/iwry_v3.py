"""I Will Replace You v3 (reopened 11 Dec; picks: frame-0 option A, wide push-in, tail, canon thumb, -14.5 LUFS).
Built over iwry_anim.py (v2 release, unchanged). Only what was picked changes:

  A  the loop object: the bolt that tips off Sofia's counter at 24.5 s bounces back up at frame 0 and lands on the
     counter at 0.25 s (a physical beat in the first second); it rests there, world-space, through every shot that
     shows that spot, and it is the same bolt that tips off at the end. Sofia's hoops jolt and her eyes drop to it.
  W  the wide (shot 5, 10.2-11.7): pushed in, so the people are bigger.
  T  canon thumb (DITreneris/uptimez rules-hands-and-phones.md, row `thumb` -> hands_ps): shot 11's "Approved."
     thumbs-up is drawn by the canon hand at the end of Don's own arm, not a second fist pasted over the rig's hand.
Usage: python3 engine_v.py iwry_v3 0 6 ...  -> PNG stills"""
import math
import kit
import anim
import canon_hands
import hands_ps as hp
import don_v4 as dv
import iwry_common as ic
import cafe_kit as ck
import iwry_anim as A
from anim import ease, lerp, clamp

DURATION = A.DURATION
RAW_T = 0.0

# ------------------------------------------------------------------ W  the wide, pushed in
WIDE_V2 = ic.CAMS[5]
ic.CAMS = dict(ic.CAMS)
ic.CAMS[5] = (300, 655, 1.05, "WIDE v3")
ic.CAMS[12] = (170, 660, 2.0, "Sofia + the bolt v3")   # her and the bolt whole, the bolt above the dead zone (G3)
ck.STAGE[12] = dict(ck.STAGE[12], robot=None)    # the robot out of Sofia's shot, as v2 already does in shot 2
ic.CAMS[6] = (ic.CAMS[6][0] - 50, ) + tuple(ic.CAMS[6][1:])          # the insert moved 50 left as a whole (see the bolt)
ck.STAGE[6] = {k_: v_ - 50 for k_, v_ in ck.STAGE[6].items()}
_bb = ck.bolt_burger
ck.bolt_burger = lambda k, x, y, *a, **kw: _bb(k, x + (-50 if W_T and A.shot_of(W_T[0]) == 5 else 0), y, *a, **kw)
_dome = ic.w.dome_tray


def _dome_shift(k, x, y, *a, **kw):
    if W_T and A.shot_of(W_T[0]) == 5:               # 50 left in world space: undo the dome's own tilt (cameras don't rotate)
        m = k.c.get_matrix()
        a_ = math.atan2(m.yx, m.xx)
        x, y = x - 50 * math.cos(a_), y + 50 * math.sin(a_)
    return _dome(k, x, y, *a, **kw)


ic.w.dome_tray = _dome_shift

# ------------------------------------------------------------------ A  the bolt
LYING_ROT = 0.30                                  # v3 (11 Dec, review: "guldyti ant šono"): the bolt lies on its side
REST = (258.1, ck.TABLE_TOP - 6 - 13.1, LYING_ROT)   # where her fingertip reaches with the elbow down by her side  # on the slab (its top is TABLE_TOP - 6; 13.1 = the bolt's low point at this rot)


FLICK = 24.41                                     # Y2 (his pick, 11 Dec): her fingertip meets the head's left face
OFF = 24.49                                       # the bolt has slid off the slab and falls


# Tomas 11 Dec: ONE bolt, drawn by this code only. It slips out of the left cheeseburger in shot 6 (v2's beat, 12.8 s,
# 0.4 s) and lands where it lies to the end; none on the counter before. v2's own slip bolt (iwry_common) is off.
# The insert (shot 6) is moved 50 left as a whole (camera, plates, dome, people), so the frame is v2's and the bolt
# lands at REST, the spot her finger reaches in shot 12.
INSERT_DX = -50.0
APPEARS, SLIP_T = 12.8, 0.4
SLIP_FROM = (250 + 31 + INSERT_DX, ck.TABLE_TOP - 27, 0.12)   # v2's start: on the left bun


def bolt_at(t):
    """(x, y, rot) of the bolt in world space, or None (not on the counter yet)."""
    if t < APPEARS:
        return None
    if t < APPEARS + SLIP_T:                          # v2's slip path, ending where it lies
        v = (t - APPEARS) / SLIP_T
        return (lerp(SLIP_FROM[0], REST[0], ease(v)), lerp(SLIP_FROM[1], REST[1], v * v),
                lerp(SLIP_FROM[2], REST[2], ease(v)))
    if t >= OFF:                                      # off the slab: falls in front of the counter, spinning
        v = min(1.0, (t - OFF) / 0.45)
        return REST[0] + 3.3 + 28 * v, REST[1] + 4 + 136 * v * v, REST[2] + 0.5 + 2.5 * v
    if t >= FLICK:                                    # the flick: it slides the way the finger moves and tips over the edge
        v = (t - FLICK) / (OFF - FLICK)
        return REST[0] + 3.3 * v, REST[1] + 4 * v, REST[2] + 0.5 * v
    return REST


_world = ic.world


_LATE = []
_hpdraw = hp.draw


DRAWN = []                                            # every canon hand drawn (uptimez hands_ps has no DRAWN log)


def last_hand(arm=1):
    """The last canon hand drawn on screen side `arm`: (matrix, hx, hy, w, d), as pt_hands.last_hand."""
    for m, (g, hx, hy, w, skin, d, a) in reversed(DRAWN):
        if a == arm:
            return m, hx, hy, w, d
    return None


def _hp_record(k, g, hx, hy, w, skin, d, arm):
    DRAWN.append((k.c.get_matrix(), (g, hx, hy, w, skin, d, arm)))
    if g != "quiet":
        _LATE.append((k.c.get_matrix(), (g, hx, hy, w, skin, d, arm)))
    return _hpdraw(k, g, hx, hy, w, skin, d, arm)


hp.draw = _hp_record


def world(k, s):
    _LATE.clear(); DRAWN.clear()
    out = _world(k, s)
    t = W_T[0]
    if True:                                          # v3: the one bolt, all film (shot 12's edge_bolt is off)
        b = bolt_at(t)
        if b:
            ck.bolt(k, b[0], b[1], 0.75, b[2], 1399)  # the thing first ...
    if REC7[0] is not None:                           # shot 7: wrap_palm back, the wrench, front (in Don's hand)
        skin = kit.PEOPLE["DON"]["skin"]
        cx, cy, ang, w, side = _pth.grip(k, REC7[0], None, flip=1)
        if math.sin(ang) < 0:                         # wrap_palm's thumb crosses on the side away from ang: ang DOWN puts
            cx, cy, ang, w, side = _pth.grip(k, REC7[0], None, flip=-1)   # the thumb on top, toward the head (Tomas 11 Dec)
        if cy < ck.TABLE_TOP - 4:                     # still behind the counter on the way up: hidden with the hand
            canon_hands.wrap_palm(k.c, cx, cy, w, ang, skin, side, "back")
            k.c.save(); k.c.translate(cx, cy); k.c.rotate(ang - math.pi / 2)   # the wrench's head up: against ang
            ck.wrench(k, 0, -48, 0.9, 0.0)            # the handle through the fist, the head above it
            k.c.restore()
            canon_hands.wrap_palm(k.c, cx, cy, w, ang, skin, side, "front")
    m0 = k.c.get_matrix()
    for m, args in _LATE:                             # ... then her fingertip over it (rules: the object, then the hand)
        k.c.set_matrix(m); _hpdraw(k, *args)
    k.c.set_matrix(m0)
    return out


ic.world = world
W_T = [0.0]

# ------------------------------------------------------------------ T  the canon thumb
canon_hands.setup(edition="2026-12-11b")   # (13 Dec: pinned when CURRENT moved to 2026-12-13)
dv.thumbs_up = lambda *a, **kw: None                 # the v2 fist pasted over the rig's hand: gone
_don = dv.don


QUIET_SHOTS = (0, 2, 3, 4, 5, 7, 9)                  # shots 1, 3, 4, 5, 8, 10: Don's hands at rest (hand jobs, step 2)


# ------------------------------------------------------------------ shot 11 (step 3): palm on his chest, then thumbs-up
# Rows: "Palm on his own chest (flattered: me?)" = palm, canon_hands/pt_hands.kit_ik low, mid-chest bt+44, his screen-left
# arm to 14 right of centre (as Prompt Telephone's cold-tested pose, pt_loop.b7_don); "Thumbs-up" = thumb on the
# screen-right arm: hanging, then the rise (quiet, the elbow inside 74-145 on every drawing), then thumb on arrival.
_setup = canon_hands.setup                       # pt_hands pins its own film to edition 2026-12-10 (animator #219); IWRY
canon_hands.setup = lambda *a, **kw: _setup()      # v3 was approved drawn in the current edition (2026-12-11b): keep it
try:
    from pt_hands import kit_ik as _kit_ik
finally:
    canon_hands.setup = _setup
_BT = -300 * kit.PEOPLE["DON"]["h"] + 78
CHEST = _kit_ik(kit.PEOPLE["DON"], 1.0, -1, 14, _BT + 44, 0, 0, low=True)[0]
_tp = _kit_ik(kit.PEOPLE["DON"], 1.0, 1, 70, _BT - 6, 0, 0, low=True)[0]    # elbow down by his side, the hand up at the
THUMB_POSE = (_tp[0], (_tp[1] + 180) % 360 - 180)                              # shoulder (arm_check: on his own body)
RISE = (22.70, 22.95)
DON11 = [None]


def don11(t):
    """(pose, left job, right job) of Don in shot 11."""
    if t < RISE[0]:
        return CHEST + (8, 0), "palm", "quiet"
    v = ease(clamp((t - RISE[0]) / (RISE[1] - RISE[0])))
    if v >= 1:
        return CHEST + THUMB_POSE, "palm", "thumb"
    a2 = math.copysign(max(37.0, abs(lerp(0, THUMB_POSE[1], v))), THUMB_POSE[1])    # bent at once: never an open arm
    return CHEST + (lerp(8, THUMB_POSE[0], v), a2), "palm", "quiet"


# ------------------------------------------------------------------ shot 4 (step 6): Sofia raises her hand ("sir?")
# A new job (no row): three variants from canon rows, silhouettes, two blind viewers, Tomas picks, the row goes into
# uptimez first. Until then SOF4 is None and shot 4 keeps v2. Wrists from canon_hands.arm_ik(elbow="low"), arm_check clean.
SOF4_VARIANTS = {"X": ((212, 654), "palm"), "Y": ((212, 654), "point"), "Z": ((228, 666), "point")}
SOF4 = ["Y"]   # Tomas 11 Dec: index up (blind 2/2), canon row uptimez PR #44


def sof4(t):
    up = ease(clamp((t - 7.45) / 0.25)); down = ease(clamp((t - 9.0) / 0.6))
    v = up * (1 - down)
    if v <= 0:
        return None
    wrist, job = SOF4_VARIANTS[SOF4[0]]
    r1, r2, _, _ = _ik_angles(wrist)
    r2 = (r2 + 180) % 360 - 180
    a1 = lerp(8, r1, v)
    a2 = math.copysign(max(37.0, abs(lerp(0, r2, v))), r2) if v < 1 else r2
    d_ = lambda a: (math.sin(math.radians(a)), math.cos(math.radians(a)))
    e = (SOF_SHOULDER[0] + 48 * d_(a1)[0], SOF_SHOULDER[1] + 48 * d_(a1)[1])
    h = (e[0] + 48 * d_(a1 + a2)[0], e[1] + 48 * d_(a1 + a2)[1])
    bad = arm_rules(a1, a2, e, h)
    if bad:
        raise AssertionError("shot 4 arm at %.2f s breaks the arm rules: %s" % (t, bad))
    return a1, a2, job if v >= 1 else "quiet"


# ------------------------------------------------------------------ shot 7 (step 4): "WHAT IS THIS?!", the wrench held up
# Row: "A hold that must read (a handle grabbed)" = wrap_palm, attached the canon way (canon_hands.grip / pt_hands.grip):
# the rig's hand on that wrist is recorded, not drawn (pt_hands._HELD), then wrap_palm back, the wrench, front.
# Pose: Prompt Telephone's SPRAY (elbow below the shoulder by his side, inner 80, the forearm up-forward); the lift from
# hanging bends straight into the corridor (74-145) on every drawing.
import pt_hands as _pth
HOLD_UP = (20, 70)                                    # option A (Tomas 11 Dec): elbow down by his side (inner 110), the
                                                      # forearm level, so the wrench across the fist stands up beside his head
ic.CAMS[7] = (470, 630, 2.4, "Don CU v3")             # option A: 50 to the right, so his hand and the wrench are whole
DON7 = [None]
REC7 = [None]


def don7(t):
    v = ease(clamp((t - 14.30) / 0.25))
    return (-8, 0, lerp(20, HOLD_UP[0], v), max(37.0, lerp(0, HOLD_UP[1], v)))


def don(k, *a, **kw):
    import hands_lr
    if DON7[0] is not None:
        a = list(a)
        a[3] = anim.key(DON7[0])
        hands_lr.figure()
        with canon_hands.people("quiet", _pth._HELD):
            seen = []
            hook = kit.HAND[0]

            def rec_hand(k_, hx, hy, w, skin, seed, d, side):    # the rig's hands as kit.arm hands them over
                seen.append((k_.c.get_matrix(), hx, hy, w * 1.25, d))
                return hook(k_, hx, hy, w, skin, seed, d, side)
            kit.HAND[0] = rec_hand
            o = _don(k, *a, **kw)
            REC7[0] = seen[1] if len(seen) > 1 else None          # screen-right: the second arm (screen-left first)
        return o
    if DON11[0] is not None:
        pose, lj, rj = DON11[0]
        a = list(a)
        a[3] = anim.key(pose)                         # don(k, x, feet, s, pose, face, ...): a = (x, feet, s, pose, ...)
        hands_lr.figure()
        with canon_hands.people(lj, rj):
            hook = kit.HAND[0]

            def anat(k_, hx, hy, w, skin, seed, d, side):
                # Anatomy first (rules, "Anatomy first"): the elbow below the hand -> the thumb up, toward the head.
                # hands_lr's side rule (arm x sign(sin a)) puts it DOWN for a forearm crossing inward to its own chest
                # (Tomas 11 Dec: "negali būti nykštys žemyn, jei alkūnė sulenkta"), so that one hand is handed to
                # hands_ps.draw as the mirror arm, as day1_sofia_hands does for a level forearm (Tomas 9 Dec).
                i = hp._N[0] % 2
                g = hp.GEST[0][i]
                if i == 0 and g == "palm" and d[1] < 0:                 # screen-left forearm rising inward
                    hp._N[0] += 1; hp.DIRS.append((d, -1))
                    return hp.draw(k_, g, hx, hy, w * 1.25, skin, d, 1)
                return hook(k_, hx, hy, w, skin, seed, d, side)
            kit.HAND[0] = anat
            return _don(k, *a, **kw)
    if A.shot_of(W_T[0]) in QUIET_SHOTS:
        hands_lr.figure()
        with canon_hands.people("quiet", "quiet"):
            return _don(k, *a, **kw)
    return _don(k, *a, **kw)


dv.don = don
THUMB = [False]
# ------------------------------------------------------------------ Y2  Sofia's finger (canon: uptimez main, through the overlay)
# Hand jobs, shot 12 (i-will-replace-you/iwry-v3-hand-jobs-v1.md): screen-right hand = `quiet` on the reach, `point`
# (Fingertip, level) from 24.30;
# screen-left hand = hidden behind the counter, as v2. The arm: elbow down by her side (low IK), never across the body,
# never lifted; checked by the canon's canon_hands.arm_check (ELBOW, FOLD, TUCK) on every drawing.
import sofia_v4 as _sv
canon_hands.setup = lambda *a, **kw: _setup()      # day1_sofia_hands pins 2026-12-10 too (see pt_hands above)
try:
    import day1_sofia_hands as _dsh
finally:
    canon_hands.setup = _setup
_sofia = _sv.sofia
SOF_SHOULDER = (ck.STAGE[12]["sof"] + 40, ck.SOF[1] + (-300 * _sv.H + 78 + 14))
HANG = (SOF_SHOULDER[0] + 13, SOF_SHOULDER[1] + 95)           # the v2 hand, hanging behind the counter
READY, CONTACT = (206, 729), (210, 730)          # wrists: the tip 3.6 px off the head, then on it (tip 241.6)
FLICK_ARM = [None]


def _ik_angles(wrist):
    e, h = canon_hands.arm_ik(SOF_SHOULDER, wrist, 48, 48, elbow="low", side=1)
    a1 = math.degrees(math.atan2(e[0] - SOF_SHOULDER[0], e[1] - SOF_SHOULDER[1]))
    a2 = math.degrees(math.atan2(h[0] - e[0], h[1] - e[1])) - a1
    return a1, a2, e, h


def arm_rules(a1, a2, e, h):
    """the canon's arm gate (uptimez canon_hands.arm_check: ELBOW, FOLD 74-145, TUCK) on her screen-right arm;
    inward = -1: from this shoulder the body's middle is screen-left"""
    return canon_hands.arm_check(SOF_SHOULDER, e, h, inward=-1)


def flick_arm(t):
    """(a1, a2, job) of her screen-right arm in shot 12, or None (v2's hanging arm)."""
    if t < 24.00:
        return None
    if t < 24.30:                                     # the reach: the v2 hanging angles turn into ready's (elbow stays down)
        v = ease(clamp((t - 24.00) / 0.30))
        r1, r2, _, _ = _ik_angles(READY)
        a1 = lerp(8, r1, v)                           # the elbow bends into the canon corridor (inner 74-145) at once,
        a2 = 0.0 if v <= 0 else math.copysign(max(37.0, abs(lerp(0, r2, v))), r2)   # never an open straight arm on the way
        d_ = lambda a: (math.sin(math.radians(a)), math.cos(math.radians(a)))
        e = (SOF_SHOULDER[0] + 48 * d_(a1)[0], SOF_SHOULDER[1] + 48 * d_(a1)[1])
        h = (e[0] + 48 * d_(a1 + a2)[0], e[1] + 48 * d_(a1 + a2)[1])
        bad = arm_rules(a1, a2, e, h)
        if bad:
            raise AssertionError("shot 12 reach at %.2f s breaks the arm rules: %s" % (t, bad))
        return a1, a2, "quiet"
    elif t < FLICK:
        w, job = READY, "point"
    elif t < OFF:                                     # contact all the way: the fingertip moves with the head it pushes
        v = (t - FLICK) / (OFF - FLICK)
        w, job = (CONTACT[0] + 4 * v, CONTACT[1] + 1 * v), "point"
    else:                                             # the finger stops where the push ended; the bolt goes on alone
        w, job = (CONTACT[0] + 4, CONTACT[1] + 1), "point"
    a1, a2, e, h = _ik_angles(w)
    bad = arm_rules(a1, a2, e, h)
    if bad:
        raise AssertionError("shot 12 arm at %.2f s breaks the arm rules: %s" % (t, bad))
    return a1, a2, job


def _sofia_flick(k, x, feet, s_=1.0, pose="tuck", face_kind="neutral", look=(0, 0), lag=(0, 0), seed=7, badge=True,
                 folder=None):
    fa = FLICK_ARM[0]
    if fa is None:                                    # her hands at rest: the canon's quiet (v2's own ball hands peeked
        _dsh.JOBS[0] = ("quiet", "quiet")             # over the counter in shots 2, 9 and 12; gate, 11 Dec)
        pose_ = pose
    else:
        _sv.POSES["_flick"] = (-8, 0, fa[0], fa[1])
        _dsh.JOBS[0] = ("quiet", fa[2])
        pose_ = "_flick"
    try:
        return _dsh.sofia(_sofia, k, x, feet, s_, pose_, face_kind, look=look, lag=lag, seed=seed, badge=badge,
                          folder=folder)
    finally:
        _dsh.JOBS[0] = None


_sv.sofia = _sofia_flick

# the canon's tapered arm for Sofia's flicking arm (rules "The arm": one cut-out, w+3 / w+1 / w-4; arm_taper.py, edition
# 2026-12-11b). sofia_v4._arm is her own drawer (not kit.arm), so the canon taper is routed to it from here: the outline is
# arm_taper's, the colours hers (the blouse on the upper arm, the rolled cuff above the elbow, the bare forearm).
import arm_taper
from kit import cut as _cut
_sv_arm = _sv._arm


def _sof_arm(k, sx, sy, a1, a2, seed, ln=48, w=17):
    if FLICK_ARM[0] is None or sx < 0:
        return _sv_arm(k, sx, sy, a1, a2, seed, ln, w)
    got = []
    keep_cut, keep_hand = arm_taper.cut, kit.HAND[0]
    arm_taper.cut = lambda k_, pts, col, **kw: got.append(pts)
    kit.HAND[0] = lambda *a: None                     # the hand is drawn by day1_sofia_hands (NO_BALL), not here
    try:
        hx, hy = arm_taper.arm(k, sx, sy, a1, a2, _sv.SKIN, _sv.SKIN, seed, ln, w)
    finally:
        arm_taper.cut, kit.HAND[0] = keep_cut, keep_hand
    pts = got[0]
    c = k.c
    _cut(k, pts, _sv.SKIN, shadow=False, lw=2)       # the whole arm, bare
    d1 = (math.sin(math.radians(a1)), math.cos(math.radians(a1)))
    ex, ey = sx + d1[0] * ln, sy + d1[1] * ln
    c.save()                                          # the blouse on the upper arm, inside the canon outline
    c.new_path(); c.move_to(*pts[0])
    for q in pts[1:]:
        c.line_to(*q)
    c.close_path(); c.clip()
    nx, ny = -d1[1], d1[0]
    cfx, cfy = ex - d1[0] * 0.12 * ln, ey - d1[1] * 0.12 * ln     # the cuff's top, as sofia_v4 (12 % above the elbow)
    hw_ = w / 2.0 + 4                                             # a band along the UPPER bone only (a sharp bend folds
    bx0, by0 = sx - d1[0] * 12, sy - d1[1] * 12                   # the forearm back beside it: never colour it)
    c.new_path()
    for (px, py) in ((bx0 + nx * hw_, by0 + ny * hw_), (cfx + nx * hw_, cfy + ny * hw_),
                     (cfx - nx * hw_, cfy - ny * hw_), (bx0 - nx * hw_, by0 - ny * hw_)):
        c.line_to(px, py)
    c.close_path(); c.set_source_rgb(*_sv.BLOUSE); c.fill()
    c.new_path()                                      # the rolled cuff: a band from 12 % above the elbow to the elbow
    for (px, py) in ((cfx + nx * hw_, cfy + ny * hw_), (cfx - nx * hw_, cfy - ny * hw_),
                     (ex - nx * hw_ + d1[0] * 2, ey - ny * hw_ + d1[1] * 2), (ex + nx * hw_ + d1[0] * 2, ey + ny * hw_ + d1[1] * 2)):
        c.line_to(px, py)
    c.close_path(); c.set_source_rgb(*_sv.BLOUSE); c.fill_preserve(); c.set_source_rgb(*kit.INK); c.set_line_width(2); c.stroke()
    c.restore()
    c.new_path(); c.move_to(*pts[0])                  # one outline round the whole arm, over the colours
    for q in pts[1:]:
        c.line_to(*q)
    c.close_path(); c.set_source_rgb(*kit.INK); c.set_line_width(2); c.stroke()
    return hx, hy


_sv._arm = _sof_arm

# ------------------------------------------------------------------ the state
_state = A.state


def state(t):
    W_T[0] = t
    s = _state(t)
    THUMB[0] = False
    DON11[0] = don11(t) if A.shot_of(t) == 10 else None
    DON7[0] = don7(t) if A.shot_of(t) == 6 else None
    REC7[0] = None
    if DON7[0] is not None:
        s["don_wrench"] = False                       # v2's wrench pasted at the hand: off; the wrap_palm hold draws it
    if DON11[0] is not None:
        s["don_thumb"] = False
    s["edge_bolt"] = None
    s["slip"] = 0.0                                   # v2's second bolt: off (one bolt, ours)
    FLICK_ARM[0] = flick_arm(t) if A.shot_of(t) == 11 else None
    if A.shot_of(t) == 3 and SOF4[0] is not None:     # step 6: Sofia's raised hand in shot 4 (variants under test)
        FLICK_ARM[0] = sof4(t)
    return s


A.state = state


# the one-frame pop (his "yes", 11 Dec): the engine's 12 fps clock reaches a new camera one frame before its pose
# (cuts off the 1/12 s grid: 4.8, 7.4, 10.2 ...). Each panel draws no earlier than its own start.
def _clamped(t0, fn):
    def g(k, t, tl):
        return fn(k, max(t, t0), max(tl, 0.0))
    g.__name__ = fn.__name__
    return g


PANELS = [(t0, t1, _clamped(t0, fn)) for t0, t1, fn in A.PANELS]

# W option b (for his pick): the robot's roll in the wide shifted left, so it ends whole in the pushed-in frame
WIDE_SHIFT = [-70.0]                              # v3b (his pick between v3a/v3b still open)
_state2 = A.state


def state_w(t):
    s = _state2(t)
    if A.shot_of(t) == 4 and s.get("robot") == "wide" and s.get("robot_x") is not None and WIDE_SHIFT[0]:
        s["robot_x"] = s["robot_x"] + WIDE_SHIFT[0]
    return s


A.state = state_w
