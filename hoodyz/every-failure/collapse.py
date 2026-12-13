"""Every Failure - the collapse, a 1.9 s motion test (28 Nov; physics audit 2, Tomas: all a).
Cause: his foot. BROKE is already out; the stack settles; Hoody steps DOWN onto REJECTED's top beside the gap (weight: the stack
sinks 4 px and tips towards him); sand trickles from the right wall's shelf; a pebble drops (tik); the crack in the wall grows (KRRK);
the shelf breaks off; FAIL loses that support, turns edge-down and slips through the narrowing crevasse; REJECTED loses its base,
FIRED knocks into it - each with its own spin and delay; his foot sinks with REJECTED, the knee buckles, then he snaps it back.
Frame t is drawn from t alone. Crop: the pit and Hoody, 720 x 1280 of the 1080 x 1920 set.
Usage: python3 collapse.py strip  -> collapse_strip.png (8 fps)   |   python3 collapse.py frames DIR -> 57 PNGs at 540 x 960."""
import os, sys, math, random, cairo
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import frame0 as F, frame0_v4 as F4, pit_v1 as P1
from pit_v1 import L, Rr, wall_x, FAILS, REJ, DECKS, SM as SM0
from keyposes import slab, step_hoody, HX, HS, R, K
from frame0 import W, H, GL, rock, INK, WHITE, hx, ell, fs, txt

FPS, DUR = 30, 1.9
SM = [('NO', 472, GL + 22, .3)] + list(SM0[1:])                                  # NO sits up in BROKE's empty slot: the stone his foot finds
NF = int(round(FPS * DUR))
CROP = (70, GL - 620, 720, 1280)
LEDGE = [(700, GL + 292), (668, GL + 300), (650, GL + 316), (660, GL + 352), (706, GL + 362)]
G = 4200.0                                                                  # px/s^2: falls accelerate

def ss(t): t = max(0.0, min(1.0, t)); return t * t * (3 - 2 * t)
def seg(t, a, b): return max(0.0, min(1.0, (t - a) / (b - a)))
def fall(t, t0): d = max(0.0, t - t0); return .5 * G * d * d

def shade_slab(c, x, y, sx, sy, word, rot):
    """A slab with a darker underside and a soft contact shadow (P1, kept light)."""
    ell(c, x, y + 102 * sy, 140 * sx, 16 * sy); c.set_source_rgba(0, 0, 0, .18); c.fill()
    slab(c, x, y, sx, sy, word, rot)
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(sx, sy)
    c.move_to(-150, 30); c.line_to(158, 30); c.line_to(158, 40); c.line_to(90, 100); c.line_to(-70, 104); c.line_to(-150, 60); c.close_path()
    c.restore(); c.set_source_rgba(0, 0, 0, .16); c.fill()

def wall_cracks(c, x, y, sx, sy):
    """Where FAIL's corners bite the walls: jagged cracks running INTO the rock (wall-coloured, not decoration)."""
    for q in (-1, 1):
        cx = x + q * 150 * sx
        for k, (dy, ln) in enumerate(((-26, 30), (6, 40), (34, 26))):
            c.move_to(cx, y + dy * .5); c.line_to(cx + q * ln * .5, y + dy * .8 + 6); c.line_to(cx + q * ln, y + dy)
            c.set_source_rgb(*hx('3e2716')); c.set_line_width(5); c.stroke()

def crack(c, k):
    """The crack up the right wall from the shelf: grows with k (0..1)."""
    pts = [(724, GL + 318), (752, GL + 286), (786, GL + 250), (778, GL + 200), (812, GL + 150), (830, GL + 96), (850, GL + 60)]   # runs out into the cliff face, where it shows
    n = 1 + k * (len(pts) - 1); i = int(n); fr = n - i
    if k <= 0: return
    c.move_to(*pts[0])
    for p in pts[1:i + 1]: c.line_to(*p)
    if i + 1 < len(pts): a, b = pts[i], pts[i + 1]; c.line_to(a[0] + (b[0] - a[0]) * fr, a[1] + (b[1] - a[1]) * fr)
    c.set_source_rgb(*INK); c.set_line_width(4 + 4 * k); c.stroke()

def grains(c, x, y, t, t0, n=10, seed=3, spread=30):
    """Irregular sand grains and chips falling from (x, y) since t0."""
    if t < t0: return
    rnd = random.Random(seed)
    for i in range(n):
        st = t0 + rnd.uniform(0, .25); d = t - st
        if d < 0: continue
        gx = x + rnd.uniform(-spread, spread) * .4 + rnd.uniform(-1, 1) * d * 40; gy = y + .5 * G * .7 * d * d
        if gy > GL + 640: continue
        r = rnd.uniform(3, 8); a0 = rnd.uniform(0, 6)
        c.move_to(gx + r * math.cos(a0), gy + r * math.sin(a0))
        for k in range(1, 5): a = a0 + k * 2 * math.pi / 5 + rnd.uniform(-.3, .3); c.line_to(gx + r * rnd.uniform(.6, 1.1) * math.cos(a), gy + r * rnd.uniform(.6, 1.1) * math.sin(a))
        c.close_path(); c.set_source_rgb(*(hx('e2c08a') if i % 3 else hx('9a7a52'))); c.fill()

def dust(c, x, y, t, t0, k=1.0):
    if t < t0: return
    d = t - t0; rnd = random.Random(9)
    for i in range(9):
        r = (24 + rnd.uniform(0, 26)) * (1 + d * 1.6); ox = rnd.uniform(-1, 1) * (40 + d * 120); oy = -abs(rnd.uniform(0, 1)) * (20 + d * 70)
        c.arc(x + ox, y + oy, r, 0, 2 * math.pi); c.set_source_rgba(*hx('e9d3a8'), max(0, .5 - d * .9) * k); c.fill()

THIGH, SHIN = 150 * HS, 146 * HS                                               # the rig's leg bones: never stretched
def arm_pts(name, sh, q, x, waist, s):
    sx, sy = sh
    return {'rest': [(sx, sy), (sx + q * 30 * s, sy + 110 * s), (x + q * 70 * s, waist + 30 * s)],
            'out':  [(sx, sy), (sx + q * 110 * s, sy + 40 * s), (sx + q * 220 * s, sy + 30 * s)],
            'flail': [(sx, sy), (sx + q * 100 * s, sy - 70 * s), (sx + q * 170 * s, sy - 150 * s)]}[name]

def hoody_ik(c, t, settle):
    s = HS; X0 = HX + 40
    commit = ss(seg(t, .45, .85)) * (1 - ss(seg(t, 1.0, 1.25)))                    # he trusts the stone: hips over the gap, knees give
    back = ss(seg(t, 1.6, 1.85))
    shift = 34 * commit + 18 * ss(seg(t, 1.2, 1.45)) * (1 - back)
    drop = 22 * ss(seg(t, .15, .37)) + 14 * commit + 10 * ss(seg(t, 1.25, 1.45)) * (1 - back)                   # the pelvis sinks: the standing knee bends
    x = X0 + shift; gy = GL + drop
    lean = .06 * commit + .04 * ss(seg(t, 1.2, 1.5)) - .1 * back
    lfoot = (X0 - 44 * s, GL - 14 * s)                                              # the standing foot never moves
    C = (476, GL - 10 + settle)                                                     # the pad on NO, up in the slot (F11 on)
    up = (X0 + 60 * s, GL - 90)
    if t < .37: k = ss(seg(t, .0, .37)); rf = (up[0] + (C[0] - up[0]) * k, up[1] + (C[1] - up[1]) * k)
    elif t < 1.25: rf = C
    else:
        sink = min(40, fall(t, 1.25) * .5)                                            # follows the stone a little - only as far as the bones reach
        k1 = ss(seg(t, 1.38, 1.6)); k2 = ss(seg(t, 1.6, 1.85))
        a = (C[0], C[1] + sink); b = (x + 70 * s, gy - 300 * s + 150 * s); e = (x + 120 * s, GL - 70)   # knee to the belly, then the foot back up
        rf = (a[0] + (b[0] - a[0]) * k1, a[1] + (b[1] - a[1]) * k1); rf = (rf[0] + (e[0] - rf[0]) * k2, rf[1] + (e[1] - rf[1]) * k2)
    expr = 'happy' if t < .99 else 'shock'
    F.shadow(c, X0 - 30, 60)
    pv = lfoot; c.save(); c.translate(*pv); c.rotate(lean); c.translate(-pv[0], -pv[1])
    def unrot(p):                                                                   # world point -> the leaning frame
        dx, dy = p[0] - pv[0], p[1] - pv[1]; ca, sa = math.cos(-lean), math.sin(-lean); return (pv[0] + dx * ca - dy * sa, pv[1] + dx * sa + dy * ca)
    waist = gy - 300 * s
    from kit import limb
    for q, ft, bend in ((-1, unrot(lfoot), 1), (1, unrot(rf), -1)):
        hip = (x + q * 40 * s, waist - 10 * s)
        kn, fo = F.ik2(hip, ft, THIGH, SHIN, bend)
        limb(c, [hip, kn, fo], 40 * s, R.JEANS)
        flat = q > 0 and .37 <= t < 1.3
        c.save(); c.translate(fo[0] + q * 6 * s, fo[1] + 6 * s); c.rotate(0 if flat or q < 0 else .25)
        ell(c, 0, 0, 36 * s, 16 * s); fs(c, R._shoe(q), 5); ell(c, 0, 7 * s, 28 * s, 7 * s); c.set_source_rgb(*hx('8a8f9c')); c.fill(); c.restore()   # bigger shoe, a light sole
    ka = ss(seg(t, 1.0, 1.07)); kb = ss(seg(t, 1.37, 1.47))                          # arms in steps, not in one frame
    blends = {-1: ('rest', 'out', kb), 1: ('rest', 'out', ka)}
    o = K.arm; calls = []
    def arm(cc, pts, ss_, col=None, flick=None):
        q = -1 if not calls else 1; calls.append(q)
        a0, a1, k = blends[q]
        P0 = arm_pts(a0, pts[0], q, x, waist, s); P1 = arm_pts(a1, pts[0], q, x, waist, s)
        if q == 1 and kb > 0: P0, P1, k = P1, arm_pts('flail', pts[0], q, x, waist, s), kb
        P = [(p0[0] + (p1[0] - p0[0]) * k, p0[1] + (p1[1] - p0[1]) * k) for p0, p1 in zip(P0, P1)]
        return o(cc, P, ss_) if col is None else o(cc, P, ss_, col)
    K.arm = arm
    c.save(); c.rectangle(0, 0, W, H); c.rectangle(0, waist + 34 * s, W, 900); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.clip(); c.set_fill_rule(cairo.FILL_RULE_WINDING)
    try: R.hoody(c, x, gy, s, expr=expr, arms=('rest', 'rest'))
    finally: K.arm = o
    c.restore(); c.restore()

def draw(t, crop=True):
    S = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(S)
    F4.backdrop(c); P1.crevasse(c)
    # weight: settle after BROKE (0-.3), the step (.3-.6) pushes the stack 4 px down and tips it towards him
    settle = 2 * ss(seg(t, 0, .2)) + 4 * ss(seg(t, .35, .6))
    tip = -.03 * ss(seg(t, .35, .6)) - .03 * ss(seg(t, 1.0, 1.2))
    brk = 1.2                                                                     # the shelf breaks
    # FAIL: right side drops first (its support), turns edge-down, then falls
    w, fx, fy, sx, sy, fr = FAILS
    frot = fr + 1.25 * ss(seg(t, brk, brk + .22)); fdrop = settle + 30 * ss(seg(t, brk, brk + .15)) + fall(t, brk + .12)
    fxx = fx + 26 * ss(seg(t, brk, brk + .25))
    if t >= brk + .1:
        c.save(); c.move_to(*L[0]); [c.line_to(*p) for p in L[1:]]; [c.line_to(*p) for p in reversed(Rr)]; c.close_path(); c.clip()
    shade_slab(c, fxx, fy + fdrop, sx, sy, w, frot)
    if t >= brk + .1: c.restore()
    if t < brk: wall_cracks(c, fx, fy + settle, sx, sy)
    # the shelf: whole, then it breaks off and falls
    if t < brk:                                                                     # the shelf is part of the wall until it breaks: wall colour, no outline
        c.move_to(*LEDGE[0]); [c.line_to(*p) for p in LEDGE[1:]]; c.close_path(); c.set_source_rgb(*hx('8f6338')); c.fill()
    else:
        c.save(); d = fall(t, brk); c.translate(684, GL + 326 + d); c.rotate(.6 + (t - brk) * 6); c.translate(-680, -GL - 326)
        c.move_to(*LEDGE[0]); [c.line_to(*p) for p in LEDGE[1:]]; c.close_path(); fs(c, hx('8f6338'), 5); c.restore()
    crack(c, .45 * ss(seg(t, 1.05, brk)))

    grains(c, 664, GL + 318, t, .6, n=8, seed=4, spread=20)                       # sand trickles from the shelf first
    grains(c, 670, GL + 330, t, brk, n=14, seed=5, spread=60)
    # the rest of the stack: tipped as one block until the cork goes, then each its own way; once falling, nothing passes through rock
    clipping = t >= brk + .1
    if clipping:
        c.save(); c.move_to(L[0][0] - 30, GL - 200); [c.line_to(*p) for p in L]; [c.line_to(*p) for p in reversed(Rr)]; c.line_to(Rr[0][0] + 30, GL - 200); c.close_path(); c.clip()
    c.save(); c.translate(560, GL + 240); c.rotate(tip); c.translate(-560, -GL - 240 + settle)
    for i, (w_, x_, y_, s_) in enumerate(SM[2:]):                                 # OOPS, NOPE: sit on FAIL
        d = fall(t, brk + .08 + i * .04); rock(c, x_ + (i * 2 - 1) * d * .1, y_ + d, s_, w_, rot=(x_ % 7 - 3) * .06 + d * .004 * (1 if i else -1))
    w_, x_, y_, sx_, sy_, r_ = REJ; d = fall(t, brk + .14)                         # REJECTED loses its base
    rr_ = r_ - .9 * ss(seg(t, brk + .14, brk + .45)); shade_slab(c, x_ - 10 * ss(seg(t, brk + .14, brk + .4)), y_ + d, sx_, sy_, w_, rr_)
    for i, (w2, x2, y2, s2) in enumerate(SM[:2]):
        if w2 == 'NO':                                                             # NO, under his toe: it tilts first (.78-.95), then drops
            if t >= .95: continue
            tk = ss(seg(t, .78, .95)); rock(c, x2 + 10 * tk, y2 + 8 * tk, s2, w2, rot=(x2 % 7 - 3) * .06 + .55 * tk); continue
        d2 = fall(t, brk + .16 + i * .03); rock(c, x2, y2 + d2, s2, w2, rot=(x2 % 7 - 3) * .06 + d2 * .003)
    w3, x3, y3, sx3, sy3, r3 = DECKS[1]; d3 = fall(t, brk + .2)                     # FIRED knocks into REJECTED, spins the other way
    shade_slab(c, x3 - 50 * ss(seg(t, brk + .2, brk + .45)), y3 + d3, sx3, sy3, w3, r3 + .9 * ss(seg(t, brk + .26, brk + .5)))
    c.restore()
    if clipping: c.restore()
    if t >= .95:                                                                   # the pebble: NO, from under his toe - tik
        d = fall(t, .95); rock(c, 482 + d * .05, GL + 30 + settle + d, .3, 'NO', rot=.55 + d * .01)
    if t >= .87:                                                                   # one crumb from under it, a beat before he feels it
        d = fall(t, .87); rock(c, 458, GL + 52 + d, .07, '', rot=d * .03)
    dust(c, 570, GL + 150, t, brk + .3)
    hoody_ik(c, t, settle)
    if not crop: return S
    out = cairo.ImageSurface(cairo.FORMAT_RGB24, 540, 960); oc = cairo.Context(out)
    oc.scale(540 / CROP[2], 960 / CROP[3]); oc.translate(-CROP[0], -CROP[1]); oc.set_source_surface(S, 0, 0); oc.paint()
    return out

if __name__ == '__main__':
    if sys.argv[1:2] == ['frames']:
        d = sys.argv[2]; os.makedirs(d, exist_ok=True)
        for n in range(NF): draw(n / FPS).write_to_png(os.path.join(d, f'c{n:03d}.png'))
        print(NF, 'frames')
    else:
        idx = [round(i * FPS / 8) for i in range(int(DUR * 8) + 1) if round(i * FPS / 8) < NF]
        tw, th = 270, 480; cols = 8; rows = (len(idx) + cols - 1) // cols
        S = cairo.ImageSurface(cairo.FORMAT_RGB24, cols * tw, rows * (th + 30)); c = cairo.Context(S); c.set_source_rgb(.16, .16, .16); c.paint()
        for i, n in enumerate(idx):
            x, y = (i % cols) * tw, (i // cols) * (th + 30)
            c.save(); c.translate(x, y + 30); c.scale(.5, .5); c.set_source_surface(draw(n / FPS), 0, 0); c.paint(); c.restore()
            txt(c, '%.2f s' % (n / FPS), x + tw / 2, y + 16, 22, WHITE, lw=0)
        S.write_to_png(os.path.join(HERE, 'collapse_strip.png')); print(len(idx), 'tiles')
