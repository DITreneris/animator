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
from pit_v1 import L, Rr, wall_x, FAILS, REJ, DECKS, SM
from keyposes import slab, step_hoody, HX, HS, R, K
from frame0 import W, H, GL, rock, INK, WHITE, hx, ell, fs, txt

FPS, DUR = 30, 1.9
NF = int(round(FPS * DUR))
CROP = (110, GL - 620, 720, 1280)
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
    if t < brk:
        c.move_to(*LEDGE[0]); [c.line_to(*p) for p in LEDGE[1:]]; c.close_path(); fs(c, hx('c29a62'), 6)
    else:
        c.save(); d = fall(t, brk); c.translate(684, GL + 326 + d); c.rotate(.6 + (t - brk) * 6); c.translate(-680, -GL - 326)
        c.move_to(*LEDGE[0]); [c.line_to(*p) for p in LEDGE[1:]]; c.close_path(); fs(c, hx('c29a62'), 6); c.restore()
    crack(c, .45 * ss(seg(t, 1.05, brk)))
    if t >= 1.02:                                                                  # the chip: from right under FAIL's right end
        d = fall(t, 1.02); c.save(); c.translate(712, GL + 300 + d); c.rotate(d * .02)
        c.move_to(-14, -8); c.line_to(10, -12); c.line_to(16, 6); c.line_to(-4, 14); c.close_path(); fs(c, hx('c29a62'), 4); c.restore()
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
        d = fall(t, .95); rock(c, 510 + d * .05, GL + 112 + settle + d, .3, 'NO', rot=.55 + d * .01)
    if t >= .87:                                                                   # one crumb from under it, a beat before he feels it
        d = fall(t, .87); c.save(); c.translate(486, GL + 120 + d); c.rotate(d * .03)
        c.move_to(-7, -5); c.line_to(6, -6); c.line_to(8, 4); c.line_to(-3, 7); c.close_path(); fs(c, hx('8c8c88'), 3); c.restore()
    dust(c, 570, GL + 150, t, brk + .3)
    # Hoody: steps down onto REJECTED's top (beside the gap) at .3-.6, sinks with it after the break, knee buckles, snaps the foot back
    step_in = ss(seg(t, .02, .4)); sink = min(160, fall(t, brk + .14) * .35) * (1 - ss(seg(t, 1.7, 1.85)))
    back = ss(seg(t, 1.7, 1.85))
    fx_, fy_ = 107 * step_in + 40 * back, -90 * (1 - step_in) + (104 + settle / HS) * step_in + sink / HS - 210 * back
    commit = ss(seg(t, .45, .85)) * (1 - ss(seg(t, 1.0, 1.25)))                    # weight onto the stone: he trusts it
    lean = -.07 * (1 - step_in) + .11 * commit + .05 * ss(seg(t, brk + .2, 1.6)) - .14 * back
    shift = 34 * commit + 22 * ss(seg(t, brk + .2, 1.55)) * (1 - back)
    expr = 'happy' if t < .99 else 'shock'                                        # the viewer sees the slip first; he feels it at 1.0
    arms = ('out', 'flail') if t >= 1.4 else (('rest', 'out') if t >= 1.0 else ('rest', 'rest'))
    step_hoody(c, expr, x=HX + 40 + shift, foot=(fx_ - shift / HS, fy_), lean=lean, arms=arms)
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
