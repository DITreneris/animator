"""The spoon flick: covers v1, three concepts (docs/rules-covers.md 0-2), her pictures and Father's rig drawn large on the season's lit wall, the season's gold title; never a frame of the cut.
  A  OOPS!      coffee runs down his unmoved face; she beside him, the spoon still up, all innocence.  B  TOO FAKE.  she weeps, hand on heart; he drinks his coffee and believes nothing.  C  SO SORRY!  she aims, the coffee is on its way to him.
  python3 cover_spoon_v1.py [out dir]"""
import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "covers"); os.makedirs(OUT, exist_ok=True); sys.argv = ["x", "/tmp/e07/mid"]
import spoon_revenge as R, cv2, numpy as np, cairo, math; from spoon_revenge import SA, O, DP, M
sys.path.insert(0, os.path.join(HERE, "../../../ruby-tv")); sys.path.insert(0, os.path.join(HERE, "../../05-mentioned")); sys.argv = ["x"]
import cover_e05_v1 as V; HC = V.HC; HC.OUT = OUT; W, H = 1080, 1920; B, INK = R.B, R.INK
def her(pose, face, z, at, hand=None, left=None, tear=None, stain=None, mouth=None, turn=False):
    """her picture enlarged, her face, tear and stain drawn anew at that size; at: where the middle of her head goes"""
    a, _ = SA._blank(pose); a = np.ascontiguousarray(a)
    if left: SA._left(a, left, pose)
    if hand: SA._heart(a)
    u = cv2.resize(a, None, fx=z, fy=z, interpolation=cv2.INTER_CUBIC).astype(np.float32); u = np.clip(u * 1.7 - cv2.GaussianBlur(u, (0, 0), 1.1 * z) * .7, 0, 255); u[..., :3] = np.minimum(u[..., :3], u[..., 3:]); u = np.ascontiguousarray(u.astype(np.uint8)); s = cairo.ImageSurface.create_for_data(u, cairo.FORMAT_ARGB32, u.shape[1], u.shape[0]); c = cairo.Context(s); c.scale(z, z); f = dict(SA.FACES[face]); f.update(dict(mouth=mouth) if mouth else {})
    if stain is not None: SA._stain(c, stain)
    SA._face(c, f)
    if tear is not None: SA._tear(c, tear)
    s.flush(); x0, y0 = at[0] - 690 * z, at[1] - 745 * z; A = np.float32([[1, 0, x0], [0, 1, y0]]) if not turn else np.float32([[-1, 0, at[0] + 690 * z], [0, 1, y0]]); return cv2.warpAffine(u, A, (W, H), flags=cv2.INTER_LINEAR)
def him(z, at, pose="hold", wet=False, look=(.9, .1), full=False):
    """his rig, in the clip's frame (720 wide) times z; at: the middle of his face"""
    def draw():
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s); c.translate(at[0] - 416 * z, at[1] - 400 * z); c.scale(z, z); c.save(); c.scale(1 / 1.5, 1 / 1.5); c.translate(624, 1650); c.scale(-5.9, 5.9); DP.cup_dad(0, 0, .60, pose, look=look, full=full)(M.P.kit.Ctx(c, 0)); c.restore(); [c.line_to(*p) for p in ((474, 585), (503.5, 585), (512, 622), (474, 622))]; c.set_source_rgb(0.3098, 0.0392, 0.0980); c.fill(); return s, c          # the rig leaves a black scrap by his sleeve: nobody sees it in the film, on a cover it is dirt
    s, c = draw()
    if wet:
        clean, _ = draw(); R_ = (84, 52, 66, 44, 70, 50, 58, 44, 72, 50, 78, 46, 70, 54, 84, 50); P = [(368 + r * math.cos(t), 382 + r * math.sin(t) * .9) for t, r in ((2 * math.pi * i / 16, r) for i, r in enumerate(R_))]; mid = lambda p, q: ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2); c.new_path(); c.move_to(*mid(P[-1], P[0])); c.set_line_cap(1); c.set_line_join(1)
        for i in range(16): (x0, y0), (x1, y1), (x2, y2) = c.get_current_point(), P[i], mid(P[i], P[(i + 1) % 16]); c.curve_to(x0 + (x1 - x0) * .8, y0 + (y1 - y0) * .8, x2 + (x1 - x2) * .8, y2 + (y1 - y2) * .8, x2, y2)
        c.set_source_rgb(*B); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4.5); c.stroke()
        for x, y, l, w in ((336, 430, 66, 11), (358, 436, 34, 9), (420, 425, 16, 8)): [(c.set_source_rgb(*col), c.set_line_width(w_), c.move_to(x, y - q), c.line_to(x, y + l), c.stroke()) for col, w_, q in ((INK, w + 7, 0), (B, w, 14))]
        for x, y, r in ((330, 296, 8), (470, 330, 9), (494, 410, 7), (405, 292, 7)): c.new_path(); c.arc(x, y, r, 0, 7); c.set_source_rgb(*B); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
        x, y, r = 336, 524, 12; c.move_to(x, y - 2.2 * r); c.curve_to(x + r * .3, y - r, x + r, y - r * .4, x + r, y + r * .2); c.curve_to(x + r, y + r * 1.5, x - r, y + r * 1.5, x - r, y + r * .2); c.curve_to(x - r, y - r * .4, x - r * .3, y - r, x, y - 2.2 * r); c.set_source_rgb(*B); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
        c.save()
        for x in (360, 440): c.save(); c.translate(x, 405); c.scale(34, 19); c.new_sub_path(); c.arc(0, 0, 1, 0, 7); c.restore()
        c.clip(); c.identity_matrix(); c.set_source_surface(clean); c.paint(); c.restore()
    s.flush(); return np.ndarray((H, W, 4), np.uint8, s.get_data()).copy()
def drops(rows):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s); k = M.P.kit.Ctx(c, 0)
    for x, y, r, an in rows: c.save(); c.translate(x, y); c.scale(6, 6); R.drop(k, 0, 0, r, an); c.restore()
    s.flush(); return np.ndarray((H, W, 4), np.uint8, s.get_data()).copy()
def lay(im, *L):
    for a in L: im = (im * (1 - a[..., 3:] / 255.) + a[..., :3]).clip(0, 255).astype(np.uint8)
    return im
def coffee(x, y, fall):
    """coffee in the bowl of the raised spoon and falling off it"""
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s); c.save(); c.translate(x, y); c.rotate(-1.05); c.scale(27, 17); c.arc(0, 0, 1, 0, 7); c.restore(); c.set_source_rgb(*B); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke(); s.flush(); a = np.ndarray((H, W, 4), np.uint8, s.get_data()).copy(); return [a, drops(fall)]
def cover_a(): return HC.title(lay(V.ground(), her(5, "fake", 1.34, (388, 850), mouth=("o", 22, 27), turn=True), him(1.56, (716, 1238), wet=True), *coffee(866, 690, ((880, 765, 3.6, 270),))), "OOPS!", size=268, y=452)
def cover_b(): return HC.title(lay(V.ground(), him(1.25, (800, 850), "sip", full=True), her(25, "plead_a", 1.62, (440, 1010), hand="heart", left="down", tear=.75, turn=True)), "TOO FAKE.", size=205, y=440)
def cover_c(): return HC.title(lay(V.ground(), her(5, "aim", 1.34, (388, 850), turn=True), him(1.56, (716, 1238), full=True), *coffee(866, 690, ((882, 770, 4.4, 270), (868, 850, 3.2, 270)))), "SO SORRY!", size=205, y=440)
if __name__ == "__main__":
    Q = []
    for n, f in (("A", cover_a), ("B", cover_b), ("C", cover_c)): im = f(); cv2.imwrite(OUT + "/cover_spoon_%s_v1.png" % n, im); Q.append(im)
    S_ = [HC.checks("spoon_" + n, q) for n, q in zip("ABC", Q)]; row = np.hstack([np.pad(cv2.resize(q, (540, 960), interpolation=cv2.INTER_AREA), ((10, 10), (10, 10), (0, 0)), constant_values=255) for q in Q]); f = np.hstack([np.pad(p, ((10, 10), (0, 1680 // 3 - 120), (0, 0)), constant_values=255) for p in S_]); cv2.imwrite(OUT + "/cover_spoon_ABC.png", np.vstack([row, f]))
