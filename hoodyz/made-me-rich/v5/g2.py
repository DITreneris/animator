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


def panel_A(bill_state='slot', expr=None):
    """bill_state: 'slot' = frame 0 (the claw pulls it half out); 'up' = shot 1 F40 on, held up high ('Trust me')."""
    S = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(S)
    D = SC.DESK; seat_y = 1250; x = SC.CHAIR_X; s = HS; gy = seat_y + 300 * s
    neck = gy - 476 * s; px, py = x + 158 * s, D['top'] + 26 - 74 * PIG_K         # the pig's feet on the desk top's middle
    shL, shR = (x - (92 * 1.1 * s - 14 * s), neck + 18 * s), (x + (92 * 1.1 * s - 14 * s), neck + 18 * s)
    tR = (px + 4 * PIG_K, py + 48 * PIG_K); tL = (px - 50 * PIG_K, py - 40 * PIG_K)
    free = {1: (tR, _lowbend(shR, tR, UP_H, FO_H, 1), 'palm', -1), -1: (tL, _lowbend(shL, tL, UP_H, FO_H, -1), 'palm', -1)}   # near palm under its belly, far palm on its back
    # the set without the laptop and the bills at their G1 places: they move right, clear of the pig and the robot
    SC.home(c)
    P.laptop(c, 600, D['top'] + 24, .5, 'open_back')                                    # behind the pig, Hoody and the robot (G1 had it at 505, where the pig now sits)
    P.piggy_bank(c, px, py, PIG_K)                                                      # the pig first: his torso tucks its rear, his arms lie over it
    CV.FREE.clear(); CV.FREE.update(free); CV.hoody2(c, x, gy, s, expr or EXPR_A, 'light', arms=('free', 'free')); CV.FREE.clear()
    c.save(); c.rectangle(0, D['top'] + 2, D['x1'] + 20, H); c.clip(); SC.home(c); c.restore()   # the desk in front of his lower body
    c.save(); c.rectangle(px - 140, D['top'] + 2, 280, 40); c.clip(); P.piggy_bank(c, px, py, PIG_K); c.restore()   # the pig's feet stand ON the desk top
    for q, sh in ((1, shR), (-1, shL)):
        tg, bd = free[q][:2]; el, wr = CV.F.ik2(sh, tg, UP_H, FO_H, bd)
        REPORT[('A', 'hoody arm', q)] = round(math.hypot(wr[0] - tg[0], wr[1] - tg[1]), 1)
        a1_ = math.atan2(sh[1] - el[1], sh[0] - el[0]); a2_ = math.atan2(wr[1] - el[1], wr[0] - el[0])
        REPORT[('A', 'hoody elbow', q)] = round(abs(math.degrees((a1_ - a2_ + math.pi) % (2 * math.pi) - math.pi)))
    if bill_state == 'up':                                                              # shot 1, F40 on: the bill out, held high by its corner ("Trust me.")
        rx = px + 150; best = None
        hand_t = (rx - 170 * AS, D['top'] + 14 - 250 * AS)                                  # hands round: out to its side at shoulder height, the bill clear of its screen
        for a1 in range(40, 166, 3):
            for a2 in range(-120, 121, 4):
                if not robot_pose_ok(-1, (a1, a2)): continue
                hp = AI.hand_at(rx, D['top'] + 14, AS, -1, (a1, a2)); d = math.hypot(hp[0] - hand_t[0], hp[1] - hand_t[1])
                if best is None or d < best[0]: best = (d, (a1, a2), hp)
        AI.myai(c, rx, D['top'] + 14, AS, eye='happy', arms=(best[1], ROBOT_REST), look=(-14, 4))
        P.claw(c, best[2][0], best[2][1], AS, 0.0, 'grip', 'bill')
        REPORT[('A2', 'bill held up, hand y', 'px')] = round(best[2][1])
    else:
        # MY AI standing on the desk; its screen-left claw grips the $100 half out of the slot
        slot = (px - 16 * PIG_K, py - 70 * PIG_K)
        kb = P.SEAM_BILL_K; out = 110 * kb * .5                                             # the bill, vertical, half out (the seam's note: props.SEAM_BILL_K)
        c.save(); c.rectangle(0, 0, W, slot[1]); c.clip(); P.bill(c, slot[0], slot[1], kb, math.pi / 2); c.restore()
        grip = (slot[0], slot[1] - 110 * kb + 6)                                            # the bill's top edge
        hand_t = (grip[0], grip[1] - 66 * AS)                                               # the claw points down: OBJ 66 below the hand
        best = None
        for rx in range(int(slot[0]) + 80, int(slot[0]) + 190, 4):
            for a1 in range(40, 166, 3):
                for a2 in range(-120, 121, 4):
                    if not robot_pose_ok(-1, (a1, a2)): continue
                    hp = AI.hand_at(rx, D['top'] + 14, AS, -1, (a1, a2)); d = math.hypot(hp[0] - hand_t[0], hp[1] - hand_t[1])
                    if best is None or d < best[0]: best = (d, rx, (a1, a2), hp)
        d, rx, pose, hp = best; REPORT[('A', 'claw to bill', 'px')] = round(d, 1)
        AI.myai(c, rx, D['top'] + 14, AS, eye='happy', arms=(pose, ROBOT_REST), look=(-14, 4))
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


def hoody_arm(c, sh, tgt, s, shape='mitt', ts=1, cup=None, q=None, hk=1.0):
    """One of Hoody's arms drawn whole (sleeve, hand, cuff), the rig's own parts and sizes. cup=(k, state): the cup is
    drawn between the sleeve and the fist, its body centred on the fist, so the fingers are over its front.
    Returns (wrist, d, cup bottom or None)."""
    UP, FO, HW = 112 * s, 104 * s, 60 * s * hk; ws = [52 * s, 45 * s, 35 * s]
    bd = _lowbend(sh, tgt, UP, FO, q); el, wr = CV.F.ik2(sh, tgt, UP, FO, bd)
    n = math.hypot(wr[0] - el[0], wr[1] - el[1]) or 1; d = ((wr[0] - el[0]) / n, (wr[1] - el[1]) / n)
    CV.arm2(c, sh, tgt, UP, FO, bd, ws, CV.NAVY, edge=hx('33457a'))
    bottom = None
    if cup:
        k, state = cup; g = (wr[0] + d[0] * .56 * HW, wr[1] + d[1] * .56 * HW)          # the fist's centre
        bottom = (g[0], g[1] + 80 * k)                                                    # the cup's sleeve band under the fingers
        P.cup(c, bottom[0], bottom[1], k, state); shape = 'fist'
    if shape: CV.mitt(c, shape, wr, d, HW, CV.SKIN_H, ts)
    cf = (wr[0] - d[0] * 18 * s, wr[1] - d[1] * 18 * s)
    CV.taper(c, [cf, (wr[0] - d[0] * 6 * s, wr[1] - d[1] * 6 * s)], [ws[2] + 8 * s, ws[2] + 6 * s], hx('15203a'))
    return wr, d, bottom


def hoody_steps(c, x, seat_y, feet_y, cup_state, expr, k=CUP_K_HELD):
    """Hoody seated on the steps, ONE function for shots 5, 13 and 14 (it was two copies): the cup in his screen-right
    fist on his knee, the other hand on his knee. Both arms solved in reach and drawn over his legs.
    Returns (the cup's mouth, the cup's bottom)."""
    s = HS; gy = seat_y + 300 * s; L = (112 + 104) * s
    neck = gy - 476 * s; shL, shR = (x - (92 * 1.1 * s - 14 * s), neck + 18 * s), (x + (92 * 1.1 * s - 14 * s), neck + 18 * s)
    tR = reach(shR, (x + 30 * s, seat_y + 140 * s), .80, L)                                # the cup on his right knee, in front of his jeans (out to the side the cat hid it)
    tL = reach(shL, (x - 60 * s, seat_y + 40 * s), .78, L)                                # the hand on his left knee
    CV.FREE.clear(); CV.FREE.update({1: (tR, _lowbend(shR, tR, 112 * s, 104 * s, 1), None, -1), -1: (tL, _lowbend(shL, tL, 112 * s, 104 * s, -1), None, 1)})
    c.save(); c.rectangle(0, 0, W, seat_y - 20 * s); c.clip(); CV.hoody2(c, x, gy, s, expr, 'light', arms=('free', 'free')); c.restore(); CV.FREE.clear()
    legs_seated(c, x, seat_y, feet_y, s, CV.JEANS, CV.SHOE)
    hoody_arm(c, shL, tL, s, 'mitt', 1, q=-1)
    wr, d, bottom = hoody_arm(c, shR, tR, s, ts=-1, cup=(k, cup_state), q=1)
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


def eva_steps(c, ex, seat_y, feet_y, expr='amused', shades=True):
    """Eva seated on the steps, ONE function for shots 13 and 14 (was two copies)."""
    s = ES; egy = seat_y + 300 * s
    CV.EVA_PH['steps_shades'] = STEPS_EVA
    _ph = CV.phone; CV.phone = lambda *a, **k: None                                       # (2B) the phone put away for these shots
    c.save(); c.rectangle(0, 0, W * 3, seat_y - 20 * s); c.clip(); CV.eva2(c, ex, egy, s, expr, pose='steps_shades', gaze=14); c.restore()
    CV.phone = _ph
    legs_seated(c, ex, seat_y, feet_y, s, CV.SKIN_E, hx('1f2230'), knees=40, skirt=(CV.COAT, CV.SKIN_E))
    if shades: eva_shades_hand(c, ex, egy, s, 'steps_shades', .5)


def panel_B():
    S = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(S)
    B = SC.street(c)
    step = (SC.STEPS_BOT - SC.STEPS_TOP) / 4
    seat_y = SC.STEPS_TOP + step                                                          # on step 2's top
    feet_y = SC.STEPS_TOP + 3 * step + 26                                                 # on step 4's top
    hx_, ex = SC.STREET_MARKS['hoody_seat'][0] + 30, SC.STREET_MARKS['eva_seat'][0] - 30   # apart: G1's marks overlapped them
    eva_steps(c, ex, seat_y, feet_y, 'amused')
    # Hoody, seated (hands round: the shared steps staging)
    hoody_steps(c, hx_, seat_y, feet_y, 'bill', 'hopeful')
    P.sign(c, SC.STREET_PROPS[1][1][0], feet_y - 4, .62)
    ST = C.ST; ST.cat(c, SC.STREET_MARKS['cat'][0] + 40, feet_y - 70, CS, 'awake', look=-1)
    F_topbar(c, 'OUR MONEY')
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
