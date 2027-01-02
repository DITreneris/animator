"""E09 "Popular": covers A, B, C. The film's own drawings on the season's rays and title (ruby-tv/03-dad/work/covers.py). python3 cover_e09.py"""
import where as WH
import sys, ast, math; sys.path.insert(0, WH.E); sys.argv = ["x"]
import angles as AN, donclip as DC, stills6 as T, film as F, don_sheet as D, key as Q, motion as M, burn, g1_sheet as G1, move7 as M7, cv2, cairo, numpy as np
W, H = 1080, 1920; OUT = WH.E + "../covers/"; YR, XR = np.mgrid[0:H, 0:W]; _s = open((WH.REPO + "uptimez/season-2/ruby-tv/03-dad/work/covers.py")).read()
def lam(f):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); f(cairo.Context(s)); s.flush(); q = np.ndarray((H, W, 4), np.uint8, s.get_data(), 0, (s.get_stride(), 4, 1)).copy(); a = q[..., 3:].astype(np.float32); q[..., :3] = np.where(a > 0, q[..., :3] * 255. / np.maximum(a, 1), 0).clip(0, 255); return q
def over_(im, q): a = q[..., 3:] / 255.; return (im * (1 - a) + q[..., :3] * a).round().astype(np.uint8)
exec("\n".join(ast.get_source_segment(_s, n) for n in ast.parse(_s).body if isinstance(n, ast.FunctionDef) and n.name in ("rays2", "title")))
def rays(x, y, dark, light): r = rays2(x, y)[..., :3].astype(np.float32); g = r.mean(2); a, b = np.percentile(g, (5, 95)); u = np.clip((g - a) / (b - a), 0, 1)[..., None]; return np.uint8(np.float32(dark) * (1 - u) + np.float32(light) * u)
TEAL, LTEAL = (112, 78, 20), (140, 102, 34); VIO, LVIO = (112, 42, 78), (140, 58, 100); RED, LRED = (52, 44, 168), (66, 62, 196)
def fig(im, q, cx, y, k, rot=0., ax=None):
    """a drawing by the middle of its head and its top"""
    y0, y1, x0, x1 = T.box(q); hx = np.nonzero((q[y0:y0 + int((y1 - y0) * .25), :, 3] > 60).any(0))[0] if ax is None else [ax]; m = cv2.getRotationMatrix2D(((min(hx) + max(hx)) / 2., float(y0)), rot, k); m[:, 2] += (cx - (min(hx) + max(hx)) / 2., y - y0); a = q[..., 3:].astype(np.float32) / 255; c = cv2.warpAffine(np.dstack([q[..., :3] * a, a]), np.float32(m), (W, H), flags=cv2.INTER_AREA if k < .8 else cv2.INTER_CUBIC); al = np.clip(c[..., 3:], 0, 1); return np.uint8(np.clip(im * (1 - al) + c[..., :3], 0, 255))
def A():
    """a guard's finger on one of two identical Dons; the other one is cardboard"""
    im = rays(540, 1150, TEAL, LTEAL); g = M.guard(70); im = fig(im, Q.border(Q.clean(Q.smiling())), 205, 745, 1.16, 2); im = fig(im, DC.phone_mike(), 520, 772, 1.16, -2); im = fig(im, g, 930, 850, 1.20); return title(im, [("WHICH", 540, 400, 184), ("ONE?", 540, 584, 184)])
def smooth(q, k):
    """a drawing out of a small clip, enlarged k times: no steps on its edges, no green left in them"""
    x0, x1, y0, y1 = (lambda b: (b[2] - 8, b[3] + 8, b[0] - 8, b[1] + 8))(T.box(q)); x0, y0 = max(x0, 0), max(y0, 0); q = q[y0:y1, x0:x1].copy(); a = np.float32(q[..., 3]) / 255; c = q[..., :3].astype(np.float32); c[..., 1] = np.minimum(c[..., 1], np.maximum(c[..., 0], c[..., 2])); n = cv2.erode(np.uint8(a > .9), np.ones((3, 3), np.uint8)); _, lab = cv2.distanceTransformWithLabels(1 - n, cv2.DIST_L2, 5, labelType=cv2.DIST_LABEL_PIXEL); idx = np.zeros((lab.max() + 1, 3), np.float32); idx[lab[n > 0]] = c[n > 0]; c = np.where(n[..., None] > 0, c, idx[lab])
    c = cv2.resize(cv2.medianBlur(np.uint8(c), 3), None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC); c = cv2.medianBlur(c, 7); b = cv2.GaussianBlur(c, (0, 0), 2.2).astype(np.float32); c = np.clip(c.astype(np.float32) * 1.0 + .5 * (c - b), 0, 255); a = cv2.GaussianBlur(cv2.resize(a, (c.shape[1], c.shape[0]), interpolation=cv2.INTER_CUBIC), (0, 0), 2.4); a = np.clip((a - .5) * 2.6 + .5, 0, 1); return np.uint8(np.dstack([c, a * 255]))
def B():
    """a huge bodyguard has jumped into the other one's arms: the burning cardboard still grins"""
    im = rays(300, 1300, VIO, LVIO); g = G1.carry().copy(); z = np.zeros(g.shape[:2], np.uint8); cv2.fillPoly(z, [np.int32([(0, 640), (150, 640), (205, 700), (215, 860), (0, 860)])], 1); g[..., 3][z > 0] = 0; im = fig(im, g, 634, 745, 1.01)          # his shoes, hidden behind the fire, stuck out as a black spot
    q = burn.key(130); q = q[:, :int(hx130()) + 220].copy(); q[:, :int(hx130()) - 220] = 0; k = 1.72; f = smooth(q, k); y0, y1, x0, x1 = T.box(f); m = f[int(230 * k):int(300 * k)]; h = np.nonzero((f[int(f.shape[0] * .9):, :, 3] > 60).any(0))[0]; return title(over_(im, paste(f, 322 - AXB(f), 1030)), [("STILL", 540, 400, 184), ("SMILING.", 540, 584, 184)])
def AXB(f): r = np.nonzero(f[int(f.shape[0] * .6), :, 3] > 60)[0]; return (r.min() + r.max()) / 2
def paste(f, x, y): z = np.zeros((H, W, 4), np.uint8); a = f.astype(np.float32); al = a[..., 3:] / 255; c = cv2.warpAffine(np.dstack([a[..., :3] * al, al]), np.float32([[1, 0, x], [0, 1, y]]), (W, H)); return np.uint8(np.clip(np.dstack([c[..., :3] / np.maximum(c[..., 3:], 1e-3), c[..., 3:] * 255]), 0, 255))
def hx130(): q = burn.key(130); g = np.nonzero((q[280:330, :, 3] > 60).any(0))[0]; return (g.min() + g.max()) / 2
def curled():
    """his own curl with the same light edge: on Father's black shirt it was lost"""
    q = F.cut4().copy(); y0, y1, x0, x1 = T.box(q); z = np.zeros(q.shape[:2], bool); n = y0
    while np.count_nonzero(q[n, :, 3] > 60) < 90: n += 1
    z = slice(0, n - 2); q = cv2.copyMakeBorder(q, 12, 0, 0, 0, cv2.BORDER_CONSTANT); z = slice(0, n + 10); p = q[z].astype(np.float32); al = p[..., 3:] / 255; d = cv2.GaussianBlur(cv2.dilate(q[z][..., 3], cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (11, 11))), (0, 0), .7)[..., None] / 255.; o = al + d * (1 - al); q[z] = np.uint8(np.clip(np.dstack([(p[..., :3] * al + np.float32((214, 236, 246)) * d * (1 - al)) / np.maximum(o, 1e-3), o * 255]), 0, 255)); return q
def C():
    """Don holds up the last curl and asks; behind him two guards still smoke and Father looks at the ceiling"""
    im = rays(540, 1000, RED, LRED); im = fig(im, T.smoked_turn(21, -1), 205, 800, 1.05, 2); im = fig(im, T.smoked_turn(66, 1), 875, 800, 1.05, -2); im = T.over(im, T.surf(lambda x: (M7.smoke(x, 175, 812, 1.1, 120), M7.smoke(x, 885, 812, 2.0, 120)))); im = fig(im, T.dadq("up"), 540, 775, .66); return title(fig(im, curled(), 585, 1165, 1.42), [("WHO DID", 540, 400, 184), ("THIS?", 540, 584, 184)])
def sheet(R, path):
    f = lambda i, z: cv2.resize(i, z, interpolation=cv2.INTER_AREA); c = []
    for n, i in R: o = i.copy(); o[:240] = (200, 60, 200); o[H - 250:] = (60, 60, 200); o[760:1720, 940:] = (60, 160, 255); d = cv2.addWeighted(i, .6, o, .4, 0); s = np.full((1440, 560, 3), 245, np.uint8); cv2.putText(s, n, (12, 56), 0, 1.8, (30, 30, 30), 5, cv2.LINE_AA); s[80:1040, 10:550] = f(i, (540, 960)); s[1060:1273, 10:130] = f(i, (120, 213)); s[1060:1416, 150:350] = f(d, (200, 356)); s[1060:1300, 370:550] = f(i[240:1680], (180, 240)); c.append(s)
    cv2.imwrite(path, np.hstack(c), [1, 93])
if __name__ == "__main__":
    R = [(n, np.ascontiguousarray(globals()[n]()[..., :3])) for n in "B"]          # Tomas, 2 Jan 12:27: B
    for n, i in R: cv2.imwrite(OUT + "cover_e09%s.png" % "", i)
    sheet(R, OUT + "cover_e09_checks.jpg")
