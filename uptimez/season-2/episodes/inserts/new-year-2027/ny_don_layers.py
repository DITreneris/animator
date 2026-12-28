"""Tomas's own whole Dons as film layers: R[n] = don_round_gemini, H[n] = don_hit_gemini. Microphone off, green out, legs as separate pieces of the same drawing (they swing at the hips)."""
import cv2, numpy as np, math
INK = (26, 30, 42); W_, H_ = 1080, 1920; YY, XX = np.mgrid[0:H_, 0:W_]; GRIP_IN = 90                  # her fist on the front of his vest, not on his arm (audit 11:14)
def key(a, logo):
    a = a.astype(np.float32); x0, y0, x1, y1 = logo; g = np.clip(a[..., 1] - np.maximum(a[..., 0], a[..., 2]), 0, 255); lg = g[y0:y1, x0:x1]; lg[a[y0:y1, x0:x1, 1] < 205] = 0
    q = np.clip((1 - np.clip(g / 200, 0, 1)) * 1.4 - .4, 0, 1); a[..., 1] = np.where(g > 0, np.minimum(a[..., 1], np.maximum(a[..., 0], a[..., 2])), a[..., 1])
    return np.dstack([a * q[..., None], 255 * q]).clip(0, 255).astype(np.uint8)
near = lambda a, c, d: np.abs(a.astype(int) - c).sum(2) < d
def big(m):
    n, l, s, c = cv2.connectedComponentsWithStats(m.astype(np.uint8)); i = 1 + int(np.argmax(s[1:, 4])); return l == i, s[i], c[i]
def tufts(a):
    m = near(a, (150, 148, 150), 34) & (YY < 800); o = []
    n, l, s, c = cv2.connectedComponentsWithStats(cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)))
    i = [j for j in range(1, n) if s[j, 4] > 250]; mid = np.mean(np.where(near(a, (168, 197, 246), 40) & (YY < 740))[1])
    for side in (-1, 1): p = np.isin(l, [j for j in i if (c[j][0] - mid) * side > 0]); y, x = np.where(p); r = cv2.minAreaRect(np.float32(np.dstack([x, y])[0])); o.append(r[0])
    return o
REF = None
def nomic_round(a):
    global REF
    if REF is None: REF = np.float32(tufts(cv2.imread("don_round_gemini/Don_09.png")))
    t = np.float32(tufts(a)); u, v = REF[1] - REF[0], t[1] - t[0]; s = np.hypot(*v) / np.hypot(*u); d = math.atan2(v[1], v[0]) - math.atan2(u[1], u[0]); R = s * np.float32([[math.cos(d), -math.sin(d)], [math.sin(d), math.cos(d)]])
    P = lambda *z: ((((np.float32([(560 + x / 2, 360 + y / 2) for x, y in z]) - REF[0]) @ R.T) + t[0]) * 16).astype(np.int32)
    cv2.fillPoly(a, [P((908, 250), (1050, 250), (1050, 570), (900, 650), (906, 500))], (0, 255, 0), cv2.LINE_AA, 4); q = P((862, 494), (888, 494), (907, 514), (900, 600), (868, 660), (800, 647), (828, 566)); cv2.fillPoly(a, [q], (150, 148, 150), cv2.LINE_AA, 4); cv2.polylines(a, [q], True, INK, 6, cv2.LINE_AA, 4); return a, d
def nomic_hit(a):
    """grey boom and its black cap, wherever they are not under an eye or a hand"""
    boom = near(a, (108, 100, 100), 40) & (YY < 760) & (XX > 740); boom = cv2.morphologyEx(boom.astype(np.uint8), cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)) > 0
    cap = near(a, (36, 28, 32), 16) & (YY < 620) & (XX > 740); cap = cv2.morphologyEx(cap.astype(np.uint8), cv2.MORPH_OPEN, np.ones((17, 17), np.uint8)) > 0
    z = cv2.dilate((boom | cap).astype(np.uint8), np.ones((21, 21), np.uint8)) > 0; dark = a.max(2) < 120; grn = (a[..., 1].astype(int) - np.maximum(a[..., 0], a[..., 2])) > 40
    solid = ~dark & ~grn & ~near(a, (108, 100, 100), 60); solid = cv2.morphologyEx(solid.astype(np.uint8), cv2.MORPH_OPEN, np.ones((9, 9), np.uint8)); keep = cv2.dilate(solid, np.ones((15, 15), np.uint8)) > 0; a[z & ~keep] = (0, 255, 0); return a
def thin(a, top=None, L=705):
    """Tomas's own third-blow drawing with only the head pressed thin against the wall (its right side stays): eyes, tongue, sleeve and body are not touched, the hair rides along."""
    g = (a[..., 1].astype(int) - np.maximum(a[..., 0], a[..., 2]).astype(int)) > 60; white = a.min(2) > 232; top = int(np.where(~g[:, 672:684].all(1))[0].min()); skin_ = near(a, (168, 197, 246), 44)
    n, l, st, _ = cv2.connectedComponentsWithStats(white.astype(np.uint8)); eyes = np.isin(l, [j for j in range(1, n) if st[j, 4] > 2500]); K = np.ones((17, 17), np.uint8)
    cn, _ = cv2.findContours(eyes.astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); eyes_ = np.zeros(a.shape[:2], np.uint8); cv2.drawContours(eyes_, cn, -1, 1, -1)
    pink = (a[..., 2] > 200) & (a[..., 1] < 142) & (a[..., 0] < 175) & (a[..., 2].astype(int) - a[..., 1] > 85); navy = near(a, (83, 51, 35), 34)
    E_ = cv2.dilate(eyes_, K) > 0; T_ = (cv2.dilate(pink.astype(np.uint8), K) > 0) & ~E_ & (XX >= L + 6); N_ = cv2.dilate(navy.astype(np.uint8), K) > 0
    F = (E_ | T_ | N_) & ~g & ~(skin_ & ~cv2.dilate(pink.astype(np.uint8), np.ones((5, 5), np.uint8)).astype(bool))
    r0, r1, c0, c1 = top - 3, 744, 652, 751; dark = (a.max(2) < 115) & (XX > 655) & (XX < 840) & ~F; core = dark & (YY > top - 90) & ((YY < top - 1) | ((XX > 738) & (YY < top + 15))); hair = (cv2.dilate(core.astype(np.uint8), np.ones((7, 7), np.uint8)) > 0) & ((YY < top - 1) | ((XX > 736) & (YY < top + 17)))
    box = (YY >= r0) & (YY <= r1) & (XX >= c0) & (XX <= c1); H = a.copy(); cov = box & (E_ | (cv2.dilate(pink.astype(np.uint8), K) > 0)) & ~g & (XX > 664) & (XX < 739) & (YY > top + 6); H[cov] = (168, 197, 246); H[hair] = (0, 255, 0); hm = (box & ~g & ~hair).astype(np.uint8)
    xs = np.arange(1080, dtype=np.float32); k = (738 - (L + 8)) / 69.; mx = np.where(xs < L + 8, xs - (L - 661), np.where(xs < 738, 669 + (xs - (L + 8)) / k, xs)).astype(np.float32)
    MX = np.repeat(mx[None], 1920, 0); YF = YY.astype(np.float32); Hs = cv2.remap(H, MX, YF, cv2.INTER_LINEAR); ms = (cv2.remap(hm * 255, MX, YF, cv2.INTER_LINEAR) > 127) & (YY >= r0) & (YY <= r1) & (XX >= L - 8) & (XX <= c1)
    out = a.copy(); out[(box | hair | ((YY >= r0 - 5) & (YY < r0) & (XX >= c0) & (XX <= c1))) & ~(F & (XX >= L - 9))] = (0, 255, 0); put = ms & ~F; out[put] = Hs[put]
    st = core & (YY < top - 1) & (YY >= top - 6); hx = np.where(st)[1]; root = hx[hx < hx.min() + 14].mean(); dx = int(round(L + 8 + (root - 669) * k - root)); sh = np.roll(hair, dx, axis=1); src = np.roll(a, dx, axis=1); sh &= ~np.roll(g, dx, axis=1); out[sh] = src[sh]
    return out
class Don:
    def __init__(s, kind, n):
        a = cv2.imread(f"don_{'round' if kind == 'R' else 'hit'}_gemini/Don_{n:02d}.png"); s.tilt = 0.; s.lx = 661
        navy = big(near(a, (83, 51, 35), 30) | near(a, (80, 48, 33), 34))[0] | near(a, (83, 51, 35), 24); navy &= (YY > 740)
        pts = [(x, np.where(navy[:, x])[0].max()) for x in range(610, 930, 4) if navy[900:, x].sum() > 30]; x, y = np.float32(pts).T; g = y > np.percentile(y, 60) - 60; k, b = np.polyfit(x[g], y[g], 1)
        for _ in range(4): e = np.abs(y - k * x - b) < 9; k, b = np.polyfit(x[e], y[e], 1)
        s.k, s.b = k, b; xl = x[e].min(); s.xl, s.xr = xl, x[e].max(); yg = int(k * xl + b - 92); row = np.where(navy[yg - 3:yg + 4].any(0))[0]; s.grip = (float(row.min()) + GRIP_IN, float(yg))
        if kind == "R": a, s.tilt = nomic_round(a); sk = near(a, (168, 197, 246), 40) & (YY < 745); m = big(cv2.morphologyEx(sk.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((25, 25), np.uint8)))[0]; yy, xx = np.where(m); s.head = (float(xx.min() + xx.max()) / 2, float(yy.min() + yy.max()) / 2); s.hw = float(xx.max() - xx.min()) / 2; s.neck = float(yy.max()) - 6
        else:
            a = nomic_hit(a); s.top = int(np.where(a[:, 700, 1].astype(int) - np.maximum(a[:, 700, 0], a[:, 700, 2]) < 60)[0].min()); r = 0
            for q in range(s.top + 45, s.top + 75): z = np.where((a[q, 670:, 1].astype(int) - np.maximum(a[q, 670:, 0], a[q, 670:, 2])) > 90)[0]; r = max(r, 670 + int(z[0]))
            s.right = r
            if kind == 'T': a = thin(a, s.top); s.lx = 705
        lx, ly = 655, int(k * 655 + b - 330); K = key(a, (640, 760, 760, 880)); al = (K[..., 3] > 90).astype(np.uint8); n_, l_, s_, _c = cv2.connectedComponentsWithStats(al); bad = [j for j in range(1, n_) if s_[j, 4] < 1500]; K[cv2.dilate(np.isin(l_, bad).astype(np.uint8), np.ones((7, 7), np.uint8)) > 0] = 0; low = (YY > k * XX + b + 6) & (XX > 612) & (XX < 912)
        hand = cv2.dilate(cv2.morphologyEx((near(a, (168, 197, 246), 45) & (YY > 1000) & (YY < 1260)).astype(np.uint8), cv2.MORPH_OPEN, np.ones((17, 17), np.uint8)), np.ones((25, 25), np.uint8)) > 0; low &= ~hand; s.full = K.copy(); s.up = K.copy(); s.up[low] = 0; L = K * low[..., None].astype(np.uint8)
        cr = 765; s.legs = [(L * (XX <= cr)[..., None].astype(np.uint8)).copy(), (L * (XX > cr)[..., None].astype(np.uint8)).copy()]; s.hip = [(712., k * 712 + b + 2), (826., k * 826 + b + 2)]; s.khaki = (132, 178, 197)
    def flat(s, q, sy=1.):
        """his upper layer with the whole head (hair and all) pressed narrow (q) or pulled tall (sy) about its own middle and the chin: 1 = as drawn; under the chin nothing moves"""
        if abs(q - 1) < .011 and abs(sy - 1) < .011: return s.up
        w = np.clip((s.neck - YY) / 14., 0, 1).astype(np.float32) * np.clip((1.75 * s.hw * max(1, q) - np.abs(XX - s.head[0])) / (.25 * s.hw), 0, 1); f = 1 + (1 / q - 1) * w; g = 1 + (1 / sy - 1) * w
        return cv2.remap(s.up, (s.head[0] + (XX - s.head[0]) * f).astype(np.float32), (s.neck + (YY - s.neck) * g).astype(np.float32), cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0))
    def wedge(s, qt, qb, ye):
        """his head half way into a gap too small for it: above the row ye (his drawing's own pixels) pressed to qt of its width, below it bulging to qb; under the chin nothing moves"""
        u = np.clip((YY - (ye - 16)) / 32., 0, 1); u = u * u * (3 - 2 * u); sc = qt + (qb - qt) * u; w = np.clip((s.neck - 14 - YY) / 34., 0, 1) * np.clip((1.55 * s.hw - np.abs(XX - s.head[0])) / (.25 * s.hw), 0, 1); f = 1 + (1 / sc - 1) * w
        return cv2.remap(s.up, (s.head[0] + (XX - s.head[0]) * f).astype(np.float32), YY.astype(np.float32), cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0))
    def draw(s, M, dl, dr, out=None, bend=0., q=1., whole=False):
        hq = q
        if whole: return over(np.zeros((H_, W_, 4), np.uint8) if out is None else out, cv2.warpAffine(s.full, np.float32(M)[:2], (W_, H_), flags=cv2.INTER_LINEAR))   # his drawing as he drew it, not cut at the hips: for a still, where the legs need not swing
        """M: 2x3 native -> film pixels; dl, dr: the legs' angles out from the hips (degrees), bend: both together"""
        out = np.zeros((H_, W_, 4), np.uint8) if out is None else out; M3 = np.vstack([M, [0, 0, 1]]); sc = math.hypot(M[0][0], M[1][0]); pt = lambda x, y: (M3 @ [x, y, 1])[:2]
        def lay(src, A): over(out, cv2.warpAffine(src, A[:2].astype(np.float32), (W_, H_), flags=cv2.INTER_AREA if False else cv2.INTER_LINEAR))
        P = []
        for l, h, d in ((s.legs[0], s.hip[0], -dl + bend), (s.legs[1], s.hip[1], dr + bend)):
            A = np.vstack([cv2.getRotationMatrix2D(h, d, 1), [0, 0, 1]]); A[1, 2] -= 8; lay(l, M3 @ A); P.append((A @ [765, s.k * 765 + s.b + 28, 1])[:2])
        f = np.zeros_like(out); kb = lambda x, e: (x, s.k * x + s.b + e); a_, b_ = P; m_ = ((a_[0] + b_[0]) / 2, min(a_[1], b_[1], s.k * 765 + s.b + 22) - 2 if abs(bend) < 20 else (a_[1] + b_[1]) / 2)
        q = [kb(s.hip[0][0] - 34, -14), kb(s.hip[1][0] + 34, -14), kb(s.hip[1][0] + 24, 16), tuple(b_), m_, tuple(a_), kb(s.hip[0][0] - 24, 16)]; Q = np.int32([pt(*z) * 16 for z in q]); cv2.fillPoly(f, [Q], s.khaki + (255,), cv2.LINE_AA, 4)
        over(out, f); lay(hq if isinstance(hq, np.ndarray) else s.flat(hq), M3); return out
def over(b, t):
    y, x = np.where(t[..., 3].any(1))[0], np.where(t[..., 3].any(0))[0]
    if len(y) == 0: return b
    z = np.s_[y[0]:y[-1] + 1, x[0]:x[-1] + 1]; T_, B_ = t[z].astype(np.uint16), b[z].astype(np.uint16); b[z] = np.minimum(255, T_ + (B_ * (255 - T_[..., 3:]) + 127) // 255).astype(np.uint8); return b
if __name__ == "__main__":
    import sys; T = []
    for kind, n in [("R", i) for i in (5, 6, 7, 8, 9, 10, 16, 17, 18, 19, 20, 21, 22, 23, 24)] + [("H", i) for i in range(1, 17)]:
        d = Don(kind, n); o = d.draw(np.float32([[.45, 0, -40], [0, .45, -120]]), 16, 20)[:560, 0:480]; i = (o[..., :3] + np.array([200, 220, 235]) * (1 - o[..., 3:] / 255.)).astype(np.uint8); g = (int(d.grip[0] * .45 - 40), int(d.grip[1] * .45 - 120)); i = np.ascontiguousarray(i); cv2.circle(i, g, 6, (0, 0, 255), 2); cv2.putText(i, f"{kind}{n} {d.right if kind == 'H' else [round(v) for v in d.head]}", (4, 22), 0, .6, (0, 0, 0), 2); T.append(i)
    T += [T[0] * 0] * (32 - len(T)); cv2.imwrite(sys.argv[1], np.vstack([np.hstack(T[i:i + 8]) for i in range(0, 32, 8)]))
