"""The Official Photo: Cain's clip (order 54c, Tomas's Gemini, 29 Dec: 720x1280, 24 fps, 240 frames in /tmp/v54c/f) keyed off its two greens and sat at our desk."""
import cv2, numpy as np
DESK, S = 998, 1.3
def cut(n):
    f = cv2.imread("/tmp/v54c/f/%04d.png" % n).astype(np.float32); y = cv2.cvtColor(np.uint8(f), cv2.COLOR_BGR2YCrCb).astype(np.float32); g = f[..., 1] - np.maximum(f[..., 0], f[..., 2]); g = cv2.GaussianBlur(g, (0, 0), .8)
    a = 1 - np.clip((g - 12) / 34, 0, 1); n_, l, s, _ = cv2.connectedComponentsWithStats(np.uint8(a > .5)); k = np.isin(l, [i for i in range(1, n_) if s[i, 4] > 900]); a *= cv2.dilate(np.uint8(k), np.ones((5, 5), np.uint8))
    f[..., 1] = np.minimum(f[..., 1], np.maximum(f[..., 0], f[..., 2]) + 4); return np.dstack([f, a * 255])
def put(img, c, ox, dy=0, s=S, desk=1445, box=None):
    """c from cut(), ox = where the clip's left edge stands, its desk line on ours."""
    c = c.copy(); 
    if box: q = np.zeros(c.shape[:2], bool); q[box[1]:box[3], box[0]:box[2]] = 1; c[~q] = 0
    c[..., :3] *= c[..., 3:] / 255.; w = cv2.warpAffine(c, np.float32([[s, 0, ox], [0, s, desk - DESK * s + dy]]), (1080, 1920), flags=cv2.INTER_CUBIC).clip(0, 255); return np.uint8((img * (1 - w[..., 3:] / 255.) + w[..., :3]).clip(0, 255))
def wig(n=100):
    """the wig as it sits on a head: his hair in frame n with its own outline, the face taken away."""
    c = cut(n); f = c[..., :3]; hi, lo = f.max(2), f.min(2); m = np.uint8((hi > 120) & (hi - lo < 62) & (f[..., 0] >= f[..., 2] - 4) & (c[..., 3] > 200)); m[620:] = 0
    k, l, s, _ = cv2.connectedComponentsWithStats(m); m = np.uint8(np.isin(l, [i for i in range(1, k) if s[i, 4] > 350 and s[i, 1] < 560 and not (270 < s[i, 0] + s[i, 2] / 2 < 435 and s[i, 1] > 520)])); m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)); m = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13)))
    skin = np.uint8((f[..., 2] - f[..., 0] > 50) & (hi > 110)); m[cv2.dilate(skin, np.ones((3, 3), np.uint8)) > 0] = 0; m = cv2.GaussianBlur(np.float32(m), (0, 0), .8); c[..., 3] *= m; return c
def worn():
    """wig() with its two locks ending in a rounded point, outlined all round with the same line (they were cut flat by the ear)."""
    c = cut(100); f = c[..., :3]; hi, lo = f.max(2), f.min(2); m = np.uint8((hi > 118) & (hi - lo < 66) & (f[..., 0] >= f[..., 2] - 6) & (c[..., 3] > 200)); k, l, s, _ = cv2.connectedComponentsWithStats(m); o = wig(100)
    F = np.uint8((np.isin(l, [i for i in range(1, k) if s[i, 4] > 300 and s[i, 1] < 566]))); F = cv2.morphologyEx(F, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)); Y0, Y1 = 566, 614; F[Y1:] = 0
    for x0, x1 in ((205, 270), (440, 500)):
        w = np.nonzero(F[Y0 - 4:Y0, x0:x1].any(0))[0]; a, b = x0 + w.min(), x0 + w.max(); q = np.zeros_like(F); mid = a + (b - a) * (.62 if x0 < 300 else .45); t = np.linspace(0, 1, 30); L = [(a + (mid - a) * u ** 1.7, Y0 + (Y1 - Y0) * u) for u in t] + [(b + (mid - b) * u ** 1.7, Y0 + (Y1 - Y0) * u) for u in t[::-1]]; cv2.fillPoly(q, [np.int32(np.float32(L) * 16)], 1, cv2.LINE_8, 4)
        F[Y0:, x0:x1] = q[Y0:, x0:x1]; g = f[Y0:Y1, x0:x1]; bad = np.uint8((F[Y0:Y1, x0:x1] > 0) & ((hi[Y0:Y1, x0:x1] < 118) | (hi[Y0:Y1, x0:x1] - lo[Y0:Y1, x0:x1] > 60))); f[Y0:Y1, x0:x1] = cv2.inpaint(np.uint8(g.clip(0, 255)), cv2.dilate(bad, np.ones((3, 3), np.uint8)), 5, cv2.INPAINT_TELEA)
    R = cv2.dilate(F, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (11, 11))); s2 = lambda i: cv2.GaussianBlur(np.float32(i), (0, 0), .9)[..., None]; y = Y0 - 6
    z = s2(F) * f + (1 - s2(F)) * np.float32((22, 12, 26)); o[y:, :, :3] = z[y:]; o[y:, :, 3] = s2(R)[y:, :, 0] * 255; o[y:, 275:438] = 0; o[y:, :200] = 0; o[y:, 505:, 3] = np.where(np.arange(1280)[y:, None] > 545, 0, o[y:, 505:, 3])
    q = o[551:, 430:510].copy(); q[..., :3] *= q[..., 3:] / 255.; q = cv2.resize(q, (102, q.shape[0]), interpolation=cv2.INTER_CUBIC).clip(0, 255); q[..., :3] /= np.maximum(q[..., 3:] / 255., .02); o[551:, 412:514] = q.clip(0, 255); return o      # the right lock a little wider: it hides Vale's own temple
