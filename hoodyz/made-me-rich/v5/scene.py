"""My AI Made Me Rich v5 - the master sets, gate G1 v2 (sets without people). v4 is not imported.

G1 v3 (13 Dec, after a second audit and a cold view by two fresh viewers): a T junction ends the road (the
casino stands on its own pavement, its carpet no longer runs into the road), WE TAKE under CASINO, one plain church side
wall, steps clear of the kerb, framed casino windows (no 777 sign), neighbour machines that read as machines, the carpet in
perspective, a coin-marked slot and a scoop tray, no payline, a legible unlit JACKPOT, a standing desk lamp, the chair
showing, daylight from the window.
G1 v2 (13 Dec, after the outside G1 audit, Tomas: drop what breaks his picks, improve the rest):
three planes in every set (back: thin lines, washed colours; mid; front: thick lines, full colour), contact shadows,
overlaps, 1-2 set gags each (HOME: DREAM BIG + unpaid bills; STREET: the cross and GOD SAVES against CASINO);
the slot machine as a real machine (cabinet with depth, lever, SPIN, win meter, JACKPOT topper, coin tray, its
neighbours, carpet) whose reels rest on mixed symbols: 777 is an event, never the rest state.
The street keeps Tomas's pick (stacked in depth; the casino closes the far end of the street, upper right).

Three sets, each ONE scene in ONE coordinate system (screen px of its wide, 1080x1920); the G4 cameras only zoom and pan.
Movable props are registry rows (anchor, parent, states) and only marked here (red dots): each gets its prop sheet first.
Character marks (blue) carry a height bar for the size rule: hoody2 s=1 stands ~740 px; seated ~410 above the seat;
Eva = Hoody; MY AI = 0.6; everything at the casino x CASINO_K.

  python3 scene.py   -> g1/*.png, exits 1 if a text box leaves the safe zone (x 60-960, y 210-1600)"""
import os, sys, math, cairo, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__)); HZ = os.path.join(HERE, '..', '..')
sys.path.insert(0, os.path.join(HZ, 'every-failure'))
import frame0 as F                                                      # the series kit and title bar (untouched)
from frame0 import W, H, INK, hx, ell, fs, rr
_s = importlib.util.spec_from_file_location('mib5', os.path.join(HZ, 'make-it-better', 'v5', 'kp.py'))
MIB = importlib.util.module_from_spec(_s); sys.modules['mib5'] = MIB; _s.loader.exec_module(MIB)   # Hoody's home (canon), untouched
OUT = os.path.join(HERE, 'g1'); os.makedirs(OUT, exist_ok=True)
SAFE = (60, 210, 960, 1600)
GOLD, RED, CREAM, GREEN = hx('ffd23f'), hx('e23b3b'), hx('fff4dc'), hx('53ed92')
LW_BACK, LW_MID, LW_FRONT = 2.5, 5, 8                                   # line weight by plane

def mixc(a, b, t): return tuple(x + (y - x) * t for x, y in zip(a, b))
def wash(col, t=.45, to=(.86, .9, .96)): return mixc(col, to, t)      # back-plane colours: washed toward the sky

def text(c, s, x, y, size, col, font='Lilita One', stroke=0, scol=INK, boxes=None, name=None):
    """Centred text; registers its box for the safe-zone gate."""
    c.save(); c.select_font_face(font); c.set_font_size(size); e = c.text_extents(s)
    c.move_to(x - e.width / 2 - e.x_bearing, y + size * .36); c.text_path(s)
    if stroke: c.set_source_rgb(*scol); c.set_line_width(stroke); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke_preserve()
    c.set_source_rgb(*col); c.fill(); c.restore()
    b = (x - e.width / 2 - stroke, y + size * .36 + e.y_bearing - stroke, x + e.width / 2 + stroke, y + size * .36 + e.y_bearing + e.height + stroke)
    if boxes is not None: boxes[name or s] = b
    return b

def shadow(c, x, y, w, a=.25):
    ell(c, x, y, w, max(6, w * .14)); c.set_source_rgba(0, 0, .05, a); c.fill()

def skyline(c, x0, x1, base, seed=1, k=1.0, col='9fb3cc'):
    """The far plane: a washed city silhouette with a few lit windows."""
    import random; r = random.Random(seed); x = x0
    while x < x1:
        w = r.uniform(50, 110) * k; h = r.uniform(110, 300) * k
        rr(c, x, base - h, w, h + 40, 3); fs(c, wash(hx(col), .2), LW_BACK)
        for _ in range(int(h / 60)):
            wx, wy = x + r.uniform(8, w - 18), base - h + r.uniform(16, h - 20)
            c.rectangle(wx, wy, 8 * k, 11 * k); c.set_source_rgba(1, 1, .85, .7); c.fill()
        x += w + r.uniform(-6, 10)

# ====================================================================== HOME
FLOOR_Y = MIB.FLOOR_Y                                                   # 1560, the canon floor line
DESK = dict(x0=70, x1=770, top=1236, front=1610)                       # stage 6 C (Tomas 13 Dec): 80 px wider (was 690), so MY AI stands beside the pig, its shoulder clear of the ears
CHAIR_X = 330
SOFA_K = .74
WIN = (680, 560, 360, 470)                                              # the window above the sofa: x, y, w, h
HOME_MARKS = dict(hoody_seated=(CHAIR_X, 1250), robot=(838, 1652))
HOME_H = dict(hoody_seated=410, robot=444)
HOME_PROPS = [('piggy',  (215, DESK['top']), 'desk top / his arms', 'in his arms (F0) > on the desk'),
              ('bill1',  (240, DESK['top'] - 90), 'piggy slot',     'half out (F0) > robot hand > into the laptop'),
              ('laptop', (505, DESK['top']), 'desk top',            'open, back to camera > shut > under the robot arm, out right')]

def home(c):
    B = {}
    g = cairo.LinearGradient(0, 0, 0, FLOOR_Y); g.add_color_stop_rgb(0, *MIB.WALL0); g.add_color_stop_rgb(1, *MIB.WALL1); c.set_source(g); c.paint()
    c.rectangle(0, FLOOR_Y, W, H - FLOOR_Y); c.set_source_rgb(*MIB.FLOOR); c.fill()
    for i in range(1, 6):                                                                           # floorboards in perspective
        c.move_to(540 + (i - 3) * 150, FLOOR_Y); c.line_to(540 + (i - 3) * 420, H); c.set_source_rgba(0, 0, 0, .08); c.set_line_width(3); c.stroke()
    c.move_to(0, FLOOR_Y); c.line_to(W, FLOOR_Y); c.set_source_rgb(*INK); c.set_line_width(LW_MID); c.stroke()
    c.rectangle(0, FLOOR_Y - 34, W, 34); c.set_source_rgb(*hx('e9b58e')); c.fill()
    c.move_to(0, FLOOR_Y - 34); c.line_to(W, FLOOR_Y - 34); c.set_source_rgb(*INK); c.set_line_width(3); c.stroke()
    # BACK: the window and the city outside (thin lines, washed)
    x, y, w, h = WIN
    rr(c, x - 18, y - 18, w + 36, h + 36, 10); fs(c, hx('fff6ea'), LW_MID)
    c.save(); c.rectangle(x, y, w, h); c.clip()
    g = cairo.LinearGradient(0, y, 0, y + h); g.add_color_stop_rgb(0, *hx('9fd2f5')); g.add_color_stop_rgb(1, *hx('e8f3fb')); c.set_source(g); c.paint()
    skyline(c, x - 10, x + w + 10, y + h + 10, seed=5, k=.8); c.restore()
    c.move_to(x + w / 2, y); c.line_to(x + w / 2, y + h); c.move_to(x, y + h * .45); c.line_to(x + w, y + h * .45)
    c.set_source_rgb(*hx('fff6ea')); c.set_line_width(14); c.stroke()
    rr(c, x - 30, y + h + 14, w + 60, 26, 6); fs(c, hx('f4e2cc'), LW_MID)                          # sill
    c.move_to(x, FLOOR_Y + 20); c.line_to(x + w, FLOOR_Y + 20); c.line_to(x + w - 240, H); c.line_to(x - 330, H); c.close_path()
    c.set_source_rgba(1, .97, .82, .22); c.fill()                                                    # daylight from the window on the floor
    # the DREAM BIG poster, top left, clear of the heads above the desk
    c.save(); c.translate(185, 600); c.rotate(-.035)
    rr(c, -120, -150, 240, 300, 8); fs(c, hx('2b3a6b'), LW_MID)
    for sx, sy, sr in ((-70, -95, 9), (60, -110, 6), (80, -40, 8), (-85, 10, 5)):
        ell(c, sx, sy, sr, sr); c.set_source_rgb(*GOLD); c.fill()
    c.move_to(-10, 40); c.line_to(30, -60); c.line_to(70, 40); c.close_path(); fs(c, hx('ff7a59'), 4)   # a paper rocket
    c.restore()
    text(c, 'DREAM', 185, 520, 50, GOLD, stroke=6, scol=hx('101a36'), boxes=B, name='poster_dream')
    text(c, 'BIG', 185, 684, 70, GOLD, stroke=7, scol=hx('101a36'), boxes=B, name='poster_big')
    ell(c, 185, 444, 9, 9); fs(c, hx('c23b33'), 3)                                                  # its pin
    # MID: the canon sofa against the back wall, right
    c.save(); c.translate(1100, FLOOR_Y + 6); c.scale(SOFA_K, SOFA_K); c.translate(-1010, -1730)
    MIB.sofa_back(c, 520, 1010, 1300); MIB.sofa_front(c, 520, 1010, 1300); c.restore()
    shadow(c, 930, FLOOR_Y + 8, 230, .18)
    # the chair behind him, the desk, the desk lamp, the unpaid bills
    rr(c, CHAIR_X - 104, 950, 208, 310, 36); fs(c, hx('46577a'), LW_MID + 1)
    rr(c, CHAIR_X - 76, 982, 152, 150, 24); fs(c, hx('5f7194'), 0)
    d = DESK; shadow(c, (d['x0'] + d['x1']) / 2, d['front'] - 4, (d['x1'] - d['x0']) / 2 + 20, .24)
    for x in (d['x0'] + 26, d['x1'] - 56): rr(c, x, d['top'] + 30, 30, d['front'] - d['top'] - 30, 6); fs(c, hx('8a5a3c'), LW_MID + 1)
    rr(c, d['x0'] + 20, d['top'] + 34, d['x1'] - d['x0'] - 40, 150, 10); fs(c, hx('a8714b'), LW_MID + 1)
    rr(c, d['x0'] + 220, d['top'] + 70, 180, 70, 12); fs(c, hx('bf8659'), 5)
    ell(c, d['x0'] + 310, d['top'] + 105, 12, 8); fs(c, GOLD, 4)
    rr(c, d['x0'], d['top'], d['x1'] - d['x0'], 40, 12); fs(c, hx('c98e5e'), LW_MID + 2)
    c.move_to(d['x0'] + 14, d['top'] + 12); c.line_to(d['x1'] - 14, d['top'] + 12); c.set_source_rgba(1, 1, 1, .35); c.set_line_width(5); c.stroke()
    # desk lamp standing on the desk's left end: base with a contact shadow, a jointed arm, the shade pointing down at the desk
    ell(c, 150, d['top'] + 6, 92, 14); c.set_source_rgba(1, .9, .55, .35); c.fill()               # its pool of light on the desk
    shadow(c, 110, d['top'] + 2, 44, .3)
    ell(c, 110, d['top'] - 6, 40, 11); fs(c, hx('2f3b55'), 5)
    c.move_to(110, d['top'] - 12); c.line_to(90, d['top'] - 130); c.line_to(160, d['top'] - 190); c.set_source_rgb(*INK); c.set_line_width(12); c.stroke()
    c.move_to(110, d['top'] - 12); c.line_to(90, d['top'] - 130); c.line_to(160, d['top'] - 190); c.set_source_rgb(*hx('4a5878')); c.set_line_width(5); c.stroke()
    ell(c, 90, d['top'] - 130, 9, 9); fs(c, hx('2f3b55'), 3)
    c.save(); c.translate(160, d['top'] - 190); c.rotate(.5)
    c.move_to(-14, -6); c.line_to(14, -6); c.line_to(40, 48); c.line_to(-40, 48); c.close_path(); fs(c, hx('2f3b55'), 5)
    ell(c, 0, 50, 34, 7); c.set_source_rgb(*hx('fff1b8')); c.fill(); c.restore()
    # the unpaid bills: a short stack by the laptop, the top one stamped in red
    for i, (bx, rot) in enumerate(((618, .06), (622, -.05), (614, .02))):
        c.save(); c.translate(bx, d['top'] - 12 - i * 9); c.rotate(rot); rr(c, -78, -24, 156, 48, 5); fs(c, hx('fbfbf4'), 5); c.restore()
    c.save(); c.translate(614, d['top'] - 30); c.rotate(.02)
    rr(c, -66, -18, 132, 36, 6); c.set_source_rgb(*hx('d63a32')); c.set_line_width(4); c.stroke()
    c.restore()
    text(c, 'UNPAID', 614, d['top'] - 30, 30, hx('d63a32'), boxes=B, name='bills_unpaid')
    # FRONT: a potted plant in the near corner, overlapping the desk's leg (thick lines)
    ell(c, 40, 1700, 80, 14); c.set_source_rgba(0, 0, .05, .25); c.fill()
    c.move_to(-20, 1560); c.line_to(100, 1560); c.line_to(84, 1700); c.line_to(-4, 1700); c.close_path(); fs(c, hx('c2643f'), LW_FRONT)
    for a, l in ((-1.9, 230), (-1.45, 300), (-1.1, 250), (-2.3, 200), (-.8, 190)):
        c.save(); c.translate(40, 1560); c.rotate(a + math.pi / 2)
        c.move_to(0, 0); c.curve_to(-26, -l * .4, -18, -l * .8, 0, -l); c.curve_to(22, -l * .8, 26, -l * .4, 0, 0); fs(c, hx('3f9e5a'), LW_FRONT - 2)
        c.restore()
    return B

# ====================================================================== STREET
# The camera stands in front of the church; the street runs off to the church's right, into depth, and ends at a T junction:
# a cross street runs in front of the casino, which faces the camera from its own pavement (G1 v3: the road no longer runs
# into the casino's carpet). On screen: Hoody lower left, the casino upper right; his eyeline up-right meets it.
VP = (790, 700)
NEAR_Y = 1700
def depth(p, k): return (VP[0] + (p[0] - VP[0]) * k, VP[1] + (p[1] - VP[1]) * k)
def kerb_at(p, y): return (VP[0] + (p[0] - VP[0]) * (y - VP[1]) / (p[1] - VP[1]), y)   # where a kerb line crosses height y
KERB_L, KERB_R = (700, NEAR_Y), (1230, 1660)
CASINO_BASE = 1040                                                      # the casino stands on its pavement, behind the cross street
CASINO_K = (CASINO_BASE - VP[1]) / (NEAR_Y - VP[1])                     # 0.34: people at its door are 0.34 of Hoody
CROSS = (1076, 1128)                                                    # the cross street's far and near edges (y)
STEPS_TOP, STEPS_BOT = 1380, 1690
SUN_DX = -1                                                             # the sun is upper right: shadows fall left
STREET_MARKS = dict(hoody_seat=(300, 1478), eva_seat=(140, 1478), cat=(462, 1560), car_stop=(860, 1640),
                    car_casino=(990, 1100), casino_door=(842, 1036))
STREET_H = dict(hoody_seat=410, eva_seat=410, casino_door=int(740 * CASINO_K))
STREET_PROPS = [('cup',   (430, 1478), 'his left hand / the step', 'empty > coin (5) > empty (8) > the $100 (13)'),
                ('sign',  (210, 1560), 'against step 3, at his knee', 'fixed, ANYTHING HELPS (prop sheet)'),
                ('car',   STREET_MARKS['car_stop'], 'road, near lane, facing right', 'in from the left (6) > stops > out right (9) > parked (11-13)'),
                ('coin',  (430, 1440), 'passer hand > cup', 'drops (5) > robot pinch (8) > held up (9)'),
                ('bill2', (842, 880), 'casino door > cup', 'bursts out (11) > drifts across (13) > cup > robot hand (14)')]

def street(c):
    B = {}
    g = cairo.LinearGradient(0, 300, 0, 1000); g.add_color_stop_rgb(0, *hx('8fc8f0')); g.add_color_stop_rgb(1, *hx('fdeed2'))
    c.set_source(g); c.paint()
    ell(c, 1000, 395, 46, 46); c.set_source_rgb(*hx('fff2bf')); c.fill()
    skyline(c, 560, 1100, 700, seed=3, k=1.0)                                                      # BACK: the city, washed
    # the ground: pavements everywhere; the main road from the camera to the cross street; the cross street in front of the casino
    c.rectangle(0, 1000, W, H - 1000); c.set_source_rgb(*hx('c3ccd8')); c.fill()
    for y in (1180, 1260, 1360, 1480, 1620):                                                       # pavement seams, wider as they come near
        c.move_to(kerb_at(KERB_R, y)[0], y); c.line_to(W, y); c.set_source_rgba(.3, .35, .45, .25); c.set_line_width(2); c.stroke()
    c.rectangle(560, CROSS[0], W - 560, CROSS[1] - CROSS[0]); c.set_source_rgb(*hx('6f7b8f')); c.fill()
    for y in CROSS: c.move_to(560, y); c.line_to(W, y); c.set_source_rgb(*INK); c.set_line_width(LW_BACK + 1); c.stroke()
    pl, pr = kerb_at(KERB_L, CROSS[1]), kerb_at(KERB_R, CROSS[1])
    c.move_to(*KERB_L); c.line_to(*pl); c.line_to(*pr); c.line_to(*KERB_R); c.line_to(1230, H); c.line_to(700, H); c.close_path(); c.set_source_rgb(*hx('6f7b8f')); c.fill()
    for p, q in ((KERB_L, pl), (KERB_R, pr)):
        c.move_to(*p); c.line_to(*q); c.set_source_rgb(*INK); c.set_line_width(LW_MID); c.stroke()
    kl = (KERB_L[0] - 26, KERB_L[1]); c.move_to(*kl); c.line_to(*kerb_at(kl, CROSS[1])); c.line_to(*pl); c.line_to(*KERB_L); c.close_path()
    c.set_source_rgb(*hx('e6ebf1')); c.fill()                                                     # the kerb stones on the church side
    mid = ((KERB_L[0] + KERB_R[0]) / 2, (KERB_L[1] + KERB_R[1]) / 2)
    for t0, t1 in ((0, .1), (.2, .28), (.38, .44), (.52, .55)):                                    # centre dashes, stopping before the junction
        p0, p1 = depth(mid, 1 - t0), depth(mid, 1 - t1); w0, w1 = 9 * (1 - t0), 9 * (1 - t1)
        c.move_to(p0[0] - w0, p0[1]); c.line_to(p1[0] - w1, p1[1]); c.line_to(p1[0] + w1, p1[1]); c.line_to(p0[0] + w0, p0[1]); c.close_path()
        c.set_source_rgb(*hx('e4e8ef')); c.fill()
    for i in range(5):                                                                             # a zebra crossing on the cross street
        x = 800 + i * 44; c.rectangle(x, CROSS[0] + 10, 24, CROSS[1] - CROSS[0] - 20); c.set_source_rgba(1, 1, 1, .7); c.fill()
    casino(c, B)                                                                                   # MID-BACK
    # MID: the church. Its side wall is one plain plane along the street; its front faces the camera; a cross on the gable
    top, bot = (620, 470), (620, 1400)
    k = (CROSS[1] - VP[1]) / (NEAR_Y - VP[1]) + .02
    c.move_to(*top); c.line_to(*depth(top, k)); c.line_to(*depth(bot, k)); c.line_to(*bot); c.close_path(); fs(c, hx('c3ceda'), LW_MID)
    c.move_to(*bot); c.line_to(*depth(bot, k)); c.line_to(depth(bot, k)[0], depth(bot, k)[1] + 6); c.line_to(bot[0], bot[1] + 18); c.close_path()
    c.set_source_rgba(0, 0, .1, .15); c.fill()
    c.move_to(-20, 560); c.line_to(300, 466); c.line_to(640, 560); c.line_to(640, 1400); c.line_to(-20, 1400); c.close_path(); fs(c, hx('dfe6ee'), LW_MID + 2)
    for i in range(7):
        y = 640 + i * 110; c.move_to(0, y); c.line_to(620, y); c.set_source_rgb(*hx('c4cfdb')); c.set_line_width(3); c.stroke()
    rr(c, 290, 372, 20, 100, 4); fs(c, GOLD, 4); rr(c, 264, 396, 72, 18, 4); fs(c, GOLD, 4)          # the cross
    ell(c, 300, 620, 84, 84); fs(c, hx('eef2f6'), LW_MID + 1); ell(c, 300, 620, 64, 64); fs(c, hx('5b7fb3'), 5)
    for kk in range(8):
        a = kk * math.pi / 4; c.move_to(300, 620); c.line_to(300 + 64 * math.cos(a), 620 + 64 * math.sin(a)); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
    ell(c, 300, 620, 17, 17); fs(c, GOLD, 4)
    rr(c, 150, 728, 300, 96, 14); fs(c, hx('2f4a3a'), LW_MID + 1)                                  # GOD SAVES board
    rr(c, 160, 738, 280, 76, 10); c.set_source_rgb(*hx('f2e3b3')); c.set_line_width(3); c.stroke()
    text(c, 'GOD SAVES', 300, 776, 50, hx('f2e3b3'), boxes=B, name='board_god_saves')
    rr(c, 70, 860, 460, 540, 30); fs(c, hx('eef2f6'), LW_MID + 2)
    c.move_to(120, 1390); c.line_to(120, 1080); c.arc(300, 1080, 180, math.pi, 2 * math.pi); c.line_to(480, 1390); c.close_path(); fs(c, hx('7a4a35'), LW_MID + 2)
    c.move_to(300, 905); c.line_to(300, 1390); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    for x in (165, 210, 390, 435): c.move_to(x, 1100); c.line_to(x, 1380); c.set_source_rgb(*hx('643a29')); c.set_line_width(4); c.stroke()
    for x in (270, 330): ell(c, x, 1230, 10, 10); fs(c, GOLD, 4)
    for x in (24, 530):
        c.rectangle(x - 30, 850, 30, 550); c.set_source_rgba(0, 0, .1, .1); c.fill()               # cast shadow, falling left (sun upper right)
        rr(c, x, 840, 52, 560, 10); fs(c, hx('f6f8fa'), LW_MID + 1)
        c.rectangle(x + 6, 850, 10, 540); c.set_source_rgba(0, 0, .1, .1); c.fill()                # shaded left side
    # FRONT: four steps, ending clear of the road's kerb
    n = 4
    for i in range(n):
        y0 = STEPS_TOP + i * (STEPS_BOT - STEPS_TOP) / n; h = (STEPS_BOT - STEPS_TOP) / n
        xr = kerb_at((KERB_L[0] - 26, KERB_L[1]), y0 + h)[0] - 14
        rr(c, -40, y0, xr + 40, h + 8, 6); fs(c, hx('c7d1dd'), LW_FRONT - 1)
        c.rectangle(-40, y0 + 4, xr + 36, 12); c.set_source_rgb(*hx('f1f4f8')); c.fill()
        c.rectangle(-40, y0 + h - 8, xr + 36, 12); c.set_source_rgba(0, 0, .1, .12); c.fill()
    return B

def casino(c, B):
    """The casino on its own pavement behind the cross street, facing the camera, at depth CASINO_K: thinner lines."""
    x0, x1, top, base = 650, 1110, 470, CASINO_BASE
    rr(c, x0, top, x1 - x0, base - top, 8); fs(c, hx('5a1d4a'), LW_MID - 1)
    for wx in (700, 990):                                                                          # lit windows with frames and curtains
        rr(c, wx - 38, 660, 76, 100, 8); fs(c, hx('3a1030'), 3)
        rr(c, wx - 30, 668, 60, 84, 5); fs(c, hx('ffd98a'), 0)
        c.move_to(wx - 30, 668); c.curve_to(wx - 14, 700, wx - 22, 730, wx - 30, 752); c.close_path(); c.set_source_rgb(*hx('c0273a')); c.fill()
        c.move_to(wx + 30, 668); c.curve_to(wx + 14, 700, wx + 22, 730, wx + 30, 752); c.close_path(); c.fill()
        c.move_to(wx, 668); c.line_to(wx, 752); c.move_to(wx - 30, 710); c.line_to(wx + 30, 710); c.set_source_rgb(*hx('3a1030')); c.set_line_width(3); c.stroke()
    for i in range(12): ell(c, x0 + 26 + i * (x1 - x0 - 52) / 11, top + 22, 8, 8); fs(c, GOLD if i % 2 else CREAM, 2)
    rr(c, 722, 498, 244, 146, 16); fs(c, hx('2a0a24'), 4)
    text(c, 'CASINO', 844, 540, 56, GOLD, stroke=6, scol=hx('8a1d55'), boxes=B, name='casino_neon')
    text(c, 'WE TAKE', 844, 604, 40, hx('ff8fc4'), boxes=B, name='casino_we_take')
    g = cairo.RadialGradient(842, 900, 40, 842, 940, 280); g.add_color_stop_rgba(0, 1, .85, .45, .5); g.add_color_stop_rgba(1, 1, .85, .45, 0)
    c.rectangle(x0, 640, x1 - x0, base - 600); c.set_source(g); c.fill()                         # the door's light spill
    dh = int(1.3 * 740 * CASINO_K); dtop = base - dh                                               # the door: 1.3x a person at this depth
    c.move_to(774, base); c.line_to(774, dtop + 68); c.arc(842, dtop + 68, 68, math.pi, 2 * math.pi); c.line_to(910, base); c.close_path(); fs(c, hx('ffd98a'), LW_MID - 1)
    c.move_to(842, dtop); c.line_to(842, base); c.set_source_rgba(.6, .4, .1, .5); c.set_line_width(3); c.stroke()
    c.move_to(774, base); c.line_to(910, base); c.line_to(940, CROSS[0]); c.line_to(744, CROSS[0]); c.close_path(); fs(c, hx('c0273a'), 3)   # carpet: pavement only
    c.rectangle(x0, base, x1 - x0, CROSS[0] - base); c.set_source_rgba(0, 0, .1, .06); c.fill()
    c.move_to(x0, base); c.line_to(x1, base); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()

# ====================================================================== the slot face (insert, laptop, street sign)
REST = ('cherry', 'bar', 'lemon')                                       # what the reels show at rest: 777 is an event

def symbol(c, s, cx, cy, size, boxes=None, name=None):
    if s == 'cherry':
        c.move_to(cx - size * .2, cy + size * .05); c.curve_to(cx - size * .1, cy - size * .3, cx + size * .05, cy - size * .38, cx + size * .2, cy - size * .4)
        c.move_to(cx + size * .2, cy + size * .1); c.curve_to(cx + size * .15, cy - size * .15, cx + size * .18, cy - size * .3, cx + size * .2, cy - size * .4)
        c.set_source_rgb(*hx('3f7a3a')); c.set_line_width(max(2, size * .05)); c.stroke()
        for dx, dy in ((-.2, .2), (.2, .25)): ell(c, cx + dx * size, cy + dy * size, size * .2, size * .2); fs(c, RED, max(2, size * .035))
    elif s == 'lemon':
        ell(c, cx, cy, size * .36, size * .26); fs(c, hx('ffe14d'), max(2, size * .035))
        ell(c, cx - size * .12, cy - size * .08, size * .08, size * .04); c.set_source_rgba(1, 1, 1, .6); c.fill()
    elif s == 'bar':
        rr(c, cx - size * .4, cy - size * .17, size * .8, size * .34, size * .06); fs(c, INK, max(2, size * .03))
        text(c, 'BAR', cx, cy, size * .26, GOLD, boxes=boxes, name=name)
    else:
        text(c, s, cx, cy, size * 1.02, RED if s == '7' else hx('2f9e5a'), stroke=max(2, size * .04), boxes=boxes, name=name)

def slot_face(c, cx, cy, w, reels=REST, counter='$100', boxes=None):
    """The planted joke: three reels and a win meter, width w, (cx, cy) = top centre of the reel window."""
    rw, gap = w * .29, w * .035; x0 = cx - (3 * rw + 2 * gap) / 2; rh = rw * 1.35
    rr(c, x0 - gap * 1.6, cy - gap * 1.6, 3 * rw + 2 * gap + gap * 3.2, rh + gap * 3.2, w * .05); fs(c, hx('20162e'), max(3, w * .012))
    for i, s in enumerate(reels):
        x = x0 + i * (rw + gap); rr(c, x, cy, rw, rh, w * .03); fs(c, CREAM, max(3, w * .012))
        c.save(); rr(c, x, cy, rw, rh, w * .03); c.clip()
        g = cairo.LinearGradient(0, cy, 0, cy + rh); g.add_color_stop_rgba(0, 0, 0, .1, .22); g.add_color_stop_rgba(.25, 0, 0, 0, 0)
        g.add_color_stop_rgba(.75, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, .1, .22); c.set_source(g); c.paint(); c.restore()   # drum curvature
        symbol(c, s, x + rw / 2, cy + rh / 2, rw, boxes=boxes, name='reel%d' % i)
    if counter:
        rr(c, cx - w * .42, cy + rh + gap * 3.2, w * .84, w * .16, w * .03); fs(c, hx('0c1020'), max(3, w * .01))
        text(c, counter, cx, cy + rh + gap * 3.2 + w * .08, w * .1, GREEN, boxes=boxes, name='counter')

# ====================================================================== CASINO insert: a real machine on the floor
MACH = dict(x0=150, x1=850, top=470, bot=1640, side=90)               # the front face; the side panel slants right
CASINO_STATE = ['rest']                                                   # stage 8: 'rest' | 'coin' (the coin half in the slot) | '777' (the win)
COIN_SLOT = (650, 1190)                                                 # the coin's match-cut target (shot 9 > 10)
CASINO_LOOK = [True]            # T10 audit (Tomas 20 Dec, "what correlates"): the back machines and carpet dimmed, no dark panel behind the coin, no coin icon, SPIN less glossy, JACKPOT dim until the win
CASINO_WIN = [None]             # T10: None = by CASINO_STATE; else (lit 0/1, bulbs lit 0..13)
CASINO_REELS, CASINO_COUNTER, CASINO_SPIN = [None], [None], [None]       # T10 (opt-in, None = by CASINO_STATE as before): the reels, the counter, and (indexes, phase) of reels shown spinning
LEVER = (950, 880)                                                      # the lever's pivot on the side panel
FLOOR_C = 1600

def coin_icon(c, x, y, r):
    ell(c, x, y, r, r); fs(c, hx('e8a63a'), 3); ell(c, x, y, r * .72, r * .72); c.set_source_rgb(*GOLD); c.fill()
    text(c, '$', x, y, r * 1.2, hx('8a5a10'))

def neighbour(c, cx, k, col):
    """A machine further back: a smaller cabinet, a dim topper, three small reel windows, bulbs off; washed, thin lines."""
    w, h = 360 * k, 900 * k; x, y = cx - w / 2, FLOOR_C - h
    rr(c, x, y, w, h, 36 * k); fs(c, wash(hx(col), .45, hx('3b1a44')), LW_BACK)
    rr(c, x + 40 * k, y - 60 * k, w - 80 * k, 80 * k, 26 * k); fs(c, wash(hx('3a0f2a'), .3, hx('3b1a44')), LW_BACK)
    for i in range(3):
        rr(c, x + (38 + i * 98) * k, y + 140 * k, 82 * k, 110 * k, 10 * k); fs(c, wash(CREAM, .45, hx('3b1a44')), LW_BACK)
    for i in range(7): ell(c, x + (40 + i * 47) * k, y + 90 * k, 6 * k, 6 * k); c.set_source_rgba(1, .85, .5, .35); c.fill()
    if not CASINO_LOOK[0]: rr(c, x + 70 * k, y + 380 * k, w - 140 * k, 90 * k, 14 * k); fs(c, wash(hx('20162e'), .3, hx('3b1a44')), LW_BACK)
    else: rr(c, x - 8, y - 70 * k, w + 16, h + 80 * k, 36 * k); c.set_source_rgba(*hx('3b1a44'), .38); c.fill()   # 35-40 % less contrast

def casino_insert(c):
    B = {}
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *hx('2a0d3a')); g.add_color_stop_rgb(1, *hx('6e1f4f')); c.set_source(g); c.paint()
    for i in range(6):                                                                              # BACK: warm lamps on the far wall
        x = 90 + i * 180; g = cairo.RadialGradient(x, 560, 4, x, 560, 120); g.add_color_stop_rgba(0, 1, .8, .45, .35); g.add_color_stop_rgba(1, 1, .8, .45, 0)
        c.rectangle(x - 130, 430, 260, 260); c.set_source(g); c.fill()
    neighbour(c, 20, .85, '8a2a55'); neighbour(c, 1060, .85, '2a5a8a')                             # partly visible, each side
    # FRONT floor: the carpet in perspective (diamonds grow toward the camera)
    c.rectangle(0, FLOOR_C, W, H - FLOOR_C); c.set_source_rgb(*hx('7a1630')); c.fill()
    y, k = FLOOR_C + 16, .5
    while y < H + 40:
        step = 90 * k
        for i in range(-12, 13):
            x = 540 + i * step + (step / 2 if int((y - FLOOR_C) / 7) % 2 else 0); s_ = 16 * k
            c.move_to(x, y - s_); c.line_to(x + s_, y); c.line_to(x, y + s_); c.line_to(x - s_, y); c.close_path(); c.set_source_rgb(*(wash(hx('c9973a'), .25, hx('7a1630')) if CASINO_LOOK[0] else hx('c9973a'))); c.fill()
        y += 60 * k; k *= 1.28
    c.move_to(0, FLOOR_C); c.line_to(W, FLOOR_C); c.set_source_rgb(*INK); c.set_line_width(LW_MID); c.stroke()
    m = MACH; shadow(c, (m['x0'] + m['x1'] + m['side']) / 2, m['bot'] + 6, 420, .4)
    c.move_to(m['x1'], m['top'] + 40); c.line_to(m['x1'] + m['side'], m['top'] + 80); c.line_to(m['x1'] + m['side'], m['bot'] - 20); c.line_to(m['x1'], m['bot']); c.close_path(); fs(c, hx('9d1734'), LW_FRONT)
    rr(c, m['x0'], m['top'], m['x1'] - m['x0'], m['bot'] - m['top'], 60); fs(c, hx('d62247'), LW_FRONT)
    rr(c, m['x0'] + 34, m['top'] + 34, m['x1'] - m['x0'] - 68, m['bot'] - m['top'] - 68, 40); fs(c, hx('690f38'), 6)
    rr(c, m['x0'] + 34, m['top'] + 34, m['x1'] - m['x0'] - 68, m['bot'] - m['top'] - 68, 40); c.set_source_rgb(*GOLD); c.set_line_width(4); c.stroke()
    # the JACKPOT topper: unlit at rest, still legible (gold on dark plum, not brown on black)
    rr(c, m['x0'] + 90, 372, m['x1'] - m['x0'] - 180, 112, 40); fs(c, hx('4a1238'), LW_FRONT)
    win = CASINO_STATE[0] == '777'
    lit, bulbs = CASINO_WIN[0] if CASINO_WIN[0] else ((1, 13) if win else (0, 13 if not CASINO_LOOK[0] else 0))
    if CASINO_LOOK[0] and lit:                                                                     # the win: the topper lit gold, a glow behind the word
        g = cairo.RadialGradient((m['x0'] + m['x1']) / 2, 428, 10, (m['x0'] + m['x1']) / 2, 428, 300); g.add_color_stop_rgba(0, 1, .85, .3, .55); g.add_color_stop_rgba(1, 1, .85, .3, 0)
        c.rectangle(m['x0'], 300, m['x1'] - m['x0'], 260); c.set_source(g); c.fill()
    jcol = (GOLD if lit else wash(hx('c9a24a'), .3, hx('4a1238'))) if CASINO_LOOK[0] else hx('c9a24a')
    text(c, 'JACKPOT', (m['x0'] + m['x1']) / 2, 428, 74, jcol, stroke=6, scol=hx('2a0a1f'), boxes=B, name='topper_jackpot')
    for i in range(13):
        on = i < bulbs or not CASINO_LOOK[0]
        ell(c, m['x0'] + 70 + i * (m['x1'] - m['x0'] - 140) / 12, m['top'] + 70, 11, 11); fs(c, (GOLD if i % 2 else CREAM) if on else wash(CREAM, .45, hx('690f38')), 3)
    slot_face(c, (m['x0'] + m['x1']) / 2, 600, 640, CASINO_REELS[0] or (('7', '7', '7') if win else REST),
              counter=CASINO_COUNTER[0] or ('$1,000,000' if win else ('$0' if CASINO_LOOK[0] else '0')), boxes=B)
    if CASINO_LOOK[0] and lit:                                                                     # the gold win frame round the reels (as in shot 2), inside the bulb row
        w_ = 640; rw, gap = w_ * .29, w_ * .035; x0 = (m['x0'] + m['x1']) / 2 - (3 * rw + 2 * gap) / 2; rh = rw * 1.35
        for lw_, col in ((26, INK), (16, GOLD)):
            rr(c, x0 - gap * 1.7, 600 - gap * 1.7, 3 * rw + 2 * gap + gap * 3.4, rh + gap * 3.4, w_ * .05); c.set_source_rgb(*col); c.set_line_width(lw_); c.stroke()
    if CASINO_SPIN[0]:
        import props as P_
        for i in CASINO_SPIN[0][0]: P_.reel_blur(c, (m['x0'] + m['x1']) / 2, 600, 640, i, CASINO_SPIN[0][1])
    # the controls shelf: SPIN, and the coin slot marked with a coin and an arrow (the match-cut target)
    rr(c, m['x0'] + 60, 1110, m['x1'] - m['x0'] - 120, 170, 24); fs(c, hx('3a0f2a'), 6)
    ell(c, 330, 1195, 74, 74); fs(c, RED, 7); ell(c, 330, 1185, 60, 56); c.set_source_rgba(1, 1, 1, .07 if CASINO_LOOK[0] else .18); c.fill()
    text(c, 'SPIN', 330, 1195, 40, CREAM, stroke=5, scol=hx('8a0f20'), boxes=B, name='spin')
    rr(c, COIN_SLOT[0] - 140, COIN_SLOT[1] - 58, 280, 116, 22); fs(c, GOLD, 7)
    rr(c, COIN_SLOT[0] - 22, COIN_SLOT[1] - 44, 44, 88, 14); fs(c, INK, 5)                         # a vertical coin mouth, coin-shaped
    if not CASINO_LOOK[0]: coin_icon(c, COIN_SLOT[0] - 86, COIN_SLOT[1], 26)
    if CASINO_STATE[0] == 'coin':                                                                  # the coin half into the slot, on edge
        c.save(); c.rectangle(0, 0, W, COIN_SLOT[1] - 30); c.clip(); c.translate(COIN_SLOT[0], COIN_SLOT[1] - 70); coin_icon(c, 0, 0, 62); c.restore()   # big enough to read at 270 px, its lower part already in
    c.move_to(COIN_SLOT[0] - 52, COIN_SLOT[1]); c.line_to(COIN_SLOT[0] - 32, COIN_SLOT[1]); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    c.move_to(COIN_SLOT[0] - 40, COIN_SLOT[1] - 9); c.line_to(COIN_SLOT[0] - 30, COIN_SLOT[1]); c.line_to(COIN_SLOT[0] - 40, COIN_SLOT[1] + 9); c.stroke()
    # the payout tray: a chrome scoop sticking out of the cabinet, open at the top, its lip toward the camera
    c.move_to(m['x0'] + 150, 1430); c.line_to(m['x1'] - 150, 1430); c.line_to(m['x1'] - 120, 1540); c.line_to(m['x0'] + 120, 1540); c.close_path(); fs(c, hx('c9d2de'), 7)
    rr(c, m['x0'] + 170, 1400, m['x1'] - m['x0'] - 340, 60, 18); fs(c, hx('1a1d26'), 5)          # the dark opening it pays out of
    c.move_to(m['x0'] + 128, 1512); c.line_to(m['x1'] - 128, 1512); c.set_source_rgba(1, 1, 1, .7); c.set_line_width(5); c.stroke()
    # the lever on the side panel: a chrome arm and a red ball
    rr(c, LEVER[0] - 22, LEVER[1] - 30, 44, 90, 14); fs(c, hx('c9d2de'), 6)
    c.move_to(*LEVER); c.line_to(LEVER[0] + 34, LEVER[1] - 300); c.set_source_rgb(*INK); c.set_line_width(26); c.stroke()
    c.move_to(*LEVER); c.line_to(LEVER[0] + 34, LEVER[1] - 300); c.set_source_rgb(*hx('dde4ee')); c.set_line_width(14); c.stroke()
    ell(c, LEVER[0] + 34, LEVER[1] - 318, 40, 40); fs(c, RED, 7); ell(c, LEVER[0] + 22, LEVER[1] - 332, 12, 9); c.set_source_rgba(1, 1, 1, .6); c.fill()
    return B

# ====================================================================== render, marks, gate
SETS = dict(home=(home, HOME_PROPS, HOME_MARKS, HOME_H, 'OUR MONEY'),
            street=(street, STREET_PROPS, STREET_MARKS, STREET_H, 'ITS MONEY'),
            casino=(casino_insert, [('coin', COIN_SLOT, 'robot pinch > slot', 'match-cut target (9 > 10)'),
                                    ('lever', LEVER, 'cabinet side', 'rest > pulled (10)')], {}, {}, 'ITS MONEY'))

def draw(name, bar=True):
    fn, *_, label = SETS[name]
    S = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(S); B = fn(c)
    if bar: F.topbar(c, label); B['title_bar'] = (64, 218, 956, 222 + 142 * F.BARK)
    return S, B

def marks(name):
    S, B = draw(name); c = cairo.Context(S); _, props, mk, hts, _ = SETS[name]
    c.rectangle(*SAFE[:2], SAFE[2] - SAFE[0], SAFE[3] - SAFE[1]); c.set_source_rgba(.2, .9, .4, .9); c.set_line_width(3); c.set_dash([14, 10]); c.stroke(); c.set_dash([])
    c.rectangle(0, 1700, W, 220); c.set_source_rgba(1, .2, .2, .18); c.fill()
    for b in B.values(): c.rectangle(b[0], b[1], b[2] - b[0], b[3] - b[1]); c.set_source_rgba(1, .3, .9, .95); c.set_line_width(3); c.stroke()
    rows = []
    for nm, (x, y) in mk.items():                                                                  # size-rule height bars
        if nm in hts:
            c.move_to(x + 22, y); c.line_to(x + 22, y - hts[nm]); c.set_source_rgba(.1, .45, .8, .9); c.set_line_width(6); c.stroke()
            c.move_to(x + 10, y - hts[nm]); c.line_to(x + 34, y - hts[nm]); c.stroke()
    for i, (nm, (x, y), par, st) in enumerate(props, 1):
        ell(c, x, y, 17, 17); c.set_source_rgb(.85, .12, .12); c.fill(); text(c, str(i), x, y, 22, (1, 1, 1), font='DejaVu Sans')
        rows.append(('%d  %s  on %s: %s' % (i, nm, par, st), (1, .75, .75)))
    for j, (nm, (x, y)) in enumerate(mk.items()):
        k = 'ABCDEFGH'[j]; ell(c, x, y, 17, 17); c.set_source_rgb(.1, .45, .8); c.fill(); text(c, k, x, y, 22, (1, 1, 1), font='DejaVu Sans')
        rows.append(('%s  mark: %s%s' % (k, nm, ('  (bar = %d px tall)' % hts[nm]) if nm in hts else ''), (.7, .9, 1)))
    rr(c, 20, 1726, 1040, 18 + 26 * len(rows), 14); c.set_source_rgba(0, 0, 0, .72); c.fill()
    for i, (t, col) in enumerate(rows):
        c.select_font_face('DejaVu Sans', 0, 1); c.set_font_size(17); c.move_to(36, 1752 + i * 26); c.set_source_rgb(*col); c.show_text(t[:104])
    return S

def small(S, w):
    k = w / W; T = cairo.ImageSurface(cairo.FORMAT_RGB24, w, int(H * k)); c = cairo.Context(T); c.scale(k, k); c.set_source_surface(S, 0, 0)
    c.get_source().set_filter(cairo.FILTER_BEST); c.paint(); return T

def contact(sheets, title='G1 v3'):
    """Each set: the set at 432 px, its marks at 432 px, the set at 270 px."""
    pad = 24; cw = 432; ch = int(H * cw / W); sw = 270
    S = cairo.ImageSurface(cairo.FORMAT_RGB24, pad + len(sheets) * (2 * cw + sw + 3 * pad), pad * 3 + ch + 60)
    c = cairo.Context(S); c.set_source_rgb(*hx('101829')); c.paint(); x = pad
    for nm, (full, mk) in sheets.items():
        c.select_font_face('Lilita One'); c.set_font_size(32); c.move_to(x, pad + 36); c.set_source_rgb(*GOLD)
        c.show_text('%s  %s  (set | marks | 270 px)' % (title, nm.upper()))
        for img, w in ((full, cw), (mk, cw), (full, sw)):
            T = small(img, w); c.set_source_surface(T, x, pad + 50); c.paint(); x += w + pad
    return S

if __name__ == '__main__':
    ok, sheets = True, {}
    for nm in SETS:
        S, B = draw(nm); S.write_to_png(os.path.join(OUT, 'mmr5_g1_%s.png' % nm))
        small(S, 270).write_to_png(os.path.join(OUT, 'mmr5_g1_%s_270.png' % nm))
        M = marks(nm); M.write_to_png(os.path.join(OUT, 'mmr5_g1_%s_marks.png' % nm)); sheets[nm] = (S, M)
        for k, (x0, y0, x1, y1) in B.items():
            good = x0 >= SAFE[0] and x1 <= SAFE[2] and y0 >= SAFE[1] and y1 <= SAFE[3]; ok &= good
            print('%-7s %-16s %4d-%4d x %4d-%4d  %s' % (nm, k, x0, x1, y0, y1, 'in zone' if good else 'OUTSIDE'))
    contact(sheets).write_to_png(os.path.join(OUT, 'mmr5_g1_sheet.png'))
    print('GATE PASS' if ok else 'GATE FAIL'); sys.exit(0 if ok else 1)
