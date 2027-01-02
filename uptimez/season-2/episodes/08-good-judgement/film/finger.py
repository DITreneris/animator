"""Sofia's index finger works the remote (Tomas, 18:30): lift, quick press, contact, spring back. Pixels of P4's own finger, bent at its own joint; the button sinks under it.
press(q, t, presses) -> her drawing with the finger and the button at time t"""
import cv2, numpy as np, stage as T
DX = 621; X0, Y0, X1, Y1 = 790 + DX, 560, 960 + DX, 680; J = (836., 623.); BTN = (901, 639, 19)
C0 = T.SR[Y0:Y1, X0:X1].copy(); px = lambda x, y: (x + DX - X0, y - Y0); S = 4
poly = np.float32([(832, 614), (842, 612), (852, 609.3), (880, 609), (896, 609.5), (904, 612.5), (908, 618), (907, 624), (902, 629), (893, 634), (880, 638.5), (866, 640), (854, 642), (848, 641), (832, 641)])
def _mask(p): m = np.zeros((C0.shape[0] * S, C0.shape[1] * S), np.uint8); cv2.fillPoly(m, [np.int32([[(x + DX - X0 + .5) * S, (y - Y0 + .5) * S] for x, y in p])], 255); return cv2.resize(m, C0.shape[1::-1], interpolation=cv2.INTER_AREA)
FM = _mask(poly); _gr = (C0[..., 1].astype(int) - np.maximum(C0[..., 0], C0[..., 2])) > 8; FM[cv2.dilate(_gr.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0] = 0;
FIN = C0.astype(np.float32).copy(); FIN[..., 3] = np.minimum(FIN[..., 3], FM); FIN[..., :3] *= FIN[..., 3:] / 255
_o = FM.copy(); _o[:, :px(850, 0)[0]] = 0; _o = cv2.GaussianBlur(cv2.dilate(_o, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7))), (3, 3), 0).astype(np.float32); FIN = np.dstack([FIN[..., :3] + np.float32((24, 20, 30)) * (_o[..., None] / 255) * (1 - FIN[..., 3:] / 255), 255 - (255 - FIN[..., 3]) * (1 - _o / 255)])          # its own dark line all round the tip
# the remote without the finger: its own row above the finger carried down, then the whole button
BACK = C0.copy(); a, b = px(840, 604); c, d = px(926, 662); row = C0[px(0, 601)[1]].copy()
for y in range(b, px(0, 646)[1]): u = a if y < px(0, 632)[1] else px(858, 0)[0]; BACK[y, u:px(914, 0)[0]] = row[u:px(914, 0)[0]]
for y in range(px(0, 646)[1], d):                                              # the rest of the old button only
    g = C0[y, :, 1].astype(int) - np.maximum(C0[y, :, 0], C0[y, :, 2]) > 30; g[:px(870, 0)[0]] = False; BACK[y, g] = row[px(880, 0)[0]]
for y in range(b, px(0, 646)[1]):
    g = C0[y, :, 1].astype(int) - np.maximum(C0[y, :, 0], C0[y, :, 2]) > 30; g[:px(870, 0)[0]] = False; BACK[y, g] = row[px(880, 0)[0]]
def button(p, down, lit):
    m = np.zeros((p.shape[0] * S, p.shape[1] * S, 3), np.uint8); x, y = px(BTN[0] + .5, BTN[1] + .5); r = BTN[2]; out = p.copy()
    for rad, col, oy in ((r + 3.5, (24, 20, 24), 0), (r - 1.5 * down, (140, 255, 130) if lit else (70, 190, 50), 0), (r - 1.5 * down, None, 0)):
        if col is None: continue
        k = np.zeros(m.shape[:2], np.uint8); cv2.circle(k, (int(x * S), int((y + oy) * S)), int(rad * S), 255, -1); k = cv2.resize(k, p.shape[1::-1], interpolation=cv2.INTER_AREA)[..., None] / 255.; out[..., :3] = np.uint8(out[..., :3] * (1 - k) + np.float32(col) * k)
    return out
SM = lambda u: np.clip(u, 0, 1) ** 2 * (3 - 2 * np.clip(u, 0, 1))
_s = np.arange(0, 92, .5); _g = np.stack(np.meshgrid(np.arange(C0.shape[1]), np.arange(C0.shape[0])), -1).astype(np.float32)
def finger(deg, squash=0.):
    """the finger bent by deg (minus: up); its bend grows over the first 22 px after the joint, so the outline stays one line"""
    th = np.radians(deg) * SM(_s / 22); cx = np.r_[0, np.cumsum(np.cos(th[:-1]) * .5)] + px(*J)[0]; cy = np.r_[0, np.cumsum(np.sin(th[:-1]) * .5)] + px(*J)[1]; P = _g.reshape(-1, 2); d = (P[:, None, 0] - cx) ** 2 + (P[:, None, 1] - cy) ** 2; i = d.argmin(1)
    n = (P[:, 0] - cx[i]) * -np.sin(th[i]) + (P[:, 1] - cy[i]) * np.cos(th[i]); along = (P[:, 0] - cx[i]) * np.cos(th[i]) + (P[:, 1] - cy[i]) * np.sin(th[i]); n = n * (1 + squash * SM((_s[i] - 40) / 25)); mx = px(*J)[0] + _s[i] + along; my = px(*J)[1] + n; sh = C0.shape[:2]
    return cv2.remap(FIN, mx.reshape(sh).astype(np.float32), my.reshape(sh).astype(np.float32), cv2.INTER_LINEAR, borderValue=0)
REST, LIFT, DOWN = -10., -36., 12.
def angle(t, P):
    """hover; a lift before the press; the way down speeds up and stops dead on the button; it gives, holds, then springs back"""
    for p in P:
        u = t - p
        if -.36 <= u < -.10: return REST + (LIFT - REST) * SM((u + .36) / .22), 0.
        if -.10 <= u < 0: return LIFT + (DOWN - LIFT) * ((u + .10) / .10) ** 2, 0.
        if 0 <= u < .17: return DOWN + 3 * np.sin(np.pi * u / .17), 1.
        if .17 <= u < .75: v = u - .17; return REST + (DOWN - REST) * np.exp(-v * 9) * np.cos(v * 17), 0.
    return REST, 0.
def press(q, t, P):
    d, dn = angle(t, P); p = button(BACK, dn, dn > 0).astype(np.float32); f = finger(d, .14 * dn); k = f[..., 3:] / 255; c = np.dstack([p[..., :3] * p[..., 3:] / 255 * (1 - k) + f[..., :3], 255 * (1 - (1 - p[..., 3:] / 255) * (1 - k))]); a = c[..., 3:] / 255; c[..., :3] = np.where(a > 0, c[..., :3] / np.maximum(a, 1e-3), 0); o = q.copy(); o[Y0:Y1, X0:X1] = np.uint8(np.clip(c, 0, 255)); return o
