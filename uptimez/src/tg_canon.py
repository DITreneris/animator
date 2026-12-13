"""Raises for Everyone v5: the film on the canon hands (Tomas 13 Dec: "migrate M1"; plan raises-for-everyone/
tg-v5-plan.md, jobs raises-for-everyone/tg-hand-jobs-v1.md). Canon: DITreneris/uptimez, edition 2026-12-11b
(quiet v8 + the tapered arm), entered through canon_enforce (STRICT).

Nothing here edits a shared file. enable() swaps, at runtime, the TG rigs' entry points (don_tg.don, pam_tg.pam,
pam_tg.form_held, sofia_tg's arm, tg_sb's hand balls and tapping finger) for wrappers that draw inside
canon_hands.people() with the rows of the job table; disable() puts every one back and tears the canon down.
tg5_regress.py's LEAK check proves it (the approved films render byte-identical after enable/disable).

Reused, named (uptimez/CLAUDE.md "Reuse what was approved"):
  mf_canon._skip_skin_balls          the rigs' own hand balls draw nothing
  pam_mf.pam (10 Dec fix)            Pam's arms drawn once, the forearm ending where the canon wrist starts
  mf_canon.enable_batch2's arm       Sofía's arm through kit.arm + the canon hand, her sleeve as a costume layer
  hands_ps.redraw_at (lesson 224)    the hand drawn again over a held prop (the turkey leg): one hand, two passes
"""
import contextlib
import math

import kit
from mf_canon import _skip_skin_balls

EDITION = "2026-12-11b"
_SAVED = {}
LAST = {"pam_hands": None}
W_F = 1.15 * 1.25          # kit.arm hands the hook w * 1.15, hands_ps draws at w * 1.25


def _key(p):
    return tuple(round(v, 3) for v in p) if isinstance(p, (tuple, list)) else p


# ---------------------------------------------------------------------------------------------------- the jobs
CUR_PANEL = [None]                          # tg_anim5 sets the panel being drawn (its face map and mirrors key on it)
FACE_MAP = {"s6": {"grin": "sheepish"},     # Tomas 13 Dec ("imam"): the repo's other Don faces (tg5_don_faces.py)
            "s8a": {"smug": "cynic"},        # "You failed.": cold, from above
            "s10a": {"smug": "wink"},        # "HR. Back me up.": a wink to the robot
            "s10b": {"bite_freeze": "almost"},   # during "Accurate." his open mouth read as his line: a frozen half smile
            "s11": {"grin": "annoyed"}}      # "Sign it.": irritation
MIRROR = {"s8a", "s8c"}                      # /grill-me 2A: he points the leg LEFT, at Pam and Sofia (they sit to his
#                                              left): the eyeline right, the leg off the button rail


def _mirror(pose):
    return (-pose[2], -pose[3], -pose[0], -pose[1])


def don_jobs(pose, leg_hand):
    import don_tg as dt
    import tg_sb as sb
    table = {_key(dt.POSE_LAUGH): ("palm", "palm"),
             _key(sb.POSE_TAP_DOWN): ("quiet", "point_t"),
             _key(dt.POSE_TAP): ("quiet", "point_t"),
             _key(dt.POSE_TEAR): ("fist", "fist"),
             _key(dt.POSE_BACKME): ("fist", "thumb"),
             _key(dt.POSE_BLOCK): ("palm", "fist"),
             _key(dt.POSE_SLAP): ("quiet", "palm"),
             _key(getattr(sb, "POSE_SLAP_DOWN", None)): ("quiet", "palm")}
    jobs = list(table.get(_key(pose), ("quiet", "quiet")))
    if leg_hand is not None:
        jobs[leg_hand] = "fist"
    return tuple(jobs)


def pam_jobs(pose):
    import pam_tg as pt
    return {_key(pt.POSE_PUSH): ("quiet", "palm")}.get(_key(pose), ("quiet", "quiet"))


SOFIA_JOBS = {"correct": ("quiet", "palm")}


# ---------------------------------------------------------------------------------------------------- the arms
# Tomas 13 Dec ("Ok" on the step-2 sheet): the seven v4 arms the canon arm gate fails are re-aimed; the five hands
# on their own body are recorded exceptions. Only the bend changes: the hand keeps its direction from the shoulder
# and moves in only as far as two bones of 48 need to bend inside the corridor, the elbow LOW (canon_hands.arm_ik's
# rule). kit's convention: angle 0 points down, +90 screen right; a pose is (a1, a2) per arm, screen-left first.
LN = 48.0
EXCEPT = {                                  # (pose name, side) -> why the canon's on-body corridor applies
    ("POSE_LAUGH", 0): "a hand on his own belly (laughing)",
    ("POSE_TEAR", 0): "both hands at his own chest, tearing the leg",
    ("POSE_TEAR", 1): "both hands at his own chest, tearing the leg",
    ("POSE_BACKME", 0): "a fist on his own hip (akimbo, elbow out)",
    ("POSE_READ", 0): "the form held at her own chest",
    ("POSE_READ", 1): "the form held at her own chest",
    ("POSE_PRIMP", 1): "a hand on her own hair (row pending, step 3)",
}
FIX = {"don_tg": ("POSE_SLAP", "POSE_TAP", "POSE_POINT", "POSE_BITE", "POSE_FREEZE_BITE", "POSE_BLOCK"),
       "tg_sb": ("POSE_TAP_DOWN", "POSE_SLAP_DOWN"),
       "pam_tg": ("POSE_PUSH",)}


def _d(a):
    return math.sin(math.radians(a)), math.cos(math.radians(a))


def _inner(a2):
    return 180.0 - abs(a2)


def fix_arm(a1, a2, on_body=False):
    """(a1, a2) inside the canon: inner angle 74-145 (40 on the body), the elbow not over the shoulder."""
    ex, ey = _d(a1)[0] * LN, _d(a1)[1] * LN
    hx, hy = ex + _d(a1 + a2)[0] * LN, ey + _d(a1 + a2)[1] * LN
    inner = _inner(a2)
    lo = 40.0 if on_body else 74.0
    wing = ey < 0.15 * LN and hy > ey + 0.3 * LN
    hanging = hy > ey > 0 and abs(hx) < 0.5 * LN
    if lo <= inner <= 145.0 and not wing:
        return a1, a2
    if inner > 145.0 and hanging:
        return a1, a2
    want = min(max(inner, lo + 6.0), 139.0)
    D = 2 * LN * math.sin(math.radians(want) / 2)
    angD = math.degrees(math.atan2(hx, hy))
    al = math.degrees(math.acos(min(1.0, D / (2 * LN))))
    best = None
    for sg in (1, -1):                                   # the lower elbow of the two solutions
        b1 = angD + sg * al
        if best is None or math.cos(math.radians(b1)) > math.cos(math.radians(best[0])):
            best = (b1, -2 * sg * al)
    return round(best[0], 2), round(best[1], 2)


def _arm_faults(a1, a2, side):
    """canon_hands.arm_check, plus Tomas's 11 Dec rule the canon gate does not read: no arm folded across the
    character's own body (ACROSS: the hand past the body's middle line, or the elbow inside the shoulder)."""
    import canon_hands as ch
    e = (_d(a1)[0] * LN, _d(a1)[1] * LN)
    h = (e[0] + _d(a1 + a2)[0] * LN, e[1] + _d(a1 + a2)[1] * LN)
    out = ch.arm_check((0.0, 0.0), e, h, inward=1 if side == 0 else -1)
    inward = 1 if side == 0 else -1                 # the body's middle is 40 units inward of either shoulder
    if e[1] < 0.35 * LN and h[1] > e[1] + 0.3 * LN:  # a margin over the canon's 0.15: an elbow at shoulder height
        out = out + ["ELBOW+: the elbow within 0.35 bone of the shoulder's height, the hand hanging (a near wing)"]
    if h[0] * inward > 25 or e[0] * inward > 0.15 * LN:
        out = out + ["ACROSS: the arm folds across the body (Tomas 11 Dec: no arm across one's own body)"]
    return out, h


def fixed_pose(name, pose):
    """Each arm: fix_arm; if the canon's own arm_check still fails it (a TUCK: the elbow inside the torso), the
    nearest hand position that passes, searched on a 1-degree grid (the target moves away from the body)."""
    a = list(pose)
    for side in (0, 1):
        if (name, side) in EXCEPT:
            continue
        b1, b2 = a[2 * side], a[2 * side + 1]
        f0, h0 = _arm_faults(b1, b2, side)
        on_body = math.hypot(*h0) < 0.9 * LN
        n1, n2 = fix_arm(b1, b2, on_body)
        if _arm_faults(n1, n2, side)[0]:              # ELBOW/FOLD/TUCK/ACROSS still: the nearest hand that passes
            best = None
            for c1 in range(-180, 181, 1):
                for c2 in range(-145, 146, 1):
                    f, h = _arm_faults(c1, c2, side)
                    if f:
                        continue
                    dd = (h[0] - h0[0]) ** 2 + (h[1] - h0[1]) ** 2
                    if best is None or dd < best[0]:
                        best = (dd, c1, c2)
            n1, n2 = float(best[1]), float(best[2])
        a[2 * side], a[2 * side + 1] = n1, n2
    return tuple(a)


def _pose_modules():
    """the modules that hold the pose constants, and tg_animatic's proxy copies of them"""
    import importlib
    import tg_sb as sb
    mods = {n: [importlib.import_module(n)] for n in FIX}
    for proxy, real in ((sb.dt, "don_tg"), (sb.pt, "pam_tg")):
        if proxy is not mods[real][0]:
            mods[real].append(proxy)
    return mods


BITE_REACH = {}                             # fixed pose key -> how far the leg reaches toward the mouth
REMAP = {}                                  # original pose key -> fixed pose (the wrappers use it for tuples passed in)
REMAP_SEEN = {}                             # the same, kept after disable(): sheets that took a pose before enable()


def _remap(pose):
    REMAP_SEEN.update(REMAP)
    return REMAP.get(_key(pose), pose)


# ---------------------------------------------------------------------------------------------------- Don
def _don(don0):
    import don_tg as dt
    import hands_ps as hp

    def don(k, x, feet, s=1.0, pose="stand", face="neutral", look=(0, 0), seed=500, badge=True, stain=True,
            gravy=True, leg=None, slump=0.0):
        face = FACE_MAP.get(CUR_PANEL[0], {}).get(face, face)
        pose = _remap(pose)
        bite_reach = BITE_REACH.get(_key(pose)) if not isinstance(pose, str) else None
        point_old = not isinstance(pose, str) and _key(pose) in LEG_POINT_KEYS()
        jobs_pose = pose
        mirrored = (CUR_PANEL[0] in MIRROR and leg is not None and not isinstance(pose, str))
        if mirrored:
            pose = _mirror(pose)
            leg = (leg[0], 180.0 - leg[1], 1 - leg[2]) + tuple(leg[3:])
            point_old = False                       # the fist is in frame on the left now: the canon hold
        leg_hand = leg[2] if leg is not None else None
        rec = []
        with contextlib.ExitStack() as st:
            if kit.HAND[0] is None:                 # a caller's own hook (a held hand, people()) is left alone
                j = don_jobs(jobs_pose, None if leg_hand is None else (1 - leg_hand if mirrored else leg_hand))
                st.enter_context(_people(*((j[1], j[0]) if mirrored else j)))
            wrap = leg is not None and LEG_WRAP[0] and not point_old
            if wrap and kit.HAND[0] is not None:
                hook = kit.HAND[0]

                def hand(k_, hx, hy, w, skin, seed_, d, side):   # the leg hand: recorded, drawn into a discarded group
                    if hp._N[0] % 2 == leg_hand:                  # (hands_lr still counts it, the other keeps its side)
                        rec.append((k_.c.get_matrix(), hx, hy, w * 1.25, d, skin))
                        k_.c.push_group()
                        try:
                            return hook(k_, hx, hy, w, skin, seed_, d, side)
                        finally:
                            k_.c.pop_group()
                    return hook(k_, hx, hy, w, skin, seed_, d, side)
                kit.HAND[0] = hand
                st.callback(lambda: kit.HAND.__setitem__(0, hook))
            out = don0(k, x, feet, s, pose, face, look, seed, badge, stain, gravy, None, slump)
            if leg is not None and rec:              # 13 Dec review P1 ("the leg looks glued to the hand"): joke A's
                bites = leg[0]                        # hold, row wrap_palm attached by canon_hands.grip
                ls = leg[3] if len(leg) > 3 else 1.0
                _wrap_leg(k, rec[-1], s * ls, bites, seed + 40, out["head"] if bite_reach else None)
            elif leg is not None:                     # the leg in the hand: the prop first, the fist again on top
                bites, ang, hand = leg[:3]
                ls = leg[3] if len(leg) > 3 else 1.0
                hx, hy = out["hands"][hand]
                gx, gy = _grip_point(k, hx, hy)
                bite = bite_reach
                if bite is not None:                  # the hand moved to its own side: the leg turns to reach the
                    mx, my = out["head"][0], out["head"][1] + 30 * s     # mouth (1.0) or stops short of it (0.55)
                    reach = math.atan2(my - gy, mx - gx)        # one prop, one size: only its angle changes; the
                    ang = math.degrees(reach) + (0 if bite >= 1 else 25)   # frozen bite stops 25 degrees short
                dt.turkey_leg(k, gx, gy, s * ls, ang, bites, seed + 40)
                hp.redraw_at(k, hx, hy)
            _record()
        return out
    return don


LEG_WRAP = [True]


def LEG_POINT_KEYS():
    """POSE_POINT ("You failed.", "Same thing here."): he points WITH the leg, the fist out of frame on the right; the
    canon hold stands the leg upright beyond the edge and the gesture is lost. There the v4 drawing stays (no fist in
    frame, nothing to read as glued)."""
    import don_tg as dt
    return {_key(dt.POSE_POINT)}


def _wrap_leg(k, rec, s, bites, seed, head=None):
    """tg_a5.held_leg's hold for the rig's leg= (s8a-s11): wrap_palm back, the leg across the fist, the front. The
    meat up; with head (a bite pose) the end whose direction is nearer the mouth."""
    import canon_hands as ch
    import cairo
    import don_tg as dt
    m, hx, hy, w, d, skin = rec
    X, Y = m.transform_point(hx, hy)
    inv = cairo.Matrix(*k.c.get_matrix()); inv.invert()
    ux, uy = inv.transform_point(X, Y)
    opts = [ch.grip(ux, uy, w, d, f) for f in (1, -1)]
    if head is not None:
        mx, my = head[0], head[1] + 30 * s
        want = math.atan2(my - uy, mx - ux)
        g = min(opts, key=lambda o: abs(math.remainder(o[2] - want, 2 * math.pi)))
    else:
        g = opts[0] if math.sin(opts[0][2]) <= 0 else opts[1]       # the meat up
    cx, cy, ang, ww, side = g
    ch.wrap_palm(k.c, cx, cy, ww, ang, skin, side, "back")
    bx, by = cx - math.cos(ang) * 10 * s, cy - math.sin(ang) * 10 * s
    dt.turkey_leg(k, bx, by, s, math.degrees(ang), bites, seed)
    ch.wrap_palm(k.c, cx, cy, ww, ang, skin, side, "front")


def _grip_point(k, hx, hy):
    """Where a fist's palm is: the recorded hand nearest the arm's end, moved along its forearm by 0.35 hand widths."""
    import hands_ps as hp
    c = k.c
    best = None
    dx0, dy0 = c.user_to_device(hx, hy)
    for m, a in hp.DRAWN:
        c.save(); c.set_matrix(m)
        px, py = c.user_to_device(a[1], a[2])
        ux, uy = c.user_to_device(a[1] + a[5][0] * 0.35 * a[3], a[2] + a[5][1] * 0.35 * a[3])
        c.restore()
        dd = (px - dx0) ** 2 + (py - dy0) ** 2
        if best is None or dd < best[0]:
            best = (dd, ux, uy)
    if best is None or best[0] > 60 ** 2:
        return hx, hy
    return c.device_to_user(best[1], best[2])


# ---------------------------------------------------------------------------------------------------- Pam
def _pam(pam0):
    import hands_ps as hp
    import pam_tg as pt

    def pam(k, x, feet, s=1.0, pose="stand", face="neutral", look=(0, 0), seed=40, badge=True, form=False, mouth=None):
        """pam_mf's 10 Dec fix on the TG rig: the pass inside kit.person draws no arm (it only finds where the hands
        are); the rig's own second pass draws each arm once, its forearm ending where the canon wrist starts."""
        pose = _remap(pose)
        person0, arm0, cut0 = kit.person, kit.arm, kit.cut

        def no_arm(k_, sx, sy, a1, a2, col, skin, seed_, ln=48, w=17):
            d = lambda a: (math.sin(math.radians(a)), math.cos(math.radians(a)))
            return (sx + d(a1)[0] * ln + d(a1 + a2)[0] * ln, sy + d(a1)[1] * ln + d(a1 + a2)[1] * ln)

        def person(*a, **kw):
            kit.arm = no_arm
            try:
                return person0(*a, **kw)
            finally:
                kit.arm = arm_pass

        n_cut = [0]

        def cut(k_, pts, *ca, **ckw):                # pam_mf l.315-325, unchanged
            n_cut[0] += 1
            if n_cut[0] % 2 == 0 and len(pts) == 4:
                (x0, y0), (x1, y1), (x2, y2), (x3, y3) = pts
                ln_ = math.hypot(x1 - x0, y1 - y0) or 1.0
                pull = min(0.5 * 17 * 1.15 * 1.25, ln_ * 0.4)
                dx, dy = (x1 - x0) / ln_ * pull, (y1 - y0) / ln_ * pull
                pts = [(x0, y0), (x1 - dx, y1 - dy), (x2 - dx, y2 - dy), (x3, y3)]
            return cut0(k_, pts, *ca, **ckw)

        hands = []

        def arm_pass(k_, *a, **kw):
            kit.cut = cut
            k_.c.save(); k_.c.set_line_join(1)        # 13 Dec: the elbows' corners a touch softer (round joins)
            try:
                h = arm0(k_, *a, **kw)
            finally:
                kit.cut = cut0
                k_.c.restore()
            m = k_.c.get_matrix()
            hands.append(m.transform_point(*h))
            return h

        kit.person = person
        try:
            with contextlib.ExitStack() as st:
                if kit.HAND[0] is None:
                    st.enter_context(_people(*pam_jobs(pose)))
                if _key(pose) == _key(pt.POSE_READ) and kit.HAND[0] is not None:   # the clutches are her hands: the
                    hook_r = kit.HAND[0]                                             # rig's quiet hands met under
                    kit.HAND[0] = lambda *a_, **kw_: None                            # them, "a third hand" (13 Dec)
                    st.callback(lambda: kit.HAND.__setitem__(0, hook_r))
                with _skip_skin_balls(pt, pt.SKIN, (9.5 * s,)):
                    out = pam0(k, x, feet, s, pose, face, look, seed, badge, False, mouth)
                _record()
        finally:
            kit.person, kit.arm, kit.cut = person0, arm0, cut0
        if len(hands) >= 2:
            inv = k.c.get_matrix(); inv.invert()
            LAST["pam_hands"] = [inv.transform_point(*h) for h in hands[-2:]]
        if form:
            form_held(k, out["hands"], s, seed + 60)
        return out
    return pam


def form_held(k, hands, s, seed=0):
    """Row board_two (rules-hands-and-phones.md; silhouettes 2/2 over grab-at-the-sides and palms-under): the form
    first, then a clutch at each upper corner, the back of the hand on top, four fingers down over its front, the
    thumb behind. Prop first (13 Dec review P0, "the fingers like a comb", both hands under the form): the form hangs
    from where Pam's arms really end (READ_GRIP aims them at its upper corners, the forearms coming in from outside
    its edges: lesson 161, "a sheet that hides the wrist turns the hand into a stamp"). tg_sb's lifted hands: unused."""
    import pam_tg as pt
    import hands_v6
    real = LAST["pam_hands"] or hands
    (ax, ay), (bx, by) = real
    w = 15 * W_F * s
    bw, bh = FORM_SIZE[0] * s, FORM_SIZE[1] * s       # pam_tg.form_held's form is 44 x 56
    cx, cy = (ax + bx) / 2, (ay + by) / 2 + bh / 2    # its top edge through the grips

    def board(k_):
        sc = bw / (44 * s)                            # the same form, drawn larger about its centre
        k_.c.save(); k_.c.translate(cx, cy); k_.c.scale(sc, bh / (56 * s)); k_.c.translate(-cx, -cy)
        with _skip_skin_balls(pt, pt.SKIN, (9.5 * s,)):
            _SAVED["form_held"](k_, [(cx - 22 * s, cy + 8 * s), (cx + 22 * s, cy + 8 * s)], s, seed)
        k_.c.restore()
    import tg_clutch5
    wr = []
    rp = pt.POSE_READ                                 # the wrist stubs run back up each forearm (hand -> elbow)
    for side, (a1, a2) in ((-1, rp[0:2]), (1, rp[2:4])):
        a = math.radians(a1 + a2)
        wr.append((-math.sin(a) * 30 * s, -math.cos(a) * 30 * s))
    tg_clutch5.board_two(k, cx, cy, bw, bh, w, pt.SKIN, board, wrists=wr)


FORM_SIZE = [70.0, 88.0]                              # Tomas 13 Dec: option 3 (tg5_pam_form_options.png)
READ_GRIP = [35.0 - 0.42 * 15 * W_F, 36.0]            # board_two's corner grips: x from her centre, y below BT


# ---------------------------------------------------------------------------------------------------- Sofía
def _sofia(sofia0):
    import hands_ps as hp
    import sofia_tg as stg
    import sofia_v4 as sv

    def sofia(k, x, feet, s=1.0, pose="stand", *a, **kw):
        jobs = SOFIA_JOBS.get(pose, ("quiet", "quiet"))
        if pose == "correct":                       # the rig's fanned-finger overlay keys on the name: give it the angles
            kit.ARM_POSES["_tg5_correct"] = stg.POSES["correct"]
            pose = "_tg5_correct"
        arm_v4 = sv._arm

        def arm(k_, sx, sy, a1, a2, seed, ln=48, w=17):
            """mf_canon.enable_batch2's arm: kit.arm (the canon's tapered arm and hand), the sleeve as a costume layer
            over the upper arm (sofia_v4's rolled sleeve: blouse to the elbow, a cuff)."""
            side = -1 if sx < 0 else 1
            job = jobs[0 if side < 0 else 1]
            with _people(job, job):
                hp._N[0] = 0 if side < 0 else 1
                h = kit.arm(k_, sx, sy, a1, a2, sv.SKIN, sv.SKIN, seed, ln, w)
                _record()
            _sleeve(k_, sx, sy, a1, ln, w, sv.BLOUSE)
            return h
        sv._arm = arm
        try:
            return sofia0(k, x, feet, s, pose, *a, **kw)
        finally:
            sv._arm = arm_v4
            kit.ARM_POSES.pop("_tg5_correct", None)
    return sofia


def _sleeve(k, sx, sy, a1, ln, w, col):
    from kit import cut
    d = (math.sin(math.radians(a1)), math.cos(math.radians(a1)))
    ex, ey = sx + d[0] * ln, sy + d[1] * ln
    ang = math.atan2(ey - sy, ex - sx)
    nx, ny = -math.sin(ang), math.cos(ang)
    wa, wb = w + 3, w + 1
    cut(k, [(sx + nx * wa / 2, sy + ny * wa / 2), (ex + nx * wb / 2, ey + ny * wb / 2),
            (ex - nx * wb / 2, ey - ny * wb / 2), (sx - nx * wa / 2, sy - ny * wa / 2)], col, shadow=False, lw=2)
    cx, cy = ex - (ex - sx) * 0.12, ey - (ey - sy) * 0.12
    nx2, ny2 = nx * (w / 2 + 2), ny * (w / 2 + 2)
    cut(k, [(cx + nx2, cy + ny2), (ex + nx2, ey + ny2), (ex - nx2, ey - ny2), (cx - nx2, cy - ny2)], col,
        shadow=False, lw=2)


# ---------------------------------------------------------------------------------------------------- the table
# mf_canon's hands_on_table, reused: tg_set.table is drawn after the people (its top, the form, the turkey), so a hand
# resting on the table would sit under it. Every canon hand drawn in this frame is recorded; after the table, a hand
# whose point lies on the table's top is drawn again (one hand, two passes), clipped to the top so the forearm still
# goes behind the table's front edge. tg_sb.room() starts every frame's drawing and clears the record.
HANDS = []
TABLE_JOBS = ("palm", "point_t", "point")


def _record():
    import hands_ps as hp
    for m, a in hp.DRAWN:
        if not any(m2 == m and a2 == a for m2, a2 in HANDS):
            HANDS.append((m, a))


def _hands_on_table(k):
    import hands_ps as hp
    import tg_set as ts
    c = k.c
    inv = c.get_matrix(); inv.invert()
    for m, a in list(HANDS):
        if a[0] not in TABLE_JOBS:                  # a resting hand stays where v4 had it (behind the turkey, under
            continue                                #  the table's top); only a hand doing a job on the table comes over
        dx, dy = m.transform_point(a[1], a[2])
        ux, uy = inv.transform_point(dx, dy)
        if ts.TABLE_TOP - 10 <= uy <= ts.TABLE_TOP + 24:
            c.save()
            c.rectangle(-4000, ts.TABLE_TOP - 60, 9000, 78); c.clip()
            c.set_matrix(m)
            hp.draw(k, *a)
            c.restore()


# ---------------------------------------------------------------------------------------------------- on / off
@contextlib.contextmanager
def _people(left, right):
    import canon_hands as ch
    import canon_enforce as ce
    ce.job(left); ce.job(right)                     # a name that is not a table row stops here
    with ch.people(left, right):
        yield


def enable():
    if _SAVED:
        return
    import canon_enforce as ce
    import don_tg as dt
    import pam_tg as pt
    import sofia_tg as stg
    import tg_sb as sb
    import tg_animatic                              # noqa: F401  its lip-sync proxies copy tg_sb's dt / pt / st module
    #                                                 dicts on import: imported here first, so they copy the originals
    #                                                 (never a wrapper), and the copies are switched below as well
    ce.setup(edition=EDITION)
    _SAVED.update(don=dt.don, pam=pt.pam, form_held=pt.form_held, sofia=stg.sofia,
                  tap=dt.tapping_finger, sb_ellipse=sb.ellipse,
                  proxy=[(m, n, getattr(m, n)) for m, n in ((sb.pt, "form_held"), (sb.dt, "tapping_finger"))
                         if m.__name__.endswith("_lips")])
    dt.don = _don(_SAVED["don"])
    pt.pam = _pam(_SAVED["pam"])
    pt.form_held = form_held
    stg.sofia = _sofia(_SAVED["sofia"])
    dt.tapping_finger = lambda *a, **kw: None        # the overlay finger: Don's own hand is point_t
    ell0 = _SAVED["sb_ellipse"]

    def sb_ellipse(k, x, y, rx, ry, col, *a, **kw):  # tg_sb's hand balls (s1 l.151, s6 l.257: 10 px of Don's skin)
        if col == dt.SKIN and abs(rx - 10) < 0.3 and abs(ry - 10) < 0.3:
            return None
        return ell0(k, x, y, rx, ry, col, *a, **kw)
    sb.ellipse = sb_ellipse
    for m, n, _f in _SAVED["proxy"]:
        setattr(m, n, {"form_held": form_held, "tapping_finger": dt.tapping_finger}[n])
    consts = []
    for real, mods in _pose_modules().items():
        for name in FIX[real]:
            orig = getattr(mods[0], name, None)
            if orig is None:
                continue
            new = fixed_pose(name, orig)
            REMAP[_key(orig)] = new
            if name in ("POSE_BITE", "POSE_FREEZE_BITE"):
                BITE_REACH[_key(new)] = 1.0 if name == "POSE_BITE" else 0.55
            for m in mods:
                consts.append((m, name, getattr(m, name)))
                setattr(m, name, new)
    import tg_a5 as A                                 # the prop sets the grip: Pam's READ arms aimed at the form's edges
    bt = -300 * kit.PEOPLE["PAM"]["h"] + 78
    l1, l2 = A.solve((-40.0, bt + 14), (-READ_GRIP[0], bt + READ_GRIP[1]), 0)
    r1, r2 = A.solve((40.0, bt + 14), (READ_GRIP[0], bt + READ_GRIP[1]), 1)
    for m in _pose_modules()["pam_tg"]:
        orig = m.POSE_READ
        REMAP[_key(orig)] = (l1, l2, r1, r2)
        consts.append((m, "POSE_READ", orig))
        m.POSE_READ = (l1, l2, r1, r2)
    _SAVED["consts"] = consts
    import tg_set as ts
    _SAVED["table"], _SAVED["room"] = ts.table, sb.room
    table0, room0 = ts.table, sb.room

    def table(k, *a, **kw):
        r = table0(k, *a, **kw)
        _hands_on_table(k)
        return r

    def room(k, t):
        HANDS.clear()
        return room0(k, t)
    ts.table, sb.room = table, room
    import hands_lr
    _SAVED["lr_side"] = hands_lr.side
    hands_lr.side = thumb_side(_SAVED["lr_side"])


THUMB_RAISED = math.sin(math.radians(12))      # forearm at or above 12 deg below level: raised or level
THUMB_DOWN = 0.30


def thumb_side(side0):
    """13 Dec (Tomas: "jeigu alkune yra sulenkta nykstys negali ziureti zemyn"; rules-hands-and-phones.md: the elbow
    below the hand -> the thumb up, toward the head, never down). hands_lr.side() gives arm * sign(sin a), which on a
    forearm raised and leaning in (across the head, across the chest) or held level puts the thumb DOWN on screen.
    v5 only: there the thumb goes on the forearm's upper side. A canon fix is a new edition in uptimez (Tomas's call)."""
    def side(arm, d):
        s = side0(arm, d)
        n = math.hypot(d[0], d[1]) or 1.0
        if d[1] / n < THUMB_RAISED and d[0] * s / n > THUMB_DOWN:
            s = -s
        return s
    return side


def disable():
    if not _SAVED:
        return
    import canon_enforce as ce
    import canon_hands as ch
    import don_tg as dt
    import pam_tg as pt
    import sofia_tg as stg
    import tg_sb as sb
    dt.don, pt.pam, pt.form_held, stg.sofia = _SAVED["don"], _SAVED["pam"], _SAVED["form_held"], _SAVED["sofia"]
    dt.tapping_finger, sb.ellipse = _SAVED["tap"], _SAVED["sb_ellipse"]
    for m, n, f in _SAVED["proxy"]:
        setattr(m, n, f)
    for m, name, v in reversed(_SAVED["consts"]):
        setattr(m, name, v)
    REMAP.clear()
    BITE_REACH.clear()
    import tg_set as ts
    ts.table, sb.room = _SAVED["table"], _SAVED["room"]
    HANDS.clear()
    import hands_lr
    hands_lr.side = _SAVED["lr_side"]
    _SAVED.clear()
    LAST["pam_hands"] = None
    ce.relax()
    ch.teardown()
