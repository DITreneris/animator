"""E08: the room, the two figures cut from Tomas's pictures (P1, and P4 with the remote), their eyes, the television's place."""
import sys, os, subprocess, cv2, cairo, numpy as np
import paths
import plate as K
W, H, FPS = 1080, 1920, 24
P = K.plate(); SRC = cv2.imread(paths.ART + "P1_abu_stambiai.jpg"); Z = .445; BASE = 1301
def split():
    q = K.green(SRC); a = q[..., 3]; a[a < 12] = 0; c, s = q.copy(), q.copy(); c[:, 1400:, 3] = 0; s[:, :1400, 3] = 0; return c, s
CL, SO = split()
def remote_pose():
    """Tomas's picture P4: the raised arm belongs to her drawing. The green button is the ground's green, so it is painted back"""
    g = cv2.imread(paths.ART + "P4_pultelis.jpg"); q = K.green(g); q[..., 3][q[..., 3] < 12] = 0; m = np.zeros(g.shape[:2], np.uint8); cv2.rectangle(m, (868, 484), (934, 736), 255, -1); q[m > 0, 3] = 255; f = g.astype(int); gr = (m > 0) & (f[..., 1] - np.maximum(f[..., 0], f[..., 2]) > 45); lit = q.copy(); q[gr, :3] = (70, 190, 50); lit[gr, :3] = (150, 255, 140)
    out = []
    for v in (q, lit): w = np.zeros_like(v); w[:, 621:] = v[:, :-621]; out.append(w)
    return out
SR, SL = remote_pose()
def eyes_client(q, u):
    """u 0: up at the television, 1: down at her; only the pupil moves, inside his own eye"""
    if u <= 0: return q
    o = q.copy(); roi = (slice(326, 392), slice(732, 806)); x = o[roi][..., :3]; y, xx = np.mgrid[326:392, 732:806]; m = np.zeros((66, 74), np.uint8); poly = np.array([[735, 369], [752, 350], [775, 334], [787, 331], [797, 345], [801, 360], [796, 374], [784, 385], [764, 387], [747, 382]]) - (732, 326)
    cv2.fillPoly(m, [poly], 255, cv2.LINE_AA); m = cv2.GaussianBlur(m, (0, 0), .7)[..., None] / 255.; w = np.full_like(x, 252); cx, cy = 787 + 1 * u - 732, 338 + 27 * u - 326; cv2.circle(w, (int(cx * 16), int(cy * 16)), 12 * 16, (14, 14, 30), -1, cv2.LINE_AA, 4); o[roi][..., :3][:] = np.uint8(x * (1 - m) + w * m); return o
EY = ((1859, 563), (2025, 563))
def eyes_sofia(q, dx=0, dy=0, lid=0.):
    if not (dx or dy or lid): return q
    o = q.copy()
    for cx, cy in EY:
        y0, y1, x0, x1 = cy - 48, cy + 52, cx - 58, cx + 56; r = o[y0:y1, x0:x1, :3]; g = r.min(2); w = cv2.morphologyEx((g > 175).astype(np.uint8), cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)); cs, _ = cv2.findContours(w, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); m = np.zeros(g.shape, np.uint8); cv2.drawContours(m, [cv2.convexHull(max(cs, key=cv2.contourArea))], -1, 255, -1); k = cv2.GaussianBlur(m, (0, 0), .8)[..., None] / 255.
        n = np.full_like(r, 247); c = (cx - x0 - 6 + dx, cy - y0 + 2 + dy); cv2.circle(n, tuple(int(v * 16) for v in c), 25 * 16, (24, 20, 30), -1, cv2.LINE_AA, 4); cv2.circle(n, (int((c[0] + 9) * 16), int((c[1] - 8) * 16)), 8 * 16, (250, 250, 250), -1, cv2.LINE_AA, 4)
        if lid:
            ys = np.where(m.any(1))[0]; e = int(ys[0] + (ys[-1] - ys[0]) * lid); n[:e] = (118, 160, 224); n[max(0, e - 3):e + 3] = (24, 20, 30)
        r[:] = np.uint8(r * (1 - k) + n * k)
    return o
def tv():
    g = K.plate(); m = (np.abs(g.astype(int) - np.median(g[400:600, 300:800].reshape(-1, 3), 0)).max(2) < 9).astype(np.uint8); m[:200] = 0; m[720:] = 0; n, l, st, _ = cv2.connectedComponentsWithStats(m); i = 1 + st[1:, 4].argmax(); return st[i][:4]
TX, TY, TW, TH = tv(); ROOM = cv2.imread(paths.WL + "wom_zoe/ruby_studio_plate.png")
def ease(t, a, b): u = np.clip((t - a) / (b - a), 0, 1); return u * u * (3 - 2 * u)
def spring(t, a, d=.28): return 0. if t < a else 1 - np.exp(-(t - a) / d * 3.2) * np.cos((t - a) / d * 4.2)
