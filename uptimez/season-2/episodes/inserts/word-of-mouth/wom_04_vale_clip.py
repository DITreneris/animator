"""Vale's painting clip (54b, Tomas's Gemini, 29 Dec 10:19), cut from magenta. In the strokes the brush's tip leaves the clip at the left:
the part outside the clip only is laid back from a frame of the same clip where the tip is whole, on the brush's own line. Nothing inside the clip is touched."""
import cv2, numpy as np, functools
F = "/tmp/v54/f/%04d.png"; PAD = 90; BG = None
@functools.lru_cache(None)
def cut(n):
    """BGRA, premultiplied off, PAD wider at the left."""
    i = cv2.imread(F % n).astype(np.float32); bg = np.median(i[60:200, 60:300].reshape(-1, 3), 0); k = cv2.GaussianBlur(np.minimum(i[..., 0], i[..., 2]) - i[..., 1], (0, 0), .6); kb = min(bg[0], bg[2]) - bg[1]
    a = 1 - np.clip((k - .16 * kb) / (.68 * kb), 0, 1); f = (i - (1 - a[..., None]) * bg) / np.maximum(a[..., None], .25); f = np.clip(f, 0, 255); sp = np.maximum(np.minimum(f[..., 0], f[..., 2]) - f[..., 1] - 6, 0); f[..., 0] -= sp; f[..., 2] -= sp; l = np.uint8(a > .35); m, lb, st, _ = cv2.connectedComponentsWithStats(l); keep = np.uint8(lb == 1 + st[1:, 4].argmax())
    if n in TIPOFF: keep = np.uint8(l)
    a *= cv2.dilate(keep, np.ones((5, 5), np.uint8)); return cv2.copyMakeBorder(np.dstack([f, a * 255]), 0, 0, PAD, 0, cv2.BORDER_CONSTANT, value=0)
TIPOFF = ()
def axis(n):
    """the red handle: its free end and its direction towards the tip."""
    f = cut(n); r = (f[..., 3] > 200) & (f[..., 2] > 110) & (f[..., 1] < 85) & (f[..., 0] < 90); m, lb, st, _ = cv2.connectedComponentsWithStats(cv2.dilate(np.uint8(r), np.ones((3, 3), np.uint8))); ys, xs = np.where(r & np.isin(lb, [j for j in range(1, m) if st[j, 4] > 60]) & (np.arange(f.shape[1])[None] < 380 + PAD))
    p = np.stack([xs, ys], 1).astype(np.float64); c = p.mean(0); u = np.linalg.svd(p - c, full_matrices=False)[2][0]; u = -u if u[0] > 0 else u; t = (p - c) @ u; return c + u * np.percentile(t, .5), u
from scipy.optimize import minimize
@functools.lru_cache(None)
def brush(ref):
    """the brush alone from a whole frame: tail of the handle, ferrule, tip (what the fingers cover is left out)."""
    g = cut(ref); e0, u0 = axis(ref); P = g.copy(); P[..., :3] *= P[..., 3:] / 255.; X, Y = np.meshgrid(np.arange(g.shape[1]), np.arange(g.shape[0])); d = (X - e0[0]) * u0[0] + (Y - e0[1]) * u0[1]; off = np.abs(-(X - e0[0]) * u0[1] + (Y - e0[1]) * u0[0]); return P, e0, u0, d, off
LAST = {}
def fit(n, ref, first=None):
    """where the brush lies in frame n: a turn and a shift, matched on its own visible tail and ferrule."""
    P, e0, u0, d, off = brush(ref); f = cut(n); fo = f.copy(); fo[..., :3] *= fo[..., 3:] / 255.; W = ((off < 13) & (((d > -6) & (d < 74)) | ((d > 122) & (d < 176)))).astype(np.float32); e, u = axis(n); a0 = np.arctan2(u[1], u[0]) - np.arctan2(u0[1], u0[0]); x0, y0, x1, y1 = PAD + 1, 480, 520, 1000
    fb = cv2.GaussianBlur(fo, (0, 0), 2.5)[y0:y1]; Pb = cv2.GaussianBlur(P, (0, 0), 2.5)
    def M(v): c, s = np.cos(v[2]), np.sin(v[2]); R = np.array([[c, -s], [s, c]]); return np.hstack([R, (np.array(v[:2]) - R @ e0)[:, None]])
    def cost(v):
        T = M(v); T[1, 2] -= y0; w = cv2.warpAffine(Pb, T, (f.shape[1], y1 - y0)); m = cv2.warpAffine(W, T, (f.shape[1], y1 - y0)); m[:, :x0] = 0; return float((np.abs(w - fb).sum(2) * m).sum() / max(m.sum(), 200.))
    best = None
    for da in np.radians((-14, -7, 0, 7, 14)):
        for st in ([e[0], e[1], a0 + da],) + (((*first[:2], first[2] + da),) if first is not None else ()):
            r = minimize(cost, st, method="Nelder-Mead", options=dict(initial_simplex=np.array([st, [st[0] + 9, st[1], st[2]], [st[0], st[1] + 9, st[2]], [st[0], st[1], st[2] + .09]]), maxiter=140, xatol=.05, fatol=.05)); best = r if best is None or r.fun < best.fun else best
    return best.x, best.fun, M(best.x)
def whole(n, ref, first=None):
    v, err, M = fit(n, ref, first); P, e0, u0, d, off = brush(ref); P = P.copy(); P[(off > 24) | (d < 140)] = 0; f = cut(n); fo = f.copy(); fo[..., :3] *= fo[..., 3:] / 255.
    w = cv2.warpAffine(P, M, (f.shape[1], f.shape[0]), flags=cv2.INTER_LINEAR); b = max(0., (150. - sharp(n)) / 60.); w = cv2.GaussianBlur(w, (0, 0), b) if b > .3 else w; seam = np.clip((PAD + 4 - np.arange(f.shape[1])) / 4., 0, 1)[None, :, None]; o = fo * (1 - seam) + w * seam; q = o[..., 3:] / 255.; o[..., :3] = np.where(q > .01, o[..., :3] / np.maximum(q, .01), 0); return o.clip(0, 255), err, v
def sharp(n): return 150.


if __name__ == "__main__":
    r = []
    v = None
    for n in range(12, 32): o, e, v = whole(n, 10, v); r.append((n, o)); print(n, "handle end", v[:2].round(1), "turn", round(np.degrees(v[2]), 1), "difference", round(e, 1))
    T = []
    for n, o in r: q = o[..., 3:] / 255.; i = np.uint8(o[..., :3] * q + np.float32([225, 215, 205]) * (1 - q)); i = i[540:1080, 0:520]; cv2.line(i, (PAD, 0), (PAD, 24), (0, 0, 255), 2); cv2.putText(i, str(n), (6, 24), 0, .8, (0, 0, 0), 2); T.append(i)
    cv2.imwrite("/tmp/f.png", np.vstack([np.hstack(T[k:k + 5]) for k in range(0, 20, 5)]))
