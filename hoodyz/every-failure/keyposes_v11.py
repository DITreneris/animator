"""Every Failure - key poses v11 (28 Nov; Tomas: a - the fall is HIS showing off). BROKE is not part of the bridge: it is a stone he dropped
short on his ledge during the throws (planted from key 2). The robot picks it up and hands it over ("You dropped this!"); Hoody, for her camera,
jumps onto the middle of the bridge with BROKE held over his head - his landing breaks the right shelf and FAIL turns. The deck top is
LOST + FIRED. keyposes_v10.py is untouched.

v10 notes: Every Failure - key poses v10 (28 Nov, after the v9 cold test: both viewers blamed the robot): key 6 - it walks back over the bridge
towards him carrying BROKE, the hole in the deck behind it; key 7 - HIS foot on the gap (fixed-bone step) as the right shelf breaks and FAIL
starts to turn, the robot on the steps with BROKE; key 5 - the close-up with the set behind him. keyposes_v9.py is untouched.

v9 notes: Every Failure - key poses v9 (28 Nov): the v3 story on the approved frame 0 (frame0_v8): the cast 25 % smaller, steps on the left, the
crevasse wide and deep, Eva with a phone (film / scroll / selfie / shoot), the medal on the sign, the bar capsule only while IT wins (1c).
Stones are the v8 stones scaled 1.2 about the crevasse's top centre (they still jam: FAIL is wider than the gap at its depth).
8 keys. Writes key_v9_N.png and keys_v9_sheet.png. Earlier keyposes files are untouched."""
import os, sys, math, cairo
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import frame0 as F, frame0_v4 as F4, frame0_v5 as F5, frame0_v8 as F8, cast_v5 as CV, collapse as CO
from pit_v1 import FAILS, REJ, DECKS
from keyposes import A, TL, slab
from keyposes_v6 import big_medal
from frame0 import W, H, GL, INK, WHITE, hx, ell, fs, txt, rock

K, DY, PC, PK = F8.K, F8.DY, F8.PC, F8.PK
HS7, AS7 = F8.HS7, F8.AS7
HX, AX, EX, SX = F8.HX7, F8.AX7, F8.EX7 + 24, F8.SX7
STEP_GY = F8.STEPS[1][2]
SK = 1.2                                                        # stones: uniform scale about (PC, GL)
DECK = GL - 7

def scr(p): return (p[0], p[1] - DY)                            # set -> screen (for bubbles)

def stones(c, upto=6, broke=True):
    c.save(); c.translate(PC, GL); c.scale(SK, SK); c.translate(-PC, -GL)
    w, x, y, sx, sy, r = FAILS; CO.shade_slab(c, x, y, sx, sy, w, r); CO.wall_cracks(c, x, y, sx, sy)
    c.move_to(*CO.LEDGE[0]); [c.line_to(*p) for p in CO.LEDGE[1:]]; c.close_path(); c.set_source_rgb(*hx('8f6338')); c.fill()
    if upto >= 2:
        for w, x, y, s_ in CO.SM[2:]: rock(c, x, y, s_, w, rot=(x % 7 - 3) * .06)
    if upto >= 3: w, x, y, sx, sy, r = REJ; CO.shade_slab(c, x, y, sx, sy, w, r)
    if upto >= 4:
        for w, x, y, s_ in CO.SM[:2]:
            if w == 'NO' and upto < 5: continue
            rock(c, x, y, s_, w, rot=(x % 7 - 3) * .06)
    if upto >= 5:
        for d in DECKS: CO.shade_slab(c, *d[1:3], *d[3:5], 'LOST' if d[0] == 'BROKE' else d[0], d[5])
    c.restore()

def scene(c, sign=0.0, medal_on_pole=True):
    F8.set_(c)
    if sign > 0:
        c.save(); c.rectangle(0, 0, W, H + DY); c.rectangle(SX - 80, 470 + DY + 60, 22, H + DY); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.clip(); c.set_fill_rule(cairo.FILL_RULE_WINDING)
        F.success_sign(c, SX, 470 + DY, sign); c.restore()
    else: F8.sign1(c, SX, 470 + DY)
    if medal_on_pole: F5.pole_medal(c, SX - 96, 470 + DY + 80, k=.8)

def dropped(c):                                                  # BROKE, dropped short on his ledge during the throws
    slab(c, 262, GL - 18, .42, .34, 'BROKE', .12)

def eva(c, pose, expr='evacalm', gaze=-26, tilt=0, flash=0.0, x=EX):
    F.shadow(c, x - 24, 56); CV.eva2(c, x, GL, HS7, expr, pose=pose, gaze=gaze, head_tilt=tilt, flash=flash)

def robot(c, x, gy, **kw):
    F.shadow(c, x, 44, gy); A.myai(c, x, gy, AS7, **kw)

def hoody(c, expr, arms, gaze=0, crouch=0, x=HX, lean=0.0, step=None):
    F.shadow(c, x + 8, 74)
    c.save(); c.translate(x, GL); c.rotate(lean); c.translate(-x, -GL)
    out = CV.hoody2(c, x, GL, HS7, expr, 'light', gaze=gaze, arms=arms, crouch=crouch, step=step); c.restore(); return out

def ear(x=HX):                                                  # screen coords: beside his ear, mouth height
    hy = GL - 300 * HS7 - 332 * HS7
    return scr((x + 150 * HS7 + TL.GAP, hy + 40 * HS7))

def bar(c, label):
    if label: F.topbar(c, label)
    else: F8.bar_plain(c)

# ---------------- keys (each draws in set coordinates under translate(0, -DY); bubbles after, in screen coordinates)
def k1(c):
    S = F8.draw(capsule=False); c.set_source_surface(S, 0, 0); c.paint()
    TL.bubble(c, ['EVERY FAILURE...'], 10, ear(), cy=1000, cx=640, size=48, bend=-.1); return None

def k2(c):                                                       # ~2.5 s: FAIL jammed; he poses with LATE; she scrolls, bored
    c.save(); c.translate(0, -DY)
    scene(c); stones(c, upto=3)
    eva(c, 'both2', 'dismissive', gaze=0, tilt=-.2)
    robot(c, AX, STEP_GY, eye='open', look=(16, -16))
    hands, rc = hoody(c, 'smug', ('hip', 'stone'), gaze=18)
    F.rock(c, rc[0], rc[1], .62, 'LATE', rot=.06); CV.under_grip(c, hands[1][0], hands[1][1], 60 * HS7, CV.SKIN_H, 'tips')
    dropped(c)                                                   # in front of his feet
    c.restore()
    TL.bubble(c, ['...BUILDS SUCCESS!'], 10, ear(), cy=1000, cx=640, size=48, bend=-.1); return 'plain'

def k3(c):                                                       # ~5 s: the bridge done; he poses, eyes shut; it simply walks; she lifts the phone at IT
    c.save(); c.translate(0, -DY)
    scene(c); stones(c, upto=6)
    eva(c, 'out2', 'notices', gaze=-34)
    hoody(c, 'happy', ('pocket', 'diag'))
    robot(c, 560, DECK, eye='happy', walk=1.2)
    dropped(c)                                                   # in front of his feet
    c.restore()
    TL.bubble(c, ['SUCCESS!'], 10, scr((HX - 10, GL - 300 * HS7 - 332 * HS7 - 110 * HS7)), cy=560, cx=250, size=56, bend=.05); return 'plain'

def k4(c):                                                       # ~8 s: the medal on IT, a selfie with IT; "We did it!" - he still in the pose
    c.save(); c.translate(0, -DY)
    scene(c, sign=1.0, medal_on_pole=False); stones(c, upto=6)
    rx = 820
    robot(c, rx, GL, eye='happy', arms=('wave', 'down'), look=(-12, 0)); big_medal(c, rx, GL, AS7)
    eva(c, 'selfie', 'laugh', gaze=-20, x=EX + 20)
    hoody(c, 'shock', ('pocket', 'diag'), gaze=14)
    dropped(c)                                                   # in front of his feet
    c.restore()
    TL.bubble(c, ['WE DID IT!'], 10, scr(TL.robot_top(rx, GL, AS7, -1, dx=40)), cy=560, cx=520, size=58, bend=.1); return 'ITS WIN'

def k5(c):                                                       # ~9 s: close-up - disbelief, realisation, quiet rage (one of three)
    c.save(); c.translate(540, 1150); c.scale(2.2, 2.2); c.translate(-HX - 60, -(GL - 360)); scene(c, sign=1.0, medal_on_pole=False); stones(c, upto=6); c.restore()
    c.rectangle(0, 0, W, H); c.set_source_rgba(1, .95, .85, .35); c.fill()                       # a soft haze: the set behind, out of focus
    s = 2.1; gy = 1000 + 300 * s + 332 * s
    CV.hoody2(c, 540, gy, s, 'deadpan', 'light', arms=('rest', 'rest'))
    return 'ITS WIN'

def k6(c):                                                       # ~10.5 s: back on his side it picks up the stone he dropped and hands it over
    c.save(); c.translate(0, -DY)
    scene(c, medal_on_pole=False); stones(c, upto=6)
    eva(c, 'both2', 'amused', gaze=0, tilt=-.15)
    hoody(c, 'calm', ('rest', 'ease'), gaze=-10)
    rx, ry = 168, F8.STEPS[2][2]
    A_ = __import__('keyposes').A; hl = A_.hand_at(rx, ry, AS7, -1, 'offer'); hr = A_.hand_at(rx, ry, AS7, 1, 'offer')
    robot(c, rx, ry, eye='happy', arms=('offer', 'offer'), look=(14, -14)); big_medal(c, rx, ry, AS7, k=1.5)
    slab(c, (hl[0] + hr[0]) / 2 + 6, (hl[1] + hr[1]) / 2 - 14, .36, .3, 'BROKE', .06)
    for h in (hl, hr): ell(c, h[0], h[1] - 3, 9, 9); fs(c, WHITE, 4)
    c.restore()
    TL.bubble(c, ['YOU DROPPED', 'THIS!'], 10, scr(TL.robot_top(rx, ry, AS7, 1, dx=40)), cy=560, cx=300, size=50, bend=-.05); return 'ITS WIN'

def k7(c):                                                       # ~12 s: for her camera he JUMPS onto the bridge with BROKE over his head - the landing breaks the shelf
    c.save(); c.translate(0, -DY)
    scene(c, medal_on_pole=False)
    c.save(); c.translate(PC, GL); c.scale(SK, SK); c.translate(-PC, -GL)
    w, x, y, sx, sy, r = FAILS; CO.shade_slab(c, x + 10, y + 30, sx, sy, w, r + .4)              # the cork: its right end dropping
    c.save(); c.translate(560, GL + 240); c.rotate(.04); c.translate(-560, -GL - 236)
    for w_, x_, y_, s_ in CO.SM[2:]: rock(c, x_, y_, s_, w_, rot=(x_ % 7 - 3) * .06)
    w, x, y, sx, sy, r = REJ; CO.shade_slab(c, x, y, sx, sy, w, r)
    for w_, x_, y_, s_ in CO.SM[:2]: rock(c, x_, y_, s_, w_, rot=(x_ % 7 - 3) * .06)
    for d in DECKS: CO.shade_slab(c, *d[1:3], *d[3:5], 'LOST' if d[0] == 'BROKE' else d[0], d[5])
    c.restore()
    c.save(); c.translate(694, GL + 380); c.rotate(.7); c.translate(-680, -GL - 326)              # the shelf, broken off
    c.move_to(*CO.LEDGE[0]); [c.line_to(*p) for p in CO.LEDGE[1:]]; c.close_path(); fs(c, hx('8f6338'), 5); c.restore()
    CO.crack(c, .35); CO.grains(c, 670, GL + 330, 1.32, 1.2, n=14, seed=5, spread=60)
    c.restore()
    eva(c, 'out2', 'laugh', gaze=-34, flash=.7)
    robot(c, AX, STEP_GY, eye='happy', arms=('wave', 'down'), look=(16, -10)); big_medal(c, AX, STEP_GY, AS7, k=1.5)
    hx_ = 545; hy = GL - 300 * HS7 - 332 * HS7; rc = (hx_ + 4, hy - 168 * HS7)                  # on the deck, posing for her
    hands, _ = CV.hoody2(c, hx_, GL - 6, HS7, 'happy', 'light', gaze=24, arms=('brace', 'brace'), rock=rc, crouch=30)
    slab(c, rc[0], rc[1] + 6, .62, .5, 'BROKE', -.04)
    for wr, d in hands: CV.under_grip(c, wr, d, 60 * HS7, CV.SKIN_H, 'tips')
    for q in (-1, 1):                                                                            # the landing: impact lines at his feet
        for k in range(3):
            c.move_to(hx_ + q * (60 + k * 22), GL - 4 - k * 12); c.line_to(hx_ + q * (96 + k * 26), GL - 18 - k * 16); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    c.restore()
    TL.bubble(c, ['TA-DA!'], 10, scr((hx_ - 130 * HS7 - TL.GAP, hy + 30 * HS7)), cy=520, cx=330, size=56, bend=.05); return 'ITS WIN'

def k8(c):                                                       # ~15 s: the loop - a fresh FAIL on him; deadpan to camera; the medal back on the sign
    S = F8.draw(expr='deadpan', capsule=False); c.set_source_surface(S, 0, 0); c.paint(); return None

KEYS = [(k1, '1  0 s  KABLIUKAS'), (k2, '2  ~2.5 s  POZUOJA, JI NARSO'), (k3, '3  ~5 s  ROBOTAS EINA'), (k4, '4  ~8 s  WE DID IT! + ASMENUKE'),
        (k5, '5  ~9 s  STAMBUS PLANAS'), (k6, '6  ~10.5 s  YOU DROPPED THIS!'), (k7, '7  ~12 s  SOKA ANT TILTO POZUOTI'), (k8, '8  ~15 s  KILPA')]

if __name__ == '__main__':
    tw, th = 400, 711
    sheet = cairo.ImageSurface(cairo.FORMAT_RGB24, tw * 4 + 50, (th + 56) * 2 + 10); sc = cairo.Context(sheet); sc.set_source_rgb(.16, .16, .16); sc.paint()
    for i, (fn, title) in enumerate(KEYS):
        S = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(S); lab = fn(c); c.identity_matrix()
        if lab == 'plain': bar(c, None)
        elif lab: bar(c, lab)
        S.write_to_png(os.path.join(HERE, f'key_v11_{i + 1}.png'))
        x, y = 10 + (i % 4) * (tw + 10), 5 + (i // 4) * (th + 56)
        txt(sc, title, x + tw / 2, y + 26, 24, WHITE, lw=0)
        sc.save(); sc.translate(x, y + 50); sc.scale(tw / W, th / H); sc.set_source_surface(S, 0, 0); sc.paint(); sc.restore()
    sheet.write_to_png(os.path.join(HERE, 'keys_v11_sheet.png')); print('ok')
