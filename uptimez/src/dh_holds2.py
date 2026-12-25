"""DADDY'S HOME loop 2: Sofía's folder and CV, one way of holding for every shot (canon: one prop, one hold, the whole film): the thing
is drawn first, her painted fingers over its front at its edge (dh_gem_hands2.grip), her arms brought there by two bones.
And the same for the bodyguard's hand on the CV. OVER: sid -> draw(k, box, t, tt, n), called in the film's own coordinates by dh_loop2."""
import math

import cairo

import dh_anim2_v4 as A24
import dh_anim6_v8 as A6
import dh_anim8_v8 as A8
import dh_cast as dc
import dh_gem_hands as GH
import dh_gem_hands2 as G2
import dh_scenes as ds
import kit
import sofia_ob as so
import sofia_v4 as sf
from cand_bc import ik

SH = (40, so.BODY_TOP + 14)
LN, HW = 48, 27.0                                           # her arm's bones; the painted hand's width, body units
REST = (-8, 0, 8, 0)


def elbow_down(sx, sy, tx, ty):
    """upper arm and forearm angles, the elbow the lower of the two (her sheets' poses): the forearm is seen going to the thing she holds"""
    D = min(math.hypot(tx - sx, ty - sy), 2 * LN - 0.5); g = math.degrees(math.atan2(tx - sx, ty - sy)); al = math.degrees(math.acos(D / (2 * LN)))
    return max(((g + q * al, -2 * q * al) for q in (1, -1)), key=lambda a: math.cos(math.radians(a[0])))


def sofia(k, rig, x, feet, face, look, prop, left=None, right=None, lift=0.0):
    """prop(c) draws the thing in her body units; left/right = (wrist x, y, the fingers' way) for her screen-left / -right hand, None = at rest"""
    a = list(REST)
    for i, q in ((0, left), (1, right)):
        if q:
            sg = -1 if i == 0 else 1; a[2 * i:2 * i + 2] = elbow_down(sg * SH[0], SH[1], q[0], q[1])
    so.POSES["l2"] = sf.POSES["l2"] = tuple(a); arm0 = sf._arm; done = []
    s_ = ds.SS

    def arm(k_, sx, sy, a1, a2, seed, ln=48, w=17):
        held = left if sx < 0 else right
        if not held:
            return arm0(k_, sx, sy, a1, a2, seed, ln=ln, w=w)
        keep = sf.NO_BALL[0]; sf.NO_BALL[0] = True
        try:
            p = sf_arm(k_, sx, sy, a1, a2, seed, ln=ln, w=w)
        finally:
            sf.NO_BALL[0] = keep
        done.append((p, held)); return p
    sf_arm = arm0; sf._arm = arm
    try:
        q = rig(k, x, feet, s_, "l2", face, look=look, tablet_kind="none")
    finally:
        sf._arm = arm0
    c = k.c; c.save(); c.translate(x, feet); c.scale(s_, s_); prop(k)
    for (hx, hy), h in done:
        G2.grip(k, hx, hy, HW, h[2])
    c.restore(); return q


def folder(k, x, y, ang):
    c = k.c; c.save(); c.translate(x, y); c.rotate(ang); s = 1 / ds.SS * 0.94; c.scale(s, s)
    kit.rect(k, -36, -26, 72, 52, (0.86, 0.72, 0.36), 3301, lw=2); kit.text(k, "EXPENSES", 0, -8, 11.5, kit.INK); c.restore()


BT = so.BODY_TOP


def r_folder(k, box, t, tt, n):
    """2.1: the folder up to her chest in both hands"""
    dy = A24.seq(t, [46, 16, -5, 0]) / ds.SS; y = BT + 62 + dy; w = 36 * 0.94 / ds.SS
    sofia(k, ds.scs.sofia, A24.SOF[0], A24.SOF[1], "deadpan", (-1, 0), lambda k_: folder(k_, 0, y, -0.03), left=(-w - 13, y + 24, (1.0, 0.0)), right=(w + 13, y + 22, (-1.0, 0.0)))


def cv_out(k, x, feet, face, look, ang, side=-1, reach=(66, 44), over=None):
    """her CV out at her side: its near edge in her fingers"""
    hx, hy = side * reach[0], BT + reach[1]; s = 1.32

    def prop(k_):
        c = k_.c; c.save(); c.translate(hx + side * 4, hy); c.rotate(ang); ds.sdh.cv(k_, side * (26 * s - 2), -10, s, 0.0); c.restore()
        if over:
            over(k_)
    return sofia(k, ds.sdh.sofia, x, feet, face, look, prop, **{"left" if side < 0 else "right": (hx, hy, (side * math.cos(ang), side * math.sin(ang)))})


def r_in(k, box, t, tt, n):
    """8.4a: she walks back in, changed, the CV out"""
    S = A6.V7; dx = S.seq(t, [44, 22, 6, 0]); bob = S.seq(t, [0, -5, 0, 0])
    with S.A.About(k.c, S.SOF6[0], S.SOF6[1], 1.0, 1.0, bob):
        cv_out(k, S.SOF6[0] + dx, S.SOF6[1], "interested", (-1, 0.15), -0.08)


def r_left(k, box, t, tt, n):
    S = A6.V7; i = S.idx(t); j = max(0, i - 3)
    cv_out(k, S.SOF6[0], S.SOF6[1], "interested" if i < 3 else "tight", (-1, 0.15) if i < 3 else (-1, 0), -0.06 * min(3, j) - 0.08, reach=(66, 44 + 6 * min(3, j)))


def r_cv(k, box, t, tt, n):
    """9.6: the CV held out to the second bodyguard"""
    dx = A8.V8.seq(t, [10, 3, 0]); dc.guard(k, ds.GU7[0], ds.GU7[1], ds.GS, flip=True)
    cv_out(k, ds.SOF6[0] + dx, ds.SOF6[1], "interested", (1, -0.2), 0.05, side=1, reach=(62, 40))


def r_cv2(k, box, t, tt, n):
    """9.6': his hand on its top corner, it leaves hers, and it is in his breast pocket"""
    if t >= 0.25:
        co = dc.co; pose = ik(-co.SH[0], co.BT + 26, -26, co.BT + 62, co.LN1, co.LN2, -1) + (5, -2); G = GH.WHO[0]
        e0 = kit.ellipse
        g = dc.guard(k, ds.GU7[0], ds.GU7[1], ds.GS, pose=pose); hx, hy = g["hands"][0]; c = k.c; px, py = hx + 20 * ds.GS, hy - 34 * ds.GS
        ds.sdh.cv(k, px, py, 0.6, 0.04); kit.cut(k, [(px - 20, py + 6), (px + 22, py + 6), (px + 20, py + 32), (px - 18, py + 32)], dc.SUIT, shadow=False, lw=2)
        c.set_source_rgb(0.85, 0.85, 0.88); c.set_line_width(1.8); c.move_to(px - 19, py + 7); c.line_to(px + 21, py + 7); c.stroke()
        kit.HAND[0] and guard_hand(k, hx, hy, pose); ds.sdh.sofia(k, ds.SOF6[0], ds.SOF6[1], ds.SS, "stand", "tight", look=(1, 0)); return
    u = A8.V8.seq(t, [0.0, 0.5, 1.0]); s_ = ds.SS; x = ds.SOF6[0]; gx, gy = x + (62 + 4 + 1.32 * 40) * s_ + 16 * u, ds.SOF6[1] + (BT + 40 - 46 - 30 * u) * s_
    G2.SKIP[0] = -1
    try:
        g = A8._guard_to(k, gx + 16, gy - 10)
    finally:
        G2.SKIP[0] = None
    if u < 1:
        cv_out(k, x, ds.SOF6[1], "interested", (1, -0.2), 0.05 - 0.12 * u, side=1, reach=(62 + 6 * u, 40 - 10 * u))
    else:
        ds.sdh.sofia(k, x, ds.SOF6[1], ds.SS, "stand", "tight", look=(1, 0)); ds.sdh.cv(k, gx - 4, gy + 34, 1.32 * s_, 0.0)
    hx, hy = min(g["hands"], key=lambda h: h[0]); GH.lay(k, "guard", "chest", hx, hy, 32 * ds.GS, (-0.66, 0.75), 1)


def guard_hand(k, hx, hy, pose):
    a = math.radians(pose[0] + pose[1]); GH.lay(k, "guard", "chest", hx, hy, 32 * ds.GS * 1.0, (math.sin(a), math.cos(a)), -1)


OVER = {"2.1": r_folder, "8.4a": r_in, "8.4c": r_left, "9.6": r_cv, "9.6'": r_cv2}


def ball(k, hx, hy, w, d, arm):
    """her hand at rest, painted, where the rig has a ball with a red dot"""
    GH.lay(k, "sofia", "rest", hx, hy, w, d, arm)


def install():
    arm0 = sf._arm

    def arm(k, sx, sy, a1, a2, seed, ln=48, w=17):
        if sf.NO_BALL[0]:
            return arm0(k, sx, sy, a1, a2, seed, ln=ln, w=w)
        sf.NO_BALL[0] = True
        try:
            hx, hy = arm0(k, sx, sy, a1, a2, seed, ln=ln, w=w)
        finally:
            sf.NO_BALL[0] = False
        q = math.radians(a1 + a2); ball(k, hx, hy, w * 1.15, (math.sin(q), math.cos(q)), -1 if sx < 0 else 1); return hx, hy
    e0 = so.ellipse

    def ell(k, x, y, rx, ry, col, seed=0, *a, **kw):
        """1.1, 1.3, 4.1': the ball and the red dot on her clipboard's edge: her painted fingers over it"""
        if seed == 88 and rx == 9:
            return G2.grip(k, x - 1, y - 2, HW * 0.86, (1.0, 0.12))
        return None if seed == 89 and rx == 3.2 else e0(k, x, y, rx, ry, col, seed, *a, **kw)
    so.ellipse = ell
    sf._arm = arm; dq = ds.dq
    import dh_anim2 as A2
    A2.grin = lambda *a, **kw: None                          # 2.5': the teeth are in his painted face

    import dh_anim6_v8 as A6_
    ik0 = A6_.mo.ik

    class Mo:                                               # 8.3: her painted hand is longer than the coded one: the wrist a little lower, his mouth stays free
        def __getattr__(self, n):
            return getattr(MO, n)

        def ik(self, sg, x, y, *a, **kw):
            return ds._mb._ik_low(sg, x + 2, y + 14) if GH.SHOT[0] == "8.3" and sg > 0 else ik0(sg, x, y, *a, **kw)
    MO = A6_.mo; A6_.mo = Mo()

    BLOCK = {"10.6b": (-128, -34, 74, 86), "10.6d": (-58, -92, 96, 70)}         # the escalation: whistling, one hand up over the price, both arms wide

    def don_block(k, x, feet, s, face="panic", look=(-1, 0), zipped=True):
        return dq.don_zipped(k, x, feet, s, BLOCK.get(GH.SHOT[0], (-74, -86, 74, 86)), face, look=look)      # his palms are painted
    dq.don_block = don_block

    def s6_place(k, o):
        """8.4b: ds.s6_place with the painted hands: Mom's on Pam's elbow, Sofía's fingers on her CV"""
        mb = ds._mb; dp = ds.dp; dp.ceo_chair(k, ds.THR5, ds.CH[1], ds.CH[2]); dq.don_zipped(k, ds.LINE6[0][0], ds.LINE6[0][1], 0.60, look=(0.6, 0)); M = ds.LINE6[2]
        ds.pb.pam(k, ds.LINE6[1][0], ds.LINE6[1][1], ds.PS, HIPS, "neutral", look=(0, -0.3), glasses="up"); ds._hand_sticker(k, ds.LINE6[1][0], ds.LINE6[1][1], slap=True)
        tx = (ds.LINE6[1][0] + 34 - M[0]) / ds.MS
        ds.sb.mfs.mom(k, M[0], M[1], ds.MS, ds._mom_pose("steer4", mb._ik_low(-1, tx + 36, (ds.F - 92 - M[1]) / ds.MS) + mb.mo.ik(1, 11, mb.WAIST - 2)), "sweet", look=(-0.8, 0), bag=False)
        ex = ds.CAM6B[0] + 270 / ds.CAM6B[2]
        kit.cut(k, [(ex + 4, 674), (ex - 8, 677), (ex - 8, 697), (ex + 4, 700)], (0.96, 0.93, 0.85), shadow=False, lw=2)
        ds.sdh.cv(k, ex - 33, 684, 0.56, 0.06); G2.grip(k, ex - 9, 688, 11, (-1.0, 0.05))
    ds.s6_place = s6_place; pam0 = ds.pb.pam
    import dh_anim3_v8 as A3_
    A3_.throned = seated

    def pam(k, x, feet, s, pose="stand", *a, **kw):
        return pam0(k, x, feet, s, HIPS if GH.SHOT[0] == "11.4" and pose == (-35, 110, 35, -110) else pose, *a, **kw)
    ds.pb.pam = pam


HIPS = (-62, 95, 62, -95)


def seated(k, x, floor, cs, face, look, clip=True):
    """4.1', 4.2: in the throne with the clipboard on her lap: her elbows out, a hand at each of its edges, her painted fingers over its front"""
    import dh_anim3_v8 as A3
    S = A3.V7.SS; sy = floor - 110 * cs + 3; feet = sy + 122 * S; bx, by = x + 2, sy - 2
    at = {-1: (bx - 31, by - 1), 1: (bx + 31, by - 3)}; old = so.POSES["throned"]; a = []
    for sg in (-1, 1):
        dx, dy = (at[sg][0] - x) / S - sg * SH[0], (at[sg][1] - feet) / S - SH[1]
        D = min(math.hypot(dx, dy), 2 * LN - 0.5); g = math.degrees(math.atan2(dx, dy)); al = math.degrees(math.acos(D / (2 * LN))); a += [g + sg * al, -2 * sg * al]
    so.POSES["throned"] = tuple(a); keep, rest = sf.NO_BALL[0], GH.lay; sf.NO_BALL[0] = True
    GH.lay = lambda k_, who, *b, **kw: None if who == "sofia" else rest(k_, who, *b, **kw)          # her resting hands: these two are laid below
    try:
        q = A3.V7.sofia_throned(k, x, floor, cs, face, look, False)
    finally:
        so.POSES["throned"] = old; sf.NO_BALL[0] = keep; GH.lay = rest
    if clip:
        c = k.c; c.save(); c.translate(bx, by); c.scale(1.35, 1.2); ds._clip(k, 0, 0, -0.05); c.restore()
        for sg in (-1, 1):
            G2.grip(k, at[sg][0], at[sg][1], HW * S * 0.88, (-sg * 1.0, 0.12))
    return q


def in_place(f, off):
    def g(k, box, t, tt, n):
        import dh_loop1 as L
        k.c.save(); k.c.translate(*off); L.PEOPLE[0] = True
        try:
            f(k, box, t, tt, n)
        finally:
            L.PEOPLE[0] = False; k.c.restore()
    return g
