"""The Client with the remote: Tomas's P5 and his six faces (P5b). One body, one arm; only the head changes. His index finger presses like Sofia's (finger.py). client(face, t, presses) -> on T.CL's canvas"""
import paths, cv2, numpy as np, stage as T, ruby_air as A, finger as FG
P5 = cv2.imread(paths.ART + "P5_klientas.png"); SH = cv2.imread(paths.ART + "P5b_kliento_veidai.png"); H, W = P5.shape[:2]; NM = ("love", "admire", "curious", "surprise", "annoyed", "anger")
def key(x):
    f = x.astype(np.float32); d = cv2.GaussianBlur(f[..., 0] - np.maximum(f[..., 1], f[..., 2]), (0, 0), .8); a = 1 - np.clip((d - 62) / 70, 0, 1); lim = np.maximum(f[..., 1], f[..., 2]) + 48; f[..., 0] = np.where(a < 1, np.minimum(f[..., 0], np.maximum(f[..., 1], f[..., 2]) + 6), np.minimum(f[..., 0], lim)); return np.dstack([f, a * 255]).astype(np.uint8)
def cell(i): x, y = 56 + 841 * (i % 3), 56 if i < 3 else 758; return SH[y:y + 578, x:x + 782]
F = {None: P5}
for i, n in enumerate(NM):
    c = cell(i); M, k = A.reg(c, P5); w = cv2.warpAffine(c, np.float32(M), (W, H), flags=cv2.INTER_CUBIC); m = np.zeros((H, W), np.float32); m[40:1095, 600:1960] = 1
    if n != "anger": m[:, 1590:] = 0; m[720:] = 0; m = cv2.GaussianBlur(m, (0, 0), 3)          # the head and the chair behind it; the body and the arm stay P5's
    w[:40] = P5[:40]; m = m[..., None]; F[n] = np.uint8(P5 * (1 - m) + w * m)
M0, _n = A.reg(P5, T.SRC); print("P5 on the film's drawing:", _n, np.round(M0, 3).tolist()) if __name__ == "__main__" else None
F = {k: cv2.warpAffine(np.dstack([(q := key(v))[..., :3] * (q[..., 3:] / 255.), q[..., 3]]).astype(np.float32), np.eye(2, 3, dtype=np.float32), (W, H)) for k, v in F.items()}
# the finger, in a mirrored crop so that it points right like hers
X0, X1, Y0, Y1 = 1660, 1860, 400, 530; mx = lambda x: X1 - 1 - x
C0 = np.uint8(key(P5)[Y0:Y1, X0:X1][:, ::-1]); S = 4
def mask(p): m = np.zeros((C0.shape[0] * S, C0.shape[1] * S), np.uint8); cv2.fillPoly(m, [np.int32([[(mx(x) + .5) * S, (y - Y0 + .5) * S] for x, y in p])], 255); return cv2.resize(m, C0.shape[1::-1], interpolation=cv2.INTER_AREA)
FM = mask([(1806, 437), (1770, 436), (1752, 437.5), (1742, 443), (1737, 452), (1737.5, 462), (1742, 470), (1750, 477), (1762, 481), (1775, 483), (1792, 484), (1806, 488)]); gr = (C0[..., 1].astype(int) - np.maximum(C0[..., 0], C0[..., 2])) > 8; FM[cv2.dilate(gr.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0] = 0
FIN = C0.astype(np.float32).copy(); FIN[..., 3] = np.minimum(FIN[..., 3], FM); FIN[..., :3] *= FIN[..., 3:] / 255
_o = FM.copy(); _o[:, :mx(1786)] = 0; _o = cv2.GaussianBlur(cv2.dilate(_o, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))), (3, 3), 0).astype(np.float32); FIN = np.dstack([FIN[..., :3] + np.float32((14, 10, 34)) * (_o[..., None] / 255) * (1 - FIN[..., 3:] / 255), 255 - (255 - FIN[..., 3]) * (1 - _o / 255)])
BACK = C0.copy(); row = C0[434 - Y0].copy()
for x in range(1700, 1803):
    e = int(np.interp(x, [1700, 1712, 1745, 1770, 1790, 1803], [500, 512, 500, 491, 486, 484])); BACK[435 - Y0:e - Y0, mx(x)] = row[mx(x)]
FD = _FC = None; BT = (mx(1745), 482 - Y0, 21.5)
_s = np.arange(0, 100, .5); _g = np.stack(np.meshgrid(np.arange(C0.shape[1]), np.arange(C0.shape[0])), -1).astype(np.float32).reshape(-1, 2); JX, JY = mx(1799), 461 - Y0
def finger(deg, sq):
    th = np.radians(deg) * FG.SM(_s / 22); cx = np.r_[0, np.cumsum(np.cos(th[:-1]) * .5)] + JX; cy = np.r_[0, np.cumsum(np.sin(th[:-1]) * .5)] + JY; d = (_g[:, None, 0] - cx) ** 2 + (_g[:, None, 1] - cy) ** 2; i = d.argmin(1); n = (_g[:, 0] - cx[i]) * -np.sin(th[i]) + (_g[:, 1] - cy[i]) * np.cos(th[i]); al = (_g[:, 0] - cx[i]) * np.cos(th[i]) + (_g[:, 1] - cy[i]) * np.sin(th[i]); n = n * (1 + sq * FG.SM((_s[i] - 34) / 22)); sh = C0.shape[:2]
    return cv2.remap(FIN, (JX + _s[i] + al).reshape(sh).astype(np.float32), (JY + n).reshape(sh).astype(np.float32), cv2.INTER_LINEAR, borderValue=0)
def hand(t, P):
    d, dn = FG.angle(t, P); p = BACK.copy()
    for rad, col in ((BT[2] + 2.5, (14, 10, 24)), (BT[2] - 1.5 * dn, (140, 255, 130) if dn else (74, 196, 56))):
        k = np.zeros((p.shape[0] * S, p.shape[1] * S), np.uint8); cv2.circle(k, (int((BT[0] + .5) * S), int((BT[1] + .5) * S)), int(rad * S), 255, -1); k = cv2.resize(k, p.shape[1::-1], interpolation=cv2.INTER_AREA)
        for x in range(p.shape[1]): e = int(np.interp(mx(x), [1700, 1712, 1745, 1770, 1790, 1803], [500, 512, 500, 491, 486, 484])); k[max(0, e + 3 - Y0):, x] = 0          # the second finger lies over it
        k = k[..., None] / 255.; p[..., :3] = np.uint8(p[..., :3] * (1 - k) + np.float32(col) * k)
    f = finger(d, .14 * dn); k = f[..., 3:] / 255; b = p.astype(np.float32); return np.dstack([b[..., :3] * b[..., 3:] / 255 * (1 - k) + f[..., :3], 255 * (1 - (1 - b[..., 3:] / 255) * (1 - k))])[:, ::-1]
def client(face, t, P):
    q = F[face].copy()
    if face != "anger": q[Y0:Y1, X0:X1] = hand(t, P)
    w = cv2.warpAffine(q, np.float32(M0), (W, H), flags=cv2.INTER_LINEAR); a = w[..., 3:]; w[..., :3] = np.where(a > 0, w[..., :3] / np.maximum(a / 255, 1e-3), 0); return np.uint8(np.clip(w, 0, 255))
