"""Ruby TV 3, LOST COUNT: the money tower (prop, draft for Tomas's yes). Plain notes in the greens of Dad's counting picture: no lion bands (S13), no real currency.
tower(c, x, y, n) standing; slip(c, x, y, push, hy) the microphone pushes it, the notes slide over each other; Fall(x, y, push, hy).draw(c, t) the same notes in the air and then the pile (t=9: at rest); note_flat(c, x, y) one note on the table; note(c, ...) a loose one."""
import math, random, cairo
INK = (.13, .10, .08); G, GL, GD = (.56, .66, .42), (.70, .79, .56), (.36, .46, .27); NW, LH = 196, 15          # a note's width, one layer (4 notes)
def _path(c, P): c.new_path(); [c.line_to(*p) for p in P]; c.close_path()
def _q(P, x, y, a): s, t = math.sin(a), math.cos(a); return [(x + px * t - py * s, y + px * s + py * t) for px, py in P]
def note(c, x, y, a=0., s=1., tilt=1., bend=0.):
    """a loose note, seen from any side: tilt squeezes its height, bend curls it."""
    w, h = NW / 2 * s, 43 * s * tilt; N = 8; top = [(-w + 2 * w * i / N, -h + bend * s * math.sin(math.pi * i / N)) for i in range(N + 1)]; bot = [(-w + 2 * w * i / N, h + bend * s * math.sin(math.pi * i / N)) for i in range(N, -1, -1)]
    c.set_line_join(1); _path(c, _q(top + bot, x, y, a)); c.set_source_rgb(*GL if tilt > .55 else G); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(8 * s); c.stroke()
    if tilt > .3: k = .82; _path(c, _q([(px * k, (py - bend * s * .5) * k * .92 + bend * s * .5) for px, py in top + bot], x, y, a)); c.set_source_rgb(*GD); c.set_line_width(4 * s); c.stroke(); c.save(); c.translate(x, y); c.rotate(a); c.translate(0, bend * s * .8); c.scale(1, tilt); c.arc(0, 0, 19 * s, 0, 7); c.restore(); c.set_source_rgb(*GD); c.fill()
def note_flat(c, x, y, a=0.): note(c, x, y - 13, a, 1., .34)
def _layers(n, seed=5): r = random.Random(seed); return [(r.uniform(-9, 9), r.uniform(-.012, .012), r.random()) for _ in range(n)]
N = 30; LOOSE, SHADE = False, False                                                                                       # opt-in (LOST COUNT v2, audit of 25 Dec): notes sticking out of the tower; a contact shadow under the money
STICK = {4: (1, 46, .30), 10: (-1, 40, .22), 15: (1, 30, -.10), 21: (-1, 52, .34), 26: (1, 50, .26)}      # layer: side, how far out, droop at the end
def shade(c, x0, x1, y, a=.42):
    """the money's own shadow on the table: soft at the ends, hard under it."""
    if not SHADE: return
    for k, q in ((1., .4), (.94, .35), (.88, .45)): w = (x1 - x0) / 2 + 34; c.save(); c.translate((x0 + x1) / 2 + 8, y); c.scale(w * k, 17 * k); c.new_path(); c.arc(0, 0, 1, 0, 7); c.restore(); c.set_source_rgba(.05, .02, .02, a * q); c.fill()
def tower(c, x, y, n=N, off=None, top=True, seed=5):
    """n layers of four notes; off(i): how far layer i has slid to the right, px. A layer never bends or turns with the rest: they slide."""
    L = _layers(n, seed); P = []
    for i, (dx, a, q) in enumerate(L):
        X = x + dx + (off(i) if off else 0); Y = y - LH * i; A = a; P.append((_q([(-NW / 2, 0), (-NW / 2, -LH), (NW / 2, -LH), (NW / 2, 0)], X, Y, A), q, X, Y, A))
    c.set_line_join(1)
    if seed == 5 and n: shade(c, x - NW / 2, x + NW / 2, y + 4)
    if LOOSE and seed == 5:
        for i, (sd, d, dr) in STICK.items():
            if i < min(n, len(P) - (1 if n < 30 else 0)):
                _, _, X, Y, A = P[i]; hx = X + sd * (NW / 2 - 14); d += 14; e = d * dr; _path(c, [(hx, Y - 12)]); c.new_path(); c.move_to(hx, Y - 13); c.curve_to(hx + sd * d * .5, Y - 13, hx + sd * d * .8, Y - 13 + e * .5, hx + sd * d, Y - 13 + e); c.line_to(hx + sd * (d - 3), Y - 4 + e); c.curve_to(hx + sd * d * .8, Y - 4 + e * .5, hx + sd * d * .5, Y - 4, hx, Y - 4); c.close_path(); c.set_source_rgb(*INK); c.set_line_width(13); c.stroke_preserve(); c.set_source_rgb(*GL); c.fill()
    for p, *_ in P: _path(c, p); c.set_source_rgb(*INK); c.set_line_width(17); c.stroke()
    if top and n: _, _, X, Y, A = P[-1]; T = _q([(-NW / 2, -LH), (-NW / 2 + 26, -LH - 34), (NW / 2 + 12, -LH - 34), (NW / 2, -LH)], X, Y, A); _path(c, T); c.set_source_rgb(*INK); c.set_line_width(17); c.stroke()
    for p, q, *_ in P: _path(c, p); c.set_source_rgb(*(G if q < .62 else GL)); c.fill(); c.move_to(*p[1]); c.line_to(*p[2]); c.set_source_rgb(*GD); c.set_line_width(3.2); c.stroke()
    if top and n: _path(c, T); c.set_source_rgb(*GL); c.fill(); m = [sum(v[i] for v in T) / 4 for i in (0, 1)]; c.save(); c.translate(*m); c.scale(1, .42); c.arc(0, 0, 21, 0, 7); c.restore(); c.set_source_rgb(*GD); c.fill()
    return y - LH * n - (34 if top else 0)
def slides(push, hy, y, n=N, seed=11):
    """how far each layer has gone when something has pushed `push` px at height hy: the foot (a fifth) stands, the layers at the blow go all the way, those above lag behind; in packs of 2-4, each pack by itself."""
    r = random.Random(seed); h = min(.92, max(.5, (y - hy) / (LH * n))); O = []; i = 0
    while i < n:
        m = r.choice((2, 3, 3, 4)); f = (i + m / 2) / n; g = 0 if f < .2 else ((f - .2) / (h - .2)) ** 1.5 if f < h else 1 - .5 * (f - h) / (1.001 - h); O += [push * g * r.uniform(.86, 1.06)] * m; i += m
    return O[:n]
def slip(c, x, y, push, hy, n=N): O = slides(push, hy, y, n); return tower(c, x, y, n, lambda i: O[i])
def pack(c, x, y, a, m=3):
    """m layers still together, turned by a."""
    c.save(); c.translate(x, y); c.rotate(a); tower(c, 0, LH * m / 2, m, top=False, seed=3); c.restore()
class Fall:
    """What stood is what lies: every layer above the foot has its own place in the pile. Each piece flies from where it slid to, by gravity, to that place. x0, x1: the pile's ends."""
    GR = 4200.
    def __init__(s, x, y, push, hy, x0=455, x1=880, n=N, foot=6, seed=21):
        r = random.Random(seed); O = slides(push, hy, y, n); s.x, s.y, s.foot = x, y, foot; s.P = []; mid = (x0 + x1) / 2 - 20; hw = (x1 - x0) / 2 + 60; hill = lambda X: max(0, 1 - ((X - mid) / hw) ** 2)
        T = [('p', X, y - 22 - d, a) for X, d, a in ((x0 + 28, 6, -.10), (x0 + 172, 0, .03), (x0 + 268, 16, -.17), (x1 - 34, 8, .12))] + [('p', mid - 120 + 240 * i / 2 + r.uniform(-8, 8), y - 70, r.uniform(-.13, .13)) for i in range(3)]      # packs of three: the pile's body
        T += [('n', X, y - 34 - 122 * hill(X) * r.uniform(.45, 1.), r.uniform(-.38, .38)) for X in [x0 + (x1 - x0) * (i + r.random()) / 26 for i in range(22)]] + [('n', X, y - 14 - d, a) for X, d, a in ((x0 - 2, 0, .10), (x0 + 118, 12, -.24), (x0 + 236, 0, .06), (x0 + 330, 16, .27), (x1 + 4, 2, -.08))]; T += [('n', 905, y - 176, -.22)]                 # loose ones over it, one on Father's own wad
        T += [('off', X, y + 640, r.uniform(-1, 1)) for X in (430, 640, 812)]                                                                                                            # over the table's edge
        for j, (k, X, Y, a) in enumerate(T):
            i = min(n - 1, foot + int((n - foot) * (j * .618 % 1))); sx, sy = x + O[i] + r.uniform(-20, 20), y - LH * i; d = max(0, (i - foot) / (n - foot)); t0 = .05 * (1 - d) + r.uniform(0, .03); tt = (.17 if k == 'p' else r.uniform(.2, .36) if k == 'n' else r.uniform(.4, .5)); s.P.append((k, sx, sy, X, Y, a, t0, tt, r.choice((-1, 1)) * r.uniform(3, 9), r.uniform(-16, 16), r.uniform(0, 6)))
        s.P.sort(key=lambda p: (p[0] == 'off', p[0] == 'n', p[4] + (30 if p[0] == 'n' else 0)))
    def draw(s, c, t, over=False):
        """over=False: all but the notes that go over the edge; over=True: only those (draw them after the table)."""
        if not over and SHADE: e = min(1, max(0, (t - .08) / .3)); xs = [p[3] for p in s.P if p[0] != 'off' and p[3] < 900]; w0, w1 = s.x - NW / 2, s.x + NW / 2; shade(c, w0 + (max(min(xs) - 70, getattr(s, 'shx', -999)) - w0) * e, w1 + (max(xs) + 70 - w1) * e, s.y + 4)
        if not over: tower(c, s.x, s.y, s.foot, lambda i: 5 * i * min(1, t / .1), top=t > .03)
        for k, sx, sy, X, Y, a, t0, tt, sp, be, ph in s.P:
            if (k == 'off') != over: continue
            u = min(1, max(0, (t - t0) / tt)); T_ = tt * u; vy = (Y - sy) / tt - s.GR * tt / 2 if k != 'n' else (Y - sy) / tt - 1500 * tt; g = s.GR if k != 'n' else 3000; x_, y_ = sx + (X - sx) * (1 - (1 - u) ** 1.5), sy + vy * T_ + g * T_ * T_ / 2
            if k == 'off' and u >= 1: continue
            if k == 'p': pack(c, x_, y_, a * u + .5 * math.sin(math.pi * u) * (1 if sp > 0 else -.4))
            else:
                q = math.sin(math.pi * u) if k == 'n' else min(1, 3 * u); note(c, x_, y_, a * u + sp * .16 * q, .95, .36 + (.12 + .5 * abs(math.sin(ph + sp * u * 1.4))) * q, be * q + (4 * math.sin(ph) if u >= 1 else 0))
