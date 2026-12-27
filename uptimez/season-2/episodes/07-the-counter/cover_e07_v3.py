"""S2 E07 The Counter: cover B v3, THEY LOVE ME! (v2 rejected by Tomas, 27 Dec 19:18: the paper was a clump, nobody saw confetti, the flash hid the cannon.)
Confetti as in his own clip: small bent flakes and gold curls, each with air round it, out of a visible black bore, over his face and up past his head; grey smoke at the mouth.      python3 cover_e07_v3.py"""
import os, sys, math, random; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.argv = ["x"]
import cover_e07_v1 as C, cv2, numpy as np
P, S, V, HC = C.P, C.S, C.V, C.HC; INK = C.INK; OUT = os.path.join(HERE, "covers"); LEAN, FACE = -.085, 35
COL = ((.88, .11, .15), (.07, .60, .60), (.96, .72, .13), (1, 1, 1), (.88, .11, .15))


def flake(c, x, y, z, a, col, bend):
    """a bent bit of paper, its turned half in shade"""
    c.save(); c.translate(x, y); c.rotate(a); c.scale(z, z); w, h, b = 4.6, 2.5, bend
    def shape(x0, x1): f = lambda t: b * math.sin(t / w * 1.6); c.new_path(); c.move_to(x0, -h + f(x0)); [c.line_to(x0 + (x1 - x0) * i / 8, -h + f(x0 + (x1 - x0) * i / 8)) for i in range(1, 9)]; [c.line_to(x1 + (x0 - x1) * i / 8, h + f(x1 + (x0 - x1) * i / 8)) for i in range(9)]; c.close_path()
    shape(-w, w); c.set_source_rgb(*col); c.fill(); shape(.3, w); c.set_source_rgb(*(v * .78 for v in col)); c.fill(); shape(-w, w); c.set_source_rgb(*INK); c.set_line_width(.75); c.set_line_join(1); c.stroke(); c.restore()


def curl(c, x, y, z, a, col=(.96, .72, .13)):
    c.save(); c.translate(x, y); c.rotate(a); c.scale(z, z); c.set_line_cap(1); c.set_line_join(1)
    for w, q in ((2.9, INK), (1.7, col)):
        c.new_path(); [c.line_to(-9 + i * .3 + 1.8 * math.sin(i * .52), 3.0 * math.cos(i * .52)) for i in range(61)]; c.set_source_rgb(*q); c.set_line_width(w); c.stroke()
    c.restore()


def puff(c, x, y, r, seed):
    R = random.Random(seed); q = [(x + r * .62 * math.cos(i * 1.257), y + r * .5 * math.sin(i * 1.257), r * R.uniform(.46, .62)) for i in range(5)] + [(x, y, r * .7)]
    for g, col in ((1.1, INK), (0, (.72, .74, .77))): [(c.new_path(), c.arc(px, py, pr + g, 0, 7), c.set_source_rgb(*col), c.fill()) for px, py, pr in q]
    for px, py, pr in q[3:5]: c.new_path(); c.arc(px - pr * .1, py - pr * .15, pr * .62, 0, 7); c.set_source_rgb(.83, .85, .87); c.fill()


def cover(z=3.2, cx=29, cy=270, gun=1.16, gx=6, gy=2, seed=11):
    keep = P.GUN; x, y, s_, a = keep; P.GUN = (x + gx, y + gy, s_ * gun, a); d = P.DON; wy = d["feet"] - 118 * d["s"]; at = {}
    def don(k):
        c = k.c; c.save(); c.translate(d["x"], wy); c.rotate(LEAN); c.translate(-d["x"], -wy); S.don(FACE, pose="hips", mark=False, **d)(k); hx, hy, r = S.HEAD["at"]; c.restore(); q = LEAN; at["h"] = (d["x"] + (hx - d["x"]) * math.cos(q) - (hy - wy) * math.sin(q), wy + (hx - d["x"]) * math.sin(q) + (hy - wy) * math.cos(q), r)
    def cloud(k):
        c = k.c; R = random.Random(seed); hx, hy, r = at["h"]; mx, my = P.muzzle(-2); put = []; tries = 0
        puff(c, mx - 2, my + 21, 9, 3); puff(c, mx - 9, my - 25, 10, 5); puff(c, mx + 3, my - 37, 6.5, 7)
        free = lambda px, py: abs(px - (hx - .02 * r)) < .84 * r and (-.66 if px > hx else -.36) * r < py - hy < 1.04 * r          # eyes and mouth
        while len(put) < 96 and tries < 20000:
            tries += 1; u = R.random()
            if u < .36: t = R.random() ** .8; px = mx - 4 - t * (mx - hx + .2 * r); py = my - 2 - t * 10 + R.gauss(0, 6 + 17 * t)          # the shot, widening to his face
            else: q = math.radians(R.uniform(-172, 6)); rr = r * (.86 + R.random() * 1.05); px, py = hx + rr * 1.12 * math.cos(q), hy + rr * math.sin(q) - 2          # it breaks on him and flies up round his head
            if py < 224 or free(px, py) or math.hypot(px - (hx + .12 * r), (py - (hy - 1.55 * r)) * .62) < .40 * r: continue
            if any(math.hypot(px - e, py - f) < (9.4 if n else 11.5) for e, f, n in put): continue
            cu = R.random() < .08; put.append((px, py, not cu)); ang = math.atan2(py - my, px - mx) + R.uniform(-.9, .9); curl(c, px, py, R.uniform(.75, 1.0), ang) if cu else flake(c, px, py, R.uniform(.85, 1.25), ang, R.choice(COL), R.uniform(-1.6, 1.6))
        flake(c, hx - .03 * r, hy + .42 * r, 1.0, .25, COL[1], 1.0)          # the one where a nose would be
    try: im = V.figure(V.ground(), (d["x"] + cx, cy, z), [lambda k: P.cannon(k, 0, False, False), don, cloud])
    finally: P.GUN = keep
    q = im[1740:].astype(int); m = cv2.dilate(((q[..., 2] - q[..., 1] > 70) & (q[..., 2] > 110) & (q[..., 1] < 150)).astype(np.uint8), np.ones((7, 7), np.uint8)); m[:, :264] = 0; m[:, 412:] = 0; im[1740:][m > 0] = (242, 248, 248); ink = tuple(int(v * 255) for v in INK[::-1]); [cv2.line(im, a_, b_, ink, 9, cv2.LINE_AA) for a_, b_ in (((264, 1725), (275, 1925)), ((384, 1725), (409, 1925)))]          # the ketchup on his shirt: at phone size it reads as blood
    return C.two(im, "THEY", "LOVE ME!", 200, 408, .94)


if __name__ == "__main__":
    HC.OUT = OUT; im = cover(); cv2.imwrite(OUT + "/cover_e07_B_v3.png", im); HC.checks("e07_B_v3", im)
