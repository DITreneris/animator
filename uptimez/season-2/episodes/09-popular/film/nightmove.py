"""The night bridge in motion (2 Jan 11:16: everybody falls asleep, Don still grins). python3 nightmove.py [n1 n2 4a n4 4b] -> E09_<shot>.mp4. n1: the blind nods like an eyelid, jumps up once, falls; 02:13 .. 02:14; his teeth go out last. n2: two guards in the dark bump heads. 4a: the torch climbs from the U to the teeth. n4: his shadow grows. 4b: the jump's end, dutch"""
import where as WH
import sys; WHAT = sys.argv[1:] or "n1 n2 4a n4 4b".split(); sys.path.insert(0, WH.E); sys.argv = ["x"]
import night as NI, angles as A, film as F, stills6 as T, stills4 as S, key as Q, tv_asset as TV, cv2, numpy as np, subprocess
from functools import lru_cache
W, H, E = 1080, 1920, WH.E; ez = F.ez; N = NI.N; LEN = {"n1": 1.5, "n2": .85, "4a": .7, "n4": .75, "4b": 1.55}; HALL = Q.hall
K = [(0, 0, 1.), (.20, 0, 1.), (.25, .10, .85), (.35, .30, .70), (.45, .52, .55), (.56, .66, .44), (.66, .50, .38), (.74, .53, .32), (.86, .86, .25), (.93, 1.0, .21), (.97, .955, .19), (1.02, 1.0, .18), (1.22, 1.0, .18), (1.27, 1.0, .09), (1.5, 1.0, .07)]
CL = [(0, "18:30"), (.20, "19:12"), (.29, "20:36"), (.38, "21:54"), (.50, "22:47"), (.62, "23:21"), (.71, "00:08"), (.79, "01:26"), (.88, "02:08"), (.96, "02:12"), (1.0, "02:13"), (1.20, "02:14")]
at = lambda t, i: float(np.interp(t, [k[0] for k in K], [k[i] for k in K]))
def blind(u):
    """the hall with its blind let down, u 0..1; the cords hang in front"""
    r0 = HALL(); r = r0.copy()
    if u <= 0: return r
    d = int(round(u * 610)); y = 826; i = 0
    while y < 812 + d + 14: y2 = min(y + 33, 812 + d + 16); cv2.rectangle(r, (25, y), (431, y2), (211, 216, 221) if i % 2 else (197, 205, 204), -1); cv2.line(r, (25, y2 + (i * 5) % 4 - 1), (431, y2 - (i * 3) % 5 + 2), (26, 30, 42), 4, cv2.LINE_AA); y = y2; i += 1
    P = np.int32([(17, 819), (158, 814), (298, 826), (432, 827), (436, 841), (162, 846), (13, 840)]); m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [P], 255, cv2.LINE_AA); cv2.polylines(m, [P], True, 255, 5, cv2.LINE_AA); M = np.float32([[1, 0, 0], [0, 1, d]]); b = cv2.warpAffine(r0, M, (W, H)); a = cv2.warpAffine(m, M, (W, H))[..., None] / 255.; r = np.uint8(r * (1 - a) + b * a); m = np.zeros((H, W), np.uint8); cv2.rectangle(m, (49, 748), (57, 1080), 255, -1); cv2.rectangle(m, (399, 748), (407, 1080), 255, -1); cv2.ellipse(m, (53, 1101), (16, 25), 0, 0, 360, 255, -1); cv2.ellipse(m, (403, 1101), (16, 25), 0, 0, 360, 255, -1); r[m > 0] = r0[m > 0]; return r
@lru_cache(None)
def board(): b = Q.border(Q.clean(Q.smiling())); m = np.zeros(b.shape[:2], np.float32); g = b[..., :3].min(2) > 215; z = np.zeros(m.shape, bool); off = b.shape[0] - Q.smiling().shape[0]; z[324:358, 336:456] = True; m[g & z] = 1; return b, cv2.GaussianBlur(m, (0, 0), .7)
@lru_cache(None)
def winmask(): r = HALL(); m = np.zeros((H, W), np.float32); m[846:1458, 26:431] = 1; return m * (r.min(2) > 120)
def s_n1(t):
    u, k = at(t, 1), at(t, 2); w = 1 - k; f = blind(u).astype(np.float32); tint = (1 - w) + w * np.float32((2.1, 1.22, .86)); d = int(round(u * 610)); open_ = winmask().copy(); open_[:848 + d] = 0; open_ = open_[..., None]; sky = np.float32((150, 96, 60)) * max(k, .3); wk = min(1, w * 1.5); f = f * k * tint * (1 - open_ * wk) + sky * open_ * wk; r = np.uint8(np.clip(f, 0, 255)); s = [c for a, c in CL if t >= a - 1e-6][-1]; q = TV.on_hall(NI.clock(s)); z = np.zeros((H, W), np.float32); cv2.rectangle(z, (207, 190), (948, 594), 1, -1); g = cv2.GaussianBlur(z, (0, 0), 90)[..., None]; z = z[..., None]; r = np.uint8(np.clip(r * (1 - z) + q * z * (1 - .15 * w) + g * (1 - z) * w * np.float32((46, 34, 22)), 0, 255))
    c = S.Cam(1.05, 514, 191, 540, 262); o = c.room(r); kd = .76; X = 560; L = k * tint; base = Q.cairo_base(W, H, X, 1759).astype(np.float32); base[..., :3] *= L; b, teeth = board(); b = b.astype(np.float32); tk = k if t < .2 else float(np.interp(t, (.2, .56, 1.27, 1.40, 1.46), (1, .95, .92, .90, .10))); LL = L * (1 - teeth[..., None]) + np.float32((1, 1, 1)) * max(tk, k) * teeth[..., None]; b[..., :3] = np.clip(b[..., :3] * LL, 0, 255); o = S.shadow(o, c, X, 1765, 200, 14); o = c.put(o, np.uint8(base), 0, 0, 1); return c.put(o, np.uint8(b), X - 368 * kd, 1759 - 1060 * kd, kd)
@lru_cache(None)
def nroom(): Q.hall = lambda: blind(1.); c, o = T.room(1.5, 620, 1000, 540, 900); Q.hall = HALL; return o
def s_n2(t):
    """from both edges, noses first; tok; they freeze; the torch clicks on under their chins"""
    o = nroom(); off = F.ease(t, (0, -330.), (.30, 62.)) if t < .30 else 62 - 44 * ez((t - .30) / .09); bob = 9 * abs(np.sin(np.pi * t / .15)) if t < .30 else 0
    for s, cx in ((-1, 262), (1, 818)):
        y0, y1, x0, x1 = T.box(T.sg(1, s)); k = 1250 / (y1 - y0); o = T.I.put(o, T.gw(1, s, False), cx - s * off - (x0 + x1) / 2 * k, 575 - bob - y0 * k, k)
    o = o.astype(np.float32); d = o * np.float32((.66, .46, .38)) * 1.12
    if t >= .54: yy, xx = np.mgrid[0:H, 0:W]; l = np.exp(-(((xx - 540) / 400.) ** 2 + ((yy - 1060) / 480.) ** 2))[..., None]; d = d * .6 * (1 - l) + o * l * np.float32((.66, .88, 1.)) * 1.02
    return A.turn(np.uint8(np.clip(d, 0, 255)), -7, 1.14)
def s_4a(t):
    """the light: on the U, up the coat, the teeth, then the whole face; the hand shakes"""
    Q.hall = lambda: blind(1.); cx = float(np.interp(t, (0, .12, .30, .38), (430, 470, 600, 540))); cy = float(np.interp(t, (0, .12, .30, .38), (1420, 1400, 905, 800))); r = float(np.interp(t, (0, .30, .40), (235, 235, 405))); s = max(t - .40, 0); k = np.exp(-6 * s) * np.sin(46 * s)
    try: return T.s4a(cx + 16 * k, cy + 9 * k, r)
    finally: Q.hall = HALL
@lru_cache(None)
def wall(): return A.below(40, 1080, 640, 1915, 130)
def s_n4(t):
    """the torch comes nearer, from below: his shadow grows over them; he himself does not move"""
    u = ez((t - .08) / .34); s = 1.2 + .66 * u; j = 7 * np.sin(44 * t) * (t > .30) * np.exp(-3 * max(t - .30, 0)); b = Q.border(Q.clean(Q.smiling())); w = np.float32(wall()); yy, xx = np.mgrid[0:H, 0:W]; l = np.clip(np.exp(-(((xx - 600) / 540.) ** 2 + ((yy - 760) / 760.) ** 2)) * 1.3, 0, 1)[..., None]; o = w * np.float32((.62, .42, .34)) * .5 * (1 - l) + w * l * np.float32((.62, .84, .98)); k = Q.clean(Q.smiling()).copy(); k[..., :3] = (44, 28, 20); k[..., 3] = np.uint8(k[..., 3] * .84); m = A.fig(np.full((H, W, 3), 255, np.uint8), k, 560 + 110 * u + j, 1530, 690 * s, 1.0 + .2 * u, .90, 2 + 2 * u); o = np.uint8(np.clip(o * (cv2.GaussianBlur(m, (0, 0), 5).astype(np.float32) / 255), 0, 255)); f = b.astype(np.float32); f[..., :3] = f[..., :3] * np.linspace(.60, 1.0, f.shape[0])[:, None, None] * np.float32((.72, .90, 1.)); base = Q.cairo_base(W, H, 540, 1362).astype(np.float32); base[..., :3] *= .8; bb = T.box(np.uint8(base)); o = A.fig(o, np.uint8(base), 400, 1540, (bb[1] - bb[0]) * 360 / (bb[3] - bb[2]), .9, 1.2); return A.fig(o, np.uint8(np.clip(f, 0, 255)), 400, 1500, 690, .86, 1.12)
JX, JY, JK = 960 - 702 / 2., 110., 900 / 1199.          # where the sent picture had them
@lru_cache(None)
def leap(i):
    """Tomas's clip (11:36, b38f2e33), drawing i, green out, 1280x720"""
    f = cv2.imread(E + "jc/%03d.png" % i); f = cv2.resize(f, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC); f = cv2.bilateralFilter(f, 7, 22, 4).astype(np.float32); f = np.clip(f + .6 * (f - cv2.GaussianBlur(f, (0, 0), 1.7)), 0, 255); ex = cv2.GaussianBlur(f[..., 1] - np.maximum(f[..., 0], f[..., 2]), (0, 0), 1.2); a = np.clip((95 - ex) / 60., 0, 1); f[..., 1] = np.minimum(f[..., 1], np.maximum(f[..., 0], f[..., 2]) + 3); e = a[..., None]; f = np.where(e > .97, f, f * e + np.float32((16, 14, 16)) * (1 - e)); k, l, st, _ = cv2.connectedComponentsWithStats(np.uint8(a > .15)); keep = np.isin(l, [n for n in range(1, k) if st[n, 4] > 9000]); a = a * cv2.dilate(np.uint8(keep), np.ones((3, 3), np.uint8)); return np.uint8(np.clip(np.dstack([f, a * 255]), 0, 255))
def s_4b(t):
    """played backwards: they stand, he crouches, leaps, is caught; the camera goes to the two faces; they freeze (the catcher never changes his)"""
    i = int(round(np.interp(t, (0, .12, .30, .40, .66), (56, 56, 44, 42, 25)))) if t < .66 else 1; u = ez((t - .60) / .34); s = .74 + .40 * u; ox, oy = 540 - 818 * s * (1 - u) - 691 * s * u, (1400 - 1557 * s) * (1 - u) + (690 - 544 * s) * u; sq = 1 - .05 * (1 - ez((t - .66) / .20)) if t >= .66 else 1.
    Q.hall = lambda: blind(1.); c = S.Cam(1.62 * s, 560, 1700, 540 * s + ox, 1440 * s + oy); o = T.dark(c.room(Q.hall()), .34); Q.hall = HALL; fy = 1557 * s + oy
    import g1_sheet as G1
    if t >= .66: q, k, x, y = G1.carry(), 1.06 * s, 34 * s + ox, 300 * s + oy
    else: q = leap(i); k = 1.06 * s * .75 / JK; x = (34 - JX / JK * 1.06) * s + ox; y = (300 - JY / JK * 1.06) * s + oy
    for bx, w in ((430, 240),) + (((1000, 190),) if i > 32 else ()): o = S.shadow(o, T.I, bx * s + ox, fy, w * s, 15, .5)
    f = q[..., :3].astype(np.float32) * np.float32((1.0, .92, .88)) + np.float32((26, 16, 12)); a = q[..., 3:].astype(np.float32) / 255; w = cv2.warpAffine(np.dstack([f * a, a]), np.float32([[k, 0, x], [0, k * sq, fy - (fy - y) * sq]]), (W, H), flags=cv2.INTER_AREA if k < .8 else cv2.INTER_LINEAR); o = np.uint8(np.clip(o * (1 - w[..., 3:]) + w[..., :3], 0, 255)); return A.turn(o, -4 - 7 * u)
if __name__ == "__main__":
    for n in WHAT:
        p = subprocess.Popen(f"ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 540x960 -r 24 -i - -c:v libx264 -crf 12 -pix_fmt yuv420p {E}E09_{n}.mp4", shell=True, stdin=subprocess.PIPE); G = []; M = int(round(LEN[n] * 24))
        for i in range(M): q = cv2.resize(globals()["s_" + n](i / 24), (540, 960), interpolation=cv2.INTER_AREA); p.stdin.write(q.tobytes()); G.append(q)
        p.stdin.close(); p.wait(); cv2.imwrite("/tmp/%s.jpg" % n, np.hstack([cv2.resize(G[int(i)], (270, 480), interpolation=cv2.INTER_AREA) for i in np.linspace(0, M - 1, 9)])); print(n, M, flush=True)
