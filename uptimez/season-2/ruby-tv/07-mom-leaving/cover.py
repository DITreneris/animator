"""Ruby TV, Mom Is Leaving: covers. The film's own drawings (Tomas's clips and pictures, the ruby-mom cutouts, his counting hands) on the Ruby TV dressing (rays2, title from 03-dad/work/covers.py).
UPTIMEZ_CANON=<uptimez> python3 cover.py <armchair shake clip> <clip Ruby> [names]"""
import sys, os, math, ast, glob, subprocess, tempfile, cv2, cairo, numpy as np
D = os.path.dirname(os.path.abspath(__file__)) + "/"; W, H = 1080, 1920; sys.path.insert(0, D); import shake as SK
CS, CB = map(os.path.abspath, sys.argv[1:3]); WANT = sys.argv[3:]; TMP = tempfile.mkdtemp() + "/"
def lam(f):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); f(cairo.Context(s)); s.flush(); q = np.ndarray((H, W, 4), np.uint8, s.get_data(), 0, (s.get_stride(), 4, 1)).copy(); a = q[..., 3:].astype(np.float32); q[..., :3] = np.where(a > 0, q[..., :3] * 255. / np.maximum(a, 1), 0).clip(0, 255); return q
def over_(im, q): a = q[..., 3:] / 255.; return (im * (1 - a) + q[..., :3] * a).round().astype(np.uint8)
YR, XR = np.mgrid[0:H, 0:W]; _s = open(D + "../03-dad/work/covers.py").read(); exec("\n".join(ast.get_source_segment(_s, n) for n in ast.parse(_s).body if isinstance(n, ast.FunctionDef) and n.name in ("rays2", "title")))
def put(im, p, k, x, y, rot=0.):
    """p: BGRA, premultiplied"""
    M = np.float32([[k, 0, x], [0, k, y]]); q = cv2.warpAffine(p, M, (W, H), flags=cv2.INTER_CUBIC if k > 1 else cv2.INTER_AREA); return cv2.add((im * (1 - q[..., 3:] / 255.)).astype(np.uint8), q[..., :3])
def green(a, z=3):
    a = cv2.resize(a, None, fx=z, fy=z, interpolation=cv2.INTER_CUBIC).astype(np.float32); d = cv2.GaussianBlur(a[..., 1] - np.maximum(a[..., 0], a[..., 2]), (0, 0), 1.3); al = np.clip((118 - d) / 70, 0, 1); n, l, st, _ = cv2.connectedComponentsWithStats((al > .4).astype(np.uint8)); al = al * cv2.dilate(np.isin(l, [q for q in range(1, n) if st[q, 4] > 9000]).astype(np.uint8), np.ones((7, 7), np.uint8))
    a[..., 1] = np.where(d > 6, np.minimum(a[..., 1], np.maximum(a[..., 0], a[..., 2])), a[..., 1]); return np.dstack([a * al[..., None], al * 255]).clip(0, 255).astype(np.uint8)
def frames(p, n): subprocess.check_call(["ffmpeg", "-v", "error", "-i", p, TMP + n + "_%03d.png"]); return sorted(glob.glob(TMP + n + "_*.png"))
def cut(n, who): a = cv2.imread(D + "../../runway/reusable/ruby-mom/cutouts/%02d_%s.webp" % (n, who), -1); a[..., :3] = (a[..., :3] * (a[..., 3:] / 255.)).astype(np.uint8); return a
def A(k=1.06, x=540 - 930 * 1.06, y=690):
    q = green(SK.Shake(frames(CS, "f"), D + "clench.png").get(14, "shout"), 2); return title(put(rays2(560, 1000), q, k / 2, x, y), [("I'M NOT", 540, 414, 190), ("LEAVING!", 540, 600, 190)])
def B():
    im = put(rays2(420, 1000), green(cv2.imread(frames(CB, "b")[14]), 3), 1.6 / 3, -1042, 610); return title(put(im, cut(12, "mom"), 1.2, -610, 110), [("CALL YOUR", 540, 414, 176), ("MOTHER!", 540, 590, 190)])
def C():
    sys.argv = ["x", "/tmp/cov_"]; import importlib; P = os.environ["UPTIMEZ_CANON"] + "/the-blueprint/rough_work/pic_hands/father_gemini/money_count_v1/cells/count_04.png"; src = open(D + "film.py").read(); i = src.index("@functools.lru_cache(None)\ndef cell("); j = src.index("def counting(t):"); ns = dict(np=np, cv2=cv2, functools=__import__("functools"), COUNT=P.replace("_04.png", "_%02d.png")); exec(src[i:j], ns); a = ns["cell"](4, "up").copy(); a[..., :3] = (a[..., :3] * (a[..., 3:] / 255.)).astype(np.uint8); a = cv2.resize(a, None, fx=3, fy=3, interpolation=cv2.INTER_LANCZOS4); a[..., :3] = np.minimum(a[..., :3], a[..., 3:])
    im = put(rays2(540, 1050), cut(4, "mom"), 1.3, -1240, -250); im = put(im, a, 1.95 / 3, 225, 945); return title(im, [("MOM IS", 540, 400, 176), ("NOT LEAVING", 540, 570, 152)])
def sheet(R, path):
    f = lambda i, z: cv2.resize(i, z, interpolation=cv2.INTER_AREA); c = []
    for n, i in R:
        o = i.copy(); o[:240] = (200, 60, 200); o[H - 250:] = (60, 60, 200); o[760:1720, 940:] = (60, 160, 255); d = cv2.addWeighted(i, .6, o, .4, 0); s = np.full((1440, 560, 3), 245, np.uint8); cv2.putText(s, n, (12, 56), 0, 1.8, (30, 30, 30), 5, cv2.LINE_AA); s[80:1040, 10:550] = f(i, (540, 960)); s[1060:1273, 10:130] = f(i, (120, 213)); s[1060:1416, 150:350] = f(d, (200, 356)); s[1060:1300, 370:550] = f(i[240:1680], (180, 240)); c.append(s)
    cv2.imwrite(path, np.hstack(c))
if __name__ == "__main__":
    R = [(n, np.ascontiguousarray(globals()[n]()[..., :3])) for n in (WANT or ["A", "B", "C"])]
    for n, i in R: cv2.imwrite(D + "covers/cover_mom_leaving_%s.png" % n, i)
    sheet(R, D + "covers/cover_mom_leaving_checks.png")
