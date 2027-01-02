"""The gag as a clip, close-up, 24 fps, silent: Dad straightens Don's curl, it comes off, he sticks it back crooked. python3 pluck_move.py film|green out.mp4 | still t..."""
import where as WH
import sys; ARG = sys.argv[1:]; sys.argv = ["x"]; sys.path.insert(0, WH.E)
import pluck as P, don_curl as C, don_sheet as D, dad_hand as A, cv2, numpy as np, subprocess
from functools import lru_cache
HEAD = 640; FALL = True; K, FPS, L = P.K, 24, 5.5; R = np.float32(P.scr(*P.ROOT)); ez = lambda u: (lambda v: v * v * (3 - 2 * v))(float(np.clip(u, 0, 1))); mix = lambda a, b, u: np.float32(a) * (1 - u) + np.float32(b) * u
@lru_cache(None)
def lc():
    q, r = D.curl(); q = cv2.copyMakeBorder(q, 0, 12, 0, 0, cv2.BORDER_CONSTANT); a = q[88, :, 3] > 128; xs = np.nonzero(a)[0]; c = (int((xs.min() + xs.max()) / 2), 91); ink = tuple(int(v) for v in np.median(q[80:88, c[0] - 2:c[0] + 3, :3].reshape(-1, 3), 0)); n = q.copy(); cv2.circle(n, c, int((xs.max() - xs.min()) / 2), ink + (255,), -1, cv2.LINE_AA); q = n; al = q[..., 3] > 128; ey = np.nonzero(al.any(1))[0].min(); ex = np.nonzero(al[ey + 1])[0].mean(); return C.big(q, K * 1.2), np.float32(c) * K * 1.2, (np.float32((ex + 2, ey + 6)) - c) * K          # the top of its arc: there he takes it
@lru_cache(None)
def head(): return C.big(P.bald()[:HEAD], K * 1.2)
def longer(q, n=900):
    """his sleeve goes on past the drawing's edge, in its own direction"""
    a = q[..., 3] > 128; f = lambda x: np.nonzero(a[:, x])[0]; x0, x1 = 560, 594; sl = ((f(x1)[0] - f(x0)[0]) + (f(x1)[-1] - f(x0)[-1])) / 2. / (x1 - x0); up = int(max(-sl * n, 0)) + 10; h = q.shape[0]; o = np.zeros((h + up + int(max(sl * n, 0)) + 10, x1 + n, 4), np.uint8); o[up:up + h, :x1] = q[:, :x1]; col = o[:, x1 - 1:x1].copy(); r = np.nonzero(col[:, 0, 3] > 128)[0]; m = col[r[0] + 9:r[-1] - 8, 0]; m[:, :3] = np.median(m[m[:, 2] > 90][:, :3], 0)          # without the cuff's line
    for i in range(n): o[:, x1 + i:x1 + i + 1] = cv2.warpAffine(col, np.float32([[1, 0, 0], [0, 1, sl * (i + 1)]]), (1, o.shape[0])).reshape(-1, 1, 4)
    return o, up
@lru_cache(None)
def hnd(n):
    """one and the same right hand, seen from its back (drawings 2, 1, 5), laid on one another by the ring: open, near, pinch"""
    q = P.panel(n).copy(); q, yx = q, np.mgrid[0:q.shape[0], 0:q.shape[1]]; y, x = yx
    if n == 5:
        q[..., 3][(y > 477) | ((x < 214) & (y > 468)) | ((x >= 212) & (x < 230) & (y > 452) & (y > 452 + np.abs(x - 221) * 1.2)) | ((x > 256) & (x < 272) & (y > 362) & (y < 388) & (q[..., 2] < 110) & (x + y * .55 > 463))] = 0
        f = q[..., :3].astype(int); g = (x > 205) & (x < 262) & (y > 360) & (y < 478) & ((f.max(2) - f.min(2) < 42) & (f.max(2) < 130) | (f[..., 1] > f[..., 2] + 4)); q[..., :3][cv2.dilate(np.uint8(g), np.ones((3, 3), np.uint8)) > 0] = (10, 10, 48)          # his straight hair between the fingers becomes the dark gap
    q, u = longer(q); return q, {1: (282, 369 + u), 2: (226, 492 + u), 5: (221, 460 + u)}[n], 1.72
def T(q, p, to, s, deg=0, sy=1., sx=1.):
    a = np.radians(deg); r = np.float64([[np.cos(a), np.sin(a)], [-np.sin(a), np.cos(a)]]) @ np.diag([s * sx, s * sy]); return np.column_stack([r, np.float64(to) - r @ np.float64(p)])
def lay(o, q, M, G):
    M = (G @ np.vstack([M, [0, 0, 1]]))[:2]; a = q[..., 3:].astype(np.float32) / 255; s = abs(np.linalg.det(M[:, :2])) ** .5; w = cv2.warpAffine(np.dstack([q[..., :3] * a, a]), np.float32(M), o.shape[1::-1], flags=cv2.INTER_CUBIC if s > .9 else cv2.INTER_AREA); al = np.clip(w[..., 3:], 0, 1); return np.uint8(np.clip(o * (1 - al) + w[..., :3], 0, 255))
T0, T1, T2, T3, T4, T5, T6, T7, T8 = .35, .92, 1.75, 2.35, 3.35, 3.58, 3.75, 4.02, 4.70          # comes, holds, pulls, POP, down again, pressed on, lets go, gone; the curl stands up by itself
def frame(t, G, bg):
    e = lc()[2]; o = bg.copy(); base = R + (0, 4); up = 0.; hand = None; cu = (base, 0., 1., 1.); off = np.float32((760, -420)); UP = np.float32((60, -185))
    rot = lambda v, d: (lambda a: np.float32([np.cos(a) * v[0] + np.sin(a) * v[1], -np.sin(a) * v[0] + np.cos(a) * v[1]]))(np.radians(d))
    if t < T1: u = ez((t - T0) / (T1 - T0)); n = 2 if t < T1 - .20 else 1; hand = (n, base + e + off * (1 - u), 0) if t > T0 else None
    elif t < T2: s = 1 + .07 * ez((t - T1 - .12) / .35); cu = (base, 0, s, 1); hand = (5, base + e * (1, s), 0)          # the tender bit
    elif t < T3: v = ez((t - T2) / (T3 - T2)); s = 1.07 + .60 * v; up = -20 * v; b = base + (0, up); cu = (b, 0, s, 1 - .16 * v); hand = (5, b + e * (1 - .16 * v, s), 0)
    elif t < T4:
        v = t - T3; up = -20 * np.exp(-v * 13); k = 1 - np.exp(-v * 20); d = -16 * ez((v - .30) / .25); tip = base + e * (1, 1) + np.float32((0, e[1] * .67)) * (1 - k) + UP * k; cu = (tip - rot(e, d), d, 1, 1); hand = (5, tip, d * .6)          # off it comes; he tilts it to look
    elif t < T6: v = ez((t - T4) / (T5 - T4)); d = -16 * (1 - v); sq = 1 - .10 * ez((t - T5 + .04) / .06) * (1 - ez((t - T5 - .09) / .07)); tip = base + e + UP * (1 - v); cu = (tip - rot(e, d) + ((0, e[1] * 0) if v < 1 else (0, 0)), d, sq, 1); hand = (5, tip + (0, -e[1] * (1 - sq)), d * .6); up = 12 * ez((t - T5 + .04) / .06) * (1 - ez((t - T5 - .09) / .07))
    else:
        w = (t - T6) / (T7 - T6); hand = (1, base + e + off * max(w, 0) ** 2, 0) if w < 1 else None; a = t - T6 - .16          # it stands a moment, falls over, hangs, and springs back to where it was
        d = (-118 if FALL else 0) * np.clip(a / .20, 0, 1) ** 2 + (0 if not FALL else 1) * (12 * np.exp(-(a - .2) * 9) * np.sin((a - .2) * 16) if a > .2 else 0) if t < T8 else 0
        if t >= T8: v = t - T8; d = -118 * (1 - ez(v / .13)) + (11 * np.exp(-(v - .13) * 11) * np.sin((v - .13) * 24) if .13 < v < .62 else 0)
        cu = (base, d, 1, 1)
    c, cp, _ = lc(); H = T(None, (0, 0), (P.AX - P.CX * K, P.AY - P.CY * K + up), 1 / 1.2); q = lambda o: lay(o, c, T(None, cp, cu[0], 1 / 1.2, cu[1], cu[2], cu[3]), G); h = lambda o: lay(o, hnd(hand[0])[0], T(None, hnd(hand[0])[1], hand[1], hnd(hand[0])[2], hand[2]), G) if hand else o
    front = cu[1] < -40
    if not front: o = q(o)
    o = lay(o, head(), H, G)
    if T3 <= t < T3 + .21: f = (t - T3) / .21; ctr = R + (0, 2); [cv2.line(o, *[tuple(np.int32((G @ np.append(ctr + x * np.float32([np.cos(a), np.sin(a)]), 1))[:2] * 16).tolist()) for x in (40 + 40 * f, 66 + 62 * f)], (20, 14, 44), int(round(9 * G[0, 0])), cv2.LINE_AA, 4) for a in np.radians(np.linspace(-160, -20, 7))]
    return h(q(o) if front else o)
def cam(kind):
    if kind == "film": z = 1.13; G = np.float64([[z, 0, 462 - 450 * z], [0, z, 900 - 760 * z], [0, 0, 1]]); r = P.room(); return G, cv2.warpAffine(r, np.float32(G[:2]), (1080, 1920), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    z = .66; return np.float64([[z, 0, 860 - 520 * z], [0, z, 400 - 690 * z], [0, 0, 1]]), np.full((1080, 1920, 3), (0, 255, 0), np.uint8)
if __name__ == "__main__":
    if ARG[0] == "still": G, bg = cam(ARG[1]); k = (270, 480) if ARG[1] == "film" else (480, 270); f = [cv2.resize(frame(float(t), G, bg), k, interpolation=cv2.INTER_AREA) for t in ARG[2:]]; n = 7 if ARG[1] == "film" else 4; f += [f[0] * 0 + 255] * (-len(f) % n); cv2.imwrite("/tmp/m.jpg", np.vstack([np.hstack(f[i:i + n]) for i in range(0, len(f), n)]))
    else:
        G, bg = cam(ARG[0]); p = subprocess.Popen(f"ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s {bg.shape[1]}x{bg.shape[0]} -r 24 -i - -vf scale=out_color_matrix=bt709:out_range=tv -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:v libx264 -crf 14 -pix_fmt yuv420p -movflags +faststart {ARG[1]}".split(), stdin=subprocess.PIPE)
        for i in range(int(L * FPS)): p.stdin.write(frame(i / FPS, G, bg).tobytes())
        p.stdin.close(); print(p.wait())
