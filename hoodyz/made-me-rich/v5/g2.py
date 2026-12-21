"""My AI Made Me Rich v5: G2 contact sheet (13 Dec), people in place on the G1 sets, with the approved props.

Panels (each a full 1080x1920 frame on its G1 set, plus a 270 px copy):
  A  HOME, frame 0: Hoody seated at the desk (G1 mark A) hugs the pig on his side above the desk top; MY AI stands on the desk
     (pick 17 / grill 2A) and pinches the $100 half out of the slot with its claw. Laptop and UNPAID moved right to make room.
  B  STEPS, shot 13: Hoody seated on the church steps with the cup ($100 in it) and the sign; Eva seated beside him with the
     shades and her phone; the cat at the cup.
  C  CAR, shots 6-9: MY AI on the cash stack at the wheel, Eva filming in the far seat (car v3, people between its layers).
Every contact is measured and printed (hand to target in px); a miss over 12 px is marked on the sheet.

Run:  python3 g2.py   -> g2/mmr5_g2_A.png, _B.png, _C.png, mmr5_g2_sheet.png
"""
import os, sys, math, cairo
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
import cast as C
from cast import CV, AI, HS, ES, AS, CS
import scene as SC
import props as P
import bling as BL
import car3 as C3
sys.path.insert(0, os.path.join(HERE, '..', '..')); import faces_lib       # the series faces (G4 V2: Hoody's arc)
from silh_test import _lowbend as _lowbend_old
CV.ELBOW_OUT[0] = True; CV.PHONE_REST.add('steps_shades')                                                                     # this film: Eva's elbows away from her body (kit flag, Tomas pick A 13 Dec)


def _lowbend(sh, tg, UP, FO, q=None):
    """Hands round (13 Dec): the elbow AWAY from the body (q: +1 the screen-right arm); the old rule picked the lower
    elbow, which bent hanging arms into the belly. q None (not known) falls back to the old rule."""
    return _lowbend_old(sh, tg, UP, FO) if q is None else CV.elbow_out(sh, tg, UP, FO, q)
from frame0 import INK, hx, ell, fs, rr, W, H

def _surf(fn):
    S_ = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); fn(cairo.Context(S_)); return S_

OUT = os.path.join(HERE, 'g2'); os.makedirs(OUT, exist_ok=True)
REPORT = {}
EXPR_A = 'shock'                                   # frame 0 (Tomas 13 Dec, 1A): shock, the pig still tight in his arms
PIG_K = 1.19                                       # the approved pig on the hug (R3: PIG_K .95 of 1.25)
UP_H, FO_H = 112 * HS, 104 * HS


def arm_pixels(x, gy, s, expr, free):
    """Hoody with both arms 'free', and the mask of the far (screen-left) arm's own pixels (a diff of renders)."""
    CV.FREE.clear(); CV.FREE.update(free)
    Lf = _surf(lambda c_: CV.hoody2(c_, x, gy, s, expr, 'light', arms=('free', 'free')))
    La = _surf(lambda c_: CV.hoody2(c_, x, gy, s, expr, 'light', arms=('rest', 'rest')))
    Lb = _surf(lambda c_: CV.hoody2(c_, x, gy, s, expr, 'light', arms=('fist', 'fist')))
    Lc = _surf(lambda c_: CV.hoody2(c_, x, gy, s, expr, 'light', arms=('free', 'rest')))
    Ld = _surf(lambda c_: CV.hoody2(c_, x, gy, s, expr, 'light', arms=('free', 'fist')))
    A = [np.ndarray((H, S_.get_stride() // 4, 4), np.uint8, S_.get_data())[:, :W] for S_ in (Lf, La, Lb, Lc, Ld)]
    near = np.any(A[0] != A[3], axis=2) & np.any(A[0] != A[4], axis=2)
    far = np.any(A[0] != A[1], axis=2) & np.any(A[0] != A[2], axis=2) & (A[0][:, :, 3] > 0) & ~near
    st = cairo.ImageSurface.format_stride_for_width(cairo.FORMAT_A8, W)
    def mask(m):
        M = np.zeros((H, st), np.uint8); M[:, :W] = m * 255; return M, cairo.ImageSurface.create_for_data(M, cairo.FORMAT_A8, W, H, st)
    CV.FREE.clear()
    return Lf, mask(far), mask(near)


# =========================================================================== A: HOME, frame 0
CLAW0 = [None]
ROBOT_A = [None]
ROBOT_FACE = [None]
F0_PIG_DX = [40]
LAPTOP_X = [175]                                                                      # stage 6 polish: right of MY AI (at 600 its white back merged with the robot's legs)


EARS = lambda px, py: [(px + ex * PIG_K, py - 86 * PIG_K) for ex in (40, 70)]           # the pig's ear centres (props.piggy_bank)


def _forearm_hits(rx, rgy, pose, ears, r=30):
    (sx, sy), (ex, ey), (hx_, hy), _ = AI.arm_points(-1, pose)
    a = (rx + ex * AS, rgy - 280 * AS + ey * AS); b = (rx + hx_ * AS, rgy - 280 * AS + hy * AS)
    for (cx_, cy_) in ears:
        vx, vy = b[0] - a[0], b[1] - a[1]; t = max(0, min(1, ((cx_ - a[0]) * vx + (cy_ - a[1]) * vy) / ((vx * vx + vy * vy) or 1)))
        if math.hypot(a[0] + vx * t - cx_, a[1] + vy * t - cy_) < r * PIG_K + AI.ARM_W * AS / 2: return True
    return False


def robot_arm_again(c, rx, rgy, pose, q=-1, rot=0.0):
    """Stage 6: MY AI's reaching arm drawn a second time, clipped to that arm alone (shoulder -> elbow -> hand), over whatever
    stands between (Hoody's sleeve): the robot behind the pig, its arm in front of him (the canon's one limb, two passes)."""
    (sx, sy), (ex, ey), (hx_, hy), _ = AI.arm_points(q, pose)
    to = lambda px_, py_: (rx + px_ * AS, rgy - 280 * AS + py_ * AS)
    pts = [to(ex, ey), to(hx_, hy)]; r = (AI.ARM_W / 2 + 7) * AS                           # elbow to hand only
    c.save(); c.new_path()
    for a, b in zip(pts, pts[1:]):
        dx, dy = b[0] - a[0], b[1] - a[1]; n = math.hypot(dx, dy) or 1; nx, ny = -dy / n * r, dx / n * r
        c.move_to(a[0] + nx, a[1] + ny); c.line_to(b[0] + nx, b[1] + ny); c.line_to(b[0] - nx, b[1] - ny); c.line_to(a[0] - nx, a[1] - ny); c.close_path()
    for p_ in pts[1:]: c.new_sub_path(); c.arc(p_[0], p_[1], r, 0, 2 * math.pi)
    c.set_fill_rule(cairo.FILL_RULE_WINDING); c.clip()
    AI.myai(c, rx, rgy, AS, eye='happy', arms=(pose, ROBOT_REST), look=(-14, 4)); c.restore()


def hug_arm(c, sh, tgt, s, q):
    """Frame 0's hug: one of Hoody's arms drawn whole — the sleeve (its light edge kept off the elbow and cuff), the cuff,
    then the palm over the cuff toward the pig (the rig's order buried the palm under the round cuff: "black blobs")."""
    UP, FO, HW = 112 * s, 104 * s, 60 * s; ws = [52 * s, 45 * s, 35 * s]
    bd = _lowbend(sh, tgt, UP, FO, q); el, wr = CV.F.ik2(sh, tgt, UP, FO, bd)
    n = math.hypot(wr[0] - el[0], wr[1] - el[1]) or 1; d = ((wr[0] - el[0]) / n, (wr[1] - el[1]) / n)
    CV.arm2(c, sh, tgt, UP, FO, bd, ws, CV.NAVY)
    for (a, b), w in (((sh, el), ws[0]), ((el, wr), ws[1])):                              # the light edge on the inner side, 20 % short of each end
        dx, dy = b[0] - a[0], b[1] - a[1]; m = math.hypot(dx, dy) or 1; ox, oy = -dy / m * w * .28 * -bd, dx / m * w * .28 * -bd
        c.move_to(a[0] + dx * .2 + ox, a[1] + dy * .2 + oy); c.line_to(a[0] + dx * .8 + ox, a[1] + dy * .8 + oy); c.set_source_rgb(*hx('33457a')); c.set_line_width(4); c.stroke()
    cf = (wr[0] - d[0] * 18 * s, wr[1] - d[1] * 18 * s)
    CV.taper(c, [cf, (wr[0] - d[0] * 6 * s, wr[1] - d[1] * 6 * s)], [ws[2] + 8 * s, ws[2] + 6 * s], hx('15203a'))
    dh = (.80, .60)                                                                     # the palm lies along the pig's side toward its snout (not on along the forearm: that turned it, and its thumb, down)
    if HUG_HAND[0] is not None:                                                         # v6 (opt-in): the Gemini hand (H1) is laid over the frame later; here only the wrist is recorded
        HUG_HAND[0]['wr'] = (wr[0] + d[0] * 4 * s, wr[1] + d[1] * 4 * s); return
    CV.mitt(c, 'palm', (wr[0] + d[0] * 4 * s, wr[1] + d[1] * 4 * s), dh, HW, CV.SKIN_H, -1 if dh[0] >= 0 else 1)   # the thumb on its upper side, always


MO_HP0 = [None]
V2_JOINTS = [None]
V2_USED = [None]
STEPS_BEG = [None]                                                                         # v6 shot 5 (opt-in): see hoody_steps
CUP_ON_PALM = [False]                                                                      # v6 shot 5 (set by hoody_steps): hoody_arm stands the cup on the open palm
STEPS_DEV = [False]                                                                        # v6 H6 (opt-in): record the wrist in device px (a panel drawn under a translate)
STEPS_HANDS = [None]                                                                       # v6 H4 (opt-in): a list; hoody_arm appends (wrist, dir) and draws no hand
HUG_HAND = [None]                                                                          # v6 H1 (opt-in): a dict; hug_arm records its wrist in it and draws no palm
BILL_SINK = [0]                                                                            # v6 2b (opt-in): px the bill sits deeper in the slot than the pincer (0 = as before)
ROBOT_EYE = [None]                                                                        # v6 2b (opt-in): (eye, look) for MY AI in panel_A; None = 'happy', (-14, 4) as before
ROBOT_V2 = ['auto']                                                                       # stage 6 arm v2 (opt-in while Tomas looks): dict(lift, rx, rot, pose); None draws the approved frame 0


def _rw(rx, rgy, rot, lx, ly):
    X, Y = lx * AS, -280 * AS + ly * AS
    return (rx + math.cos(rot) * X - math.sin(rot) * Y, rgy + math.sin(rot) * X + math.cos(rot) * Y)


def robot_arm_v2(c, rx, rgy, pose, rot=0.0, q=-1, s=None):
    """The reaching arm drawn again WHOLE (shoulder -> elbow -> hand) over the pig and his sleeve: the shoulder must show.
    s: the robot's scale (default the home shots' AS; shot 8 passes its own)."""
    sc_ = s or AS
    (sx, sy), (ex, ey), (hx_, hy), _ = AI.arm_points(q, pose)
    W_ = lambda lx, ly: (rx + math.cos(rot) * lx * sc_ - math.sin(rot) * (-280 * sc_ + ly * sc_), rgy + math.sin(rot) * lx * sc_ + math.cos(rot) * (-280 * sc_ + ly * sc_))
    pts = [W_(sx, sy), W_(ex, ey), W_(hx_, hy)]; r = (AI.ARM_W / 2 + 7) * sc_
    c.save(); c.new_path()
    for a, b in zip(pts, pts[1:]):
        dx, dy = b[0] - a[0], b[1] - a[1]; n = math.hypot(dx, dy) or 1; nx, ny = -dy / n * r, dx / n * r
        c.move_to(a[0] + nx, a[1] + ny); c.line_to(b[0] + nx, b[1] + ny); c.line_to(b[0] - nx, b[1] - ny); c.line_to(a[0] - nx, a[1] - ny); c.close_path()
    for p_ in pts: c.new_sub_path(); c.arc(p_[0], p_[1], r, 0, 2 * math.pi)
    c.restore()                                                                          # (no clip: the clip's edges left grey hairlines inside the arm)
    c.save(); c.translate(rx, rgy); c.rotate(rot); c.translate(0, -280 * sc_); c.scale(sc_, sc_); c.set_line_cap(cairo.LINE_CAP_ROUND)
    s_, e_, h_, t2 = AI.arm_points(q, pose)
    AI.limb(c, [s_, e_, h_], AI.ARM_W, AI.WHITE); AI.hand(c, *h_, t2, q)                # the rig's arm with ONE outline (its own extra ink halo, ARM_W + 16, read as a black blob off the body); its hand
    c.restore()
    return pts


def _in_tri(p, a, b, c_):
    def sd(p1, p2, p3): return (p1[0] - p3[0]) * (p2[1] - p3[1]) - (p2[0] - p3[0]) * (p1[1] - p3[1])
    d1, d2, d3 = sd(p, a, b), sd(p, b, c_), sd(p, c_, a)
    return not ((d1 < 0 or d2 < 0 or d3 < 0) and (d1 > 0 or d2 > 0 or d3 > 0))


V2_CACHE = {}
V2_ANG = [None]                                                                         # frame 0's pincer angle (the seam: shot 14's end takes the bill at the same angle)
PREV_POSE = [None]
UP_MO = dict(grip=(0, 0), out=True, mix=1.0, beta=None)
_KL = lambda kb: (-(110 * kb - 8), -16.0)                                               # the pincer's contact in the bill's own frame (x along it, from its centre)


def _bill_ctr(K, beta, kb):
    kx, ky = _KL(kb); cb, sb = math.cos(beta), math.sin(beta)
    return (K[0] - (kx * cb - ky * sb), K[1] - (kx * sb + ky * cb))


BILL_HANG = -math.pi / 2 - math.atan2(_KL(P.SEAM_BILL_K)[1], _KL(P.SEAM_BILL_K)[0])     # held by a corner, its centre right under the pincer


def _pose_near(rx, rgy, tg, prev, span=30):
    """The arm pose reaching tg nearest the previous frame's (one elbow branch: no flip), a real elbow (60-150 deg)."""
    import s6_robot_solve as R
    best = None
    for st in (1.0, .25):
        c1, c2 = (prev if best is None else best[2]); rng = span if st == 1.0 else 2
        n = int(rng / st)
        for i in range(-n, n + 1):
            for j in range(-n, n + 1):
                a1, a2 = c1 + i * st, c2 + j * st
                if abs(a2) < 30: continue
                sh, el, hd = R.joints(rx, rgy, 0.0, (a1, a2))
                if not 60 <= R.inner(sh, el, hd) <= 150: continue
                err = math.hypot(hd[0] - tg[0], hd[1] - tg[1])
                sc = err * 4 + abs(a1 - prev[0]) * .15 + abs(a2 - prev[1]) * .15
                if best is None or sc < best[0]: best = (sc, err, (a1, a2))
    return best[1], best[2]


def solve_v2(px, py, slot, kb, D):
    """Stage 6 C: MY AI beside the pig on the (wider) desk; its pincer takes the bill's top right corner from the side
    (pointing left). The place, lean (0) and arm: the shoulder clear of the pig, a real elbow (80-140 deg) below the
    shoulder->hand line, the hand and elbow well off its face (s6_robot_solve's rules)."""
    import s6_robot_solve as R
    contact = (slot[0] + 16, slot[1] - 110 * kb + 8)                                     # just inside the corner: the fingertips' point
    M = R.pig_mask(px, py); arm_r = (AI.ARM_W / 2 + 6) * AS; rgy = D['top'] + 4; best = None
    for ang_d in range(180, 119, -10):                                                  # from the side (180) to from above-right (120): the hand rises over the ears
        ang = math.radians(ang_d); tgt = (contact[0] - math.cos(ang) * P.PINCER_L * AS, contact[1] - math.sin(ang) * P.PINCER_L * AS)
        for rx in range(int(contact[0]) + 110, int(D['x1']) - 48, 3):
            for a1 in range(20, 166, 2):
                for a2 in range(-140, 141, 2):
                    if abs(a2) < 30: continue
                    sh, el, hd = R.joints(rx, rgy, 0.0, (a1, a2)); dd = math.hypot(hd[0] - tgt[0], hd[1] - tgt[1])
                    if dd > 2.5: continue
                    sc = R.score(M, rx, rgy, 0.0, (a1, a2), sh, el, hd, arm_r, 140)
                    if sc is None: continue
                    if any(_in_tri(e, sh, el, hd) for e in EARS(px, py)): continue         # no ear in the elbow's crook (read as a pink bow); under the arm is fine
                    sc += abs(ang_d - 180) * .05                                         # from the side if it can
                    if best is None or sc + dd < best[0]: best = (sc + dd, rx, (a1, a2), ang, tgt)
    sc, rx, (c1, c2), ang, tgt = best; fine = None                                      # then to a quarter degree on the target
    for a1 in [c1 + i * .25 for i in range(-8, 9)]:
        for a2 in [c2 + i * .25 for i in range(-8, 9)]:
            hd = R.joints(rx, rgy, 0.0, (a1, a2))[2]; dd = math.hypot(hd[0] - tgt[0], hd[1] - tgt[1])
            if fine is None or dd < fine[0]: fine = (dd, (a1, a2))
    REPORT[('C', 'pincer to the corner', 'px')] = round(fine[0], 2)
    V2_ANG[0] = ang
    return dict(lift=0, rx=rx, rot=0.0, pose=fine[1], ang=ang)


def books(c, x, y_top_of_desk, w, h):
    """Two plain books, the robot's step (no titles)."""
    for i, (col, ww, dx) in enumerate(((hx('b5523b'), w, 0), (hx('3f6fb5'), w - 14, 6))):
        yy = y_top_of_desk - (i + 1) * h / 2
        c.rectangle(x - ww / 2 + dx, yy, ww, h / 2 - 1); fs(c, col, 5)
        c.rectangle(x - ww / 2 + dx + 6, yy + 6, ww - 12, 5); c.set_source_rgb(*hx('f3ead8')); c.fill()
MO = {}                                                                                 # stage 6: the in-between's solved grip, bill angle and slot (read by the bill pass)


def _pig(c, px, py, rot=0.0):
    """The pig, tipped by rot (rad): + forward onto its front feet (about the front foot), - back onto its rear feet."""
    if not rot: P.piggy_bank(c, px, py, PIG_K); return
    pv = (px + (69 if rot > 0 else -67) * PIG_K, py + 74 * PIG_K); c.save(); c.translate(*pv); c.rotate(rot); c.translate(-pv[0], -pv[1]); P.piggy_bank(c, px, py, PIG_K); c.restore()


def _pig_pt(px, py, rot, p):
    if not rot: return p
    pv = (px + (69 if rot > 0 else -67) * PIG_K, py + 74 * PIG_K); dx, dy = p[0] - pv[0], p[1] - pv[1]; cs, sn = math.cos(rot), math.sin(rot)
    return (pv[0] + dx * cs - dy * sn, pv[1] + dx * sn + dy * cs)


def panel_A(bill_state='slot', expr=None, mo=None):
    """bill_state: 'slot' = frame 0 (the claw pulls it half out); 'up' = shot 1 F40 on, held up high ('Trust me').
    mo (stage 6, the first second; None draws frame 0 / 1b exactly as before): pull = px the claw has drawn the bill up out of
    the slot; pig = (dx, dy) the pig's jolt; lean = Hoody's sway (px, + toward the pig); mix = 0..1 the claw from the slot
    to the 'up' place (only once the bill is out); ang = the claw's angle."""
    mo = mo or {}; pull = mo.get('pull', 0); pdx, pdy = mo.get('pig', (0, 0)); lean = mo.get('lean', 0); prot = mo.get('rot', 0.0)
    S = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(S)
    D = SC.DESK; seat_y = 1250; x = SC.CHAIR_X; s = HS; gy = seat_y + 300 * s
    neck = gy - 476 * s; px, py = x + 158 * s + F0_PIG_DX[0] + pdx, D['top'] + 26 - 74 * PIG_K + pdy   # the pig's feet on the desk top's middle (stage 6: 40 px right, the claw off his cheek)
    xh = x + lean                                                                       # Hoody's own x (the chair stays)
    shL, shR = (xh - (92 * 1.1 * s - 14 * s), neck + 18 * s), (xh + (92 * 1.1 * s - 14 * s), neck + 18 * s)
    tR = _pig_pt(px, py, prot, (px - 8 * PIG_K, py + 34 * PIG_K)); tL = _pig_pt(px, py, prot, (px - 90 * PIG_K, py - 10 * PIG_K))          # stage 6 polish: far palm on its back-left, near palm on its belly; the near arm no longer crosses the far hand; the slot (px - 16 K) clear
    free = {1: (tR, _lowbend(shR, tR, UP_H, FO_H, 1), None, -1), -1: (tL, _lowbend(shL, tL, UP_H, FO_H, -1), None, -1)}   # the hands come in the film's pass below (palm over the cuff)
    # the set without the laptop and the bills at their G1 places: they move right, clear of the pig and the robot
    SC.home(c)
    P.laptop(c, LAPTOP_X[0], D['top'] + 24, .5, 'open_back')                                    # behind the pig, Hoody and the robot (G1 had it at 505, where the pig now sits)
    ROBOT_A[0] = None
    if True:                                                                            # stage 6: MY AI stands BEHIND the pig, at its right (frame 0 and 1b alike); in front it hid the pig and the bill
        slot = (px - pdx - 16 * PIG_K, py - pdy - 70 * PIG_K); kb = P.SEAM_BILL_K           # the robot's solve uses the pig at rest (its place does not jump with the jolt)
        grip = (slot[0], slot[1] - 110 * kb + 6); hand_t = (grip[0], grip[1] - 66 * AS)
        best = None; rgy = D['top'] + 4                                                 # its feet a little up the desk: further back than the pig
        for rx in range(int(slot[0]) + 150, int(slot[0]) + 290, 4):
            for a1 in range(40, 166, 3):
                for a2 in range(-120, 121, 4):
                    if not robot_pose_ok(-1, (a1, a2)): continue
                    hp = AI.hand_at(rx, rgy, AS, -1, (a1, a2)); d = math.hypot(hp[0] - hand_t[0], hp[1] - hand_t[1])
                    if d < 12 and _forearm_hits(rx, rgy, (a1, a2), EARS(px, py)): continue    # stage 6 polish: not through the pig's ears
                    if best is None or d < best[0]: best = (d, rx, (a1, a2), hp)
        if bill_state == 'up':                                                          # 1b: the same place; the bill held up out to its side ("Trust me.")
            rx_ = best[1]; hand_u = (rx_ - 170 * AS, rgy - 250 * AS); bu = None
            for a1 in range(40, 166, 3):
                for a2 in range(-120, 121, 4):
                    if not robot_pose_ok(-1, (a1, a2)): continue
                    hp = AI.hand_at(rx_, rgy, AS, -1, (a1, a2)); d = math.hypot(hp[0] - hand_u[0], hp[1] - hand_u[1])
                    if bu is None or d < bu[0]: bu = (d, rx_, (a1, a2), hp)
            best = bu
        if mo and bill_state != 'up' and not ROBOT_V2[0]:                                      # stage 6 (A', Tomas 13 Dec): the claw holds the bill's top edge (the grip never slides); the bill runs from the grip to the tipped slot
            hp0 = best[3]; L = 66 * AS; g0 = grip
            sl_ = _pig_pt(px, py, prot, (px - 16 * PIG_K, py - 70 * PIG_K))
            gx, gy_ = mo.get('grip', (0, 0)); g = (g0[0] + gx, g0[1] + gy_)
            if not mo.get('out'): beta = math.atan2(sl_[1] - g[1], sl_[0] - g[0])
            else: beta = mo.get('beta', math.pi / 2)
            dv = (math.cos(beta), math.sin(beta)); h_base = (g[0] - L * dv[0], g[1] - L * dv[1])
            mix = mo.get('mix', 0); up_t = (best[1] - 170 * AS, rgy - 250 * AS)
            tg = (h_base[0] + (up_t[0] - h_base[0]) * mix, h_base[1] + (up_t[1] - h_base[1]) * mix); bp = None
            for a1 in range(40, 166, 3):
                for a2 in range(-120, 121, 4):
                    if not robot_pose_ok(-1, (a1, a2)): continue
                    hp = AI.hand_at(best[1], rgy, AS, -1, (a1, a2)); dd = math.hypot(hp[0] - tg[0], hp[1] - tg[1])
                    if bp is None or dd < bp[0]: bp = (dd, best[1], (a1, a2), hp)
            c1, c2 = bp[2]
            for a1 in [c1 + i * .25 for i in range(-12, 13)]:
                for a2 in [c2 + i * .25 for i in range(-16, 17)]:
                    if not robot_pose_ok(-1, (a1, a2)): continue
                    hp = AI.hand_at(best[1], rgy, AS, -1, (a1, a2)); dd = math.hypot(hp[0] - tg[0], hp[1] - tg[1])
                    if dd < bp[0]: bp = (dd, best[1], (a1, a2), hp)
            REPORT[('S6', 'claw to its target', 'px')] = round(bp[0], 1); MO_HP0[0] = hp0
            MO.clear(); MO.update(beta=beta, slot=sl_, grip=(bp[3][0] + L * dv[0], bp[3][1] + L * dv[1]), gap=math.hypot(sl_[0] - g[0], sl_[1] - g[1]))
            best = bp
        v2 = ROBOT_V2[0]
        if v2 == 'auto':
            key = (round(px - pdx), round(py - pdy))
            if key not in V2_CACHE: V2_CACHE[key] = solve_v2(px - pdx, py - pdy, slot, kb, D)
            v2 = V2_CACHE[key]
        V2_USED[0] = v2
        if v2 and bill_state == 'up' and not mo: mo = UP_MO; bill_state = 'slot'          # 1b: the motion's last state (held up, hanging by its corner)
        if v2 and mo:                                                                   # C in motion: the pincer keeps the bill's corner; one elbow branch, frame to frame
            rgy = D['top'] + 4; rx = v2['rx']; ang = v2['ang']; PL = P.PINCER_L * AS
            K0 = (slot[0] + 16, slot[1] - 110 * kb + 8); gx, gy_ = mo.get('grip', (0, 0)); K = (K0[0] + gx, K0[1] + gy_)
            h0 = (K[0] - math.cos(ang) * PL, K[1] - math.sin(ang) * PL); up_t = (rx - 170 * AS, rgy - 250 * AS); mix = mo.get('mix', 0)
            tg = (h0[0] + (up_t[0] - h0[0]) * mix, h0[1] + (up_t[1] - h0[1]) * mix)
            pose = _pose_near(rx, rgy, tg, PREV_POSE[0] or v2['pose']); PREV_POSE[0] = pose[1]
            hd = _rw(rx, rgy, 0.0, *AI.arm_points(-1, pose[1])[2]); K = (hd[0] + math.cos(ang) * PL, hd[1] + math.sin(ang) * PL)
            sl_ = _pig_pt(px, py, prot, (px - 16 * PIG_K, py - 70 * PIG_K))
            if not mo.get('out'):
                beta = math.pi / 2
                for _ in range(6):                                                      # the bill's axis runs through the slot: from its top edge's middle to the slot
                    ctr = _bill_ctr(K, beta, kb); T = (ctr[0] - 110 * kb * math.cos(beta), ctr[1] - 110 * kb * math.sin(beta))
                    beta = math.atan2(sl_[1] - T[1], sl_[0] - T[0])
            else: beta = mo.get('beta') if mo.get('beta') is not None else BILL_HANG
            ctr = _bill_ctr(K, beta, kb)
            if BILL_SINK[0]: ctr = (ctr[0] + BILL_SINK[0] * math.cos(beta), ctr[1] + BILL_SINK[0] * math.sin(beta))   # v6 2b (opt-in): the bill still sunk in the slot by this many px, the pincer waiting above it
            REPORT[('S6', 'claw to its target', 'px')] = round(pose[0], 1)
            REPORT[('S6', 'grip to slot', 'px')] = round(math.hypot(sl_[0] - ctr[0], sl_[1] - ctr[1]) + 110 * kb, 1)   # the bill's top edge to the slot: out past 2 x 49.5
            MO.clear(); MO.update(beta=beta, slot=sl_, K=K, ctr=ctr, ang=ang, v2=True)
            best = (pose[0], rx, pose[1], hd); v2 = dict(v2, pose=pose[1])
        if v2 and not mo and bill_state != 'up':                                        # arm v2 still (frame 0): the solved place, lean and pose
            rgy = D['top'] + 4 - v2['lift']; hd = _rw(v2['rx'], rgy, v2['rot'], *AI.arm_points(-1, v2['pose'])[2])
            best = (0.0, v2['rx'], v2['pose'], hd)
            if v2['lift']: books(c, v2['rx'], D['top'] + 4, 150 * AS, v2['lift'])
        ROBOT_A[0] = (best, rgy, slot, kb); ROBOT_FACE[0] = _rw(best[1], rgy, (v2 or {}).get('rot', 0) if v2 and not mo else 0, 0, 6) if v2 and not mo else (best[1], rgy - 280 * AS + 6 * AS)   # its face screen (the rig's head centre)
        AI.myai(c, best[1], rgy, AS, eye=ROBOT_EYE[0][0] if ROBOT_EYE[0] else 'happy', arms=(None if v2 else best[2], ROBOT_REST), look=ROBOT_EYE[0][1] if ROBOT_EYE[0] else (-14, 4), rot=(v2['rot'] if v2 and not mo and bill_state != 'up' else 0))   # C: its reaching arm is drawn once, later, over the pig
        if v2: ROBOT_FACE[0] = _rw(best[1], rgy, 0.0, 0, 6)
    _pig(c, px, py, prot)                                                               # the pig in front of the robot: his torso tucks its rear, his arms lie over it
    CV.FREE.clear(); CV.FREE.update(free); CV.hoody2(c, xh, gy, s, expr or EXPR_A, 'light', arms=('free', 'free')); CV.FREE.clear()
    _pig(c, px, py, prot)                                                               # stage 6 polish: the pig again, in front of him: his near arm goes behind it (over it, its upper arm crossed the slot)
    hug_arm(c, shL, tL, s, -1)                                                          # the far arm round its rear, the palm on it, over its cuff
    c.save(); c.rectangle(0, D['top'] + 2, D['x1'] + 20, H); c.clip(); SC.home(c); c.restore()   # the desk in front of his lower body
    c.save(); c.rectangle(px - 140, D['top'] + 2, 280, 40); c.clip(); _pig(c, px, py, prot); c.restore()   # the pig's feet stand ON the desk top
    for q, sh in ((1, shR), (-1, shL)):
        tg, bd = free[q][:2]; el, wr = CV.F.ik2(sh, tg, UP_H, FO_H, bd)
        REPORT[('A', 'hoody arm', q)] = round(math.hypot(wr[0] - tg[0], wr[1] - tg[1]), 1)
        a1_ = math.atan2(sh[1] - el[1], sh[0] - el[0]); a2_ = math.atan2(wr[1] - el[1], wr[0] - el[0])
        REPORT[('A', 'hoody elbow', q)] = round(abs(math.degrees((a1_ - a2_ + math.pi) % (2 * math.pi) - math.pi)))
    if bill_state == 'up' and not mo:                                                   # shot 1, F40 on: the bill out, held high by its corner ("Trust me."); MY AI drawn behind the pig above
        (d, rx, pose, hp), rgy, slot, kb = ROBOT_A[0]
        robot_arm_again(c, rx, rgy, pose)
        P.claw(c, hp[0], hp[1], AS, 0.0, 'grip', 'bill')
        REPORT[('A2', 'bill held up, hand y', 'px')] = round(hp[1])
    elif mo and MO.get('v2'):                                                           # C in motion: back finger, the bill (inside the slot clipped), the whole arm, the front finger
        (d, rx, pose, hp), rgy, slot0, kb = ROBOT_A[0]; beta = MO['beta']; ang = MO['ang']
        P.pincer(c, hp[0], hp[1], AS, ang, 'back')
        c.save()
        if not mo.get('out'):
            m0 = c.get_matrix(); c.translate(*MO['slot']); c.rotate(beta); c.rectangle(-3000, -3000, 3000, 6000); c.set_matrix(m0); c.clip()
        P.bill(c, MO['ctr'][0], MO['ctr'][1], kb, beta); c.restore()
        V2_JOINTS[0] = robot_arm_v2(c, rx, rgy, pose, 0.0)
        P.pincer(c, hp[0], hp[1], AS, ang, 'front')
    elif mo:                                                                            # stage 6 in-betweens: the arm again over his sleeve, then the bill from the grip, then the claw
        (d, rx, pose, hp), rgy, slot0, kb = ROBOT_A[0]
        robot_arm_again(c, rx, rgy, pose)
        beta = MO['beta']; g = MO['grip']; dv = (math.cos(beta), math.sin(beta)); half = 110 * kb
        ctr = (g[0] + (half - 6) * dv[0], g[1] + (half - 6) * dv[1])                   # its top edge 6 px above the grip, as at frame 0
        c.save()
        if not mo.get('out'):                                                           # the part past the slot is inside the pig
            m0 = c.get_matrix(); c.translate(*MO['slot']); c.rotate(beta); c.rectangle(-3000, -3000, 3000, 6000); c.set_matrix(m0); c.clip()
        P.bill(c, ctr[0], ctr[1], kb, beta); c.restore()
        P.claw(c, hp[0], hp[1], AS, beta, 'grip', None)
        REPORT[('S6', 'grip to slot', 'px')] = round(MO['gap'], 1)
    else:
        # the $100 half out of the slot, then the claw on its top edge (MY AI itself was drawn behind the pig)
        (d, rx, pose, hp), rgy, slot, kb = ROBOT_A[0]; REPORT[('A', 'claw to bill', 'px')] = round(d, 1)
        if V2_USED[0]:                                                                  # arm v2: back finger, the bill, the whole arm, the front finger
            v2 = V2_USED[0]
            P.pincer(c, hp[0], hp[1], AS, v2.get('ang', math.pi / 2), 'back')
            c.save(); c.rectangle(0, 0, W, slot[1]); c.clip(); P.bill(c, slot[0], slot[1], kb, math.pi / 2); c.restore()
            V2_JOINTS[0] = robot_arm_v2(c, rx, rgy, pose, v2['rot'])
            P.pincer(c, hp[0], hp[1], AS, v2.get('ang', math.pi / 2), 'front'); CLAW0[0] = hp
            REPORT[('A', 'robot feet on desk', 'y')] = D['top'] + 14
            return S
        c.save(); c.rectangle(0, 0, W, slot[1]); c.clip(); P.bill(c, slot[0], slot[1], kb, math.pi / 2); c.restore()
        robot_arm_again(c, rx, rgy, pose)                                                   # its arm over Hoody's sleeve, to the claw
        P.claw(c, hp[0], hp[1], AS, math.pi / 2, 'grip', None); CLAW0[0] = hp              # G5: frame 0's claw (master), the seam's anchor
    REPORT[('A', 'robot feet on desk', 'y')] = D['top'] + 14
    F_topbar(c, 'OUR MONEY')
    return S


# =========================================================================== B: STEPS, shot 13
def legs_seated(c, x, seat_y, feet_y, s, col, shoe_col, knees=48, skirt=None):
    """Seated, front view: short foreshortened thighs to round knees, shins straight down to the step below, shoes.
    G4 V2: contact shadows where the seat meets the step and under each shoe."""
    ell(c, x, seat_y + 6 * s, (knees + 46) * s, 12 * s); c.set_source_rgba(.1, .12, .2, .22); c.fill()
    for q in (-1, 1): ell(c, x + q * (knees + 12) * s, feet_y + 2, 40 * s, 9 * s); c.set_source_rgba(.1, .12, .2, .25); c.fill()
    for q in (-1, 1):
        kn = (x + q * knees * s, seat_y + 26 * s); ft = (x + q * (knees + 6) * s, feet_y)
        CV.taper(c, [kn, ((kn[0] + ft[0]) / 2, (kn[1] + ft[1]) / 2), (ft[0], ft[1] - 14 * s)], [42 * s, 38 * s, 30 * s], col if not skirt else skirt[1])
        ell(c, ft[0] + q * 6 * s, ft[1] - 4 * s, 34 * s, 16 * s); fs(c, shoe_col, max(3, 5 * s))
    if skirt:                                                                            # the skirt over the lap, to just over the knees
        c.move_to(x - 70 * s, seat_y - 50 * s); c.line_to(x + 70 * s, seat_y - 50 * s); c.line_to(x + (knees + 34) * s, seat_y + 44 * s)
        c.curve_to(x + 20 * s, seat_y + 56 * s, x - 20 * s, seat_y + 56 * s, x - (knees + 34) * s, seat_y + 44 * s); c.close_path(); fs(c, skirt[0], max(3, 6 * s))
    else:                                                                                 # G4.1: two thighs coming at the camera, knees apart and round (no 'rail')
        for q in (-1, 1):
            ell(c, x + q * (knees - 14) * s, seat_y - 6 * s, 40 * s, 32 * s); fs(c, col, max(3, 5 * s))
        for q in (-1, 1):
            ell(c, x + q * knees * s, seat_y + 22 * s, 30 * s, 26 * s); fs(c, col, max(3, 5 * s))
            ell(c, x + q * knees * s - 6 * s, seat_y + 14 * s, 10 * s, 6 * s); c.set_source_rgba(1, 1, 1, .25); c.fill()   # a knee's light


# ------------------------------------------------------------------ hands round (13 Dec): arms in reach, the cup in the fist
CUP_K_HELD = .6                                                                           # a held cup reads at the fist's size (0.45 hid under it)
REACH = (.60, .95)                                                                        # |shoulder->wrist| / (upper + fore): elbow 74..145 deg


def reach(sh, toward, ratio, L):
    """The wrist target at `ratio` of the arm's length from the shoulder, aimed at `toward`."""
    dx, dy = toward[0] - sh[0], toward[1] - sh[1]; n = math.hypot(dx, dy) or 1
    return (sh[0] + dx / n * ratio * L, sh[1] + dy / n * ratio * L)


def hoody_arm(c, sh, tgt, s, shape='mitt', ts=1, cup=None, q=None, hk=1.0, bd=None):
    """One of Hoody's arms drawn whole (sleeve, hand, cuff), the rig's own parts and sizes. cup=(k, state): the cup is
    drawn between the sleeve and the fist, its body centred on the fist, so the fingers are over its front.
    Returns (wrist, d, cup bottom or None)."""
    UP, FO, HW = 112 * s, 104 * s, 60 * s * hk; ws = [52 * s, 45 * s, 35 * s]
    bd = _lowbend(sh, tgt, UP, FO, q) if bd is None else bd; el, wr = CV.F.ik2(sh, tgt, UP, FO, bd)   # bd: stage 9, a forced elbow side (pole)
    n = math.hypot(wr[0] - el[0], wr[1] - el[1]) or 1; d = ((wr[0] - el[0]) / n, (wr[1] - el[1]) / n)
    CV.arm2(c, sh, tgt, UP, FO, bd, ws, CV.NAVY, edge=hx('33457a'))
    bottom = None
    if cup and CUP_ON_PALM[0]:                                                         # v6 shot 5 (opt-in): the cup stands on his open palm (the begging hand of shot 4, now with the cup)
        k, state = cup; g = (wr[0] + d[0] * .56 * HW, wr[1] + d[1] * .56 * HW)
        bottom = (g[0], g[1] + 14 * s); P.cup(c, bottom[0], bottom[1], k, state); shape = None      # the cup first, the palm's fingers over its foot
        if STEPS_HANDS[0] is None: CV.mitt(c, 'palm', wr, d, HW, CV.SKIN_H, ts)
        if STEPS_HANDS[0] is not None: STEPS_HANDS[0](c, wr, d) if callable(STEPS_HANDS[0]) else STEPS_HANDS[0].append(((c.user_to_device(*wr) if STEPS_DEV[0] else wr), d))
        cf = (wr[0] - d[0] * 18 * s, wr[1] - d[1] * 18 * s)
        CV.taper(c, [cf, (wr[0] - d[0] * 6 * s, wr[1] - d[1] * 6 * s)], [ws[2] + 8 * s, ws[2] + 6 * s], hx('15203a'))
        return wr, d, bottom
    if cup:
        k, state = cup; g = (wr[0] + d[0] * .56 * HW, wr[1] + d[1] * .56 * HW)          # the fist's centre
        bottom = (g[0], g[1] + 80 * k)                                                    # the cup's sleeve band under the fingers
        P.cup(c, bottom[0], bottom[1], k, state); shape = 'fist'
    if STEPS_HANDS[0] is not None:                                                         # a callable draws the hand in place (its z-order kept), a list only records
        (STEPS_HANDS[0](c, wr, d) if callable(STEPS_HANDS[0]) else STEPS_HANDS[0].append(((c.user_to_device(*wr) if STEPS_DEV[0] else wr), d))); shape = None              # v6 H4 (opt-in): the Gemini hands go on later; record the wrist, draw no coded hand
    if shape: CV.mitt(c, shape, wr, d, HW, CV.SKIN_H, ts)
    cf = (wr[0] - d[0] * 18 * s, wr[1] - d[1] * 18 * s)
    CV.taper(c, [cf, (wr[0] - d[0] * 6 * s, wr[1] - d[1] * 6 * s)], [ws[2] + 8 * s, ws[2] + 6 * s], hx('15203a'))
    return wr, d, bottom


def hoody_steps(c, x, seat_y, feet_y, cup_state, expr, k=CUP_K_HELD, gaze=0):
    """Hoody seated on the steps, ONE function for shots 5, 13 and 14 (it was two copies): the cup in his screen-right
    fist on his knee, the other hand on his knee. Both arms solved in reach and drawn over his legs.
    Returns (the cup's mouth, the cup's bottom)."""
    s = HS; gy = seat_y + 300 * s; L = (112 + 104) * s
    neck = gy - 476 * s; shL, shR = (x - (92 * 1.1 * s - 14 * s), neck + 18 * s), (x + (92 * 1.1 * s - 14 * s), neck + 18 * s)
    tR = reach(shR, (x + 30 * s, seat_y + 140 * s), .80, L)                                # the cup on his right knee, in front of his jeans (out to the side the cat hid it)
    if STEPS_BEG[0]:                                                                       # v6 shot 5 (opt-in): {'t': 0..1, 'off': (dx, dy) px from the shoulder}: the cup held out on his palm (t 1) -> on his knee (t 0)
        b = STEPS_BEG[0]; tb = reach(shR, (shR[0] + b['off'][0], shR[1] + b['off'][1]), .88, L); u = b['t']
        tR = (tR[0] + (tb[0] - tR[0]) * u, tR[1] + (tb[1] - tR[1]) * u)
    tL = reach(shL, (x - 60 * s, seat_y + 40 * s), .78, L)                                # the hand on his left knee
    CV.FREE.clear(); CV.FREE.update({1: (tR, _lowbend(shR, tR, 112 * s, 104 * s, 1), None, -1), -1: (tL, _lowbend(shL, tL, 112 * s, 104 * s, -1), None, 1)})
    c.save(); c.rectangle(0, 0, W, seat_y - 20 * s); c.clip(); CV.hoody2(c, x, gy, s, expr, 'light', arms=('free', 'free'), gaze=gaze); c.restore(); CV.FREE.clear()
    legs_seated(c, x, seat_y, feet_y, s, CV.JEANS, CV.SHOE)
    hoody_arm(c, shL, tL, s, 'mitt', 1, q=-1)
    CUP_ON_PALM[0] = bool(STEPS_BEG[0]) and STEPS_BEG[0]['t'] > STEPS_BEG[0].get('swap', .5)
    try: wr, d, bottom = hoody_arm(c, shR, tR, s, ts=-1, cup=(k, cup_state), q=1)
    finally: CUP_ON_PALM[0] = False
    REPORT[('steps', 'cup reach')] = round(math.hypot(tR[0] - shR[0], tR[1] - shR[1]) / L, 2)
    return (bottom[0] + 8, bottom[1] - 150 * k), bottom


# ------------------------------------------------------------------ hands round: MY AI's arms (13 Dec)
ROBOT_REST = (24, -58)                                                                    # hanging, the elbow bent 58 deg and out: no pole arms


def robot_pose_ok(q, pose, bend=30):
    """A MY AI arm pose the film accepts: the elbow at least `bend` deg off straight AND on the outer side of the
    shoulder->hand line (the rig's + bend swings the forearm out and points the elbow at the body)."""
    a1, a2 = pose
    if abs(a2) < bend: return False
    (sx, sy), (ex, ey), (hx_, hy), _ = AI.arm_points(q, pose)
    vx, vy = hx_ - sx, hy - sy; n = math.hypot(vx, vy) or 1; nx, ny = -vy / n, vx / n
    if nx * q < 0: nx, ny = -nx, -ny
    return (ex - sx) * nx + (ey - sy) * ny > 2


# ------------------------------------------------------------------ hands round: Eva's arms in reach, the shades hanging from her fist
EVA_AW = lambda s: [30 * s, 26 * s, 21 * s]


def eva_shoulders(x, sh_y, s):
    sw = 92 * s; return (x - sw * .8, sh_y + 30 * s), (x + sw * .8, sh_y + 30 * s)


def eva_ph(phone_dir, phone_ratio, prot, free_dir=None, free_ratio=.80, free_shape='fist', free_ts=1):
    """An EVA_PH pose built from reach: the phone wrist at phone_ratio of her arm toward phone_dir from her screen-left
    shoulder, the free wrist at free_ratio toward free_dir from the other. Elbows: the kit's ELBOW_OUT."""
    def f(x, hy, sh_y, waist_y, s):
        L = 216 * s; shl, shr = eva_shoulders(x, sh_y, s)
        w = reach(shl, (shl[0] + phone_dir[0], shl[1] + phone_dir[1]), phone_ratio, L)
        ca, sa = math.cos(prot), math.sin(prot)
        out = [(w[0] - (6 * ca - 40 * sa) * s, w[1] - (6 * sa + 40 * ca) * s), prot]       # the phone's centre: its grip point P(6, 40) on the wrist
        if free_dir:
            out.append((reach(shr, (shr[0] + free_dir[0], shr[1] + free_dir[1]), free_ratio, L), 1, free_shape, free_ts))
        return tuple(out)
    return f


def eva_shades_hand(c, x, gy, s, pose, k=.5):
    """After eva2: the shades hang by one temple from her free fist, and the same fist (and forearm) is drawn again over
    them, so the fingers are on their front ("one hand, two passes"; no second hand)."""
    hy = gy - 690 * s; sh_y = hy + 112 * s; waist_y = hy + 300 * s
    tg, _b, shp, ts = CV.EVA_PH[pose](x, hy, sh_y, waist_y, s)[2]
    shr = eva_shoulders(x, sh_y, s)[1]; UP, FO, HW = 112 * s, 104 * s, 46 * s
    bd = CV.elbow_out(shr, tg, UP, FO, 1); el, wr = CV.F.ik2(shr, tg, UP, FO, bd)
    n = math.hypot(wr[0] - el[0], wr[1] - el[1]) or 1; d = ((wr[0] - el[0]) / n, (wr[1] - el[1]) / n)
    fc = (wr[0] + d[0] * .56 * HW, wr[1] + d[1] * .56 * HW)
    c.save(); c.translate(*fc); c.rotate(-1.346); c.translate(-96 * k, 22 * k); BL.shades_local(c, k); c.restore()   # by the temple's tip, hanging
    CV.taper(c, [shr, el, (wr[0] + d[0] * .35 * HW, wr[1] + d[1] * .35 * HW)], EVA_AW(s), CV.SKIN_E, lw=5, cap0=False)   # the forearm's round end inside the fist
    CV.mitt(c, 'fist', wr, d, HW, CV.SKIN_E, ts, lw=5)                                      # the fist over the forearm's end (Eva has no cuff: the other order left a ring on her wrist)
    return fc


STEPS_EVA = eva_ph((.35, 1), .70, .3, free_dir=(-.1, 1), free_ratio=.90)                # Tomas 13 Dec: hands apart (they met in her lap as a knot); the rest hand on her lap, the shades hand down at her side, clear of Hoody's sleeve                  # 13-14: phone away, that hand in her lap; the shades in the other


EVA_SHADES_ON = [True]          # D6a (Tomas 20 Dec, T8 pick D): on the steps (shots 13, 14) the shades are on her face, her hand empty; False = in her hand, as before


def eva_steps(c, ex, seat_y, feet_y, expr='amused', shades=True, tilt=0.0, glint=None):
    """Eva seated on the steps, ONE function for shots 13 and 14 (was two copies). tilt: her head (the chin up, T8);
    glint: 0..1 a white flash across the lenses (T8), None none."""
    s = ES; egy = seat_y + 300 * s
    on = shades and EVA_SHADES_ON[0]
    CV.EVA_PH['steps_shades'] = STEPS_EVA
    _ph = CV.phone; CV.phone = lambda *a, **k: None                                       # (2B) the phone put away for these shots
    c.save(); c.rectangle(0, 0, W * 3, seat_y - 20 * s); c.clip(); CV.eva2(c, ex, egy, s, expr, pose='steps_shades', gaze=14, head_tilt=tilt); c.restore()
    CV.phone = _ph
    legs_seated(c, ex, seat_y, feet_y, s, CV.SKIN_E, hx('1f2230'), knees=40, skirt=(CV.COAT, CV.SKIN_E))
    if on: eva_shades_on(c, ex, egy - 690 * s, s, tilt, glint)
    elif shades: eva_shades_hand(c, ex, egy, s, 'steps_shades', .5)


def eva_shades_on(c, ex, hy, s, tilt=0.0, glint=None, k=.62):
    """MY AI's gold shades on Eva's face (her head's centre (ex, hy)), turning with her head; glint 0..1 sweeps a white
    diagonal flash across both lenses."""
    c.save(); c.translate(ex, hy); c.rotate(tilt); c.translate(4 * s, 6 * s); BL.shades_local(c, k)
    if glint is not None and 0 <= glint <= 1:
        c.scale(k, k)
        for q in (-1, 1): BL.ell(c, q * 38, -8, 29, 25)
        c.clip(); gx = -110 + 220 * glint
        c.move_to(gx - 10, 30); c.line_to(gx + 14, 30); c.line_to(gx + 44, -46); c.line_to(gx + 20, -46); c.close_path()
        c.set_source_rgba(1, 1, 1, .9); c.fill()
    c.restore()


def panel_B(state='landed'):
    """state 'drift' (stage 8, mute test: 3 of 3 thought Eva gave him the bill): the cup empty, the $100 in the air between the
    casino door and the cup, ITS MONEY; 'landed': as before."""
    S = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(S)
    B = SC.street(c)
    step = (SC.STEPS_BOT - SC.STEPS_TOP) / 4
    seat_y = SC.STEPS_TOP + step                                                          # on step 2's top
    feet_y = SC.STEPS_TOP + 3 * step + 26                                                 # on step 4's top
    hx_, ex = SC.STREET_MARKS['hoody_seat'][0] + 30, SC.STREET_MARKS['eva_seat'][0] - 30   # apart: G1's marks overlapped them
    eva_steps(c, ex, seat_y, feet_y, 'amused')
    # Hoody, seated (hands round: the shared steps staging)
    mouth = hoody_steps(c, hx_, seat_y, feet_y, 'empty' if state == 'drift' else 'bill', 'sheepish' if state == 'drift' else 'hopeful')[0]
    P.sign(c, SC.STREET_PROPS[1][1][0], feet_y - 4, .62)
    ST = C.ST; ST.cat(c, SC.STREET_MARKS['cat'][0] + 40, feet_y - 70, CS, 'awake', look=-1)
    if state == 'drift':
        door = SC.STREET_MARKS['casino_door']
        t = .62; bx = door[0] + (mouth[0] - door[0]) * t; by = door[1] + (mouth[1] - door[1]) * t - 140   # on its way from the casino door, above the road, falling toward the cup
        P.bill(c, bx, by, P.SEAM_BILL_K * 1.3, -.35)
    F_topbar(c, 'ITS MONEY' if state == 'drift' else 'OUR MONEY')
    return S


# =========================================================================== C: CAR, shots 6-9
def panel_C():
    S = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(S); c.set_source_rgb(*hx('fff4e6')); c.paint()
    k = 740 / C3.E * .62                                                                  # the MED on the car: 0.62 of the near plane, so the whole car fits
    x, gy = W / 2, 1500
    C3.back(c, x, gy, k)
    c.save(); C3.space(c, x, gy, k)
    s = C3.E / 826; ex = C3.CAR3['seat'] + 44; seat = C3.BELT + 10
    CV.EVA_PH['car_film'] = lambda x, hy, sh_y, waist_y, s: ((x - 250 * s, hy - 70 * s), -.3)   # (3A) forward, over the windscreen, above the robot's head
    EL = cairo.ImageSurface(cairo.FORMAT_ARGB32, 3000, 1400); ec = cairo.Context(EL); ec.set_matrix(c.get_matrix())
    ec.rectangle(0, 0, 3000, C3.BELT + 2); ec.clip(); CV.eva2(ec, ex, seat + 300 * s, s, 'amused', pose='car_film', gaze=-14)
    EVA_PHONE = (ex - 250 * s, seat + 300 * s - 690 * s - 70 * s)
    c.save(); c.identity_matrix(); c.set_source_surface(EL, 0, 0); c.paint(); c.restore()
    rep = {}; hand, rs = C3.driver(c, rep)
    c.save(); c.arc(EVA_PHONE[0], EVA_PHONE[1], 60 * s, 0, 2 * math.pi); c.clip(); c.identity_matrix(); c.set_source_surface(EL, 0, 0); c.paint(); c.restore()   # her phone hand over the robot
    c.restore()
    C3.front(c, x, gy, k)
    c.save(); C3.space(c, x, gy, k); ell(c, hand[0], hand[1], AI.HAND_R * rs, AI.HAND_R * rs); fs(c, hx('ffffff'), max(2, 6 * rs)); c.restore()
    REPORT[('C', 'claw on rim', 'units')] = rep['reach_miss']
    F_topbar(c, 'ITS MONEY')
    return S


def F_topbar(c, label):
    SC.F.topbar(c, label)


def sheet(panels):
    tw = 420; th = int(H * tw / W); pad = 24
    Sh = cairo.ImageSurface(cairo.FORMAT_RGB24, len(panels) * (tw + pad) + pad, th + 2 * pad + 60 + 300); c = cairo.Context(Sh); c.set_source_rgb(*hx('ece6dc')); c.paint()
    for i, (lab, S) in enumerate(panels):
        X = pad + i * (tw + pad); c.save(); c.translate(X, pad + 50); c.scale(tw / W, tw / W); c.set_source_surface(S, 0, 0); c.paint(); c.restore()
        SC.text(c, lab, X + tw / 2, pad + 24, 26, INK)
        # the 270 copy
        c.save(); c.translate(X + tw - 140, pad + 50 + th + 20); c.scale(135 / W, 135 / W); c.set_source_surface(S, 0, 0); c.paint(); c.restore()
    c.select_font_face('Lilita One'); c.set_font_size(18); c.set_source_rgb(*hx('1f2937'))
    for j, (key, v) in enumerate(sorted(REPORT.items(), key=str)):
        c.move_to(pad, pad + 50 + th + 40 + j * 24); c.show_text('%s %s %s: %s' % (key[0], key[1], key[2], v))
    Sh.write_to_png(os.path.join(OUT, 'mmr5_g2_sheet.png'))


if __name__ == '__main__':
    panels = []
    for lab, fn in (('A HOME frame 0', panel_A), ('B STEPS shot 13', panel_B), ('C CAR shots 6-9', panel_C)):
        S = fn(); S.write_to_png(os.path.join(OUT, 'mmr5_g2_%s.png' % lab[0])); panels.append((lab, S))
    sheet(panels)
    for k, v in sorted(REPORT.items(), key=str): print(k, v)
