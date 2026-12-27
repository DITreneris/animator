"""Our Ruby's own head on the pictures of the take (tug_01..32): the take's hair is another colour and shape (Tomas, 27 Dec: "ruby veidas kitoks").
python3 herhead.py -> art/head_turns.json (each picture's turn and shift against picture 1, by ECC on the top of her hair)"""
import os, json, cv2, numpy as np
H_ = os.path.dirname(os.path.abspath(__file__)); J = H_ + '/art/head_turns.json'
CH = np.float32([[1, 0, 0], [0, 1, 0]])
def hairs(f, least=60):
    z = f[..., :3].astype(int); A = f[..., 3] > 200; m = A & (z[..., 0] < 75) & (z[..., 1] < 125) & (z[..., 2] > 105) & (z[..., 2] - z[..., 1] > 72) & (z[..., 1] > z[..., 0] + 14); m[900:] = False; m[:, 560:] = False
    n, l, st, _ = cv2.connectedComponentsWithStats(m.astype(np.uint8)); ok = np.zeros(n, bool); ok[1:] = (st[1:, 4] > 500) | ((st[1:, 4] > least) & (st[1:, 1] + st[1:, 3] < 640) & (st[1:, 0] + st[1:, 2] < 520)); return ok[l]
def measure(F):
    g = lambda f: cv2.GaussianBlur(hairs(f, 500).astype(np.float32) * 255, (0, 0), 3)[240:720, 20:600]
    m = np.zeros((1920, 1080), np.uint8); cv2.ellipse(m, (310, 390), (150, 115), 0, 180, 360, 255, -1); m[380:400, 170:460] = 255; m = m[240:720, 20:600]; G = g(F[0]); out = []
    for f in F:
        best = None; q = g(f)
        for d in (0, -3, 3, -6, 6, -9, 9):
            r = np.radians(d); c, s = np.cos(r), np.sin(r); p = np.array([290., 440.]); M = np.float32([[c, -s, 0], [s, c, 0]]); M[:, 2] = p - M[:, :2] @ p
            try: e, M = cv2.findTransformECC(G, q, M, cv2.MOTION_EUCLIDEAN, (3, 200, 1e-6), m, 1)
            except cv2.error: continue
            if best is None or e > best[0]: best = (e, M)
            if e > .995: break
        e, M = best; o = np.float64([20, 240]); M = M.astype(float); M[:, 2] += o - M[:, :2] @ o; out.append([[round(float(v), 5) for v in r] for r in M]); print(len(out), round(e, 3), round(float(np.degrees(np.arctan2(M[1, 0], M[0, 0]))), 2))
    json.dump(out, open(J, 'w')); return out
def skin(im, x1):
    """the take's orange skin on her neck, arms and hands -> the skin of her face in the library."""
    z = im[:, :, :3].astype(int); m = (np.abs(z - (127, 179, 254)).max(-1) < 34) & (z[..., 2] - z[..., 0] > 84); n, l, st, _ = cv2.connectedComponentsWithStats(m.astype(np.uint8)); ok = np.zeros(n, bool); ok[1:] = (st[1:, 0] < x1) & ~((st[1:, 0] > 400) & (st[1:, 1] < 520)) & ~((st[1:, 0] > 400) & (st[1:, 1] > 880)); w = cv2.GaussianBlur((ok[l] & m).astype(np.float32), (3, 3), 0)[..., None]; im[..., :3] = (z * (1 - w) + np.minimum(z * (np.array([143, 184, 236]) / np.median(z[ok[l] & m], 0)), 255) * w).astype(np.uint8); return im
JAW = np.float32([(172, 505), (185, 545), (210, 580), (240, 607), (275, 627), (300, 636), (345, 634), (380, 617), (410, 599), (440, 570), (455, 540), (462, 510)])
def strip(f, T=None):
    """the picture without her old hair; the sleeve and the arm keep their outlines."""
    f = f.copy(); z = f[..., :3].astype(int); A = f[..., 3] > 200; hair = hairs(f); cloth = A & (z[..., 1] > 150) & ((z[..., 2] > 215) | (z.min(-1) > 150)); cloth[:655, :455] = False; blue = A & (z[..., 0] > 120) & (z[..., 2] < 90); ker = cv2.getStructuringElement
    Y, X = np.mgrid[:f.shape[0], :f.shape[1]]; ring = A & (z[..., 0] < 90) & (z[..., 1] > 140) & (z[..., 2] > 200) & (Y > 480) & (Y < 610) & (X > 385) & (X < 560); hair |= ring; keep_ = cv2.dilate((cloth | blue).astype(np.uint8), ker(2, (19, 19))) > 0
    e = cv2.dilate(hair.astype(np.uint8), ker(2, (29, 29))) > 0
    if T is None: e[:, 400:] = (cv2.dilate(hair.astype(np.uint8), ker(2, (17, 17))) > 0)[:, 400:]      # Cain stands behind her here
    e &= ~keep_ | hair; f[e] = 0
    if T is not None: T = np.array(T); m = np.zeros(f.shape[:2], np.uint8); cv2.polylines(m, [np.int32(JAW @ T[:, :2].T + T[:, 2])], False, 255, 20); f[m > 0] = 0      # her old jaw's line
    n, l, st, _ = cv2.connectedComponentsWithStats((f[..., 3] > 60).astype(np.uint8)); small = np.zeros(n, bool); small[1:] = st[1:, 4] < 1500; f[small[l]] = 0; return f
def blouse(f):
    """the blouse of the take is yellower than the one in the armchair."""
    z = f[640:1130, :500, :3]; m = (np.abs(z.astype(int) - (198, 233, 252)).max(-1) < 22).astype(np.float32); m = cv2.GaussianBlur(m, (3, 3), 0)[..., None]; z[:] = (z + m * (26, 7, -4)).clip(0, 255).astype(np.uint8); return f
if __name__ == '__main__': import tug; measure(tug.read())
