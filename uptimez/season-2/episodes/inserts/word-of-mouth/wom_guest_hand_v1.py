"""Don's raised open hand in "Be My Guest" (Tomas, 25 Dec 07:56: A): the cells "worry" and "high" have three fingers and a thumb. His palm from the Gemini library (D basic, row 3, second: four fingers and the thumb) goes behind the same cuff, turned along the same arm. fix(G) before any picture is drawn."""
import os, math, cv2, numpy as np
LIB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "characters", "gemini_hand_examples", "don_D_basic.png"); INK = (20, 18, 31)
def palm(k=6):
    """the library's own lines, enlarged: ink and one flat skin."""
    q = cv2.imread(LIB)[700:772, 346:410]; q = cv2.GaussianBlur(cv2.resize(q, None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC), (0, 0), 1.6); L = q.astype(np.float32).mean(2); m = (L < 118).astype(np.uint8); m[432:434] = 1; f = np.zeros((L.shape[0] + 2, L.shape[1] + 2), np.uint8)
    for p in ((3, 3), (L.shape[1] - 4, 3), (3, 300), (L.shape[1] - 4, 330)):
        if m[p[1], p[0]] == 0: cv2.floodFill(m, f, p, 2)
    a = (m != 2).astype(np.uint8); a[432:] = 0; _, l, st, _ = cv2.connectedComponentsWithStats(a); a = cv2.GaussianBlur((l == 1 + np.argmax(st[1:, 4])).astype(np.float32), (0, 0), 1.); t = np.clip((L - 88) / 50., 0, 1)[..., None]; return np.dstack([np.float32((168, 200, 250)) * t + np.float32(INK) * (1 - t), a * 255]).astype(np.uint8)


def cell(b):
    y, x = np.mgrid[0:b.shape[0], 0:b.shape[1]]; s = (x - 160) * -33. + (y - 463) * -48.; s = s / math.hypot(33, 48); b = b.copy(); b[..., 3] = np.where((s > 3) & (x < 262) & (y < 500), 0, b[..., 3])
    a, k = math.radians(-20), .40; M = np.float32([[k * math.cos(a), -k * math.sin(a), 0], [k * math.sin(a), k * math.cos(a), 0]]); M[:, 2] = np.float32((190.2, 457.6)) - M[:, :2] @ np.float32((178, 424)); r = cv2.warpAffine(palm(), M, (b.shape[1], b.shape[0]), flags=cv2.INTER_AREA).astype(np.float32); A, B = b[..., 3:] / 255., r[..., 3:] / 255.; O = A + B * (1 - A); o = np.dstack([(b[..., :3] * A + r[..., :3] * B * (1 - A)) / np.maximum(O, 1e-3), O * 255]).clip(0, 255).astype(np.uint8)
    t = np.linspace(0, 1, 24)[:, None]; P = [np.float32(p) for p in ((161, 464.6), (173.3, 449.2), (190.2, 437.2), (207.8, 432.3))]; C = (1 - t) ** 3 * P[0] + 3 * t * (1 - t) ** 2 * P[1] + 3 * t * t * (1 - t) * P[2] + t ** 3 * P[3]; cv2.polylines(o, [np.int32(C * 16)], False, INK + (255,), 6, cv2.LINE_AA, 4); return o


def fix(G):
    w0, C = G._w, {}
    def w(n):
        if n not in ("don_worry", "don_high"): return w0(n)
        if n not in C: b, h, t = w0(n); C[n] = (cell(b), h, t)
        return C[n]
    G._w = w
