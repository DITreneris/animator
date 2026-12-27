"""S2 E07 The Counter: covers v1, three concepts (docs/rules-covers.md 0-2), drawn with the film's own figures through a cover camera, never a frame of the cut. The season's gold title and lit wall are imported (E05's cover).
  A  THEY LOVE ME!    Don in love with his thousand fans; Pam in front, bored, makes them with one finger. Emotion: adored against bored. Object: the red button.
  B  YOU'RE WELCOME.  the cannon has fired in Don's face and he is still pleased with himself (his line). Object: the cannon.
  C  MOVE OVER.       Father takes the button from Pam (his line). Object: the button under two fingers.
  python3 cover_e07_v1.py [out dir]"""
import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "covers"); sys.argv = ["x", "/tmp/e07/mid"]; sys.path.insert(0, HERE)
import e07_mid as M, cv2, numpy as np, math, random
S, GA, EN, HN, P = M.S, M.GA, M.EN, M.HN, M.P; sys.path.insert(0, os.path.join(HERE, "../05-mentioned")); sys.argv = ["x"]
import cover_e05_v1 as V
HC, H, W = V.HC, V.H, V.W; DESK = S.DESK; INK = P.kit.INK
two = lambda im, a, b, size, y=400, d=.98: HC.title(HC.title(im, a, size=size, y=y), b, size=size, y=int(y + size * d))


def desk(k):
    c = k.c; y = DESK + 1; c.rectangle(400, y - 13, 700, 24); c.set_source_rgb(.945, .905, .82); c.fill(); c.rectangle(400, y + 11, 700, 90); c.set_source_rgb(.545, .435, .34); c.fill(); c.set_source_rgb(*INK); c.set_line_width(2.4)
    for v in (y - 13, y + 11): c.move_to(400, v); c.line_to(1100, v); c.stroke()


def screen(x, s):
    """her laptop with the button alone, big and red: the picture must hold at 120 px"""
    def f(k): S.laptop(k.c, x, DESK + 6, s, "", ""); M.button(k.c, x, DESK + 6 - 29 * s, 42 * s, 22 * s, False, dx=.05)
    return f


def pam(x, s, look): return lambda k: GA.armless_only(k, "pam", x, M.F, s, "stare", look)
def press(x, s, t=0.0): return lambda k: GA.lay(k, "pam", "type/press", x, M.F, s, turn=(0, t))


def cover_a():
    HN.left_points(); im = V.figure(V.ground(), (725, 200, 3.0), [lambda k: S.don(47, pose="clasp", mark=False, x=677, feet=M.F - 6, s=.70)(k), pam(722, .62, (.5, .8)), desk, screen(784, 1.08), press(722, .62)]); return two(im, "THEY", "LOVE ME!", 200, 392, .94)


def cover_b():
    k0 = dict(P.DON); f = [lambda k: P.cannon(k, 0, False, False), lambda k: S.don(35, pose="hips", mark=False, **P.DON)(k), lambda k: P.lying(k, *S.HEAD["at"], nose=False)]
    def air(k):
        R = random.Random(8); hx, hy, r = S.HEAD["at"]
        for _ in range(40):
            x, y = R.uniform(hx - 95, hx + 95), R.uniform(hy - 78, hy + 150)
            kd = P.kinds(R)
            if math.hypot(x - hx, y - hy) > 1.25 * r and not (abs(x - hx) < 34 and y < hy) and not (abs(x - hx) < 40 and y > hy): P.scrap(k.c, x, y, R.uniform(1.3, 1.9), R.uniform(0, 3), R.choice(P.PAPER), kind=kd)
    im = V.figure(V.ground(), (P.DON["x"] + 40, 280, 3.15), f + [air]); return two(im, "YOU'RE", "WELCOME.", 195, 385, .94)


def cover_c():
    HN.left_points(); keep = dict(EN.DAD); EN.DAD.update(x=810, s=.62, feet=M.F + 4)
    try: im = V.figure(V.ground(), (755, 226, 2.9), [pam(701, .66, (1.3, .1)), lambda k: EN.dad(k, (-.9, .9)), desk, screen(757, 1.12), press(701, .66), lambda k: EN.lay(k, EN.HEAD["at"], "point", -math.radians(EN.DOWN))])
    finally: EN.DAD.update(keep)
    return two(im, "MOVE", "OVER.", 225, 410, .92)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True); HC.OUT = OUT; Q = []
    for n, fn in (("A", cover_a), ("B", cover_b), ("C", cover_c)): im = fn(); cv2.imwrite(os.path.join(OUT, "cover_e07_%s_v1.png" % n), im); Q.append(HC.checks("e07_" + n, im))
    cv2.imwrite(os.path.join(OUT, "cover_e07_ABC_feed.png"), np.hstack([np.pad(cv2.resize(s, (240, 426), interpolation=cv2.INTER_NEAREST), ((10, 10), (10, 10), (0, 0)), constant_values=255) for s in Q]))
