"""Every Failure - key poses v8 (28 Nov, after the v7 cold test; Tomas: all a; bar label HIS FAIL - HIS SUCCESS was too long).
v8: key 5 - the robot PULLS BROKE out of the deck as it says the line; key 6 - the collapse at 1.25 s (his foot still on the gap, the shelf
breaking, FAIL starting to turn); the drink stays on the ground after she claps; no medal peeking in the loop.
v7:: the new pit (narrowing crevasse, FAIL jammed like a cork on the right-wall shelf) and the
approved collapse (collapse.py) in the story. Keys 3+4 merged (he poses, it walks); key 6 split: the robot hands back BROKE, then he
steps onto the gap and it all goes. Still the current rigs (the redesign comes after). Writes keys_v8_sheet.png, key_v8_N.png."""
import os, sys, math, cairo
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import frame0 as F, frame0_v4 as F4, pit_v1 as P1, collapse as CO, keyposes_v6 as V6
from pit_v1 import FAILS, REJ, DECKS, bite
from keyposes import slab, step_hoody, HX, HS, AX, EX, AS, DECK, TL, ear, R, K
from keyposes_v5 import hoody, eva, robot
from keyposes_v6 import big_medal, eva_clap
from frame0 import W, H, GL, rock, INK, WHITE, hx, ell, fs, txt

def stack(c, upto=9, broke=True):
    """The bridge in build order: FAIL (jammed), OOPS/NOPE, REJECTED, NO/LATE, BROKE, FIRED."""
    w, x, y, sx, sy, r = FAILS; CO.shade_slab(c, x, y, sx, sy, w, r); CO.wall_cracks(c, x, y, sx, sy)
    c.move_to(*CO.LEDGE[0]); [c.line_to(*p) for p in CO.LEDGE[1:]]; c.close_path(); c.set_source_rgb(*hx('8f6338')); c.fill()
    if upto >= 2:
        for w, x, y, s_ in CO.SM[2:]: rock(c, x, y, s_, w, rot=(x % 7 - 3) * .06)
    if upto >= 3: w, x, y, sx, sy, r = REJ; CO.shade_slab(c, x, y, sx, sy, w, r)
    if upto >= 4:
        for w, x, y, s_ in CO.SM[:2]:
            if w == 'NO' and upto < 5: continue                                    # NO is wedged in with BROKE (hidden behind it until BROKE is pulled)
            rock(c, x, y, s_, w, rot=(x % 7 - 3) * .06)
    if upto >= 5:
        for d in DECKS:
            if d[0] == 'BROKE' and not broke: continue
            CO.shade_slab(c, *d[1:3], *d[3:5], d[0], d[5])

def set_(c, sign=0.0, upto=0, broke=True, pile=True):
    F4.backdrop(c); P1.crevasse(c)
    if pile: rock(c, 60, GL - 34, .4, ''); rock(c, 118, GL - 26, .3, '')
    F.success_sign(c, 845, 470, sign)
    if upto: stack(c, upto, broke)

def braced(c, expr='shock', gaze=16):
    F.shadow(c, HX + 10, 95); c.save(); c.translate(HX, GL); c.rotate(.09); c.translate(-HX, -GL)
    rs = 1.25 * HS; rc = (HX + 10, GL - 300 * HS - 326 * HS - 200 * HS); rock(c, rc[0], rc[1], rs, 'FAIL', rot=-.06, ty=-34)
    o = K.face; K.face = lambda cc, e, g=0, *a, **k: o(cc, expr, gaze, *a, **k)
    try: F.braced_hoody(c, HX, HS, 0, rc, rs, .09)
    finally: K.face = o
    if expr == 'shock': F.sweat(c, HX + 150 * HS, GL - 300 * HS - 326 * HS - 20 * HS, HS)
    c.restore()

def k1(c):                                                                     # 0 s: the hook - the empty crevasse, FAIL on him, Eva watching
    set_(c); eva(c, 'evacalm', sip=.3, gaze=-14); robot(c, AX, eye='open', look=(14, -12)); braced(c)
    TL.bubble(c, ['EVERY FAILURE...'], 10, ear(HX + 30, 1, 30), cy=1010, cx=650, size=52, bend=-.1)

def k2(c):                                                                     # ~2.5 s: FAIL jammed, he poses with the next one; she is bored
    set_(c, upto=4); eva(c, 'dismissive', sip=0.0, gaze=10); robot(c, AX, eye='open', look=(16, -10))
    hands = hoody(c, 'smug', arms=('rest', 'up'), gaze=18); hx_, hy_ = hands[1]; rock(c, hx_ + 6, hy_ - 92, .8, 'LATE', rot=.12)
    TL.bubble(c, ['...BUILDS SUCCESS!'], 10, ear(), cy=1010, cx=650, size=52, bend=-.1)

def k3(c):                                                                     # ~5 s: bridge done - he poses with his eyes shut; it simply walks across
    set_(c, upto=5); eva(c, 'notices', sip=.15, gaze=-16)
    hoody(c, 'happy', arms=('rest', 'up'))
    robot(c, 600, GL - 10, eye='happy', walk=1.2)
    TL.bubble(c, ['SUCCESS!'], 10, ear(), cy=640, cx=600, size=60, bend=-.1)

def k4(c):                                                                     # ~8 s: the medal, the applause, "We did it!"
    set_(c, sign=1.0, upto=5); rx = 735
    eva_clap(c, 945); robot(c, rx, GL, eye='happy', arms=('wave', 'down'), look=(-10, 0)); big_medal(c, rx, GL, AS)
    hoody(c, 'shock', arms=('rest', 'up'), gaze=14)
    TL.bubble(c, ['WE DID IT!'], 10, TL.robot_top(rx, GL, AS, -1, dx=40), cy=700, cx=540, size=62, bend=.1)

def k5(c):                                                                     # ~10.5 s: on its way back it tidies up - pulls BROKE out of the deck
    set_(c, upto=5, broke=False); eva(c, 'amused', sip=0, gaze=-12, cup=False); F4.iced(c, EX + 130, GL - 16, HS)
    import keyposes as KP
    hoody(c, 'calm', arms=('rest', 'rest'))
    rx, ry = 600, GL - 8                                                          # standing on FIRED, bent to the slot
    robot(c, rx, ry, eye='happy', arms=('give', 'down'), look=(-16, 10), rot=-.18); big_medal(c, rx, ry, AS, k=1.6)
    hd = KP.A.hand_at(rx, ry, AS, -1, 'give'); ca, sa = math.cos(-.18), math.sin(-.18); dx, dy = hd[0] - rx, hd[1] - ry
    hd = (rx + dx * ca - dy * sa, ry + dx * sa + dy * ca)                         # the hand, tipped with the robot
    slab(c, hd[0] - 40, hd[1] + 6, .64, .42, 'BROKE', -.35)                         # half out of its slot, tilted up, in its hand
    ell(c, hd[0], hd[1], 15, 15); fs(c, WHITE, 5)
    TL.bubble(c, ['YOU DROPPED', 'THIS!'], 10, TL.robot_top(rx, ry, AS, -1, dx=40), cy=640, cx=620, size=56, bend=.05)

def k6(c):                                                                     # ~12 s: he steps onto the gap - the shelf breaks, FAIL starts to turn
    S = CO.draw(1.26, crop=False); c.set_source_surface(S, 0, 0); c.paint()
    F.success_sign(c, 845, 470, 0); eva(c, 'laugh', sip=0, gaze=-12, op=.6, cup=False); F4.iced(c, EX + 130, GL - 16, HS)
    import keyposes as KP
    rx = 112; robot(c, rx, GL, eye='happy', arms=('hold', 'hold'), look=(16, 4)); big_medal(c, rx, GL, AS, k=1.6)
    hl = KP.A.hand_at(rx, GL, AS, -1, 'hold'); hr = KP.A.hand_at(rx, GL, AS, 1, 'hold')
    slab(c, (hl[0] + hr[0]) / 2 + 10, (hl[1] + hr[1]) / 2 - 18, .5, .42, 'BROKE', -.06)
    for h in (hl, hr): ell(c, h[0], h[1], 15, 15); fs(c, WHITE, 5)

def k7(c):                                                                     # ~15 s: the loop - the crevasse empty, a fresh FAIL on him; deadpan to camera
    set_(c); eva(c, 'evacalm', sip=.3, gaze=-14); robot(c, AX, eye='happy', look=(12, -8)); braced(c, 'deadpan', 0)

KEYS = [(k1, '1  0 s  KABLIUKAS', 'HIS FAIL'), (k2, '2  ~2.5 s  KAMSTIS IR POZA', 'HIS FAIL'), (k3, '3  ~5 s  POZUOJA, ROBOTAS EINA', 'HIS FAIL'),
        (k4, '4  ~8 s  WE DID IT!', 'ITS WIN'), (k5, '5  ~10.5 s  YOU DROPPED THIS!', 'ITS WIN'), (k6, '6  ~12 s  ZINGSNIS - GRIUTIS', 'ITS WIN'),
        (k7, '7  ~15 s  KILPA', 'HIS FAIL')]
if __name__ == '__main__':
    tw, th = 432, 768
    sheet = cairo.ImageSurface(cairo.FORMAT_RGB24, tw * 4 + 50, (th + 56) * 2 + 10); sc = cairo.Context(sheet); sc.set_source_rgb(.16, .16, .16); sc.paint()
    for i, (fn, title, label) in enumerate(KEYS):
        S = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(S); fn(c); c.identity_matrix(); F.topbar(c, label)
        S.write_to_png(os.path.join(HERE, f'key_v8_{i + 1}.png'))
        x, y = 10 + (i % 4) * (tw + 10), 5 + (i // 4) * (th + 56)
        txt(sc, title, x + tw / 2, y + 26, 26, WHITE, lw=0)
        sc.save(); sc.translate(x, y + 50); sc.scale(tw / W, th / H); sc.set_source_surface(S, 0, 0); sc.paint(); sc.restore()
    sheet.write_to_png(os.path.join(HERE, 'keys_v8_sheet.png')); print('ok')
