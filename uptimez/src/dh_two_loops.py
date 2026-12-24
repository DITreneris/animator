"""DADDY'S HOME as two loops (22 Dec, Tomas 1A 2A 3A 4A 5A): the new drawings only, as stills. Everything else is the v8
scenes with the v11 hands, unchanged.
  Loop 1 "the wrong man":  scenes 1, 4, 5, 6 to 8.2''', then SIT (he drops back into the throne, feet up), then 11.7 = 0.1
  Loop 2 "find my money":  TAG (frame 0), 2.1-2.5', 1.2-1.3b', 3, 8.1, MOM (8.2', 8.2'' without the filter), 8.3-10.6d,
                           11.1-11.4, PUSH (from the robot's camera into the tag: its last drawing is TAG)
No hand is drawn here (Mom's thumb in 8.2'' is Gemini's own pixels, painted on this shot's work frame, 22 Dec, Tomas): SIT is dh_poses.don_seated (0.2a's pose), MOM is 8.2'/8.2'' with the filter and the coffee left out.
  python3 dh_two_loops.py OUT_DIR   ->  stills, 540x960"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE); sys.path.insert(0, HERE)
import dh_film_v11 as fv
fv.setup()
import dh_master_v8 as M
import dh_anim1_v8 as A1
import dh_anim6_v8 as A6
import dh_anim8_v8 as A8
import dh_anim3_v8 as A3
import dh_anim_v8 as E
import dh_anim1 as V1
import dh_anim8 as V8
import dh_layout as dl
import dh_poses as dq
import dh_props as dp
import hands_ps as hp
import dh_scenes as ds
import kit
import acts_ob as ac
from kit import INK

CH = V1.CH


# ---- loop 1: SIT
def _phone_dark(k, x, floor, s):
    """0.2a's phone on the throne's arm (dh_poses.don_seated), quiet: the same slab, its screen off, no ring marks."""
    c = k.c; ax, ay = x + 94 * s, floor - 180 * s; q = s / 0.6
    c.save(); c.translate(ax, ay - 3 * s); c.rotate(-0.12)
    kit.rect(k, -9 * q, -4 * q, 18 * q, 7 * q, (0.06, 0.06, 0.08), 3290, shadow=False, lw=1.6)
    c.set_source_rgb(0.20, 0.22, 0.28); c.rectangle(-7 * q, -4 * q, 14 * q, 2.2 * q); c.fill(); c.restore()


def r_sit(sc, k, o, t, tt, n):
    i = int(t * E.DPS + 1e-6)
    dy = (-14, 6, -2, 0)[min(3, i)]
    with V1.About(k.c, CH[0], dl.FLOOR, 1.0, V1.breath(t) if i > 3 else 1.0, dy):
        dq.don_seated(k, CH[0], dl.FLOOR, CH[2], look=(0, 0), phone="ring" if i >= RING else None)
        if i < RING:
            _phone_dark(k, CH[0], dl.FLOOR, CH[2])
    ac.shredder(k, CH[0] + 190 * CH[2], dl.FLOOR, 0.62, fill=0.4)


RING = 9                                                    # from this drawing the phone on the arm lights and buzzes (0.2a's marks), his eyes still shut
SIT_SHIFT = (46, -34, 0.86)


def sit(i, hi=1):
    M._setup(1); sc = A1.sc; keep = sc.DRAW["0.2a"]; T = sc.T0["0.2a"]
    sc._cam0.pop("0.2a", None); sc.SHIFT["0.2a"] = SIT_SHIFT     # a step back and right: his shoes on the shredder whole
    sc.DRAW["0.2a"] = lambda s_, k, o, t, tt, n: r_sit(s_, k, o, i / float(E.DPS), tt, n)
    try:
        return A1.frame8(T, i, hi)[0]
    finally:
        sc.DRAW["0.2a"] = keep; sc.SHIFT.pop("0.2a"); sc._cam0.pop("0.2a", None)


# ---- loop 2: TAG and PUSH
TAG_CAM = (V8.TAG_BOX[0] + V8.TAG_BOX[2] / 2, V8.TAG_BOX[1] + V8.TAG_BOX[3] / 2 + 6, 6.2)


def _pov(cam, draw, hi=1):
    M._setup(8); sc = A8.sc; k0, c0 = sc.DRAW["10.6d"], sc.CAM8["10.6d"]
    sc.DRAW["10.6d"], sc.CAM8["10.6d"] = draw, cam
    try:
        return A8.frame8(sc.T0["10.6d"], 0, hi)[0]
    finally:
        sc.DRAW["10.6d"], sc.CAM8["10.6d"] = k0, c0


def _throne(s, k, o, t, tt, n):
    dp.ceo_chair(k, ds.THR5, CH[1], CH[2])


def tag(hi=1):
    """Frame 0 and the last frame: the same call, so the seam is exact."""
    return _pov(TAG_CAM, _throne, hi)


def push(u, hi=1):
    """u 0..1 from the robot's camera (FOUND locked, Don at its right) into the tag; he slides aside, out of the
    tag's frame, by u 0.4 (his hand would vanish at the seam); its overlay goes at u 0.6; u 1 is TAG."""
    if u >= 1:
        return tag(hi)
    e = u * u * (3 - 2 * u); a, b = A8.sc.CAM8["10.6d"], TAG_CAM
    z = a[2] * (b[2] / a[2]) ** e
    w = (1 / a[2] - 1 / z) / (1 / a[2] - 1 / b[2])            # the tag moves straight to the middle while the zoom grows
    cam = (a[0] + (b[0] - a[0]) * w, a[1] + (b[1] - a[1]) * w, z)

    def draw(s, k, o, t, tt, n):
        dx = 46 + 92 * min(1.0, u / 0.4)                     # gone by u 0.4: his arm is not left cut at the frame's edge
        ds.s8_pov(dx, brackets=False, face="panic", sweat=2, lock=False)(k, o)
        if 0 < u < 0.4:                                    # the slide, in the film's own motion lines
            x = ds.DON6[0] + dx - 46
            ds._lines(k, [(x - 6, ds.F - 6, x - 24, ds.F - 6), (x - 6, ds.F + 6, x - 28, ds.F + 6), (x - 34, ds.F - 118, x - 50, ds.F - 118), (x - 34, ds.F - 104, x - 54, ds.F - 104)])
        if u < 0.6:
            V8.found(k, 1.0); V8.hr_cam(k, 0)
    return _pov(cam, draw, hi)


# ---- loop 2: MOM: "Mom! I'm the CEO!" without the filter (it never fell in this loop)
MOM_WIPE = (116, -50)                                       # 8.2'': her wrist up and left of the film's (126, -30), clear of his brow: room for the thumb (Gemini)


def _wipe_pose():
    """Her "thumb" pose is kept by name in Mom's pose dict on first use: set it here, whatever was drawn before."""
    ds.sb.mfs._body.__globals__["POSES"]["thumb"] = ds._mb.wipe_at(MOM_WIPE[0], ds._mb.HY + MOM_WIPE[1])


# her raised hand and its forearm, cut from Gemini's paint of the work frame (../daddys-home/gemini/mom_thumb_*.png). The rig
# draws its arm only below JOIN and no hand on it: one hand on the wrist. Placed once in room units, so it rides with the shot.
CUT = {"at": (471, 351), "join": 905}                        # px in the 1400 work frame (a crop at 240, 560 of the shot at hi 4)
_PNG = [None]
# her other hand, hanging: Gemini's (canon pic_hands/mom_gemini, rest_L), at the end of the rig's sleeve. at: its top-left in the same work px;
# scale: her face in the shot / in the paint; the rig's arm is drawn down to "cuff" only
REST = {"at": (-60, 1172), "scale": 1 / 1.2, "cuff": 1206}
_REST = [None]
_s6_thumb = ds.s6_thumb


WORK_M = [(8.0, -2508.0, -4054.4)]                         # (scale, x0, y0) of the room in the work frame's shot at hi 4, measured once by _measure (measuring in a run left her mouth measured without a hand: the bubble of 8.3 jumped)

MEASURING = [False]
HOLD = [False]                                              # loop 1: her other hand holds the wet filter, as in 8.2' (the canon hand, over it)
RUB = [0.0]                                                 # degrees, set per drawing (dh_two_loops_film.RUBS)


def _work_to_room(k):
    """The work frame's px -> room units, by the camera that shot really had (clear_signs moves CAM8's a little)."""
    z, x0, y0 = WORK_M[0]
    return (lambda x, y: ((x + 240 - x0) / z, (y + 560 - y0) / z)), 1 / z


def s6_thumb(k, o):
    import cairo
    c = k.c; room = c.get_matrix()
    if MEASURING[0]:
        if c.get_target().get_width() == 2160:              # the real pass, not the layout's or the speech check's scratch one
            WORK_M[0] = (room.xx, room.x0, room.y0)
        return
    f, px = _work_to_room(k)
    if _PNG[0] is None:
        _PNG[0] = cairo.ImageSurface.create_from_png("../daddys-home/gemini/mom_thumb_cut.png")
    g = ds.sb.mfs._body.__globals__; hand0, arm0, mom0 = g["_hand"], kit.arm, ds.sb.mfs.mom
    lines0 = ds._lines

    def hand(k_, *a, **kw):                                 # the rig's old ball: a second hand over the canon hand kit.arm has drawn (left),
        return None                                         # and over Gemini's (right). One hand per wrist

    def lines(k_, pts):                                     # her wipe marks: the first one crossed the price's last 9 (Tomas, 22 Dec)
        return lines0(k_, pts[1:])

    def arm(k_, x, *a, **kw):
        if x < 0 and HOLD[0]:
            u, v = g["POSES"]["lick"][:2]; z = list(a); z[1], z[2] = u, v
            q = arm0(k_, x, *z, **kw); held[:] = [k_.c.user_to_device(*q)]
            return q
        cc = k_.c; cur = cc.get_matrix(); cc.save(); cc.set_matrix(room)
        if x < 0:                                           # the hanging arm: its sleeve, to the cuff
            cc.rectangle(-4000, f(0, REST["cuff"])[1] - 4000, 9000, 4000)
        else:
            cc.rectangle(-4000, f(0, CUT["join"])[1], 9000, 4000)
        cc.set_matrix(cur); cc.clip()
        try:
            return arm0(k_, x, *a, **kw)
        finally:
            cc.restore()

    held = []

    def mom_(*a, **kw):
        g["_hand"], kit.arm = hand, arm
        try:
            r = mom0(*a, **kw)
        finally:
            g["_hand"], kit.arm = hand0, arm0
        x, y = f(*CUT["at"])
        c.save(); c.translate(x, y); c.scale(px, px)
        if RUB[0]:                                          # the rub: the forearm turns a little at the sleeve's join
            c.translate(66, 540); c.rotate(math.radians(RUB[0])); c.translate(-66, -540)
        c.set_source_surface(_PNG[0], 0, 0); c.get_source().set_filter(cairo.FILTER_BEST); c.paint(); c.restore()
        if held:
            return r
        if _REST[0] is None:
            _REST[0] = cairo.ImageSurface.create_from_png("../daddys-home/gemini/mom_rest_cut.png")
        x, y = f(*REST["at"]); q = px * REST["scale"]
        c.save(); c.translate(x, y); c.scale(q, q); c.set_source_surface(_REST[0], 0, 0); c.get_source().set_filter(cairo.FILTER_BEST); c.paint(); c.restore()
        return r
    _wipe_pose(); ds.sb.mfs.mom = mom_; ds._lines = lines
    try:
        _s6_thumb(k, o)
        if held:
            hp.redraw_at(k, *c.device_to_user(*held[0]))
    finally:
        ds.sb.mfs.mom = mom0; ds._lines = lines0


ds.s6_thumb = s6_thumb


def mom(sid, i, hi=1, filt=False):
    M._setup(6); _wipe_pose(); sc = A6.sc; keep = dp.wet_filter, dp.coffee_run
    if WORK_M[0] is None:                                   # once: the camera of the work frame (8.2'', drawing 4, hi 4)
        MEASURING[0] = True; n4 = int(round(sc.T0["8.2''"] * E.DPS)) + 4; nb = A3.NOBUB[0]; A3.NOBUB[0] = True
        try:
            A6.frame8(n4 / float(E.DPS), n4, 4)
        finally:
            A3.NOBUB[0] = nb; MEASURING[0] = False; M._setup(6)
    if not filt:
        dp.wet_filter = dp.coffee_run = lambda *a, **kw: None
    try:
        n = int(round(sc.T0[sid] * E.DPS)) + i
        return A6.frame8(n / float(E.DPS), n, hi)[0]
    finally:
        dp.wet_filter, dp.coffee_run = keep


if __name__ == "__main__":
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for name, fn in (("L1_sit_0", lambda: sit(0)), ("L1_sit_1", lambda: sit(6)), ("L1_sit_2", lambda: sit(9)), ("L2_push_25", lambda: push(0.25)), ("L2_tag", tag), ("L2_push_00", lambda: push(0.0)),
                     ("L2_push_50", lambda: push(0.5)), ("L2_push_75", lambda: push(0.75)), ("L2_push_97", lambda: push(0.97)), ("L2_push_100", lambda: push(1.0)),
                     ("L1_mom_b", lambda: mom("8.2''", 4, filt=True)), ("L2_mom_b2", lambda: mom("8.2''", 5)), ("L2_mom_a", lambda: mom("8.2'", 4)), ("L2_mom_b", lambda: mom("8.2''", 4))):
        fn().write_to_png("%s/%s.png" % (out, name))
        bad = [c_ for c_ in A3.CHECKS if c_[2]]
        print(name, "bubbles %d, faults %s" % (len(A3.CHECKS), [c_[1:] for c_ in bad]))
