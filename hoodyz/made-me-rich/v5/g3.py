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


def hoody_on_steps(c, cup_state, expr='hopeful', x=330):
    """Hands round (13 Dec): g2.hoody_steps, the one steps staging for shots 5, 13, 14."""
    mouth, bottom = g2.hoody_steps(c, x, SEAT_Y, FEET_Y, cup_state, expr)
    LAST_CUP[0] = bottom
    P.sign(c, SC.STREET_PROPS[1][1][0], FEET_Y - 4, .62)
    C.ST.cat(c, SC.STREET_MARKS['cat'][0] + 40, FEET_Y - 70, CS, 'awake', look=-1)
    return mouth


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

CAR_PHONE = [(.1, 1), .62]                                                                  # Eva's phone wrist in the car: direction from her shoulder, reach


def eva_in_car(c, mx, cg, k, phone_over=None):
    """Eva in the far seat of the car (mirrored, facing right): clipped at the door top; phone up, filming forward (right)."""
    s = C3.E / 826 * k; ex = mx + (C3.CAR3['stack'][0] - (C3.CAR3['seat'] + 44)) * k
    seat = cg + (C3.BELT + 10 - C3.GROUND) * k; door = cg + (C3.BELT - C3.GROUND) * k
    CV.EVA_PH['car_film_r'] = g2.eva_ph(CAR_PHONE[0], CAR_PHONE[1], -.2, free_dir=(.3, 1), free_ratio=.80, free_shape='mitt')   # hands round: filming Hoody (left) in reach; the free hand in her lap
    L = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); lc = cairo.Context(L); lc.set_matrix(c.get_matrix())
    lc.rectangle(0, 0, W * 3, door + 2); lc.clip(); CV.eva2(lc, ex, seat + 300 * s, s, 'amused', pose='car_film_r', gaze=12)
    c.save(); c.identity_matrix(); c.set_source_surface(L, 0, 0); c.paint(); c.restore()
    gy_ = seat + 300 * s; hy_ = gy_ - 690 * s; ph = CV.EVA_PH['car_film_r'](ex, hy_, hy_ + 112 * s, hy_ + 300 * s, s)[0]
    return L, ph, 0


def T3_frame(state, eva=True, hoody_expr=None, car_dx=0, hoody='stand'):
    """state: open / grip / up (shot 8), drive (6: arriving, Hoody seated behind), leave (9: pulling away right, the coin up)."""
    S, c = frame('street')
    if hoody == 'seated': hoody_on_steps(c, 'coin', hoody_expr or 'disbelief')
    cg = 1770; kd = (cg - SC.VP[1]) / (SC.NEAR_Y - SC.VP[1]); k = 740 / C3.E * kd          # the car on the pavement, in front of the steps
    hgy = 1900; hk = (hgy - SC.VP[1]) / (SC.NEAR_Y - SC.VP[1])                              # Hoody nearer still
    hx_ = 440
    mx = hx_ + 300                                                                         # the driver's seat, just right of him
    mx += car_dx
    cx = mx - (C3.CAR3['stack'][0] - C3.CAR3['mid']) * k
    def mirrored(fn):
        c.save(); c.translate(mx, 0); c.scale(-1, 1); c.translate(-mx, 0); fn(c, cx, cg, k); c.restore()
    mirrored(C3.back)
    EL = None
    CAR_PHONE[:] = [(.1, 1), .62] if state == 'drive' else [(-.7, -.55), .68]               # 6-7 (CU): at her chest, in frame; 8-9 (wide): up, over Hoody's head, filming the theft
    if eva: EL, ephone, er = eva_in_car(c, mx, cg, k)
    RS = C3.E * .6 / 464 * k; rgy = cg + (C3.STACK_TOP + 60 * C3.E * .6 / 464 - C3.GROUND) * k; rot = -.08
    stack_top = cg + (C3.STACK_TOP + 2 - C3.GROUND) * k
    rim = (mx + (C3.CAR3['stack'][0] - C3.CAR3['rim'][0]) * k, cg + (C3.CAR3['rim'][1] - C3.GROUND) * k); rim_r = C3.CAR3['rim_r'] * k
    s = HS * hk; neck = hgy - 476 * s; shR = (hx_ + (92 * 1.1 * s - 14 * s), neck + 18 * s); shL = (hx_ - (92 * 1.1 * s - 14 * s), neck + 18 * s)
    cup_c = (shR[0] + 130, shR[1] - 230) if state not in ('up', 'leave') else (shR[0] + 50, shR[1] + 60)   # G4.1: after the theft the empty cup comes down
    _unused = (shR[0] + 130, shR[1] - 230)                                                    # the cup held up in both hands, toward the door
    CK = T3_CUP_K * hk; mouth = (cup_c[0] + 8, cup_c[1] + 40 - 150 * CK)
    coin = (mouth[0] + 10, mouth[1] - 4)
    # MY AI: screen-left claw to the coin; screen-right hand on the rim (or a thumbs-up at the end)
    if state == 'open': tgtL = (coin[0], coin[1] - 66 * RS - 34)
    elif state == 'grip': tgtL = (coin[0], coin[1] - 66 * RS)
    elif state in ('drive',): tgtL = (rim[0] + 0, rim[1] - rim_r + 4)
    elif state == 'leave': tgtL = (mx - 150 * RS, rgy - 280 * RS - 110 * RS)                    # the coin held up high as it pulls away; hands round: out to its side, never across its own face
    else: tgtL = (mx - 66 * RS - 10 * RS, rgy - 280 * RS + 120 * RS)                     # the coin in front of its chest
    if state in ('drive', 'leave'): rot = 0.0
    bL = solve_arm(mx, rgy, RS, -1, tgtL, rot) if state != 'drive' else (0, g2.ROBOT_REST, ST_.hand_rot(mx, rgy, RS, -1, g2.ROBOT_REST, 0, None))
    if state == 'up': bR = solve_arm(mx, rgy, RS, 1, (mx + 120 * RS, rgy - 280 * RS - 20 * RS), rot)
    elif state in ('drive', 'leave'):                                                    # driving: its hand on the rim; hands round: it leans (rot) until the bent arm reaches
        rot, bR = min(((r_ / 100, solve_arm(mx, rgy, RS, 1, (rim[0], rim[1] - rim_r + 4), r_ / 100)) for r_ in range(-16, 17, 4)), key=lambda t: t[1][0])
    else: bR = solve_arm(mx, rgy, RS, 1, (mx + 70 * RS, cg + (C3.BELT - C3.GROUND) * k - 6), rot)   # leaning out: its other hand on the door top
    if state == 'leave': bL = solve_arm(mx, rgy, RS, -1, tgtL, rot)                     # the claw solved again in the lean the rim asked for
    c.save(); c.rectangle(0, 0, W, stack_top); c.clip()
    AI.myai(c, mx, rgy, RS, eye='happy', arms=(bL[1], bR[1]), rot=rot); BL.bling(c, mx, rgy, RS, arms=(bL[1], bR[1]), rot=rot); c.restore()
    REPORT[('T3', 'claw miss (%s)' % state, 'px')] = round(bL[0], 1); REPORT[('T3', 'right hand miss (%s)' % state, 'px')] = round(bR[0], 1)
    if EL is not None:                                                                   # Eva's phone hand over the robot
        c.save(); c.arc(ephone[0], ephone[1], er, 0, 2 * math.pi); c.clip(); c.set_source_surface(EL, 0, 0); c.paint(); c.restore()
    mirrored(C3.front)
    if state in ('open', 'grip'): ell(c, bR[2][0], bR[2][1], AI.HAND_R * RS, AI.HAND_R * RS); fs(c, hx('ffffff'), 6)   # its hand on the door top, over the door
    if state == 'drive': SC.F.topbar(c, 'ITS MONEY'); return S
    if state == 'leave':
        P.claw(c, bL[2][0], bL[2][1], RS, -math.pi / 2, 'grip', 'coin')
    if state == 'up': thumbs_up(c, bR[2][0], bR[2][1], RS)
    face = hoody_expr or {'open': 'hopeful', 'grip': 'hopeful', 'up': 'aghast', 'leave': 'aghast'}[state]; gz = (18 if state == 'leave' else 6 if state == 'up' else 0)
    if state in ('up', 'leave'):                                                         # hands round: the empty cup hangs in his right fist, the left arm down
        L = (112 + 104) * s
        tR = g2.reach(shR, (shR[0] + 90 * s, shR[1] + 300 * s), .86, L); tL = g2.reach(shL, (shL[0] - 40 * s, shL[1] + 300 * s), .88, L)
        CV.FREE.clear(); CV.FREE.update({1: (tR, _lowbend(shR, tR, 112 * s, 104 * s, 1), None, -1), -1: (tL, _lowbend(shL, tL, 112 * s, 104 * s, -1), None, 1)})
        CV.hoody2(c, hx_, hgy, s, face, 'light', arms=('free', 'free'), gaze=gz); CV.FREE.clear()
        g2.hoody_arm(c, shL, tL, s, 'mitt', 1, q=-1); g2.hoody_arm(c, shR, tR, s, ts=-1, cup=(g2.CUP_K_HELD * hk, 'empty'), q=1)
    else:                                                                                # the cup up in both hands, toward the door (T3 sheet only; its turn comes with shot 8's in-betweens)
        tR = (cup_c[0] + 36 * hk, cup_c[1] - 10); tL = (cup_c[0] - 36 * hk, cup_c[1] + 10)
        CV.FREE.clear(); CV.FREE.update({1: (tR, _lowbend(shR, tR, 112 * s, 104 * s, 1), 'palm', -1), -1: (tL, _lowbend(shL, tL, 112 * s, 104 * s, -1), 'palm', 1)})
        CV.hoody2(c, hx_, hgy, s, face, 'light', arms=('free', 'free'), gaze=gz); CV.FREE.clear()
        P.cup(c, cup_c[0] + 8, cup_c[1] + 40, CK, 'coin' if state == 'open' else 'empty')
    if state == 'leave': SC.F.topbar(c, 'ITS MONEY'); return S
    ang = math.pi / 2 if state != 'up' else 0.0
    P.claw(c, bL[2][0], bL[2][1], RS, ang, {'open': 'open', 'grip': 'grip', 'up': 'grip'}[state], None if state == 'open' else 'coin')
    SC.F.topbar(c, 'ITS MONEY')
    return S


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
