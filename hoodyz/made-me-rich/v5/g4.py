"""My AI Made Me Rich v5: G4 camera test (13 Dec). Every shot as a window on its master scene, props still.

Each shot: the master state at its peak (from g2/g3), seen through the shot's camera (zoom, centre), then the title bar and the
shot's speech bubbles in screen space. Gates, printed and drawn:
  SAFE   every bubble box inside x 60-960, y 210-1600 (the apps' dead zones)
  FACE   every listed face inside the frame and above y 1700 (story above the bottom UI)
  TAIL   a bubble's tail ends within 60 px of its speaker's face
Shots whose acting pose is not built yet use the nearest built state and are marked PLACEHOLDER: G4 checks their framing only.

Run:  python3 g4.py   -> g4/mmr5_g4_sNN.png, g4/mmr5_g4_sheet.png; exits 1 on a SAFE or FACE miss
"""
import os, sys, math, cairo
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
import g2, g3
from g2 import CV, AI, HS, ES, AS, SC, P, BL, C3, REPORT
import silh_test as ST_
from cast import CS
import cast as C
from frame0 import INK, hx, ell, fs, rr, W, H

OUT = os.path.join(HERE, 'g4'); os.makedirs(OUT, exist_ok=True)
SAFE = dict(x0=60, x1=960, y0=210, y1=1600)
_bar = SC.F.topbar


def master(fn):
    """Render a g2/g3 state with no title bar (the bar is screen space, drawn after the camera)."""
    SC.F.topbar = lambda c, l: None; g2.F_topbar = lambda c, l: None
    try: return fn()
    finally: SC.F.topbar = _bar; g2.F_topbar = lambda c, l: _bar(c, l)


# ------------------------------------------------------------------ extra masters
SWING11 = dict(rx=W / 2 + 80, tgt=120, eva_gap=250, packed=False, eva=False)   # option B (13 Dec): the lifted swing fills the casino front; Eva comes in shot 12                                         # shot 11 layout (local units at the door, x0.34): robot x, the women's contact elbow, Eva's gap


def swing11(rx, gy):
    """Shot 11 only (phase 3): each woman as close as her contact arm allows with the elbow at SWING11['tgt'] (in the
    74..145 corridor), so the group fits the casino front; the joint three-phase solve kept them 396/364 apart."""
    pose, walk = ST_.POSE4[3]; best = None
    for DA in range(170, 404, 6):
        for DB in range(170, 404, 6):
            for lift in range(20, 300, 4):
                hs = [ST_.hand_rot(rx, gy - lift, AS, q, pose, ST_.ROT, walk) for q in (-1, 1)]
                ea = ST_._contact(rx, gy, rx - DA, 'R', hs[0], ST_.LEAN4)[1]; eb = ST_._contact(rx, gy, rx + DB, 'L', hs[1], ST_.LEAN4)[1]
                if ea is None or eb is None: continue
                if not SWING11['packed'] and lift < 130: continue                             # the swing: MY AI off the ground
                sc = max(abs(ea - SWING11['tgt']), abs(eb - SWING11['tgt'])) + (DA + DB) * (.002 if SWING11['packed'] else .0005)
                if best is None or sc < best[0]: best = (sc, lift, DA, DB, round(ea), round(eb))
    ST_.DAB = (best[2], best[3])
    return (best[0], best[1], 0, best[4], best[5])


def m_shot11():
    """WIDE from the steps: Hoody and the cat near; at the casino door (depth 0.34) the women swing MY AI in, Eva at the door."""
    S, c = g3.frame('street'); g3.hoody_on_steps(c, 'empty', 'resent')
    door = SC.STREET_MARKS['casino_door']; k = SC.CASINO_K
    rx, gy = SWING11['rx'], H - 260
    ST_.SOL4 = {3: swing11(rx, gy)}                                                        # hands round: the group packed to fit the casino's front (Tomas 13 Dec: "netelpa")
    c.save(); c.translate(door[0], door[1]); c.scale(k, k); c.translate(-W / 2, -(H - 260))
    ST_.lead4(c, rx, gy, 3)
    sol = ST_.SOL4[3]; BL.bling(c, rx, gy - sol[1], AS, arms=ST_.POSE4[3][0:1] * 2, walk=ST_.POSE4[3][1], shades=False)
    if SWING11['eva']: CV.EVA_PH['catch'] = g2.eva_ph((-.43, .9), .62, .2, free_dir=(.25, 1), free_ratio=.80, free_shape='mitt')   # hands round: her free arm down at her side (folded at her shoulder it was 0.36; out to the side it hit the woman beside her)
    if SWING11['eva']: CV.eva2(c, rx - ST_.DAB[0] - SWING11['eva_gap'], H - 260, ES, 'shock', pose='catch', gaze=20)   # beside woman A, on the casino's pavement
    c.restore()
    return S


def m_shot14_v1():
    """CU on the cup: MY AI's white forearm and claw (gold bracelet) from the right edge pinch the $100 standing in the cup."""
    S, c = g3.frame('street'); mouth = g3.hoody_on_steps(c, 'bill', 'happy')
    tip = (mouth[0] + 10, mouth[1] - 40)                                          # the bill's top, standing in the cup
    sc = AS; hand = (tip[0], tip[1] - 66 * sc)
    for st, col in ((2 * 24 * sc + 16, INK), (2 * 24 * sc, hx('ffffff'))):
        c.move_to(W + 60, hand[1] - 140); c.line_to(hand[0] + 10, hand[1] - 10); c.set_source_rgb(*col); c.set_line_width(st * .5); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    d = (hand[0] + 10 - (W + 60), hand[1] - 10 - (hand[1] - 140)); n = math.hypot(*d); u = (d[0] / n, d[1] / n)
    c.save(); c.translate(hand[0] + 10 - u[0] * 40, hand[1] - 10 - u[1] * 40); c.rotate(math.atan2(u[1], u[0]))
    rr(c, -9 * sc * 1.4, -20 * sc * 1.4, 18 * sc * 1.4, 40 * sc * 1.4, 7); c.set_source_rgb(*BL.GOLD); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(3.4); c.stroke(); c.restore()
    P.claw(c, hand[0], hand[1], sc, math.pi / 2, 'grip', None)
    return S, tip



# ------------------------------------------------------------------ G4 V2: vector cameras (a close-up is drawn at its scale, not enlarged)
def bg(c, kind):
    if kind == 'street': SC.street(c)
    elif kind == 'home': SC.home(c)
    else: c.set_source_rgb(*hx('fff4e6')); c.paint()

def vector(fn):
    """A master drawn straight through the camera: fn(c) draws in master coordinates; g3's frame() is pointed at this context."""
    def draw(c):
        old = g3.frame
        g3.frame = lambda kind='street': (bg(c, kind), (None, c))[1]
        try: master(lambda: fn(c))
        finally: g3.frame = old
    return draw

HIGHFIVE_PALM = [None]
HF = [(100, -70), 880, 1402]   # Tomas 13 Dec (B, 1 ok): MY AI walked off onto the sofa's seat with the laptop
HF_SHAPE = ['fan']               # v6 shot 4 (opt-in): the palm's shape ('fan' up for the high five, 'palm' turned over, begging)
PIG_SILL_X = [700]               # Tomas 13 Dec: the pig on the windowsill (left part, clear of MY AI's head on the sofa)                                                                    # the high-five palm's direction from his shoulder; MY AI's x on the desk


SILL_BOARD = [(-120, 240)]                                                                # v6 opt-in (round 2): the sill board's left offset and width from the pig (v5: -120, 240)


def m_home_highfive(c, robot=True, expr='greedy', robot_dx=0, hoody_dy=0, hoody_gaze=0):
    """Shots 3-4: Hoody up behind the desk, his palm up for the high five; (3) MY AI on the desk, the shut laptop under its arm,
    turning away; (4) the room empty, the palm still up. The pig on the windowsill (Tomas 13 Dec)."""
    D = SC.DESK; bg(c, 'home'); x, gy, s = SC.CHAIR_X, SC.FLOOR_Y - hoody_dy, HS                 # hoody_dy (T6, opt-in, 0 = as before): his leap onto his toes
    SILL = SC.WIN[1] + SC.WIN[3] + 14                                                    # the sill's top (scene.py: rr at y + h + 14)
    pk = g2.PIG_K * .75; px, py = PIG_SILL_X[0], SILL + 26 - 74 * pk                                   # Tomas 13 Dec: the pig on the windowsill, not in front of his chest
    rr(c, px + SILL_BOARD[0][0], SILL - 3, SILL_BOARD[0][1], 20, 6); fs(c, hx('d9c2a0'), 5)                          # stage 8 (mute test: 3 of 3 read the pig as floating away): a sill board under it, deep enough to read
    ell(c, px, SILL + 2, 56, 6); c.set_source_rgba(.1, .12, .2, .32); c.fill()            # its contact shadow on the sill
    P.piggy_bank(c, px, py, pk)                                                            # a little smaller: it is on the far wall, out at the sill's right end
    neck = gy - 476 * s; shL, shR = (x - (92 * 1.1 * s - 14 * s), neck + 18 * s), (x + (92 * 1.1 * s - 14 * s), neck + 18 * s); L = (112 + 104) * s
    tR = g2.reach(shR, (shR[0] + HF[0][0], shR[1] + HF[0][1]), .88, L)                                 # hands round: the palm up for the high five, the elbow bent and out
    tL = g2.reach(shL, (shL[0] - 25, shL[1] + 100), .80, L)                                 # the other arm down at his side
    CV.FREE.clear(); CV.FREE.update({1: (tR, g2._lowbend(shR, tR, 112 * s, 104 * s, 1), None, 1), -1: (tL, g2._lowbend(shL, tL, 112 * s, 104 * s, -1), 'mitt', 1)})
    CV.hoody2(c, x, gy, s, expr, 'light', gaze=hoody_gaze, arms=('free', 'free')); CV.FREE.clear()      # hoody_gaze (T6, opt-in, 0 = as before)
    g2.hoody_arm(c, shR, tR, s, HF_SHAPE[0], -1, q=1, hk=.94)                             # the audit: the palm 6 % smaller, drawn over the rig's sleeve. HF_SHAPE: v6 shot 4 (opt-in)
    HIGHFIVE_PALM[0] = tR
    c.save(); c.rectangle(0, D['top'] + 2, D['x1'] + 20, H); c.clip(); SC.home(c); c.restore()
    if robot:
        carry = (30, -50)                                                               # hands round: the laptop tucked at its hip, elbow out
        rx = HF[1] + robot_dx; rgy = HF[2] or D['top'] + 14
        if HF[2]: ell(c, rx, rgy + 4, 64, 10); c.set_source_rgba(.1, .12, .2, .25); c.fill()   # its contact shadow on the sofa's seat
        AI.myai(c, rx, rgy, AS, eye='happy', arms=(g2.ROBOT_REST, carry), look=(16, 0), turn=.35)
        hp = AI.hand_at(rx, rgy, AS, 1, carry)
        c.save(); c.translate(hp[0] + 6, hp[1] - 40); c.rotate(-1.35); P.laptop(c, 0, 0, .42, 'shut'); c.restore()
    neck = gy - 476 * s; return (x + (92 * 1.1 * s - 14 * s) + 140 * s, neck + 18 * s - 160 * s)    # the palm

def eva_on_steps(c, expr='amused', shades=True, tilt=0.0, glint=None):
    """Hands round: g2.eva_steps, the one seated-Eva staging for shots 13 and 14."""
    step = (SC.STEPS_BOT - SC.STEPS_TOP) / 4; seat_y = SC.STEPS_TOP + step; feet_y = SC.STEPS_TOP + 3 * step + 26
    g2.eva_steps(c, SC.STREET_MARKS['eva_seat'][0] - 30, seat_y, feet_y, expr, shades, tilt, glint)

def m_shot12(c):
    """Eva at the casino door, alone, the shades in her hand; the women and MY AI gone inside (the door lit)."""
    bg(c, 'street'); g3.hoody_on_steps(c, 'empty', 'resent')
    door = SC.STREET_MARKS['casino_door']; k = SC.CASINO_K
    c.save(); c.translate(door[0], door[1]); c.scale(k, k); c.translate(-W / 2, -(H - 260))
    ex = W / 2 - 600; gy = H - 260
    ell(c, ex, gy + 4, 120, 16); c.set_source_rgba(.1, .1, .15, .3); c.fill()                        # her contact shadow on the casino's pavement
    CV.EVA_PH['hold_shades'] = g2.eva_ph((-.45, 1), .82, .15, free_dir=(.2, 1), free_ratio=.82)     # hands round: both hands at her hips, in reach
    CV.eva2(c, ex, gy, ES, 'deadpan', pose='hold_shades', gaze=26)
    g2.eva_shades_hand(c, ex, gy, ES, 'hold_shades', .7)
    c.restore()

CLAW14 = [None]
SEAM_Z, SEAM_PT = 1.5, (540, 1098)                                                       # 1012: the lowest the claw sits in 14e without the camera leaving the set                                                        # G5 (Tomas 13 Dec, A): both ends of the loop at 1.6, the claw at this screen point


def seam_cam(claw):
    return (SEAM_Z, claw[0] - (SEAM_PT[0] - W / 2) / SEAM_Z, claw[1] - (SEAM_PT[1] - H / 2) / SEAM_Z)


M14_LIFT = [0.0]                                                                          # v6 P2 14 (opt-in): master px the pincer lifts the bill up out of the cup (MY AI stays where it stood)
M14_FREE = [None]                                                                         # v6 P2 shot 14 (opt-in): (dx, dy) in AS units from (rx, rgy - 280 AS): its free hand's target (the point at itself)


def m_shot14(c):
    """MED: Hoody on the steps, the $100 in his cup (bitter); Eva beside him with the shades; MY AI stands on the step, whole,
    its claw (gold bracelet on that wrist) pinching the bill's top. Camera 1.1, as frame 0: the claw and bill at frame 0's size."""
    bg(c, 'street'); eva_on_steps(c, 'amused')
    mouth = g3.hoody_on_steps(c, 'empty' if M14_LIFT[0] else 'bill', 'deflated')   # v6 P2 14: lifted, the note is drawn once (by the pincer's pass)
    step = (SC.STEPS_BOT - SC.STEPS_TOP) / 4; seat_y = SC.STEPS_TOP + step
    bt = g3.LAST_CUP[0]; k_ = g2.CUP_K_HELD
    top = (bt[0] + P.CUP_BILL_DX * k_, bt[1] - 150 * k_ - 110 * P.SEAM_BILL_K + 6)            # G5: the note's top edge, as frame 0's grip (slot - 110 kb + 6)
    rgy = seat_y + 2
    if g2.V2_ANG[0] is None: master(lambda: g2.panel_A('slot'))                         # frame 0's pincer angle
    ang = g2.V2_ANG[0]; PL = P.PINCER_L * AS
    contact = (top[0] + 16, top[1] + 2)                                                  # stage 6 C: the pincer on the note's top right corner, as frame 0 (slot - 110 kb + 8, slot x + 16)
    hand_t = (contact[0] - math.cos(ang) * PL, contact[1] - math.sin(ang) * PL)
    rx, b = min(((x_, g3.solve_arm(x_, rgy, AS, -1, hand_t, -.06, bend=30)) for x_ in range(560, 760, 10)), key=lambda t: t[1][0])   # it steps to where the bent arm reaches
    rx, b = min(((x_, g3.solve_arm(x_, rgy, AS, -1, hand_t, -.06, bend=30)) for x_ in range(rx - 8, rx + 9, 1)), key=lambda t: t[1][0])   # G5: to the pixel (the seam)
    c1, c2 = b[1]; fine = b                                                              # then to a quarter degree
    for a1 in [c1 + i * .25 for i in range(-8, 9)]:
        for a2 in [c2 + i * .25 for i in range(-16, 17)]:
            hp = g3.ST_.hand_rot(rx, rgy, AS, -1, (a1, a2), -.06, None); d = math.hypot(hp[0] - hand_t[0], hp[1] - hand_t[1])
            if d < fine[0]: fine = (d, (a1, a2), hp)
    b = fine
    L_ = M14_LIFT[0]
    if L_: b = g3.solve_fine(rx, rgy, AS, -1, (hand_t[0], hand_t[1] - L_), -.06)       # v6 P2 14: the same spot, the hand higher
    ell(c, rx, rgy + 2, 70, 11); c.set_source_rgba(.1, .12, .2, .28); c.fill()                     # its contact shadow on the step
    fr = g2.ROBOT_REST
    if M14_FREE[0]:                                                                      # v6 P2 14: the free arm to its chest; (dx, dy[, u]): u 0..1 from its resting hand to the target
        tx, ty = rx + M14_FREE[0][0] * AS, rgy - 280 * AS + M14_FREE[0][1] * AS; u_ = M14_FREE[0][2] if len(M14_FREE[0]) > 2 else 1.0
        h0 = g3.ST_.hand_rot(rx, rgy, AS, 1, g2.ROBOT_REST, -.06, None)
        if u_ > 0: fr = g3.solve_fine(rx, rgy, AS, 1, (h0[0] + (tx - h0[0]) * u_, h0[1] + (ty - h0[1]) * u_), -.06)[1]
    AI.myai(c, rx, rgy, AS, eye='happy', arms=(None, fr), rot=-.06, look=(-16, 6))      # C: the reaching arm drawn once, below, as frame 0's
    BL.bling(c, rx, rgy, AS, arms=(b[1], fr), rot=-.06, shades=False, bracelet=False)
    hd = b[2]
    P.pincer(c, hd[0], hd[1], AS, ang, 'back')                                           # the back finger, then the note again over it (the cup's own pass, same place), the arm, the front finger
    c.save(); c.translate(*bt); c.scale(k_, k_); c.rectangle(-400, -900, 800, 750 + 4); c.clip(); P.bill(c, P.CUP_BILL_DX, -150 - L_ / k_, P.SEAM_BILL_K / k_, math.pi / 2); c.restore()
    g2.robot_arm_v2(c, rx, rgy, b[1], -.06)
    c.save(); BL._frame(c, rx, rgy, AS, -.06, None, 0); BL.bracelet_local(c, b[1], -1); c.restore()        # the loop's sign: the bracelet on the pinching wrist
    P.pincer(c, hd[0], hd[1], AS, ang, 'front'); CLAW14[0] = hd
    C.ST.cat(c, SC.STREET_MARKS['cat'][0] + 40, SC.STEPS_TOP + 3 * step + 26 - 70, CS, 'awake', look=1)     # the cat in front of its legs, looking at the bill
    REPORT[('14', 'claw to bill top', 'px')] = round(b[0], 1)

# ------------------------------------------------------------------ bubbles
BUBBLE_HI = [None]                                                                        # v6 P2 14 (opt-in): a word in the bubble set on a yellow pill


def bubble(c, text, size, tip, cx, cy):
    c.save(); c.select_font_face('Lilita One'); c.set_font_size(size); e = c.text_extents(text); c.restore()
    w, h = e.width + 90, size * 1.12 + 56
    if abs(tip[0] - cx) > w / 2 - 20:                                                    # a side tail (robots: from the side to the face screen)
        q = -1 if tip[0] < cx else 1; ey = min(max(tip[1], cy - h / 2 + 30), cy + h / 2 - 30)
        c.move_to(cx + q * (w / 2 - 12), ey - 26); c.line_to(*tip); c.line_to(cx + q * (w / 2 - 12), ey + 26); c.close_path(); fs(c, hx('ffffff'), 6)
    else:
        by = cy + h / 2 - 10 if tip[1] > cy else cy - h / 2 + 10
        c.move_to(cx - 30, by); c.line_to(*tip); c.line_to(cx + 30, by); c.close_path(); fs(c, hx('ffffff'), 6)
    rr(c, cx - w / 2, cy - h / 2, w, h, 40); fs(c, hx('ffffff'), 6)
    if BUBBLE_HI[0] and BUBBLE_HI[0] in text:                                            # v6 P2 14 (opt-in): one word on a yellow pill (the bar's ITS MONEY yellow), ink text over it
        c.save(); c.select_font_face('Lilita One'); c.set_font_size(size); x0 = cx - e.width / 2 - e.x_bearing
        i = text.index(BUBBLE_HI[0]); a = c.text_extents(text[:i]).x_advance; wd = c.text_extents(BUBBLE_HI[0]); c.restore()
        rr(c, x0 + a + wd.x_bearing - 3, cy - size * .58, wd.width + 6, size * 1.1, size * .25); fs(c, hx('ffd43b'), 4)
    SC.text(c, text, cx, cy, size, INK)
    return (cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2)


# ------------------------------------------------------------------ the shots
def shots():
    """(no, name, master surface, camera (zoom, cx, cy), label, faces {name: master pt}, bubbles [(text, speaker, (cx, cy) screen)], placeholder)"""
    home_slot = master(lambda: g2.panel_A('slot')); cam0 = seam_cam(g2.CLAW0[0]); RF_0 = g2.ROBOT_FACE[0]; home_up = master(lambda: g2.panel_A('up', expr='hopeful')); RF_1b = g2.ROBOT_FACE[0]
    _s = cairo.ImageSurface(cairo.FORMAT_RGB24, 8, 8); vector(m_shot14)(cairo.Context(_s)); cam14e = seam_cam(CLAW14[0])   # where the claw ends in shot 14
    ins2 = g3.T1_insert(); casino = SC.draw('casino', bar=False)[0]
    s5 = master(lambda: g3.T2()[1][1])
    s13 = master(g2.panel_B); s11 = m_shot11()
    HO_A, RO_A = (330, 960), (600, 985)                                                 # faces in the home master (approx.)
    HO_H, RO_H = (330, 905), (700, 982)                                                 # shots 3-4: standing behind the desk
    HO_8, RO_8 = (450, 1215), (865, 1010)                                              # stage 9 B (15 Dec): car, Hoody and cup 140 px right (g3.ACT_DX); MY AI no longer moves with Hoody's HX9 (fix)
    HO_13, EV_13 = (360, 1150), (110, 1140)
    drive = vector(lambda c: g3.T3_frame('drive', hoody='seated', hoody_expr='disbelief', car_dx=0))
    return [
        (1, 'HOME MED: frame 0', home_slot, cam0, 'OUR MONEY', {'Hoody': HO_A, 'MY AI': RF_0}, [('MAKE ME RICH!', 'Hoody', (300, 640))], False),
        ('1b', 'HOME MED: "Trust me."', home_up, (1.1, 470, 1060), 'OUR MONEY', {'Hoody': HO_A, 'MY AI': RF_1b}, [('Trust me.', 'MY AI', (760, 700))], False),
        (2, 'insert: bill slot', ins2, (1.0, 540, 960), 'OUR MONEY', {}, [], False),
        (3, 'HOME MED: high five, shut (greedy)', vector(lambda c: m_home_highfive(c, True, 'greedy')), (1.0, 540, 960), 'ITS MONEY', {'Hoody': HO_H, 'MY AI': RO_H}, [], False),
        (4, 'HOME CU: his palm (doubt)', vector(lambda c: m_home_highfive(c, False, 'doubt')), (2.0, 500, 1000), 'ITS MONEY', {'Hoody': HO_H, 'palm': (557, 986)}, [], False),
        (5, 'STREET WIDE: the coin', s5, (1.0, 540, 960), 'ITS MONEY', {'Hoody': (360, 1150)}, [], False),
        (6, 'STREET MED: car pulls up (disbelief)', drive, (1.7, 762, 1150), 'ITS MONEY', {'MY AI': (740, 1065), 'Eva': (555, 1044)}, [], False),
        (7, 'Eva CU in the car', vector(lambda c: g3.T3_frame('drive', car_dx=g3.ACT_DX[0])), (2.2, 790, 1080), 'ITS MONEY', {'Eva': (695, 1044)}, [], False),   # 17 Dec: the car stopped 140 px right (shots 6-9)
        (8, 'STREET MED: the theft (aghast)', vector(lambda c: g3.T3_frame('up')), (1.0, 540, 960), 'ITS MONEY', {'Hoody': HO_8, 'MY AI': RO_8}, [('Reinvesting.', 'MY AI', (760, 760))], False),
        (9, 'STREET MED: car pulls away right', vector(lambda c: g3.T3_frame('leave', car_dx=40)), (1.0, 540, 960), 'ITS MONEY', {'Hoody': HO_8, 'MY AI': (905, 1010)}, [], False),
        (10, 'CASINO insert: coin in', casino, (1.0, 540, 960), 'ITS MONEY', {}, [], False),
        (11, 'STREET WIDE: the women (resent)', s11, (1.0, 540, 960), 'ITS MONEY', {'Hoody': (360, 1150), 'women': SC.STREET_MARKS['casino_door']}, [], False),
        (12, 'Eva CU at the door: the shades', vector(m_shot12), (5.0, 650, 880), 'ITS MONEY', {'Eva': (638, 853)}, [], False),
        (13, 'STREET MED: Eva sits', s13, (1.0, 540, 960), 'OUR MONEY', {'Hoody': HO_13, 'Eva': EV_13}, [], False),
        (14, 'MED: the cup, the loop (bitter)', vector(m_shot14), (1.1, 491, 1047), 'OUR MONEY', {'Hoody': HO_13, 'MY AI': (610, 1190)}, [('I said make ME rich!', 'Hoody', (300, 790)), ("You said 'make me rich'.", 'MY AI', (700, 890))], False),
        ('14e', 'END of 14: pushed in on the claw (G5 seam)', vector(m_shot14), cam14e, 'OUR MONEY', {'Hoody': HO_13, 'MY AI': (610, 1190)}, [], False),
    ]


def cam(pt, z, cx, cy): return (W / 2 + (pt[0] - cx) * z, H / 2 + (pt[1] - cy) * z)


def clamp_cam(z, cx, cy):
    """The window must stay on the master (no black edges): z >= 1, the centre kept half a window from every edge."""
    z2 = max(z, 1.0); hw, hh = W / 2 / z2, H / 2 / z2
    return z2, min(max(cx, hw), W - hw), min(max(cy, hh), H - hh)


def render(shot):
    no, name, M, (z, cx, cy), label, faces, bubbles, ph = shot
    z0 = (z, cx, cy); z, cx, cy = clamp_cam(z, cx, cy)
    S = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(S)
    c.save(); c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-cx, -cy)
    if callable(M): M(c)                                                                  # vector: drawn at the camera's scale
    else: c.set_source_surface(M, 0, 0); c.get_source().set_filter(cairo.FILTER_GOOD); c.paint()
    c.restore()
    _bar(c, label)
    fails = []
    if (round(z, 3), round(cx), round(cy)) != (round(z0[0], 3), round(z0[1]), round(z0[2])): print('   camera clamped', z0, '->', (round(z, 2), round(cx), round(cy)))
    fpos = {k: cam(v, z, cx, cy) for k, v in faces.items()}
    for k, (x, y) in fpos.items():
        if not (0 <= x <= W and 218 <= y <= 1700): fails.append('FACE %s out (%d, %d)' % (k, x, y))
    for b_ in bubbles:
        text, who, (bx, by) = b_[:3]; side = b_[3] if len(b_) > 3 else None             # stage 6: an optional locked side (+1 right, -1 left): the tail no longer flips while the camera moves
        tip = fpos.get(who) or fpos.get(who + ' (its line)') or (W / 2, H / 2)
        sd = side if side else (1 if bx > tip[0] else -1)
        if who.startswith('MY AI'): tip_c = (tip[0] + sd * 115 * z, tip[1] + 10 * z)   # robots: from the side to the face screen, never the antenna
        else: tip_c = (tip[0] + sd * 100 * z, tip[1] + 30 * z)                             # Hoody: beside the ear on the bubble's side, at mouth height (a tail across his hair read as a stick)
        tip_c = (min(max(tip_c[0], 20), W - 20), min(max(tip_c[1], 20), H - 20))
        box = bubble(c, text, 38 if no == 14 else 52, tip_c, bx, by)
        if box[0] < SAFE['x0'] or box[2] > SAFE['x1'] or box[1] < SAFE['y0'] or box[3] > SAFE['y1']: fails.append('SAFE "%s" box %s' % (text, tuple(int(v) for v in box)))
        if not (0 <= tip[0] <= W and 0 <= tip[1] <= H): fails.append('TAIL "%s": speaker %s off frame' % (text, who))
    if ph: SC.text(c, 'PLACEHOLDER POSE', W / 2, 1660, 40, hx('c0262d'))
    for i, f in enumerate(fails): SC.text(c, f, W / 2, 1740 + i * 44, 26, hx('c0262d'))
    return S, fails


def sheet(rendered):
    tw = 230; th = int(H * tw / W); pad = 16; cols = 5; rows = (len(rendered) + cols - 1) // cols
    Sh = cairo.ImageSurface(cairo.FORMAT_RGB24, cols * (tw + pad) + pad, rows * (th + 64) + 70); c = cairo.Context(Sh); c.set_source_rgb(*hx('ece6dc')); c.paint()
    SC.text(c, 'G4 CAMERA TEST: every shot as a window on its master scene', Sh.get_width() / 2, 34, 28, INK)
    for i, (shot, S, fails) in enumerate(rendered):
        X = pad + (i % cols) * (tw + pad); Y = 70 + (i // cols) * (th + 64)
        c.save(); c.translate(X, Y); c.scale(tw / W, tw / W); c.set_source_surface(S, 0, 0); c.paint(); c.restore()
        col = hx('c0262d') if fails else (hx('b7791f') if shot[7] else hx('1f7a3a'))
        SC.text(c, '%s %s' % (shot[0], 'FAIL' if fails else ('PLACEHOLDER' if shot[7] else 'OK')), X + tw / 2, Y + th + 18, 20, col)
        SC.text(c, shot[1][:30], X + tw / 2, Y + th + 42, 14, hx('374151'))
    Sh.write_to_png(os.path.join(OUT, 'mmr5_g4_sheet.png'))


if __name__ == '__main__':
    rendered = []; bad = 0
    for shot in shots():
        S, fails = render(shot); S.write_to_png(os.path.join(OUT, 'mmr5_g4_s%s.png' % str(shot[0]).zfill(2))); rendered.append((shot, S, fails))
        print(shot[0], shot[1], 'PLACEHOLDER' if shot[7] else '', fails or 'OK'); bad += bool(fails)
    sheet(rendered)
    print('G4 %s: %d shot(s) with a miss' % ('PASS' if not bad else 'FAIL', bad)); sys.exit(1 if bad else 0)
