"""Acting for the series' front-view cut-out rigs (docs/acting-v1.md), from *Daddy's Home* loop 1 (23 Dec), any rig, any film.
  bowed(k, x, feet, s, hip, draw, deg)      the legs still, the rest turned about the hip; + leans to the screen's left
  in_body(px, py, x, feet, s, hip, deg)     a room point in the bowed body's own frame: aim the arm there and the hand lands on it
  sleeve(k, shoulder, elbow, wrist, ...)    one round tapered arm instead of two straight pieces with a square elbow
  rocked(k, foot_x, feet, draw, up, deg)    one drawing of a big man's front walk (WALK), the whole figure over the planted foot
  squashed(k, x, feet, draw, i)             a blow goes through him (HIT: contact, rebound, rest)
  at(table, i)                              drawing i of a table, the last entry holds
  spread(spans), code(spans, a)             lip sync: the line's sounds over its voiced spans, the mouth of the drawing at a seconds
  loud(wave, sr, a)                         0 / 0.2 / 0.6 / 1.0: the robot's screen mouth, 0 is its smile
Twelve drawings a second. Needs numpy only; `draw(k)` is the film's own rig call and `k.c` its cairo context.
  python3 acting.py     the self-test, with planted faults"""
import math
import sys

import numpy as np

# drawings at 12 a second: wind-up, action, overshoot, settle (animator docs/rules-motion.md). Degrees, + toward the thing
BOW = {"set down": [-5, 6, 13, 9, 10], "look into": [3, -4, 7, 17, 13, 14, 14, 15, 14], "straighten": [15, 5, -4, 1, 0], "step up": [-7, 5, 0]}
# (x from the mark, lift, rock in degrees, swing of the arms in degrees): seven drawings, 0.58 s; he comes from the screen's left
WALK = [(-92, 0, 3, 4), (-76, 5, 1, 8), (-60, 2, -2.5, 6), (-46, 0, -3.5, -2), (-32, 5, -1, -8), (-18, 2, 2.5, -7), (-7, 0, 3, 0)]
STOP = [(0, 0, 1, 5), (2, 0, -1.5, 6), (1, 0, -0.6, 2), (0, 0, 0.6, -3), (0, 0, 0, -1), (0, 0, 0, 1), (0, 0, 0, 0)]
HIT = [(1.03, 0.965), (0.99, 1.012), (1.0, 0.995), (1, 1)]
VOW = set("AEOU")


def at(table, i):
    return table[min(max(i, 0), len(table) - 1)]


def in_body(px, py, x, feet, s, hip, deg):
    a = math.radians(deg); hy = feet + hip * s; u, v = px - x, py - hy
    return x + u * math.cos(a) - v * math.sin(a), hy + u * math.sin(a) + v * math.cos(a)


def bowed(k, x, feet, s, hip, draw, deg, leg=58, hem=20, legs=None, after=None):
    """hip: rig units above the feet, negative (client_ob.HIP). leg: half the trousers' width. legs(k): the same rig drawn with no
    hands, for the still half (a hanging hand left in it stays behind on the thigh). after(k): in the turned frame and not clipped,
    for that hand laid again whole over the leg"""
    if not deg:
        return draw(k)
    c = k.c; hy = feet + hip * s; w = leg * s
    c.save(); c.rectangle(x - w, hy + 2, 2 * w, -hip * s - 20 * s); c.rectangle(x - 90 * s, feet - 22 * s, 180 * s, 60 * s); c.clip(); (legs or draw)(k); c.restore()
    c.save(); c.translate(x, hy); c.rotate(-math.radians(deg)); c.translate(-x, -hy); c.save()
    c.rectangle(x - 500, hy - 600, 1000, 600 + hem * s); c.rectangle(x - 500, hy, 500 - w, 95 * s); c.rectangle(x + w, hy, 500 - w, 95 * s); c.clip(); o = draw(k); c.restore()
    if after:
        after(k)
    c.restore(); return o


def rocked(k, foot_x, feet, draw, up=0.0, deg=0.0):
    c = k.c; c.save(); c.translate(foot_x, feet - up); c.rotate(math.radians(deg)); c.translate(-foot_x, -feet)
    try:
        return draw(k)
    finally:
        c.restore()


def squashed(k, x, feet, draw, i):
    sx, sy = at(HIT, i) if i >= 0 else (1, 1); c = k.c; c.save(); c.translate(x, feet); c.scale(sx, sy); c.translate(-x, -feet)
    try:
        return draw(k)
    finally:
        c.restore()


def sleeve_path(x0, y0, xe, ye, x1, y1, w0, w1, n=22):
    qx, qy = 2 * xe - (x0 + x1) / 2, 2 * ye - (y0 + y1) / 2; qx, qy = xe * 0.7 + qx * 0.3, ye * 0.7 + qy * 0.3; a, b = [], []
    for j in range(n + 1):
        u = j / n; p, q, r = (1 - u) ** 2, 2 * u * (1 - u), u * u; x, y = p * x0 + q * qx + r * x1, p * y0 + q * qy + r * y1
        tx, ty = (1 - u) * (qx - x0) + u * (x1 - qx), (1 - u) * (qy - y0) + u * (y1 - qy); m = math.hypot(tx, ty) or 1; w = (w0 + (w1 - w0) * u) / 2
        a.append((x - ty / m * w, y + tx / m * w)); b.append((x + ty / m * w, y - tx / m * w))
    return a + b[::-1]


def sleeve(k, x0, y0, xe, ye, x1, y1, w0, w1, col, ink=(0.13, 0.10, 0.09), lw=2):
    """shoulder, elbow, wrist; the widths at the shoulder and the wrist. The hand is drawn after it, by the film"""
    c = k.c; c.new_path()
    for p in sleeve_path(x0, y0, xe, ye, x1, y1, w0, w1):
        c.line_to(*p)
    c.close_path(); c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(*ink); c.set_line_width(lw); c.set_line_join(1); c.stroke()


def spread(spans):
    """spans: [(from, to, "COCE")] in the take's own seconds, only where it is voiced -> [(from, to, sound)], vowels longer"""
    out = []
    for t0, t1, seq in spans:
        w = np.array([1.6 if q in VOW else 1.0 for q in seq]); e = t0 + np.concatenate([[0], np.cumsum(w / w.sum())]) * (t1 - t0); out += list(zip(e[:-1], e[1:], seq))
    return out


def code(spans, a, step=1 / 12.0):
    """the mouth (iwry_mouths: M C E A O U F) of the drawing that starts a seconds into the take, or None for the face's own"""
    best = None
    for b, d, q in spread(spans):
        o = min(d, a + step) - max(b, a); o += 0.012 if q in "MF" and o > 0 else 0
        if o > 0.018 and (best is None or o > best[0]):
            best = (o, q)
    return best[1] if best else None


def loud(wave, sr, a, step=1 / 12.0):
    x = np.abs(np.asarray(wave, float)); i = int(a * sr); w = x[max(i, 0):max(i + int(sr * step), 0)]
    if len(w) < sr / 60:
        return 0.0
    n = int(sr / 25); top = max(np.sqrt((x[j:j + n] ** 2).mean()) for j in range(0, max(len(x) - n, 1), n)) or 1.0; q = np.sqrt((w ** 2).mean()) / top
    return 0.0 if q < 0.14 else 0.2 if q < 0.36 else 0.6 if q < 0.66 else 1.0


def selftest():
    bad = []

    def ok(name, v):
        print("%-62s %s" % (name, "OK" if v else "FAIL")); bad.extend([] if v else [name])
    x, f, s, hip = 300.0, 500.0, 0.56, -150.0; p = (210.0, 330.0)
    for d in (14, -7):                                       # the aimed point, turned with the body, is the room point again
        u, v = in_body(*p, x, f, s, hip, d); a = -math.radians(d); hy = f + hip * s; r = (x + (u - x) * math.cos(a) - (v - hy) * math.sin(a), hy + (u - x) * math.sin(a) + (v - hy) * math.cos(a))
        ok("bow %+d: the hand lands on the thing" % d, math.dist(r, p) < 1e-6)
    ok("planted: aiming at the room point misses by a hand", math.dist(in_body(*p, x, f, s, hip, 14), p) > 15)
    q = np.array(sleeve_path(0, 0, 0, 60, 60, 60, 47, 34)); t = np.diff(np.vstack([q[:23]]), axis=0); an = np.degrees(np.unwrap(np.arctan2(t[:, 1], t[:, 0])))
    ok("sleeve: a square elbow bends less than 25 degrees a step", np.abs(np.diff(an)).max() < 25)
    ok("sleeve: the ends keep their widths", abs(math.dist(q[0], q[-1]) - 47) < 1e-6 and abs(math.dist(q[22], q[23]) - 34) < 1e-6)
    ln = [(0.0, 0.30, "MAC"), (0.50, 0.70, "FE")]
    ok("lips: m shows, the pause is the face's own mouth", code(ln, 0.0) == "M" and code(ln, 0.34) is None)
    ok("lips: every sound inside its span", all(0 <= b < e <= 0.70 + 1e-9 for b, e, _ in spread(ln)))
    sr = 8000; w = np.concatenate([np.zeros(sr // 4), np.sin(np.arange(sr // 4) * 0.3), np.zeros(sr // 4)])
    ok("robot: smile in silence, open on the voice", loud(w, sr, 0.05) == 0 and loud(w, sr, 0.33) == 1.0 and loud(w, sr, 9.0) == 0)
    ok("tables end at rest", at(BOW["straighten"], 99) == 0 and at(BOW["step up"], 99) == 0 and at(HIT, 99) == (1, 1) and at(STOP, 99) == (0, 0, 0, 0))
    try:
        import cairo
    except ImportError:
        print("no cairo here: the picture test did not run"); return False
    from types import SimpleNamespace as NS

    def pic(deg, **kw):
        sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, 600, 600); c = cairo.Context(sf); k = NS(c=c)

        def man(k, hand=True):
            k.c.set_source_rgb(0, 0, 1); k.c.rectangle(x - 30, f + hip * s, 60, -hip * s); k.c.fill(); k.c.set_source_rgb(0, 1, 0); k.c.rectangle(x - 40, f - 230, 80, 230 + hip * s); k.c.fill()
            if hand:
                k.c.set_source_rgb(1, 0, 0); k.c.rectangle(x + 20, f - 80, 26, 24); k.c.fill()
        bowed(k, x, f, s, hip, man, deg, **({"legs": lambda k: man(k, False), "after": lambda k: (k.c.set_source_rgb(1, 0, 0), k.c.rectangle(x + 20, f - 80, 26, 24), k.c.fill())} if kw else {})); sf.flush()
        a = np.ndarray((600, 600, 4), np.uint8, sf.get_data()).copy(); return a
    a0, a1, a2 = pic(0), pic(14, legs=1), pic(14); red = lambda a: (a[..., 2] > 200) & (a[..., 1] < 60)

    def turned(a):                                           # the plain picture's hand, turned the way the body was
        d = math.radians(14); hy = f + hip * s; Y, X = np.nonzero(red(a)); u, v = X - x, Y - hy; o = np.zeros((600, 600), bool); o[np.round(hy - u * math.sin(d) + v * math.cos(d)).astype(int), np.round(x + u * math.cos(d) + v * math.sin(d)).astype(int)] = True; return o
    same = lambda a: (red(a) & turned(a0)).sum() / (red(a) | turned(a0)).sum()
    ok("picture: the feet stay, the head goes left", (a0[480:500] == a1[480:500]).all() and np.nonzero(a1[290, :, 1] > 200)[0].mean() < x - 20)
    ok("picture: the hanging hand is whole after the bow (%.2f)" % same(a1), same(a1) > 0.75)
    ok("planted: without legs= and after= it is cut in two (%.2f)" % same(a2), same(a2) < 0.75)
    return not bad


if __name__ == "__main__":
    sys.exit(0 if selftest() else 1)
