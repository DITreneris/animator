"""Mandatory Fun v5: the whole film on the canon hands (Tomas 11 Dec: "TAIP, VISAME FILME"). The hand jobs are
mandatory-fun/mf-hand-jobs-v1.md. Canon: DITreneris/uptimez, edition 2026-12-11b (quiet v8, the tapered arm).

enable() wraps the MF rigs (don_mf.don, pam_mf.pam) so every call draws inside canon_hands.people() with the shapes of the
job table, and turns the rigs' own hand overlays (Pam's thumbs-up block, her finger-up and the ball under her glasses
finger) into the canon's rows. A call already inside people() (the cuffed shots set their own hands) is left alone.
Nothing here edits a shared file; disable() puts everything back. Opt-in from mf_anim5.py."""
import contextlib

import kit

EDITION = "2026-12-11b"
_SAVED = {}


def _key(p):
    return tuple(round(v, 3) for v in p) if isinstance(p, tuple) else p


def don_jobs(pose):
    import don_mf as dm
    table = {_key(dm.POSE_HERO): ("point", "fist"), _key(dm.POSE_CLUTCH): ("fist", "fist"),
             _key(dm.POSE_CLUTCH_CLEAR): ("fist", "fist")}   # v5.3: fists at the chest, as v4
    return table.get(_key(pose), ("quiet", "quiet"))


def pam_jobs(pose, thumb, finger):
    if thumb:
        return ("quiet", "thumb")
    if finger is True or finger == "bridge":
        return ("quiet", "point")
    return ("quiet", "quiet")


@contextlib.contextmanager
def _skip_skin_balls(mod, skin, sizes):
    """the rig's own hand-ball calls (ellipse of `skin` at one of `sizes`) draw nothing"""
    orig = mod.ellipse

    def ellipse(k, x, y, rx, ry, col, *a, **kw):
        if col == skin and any(abs(rx - s_) < 0.6 and abs(ry - s_) < 0.6 for s_ in sizes):
            return None
        return orig(k, x, y, rx, ry, col, *a, **kw)
    mod.ellipse = ellipse
    try:
        yield
    finally:
        mod.ellipse = orig


def enable():
    if _SAVED:
        return
    import canon_hands as ch
    import don_mf as dm
    import hands_ps as hp
    import pam_mf as pm
    ch.setup(edition=EDITION)
    _SAVED["don"], _SAVED["pam"] = dm.don, pm.pam
    don0, pam0 = dm.don, pm.pam

    def inside():
        return kit.HAND[0] is hp.hand

    def don(k, x, feet, s=1.0, pose="stand", *a, **kw):
        if inside():
            return don0(k, x, feet, s, pose, *a, **kw)
        with ch.people(*don_jobs(pose)):
            return don0(k, x, feet, s, pose, *a, **kw)

    def pam(k, x, feet, s=1.0, pose="stand", face="neutral", look=(0, 0), seed=40, badge=True, glasses="low",
            cuff=None, finger=False, mouth=None, lean=0.0, cuff_open=0.0, thumb=False):
        jobs = pam_jobs(pose, thumb, finger)
        kw = dict(face=face, look=look, seed=seed, badge=badge, glasses=glasses, cuff=cuff, mouth=mouth, lean=lean,
                  cuff_open=cuff_open)
        f2 = False                                                   # the rig's finger overlays off: the canon point
        if finger is True and pose == pm.POSE_FINGER:                # shot 5: the forearm up, the finger up, beside
            pose = (-8, 0) + pm.ik(1, 62, pm.BT + 6)                 # her shoulder, clear of the cheek
        if finger == "bridge":                                       # shot 11 (v5.3, Tomas A): the forearm up from
            pose = tuple(pose[:2]) + (-45, -135)                     # below, the canon's point_t (no thumb), the tip
            jobs = ("quiet", "point_t")                              # on the glasses' bridge; the pinch read "scratching"
        s_ = s
        with _skip_skin_balls(pm, pm.SKIN, (10.2 * s_,)):           # the ball under the glasses finger
            if inside():
                return pam0(k, x, feet, s, pose, finger=f2, thumb=False, **kw)
            with ch.people(*jobs):
                return pam0(k, x, feet, s, pose, finger=f2, thumb=False, **kw)
    dm.don, pm.pam = don, pam


def disable():
    if not _SAVED:
        return
    import don_mf as dm
    import pam_mf as pm
    dm.don, pm.pam = _SAVED.pop("don"), _SAVED.pop("pam")


# ---------------------------------------------------------------- batch 2 (Tomas 11 Dec: "tvarkyk"): Sofía, and every
# hand that rests on the table drawn again over the table's top
ARMS = []            # this frame's arms with a canon hand: (draw-again fn, the hand's device point)
REDRAW = [False]
RAISE = 25           # v5.3: Sofía's seat, this much higher than the rig's (body units)     # while a hand is drawn again over the table, nothing is recorded
SOFIA_JOBS = [("quiet", "quiet")]
_SOFIA = {}


def sofia_jobs(pose, carry):
    if carry or pose == "carry":
        return ("quiet", "quiet")                     # under the notebook; the clutch is drawn over it after the rig
    return {"write": ("quiet", "pinch"), "page": ("quiet", "palm"), "close": ("palm", "palm")}.get(pose, ("quiet", "quiet"))


def _ik(sx, sy, tx, ty, side, ln=48):
    """kit's convention (0 down, +90 screen right): the hand at (tx, ty), the elbow out (pam_mf.ik's rule)."""
    import math
    vx, vy = tx - sx, ty - sy
    D = min(math.hypot(vx, vy), 2 * ln - 0.5)
    angD = math.degrees(math.atan2(vx, vy))
    al = math.degrees(math.acos(D / (2 * ln)))
    best = None
    for sg in (1, -1):
        a1 = angD + sg * al
        ex = sx + math.sin(math.radians(a1)) * ln
        if best is None or ex * side > best[0]:
            best = (ex * side, a1, -2 * sg * al)
    return best[1], best[2]


def enable_batch2():
    import math
    import canon_hands as ch
    import hands_ps as hp
    import mf_set as ms
    import sofia_mf as sm
    import sofia_v4 as sv
    if _SOFIA:
        return
    W_F = 1.15 * 1.25
    # her poses at the table: the pen hand ON the table's top (the rig had it 50 below, behind the table), the page hand
    # above the page (it was behind the table's front)
    sh_y = -214.15                                     # her shoulder (sofia_mf: body_top + 14), body units above her feet
    # v5.3 (Tomas 11 Dec, A): she sits RAISE higher, so the table's top is ~68 below her shoulder, not 43: with the
    # canon's two 48 bones her hands lie on the notebook's two pages with the elbows low beside her ribs
    seat = ms.FEET + ms.SEAT_DROP
    top = ms.TABLE_TOP + 5 - (seat - RAISE)
    _SOFIA["poses"] = dict(sm.POSES)
    # v5.2 (Tomas 11 Dec, A): the pen hand in from the side, so the elbow sits low beside her ribs at the table's top
    # and the forearm lies across to the notebook, as on her canon sheet ("back to writing"); was under the shoulder
    sm.POSES["write"] = _ik(-39, sh_y, -20, top, -1) + _ik(39, sh_y, 32, top, 1)
    sm.POSES["page"] = _ik(-39, sh_y, -20, top, -1) + _ik(39, sh_y, 34, top - 16, 1)

    arm0 = sv._arm

    def arm(k, sx, sy, a1, a2, seed, ln=48, w=17):
        """v5.1 (Tomas 11 Dec: "kanonas yra vienas"): her arm goes the same way as Don's and Pam's: kit.arm, the
        canon's tapered arm and the canon's hand on its hook. Her canon sheet (uptimez-sofia-mf-v2: teal sleeve to the
        elbow, rolled cuff, bare forearm) is a costume layer over the upper arm only."""
        side = -1 if sx < 0 else 1
        job = SOFIA_JOBS[0][0 if side < 0 else 1]
        with ch.people(job, job):
            hp._N[0] = 0 if side < 0 else 1
            hx, hy = kit.arm(k, sx, sy, a1, a2, sv.SKIN, sv.SKIN, seed, ln, w)
        sleeve(k, sx, sy, a1, a2, ln, w)

        def again(k_, _a=(sx, sy, a1, a2, seed, ln, w), _job=job, _side=side):
            with ch.people(_job, _job):
                hp._N[0] = 0 if _side < 0 else 1
                kit.arm(k_, _a[0], _a[1], _a[2], _a[3], sv.SKIN, sv.SKIN, _a[4], _a[5], _a[6])
            sleeve(k_, _a[0], _a[1], _a[2], _a[3], _a[5], _a[6])
        if not REDRAW[0]:
            ARMS.append((k.c.get_matrix(), again, k.c.user_to_device(hx, hy)))
        return hx, hy

    def sleeve(k, sx, sy, a1, a2, ln, w):
        """her canon sheet's sleeve: teal from the shoulder to the elbow (the canon arm's widths there), a rolled cuff"""
        from kit import cut
        d = lambda a: (math.sin(math.radians(a)), math.cos(math.radians(a)))
        ex, ey = sx + d(a1)[0] * ln, sy + d(a1)[1] * ln
        ang = math.atan2(ey - sy, ex - sx)
        for (ax, ay, bx, by, wa, wb) in ((sx, sy, ex, ey, w + 3, w + 1),):
            nx, ny = -math.sin(ang), math.cos(ang)
            cut(k, [(ax + nx * wa / 2, ay + ny * wa / 2), (bx + nx * wb / 2, by + ny * wb / 2),
                    (bx - nx * wb / 2, by - ny * wb / 2), (ax - nx * wa / 2, ay - ny * wa / 2)], sv.BLOUSE,
                shadow=False, lw=2)
        nx, ny = -math.sin(ang) * (w / 2 + 2), math.cos(ang) * (w / 2 + 2)
        cx, cy = ex - (ex - sx) * 0.12, ey - (ey - sy) * 0.12
        cut(k, [(cx + nx, cy + ny), (ex + nx, ey + ny), (ex - nx, ey - ny), (cx - nx, cy - ny)], sv.BLOUSE,
            shadow=False, lw=2)
    _SOFIA["arm"] = arm0
    sv._arm = arm

    sofia0 = sm.sofia

    def sofia(k, x, feet, s=1.0, pose="stand", *a, **kw):
        carry = kw.get("carry", False)
        if abs(feet - seat) < 0.5:                   # seated at the table: higher (v5.3)
            feet -= RAISE * s
        SOFIA_JOBS[0] = sofia_jobs(pose, carry)
        with _skip_skin_balls(sm, sm.SKIN, (9.0,)):
            o = sofia0(k, x, feet, s, pose, *a, **kw)
        if carry or pose == "carry":                 # her hand over the notebook's edge, the canon's clutch
            hx, hy = o["hands"][0]
            ch.clutch(k, hx + 2 * s, hy - 6 * s, 15 * W_F * s, sv.SKIN, -1)
        return o
    _SOFIA["sofia"] = sofia0
    sm.sofia = sofia
    pen0 = sm.pen

    def pen(k, hx, hy, s=1.0, ang=0.5):
        with _skip_skin_balls(sm, sm.SKIN, (9.0,)):
            return pen0(k, hx, hy, s, ang)
    _SOFIA["pen"] = pen0
    sm.pen = pen

    # kit.arm with a canon hand: record it, so a hand resting on the table can be drawn again over the table's top
    karm0 = kit.arm

    def karm(k, sx, sy, a1, a2, col, skin, seed, ln=48, w=17):
        if kit.HAND[0] is not hp.hand:
            return karm0(k, sx, sy, a1, a2, col, skin, seed, ln, w)
        n0 = hp._N[0]
        job, side = hp.GEST[0][n0 % 2], (-1 if n0 % 2 == 0 else 1)
        hx, hy = karm0(k, sx, sy, a1, a2, col, skin, seed, ln, w)

        def again(k_, _a=(sx, sy, a1, a2, col, skin, seed, ln, w), _job=job, _side=side):
            with ch.people(_job, _job):
                hp._N[0] = 0 if _side < 0 else 1
                karm0(k_, *_a)
        if not REDRAW[0]:
            ARMS.append((k.c.get_matrix(), again, k.c.user_to_device(hx, hy)))
        return hx, hy
    _SOFIA["karm"] = karm0
    kit.arm = karm

    table0 = ms.table

    def table(k):
        table0(k)
        hands_on_table(k)

    def hands_on_table(k):
        c = k.c
        inv = c.get_matrix(); inv.invert()
        for m, again, (dx, dy) in list(ARMS):
            ux, uy = inv.transform_point(dx, dy)
            if ms.TABLE_TOP - 6 <= uy <= ms.TABLE_TOP + 16:       # the hand lies on the table's top
                c.save()
                c.rectangle(-4000, ms.TABLE_TOP - 40, 9000, 58); c.clip()
                c.set_matrix(m)
                REDRAW[0] = True
                try:
                    again(k)
                finally:
                    REDRAW[0] = False
                c.restore()
    _SOFIA["table"] = table0
    ms.table = table
    note0, pen1 = sm.notebook, sm.pen                      # the notebook and the pen lie on the table: the hands over them

    def notebook(k, *a, **kw):
        r = note0(k, *a, **kw)
        hands_on_table(k)
        return r

    def pen2(k, *a, **kw):
        r = pen1(k, *a, **kw)
        hands_on_table(k)
        return r
    _SOFIA["notebook"] = note0
    sm.notebook, sm.pen = notebook, pen2
    try:                                                   # mf_animatic's lip-sync proxies copied sofia_mf's functions
        import mf_animatic as an
        an.SMX.notebook, an.SMX.pen = notebook, pen2
    except ImportError:
        pass

    ell0 = kit.ellipse

    def ellipse(k, x, y, rx, ry, col, *a, **kw):           # the table hands drawn by hand (mf_sb, mf_set_sheet): none
        if col == sv.SKIN and abs(rx - 8.5) < 0.3 and abs(ry - 8.5) < 0.3:
            return None
        return ell0(k, x, y, rx, ry, col, *a, **kw)
    _SOFIA["ellipse"] = ell0
    kit.ellipse = ellipse


def new_frame():
    ARMS.clear()
