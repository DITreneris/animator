"""The box of paperclips as a prop of its own (29 Dec; v3 after Tomas's review "kanceliarinių prekių akvariumas"): a low clear
plastic box, open on top, and 32 separate clips dropped one by one, each see-through between its wires, none through a wall.
One heap for every state: a state is the first N clips dropped, so what is left never moves.
box(c, state, far): state "full" 32, "half" 15, "one", "empty" or a number of clips; its bottom front edge centred at (0, 0), 60 units
wide; far=True is the drawing for medium and wide shots (fewer lines, the wire darker). python3 da_clipbox.py <out dir>: the PNGs."""
import math
import random
import sys
import cairo


def _h(s):
    return tuple(int(s[i:i + 2], 16) / 255 for i in (0, 2, 4))


INK, FRONT, SIDE, METAL, SHADE = _h("38251E"), _h("E5F3F4"), _h("C4DFE3"), _h("E1E3E4"), _h("A1ADB4")
W, H, DX, DY, FL = 60.0, 28.0, 5.0, 8.0, 6.0   # front wall; the back wall's top: DX in, DY higher; the floor's far edge, FL higher
LW = 1.45                                      # the box's outline: 100 %; the front rim 65 %, the back edges 30 %
N = {"full": 32, "half": 15, "one": 1, "empty": 0}
A, B, C_ = 3.05, 2.3, 1.45                     # half heights of the clip's three bends; its length is 12.9, 21 % of the box


def _wire():
    """the clip's centre line, from one open end to the other"""
    p = [(-2.6, A)]
    arc = lambda x, y, r, a0, a1: [(x + r * math.cos(a0 + (a1 - a0) * i / 14), y + r * math.sin(a0 + (a1 - a0) * i / 14)) for i in range(15)]
    p += arc(3.0, 0, A, math.pi / 2, -math.pi / 2); p += arc(-3.7, -A + B, B, -math.pi / 2, -3 * math.pi / 2)
    p += arc(2.2, 2 * B - A - C_, C_, math.pi / 2, -math.pi / 2); p.append((-2.4, 2 * B - A - 2 * C_)); return p


WIRE = _wire()
PICK = (66, 0.1)


def points(q, wire=None):
    x, y, a, sy = q[:4]; ca, sa = math.cos(a), math.sin(a)                      # turned in its own plane, then laid back by sy
    return [(x + u * ca - v * sa, y + (u * sa + v * ca) * sy) for u, v in wire or WIRE]


def _heap(seed=5, lock=0.42, tries=16):
    """(x, y, angle, lay, depth) in the order they fell: each comes down until it rests on what is under it"""
    r = random.Random(seed); n = 57; top = [0.0] * n; o = []; edge = W / 2 - 1.75
    for i in range(N["full"]):
        d = 0.45 if i == 0 else r.random()                                      # how far back in the box
        half = edge - DX * d * 0.8
        if i == 0:
            q = (-4.0, 0, 0.32, 0.42, d)
        else:
            up = i % 8 == 5                                                     # a few stand nearly upright
            a = r.choice((-1, 1)) * (r.uniform(1.1, 1.45) if up else r.uniform(0.05, 0.75)) + (math.pi if r.random() < 0.5 else 0)
            q = (0, 0, a, r.uniform(0.85, 1.0) if up else r.uniform(0.55, 1.0), d)
        p = points(q); x0, x1 = min(v[0] for v in p), max(v[0] for v in p); best = None
        for _ in range(1 if i == 0 else tries):                                     # it slides to the lowest of a few places
            x = q[0] if i == 0 else r.uniform(-half - x0, half - x1)
            if i and i % 7 == 3:
                x = -half - x0 if r.random() < 0.5 else half - x1               # leaning on a wall
            cols = range(max(0, int(x + x0 + 28)), min(n, int(x + x1 + 29)))
            rest = sum(sorted((top[k] for k in cols), reverse=True)[:7]) / 7
            if best is None or rest < best[0]:
                best = (rest, x, cols)
        rest, x, cols = best; low = max(v[1] for v in p); hi = min(v[1] for v in p)
        base = max(rest, FL * d * (0.75 if i else 0.9)) + 1.35
        y = -base - low
        y = max(y, -H + 1.6 - hi)
        for k in cols:
            top[k] = max(top[k], min(-(y + hi), base + lock * (low - hi)))
        o.append((x, y, q[2], q[3], d))
    return o


def _reach(h, n):
    return max(-min(v[1] for v in points(q)) for q in h[:n]) / H


HEAP = _heap(*PICK)


FAR = [(-2.4, 2.9)] + [(2.9 + 2.9 * math.cos(math.pi / 2 - math.pi * i / 10), 2.9 * math.sin(math.pi / 2 - math.pi * i / 10)) for i in range(11)] \
    + [(-3.4 - 2.4 * math.sin(math.pi * i / 10), -0.5 - 2.4 * math.cos(math.pi * i / 10)) for i in range(11)] + [(2.2, 1.9)]   # two bends only


def clip(c, q, far=False, quiet=False):
    p = points(q, FAR if far else None); c.set_line_cap(1); c.set_line_join(1)
    def path():
        c.new_path(); [c.line_to(*v) for v in p]
    if far:
        path(); c.set_source_rgb(*(SHADE if quiet else INK)); c.set_line_width(0.9 if quiet else 1.15); c.stroke(); return
    path(); c.set_source_rgb(*INK); c.set_line_width(1.12); c.stroke()
    path(); c.set_source_rgb(*(SHADE if q[4] > 0.62 else METAL)); c.set_line_width(0.52); c.stroke()


def _loud(a):
    """for the small drawing: the clips in front that do not cover one another; they stay the same ones in every state"""
    o = []
    for q in sorted(a, key=lambda q: q[4]):
        if all(abs(q[0] - v[0]) > 10.5 or abs(q[1] - v[1]) > 5.6 for v in o):
            o.append(q)
    return o


LOUD = [HEAP[0]] + [q for q in _loud(HEAP[1:15])]
LOUD += [q for q in _loud(HEAP[15:]) if all(abs(q[0] - v[0]) > 9 or abs(q[1] - v[1]) > 5 for v in LOUD)]


def left(state):
    return HEAP[:N.get(state, state)]


def _poly(c, p, r0=0.0):
    c.new_path(); m = len(p)
    for i in range(m):
        r = r0 if len(p) != 6 or i in (0, 1) else 0.7
        (ax, ay), (bx, by), (cx, cy) = p[i - 1], p[i], p[(i + 1) % m]; u = math.hypot(ax - bx, ay - by); v = math.hypot(cx - bx, cy - by)
        s, e = (bx + (ax - bx) * r / u, by + (ay - by) * r / u), (bx + (cx - bx) * r / v, by + (cy - by) * r / v)
        c.line_to(*s); c.curve_to((s[0] + 2 * bx) / 3, (s[1] + 2 * by) / 3, (e[0] + 2 * bx) / 3, (e[1] + 2 * by) / 3, *e)
    c.close_path()


def box(c, state="full", far=False):
    w, h = W / 2, H; c.save(); c.set_line_join(1); c.set_line_cap(1)
    out = [(-w, 0), (w, 0), (w, -h), (w - DX, -h - DY), (-w + DX, -h - DY), (-w, -h)]
    _poly(c, out, 1.6); c.set_source_rgb(*SIDE); c.fill()
    _poly(c, [(-w + DX, -FL), (w - DX, -FL), (w - DX, -h - DY + 0.4), (-w + DX, -h - DY + 0.4)]); c.set_source_rgb(*FRONT); c.fill()
    c.set_source_rgb(*SHADE); c.set_line_width(LW * 0.3 * (1.5 if far else 1))
    for q in (((-w + 0.6, -0.6), (-w + DX, -FL), (-w + DX, -h - DY)), ((w - 0.6, -0.6), (w - DX, -FL), (w - DX, -h - DY)), ((-w + DX, -FL), (w - DX, -FL))):
        c.new_path(); [c.line_to(*v) for v in q]; c.stroke()
    a = left(state)
    if a:                                                                       # one flat contact shadow, under the first clip
        p = points(a[0]); x0, x1, y1 = min(v[0] for v in p), max(v[0] for v in p), max(v[1] for v in p)
        c.save(); c.translate((x0 + x1) / 2 + 0.8, y1 + 0.15); c.scale((x1 - x0) / 2 + 0.6, 0.95); c.new_path(); c.arc(0, 0, 1, 0, 7); c.restore()
        c.set_source_rgb(*SHADE); c.fill()
    for q in sorted(a, key=lambda q: (far and q in LOUD, -q[4])):               # the far ones first
        clip(c, q, far, quiet=q not in LOUD)
    _poly(c, [(-w + 5, -h + 0.8), (-w + 10.5, -h + 0.8), (-w + 4.5, -7), (-w + 1.2, -7), (-w + 1.2, -11.5)])   # the plastic's one flat sheen
    c.set_source_rgba(1, 1, 1, 0.42); c.fill()
    c.set_source_rgb(1, 1, 1); c.set_line_width(0.7); c.move_to(-w + 1.4, -h + 1.0); c.line_to(w - 1.4, -h + 1.0); c.stroke()   # the lip's thickness
    c.set_source_rgb(*INK); c.set_line_width(LW * 0.65); c.move_to(-w, -h); c.line_to(w, -h); c.stroke()
    _poly(c, out, 1.6); c.set_line_width(LW * (1.25 if far else 1)); c.stroke(); c.restore()


def png(path, state, z=20, far=False):
    P = 4; su = cairo.ImageSurface(cairo.FORMAT_ARGB32, int((W + 2 * P) * z), int((H + DY + 2 * P) * z)); c = cairo.Context(su)
    c.scale(z, z); c.translate(W / 2 + P, H + DY + P); box(c, state, far); su.write_to_png(path)


if __name__ == "__main__":
    import os
    d = sys.argv[1]; os.makedirs(d, exist_ok=True)
    for n in N:
        png(d + "/clipbox_%s.png" % n, n); png(d + "/clipbox_%s_far.png" % n, n, far=True)
