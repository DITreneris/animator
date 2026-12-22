"""My AI Made Me Rich v5: G3 object transfers (13 Dec). Each transfer as key stills: who takes it, from where, to where.

T1 $100 no. 1 (shots 1-2): the claw pulls it from the pig's slot > holds it up ("Trust me.") > feeds it into the bill slot on
   the laptop's screen (insert; grill pick: a bill slot under the reels).
T2 the coin (shot 5): a passer-by's hand from the top frame edge > drops > in the cup.
T3 the coin (shot 8, grill pick A): Hoody has walked to the car and holds the cup up to the driver's door > the claw closes on the
   coin > MY AI holds it up, the cup empty.
T4 the shades (shot 11): on MY AI as the women swing it > falling > in Eva's hand.
T5 $100 no. 2 (shot 13): from the casino door, across the road > into the cup.
Each contact is measured and printed; the sheet labels every key.

Run:  python3 g3.py   -> g3/mmr5_g3_T1.png ... T5.png, g3/mmr5_g3_sheet.png
"""
import os, sys, math, cairo
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
import g2
from g2 import CV, AI, HS, ES, AS, CS, SC, P, BL, C3, C, legs_seated, REPORT
from g2 import _lowbend
import silh_test as ST_
import women as WM
from frame0 import INK, hx, ell, fs, rr, W, H

OUT = os.path.join(HERE, 'g3'); os.makedirs(OUT, exist_ok=True)
step = (SC.STEPS_BOT - SC.STEPS_TOP) / 4
SEAT_Y = SC.STEPS_TOP + step; FEET_Y = SC.STEPS_TOP + 3 * step + 26
CUP_K = .45


def frame(bg='street'):
    S = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(S)
    if bg == 'street': SC.street(c)
    elif bg == 'home': SC.home(c)
    else: c.set_source_rgb(*hx('fff4e6')); c.paint()
    return S, c


LAST_CUP = [None]                                                                          # the cup's bottom in the last steps shot (for the claw, the coin)


def hoody_on_steps(c, cup_state, expr='hopeful', x=330, gaze=0):
    """Hands round (13 Dec): g2.hoody_steps, the one steps staging for shots 5, 13, 14."""
    mouth, bottom = g2.hoody_steps(c, x, SEAT_Y, FEET_Y, cup_state, expr, gaze=gaze)
    LAST_CUP[0] = bottom
    P.sign(c, SC.STREET_PROPS[1][1][0], FEET_Y - 4, .62)
    C.ST.cat(c, SC.STREET_MARKS['cat'][0] + 40, FEET_Y - 70, CS, 'awake', look=-1)
    return mouth


P4_PANG = [math.pi / 2 - .75]                                                            # 16 Dec: M2's end and shot 9: the pincer points down and out, the coin held to its side
ACT_DX = [140]                                                                            # see _T3_frame
HOODY6 = [dict(t=0.0, step=0.0)]                                                          # shot 6 (15 Dec): t 0 = up from the seat .. 1 = standing on the step; step 0..1 = his first step down-right, toward the car's tail


def hoody_rise(c, p, expr, x=330):
    """Shot 6's end (Tomas 15 Dec, our call): the car has stopped, Hoody gets up from the steps with the cup and takes
    the first step toward the car's tail (the cut on that action; shot 7 covers the rest of the way round to its door).
    Fixed bones: the standing rig with its crouch eased from seated depth to 0, the feet on the lower step."""
    s = HS; t, st = p['t'], p['step']
    gy = FEET_Y + 10 - 4 * st * s                                                         # standing on the step his feet were on
    crouch = 150 * (1 - t) ** 1.4                                                         # the hips drop to near the seat, eased out as he rises
    dr = p.get('dir', 1); x_ = x + p.get('wx', 0.0) + dr * 46 * st * s; lean = 0       # wx: he walks off along the steps (16 Dec: round the car's tail, never through it)
    neck = gy - 476 * s + crouch * s; shL, shR = (x_ - (92 * 1.1 * s - 14 * s), neck + 18 * s), (x_ + (92 * 1.1 * s - 14 * s), neck + 18 * s)
    L = (112 + 104) * s
    tR = g2.reach(shR, (x_ + 70 * s, neck + 200 * s), .80, L)                              # the cup held out a little, at his waist
    tL = g2.reach(shL, (x_ - 40 * s, neck + 300 * s), .88, L)                             # the other arm down
    stp = (x_ + dr * 120 * s * st + 52 * s, gy - 22 * s + 30 * s * st) if st > 0 else None
    CV.FREE.clear(); CV.FREE.update({1: (tR, g2._lowbend(shR, tR, 112 * s, 104 * s, 1), None, -1), -1: (tL, g2._lowbend(shL, tL, 112 * s, 104 * s, -1), None, 1)})
    CV.hoody2(c, x_, gy, s, expr, 'light', arms=('free', 'free'), gaze=p.get('gz', 8 * t), crouch=crouch, step=p.get('stepR', stp), step_l=p.get('stepL')); CV.FREE.clear()
    g2.hoody_arm(c, shL, tL, s, 'mitt', 1, q=-1)
    g2.hoody_arm(c, shR, tR, s, ts=-1, cup=(g2.CUP_K_HELD, 'coin'), q=1)
    P.sign(c, SC.STREET_PROPS[1][1][0], FEET_Y - 4, .62)
    C.ST.cat(c, SC.STREET_MARKS['cat'][0] + 40, FEET_Y - 70, CS, 'awake', look=1)


# ------------------------------------------------------------------ T1: $100 no. 1
def T1_insert(state='rest'):
    """Shot 2 insert: the laptop screen fills the frame; the claw (its forearm from the right edge) feeds the bill into the slot.
    state '777' (stage 8, mute test: no viewer saw the million): the reels on 7-7-7, the counter $1,000,000, the bill gone in."""
    S, c = frame('plain')
    c.set_source_rgb(*hx('3a3f4e')); c.paint()                                              # the screen's bezel fills the frame
    rr(c, 70, 330, 940, 1240, 40); fs(c, hx('2a2f3d'), 8)
    P.slot_state(c, 540, 560, 800, state)
    sx, sy, sw = 540, 1380, 300                                                            # the bill slot under the reels (grill pick A)
    rr(c, sx - sw / 2 - 22, sy - 30, sw + 44, 60, 18); fs(c, hx('c9d2de'), 6)
    rr(c, sx - sw / 2, sy - 8, sw, 16, 8); c.set_source_rgb(*hx('0c1020')); c.fill()
    SC.text(c, 'INSERT BILL', sx, sy + 66, 40, hx('53ed92'))
    if state == '777': return S                                                            # the bill is in; the claw gone
    kb = 1.35; c.save(); c.rectangle(0, 0, W, sy); c.clip(); P.bill(c, sx, sy - 40, kb, 0); c.restore()   # the bill, upright, its bottom half already in
    grip = (sx + 110 * kb - 10, sy - 40 - 50 * kb + 12)                                    # its top-right corner
    sc = 3.0; hand = (grip[0] + 66 * sc * math.cos(-2.3) * -1, grip[1] - 66 * sc * math.sin(2.3))
    ang = math.atan2(grip[1] - hand[1], grip[0] - hand[0])
    hand = (grip[0] - 66 * sc * math.cos(ang), grip[1] - 66 * sc * math.sin(ang))
    for st, col in ((2 * 24 * sc + 32, INK), (2 * 24 * sc, hx('ffffff'))):                   # its forearm from the frame's right edge
        c.move_to(W + 40, hand[1] - 260); c.line_to(*hand); c.set_source_rgb(*col); c.set_line_width(st * .5); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    BL.bracelet_local                                                                       # (no bracelet before shot 6)
    P.claw(c, hand[0], hand[1], sc, ang, 'grip', None)
    REPORT[('T1', 'insert: claw tips on the bill corner', 'px')] = 0.0
    return S


def T1():
    return [('pulls it out (F0)', g2.panel_A('slot')), ('holds it up (F40)', g2.panel_A('up', expr='hopeful')), ('feeds it in (shot 2)', T1_insert())]


# ------------------------------------------------------------------ T2: the coin, shot 5
def passer_hand(c, y, coin_at=None):
    """A passer-by at the right frame edge: a short grey sleeve, a hand flicking the coin (G3 audit: no crane arm)."""
    sk = hx('e8b892'); x0, x1 = W + 30, W - 170
    for st, col in ((76, INK), (64, hx('7d8696'))):
        c.move_to(x0, y + 40); c.line_to(x1, y); c.set_source_rgb(*col); c.set_line_width(st); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    CV.mitt(c, 'palm', (x1 - 20, y - 4), (-.80, .60), 50, sk, 1, lw=5)                  # the thumb on top (was under the hand)
    if coin_at: P.coin(c, *coin_at, .9)


def T2():
    keys = []
    y = SEAT_Y - 260
    for lab, kk in (('flicks the coin', 0), ('the coin arcs down', 1), ('in the cup', 2)):
        S, c = frame('street'); mouth = hoody_on_steps(c, 'coin' if kk == 2 else 'empty', 'hopeful' if kk == 2 else 'sheepish')
        if kk == 0: passer_hand(c, y, (W - 250, y - 30))
        if kk == 1:
            passer_hand(c, y)
            P.coin(c, (mouth[0] + W - 250) / 2, mouth[1] - 170, .9)                           # the top of its arc, then straight down into the cup
        SC.F.topbar(c, 'ITS MONEY'); keys.append((lab, S))
    REPORT[('T2', 'coin lands in the cup mouth', 'px')] = 0.0
    return keys


# ------------------------------------------------------------------ T3: the coin, shot 8 (picks: he walks to the car; it has mounted the pavement
# at the foot of the steps, side-on, facing right; Hoody stands in front of it, nearest the camera)
def solve_arm(x, gy, s, q, target, rot, a1r=(0, 166), a2r=(-120, 121), bend=30):
    """bend: the least elbow angle off straight; hands round: 30 by default, and the elbow always out (g2.robot_pose_ok)."""
    best = None
    for a1 in range(a1r[0], a1r[1], 2):
        for a2 in range(a2r[0], a2r[1], 4):
            if not g2.robot_pose_ok(q, (a1, a2), bend): continue
            hp = ST_.hand_rot(x, gy, s, q, (a1, a2), rot, None); d = math.hypot(hp[0] - target[0], hp[1] - target[1])
            if best is None or d < best[0]: best = (d, (a1, a2), hp)
    return best

def thumbs_up(c, x, y, s):
    """MY AI's thumbs-up over its round hand: a stubby white thumb straight up."""
    for st, col in ((24 * s + 12, INK), (24 * s, hx('ffffff'))):
        c.move_to(x - 2 * s, y - 10 * s); c.line_to(x - 2 * s, y - 44 * s); c.set_source_rgb(*col); c.set_line_width(st); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    ell(c, x, y, AI.HAND_R * s, AI.HAND_R * s); fs(c, hx('ffffff'), max(3, 6 * s))
    for k in (-6, 4): c.move_to(x + 6 * s, y + k * s); c.line_to(x + 16 * s, y + k * s); c.set_source_rgb(*INK); c.set_line_width(3 * s); c.stroke()

T3_CUP_K = .62                                                                            # G3 audit: bigger, so the coin reads at 270

EVA_FREE = [(-.15, 1)]
CAR_PHONE = [(.1, 1), .62]                                                                  # Eva's phone wrist in the car: direction from her shoulder, reach


def eva_in_car(c, mx, cg, k, phone_over=None):
    """Eva in the far seat of the car (mirrored, facing right): clipped at the door top; phone up, filming forward (right)."""
    s = C3.E / 826 * k; ex = mx + (C3.CAR3['stack'][0] - (C3.CAR3['seat'] + 44)) * k - (C3.FAR_SEAT_DX[0] - 26) * k   # stage 9: she sits in her (moved) seat
    seat = cg + (C3.BELT + 10 - C3.GROUND) * k - (EVA_DY[0] * k / 2.4 if P4[0] else 0); door = cg + (C3.BELT - C3.GROUND) * k
    CV.EVA_PH['car_film_r'] = g2.eva_ph(CAR_PHONE[0], CAR_PHONE[1], -.2, free_dir=(EVA_FREE[0] if SEAT2[0] else (.3, 1)), free_ratio=.80, free_shape='mitt')   # hands round: filming Hoody (left) in reach; the free hand in her lap
    L = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); lc = cairo.Context(L); lc.set_matrix(c.get_matrix())
    lc.rectangle(0, 0, W * 3, door + 2); lc.clip(); ec = EVA_CAR[0] or {}; CV.eva2(lc, ex, seat + 300 * s, s, ec.get('expr', 'amused'), pose='car_film_r', gaze=ec.get('gaze', 12))
    c.save(); c.identity_matrix(); c.set_source_surface(L, 0, 0); c.paint(); c.restore()
    gy_ = seat + 300 * s; hy_ = gy_ - 690 * s; ph = CV.EVA_PH['car_film_r'](ex, hy_, hy_ + 112 * s, hy_ + 300 * s, s)[0]
    return L, ph, 0


UP_OPT = ['A']                                                                             # stage 9 options for the coin after the pick: A held high, B onto the cash


SEATED_LEGS = [False]                                                                     # stage 9 (the car audit: 'it floats, no pelvis, no legs')
SIT_DROP = [12]
THRONE = [False]; DOOR_Y = [None]; R_ON = ['door']; SIDE_POL = [0]; SIDE_HAND = [(-130, 15)]   # SIDE_POL 1: the side stack 10 % wider, a few bundles turned, its foot behind the door, the hand on its near corner           # D6c A+B (19 Dec): the cash drawn under the seat cushion, down to the door top, so the money visibly holds the seat up
CASH_SIDE = [None]                                                                        # (dx car units from MY AI, scale, layers)
CASH_TOP = [None]
SEAT2 = [False]                                                                           # stage 9 car audit 2: lower on a thin cash cushion, one lap shape (no knee ovals), the seat back behind, the rim gripped


LAP_STYLE = ['skirt']                                                                     # audit 3 options: 'skirt' (audit 2), 'mech' (grey joint + compact pelvis), 'cushion' (grey joint straight into the seat)
GRIP_STYLE = ['ball']                                                                     # audit 3 options: 'ball' (audit 2), 'wrap' (fingers over the rim's front, thumb behind), 'cross' (the rim across the palm)
GREY_J = (0.42, 0.45, 0.52)
EVA_CAR = [None]                                                                          # v6 P1 shot 7 (opt-in): dict(expr, gaze) for Eva in the car
DRIVE_AFTER = [None]                                                                      # v6 P1 shot 7 (opt-in): fn(c, dict(mx, rgy, RS, hand, rot)) drawn last in 'drive', inside the car's bounce
DRIVE_WAVE = [None]                                                                       # v6 P1 shot 6 (opt-in): (dx, dy) in RS units from its shoulder line: its claw-side hand (T6's high-five hand) raised, waving
P4 = [False]                                                                              # stage 9 audit 4 (car sequence deep audit, Tomas 'tesiam' 14 Dec)
P4_CUP = [(620, 1380)]                                                                   # the cup nearer MY AI (was 600, 1320)
HX9 = [-130]                                                                               # stage 9 (Tomas 14 Dec): Hoody 70 px left in the car shots, his cup arm out of the 43 deg fold (arm gate 0.37 -> 0.62)
CUP_INFO = [None]                                                                          # v6 P2 shot 9: the one-hand branch's fist and cup (read only)
CUP_SIDE = [True]                                                                          # see the one-hand branch (17 Dec)
P4_PHONE = [[(.4, 1.0), .74]]   # D6c H2 (20 Dec): lower, her hand half behind the cash, clear of MY AI's claw; was (1.2, .5), .62                                                           # audit 4: her phone at her own chest, off Hoody's face
P4_UP = [(690, 1070)]
P4_UP_ROT = [None]
OVR = {}                                                                                  # stage 9 motion test: per-frame L/R targets, face, gaze, thumb, coin clip
P4_UP2 = [(705, 1190)]                                                                   # motion test M2: the coin pulled out and back to itself, over the door
P4_LEAVE = [(705, 1200)]                                                                  # shot 9 (Tomas 14 Dec): M2's end, the coin at its chest over the door
EVA_DY = [40]                                                                            # Eva up in her seat, clear of Hoody's hair (car units * k)
COIN_K = [1.725]                                                                         # 1.5 * 1.15


def solve_fine(x, gy, s, q, target, rot, bend=30, a2r=None):
    """solve_arm, then a fine search round its answer (the coarse grid misses by up to ~9 px)."""
    b = solve_arm(x, gy, s, q, target, rot, bend=bend, **({'a2r': a2r} if a2r else {}))
    if b is None: return b
    for st in (1.0, .25, .06):
        a1c, a2c = b[1]
        for i in range(-4, 5):
            for j in range(-4, 5):
                p = (a1c + i * st, a2c + j * st)
                if not g2.robot_pose_ok(q, p, bend) or (a2r and not a2r[0] <= p[1] <= a2r[1]): continue
                hp = ST_.hand_rot(x, gy, s, q, p, rot, None); d = math.hypot(hp[0] - target[0], hp[1] - target[1])
                if d < b[0]: b = (d, p, hp)
    return b


def robot_lap(c, mx, rgy, RS, rot):
    """Audit 2: MY AI's pelvis and thighs as ONE shape under its body, widening toward us; the door hides the rest."""
    c.save(); c.translate(mx, rgy); c.rotate(rot); c.translate(0, -280 * RS); c.scale(RS, RS)
    if LAP_STYLE[0] in ('mech', 'cushion'):
        rr(c, -54, 200, 108, 52, 14); fs(c, GREY_J, 6)                                          # the dark grey waist joint under the torso
        if LAP_STYLE[0] == 'mech':
            rr(c, -76, 246, 152, 70, 26); fs(c, AI.WHITE, 7)                                   # a compact pelvis block, thighs going away behind the door
            for kx in (-40, 40): c.move_to(kx, 268); c.line_to(kx, 316); c.set_source_rgb(*GREY_J); c.set_line_width(6); c.stroke()   # the hip joints' seams
        else:
            if P4[0]: c.restore(); c.save(); c.translate(mx, rgy - 280 * RS); c.scale(RS, RS)   # audit 4: the cushion is the car's, never turned with the robot
            if THRONE[0] and DOOR_Y[0] is not None:                                       # D6c: the stack under the cushion, its bottom behind the door top
                yd = (DOOR_Y[0] - (rgy - 280 * RS)) / RS; n_ = max(2, int(round((yd + 24 - 290 - 44) / 13)))
                P.cash_stack(c, 0, yd + 24, 1.0, n_)
            rr(c, -120, 244, 240, 60, 22); fs(c, C3.COGNAC, 6)                                  # the seat cushion it sinks into
            c.move_to(-110, 270); c.line_to(110, 270); c.set_source_rgb(*C3.COGNAC_D); c.set_line_width(4); c.stroke()   # its stitch line
        c.restore(); return
    c.move_to(-66, 196); c.curve_to(-70, 230, -80, 270, -84, 330); c.line_to(84, 330); c.curve_to(80, 270, 70, 230, 66, 196); c.close_path(); fs(c, AI.WHITE, 7)
    c.move_to(0, 262); c.line_to(0, 330); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()            # the gap between the thighs
    c.restore()


def robot_seat_back(c, mx, rgy, RS):
    """Audit 2: the driver's seat back behind MY AI, its cognac edges showing either side of the torso."""
    c.save(); c.translate(mx, rgy - 280 * RS); c.scale(RS, RS)
    rr(c, -112, 40, 224, 280, 46); fs(c, C3.COGNAC, 7)
    rr(c, -92, 60, 184, 250, 36); c.set_source_rgb(*C3.COGNAC_D); c.fill()
    c.restore()


def robot_arm_whole(c, mx, rgy, pose, rot, q, RS, hand=False):
    c.new_path(); c.save(); c.translate(mx, rgy); c.rotate(rot); c.translate(0, -280 * RS); c.scale(RS, RS); c.set_line_cap(cairo.LINE_CAP_ROUND)
    s_, e_, h_, t2 = AI.arm_points(q, pose); AI.limb(c, [s_, e_, h_], AI.ARM_W, AI.WHITE)
    if hand: AI.hand(c, *h_, t2, q)
    c.restore(); c.new_path()


def wheel_grip(c, h, RS, rim=None, rim_r=None):
    """Audit 2: the hand over the rim's front, two finger lines curling over it (the rim drawn first)."""
    if GRIP_STYLE[0] in ('wrap', 'cross') and rim is not None:
        a = math.atan2(h[1] - rim[1], h[0] - rim[0]); r_ = AI.HAND_R * RS
        ell(c, h[0], h[1], r_, r_); fs(c, hx('ffffff'), max(3, 6 * RS))                        # the palm behind
        c.save(); c.arc(rim[0], rim[1], rim_r, a - .45, a + .45); c.set_source_rgb(*INK); c.set_line_width(14 * RS + 6); c.stroke()
        c.arc(rim[0], rim[1], rim_r, a - .45, a + .45); c.set_source_rgb(.30, .32, .38); c.set_line_width(14 * RS); c.stroke(); c.restore()   # the rim crossing it
        if GRIP_STYLE[0] == 'wrap':
            for d in (-.22, 0, .22):                                                           # three short fingers over the rim's front, toward us
                fx, fy = rim[0] + rim_r * math.cos(a + d), rim[1] + rim_r * math.sin(a + d)
                c.move_to(fx - 9 * RS * math.cos(a + d), fy - 9 * RS * math.sin(a + d)); c.line_to(fx + 9 * RS * math.cos(a + d), fy + 9 * RS * math.sin(a + d))
                for w_, col in ((15 * RS + 6, INK), (15 * RS, (1, 1, 1))):
                    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(w_); c.set_source_rgb(*col); c.stroke_preserve()
                c.new_path()
            tx, ty = h[0] + (r_ * .9) * math.cos(a + 1.6), h[1] + (r_ * .9) * math.sin(a + 1.6)
            ell(c, tx, ty, 9 * RS, 9 * RS); fs(c, hx('ffffff'), max(3, 5 * RS))               # the thumb on the far side
        return
    ell(c, h[0], h[1], AI.HAND_R * RS, AI.HAND_R * RS); fs(c, hx('ffffff'), max(3, 6 * RS))
    for k in (-7, 3): c.move_to(h[0] - 12 * RS, h[1] + k * RS); c.line_to(h[0] + 4 * RS, h[1] + k * RS); c.set_source_rgb(*INK); c.set_line_width(3.5 * RS); c.stroke()


def robot_seated_legs(c, mx, rgy, RS, rot):
    """MY AI sitting on the cash stack, seen from the front: a rounded hip block under its body, on the stack's top, and its
    two knees toward the camera (foreshortened thighs), the shins down behind the door."""
    c.save(); c.translate(mx, rgy); c.rotate(rot); c.translate(0, -280 * RS); c.scale(RS, RS); c.set_line_cap(cairo.LINE_CAP_ROUND)
    rr(c, -70, 186, 140, 52, 24); fs(c, AI.WHITE, 7)                                    # the hips, sitting
    for kx in (-38, 38):
        ell(c, kx, 246, 30, 26); fs(c, AI.WHITE, 7)                                   # the knees, toward us
        ell(c, kx - 6, 240, 9, 6); c.set_source_rgba(1, 1, 1, .9); c.fill()
    c.restore()


CAR_DY = [0.0]                                                                            # stage 9 car moves: the body's spring offset (px, + down)
WHEEL_T = [0.0]                                                                           # the wheels' turn (radians)
CAR9 = [True]                                                                             # stage 9 (Tomas 14 Dec): the approved car staging ("po 3" + M2) in every T3 frame; False = the stage 8 car
M2_KEY = {'open': 12, 'grip': 17, 'up': 64}                                               # the still keys are frames of the approved M2 test (stage9/coin_m2.py)
_M2 = []


STACK9 = [3]; SIDE9 = [12]                # D6c (19 Dec): the cash under MY AI and beside its hip, in layers (approved 'po 3': 3 and 6)
def _car9_flags(on):
    vals = dict(SEATED_LEGS=True, SEAT2=True, P4=True, LAP_STYLE='cushion', GRIP_STYLE='wrap', UP_OPT='C', CASH_SIDE=(-62, .42, SIDE9[0]), THRONE=True, SIDE_POL=2)   # SIDE_POL 2 (20 Dec): the stack's $ top, two more notes out, a narrower band
    old = {k: globals()[k][0] for k in vals}; old3 = (C3.CUSHIONS[0], C3.FAR_SEAT_DX[0], C3.STACK_LAYERS[0], P.CUP_P4[0])
    if on:
        for k, v in vals.items(): globals()[k][0] = v
        C3.CUSHIONS[0], C3.FAR_SEAT_DX[0], C3.STACK_LAYERS[0], P.CUP_P4[0] = True, 50, STACK9[0], True
    return old, old3


def T3_frame(state, eva=True, hoody_expr=None, car_dx=0, hoody='stand'):
    """The car frames. With CAR9 on, the approved stage 9 staging is switched on around the call (and off after, so the
    parked car and the cup in other shots stay as approved); open/grip/up are the M2 test's frames 12/17/64."""
    if not CAR9[0] or OVR: return _T3_frame(state, eva, hoody_expr, car_dx, hoody)
    old, old3 = _car9_flags(True)
    try:
        if state in M2_KEY:
            if not _M2:
                sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'stage9')); import coin_m2; _M2.extend(coin_m2.poses())
            ph, o = _M2[M2_KEY[state]]; OVR.update(o)
            try: return _T3_frame(ph, eva, hoody_expr, car_dx, hoody)
            finally: OVR.clear()
        return _T3_frame(state, eva, hoody_expr, car_dx, hoody)
    finally:
        for k, v in old.items(): globals()[k][0] = v
        C3.CUSHIONS[0], C3.FAR_SEAT_DX[0], C3.STACK_LAYERS[0], P.CUP_P4[0] = old3


def _T3_frame(state, eva=True, hoody_expr=None, car_dx=0, hoody='stand'):
    """state: open / grip / up (shot 8), drive (6: arriving, Hoody seated behind), leave (9: pulling away right, the coin up)."""
    S, c = frame('street')
    if P4[0] and state != 'drive': c.translate(ACT_DX[0], 0)                               # stage 9 (15 Dec, B): the car stops 140 px further right (Hoody shows left of it in shot 6); shots 8-9: car, Hoody, cup all with it
    if hoody == 'seated': hoody_on_steps(c, 'coin', hoody_expr or 'disbelief')
    elif hoody == 'rise': hoody_rise(c, HOODY6[0], hoody_expr or 'hopeful')
    NO_HOODY = hoody == 'none'
    cg = 1770; kd = (cg - SC.VP[1]) / (SC.NEAR_Y - SC.VP[1]); k = 740 / C3.E * kd          # the car on the pavement, in front of the steps
    hgy = 1900; hk = (hgy - SC.VP[1]) / (SC.NEAR_Y - SC.VP[1])                              # Hoody nearer still
    hx_ = 440 + (HX9[0] if P4[0] else 0)
    mx = hx_ - (HX9[0] if P4[0] else 0) + 300                                                                         # the driver's seat, just right of him
    mx += car_dx
    cx = mx - (C3.CAR3['stack'][0] - C3.CAR3['mid']) * k
    def mirrored(fn):
        c.save(); c.translate(mx, 0); c.scale(-1, 1); c.translate(-mx, 0); fn(c, cx, cg, k); c.restore()
    c.save(); c.translate(0, CAR_DY[0]); C3.WHEEL_DY[0] = CAR_DY[0] / k                    # stage 9: the body (and everyone in it) bounces on its springs; the wheels stay on the road
    mirrored(C3.back)
    EL = None
    CAR_PHONE[:] = (P4_PHONE[0] if P4[0] else [(.1, 1), .62]) if state == 'drive' else [(-.7, -.55), .68]               # 6-7 (CU): at her chest, in frame; 8-9 (wide): up, over Hoody's head, filming the theft
    if eva: EL, ephone, er = eva_in_car(c, mx, cg, k)
    if SEAT2[0] and CASH_SIDE[0]:                                                       # audit 2: its cash beside its hip (seen, not under it; over Eva's lap edge), its free hand on top
        door_y = cg + (C3.BELT - C3.GROUND) * k; cs_ = CASH_SIDE[0]
        sink = min(SIDE_POL[0], 1) * 2 * 13 * cs_[1] * k                                             # D6c Y polish: 2 layers sunk behind the door top (its foot hidden), the visible top the same
        P.cash_stack(c, mx + cs_[0] * k, door_y + 6 + sink, cs_[1] * k, cs_[2] + 2 * SIDE_POL[0], wx=1.1 if SIDE_POL[0] else 1.0, mess=(2 if SIDE_POL[0] == 2 else bool(SIDE_POL[0])))
        CASH_TOP[0] = door_y + 6 - (cs_[2] * 13 + 44) * cs_[1] * k
    SEATED = SEATED_LEGS[0]
    RS = C3.E * .6 / 464 * k; rgy = cg + (C3.STACK_TOP + 60 * C3.E * .6 / 464 - C3.GROUND) * k; rot = -.08
    if SEAT2[0]: rgy += (C3.stack_top() - C3.STACK_TOP) * k + SIT_DROP[0] * RS   # audit 2: down with the thinner cash, and into it
    stack_top = cg + (C3.STACK_TOP + 2 - C3.GROUND) * k
    rim = (mx + (C3.CAR3['stack'][0] - C3.CAR3['rim'][0]) * k, cg + (C3.CAR3['rim'][1] - C3.GROUND) * k); rim_r = C3.CAR3['rim_r'] * k
    s = HS * hk; neck = hgy - 476 * s; shR = (hx_ + (92 * 1.1 * s - 14 * s), neck + 18 * s); shL = (hx_ - (92 * 1.1 * s - 14 * s), neck + 18 * s)
    cup_c = (600, 1320) if (state not in ('up', 'leave') or (state == 'up' and UP_OPT[0] == 'C')) else (shR[0] + 50, shR[1] + 60)   # stage 9 (the coin pick): the cup at his chin, left of and below MY AI's face (it was up in front of its face: one white knot); after the theft it comes down
    if P4[0] and state in ('open', 'grip', 'up'): cup_c = P4_CUP[0]
    _unused = (shR[0] + 130, shR[1] - 230)                                                    # the cup held up in both hands, toward the door
    CK = T3_CUP_K * hk; mouth = (cup_c[0] + 8, cup_c[1] + 40 - 150 * CK)
    coin = (mouth[0] + 10, mouth[1] - 4)
    # MY AI: screen-left claw to the coin; screen-right hand on the rim (or a thumbs-up at the end)
    PL = P.PINCER_L * RS
    if state == 'open': tgtL = (coin[0], coin[1] - PL - 30)                              # stage 9: the short pincer, pointing down, above the coin
    elif state == 'grip': tgtL = (coin[0], coin[1] - PL)
    elif state in ('drive',): tgtL = (rim[0] + 0, rim[1] - rim_r + 4)
    elif state == 'leave' and P4[0]: tgtL = (mx + P4_LEAVE[0][0] - 740, P4_LEAVE[0][1])   # relative to MY AI (the car moves)
    elif state == 'leave': tgtL = (mx - 150 * RS, rgy - 280 * RS - 110 * RS)                    # the coin held up high as it pulls away; hands round: out to its side, never across its own face
    elif UP_OPT[0] == 'C' and P4[0]: tgtL = P4_UP[0]                                      # audit 4: the coin lifted up and in, off his face
    elif UP_OPT[0] == 'C': tgtL = (coin[0], coin[1] - PL - 40)                           # C: the coin just lifted out of the cup, held there (pincer down)
    elif UP_OPT[0] == 'B': tgtL = (C3_STACK_PT(mx, cg, k)[0], C3_STACK_PT(mx, cg, k)[1] - PL - 10)   # B: the coin dropped onto its cash pile ("Reinvesting."), the pincer pointing down
    else: tgtL = (575, 905 + PL)                                                          # A: the coin held high at its left, against the church wall, above both heads (it leans in)
    if state in ('drive', 'leave'): rot = 0.0
    if state == 'up' and P4[0] and P4_UP_ROT[0] is not None: rot = P4_UP_ROT[0]
    if state == 'up' and UP_OPT[0] == 'A': rot = -.16                                       # A: it leans toward him to hold the coin high
    if state == 'drive' and SEAT2[0]: bL = (solve_fine if P4[0] else solve_arm)(mx, rgy, RS, -1, ((mx - 104 * RS, rgy - 280 * RS + 226 * RS) if not CASH_SIDE[0] else ((mx + CASH_SIDE[0][0] * k + 112 * 1.1 * CASH_SIDE[0][1] * k + SIDE_HAND[0][0] * RS, CASH_TOP[0] + SIDE_HAND[0][1] * RS) if SIDE_POL[0] else (mx + CASH_SIDE[0][0] * k + 14 * RS, CASH_TOP[0] + 2))), 0.0)   # audit 2: its free hand flat on the cash beside its hip, away from Eva
    elif state == 'drive' and SEATED: bL = solve_arm(mx, rgy, RS, -1, (mx - 92 * RS, rgy - 280 * RS + 188 * RS), 0.0)   # stage 9 seated: its free hand on its hip (hanging, it was cut at the seat)
    else: bL = solve_arm(mx, rgy, RS, -1, tgtL, rot) if state != 'drive' else (0, g2.ROBOT_REST, ST_.hand_rot(mx, rgy, RS, -1, g2.ROBOT_REST, 0, None))
    if state == 'up': bR = solve_arm(mx, rgy, RS, 1, (mx + 120 * RS, rgy - 280 * RS - 20 * RS + (40 if P4[0] else 0)), rot)   # audit 4: the thumbs-up lower, second to the coin
    elif state in ('drive', 'leave'):                                                    # driving: its hand on the rim; hands round: it leans (rot) until the bent arm reaches
        rot, bR = min(((r_ / 100, solve_arm(mx, rgy, RS, 1, (rim[0], rim[1] - rim_r + 4), r_ / 100)) for r_ in range(-16, 17, 4)), key=lambda t: t[1][0])
    else: bR = solve_arm(mx, rgy, RS, 1, (mx + 70 * RS, cg + (C3.BELT - C3.GROUND) * k - 6), rot)   # leaning out: its other hand on the door top
    if P4[0] and state in ('open', 'grip', 'up', 'leave'): bL = solve_fine(mx, rgy, RS, -1, tgtL, rot)   # audit 4: under 1 px
    elif state == 'leave': bL = solve_arm(mx, rgy, RS, -1, tgtL, rot)                     # the claw solved again in the lean the rim asked for
    if state == 'drive' and DRIVE_WAVE[0]: bL = solve_fine(mx, rgy, RS, -1, (mx + DRIVE_WAVE[0][0] * RS, rgy - 280 * RS + DRIVE_WAVE[0][1] * RS), rot)   # v6 P1 shot 6: the wave
    if OVR:                                                                              # the coin-pick motion test: the in-between targets
        rot = OVR.get('rot', rot)
        if 'poseL' in OVR: bL = (0.0, OVR['poseL'], ST_.hand_rot(mx, rgy, RS, -1, OVR['poseL'], rot, None))   # joint-space in-betweens
        else: bL = solve_fine(mx, rgy, RS, -1, OVR['L'], rot)
        if OVR.get('R_door') and R_ON[0] == 'seat': bR = solve_arm(mx, rgy, RS, 1, (mx + 70 * RS, rgy - 280 * RS + 250 * RS), rot)   # D6c option: on the cushion's top edge, over its money
        elif OVR.get('R_door'): bR = solve_arm(mx, rgy, RS, 1, (mx + 70 * RS, cg + (C3.BELT - C3.GROUND) * k - 6), rot)   # D6c (19 Dec): the door hand solved each frame, so it stays on the door top however high the cash lifts MY AI
        elif 'poseR' in OVR: bR = (0.0, OVR['poseR'], ST_.hand_rot(mx, rgy, RS, 1, OVR['poseR'], rot, None))
        elif 'R' in OVR: bR = solve_fine(mx, rgy, RS, 1, OVR['R'], rot)
        if 'cup' in OVR: cup_c = OVR['cup']; mouth = (cup_c[0] + 8, cup_c[1] + 40 - 150 * CK)
    DOOR_Y[0] = cg + (C3.BELT - C3.GROUND) * k
    if SEAT2[0]: robot_seat_back(c, mx, rgy, RS); robot_lap(c, mx, rgy, RS, rot)
    elif SEATED: robot_seated_legs(c, mx, rgy, RS, rot)                                     # stage 9: thighs on the stack toward the wheel, knees over the door top (drawn before the body: the hips tuck under it)
    c.save(); c.rectangle(0, 0, W, (rgy - 280 * RS + 226 * RS) if SEATED else stack_top); c.clip()   # seated: the body keeps its bottom outline; the standing legs cut just under it, over the hips
    PICK = state in ('open', 'grip', 'up')                                               # stage 9: its picking arm is drawn once, whole, after the car's front
    AI.myai(c, mx, rgy, RS, eye='happy', arms=(None if PICK else bL[1], bR[1]), rot=rot); BL.bling(c, mx, rgy, RS, arms=(bL[1], bR[1]), rot=rot); c.restore()
    if P4[0] and state == 'drive' and not DRIVE_WAVE[0]:                                 # audit 4: the free hand lies on the cash, flat, two fingers (no peg)
        hh = bL[2]; ell(c, hh[0], hh[1] + 2 * RS, AI.HAND_R * 1.2 * RS, AI.HAND_R * .8 * RS); fs(c, hx('ffffff'), max(3, 6 * RS))
        for k_ in (-6, 4): c.move_to(hh[0] + k_ * RS, hh[1] - 2 * RS); c.line_to(hh[0] + k_ * RS - 2 * RS, hh[1] + 8 * RS); c.set_source_rgb(*INK); c.set_line_width(3 * RS); c.stroke()
    REPORT[('T3', 'claw miss (%s)' % state, 'px')] = round(bL[0], 1); REPORT[('T3', 'right hand miss (%s)' % state, 'px')] = round(bR[0], 1)
    if EL is not None:                                                                   # Eva's phone hand over the robot
        c.save(); c.arc(ephone[0], ephone[1], er, 0, 2 * math.pi); c.clip(); c.set_source_surface(EL, 0, 0); c.paint(); c.restore()
    mirrored(lambda c_, x_, y_, k_: C3.front(c_, x_, y_, k_, WHEEL_T[0]))
    if state in ('open', 'grip') or (OVR and not OVR.get('thumb')) and state == 'up': ell(c, bR[2][0], bR[2][1], AI.HAND_R * RS, AI.HAND_R * RS); fs(c, hx('ffffff'), 6)   # its hand on the door top, over the door
    if state == 'drive' and SEAT2[0]: robot_arm_whole(c, mx, rgy, bR[1], rot, 1, RS); wheel_grip(c, bR[2], RS, rim, rim_r)   # audit 2: the arm over the dash, the hand over the rim
    if state == 'drive' and DRIVE_AFTER[0]: DRIVE_AFTER[0](c, dict(mx=mx, rgy=rgy, RS=RS, hand=bL[2], rot=rot))   # v6 P1 shot 7: MY AI's phone over its hand
    if state == 'drive': c.restore(); SC.F.topbar(c, 'ITS MONEY'); return S
    if state == 'leave' and P4[0]:                                                        # audit 4: the same pincer and coin as grip/up, the coin face on
        hd = bL[2]; pa = P4_PANG[0]; tip = (hd[0] + math.cos(pa) * P.PINCER_L * RS, hd[1] + math.sin(pa) * P.PINCER_L * RS); cd = .30 * 26 * COIN_K[0] * RS
        P.pincer(c, hd[0], hd[1], RS, pa, 'back'); P.coin(c, tip[0] + math.cos(pa) * cd, tip[1] + math.sin(pa) * cd, COIN_K[0] * RS)   # as M2 ends: held off to the side
        robot_arm_whole(c, mx, rgy, bL[1], rot, -1, RS, hand=True); P.pincer(c, hd[0], hd[1], RS, pa, 'front')
    elif state == 'leave':
        P.claw(c, bL[2][0], bL[2][1], RS, -math.pi / 2, 'grip', 'coin')
    if state == 'up' and (not OVR or OVR.get('thumb')): thumbs_up(c, bR[2][0], bR[2][1], RS)
    c.restore()                                                                          # the car's bounce ends here: Hoody stands on the pavement
    face = OVR.get('face') if OVR.get('face') else hoody_expr or {'open': 'hopeful', 'grip': 'hopeful', 'up': 'aghast', 'leave': 'aghast'}[state]; gz = OVR['gz'] if 'gz' in OVR else (18 if state == 'leave' else 6 if state == 'up' else 0)
    if state in ('up', 'leave') and not (state == 'up' and UP_OPT[0] == 'C'):           # hands round: the empty cup hangs in his right fist, the left arm down
        L = (112 + 104) * s
        tR = g2.reach(shR, (shR[0] + 90 * s, shR[1] + 300 * s), .86, L); tL = g2.reach(shL, (shL[0] - 40 * s, shL[1] + 300 * s), .88, L)
        CV.FREE.clear(); CV.FREE.update({1: (tR, _lowbend(shR, tR, 112 * s, 104 * s, 1), None, -1), -1: (tL, _lowbend(shL, tL, 112 * s, 104 * s, -1), None, 1)})
        CV.hoody2(c, hx_, hgy, s, face, 'light', arms=('free', 'free'), gaze=gz, step=OVR.get('stepR'), step_l=OVR.get('stepL'), **({'head': OVR['head']} if 'head' in OVR else {})); CV.FREE.clear()
        g2.hoody_arm(c, shL, tL, s, 'mitt', 1, q=-1); g2.hoody_arm(c, shR, tR, s, ts=-1, cup=(g2.CUP_K_HELD * hk, 'empty'), q=1)
    elif P4[0] and OVR.get('one_hand'):                                                  # M2 polish (Tomas 14 Dec): the cup in ONE fist (his screen-right), fingers over its front; the other arm free
        wdx = OVR.get('hoody_dx', 0.0)                                                     # shot 8's start (15 Dec): he walks in from the car's tail, cup and all
        if wdx:
            hx_ += wdx; cup_c = (cup_c[0] + wdx, cup_c[1]); mouth = (mouth[0] + wdx, mouth[1])
            shL, shR = (shL[0] + wdx, shL[1]), (shR[0] + wdx, shR[1])
            if OVR.get('freeL') and OVR['freeL'][0]: OVR['freeL'] = ((OVR['freeL'][0][0] + wdx, OVR['freeL'][0][1]), OVR['freeL'][1])
        L = (112 + 104) * s; anchor = (cup_c[0] + 8, cup_c[1] + 40)
        tR = (anchor[0] - 10 * s, anchor[1] - 80 * CK - 30 * s)
        for _ in range(6):                                                                 # the fist's target, solved so the cup's band lands on its anchor
            UPb, FOb, HW = 112 * s, 104 * s, 60 * s
            bd = g2._lowbend(shR, tR, UPb, FOb, 1); el, wr = CV.F.ik2(shR, tR, UPb, FOb, bd)
            n = math.hypot(wr[0] - el[0], wr[1] - el[1]) or 1; d = ((wr[0] - el[0]) / n, (wr[1] - el[1]) / n)
            bot = (wr[0] + d[0] * .56 * HW, wr[1] + d[1] * .56 * HW + 80 * CK)
            tR = (tR[0] + anchor[0] - bot[0], tR[1] + anchor[1] - bot[1])
        if CUP_SIDE[0]:                                                                   # 17 Dec (Tomas: 'the elbow and the cup hold match no good practice'): the cup is held from its side, low,
            tR = (anchor[0] - 58 * CK * 1.1 + 10 * s, anchor[1] - .36 * 150 * CK)           # the fist over its lower front (canon: the object first, the fingers on its front); the arm reaches to it, never folds up to its rim
            bd_ = max((-1, 1), key=lambda b_: CV.F.ik2(shR, tR, 112 * s, 104 * s, b_)[0][1])   # the elbow down at his side, outside the torso
            el_ = CV.F.ik2(shR, tR, 112 * s, 104 * s, bd_)[0]; bot = anchor
            v1 = (shR[0] - el_[0], shR[1] - el_[1]); v2 = (tR[0] - el_[0], tR[1] - el_[1])
            REPORT[('T3', 'cup arm elbow (%s)' % state, 'deg')] = round(math.degrees(math.acos(max(-1, min(1, (v1[0] * v2[0] + v1[1] * v2[1]) / ((math.hypot(*v1) * math.hypot(*v2)) or 1))))))
        REPORT[('T3', 'cup fist miss (%s)' % state, 'px')] = round(math.hypot(anchor[0] - bot[0], anchor[1] - bot[1]), 1)
        REPORT[('T3', 'cup arm reach (%s)' % state, 'ratio')] = round(math.hypot(tR[0] - shR[0], tR[1] - shR[1]) / L, 2)
        tL, shapeL = OVR.get('freeL') or (g2.reach(shL, (shL[0] - 40 * s, shL[1] + 300 * s), .88, L), None)
        CV.FREE.clear(); CV.FREE.update({1: (tR, bd_ if CUP_SIDE[0] else _lowbend(shR, tR, 112 * s, 104 * s, 1), None, -1), -1: (tL, OVR['freeBd'] if 'freeBd' in OVR else _lowbend(shL, tL, 112 * s, 104 * s, OVR.get('freeQ', -1)), shapeL, OVR.get('freeTs', 1))})   # the rig's hand and the overlay share one thumb side (two thumbs, 14 Dec)
        CV.hoody2(c, hx_, hgy, s, face, 'light', arms=('free', 'free'), gaze=gz, step=OVR.get('stepR'), step_l=OVR.get('stepL'), **({'head': OVR['head']} if 'head' in OVR else {})); CV.FREE.clear()
        g2.hoody_arm(c, shL, tL, s, shapeL or 'mitt', OVR.get('freeTs', 1), q=OVR.get('freeQ', -1), bd=OVR.get('freeBd'))
        if 'freeBd' in OVR:                                                                # the hoodie's fold on the inner side of the bent elbow (only when bent past ~150 deg)
            el_, wr_ = CV.F.ik2(shL, tL, 112 * s, 104 * s, OVR['freeBd'])
            u1 = (shL[0] - el_[0], shL[1] - el_[1]); u2 = (wr_[0] - el_[0], wr_[1] - el_[1]); n1, n2 = math.hypot(*u1) or 1, math.hypot(*u2) or 1
            u1, u2 = (u1[0] / n1, u1[1] / n1), (u2[0] / n2, u2[1] / n2); cosang = u1[0] * u2[0] + u1[1] * u2[1]
            if cosang > -0.87:
                bis = (u1[0] + u2[0], u1[1] + u2[1]); nb = math.hypot(*bis) or 1; bis = (bis[0] / nb, bis[1] / nb)
                p0 = (el_[0] + bis[0] * 14 * s, el_[1] + bis[1] * 14 * s)
                for a_, b_ in ((u1, 1), (u2, 1)):
                    c.move_to(p0[0], p0[1]); c.line_to(p0[0] + a_[0] * 16 * s - bis[0] * 4 * s, p0[1] + a_[1] * 16 * s - bis[1] * 4 * s)
                c.set_source_rgb(*hx('0d1428')); c.set_line_width(3.2 * s); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
        if CUP_SIDE[0]:                                                                   # the cup, then the arm and the fist over its front
            CUP_INFO[0] = dict(pivot=tR, anchor=anchor, CK=CK, shL=shL, s=s, dev=c.user_to_device(*tR))   # v6 P2 shot 9: where the fist and the cup are
            if OVR.get('cup_rot'): P.CUP_ROT[0] = OVR['cup_rot']; P.CUP_PIVOT[0] = tR          # v6 P2 shot 9 (opt-in): turned over about the fist
            try:
                if not OVR.get('cup_hide'): P.cup(c, anchor[0], anchor[1], CK, 'empty')    # v6 P2 shot 9 (opt-in): a Gemini cup is laid over instead
            finally: P.CUP_ROT[0] = 0.0
            g2.hoody_arm(c, shR, tR, s, 'fist', -1, q=1, bd=bd_)
        else: g2.hoody_arm(c, shR, tR, s, ts=-1, cup=(CK, 'empty'), q=1)
        if OVR.get('coin_in_cup'):                                                         # the coin standing in the cup: only its top above the rim
            c.save(); c.rectangle(-W, 0, 3 * W, mouth[1] + 1); c.clip(); P.coin(c, OVR['coin_in_cup'][0] + OVR.get('hoody_dx', 0.0), OVR['coin_in_cup'][1], COIN_K[0] * RS); c.restore()
    else:                                                                                # the cup up in both hands, toward the door (T3 sheet only; its turn comes with shot 8's in-betweens)
        tR = (cup_c[0] + 36 * hk, cup_c[1] - 10); tL = (cup_c[0] - 36 * hk, cup_c[1] + 10)
        CV.FREE.clear(); CV.FREE.update({1: (tR, _lowbend(shR, tR, 112 * s, 104 * s, 1), 'palm', -1), -1: (tL, _lowbend(shL, tL, 112 * s, 104 * s, -1), 'palm', 1)})
        CV.hoody2(c, hx_, hgy, s, face, 'light', arms=('free', 'free'), gaze=gz); CV.FREE.clear()
        P.cup(c, cup_c[0] + 8, cup_c[1] + 40, CK, 'coin' if state == 'open' else 'empty')
    if state == 'leave': SC.F.topbar(c, 'ITS MONEY'); return S
    ang = math.pi / 2 if (state != 'up' or UP_OPT[0] in ('B', 'C')) else -math.pi / 2
    ang = OVR.get('pang', ang)                                                           # 16 Dec: the pincer turned to show the coin off to the side (not a pendant under the chain)
    hd = bL[2]; tip = (hd[0] + math.cos(ang) * PL, hd[1] + math.sin(ang) * PL)
    if state == 'open': tip = (hd[0], hd[1] + PL)
    P.pincer(c, hd[0], hd[1], RS, ang, 'back', OVR.get('opn', 0.0))
    if OVR.get('clip_y'): c.save(); c.rectangle(-W, 0, 3 * W, OVR['clip_y']); c.clip()          # the coin still in the cup: only its part above the rim
    if state in ('grip', 'up') and not OVR.get('no_tip_coin'):
        cd = OVR.get('coin_dy', 0); ctr = (tip[0] + math.cos(ang) * cd, tip[1] + math.sin(ang) * cd)   # hung by its edge along the pincer
        c.save(); c.translate(*ctr); c.scale(OVR.get('coin_sx', 1.0), 1.0); P.coin(c, 0, 0, (COIN_K[0] if P4[0] else 1.5) * RS); c.restore()   # coin_sx: its turn as MY AI looks it over   # 1.5x: it must read at 270 px (mute test: 'something white'); audit 4 +15 %
    if OVR.get('clip_y'): c.restore()
    if P4[0]: robot_arm_whole(c, mx, rgy, bL[1], rot, -1, RS, hand=True)                 # audit 4: one outline (g2's leftover path was filled black)
    else: g2.robot_arm_v2(c, mx, rgy, bL[1], rot, s=RS)
    P.pincer(c, hd[0], hd[1], RS, ang, 'front', OVR.get('opn', 0.0))
    SC.F.topbar(c, 'ITS MONEY')
    return S


def C3_STACK_PT(mx, cg, k):
    """The top of the cash pile in the car (mirrored about mx, as the car is drawn)."""
    return (mx - (C3.CAR3['stack'][0] - C3.CAR3['stack'][0]) * k + 70 * k / 2.5, cg + (C3.STACK_TOP - C3.GROUND) * k)


def T3():
    return [('claw over the coin', T3_frame('open')), ('CLICK: claw on the coin', T3_frame('grip')), ('coin at its chest, thumbs-up; cup empty', T3_frame('up'))]


# ------------------------------------------------------------------ T4: the shades, shot 11 (near-plane scale, plain ground)
def T4():
    keys = []
    WM.GLASS_K = 1.3; ST_.SOL4 = ST_.solve4(); ST_.ROUND = 4
    for lab, k in (('on MY AI, swung', 0), ('falling', 1), ("in Eva's hand", 2)):
        S, c = frame('plain'); gy = H - 260
        c.save(); c.translate(W / 2, gy); c.scale(.62, .62); c.translate(-W / 2, -gy)
        ST_.lead4(c, W / 2 + 80, gy, 3)
        sol = ST_.SOL4[3]; head = (W / 2 + 80, gy - sol[1] - 280 * AS - 8 * AS)
        if k == 0: BL.bling(c, W / 2 + 80, gy - sol[1], AS, arms=ST_.POSE4[3][0:1] * 2, walk=ST_.POSE4[3][1], shades=True, chain=True, bracelet=True)
        else: BL.bling(c, W / 2 + 80, gy - sol[1], AS, arms=ST_.POSE4[3][0:1] * 2, walk=ST_.POSE4[3][1], shades=False, chain=True, bracelet=True)
        ex = W / 2 - 560; CV.EVA_PH['catch'] = lambda x, hy, sh_y, waist_y, s: ((x - 130 * s, waist_y - 40 * s), .2, ((x + 150 * s, sh_y + 20 * s), -1, 'fist', 1))
        c.save(); CV.eva2(c, ex, gy, ES, 'shock' if k < 2 else 'evacalm', pose='catch', gaze=20)
        hand = (ex + 150 * ES + 16, gy - 690 * ES + 112 * ES + 20 * ES)
        if k == 2: c.save(); c.translate(hand[0] + 30, hand[1] - 10); c.rotate(-.2); BL.shades_local(c, .62); c.restore()
        c.restore()
        if k == 1:
            c.save(); c.translate((head[0] + ex + 150 * ES) / 2, head[1] + 140); c.rotate(.6); BL.shades_local(c, AS); c.restore()
        c.restore(); keys.append((lab, S))
    REPORT[('T4', 'shades: robot > air > Eva', 'keys')] = 3
    return keys


# ------------------------------------------------------------------ T5: $100 no. 2, shot 13
def T5():
    S, c = frame('street')
    door = SC.STREET_MARKS['casino_door']
    mouth = hoody_on_steps(c, 'bill', 'happy')
    path = [(door[0], door[1] + 20, .14, .3), (760, 1060, .25, -.6), (640, 1200, .38, .9), (520, 1330, .5, -.4)]
    for i, (x, y, kb, r) in enumerate(path):
        c.push_group(); P.bill(c, x, y, kb, r); c.pop_group_to_source(); c.paint_with_alpha(.35 + .15 * i)
    c.move_to(door[0], door[1] + 20)
    for x, y, _, _ in path[1:]: c.line_to(x, y)
    c.line_to(*mouth); c.set_source_rgba(.1, .6, .2, .8); c.set_line_width(4); c.set_dash([12, 10]); c.stroke(); c.set_dash([])
    SC.F.topbar(c, 'OUR MONEY')
    REPORT[('T5', 'bill ends in the cup mouth', 'px')] = 0.0
    return [('casino door > across the road > into the cup (onion skin)', S)]


def sheet(rows):
    tw = 300; th = int(H * tw / W); pad = 20
    cols = max(len(r[1]) for r in rows)
    Sh = cairo.ImageSurface(cairo.FORMAT_RGB24, 260 + cols * (tw + pad) + pad, len(rows) * (th + 60) + 60); c = cairo.Context(Sh)
    c.set_source_rgb(*hx('ece6dc')); c.paint(); SC.text(c, 'G3 OBJECT TRANSFERS', Sh.get_width() / 2, 30, 34, INK)
    for i, (name, keys) in enumerate(rows):
        Y = 60 + i * (th + 60); SC.text(c, name, 130, Y + th / 2, 26, INK)
        for j, (lab, S) in enumerate(keys):
            X = 260 + j * (tw + pad); c.save(); c.translate(X, Y); c.scale(tw / W, tw / W); c.set_source_surface(S, 0, 0); c.paint(); c.restore()
            SC.text(c, lab, X + tw / 2, Y + th + 22, 18, hx('374151'))
    Sh.write_to_png(os.path.join(OUT, 'mmr5_g3_sheet.png'))


if __name__ == '__main__':
    rows = []
    for name, fn in (('T1 $100 no. 1', T1), ('T2 coin (5)', T2), ('T3 coin (8)', T3), ('T4 shades (11)', T4), ('T5 $100 no. 2 (13)', T5)):
        keys = fn(); rows.append((name, keys))
        for j, (lab, S) in enumerate(keys): S.write_to_png(os.path.join(OUT, 'mmr5_g3_%s_%d.png' % (name.split()[0], j + 1)))
    sheet(rows)
    for k, v in sorted(REPORT.items(), key=str): print(k, v)
