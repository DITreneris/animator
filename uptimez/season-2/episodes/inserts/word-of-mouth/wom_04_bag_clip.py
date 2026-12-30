"""The Official Photo: bald Cain hands the bag over (order 54d, Tomas's Gemini, 30 Dec: 1280x720, 24 fps, 240 frames in /tmp/v54d/f), keyed off its two pinks; the chair the clip invented is taken away.
key(n) -> 1280x720 BGRA; the man has the size of clip 54c. Good: 1-36 the idea, 40-60 the push (after that the arms and the bag grow), 98-125 innocent, 126-160 he slips out."""
import cv2, numpy as np
DESK = 620
def key(n, bag=True):
    f = cv2.imread("/tmp/v54d/f/%04d.png" % n).astype(np.float32); b, g, r = cv2.split(cv2.GaussianBlur(f, (0, 0), .7)); d = np.minimum(b, r) - g; tie = np.uint8((d > 25) & (r < 172) & (b < 175)); tie[:410] = 0; tie[DESK - 2:] = 0
    k, l, s, ct = cv2.connectedComponentsWithStats(tie); white = np.uint8((f.min(2) > 215)); keep = np.zeros_like(tie)
    T = [i for i in range(1, k) if s[i, 4] > 120 and (cv2.dilate(np.uint8(l == i), np.ones((13, 13), np.uint8)) & white).sum() > 60]
    if T: t0 = min(T, key=lambda i: s[i, 1]); keep = np.uint8(np.isin(l, [i for i in T if abs(ct[i][0] - ct[t0][0]) < 46]))      # the purple at his collar is the tie, the rest is the chair
    a = 1 - np.clip((d - 34) / 34., 0, 1); a = np.maximum(a, cv2.GaussianBlur(np.float32(cv2.morphologyEx(keep, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))), (0, 0), .6))
    m = cv2.morphologyEx(np.uint8(a > .5), cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7))); k, l, s, _ = cv2.connectedComponentsWithStats(m); col = lambda q: (f[q].max(1) > 120).mean(); green = lambda q: ((f[q][:, 1] > f[q][:, 2] + 10) & (f[q][:, 1] > f[q][:, 0] + 4)).mean(); on = [i for i in range(1, k) if s[i, 4] > 900 and col(l == i) > .25 and (bag or green(l == i) < .3)]
    a *= cv2.dilate(np.uint8(np.isin(l, on)), np.ones((5, 5), np.uint8)); f[..., 2] = np.where((d > 0) & (keep == 0), np.minimum(f[..., 2], f[..., 1] + np.maximum(f[..., 2] - f[..., 0], 0) + 14), f[..., 2]); f[..., 0] = np.where((d > 0) & (keep == 0), np.minimum(f[..., 0], f[..., 1] + np.maximum(f[..., 0] - f[..., 2], 0) + 14), f[..., 0]); return np.dstack([f, a * 255])
def put(img, c, ox, dy=0, s=1.3, desk=1445):
    c = c.copy(); c[..., :3] *= c[..., 3:] / 255.; w = cv2.warpAffine(c, np.float32([[s, 0, ox], [0, s, desk - DESK * s + dy]]), (1080, 1920), flags=cv2.INTER_CUBIC).clip(0, 255); return np.uint8((img * (1 - w[..., 3:] / 255.) + w[..., :3]).clip(0, 255))
