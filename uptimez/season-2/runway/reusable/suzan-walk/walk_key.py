"""Suzan's reusable walk: the Runway take -> clear-ground frames.   python3 walk_key.py take.mp4 OUTDIR
key(frame): magenta out, spill off the edge. loop(F): the best whole number of steps, first frame meeting the last."""
import sys, os, cv2, numpy as np
MAG = np.array([214, 28, 226.])
def key(im):
    g = im.astype(np.float32); bg = np.median(np.vstack([g[:40, :40].reshape(-1, 3), g[:40, -40:].reshape(-1, 3)]), 0); lab = cv2.cvtColor(im, cv2.COLOR_BGR2LAB).astype(np.float32); lb = cv2.cvtColor(np.uint8([[bg]]), cv2.COLOR_BGR2LAB)[0, 0].astype(np.float32)
    d = np.sqrt((((lab - lb) * (.6, 1, 1)) ** 2).sum(2)); a = np.clip((d - 26) / 44, 0, 1); n, l, s, _ = cv2.connectedComponentsWithStats((a > .5).astype(np.uint8)); keep = l == 1 + s[1:, 4].argmax(); a *= cv2.dilate(keep.astype(np.uint8), np.ones((5, 5), np.uint8))
    c = (g - bg * (1 - a[..., None])) / np.maximum(a[..., None], .25); rim = cv2.dilate((a < .98).astype(np.uint8), np.ones((5, 5), np.uint8)) > 0; b_, g_, r_ = c[..., 0], c[..., 1], c[..., 2]; sp = np.clip(np.minimum(b_, r_) - g_ - 14, 0, None) * rim; c[..., 0] -= sp; c[..., 2] -= sp
    return np.dstack([np.clip(c, 0, 255), a * 255]).astype(np.uint8)
def read(p):
    c = cv2.VideoCapture(p); F = []
    while True:
        o, f = c.read()
        if not o: return F, c.get(cv2.CAP_PROP_FPS)
        F.append(f)
def loop(F, fps, lo=.8):
    S = [cv2.resize(f, None, fx=.25, fy=.25, interpolation=cv2.INTER_AREA).astype(np.float32) for f in F]; best = []
    for i in range(0, len(S)):
        for j in range(i + int(lo * fps), len(S)):
            best.append((np.abs(S[i] - S[j]).mean(), i, j))
    return sorted(best)[:12]
if __name__ == '__main__':
    F, fps = read(sys.argv[1]); os.makedirs(sys.argv[2], exist_ok=True); print(len(F), fps, F[0].shape); print([(round(float(a), 2), i, j) for a, i, j in loop(F, fps)])
    for i, f in enumerate(F): cv2.imwrite('%s/%03d.png' % (sys.argv[2], i), key(f), [cv2.IMWRITE_PNG_COMPRESSION, 1])
