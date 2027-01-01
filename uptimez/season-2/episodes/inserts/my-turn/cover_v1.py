"""My Turn: three covers from the film's own drawings, on the Ruby TV dressing (rays2, title from ruby-tv/03-dad/work/covers.py). python3 cover_v1.py [A B C]; the checks sheet comes with them"""
import os, sys, ast; WANT = sys.argv[1:] or ["A", "B", "C"]; sys.argv = ["x", "cuts", "/tmp/mt/f/cc.json"]
import cv2, cairo, math, numpy as np, film_v1 as M
FACE = 32; D = os.path.dirname(os.path.abspath(__file__)) + "/"; W, H = 1080, 1920; YR, XR = np.mgrid[0:H, 0:W]; _s = open(M.S2 + "/ruby-tv/03-dad/work/covers.py").read(); _t = open(M.S2 + "/ruby-tv/07-mom-leaving/cover.py").read()
def _take(src, names): exec("\n".join(ast.get_source_segment(src, n) for n in ast.parse(src).body if isinstance(n, ast.FunctionDef) and n.name in names), globals())
_take(_t, ("lam", "over_", "sheet")); _take(_s, ("rays2", "title"))
def put(im, q, x, y): return M.put(im, q, int(x), int(y))
def desk(im, t):
    def f(c): c.rectangle(0, t, W, H); c.set_source_rgb(*M.F.wood); c.fill(); c.set_source_rgb(*M.INK); c.set_line_width(10); c.move_to(0, t); c.line_to(W, t); c.stroke()
    return M.draw(im, f)
def bg(x, y): return np.ascontiguousarray(rays2(x, y)[..., :3])
def vale(im, t, face, o, cx, k, i=3, dy=0, turn=0):
    old = M.T; M.T = t
    try: return M.man(im, i, face, o, cx, k, dy, turn)
    finally: M.T = old
def dad(im, k, cx, s, t, other=None):
    f, g = M.cigar(k, 0, s); X, Y = cx - 640 * s, t - 587 * s; put(im, f, X, Y); im = desk(im, t); im = other(im) if other else im; return put(im, g, X, Y)
def apart(k):
    """Don singing and Ruby, each whole, from a frame of the clip where they do not touch"""
    a = M.clip()[k]; o = a[..., ::-1].astype(np.float32).copy(); q = M.cut(M.lips.relip(o, M.lips.lenses(o, (270, 60, 520, 380), 38), 19).clip(0, 255).astype(np.uint8)[..., ::-1]); n, l, *_ = cv2.connectedComponentsWithStats((q[..., 3] > 60).astype(np.uint8)); a, b = l[150, 382], l[200, 880]; out = []
    for i in (a, b): z = q.copy(); z[..., 3] = z[..., 3] * cv2.dilate((l == i).astype(np.uint8), np.ones((3, 3), np.uint8)); out.append(z)
    return out[0], M.badge(out[1]), a != b and a > 0 and b > 0


def A():
    """the old man blows his smoke, the one who asked for money holds his breath"""
    im = bg(540, 1000); im = dad(im, 133, 235, 1.12, 1650, lambda q: vale(q, 1650, 15, 0, 735, 1.02, 10)); q = M.fumes(96); put(im, q, 330, 1010)
    return title(im, [("PAY PER TAP", 540, 440, 172)])
def B():
    """a tower of cash, and what it has bought: Don"""
    im = bg(560, 900); M.head(im, 19, 900, 590, 900, 0); q = M.size(M.bank(23), 800)
    return title(dad(im, 170, 250, .92, 1650, lambda im: put(im, q, 772, 1650 + 118 - 800)), [("STARS ARE", 540, 380, 168), ("EXPENSIVE", 540, 540, 168)])
def C():
    """he has seen how a star is made, and it is his turn"""
    im = bg(540, 900); s = 1.56; f = 1655; k = next(k for k in (20, 46, 22, 48, 97, 205, 230) if apart(k)[2]); d, r, _ = apart(k)
    put(im, M.size(r, int(720 * s)), 850 - 880 * s, f - 720 * s); put(im, M.size(d, int(720 * s)), 222 - 382 * s, f - 720 * s); im = desk(im, 1650); vale(im, 1650, FACE, 0, 540, .88, 10)
    return title(im, [("MY TURN", 540, 440, 230)])
if __name__ == "__main__":
    os.makedirs(D + "covers", exist_ok=True); R = [(n, np.ascontiguousarray(globals()[n]()[..., :3])) for n in WANT]
    for n, i in R: cv2.imwrite(D + "covers/my_turn_%s.png" % n, i)
    cv2.imwrite("/tmp/mt/f/cov.jpg", np.hstack([cv2.resize(i, (720, 1280), interpolation=cv2.INTER_AREA) for _, i in R])); sheet(R, D + "covers/my_turn_checks.png")
