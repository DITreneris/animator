"""Every Failure - premise v3, key poses v6 (28 Nov, after audit 2 of the v5 sheet; Tomas: all a).
Changes from keyposes_v5.py: the robot WAITS politely before it goes (naive, not sneaky); the medal is twice the size; Eva claps;
the bridge falls because the robot hands him ONE keystone ("You dropped this!"); the loop ends on a deadpan look at the camera;
the montage pose says "easy" (the hook is the only place the stone is heavy). Still the current rigs: story first.
Writes keys_v6_sheet.png and key_v6_N.png."""
import os, sys, math, cairo
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import frame0 as F, frame0_v4 as F4, keyposes_v5 as V5
from keyposes_v5 import R, K, E, A, GL, CX0, CX1, W, H, HS, HX, AX, EX, AS, HY, DECK, TL, slab, shadow, rock, ear, step_hoody, WORDS, SMALL, scene, hoody, eva, robot
from kit import INK, WHITE, hx, ell, fs, txt, rr, limb

def big_medal(c, x, gy, s, k=1.9):
    """The medal, absurdly big: it hangs to the robot's knees."""
    c.save(); c.translate(x, gy - 280 * s); c.scale(s, s)
    for q, col in ((-1, '33bfff'), (1, 'd63a32')):
        c.move_to(q * 56, 88); c.line_to(q * 26, 88); c.line_to(q * 4, 150); c.line_to(q * 26, 158); c.close_path(); fs(c, hx(col), 5)
    ell(c, 0, 196, 34 * k, 34 * k); fs(c, F.GOLD, 7); ell(c, 0, 196, 23 * k, 23 * k); c.set_source_rgb(*hx('ffe27a')); c.fill()
    txt(c, '1', 0, 198, 34 * k, hx('a8780f'), lw=0); c.restore()

def eva_clap(c, x, expr='laugh'):
    """Both hands meet in front of her, towards the robot; the drink waits on the ground."""
    mod = sys.modules[E.eva.__module__]; s = HS; hy = GL - 690 * s
    tgt = (x - 150 * s, hy + 150 * s); rh0 = (x + 116 * s, hy + 344 * s)
    o_limb, o_ell = mod.limb, mod.ell
    def lim(cc, pts, w, col, *a, **k):
        if col == mod.COAT:
            if pts[0][0] > x: pts = [pts[0], (x + 40 * s, hy + 250 * s), (tgt[0] + 26 * s, tgt[1] + 8 * s)]   # the right arm comes across
            return o_limb(cc, pts, w * .84, mod.SKIN_E, *a, **k)
        return o_limb(cc, pts, w, col, *a, **k)
    def el(cc, ex, ey, rx, ry):
        if abs(ex - rh0[0]) < 1 and abs(ey - rh0[1]) < 1: ex, ey = tgt[0] + 26 * s, tgt[1] + 8 * s
        return o_ell(cc, ex, ey, rx, ry)
    mod.limb, mod.ell = lim, el
    try:
        shadow(c, x, 70); F4.iced(c, x + 130, GL - 16, s)
        E.eva(c, x, GL, s, expr, leash=False, pose='holdlow', hand_to=tgt, outfit='dress', cup=False, gaze=-12, op=.8)
    finally: mod.limb, mod.ell = o_limb, o_ell
    for a in (-2.6, -2.1, -1.6, -1.1):                                              # clap lines
        c.move_to(tgt[0] + 10 + 46 * math.cos(a), tgt[1] + 46 * math.sin(a)); c.line_to(tgt[0] + 10 + 78 * math.cos(a), tgt[1] + 78 * math.sin(a)); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()

def hook(c, expr='shock', gaze=16, bot=None, peek=False):
    """Frame 0's staging (frame0_v4, no medal): he is braced under FAIL."""
    F4.backdrop(c); F.chasm(c); rock(c, 60, GL - 34, .4, ''); rock(c, 118, GL - 26, .3, ''); F.success_sign(c, 845, 470, 0)
    eva(c, 'evacalm', sip=.3, gaze=-14)
    if peek: big_medal(c, AX - 78, GL - 40, AS, k=1.3)                              # hidden behind its back: only the rim and ribbon show
    robot(c, AX, **(bot or dict(eye='open', look=(14, -12))))
    shadow(c, HX + 10, 95); c.save(); c.translate(HX, GL); c.rotate(.09); c.translate(-HX, -GL)
    rs = 1.25 * HS; rc = (HX + 10, GL - 300 * HS - 326 * HS - 200 * HS); rock(c, rc[0], rc[1], rs, 'FAIL', rot=-.06, ty=-34)
    o = K.face; K.face = lambda cc, e, g=0, *a, **k: o(cc, expr, gaze, *a, **k)
    try: F.braced_hoody(c, HX, HS, 0, rc, rs, .09)
    finally: K.face = o
    if expr == 'shock': F.sweat(c, HX + 150 * HS, GL - 300 * HS - 326 * HS - 20 * HS, HS)
    c.restore()

def k1(c):
    hook(c); TL.bubble(c, ['EVERY FAILURE...'], 10, ear(HX + 30, 1, 30), cy=1010, cx=650, size=52, bend=-.1)

def k2(c):                                                                       # the montage: "easy" - a stone spun on one finger, eyes on her
    scene(c, n=2, smalls=True)
    eva(c, 'dismissive', sip=1.0, gaze=10)
    robot(c, AX, eye='open', look=(16, -10))
    hands = hoody(c, 'smug', arms=('rest', 'up'), gaze=18)
    hx_, hy_ = hands[1]; rock(c, hx_ + 6, hy_ - 92, .8, 'LATE', rot=.12)
    TL.bubble(c, ['...BUILDS SUCCESS!'], 10, ear(), cy=1010, cx=650, size=52, bend=-.1)

def k3(c):                                                                       # bridge done: he poses; the robot waits for him to go first
    scene(c, n=4, smalls=True)
    eva(c, 'dismissive', sip=1.0, gaze=10)
    robot(c, AX - 20, eye='open', look=(14, -14), arms=('down', 'wait'), tilt=10)       # "after you?" - looks up at him, hands open
    hoody(c, 'happy', arms=('rest', 'up'))
    TL.bubble(c, ['SUCCESS!'], 10, ear(), cy=640, cx=600, size=60, bend=-.1)
    for i in range(3): ell(c, AX - 60 - i * 6, GL - 470 - i * 34, 7 + i * 3, 7 + i * 3); fs(c, WHITE, 4)   # ... a thought, waiting

def k4(c):                                                                       # still posing. A shrug - and it simply walks
    scene(c, n=4, smalls=True)
    eva(c, 'notices', sip=.15, gaze=-16)
    hoody(c, 'happy', arms=('rest', 'up'))
    robot(c, 590, DECK, eye='happy', walk=1.2)

def k5(c):                                                                       # the punchline
    scene(c, sign=1.0, n=4, smalls=True)
    rx = 735
    eva_clap(c, 945)
    robot(c, rx, GL, eye='happy', arms=('wave', 'down'), look=(-10, 0)); big_medal(c, rx, GL, AS)
    hoody(c, 'shock', arms=('rest', 'up'), gaze=14)
    TL.bubble(c, ['WE DID IT!'], 10, TL.robot_top(rx, GL, AS, -1, dx=40), cy=700, cx=540, size=62, bend=.1)

def k6(c):                                                                       # the helper: one keystone handed back - the rest goes down
    F4.backdrop(c); F.chasm(c); rock(c, 60, GL - 34, .4, ''); F.success_sign(c, 845, 470, 0)
    for (w, x, y, sx, sy, r), dy, rot in ((WORDS[0], 250, .5), (WORDS[1], 190, -.45), (WORDS[3], 170, .7)):      # tumbling into the dark
        slab(c, x + (20 if rot > 0 else -24), y + dy, sx, sy, w, rot)
        for k in (-1, 0, 1): c.move_to(x + k * 70, y + dy - 150); c.line_to(x + k * 70, y + dy - 230); c.set_source_rgba(1, 1, 1, .55); c.set_line_width(6); c.stroke()
    for k in range(6): ell(c, 420 + k * 60, GL + 14 + (k % 2) * 12, 34, 20); c.set_source_rgba(*hx('e9c98f'), .85); c.fill()   # dust at the lip
    eva(c, 'amused', sip=.6, gaze=-12)
    rx = 112
    slab(c, rx + 6, GL - 548, .62, .46, 'BROKE', .05)                                # the keystone, held up to him in both hands
    robot(c, rx, GL, eye='happy', arms=('up', 'up'), look=(12, -10)); big_medal(c, rx, GL, AS)
    step_hoody(c, 'shock', x=HX + 75, foot=(150, -70))                              # mid-step, frozen above nothing
    TL.bubble(c, ['YOU DROPPED', 'THIS!'], 10, TL.robot_top(rx, GL, AS, 1, dx=40), cy=440, cx=340, size=56, bend=.05)

def k7(c):                                                                       # the loop: a fresh FAIL on him; half a second at the camera
    hook(c, expr='deadpan', gaze=0, bot=dict(eye='happy', look=(12, -8)), peek=True)

KEYS = [(k1, '1  0 s  KABLIUKAS', 'HIS SUCCESS'), (k2, '2  ~3 s  "LENGVA" - POZUOJA', 'HIS SUCCESS'), (k3, '3  ~5 s  ROBOTAS LAUKIA', 'HIS SUCCESS'), (k4, '4  ~6 s  ...IR TIESIOG EINA', 'HIS SUCCESS'),
        (k5, '5  ~8 s  WE DID IT!', 'ITS SUCCESS'), (k6, '6  ~11 s  KERTINIS AKMUO', 'ITS SUCCESS'), (k7, '7  ~14.5 s  KILPA, ZVILGSNIS', 'HIS SUCCESS')]

if __name__ == '__main__':
    tw, th = 432, 768
    sheet = cairo.ImageSurface(cairo.FORMAT_RGB24, tw * 4 + 50, (th + 56) * 2 + 10); sc = cairo.Context(sheet); sc.set_source_rgb(.16, .16, .16); sc.paint()
    for i, (fn, title, label) in enumerate(KEYS):
        S = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(S); fn(c); c.identity_matrix(); F.topbar(c, label)
        S.write_to_png(os.path.join(HERE, f'key_v6_{i + 1}.png'))
        x, y = 10 + (i % 4) * (tw + 10), 5 + (i // 4) * (th + 56)
        txt(sc, title, x + tw / 2, y + 26, 26, WHITE, lw=0)
        sc.save(); sc.translate(x, y + 50); sc.scale(tw / W, th / H); sc.set_source_surface(S, 0, 0); sc.paint(); sc.restore()
    sheet.write_to_png(os.path.join(HERE, 'keys_v6_sheet.png')); print('ok')
