"""Father and the two bodyguards on clear ground at the studio's size (1512x2688), from the series' own rigs and library hands."""
import os, sys, cv2, numpy as np, cairo, math
D = os.path.dirname(os.path.abspath(__file__)) + "/"; SP = D + "../../episodes/inserts/spoon-flick/"; UZ = D + "../../../"
_a, _c = sys.argv, os.getcwd(); sys.argv = ["x", "/tmp/e07/mid"]; os.chdir(SP); sys.path.insert(0, SP)
import dad_cup as DCUP; from kit import Ctx
sys.argv = _a; os.chdir(_c); EN, GA, DC = DCUP.EN, DCUP.M.GA, DCUP.EN.DC; INK = DCUP.V.INK; SUIT = (.115, .11, .125); W, H = 1512, 2688
def layer(fn):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s); c.set_line_cap(1); c.set_line_join(1); k = Ctx(c, 0); r = fn(k); s.flush(); q = np.ndarray((H, W, 4), np.uint8, s.get_data()).copy(); return q, r          # premultiplied
def png(c, a, at, piv, z, rot=0., flip=False):
    p = a.astype(np.float32); p[..., :3] *= p[..., 3:] / 255; p = np.ascontiguousarray(p.astype(np.uint8)); c.save(); c.translate(*at); c.rotate(math.radians(rot)); c.scale(-z if flip else z, z)
    c.set_source_surface(cairo.ImageSurface.create_for_data(p, cairo.FORMAT_ARGB32, p.shape[1], p.shape[0]), -piv[0], -piv[1]); c.get_source().set_filter(cairo.FILTER_GOOD); c.paint(); c.restore()
FIST = cv2.imread(UZ + "pick-a-side/gem_hands/guard_barfist_R.png", -1); REST = {s: cv2.imread(UZ + "daddys-home/gem_hands/guard_rest_%s.png" % s, -1) for s in "LR"}
def sleeve(c, s, pts, col=SUIT, w=30):
    for ww, cc in ((w + 7, INK), (w, col)):
        c.set_line_width(ww * s); c.set_source_rgb(*cc); c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.stroke()
if __name__ == "__main__":
    import inspect
    def f(k):
        with GA.armless(): a = DC.guard(k, 400, 2000, 3.); b = DC.father(k, 1050, 2000, 3.)
        print(a, b)
    q, _ = layer(f); a = q[..., 3]
    for x0, x1 in ((0, 720), (720, 1512)): ys, xs = np.nonzero(a[:, x0:x1]); print(xs.min() + x0, xs.max() + x0, ys.min(), ys.max())
    o = (q[..., :3] + np.array([190, 190, 190]) * (1 - a[..., None] / 255.)).astype(np.uint8); cv2.imwrite("/tmp/mom_leaving_cast.jpg", cv2.resize(o[700:2100], (1080, 1000)))
