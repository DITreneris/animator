"""Every Failure - premise v3 (28 Nov): six story key poses, to test the comedy BEFORE any polish (Tomas: key poses first).
Hoody builds the bridge to impress Eva and loses because he poses; MY AI simply walks across, gets the medal, means well
("We did it!") and tidies his stones away ("You dropped these!").
Current rigs on purpose (the new Eva figure, the Hoody redesign and the set polish come after the story is approved).
The medal appears only at the finale and is hidden in the loop. Writes keys_v5_sheet.png. keyposes.py is untouched."""
import os, sys, math, cairo
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import keyposes as KP
import frame0 as F
import frame0_v4 as F4
from keyposes import R, K, E, A, GL, CX0, CX1, W, H, HS, HX, AX, EX, AS, HY, DECK, TL, slab, shadow, rock, ear, step_hoody
from kit import INK, WHITE, hx, ell, fs, txt, rr

WORDS = [('FAIL', 570, GL + 262, 1.15, .82, .04), ('REJECTED', 570, GL + 128, 1.12, .7, -.03), ('BROKE', 478, GL + 26, .66, .48, 0), ('FIRED', 665, GL + 26, .66, .48, 0)]
SMALL = [('NO', 455, GL + 60, .34), ('LATE', 690, GL + 70, .34), ('OOPS', 520, GL + 190, .3), ('NOPE', 640, GL + 200, .3)]

def scene(c, sign=0.0, n=0, smalls=False, gone=()):
    F4.backdrop(c); F.chasm(c); rock(c, 60, GL - 34, .4, ''); rock(c, 118, GL - 26, .3, ''); F.success_sign(c, 845, 470, sign)
    for w, x, y, sx, sy, r in WORDS[:min(n, 2)]:
        if w not in gone: slab(c, x, y, sx, sy, w, r)
    if smalls:
        for w, x, y, s_ in SMALL: rock(c, x, y, s_, w, rot=(x % 7 - 3) * .06)
    for w, x, y, sx, sy, r in WORDS[2:n]:
        if w not in gone: slab(c, x, y, sx, sy, w, r)

def hoody(c, expr, arms=('rest', 'rest'), gaze=0, x=HX):
    o = K.face
    K.face = lambda cc, e, g=0, *a, **k: o(cc, e, gaze, *a, **k)
    try: shadow(c, x, 95); return R.hoody(c, x, GL, HS, expr=expr, arms=arms)[0]
    finally: K.face = o

def eva(c, expr='evacalm', sip=.3, gaze=-14, pose='hip', x=EX, **kw):
    shadow(c, x, 70); return F4.eva_dress(c, x, GL, HS, expr, sip=sip, gaze=gaze, pose=pose, **kw)

def robot(c, x, gy=GL, medal=False, **kw):
    shadow(c, x, 60, gy); A.myai(c, x, gy, AS, **kw)
    if medal: F4.medal(c, x, gy, AS, kw.get('rot', 0))

def k1(c):                                                                       # 0.0 s - the hook: he lifts it FOR HER
    S, _, _ = F4.draw(); c.set_source_surface(S, 0, 0); c.paint()
    cov = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); cc = cairo.Context(cov)   # the medal is not there yet: redraw the robot clean
    F4.backdrop(cc); cc.rectangle(0, 0, 250, GL - 4); cc.clip()
    c.save(); c.rectangle(0, 900, 250, GL - 904); c.clip(); c.set_source_surface(cov, 0, 0); c.paint(); c.restore()
    rock(c, 60, GL - 34, .4, ''); rock(c, 118, GL - 26, .3, ''); robot(c, AX, eye='open', look=(14, -12))
    TL.bubble(c, ['EVERY FAILURE...'], 10, ear(HX + 30, 1, 30), cy=1010, cx=650, size=52, bend=-.1)

def k2(c):                                                                       # ~3 s - the montage: every throw is a pose, she is bored
    scene(c, n=2, smalls=True)
    eva(c, 'dismissive', sip=1.0, gaze=10, pose='hip')                             # sipping, eyes shut: not watching
    robot(c, AX, eye='open', look=(16, -10))
    hands = hoody(c, 'smug', arms=('rest', 'up'), gaze=18)                         # one hand on the hip, a stone held high like a trophy, eyes on her
    hx_, hy_ = hands[1]; rock(c, hx_ + 6, hy_ - 62, .5, 'LATE', rot=.1)
    TL.bubble(c, ['...BUILDS SUCCESS!'], 10, ear(), cy=1010, cx=650, size=52, bend=-.1)

def k3(c):                                                                       # ~5.5 s - bridge done: he POSES, the robot just walks
    scene(c, n=4, smalls=True)
    eva(c, 'notices', sip=.15, gaze=-16, pose='hip')                               # she looks up - at the robot
    hoody(c, 'happy', arms=('rest', 'up'))                                         # hero pose, eyes closed, fist up
    robot(c, 575, DECK, eye='happy', walk=1.2, arms=('down', 'down'))             # strolling across behind his back
    TL.bubble(c, ['SUCCESS!'], 10, ear(), cy=640, cx=560, size=60, bend=-.1)

def k4(c):                                                                       # ~8 s - the punchline: medal, applause, "We did it!"
    scene(c, sign=1.0, n=4, smalls=True)
    rx = 742
    lh = eva(c, 'laugh', sip=.3, gaze=-10, pose='holdlow', x=930, hand_to=(rx + 70, GL - 395 * AS), op=.8)   # she has just hung it on him
    robot(c, rx, GL, medal=True, eye='happy', arms=('wave', 'down'), look=(-10, 0))                        # waves back at him: he means it
    hoody(c, 'shock', arms=('rest', 'up'), gaze=14)                                # still in the pose, eyes open now
    TL.bubble(c, ['WE DID IT!'], 10, TL.robot_top(rx, GL, AS, -1, dx=40), cy=700, cx=560, size=62, bend=.1)

def k5(c):                                                                       # ~12 s - the helper: tidies his stones away as he finally goes
    scene(c, n=4, smalls=False, gone=('BROKE', 'FIRED', 'REJECTED'))
    eva(c, 'amused', sip=.6, gaze=-12, pose='hip')
    rx = 112                                                                       # back on his side, arms full
    robot(c, rx, GL, medal=True, eye='happy', arms=('hold2', 'hold2'), look=(8, -6))
    for i, (w, dx, s_) in enumerate((('REJECTED', 0, .46), ('BROKE', 14, .4), ('FIRED', -10, .36))):     # the wobbling stack
        rock(c, rx + dx, GL - 330 - i * 92, s_, w, rot=(.06, -.09, .08)[i])
    step_hoody(c, 'shock', x=HX + 40, foot=(170, -20), arms=('flail', 'flail'))    # his foot comes down where the bridge was
    TL.bubble(c, ['YOU DROPPED', 'THESE!'], 10, TL.robot_top(rx, GL, AS, -1, dx=40), cy=520, cx=330, size=54, bend=.05)

def k6(c):                                                                       # ~15.5 s - the loop: a fresh FAIL, the medal behind its back
    scene(c, n=0)
    eva(c, 'evacalm', sip=.3, gaze=-14, pose='hip')
    ell(c, AX - 78, GL - 150, 30, 30); fs(c, F.GOLD, 6)                            # the medal, peeking out behind it
    robot(c, AX, eye='happy', arms=('down', 'up'), look=(12, -8))
    hands = hoody(c, 'deadpan', arms=('up', 'up'))
    rock(c, HX + 10, GL - 300 * HS - 326 * HS - 200 * HS, 1.25 * HS, 'FAIL', rot=-.06, ty=-34)

KEYS = [(k1, '1  0.0 s  KABLIUKAS', 'HIS SUCCESS'), (k2, '2  ~3 s  POZUOJA, JI NUOBODZIAUJA', 'HIS SUCCESS'), (k3, '3  ~5.5 s  HEROJAUS POZA, ROBOTAS EINA', 'HIS SUCCESS'),
        (k4, '4  ~8 s  MEDALIS: WE DID IT!', 'ITS SUCCESS'), (k5, '5  ~12 s  SUTVARKO AKMENIS', 'ITS SUCCESS'), (k6, '6  ~15.5 s  KILPA', 'HIS SUCCESS')]

if __name__ == '__main__':
    tw = 540; th = 960
    sheet = cairo.ImageSurface(cairo.FORMAT_RGB24, tw * 3 + 40, (th + 60) * 2 + 10); sc = cairo.Context(sheet); sc.set_source_rgb(.16, .16, .16); sc.paint()
    for i, (fn, title, label) in enumerate(KEYS):
        S = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(S); fn(c); c.identity_matrix(); F.topbar(c, label)
        S.write_to_png(os.path.join(HERE, f'key_v5_{i + 1}.png'))
        x, y = 10 + (i % 3) * (tw + 10), 5 + (i // 3) * (th + 60)
        txt(sc, title, x + tw / 2, y + 28, 30, WHITE, lw=0)
        sc.save(); sc.translate(x, y + 55); sc.scale(tw / W, th / H); sc.set_source_surface(S, 0, 0); sc.paint(); sc.restore()
    sheet.write_to_png(os.path.join(HERE, 'keys_v5_sheet.png')); print('ok')
