"""Happy Compliance v12, stage 3: the Christmas rigs on the canon hands (happy-compliance/happy-compliance-plan-v1.md,
jobs in happy-compliance-hand-jobs-v1.md). Canon: DITreneris/uptimez 09218a9, edition 2026-12-13 asked for by name,
entered through canon_enforce (STRICT).

Nothing here edits a shared file: enable() swaps, at runtime, the xmas rigs' hand points for wrappers, disable() puts
every one back (hc_regress's LEAK check proves it). Reused, named (uptimez/CLAUDE.md "Reuse what was approved"):

  mf_canon._skip_skin_balls      the rigs' own hand balls draw nothing (Don's ball over the razor, Pam's)
  mf_canon.enable_batch2's arm   Sofía's arm through kit.arm + the canon hand; her sleeve a costume layer over the
                                 upper arm (here the xmas nurse sleeve: white, red cuff), and no nail (canon: no nail)
  hands_ps.redraw_at             the hand drawn again over a held prop (the razor): one hand, two passes (lesson 224)
  day1_bp_room's rob_hand        the robot's two hands from the canon: rest (kit's own ball, its steel) and the
                                 gripper (bp_hand_sheet._robot_grip, without the sheet's own arm)

Jobs per figure are set by the caller: JOBS["DON"] = ("quiet", "handle_grip") etc. (screen-left, screen-right hand
of the rig's own left and right arm: index 0 is the arm at sx < 0).
"""
import contextlib
import math

import kit
from mf_canon import _skip_skin_balls

EDITION = "2026-12-13"
_SAVED = {}
PINCH_WRIST = [True]        # 14 Dec (Tomas: "sutvarkyti riešą"): pinch v9.1 (1 Dec) has its own round wrist stub, 0.60 w
#   wide, from before the tapered arm (11 Dec): on the taper's wrist (w - 4) its round end showed as a knob. Here the
#   stub is cut off at the palm's back, where the palm is as wide as the taper's wrist. False: pinch v9.1 as drawn.
THUMB_OUT = [True]          # 14 Dec (Tomas "B": "kai rankos nuleistos, nykštys gali būti ir žemai"): Sofía's pinch on
#   her hanging arms has the thumb on the outside, low; the canon's hanging rule (hands_lr: thumb toward the body) read
#   as swapped hands, because pinch's hooked index on the outside looked like a thumb. Only this job, only here: the
#   hands_lr log still records its own pick (toward the body), so its check does not see this flip.
CONTACTS = []
LAST_ORN = [None]           # the last bauble hung from a pinch: (centre, radius) in device space (the board's handover)               # Sofía's pinch hands this drawing: (hand point, contact point), in her rig's units
JOBS = {"DON": ("quiet", "quiet"), "PAM": ("quiet", "quiet"), "SOFIA": ("quiet", "quiet"), "ROBOT": ("rest", "rest")}


def _sofia_arm(k, sx, sy, a1, a2, seed, ln=48, w=17):
    """sofia_xmas._arm through kit.arm and the canon's hand; the nurse sleeve (white, a red cuff) over the upper arm."""
    import canon_hands as ch
    import hands_ps as hp
    import sofia_xmas as sxm
    from kit import cut
    side = -1 if sx < 0 else 1
    job = JOBS["SOFIA"][0 if side < 0 else 1]
    with ch.people(job, job), _pinch_wrist(), _pinch_flip():
        hp._N[0] = 0 if side < 0 else 1
        hx, hy = kit.arm(k, sx, sy, a1, a2, sxm.SKIN, sxm.SKIN, seed, ln, w)
    d = lambda a: (math.sin(math.radians(a)), math.cos(math.radians(a)))
    if job == "pinch":                                # the bauble's loop goes between the pads (hands_v9_pinch.RIM_X)
        import hands_v9_pinch as h9
        fd = d(a1 + a2)
        hw = w * 1.15 * 1.25                          # kit.arm's hand width, then hands_ps.hand's
        CONTACTS.append((hp.DRAWN[-1], (hx + fd[0] * h9.RIM_X * hw, hy + fd[1] * h9.RIM_X * hw)))
    ex, ey = sx + d(a1)[0] * ln, sy + d(a1)[1] * ln
    ang = math.atan2(ey - sy, ex - sx)
    ux, uy = math.cos(ang), math.sin(ang)
    nx, ny = -uy * (w / 2 + 2.5), ux * (w / 2 + 2.5)
    q = lambda t: (sx + ux * ln * t, sy + uy * ln * t)
    (p0x, p0y), (p1x, p1y), (p2x, p2y) = q(-0.08), q(0.42), q(0.52)
    cut(k, [(p0x + nx, p0y + ny), (p1x + nx, p1y + ny), (p1x - nx, p1y - ny), (p0x - nx, p0y - ny)], sxm.WHITE,
        shadow=False, lw=2)
    cut(k, [(p1x + nx, p1y + ny), (p2x + nx, p2y + ny), (p2x - nx, p2y - ny), (p1x - nx, p1y - ny)], sxm.RED,
        shadow=False, lw=1.8)
    return hx, hy


def _pinch_joined(c, w, skin, arm):
    """pinch v9.1 without its round wrist stub: cut at the palm's back, where the palm is as wide as the tapered arm's
    wrist (0.24 w a side here, the taper's w - 4 = 0.25 w), so the arm runs straight into the palm, no knob."""
    import hands_v9_pinch as h9
    c.save(); c.rectangle(-0.02 * w, -3 * w, 4 * w, 6 * w); c.clip()
    h9.pinch(c, w, skin, arm)
    c.restore()
    c.new_path(); c.rectangle(-0.10 * w, -0.20 * w, 0.20 * w, 0.40 * w)    # no line across the joint (quiet v8's
    c.set_source_rgb(*skin); c.fill()                                    # skin over the seam)


@contextlib.contextmanager
def _pinch_flip():
    """the pinch drawer with its thumb side turned (THUMB_OUT)"""
    import hands_v4 as hv
    old = hv.DRAW.get("pinch")
    if THUMB_OUT[0] and old is not None:
        hv.DRAW["pinch"] = lambda c, w, skin, arm, *a, **kw: old(c, w, skin, -arm, *a, **kw)
    try:
        yield
    finally:
        hv.DRAW["pinch"] = old


@contextlib.contextmanager
def _pinch_wrist():
    import hands_v4 as hv
    old = hv.DRAW.get("pinch")
    if PINCH_WRIST[0]:
        hv.DRAW["pinch"] = _pinch_joined
    try:
        yield
    finally:
        hv.DRAW["pinch"] = old


def _rob_hand(k_, hx, hy, ww, sk, sd, d, sg):
    """The robot's hands, the canon's two: rest (kit's own ball) and the gripper (along the forearm)."""
    job = JOBS["ROBOT"][0 if hx < 0 else 1]
    if job == "grip":
        import bp_hand_sheet as bh
        c_ = k_.c
        c_.save(); c_.translate(hx, hy); c_.rotate(math.atan2(d[1], d[0])); c_.scale(ww / 22.0, ww / 22.0)
        c_.rectangle(1, -60, 120, 120); c_.clip()
        bh._robot_grip(c_, -6, 0)
        c_.restore()
        return None
    return kit.ellipse(k_, hx, hy, ww / 1.15 * 0.6, ww / 1.15 * 0.6, sk, sd, shadow=False, lw=2)


def enable():
    if _SAVED:
        return
    import canon_enforce as ce
    import canon_hands as ch
    import hands_ps as hp
    import sofia_xmas as sxm
    import don_xmas as dx
    import pam_xmas3 as px
    import santa_robot as sr
    ce.setup(edition=EDITION)
    _SAVED.update(ornament=sxm.ornament, sofia=sxm.sofia, sofia_arm=sxm._arm, don=dx.don, razor=dx.razor, pam=px.pam, robot=sr.robot)
    sxm._arm = _sofia_arm
    sofia0 = sxm.sofia

    orn0 = sxm.ornament

    def ornament(k, x, y, r=16, seed=0, col=sxm.ORN_RED):
        """with the pinch job, the bauble hangs from the contact by its loop and the hand is drawn again over it"""
        if not CONTACTS:
            return orn0(k, x, y, r, seed, col)
        (m, args), (cx, cy) = CONTACTS.pop(0)      # people() clears hands_ps.DRAWN per arm: the record is kept here
        out = orn0(k, cx, cy + r * 1.42, r, seed, col)
        c_ = k.c
        LAST_ORN[0] = (c_.user_to_device(cx, cy + r * 1.42), c_.user_to_device_distance(r, 0)[0])
        with _pinch_wrist(), _pinch_flip():
            c_.save(); c_.set_matrix(m); hp.draw(k, *args); c_.restore()      # one hand, two passes (lesson 224)
        return out

    def sofia(k, *a, **kw):                           # her rig's own balls over the bauble hands, and the red nail
        CONTACTS.clear()
        with _skip_skin_balls(sxm, sxm.SKIN, (9.5,)), _skip_skin_balls(sxm, sxm.RED, (3.2,)):
            try:
                return sofia0(k, *a, **kw)
            finally:
                CONTACTS.clear()
    sxm.ornament = ornament
    sxm.sofia = sofia

    don0, razor0, pam0, robot0 = dx.don, dx.razor, px.pam, sr.robot

    def razor(k, hand, *a, **kw):
        with _skip_skin_balls(dx, kit.PEOPLE["DON"]["skin"], (10,)):
            out = razor0(k, hand, *a, **kw)
        hp.redraw_at(k, *hand)                        # the canon hand over the handle (one hand, two passes)
        return out

    def don(k, *a, **kw):
        with ch.people(*JOBS["DON"]):
            return don0(k, *a, **kw)

    def pam(k, x, feet, s=1.0, *a, **kw):
        """pam_xmas clips kit.person at the cardigan's hem (to cut the legs), and that cut her hands off (v11: Tomas
        14 Dec "pam rankų apskritai nematau"). Her two arms are recorded inside the clip (where kit.person would draw
        them, with their transforms) and drawn after it, unclipped, ending in the canon's hands; the sleeve stops at
        the wrist (pam_mf's one-wrist cut, 10 Dec)."""
        import pam_xmas as pxv2
        rec = []
        person0, arm0 = kit.person, kit.arm

        def rec_arm(k_, sx, sy, a1, a2, col, skin, seed_, ln=48, w=17):
            rec.append((k_.c.get_matrix(), (sx, sy, a1, a2, col, skin, seed_, ln, w)))
            d = lambda a_: (math.sin(math.radians(a_)), math.cos(math.radians(a_)))
            return (sx + d(a1)[0] * ln + d(a1 + a2)[0] * ln, sy + d(a1)[1] * ln + d(a1 + a2)[1] * ln)

        def person(*pa, **pk):
            kit.arm = rec_arm
            try:
                return person0(*pa, **pk)
            finally:
                kit.arm = arm0
        kit.person = person
        try:
            with _skip_skin_balls(pxv2, kit.PEOPLE["PAM"]["skin"], (9.5 * s,)):
                out = pam0(k, x, feet, s, *a, **kw)
        finally:
            kit.person = person0
        cut0, n_cut = kit.cut, [0]

        def _cut(k_, pts, *ca, **ckw):                    # pam_mf's cut: the forearm ends where the wrist starts
            n_cut[0] += 1
            if n_cut[0] % 2 == 0 and len(pts) == 4:
                (x0, y0), (x1, y1), (x2, y2), (x3, y3) = pts
                ln_ = math.hypot(x1 - x0, y1 - y0) or 1.0
                pull = min(0.5 * 17 * 1.15 * 1.25, ln_ * 0.4)
                dx, dy = (x1 - x0) / ln_ * pull, (y1 - y0) / ln_ * pull
                pts = [(x0, y0), (x1 - dx, y1 - dy), (x2 - dx, y2 - dy), (x3, y3)]
            return cut0(k_, pts, *ca, **ckw)
        c = k.c
        kit.cut = _cut
        try:
            if PAM_TOP[0]:                                # a throwing arm crossing the body is drawn last, over the
                rec.sort(key=lambda r: (r[1][0] < 0) == (PAM_TOP[0] < 0))   # other arm (14 Dec: not under its armpit)
            for m, (sx, sy, a1, a2, col, skin, seed_, ln, w) in rec:
                side = -1 if sx < 0 else 1
                job = JOBS["PAM"][0 if side < 0 else 1]
                c.save(); c.set_matrix(m)
                with ch.people(job, job):
                    hp._N[0] = 0 if side < 0 else 1
                    kit.arm(k, sx, sy, a1, a2, col, skin, seed_, ln, w)
                c.restore()
        finally:
            kit.cut = cut0
        return out

    def robot(k, *a, **kw):
        old = kit.HAND[0]
        kit.HAND[0] = _rob_hand
        try:
            return robot0(k, *a, **kw)
        finally:
            kit.HAND[0] = old

    dx.razor, dx.don, px.pam, sr.robot = razor, don, pam, robot
    _SAVED["pam_faces"] = px._faces
    px._faces = _fury_faces(px._faces)
    _SAVED["hr_fix"] = sr.HR_FIX                  # 14 Dec (Tomas: "HR raidės netelpa į lentelę"): santa_robot's own fix,
    sr.HR_FIX = True                              # the lettering centred inside the card (storyboard v2, Raises' robot_tg)


def disable():
    if not _SAVED:
        return
    import canon_hands as ch
    import sofia_xmas as sxm
    import don_xmas as dx
    import pam_xmas3 as px
    import santa_robot as sr
    sxm._arm, sxm.sofia, sxm.ornament = _SAVED["sofia_arm"], _SAVED["sofia"], _SAVED["ornament"]
    px._faces = _SAVED["pam_faces"]
    sr.HR_FIX = _SAVED["hr_fix"]
    dx.don, dx.razor, px.pam, sr.robot = _SAVED["don"], _SAVED["razor"], _SAVED["pam"], _SAVED["robot"]
    _SAVED.clear()
    ch.teardown()


def _fury_faces(faces0):
    """Pam's "fury" face for the throw (14 Dec, Tomas picked A): eyes on Don, brows down hard into a V, teeth
    clenched in a flat wide mouth. A film-local face: pam_xmas3 is imported by other approved films and stays
    byte-identical (hc_regress FILES), so the face is added here, over its face function, while hc_canon is on."""
    import pam_mf as pm
    from kit import INK as ink

    def faces(inner_mf, mouth):
        draw0 = faces0(inner_mf, mouth)

        def face_draw(k, x, y, face, look, glasses=False, seed=0):
            if face != "fury":
                return draw0(k, x, y, face, look, glasses=glasses, seed=seed)
            c = k.c
            inner_mf(k, x, y, "pressed", look, glasses=glasses, seed=seed)
            pm._brows(c, x, y, ((-28, -27), (-8, -15)), ((8, -15), (28, -27)), w=5.0)
            pm._mouth_erase(k, x, y, seed)
            c.save(); c.translate(x, y + 28)
            c.rectangle(-11, -4.5, 22, 9); c.set_source_rgb(1, 1, 1); c.fill_preserve()
            c.set_source_rgb(*ink); c.set_line_width(2.6); c.stroke()
            c.set_line_width(1.4); c.move_to(-11, 0); c.line_to(11, 0)
            for tx_ in (-5.5, 0, 5.5):
                c.move_to(tx_, -4.5); c.line_to(tx_, 4.5)
            c.stroke(); c.restore()
        return face_draw
    return faces


PAM_TOP = [0]   # -1 / +1: Pam's arm on that screen side is drawn over the other one


@contextlib.contextmanager
def jobs(**kw):
    """with jobs(DON=("quiet", "handle_grip")): ... sets a figure's two rows for one drawing."""
    old = dict(JOBS)
    JOBS.update(kw)
    try:
        yield
    finally:
        JOBS.clear(); JOBS.update(old)
