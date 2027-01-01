"""Ruby on air with the lipstick: screen(t) -> the television's picture. No generation: body and microphone = Tomas's pose, wide eyes and arm = the library take, mouths = his talking clips."""
import sys, json, paths
import ruby_air as A, ruby_talk as R, cv2, numpy as np
Q = 2; W, H = 720 * Q, 1280 * Q; BASE = cv2.resize(A._b, (720, 1280), interpolation=cv2.INTER_AREA); yy, xx = np.mgrid[0:H, 0:W].astype(np.float32) / Q
soft = lambda m, s=1.2: cv2.GaussianBlur(m.astype(np.float32), (0, 0), s)[..., None]
SKIN = np.median(A._b[2 * 400:2 * 430, 2 * 280:2 * 330].reshape(-1, 3), 0)
def lipmask(p, sk):
    e = ((xx - 382) / 118) ** 2 + ((yy - 503) / 52) ** 2 < 1; d = (np.abs(p.astype(int) - sk).max(2) > 26) & e & (yy > 452 - 0) ; m = cv2.morphologyEx(d.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8)); n, l, s, _ = cv2.connectedComponentsWithStats(m); m = np.uint8(l == 1 + s[1:, 4].argmax()); c, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); cv2.drawContours(m, c, -1, 1, -1); return cv2.dilate(m, np.ones((3, 3), np.uint8))
B0 = A._b.astype(np.float32); m0 = cv2.dilate(lipmask(A._b, SKIN), np.ones((9, 9), np.uint8)); BARE = B0 * (1 - soft(m0, 2)) + SKIN * soft(m0, 2); BARE = BARE.astype(np.float32)
def mouth(nm, n):
    f = R._take(nm)[n - 1]; M, i = A.reg(f, BASE, (60, 40, 620, 430)); w = cv2.warpAffine(f, A.up(M), (W, H), flags=cv2.INTER_CUBIC); sk = np.median(w[2 * 400:2 * 430, 2 * 280:2 * 330].reshape(-1, 3), 0); m = lipmask(w, sk); return np.clip(w * (SKIN / sk), 0, 255).astype(np.float32), soft(m, 1.)
PICK = dict(A=("scandal", 142), O=("scandal", 97), U=("witness", 190), E=("scandal", 157), C=("scandal", 28), L=("scandal", 160), F=("scandal", 28), a=("scandal", 132), e=("scandal", 148), M=("scandal", 104))
MO = {k: mouth(*v) for k, v in PICK.items()}
# the wide eyes: picture 90 of the take, its brows too; the edge lies on bare skin
_e = np.zeros((H, W), np.uint8); cv2.rectangle(_e, (214 * Q, 232 * Q), (550 * Q, 392 * Q), 1, -1); cv2.ellipse(_e, (382 * Q, 392 * Q), (120 * Q, 14 * Q), 0, 0, 180, 1, -1); _n = (xx > 352) & (xx < 418) & (yy > 368); _e[_n] = 0
sk90 = np.median(A.T90[2 * 400:2 * 430, 2 * 285:2 * 330].reshape(-1, 3), 0); EYE = (np.clip(A.T90 * (SKIN / sk90), 0, 255).astype(np.float32), soft(_e, 5))
P = [(152, 47), (120, 85), (107, 130), (110, 215), (93, 220), (93, 345), (72, 357), (90, 368), (92, 408), (70, 470), (55, 500), (60, 535), (80, 555), (82, 590), (100, 625), (118, 660), (85, 710), (73, 770), (85, 840), (95, 850), (80, 960), (55, 1090), (40, 1260), (38, 1380), (60, 1490), (100, 1570), (150, 1620), (200, 1632), (260, 1615), (310, 1560), (340, 1470), (348, 1400), (330, 1280), (300, 1100), (275, 950), (265, 850), (270, 838), (330, 740), (380, 640), (389, 560), (382, 470), (352, 400), (310, 355), (270, 335), (232, 330), (232, 220), (213, 215), (210, 120), (185, 75), (165, 52)]
_m = np.zeros((H, W), np.uint8); cv2.fillPoly(_m, [np.int32([((550 + x / 3) * Q, (420 + y / 3) * Q) for x, y in P])], 1); ARM = np.dstack([A.T90, np.uint8(soft(_m, 1.)[..., 0] * 255)]); TIP = (600., 437.)
RED = (42, 8, 184)
def stroke(p, pts, ws, u):
    """a lipstick line drawn up to share u of its length, width ws"""
    n = int(len(pts) * np.clip(u, 0, 1)); m = np.zeros((H, W), np.uint8)
    for i in range(n): cv2.circle(m, (int(pts[i][0] * Q * 8), int(pts[i][1] * Q * 8)), int(ws[i] * Q * 4), 255, -1, cv2.LINE_AA, 3)
    a = m[..., None] / 255.; return p * (1 - a) + np.float32(RED) * a
def bez(c, n=160):
    t = np.linspace(0, 1, n)[:, None]; o = []
    for a, b, d, e in c: a, b, d, e = map(np.float32, (a, b, d, e)); o.append((1 - t) ** 3 * a + 3 * t * (1 - t) ** 2 * b + 3 * t * t * (1 - t) * d + t ** 3 * e)
    return np.vstack(o)
SM = bez([((400, 505), (470, 482), (545, 440), (598, 402))], 300); SW = np.linspace(24, 7, len(SM))
TA = bez([((528, 412), (548, 432), (520, 456), (488, 452)), ((488, 452), (450, 446), (410, 436), (384, 452)), ((384, 452), (356, 436), (314, 446), (278, 452)), ((278, 452), (244, 456), (218, 430), (240, 412))], 120)
_x = np.abs(TA[:, 0] - 384); TWD = np.interp(_x, [0, 14, 60, 110, 165], [12, 20, 26, 16, 8])
_sk = (np.abs(A._b.astype(int) - SKIN).max(2) < 30); _in = [bool(_sk[int(y * Q), int(x * Q)]) for x, y in SM]; _k = next((i for i in range(150, len(SM)) if not any(_in[i:i + 6])), len(SM)) - 6; SM, SW = SM[:_k], np.interp(np.arange(_k), [0, _k - 1], [24, 7])          # the smear ends where her cheek ends
def path(keys, t):
    """positions held between moves; the move is quick and eases out"""
    if t <= keys[0][0]: return np.float32(keys[0][1])
    for (a, p), (b, q) in zip(keys, keys[1:]):
        if t < b: u = (t - a) / (b - a); u = u * u * (3 - 2 * u); return np.float32(p) * (1 - u) + np.float32(q) * u
    return np.float32(keys[-1][1])
OPEN = [1.]          # how far the mouth opens now: the loudness of her voice in this frame
def opened(q, m, k):
    """the same mouth, opened k times as far; the upper lip stays"""
    if abs(k - 1) < .01: return q, m
    M = np.float32([[1, 0, 0], [0, k, 488 * Q * (1 - k)]]); s = (slice(430 * Q, 590 * Q), slice(240 * Q, 530 * Q)); M[1, 2] += 430 * Q * (k - 1); w = s[1].stop - s[1].start, s[0].stop - s[0].start; M2 = M.copy(); g = m[s][..., 0]; p = cv2.warpAffine(np.dstack([q[s] * g[..., None], g]), M2, w, flags=cv2.INTER_LINEAR); a = p[..., 3:]; o, n = q.copy(), np.zeros_like(m); o[s] = np.where(a > 1e-3, p[..., :3] / np.maximum(a, 1e-3), q[s]); n[s] = a; return o, n
def figure(code, wide, smear, tache, tip, lean=0., happy=False):
    p = BARE.copy()
    if wide: p = p * (1 - EYE[1]) + EYE[0] * EYE[1]
    c = {"A": "a", "E": "e"}.get(code, code) if happy else code; c = c if c in MO else "M"
    if smear > 0: p = stroke(p, SM, SW, smear)
    q, m = MO[c] if c == "M" else opened(*MO[c], OPEN[0]); p = p * (1 - m) + q * m
    if tache > 0: p = stroke(p, TA, TWD, tache)
    a = A.BODY[..., 3].astype(np.float32); f = np.dstack([np.where(A.BODY[..., :3] != A._b, A.BODY[..., :3], np.clip(p, 0, 255)), a])
    if tip is not None:
        d = (np.float32(tip) - TIP) * Q; r = cv2.warpAffine(ARM, np.float32([[1, 0, d[0]], [0, 1, d[1]]]), (W, H), flags=cv2.INTER_LINEAR).astype(np.float32); k = r[..., 3:] / 255; f = np.dstack([f[..., :3] * (1 - k) + r[..., :3] * k, np.maximum(f[..., 3], r[..., 3])])
    if lean: M = cv2.getRotationMatrix2D((380. * Q, 1000. * Q), lean, 1); f = cv2.warpAffine(f, M, (W, H), flags=cv2.INTER_LINEAR)
    return f
def view(f, room, TW, TH, cx=432, top=196, h=470):
    s = TH / h / Q; M = np.float32([[s, 0, TW / 2 - cx * Q * s], [0, s, -top * Q * s]]); a = f[..., 3:] / 255; g = cv2.warpAffine(np.dstack([f[..., :3] * a, a]), M, (TW, TH), flags=cv2.INTER_AREA); return np.uint8(np.clip(room * (1 - g[..., 3:]) + g[..., :3], 0, 255))
