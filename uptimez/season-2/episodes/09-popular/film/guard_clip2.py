"""E09 G0, Tomas's second clip (Gemini, 1280x720, 24 fps, 10 s). Takes out the baked bubble and the camera's push-in, gives the legs back: one still camera, the whole guard, 16:9 on green."""
import where as WH
import cv2, numpy as np, os, pickle
D = (WH.E + "g1/"); N = 240; C = (WH.E + "g1_reg.pkl")
L = lambda j: cv2.imread(f"{D}{j:03d}.png")
def matte(i):
    f = i.astype(np.float32); g = f[..., 1] - np.maximum(f[..., 0], f[..., 2]); a = 1 - np.clip((g - 12) / 62, 0, 1); n, l, s, _ = cv2.connectedComponentsWithStats(np.uint8(a > .35), connectivity=4); k = 1 + s[1:, 4].argmax() if n > 1 else 0
    best = max(range(1, n), key=lambda q: s[q, 4] * (f[l == q].mean() < 150)); m = cv2.dilate(np.uint8(l == best), np.ones((3, 3), np.uint8)); a = a * m; bg = np.median(i[:60, :60].reshape(-1, 3), 0); f = np.clip((f - (1 - a[..., None]) * bg) / np.maximum(a[..., None], .25), 0, 255); f[..., 1] = np.minimum(f[..., 1], np.maximum(f[..., 0], f[..., 2])); return f, np.clip((a - .15) / .85, 0, 1)          # the green is taken out of the edge, not only dimmed
def reg():
    """similarity of every frame to frame 1, measured on the lapels, shirt, tie, button and hem alone, then smoothed: what is left is the camera"""
    if os.path.exists(C): return pickle.load(open(C, "rb"))
    g = lambda i: cv2.GaussianBlur(np.clip(cv2.cvtColor(i, cv2.COLOR_BGR2GRAY).astype(np.float32) * 2, 0, 255), (0, 0), 1.2); b = g(L(1)); m = np.zeros(b.shape, np.uint8); m[318:520, 590:704] = 255; P = []; w = np.float32([[1, 0, 0], [0, 1, 0]])
    for j in range(1, N + 1):
        if 194 <= j <= 224: P.append(None); continue          # his hand is on the tie
        cc, w = cv2.findTransformECC(b, g(L(j)), w.copy(), cv2.MOTION_AFFINE, (3, 200, 1e-6), m, 3); k = float(np.sqrt(abs(np.linalg.det(w[:, :2])))); c = w @ np.float32([647, 480, 1]); P.append((k, c[0], c[1], cc))
    o = [j for j in range(N) if P[j]]; A = np.array([P[j] for j in o]); R = np.stack([np.interp(range(N), o, A[:, c]) for c in range(3)], 1); pickle.dump((R, A), open(C, "wb")); return R, A
S, W, H = 1.8, 1920, 1080; OX, OY = 960 - 647 * S, 1040 - 665 * S; HEM = 697; B = {}
def smooth(x, n=21): h = np.hanning(n)[1:-1]; return np.convolve(np.pad(x, (n - 3) // 2, mode="edge"), h / h.sum(), "valid")
def raw(j):
    R = reg()[0]; B.setdefault("R", np.stack([smooth(R[:, c]) for c in range(3)], 1)); f, a = matte(L(j)); k, cx, cy = B["R"][j - 1]; M = np.float32([[S / k, 0, OX + S * (647 - cx / k)], [0, S / k, OY + S * (480 - cy / k)]])
    p = np.clip(cv2.warpAffine(np.dstack([f * a[..., None], a * 255]), M, (W, H), flags=cv2.INTER_LANCZOS4), 0, 255); lim = int(OY + S * ((718 - cy) / k + 480)); p[max(0, lim - 1):] = 0; return p
def skin(p): return cv2.dilate(np.uint8((p[..., 2] - p[..., 0] > 45) & (p[..., 3] > 120)), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15))) > 0
def cuff(p, side):
    """centre of the white cuff of a hanging arm; side -1 is on the left of the picture"""
    x0, x1 = (700, 850) if side < 0 else (1040, 1240); r = p[590:730, x0:x1]; n, l, s, c = cv2.connectedComponentsWithStats(np.uint8((r[..., :3].min(2) > 165) & (r[..., 3] > 200)))
    if n < 2: return None
    k = 1 + s[1:, 4].argmax(); return (c[k][0] + x0, c[k][1] + 590) if s[k, 4] > 250 else None
def prep():
    b = raw(1); t = np.zeros((H, W)); t[HEM + 3:, 830:1090] = 1; t[790:, 760:1160] = 1; t[HEM - 25:790][:, 838:1078] = 1; t[HEM - 25:790][skin(b)[HEM - 25:790]] = 0; B["legs"] = b * t[..., None]; B["hand"] = {}
    for d in (-1, 1): c = cuff(b, d); q = b.copy(); q[:int(c[1]) + 9] = 0; q[:, :int(c[0]) - 62] = 0; q[:, int(c[0]) + 62:] = 0; q[~skin(q)] = 0; B["hand"][d] = (c, q)
    mid = []
    for j in range(1, N + 1):
        p = raw(j); r = p[HEM + 14:HEM + 26]; k = (r[..., 3] > 128) & ~skin(p)[HEM + 14:HEM + 26]; x = np.nonzero(k[:, 800:1120].any(0))[0] + 800; mid.append((x.min() + x.max()) / 2 if len(x) > 100 else np.nan)
    m = np.array(mid); g = ~np.isnan(m); m = np.interp(range(N), np.nonzero(g)[0], m[g]); B["lean"] = smooth(m - m[0], 15)
    return [cuff(raw(j), 1) for j in (1, 60, 120, 150, 200, 240)], [cuff(raw(j), -1) for j in (1, 140, 150, 190, 226, 240)], B["lean"][::20].round(1)
def still(j):
    """frame j: the whole guard under one still camera, premultiplied BGRA, 1920x1080. Legs are frame 1's, leaning with the jacket; a resting hand the camera had cut is frame 1's whole hand at the same cuff"""
    if "legs" not in B: prep()
    p = raw(j); z = p[HEM + 6:]; z[~skin(p)[HEM + 6:]] = 0; lean = B["lean"][j - 1]; yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); t = np.clip((1000 - yy) / (1000 - HEM), 0, 1); g = cv2.remap(np.float32(B["legs"]), np.float32(xx - lean * t), np.float32(yy), cv2.INTER_LINEAR)
    for d, on_ in ((1, j >= 118), (-1, 137 <= j <= 193 or j >= 224)):
        c = cuff(p, d) if on_ else None
        if c is None: continue
        c0, q = B["hand"][d]; y = int(c[1]) + 9; x = int(c[0]); p[y:, x - 75:x + 75] *= 1 - np.float32(skin(p)[y:, x - 75:x + 75])[..., None]; q = cv2.warpAffine(q, np.float32([[1, 0, c[0] - c0[0]], [0, 1, c[1] - c0[1]]]), (W, H)); p = q * (1 - p[..., 3:] / 255.) + p
    p = g * (1 - p[..., 3:] / 255.) + p; q = p[..., :3]; p[..., :3] = np.minimum(np.clip(q + .55 * (q - cv2.GaussianBlur(q, (0, 0), 2.2)), 0, 255), p[..., 3:]); return p
def on(bg, p): return np.uint8(np.clip(bg * (1 - p[..., 3:] / 255.) + p[..., :3], 0, 255))
if __name__ == "__main__":
    import subprocess; r = subprocess.Popen("ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1920x1080 -r 24 -i - -c:v libx264 -crf 12 -pix_fmt yuv420p -movflags +faststart Sargybinis_rodo_16x9.mp4".split(), stdin=subprocess.PIPE); G = np.full((1080, 1920, 3), (64, 177, 0), np.float32)
    for j in range(1, N + 1): r.stdin.write(on(G, still(j)).tobytes())
    r.stdin.close(); print(r.wait())
