"""The UPTIMEZ sting, 9:16 (22 Dec), all from Tomas' own drawings: his 2 s clip (letters pop in, the N falls over into a Z), then his 16 explosion frames off magenta.
Ours: the U's missing top, the word lifted off the caption zone, the hole in the yellow ground (alpha) that shows the next film, the boom. python3 blp_sting.py <outdir>"""
import sys, os, math, subprocess, cv2, numpy as np, soundfile as sf
from scipy.optimize import minimize
from scipy.signal import butter, sosfilt
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True); W, H, FPS = 1080, 1920, 30; D = "../bloopers/letters"
CLIP = "/mnt/user-data/uploads/6478db5f-UptimeZ_9x16.mp4"; JOIN, TW = 54, 2; BLAST = (JOIN + 3 * TW) / FPS; END = (JOIN + 16 * TW) / FPS
S0 = .84; fit = lambda s: np.float32([[s, 0, 540 * (1 - s)], [0, s, (246 - S0 * 311) * (1 - s) / (1 - S0)]])   # word at y 246..1373 while it is read; full size once pieces reach the edges
SIZE = {1: S0, 2: S0, 3: S0, 4: .89, 5: .95}
cap = cv2.VideoCapture(CLIP); VID = []
while (r := cap.read())[0]: VID.append(r[1])
last = cv2.imread(f"{D}/v/16.png", -1); lab = cv2.connectedComponentsWithStats((last[..., 3] > 0).astype(np.uint8), connectivity=8)[1]


def plate():                                                               # his ground with no letters: frame 0, the small U filled from the same ground turned by whole rays
    p = VID[0]; m = np.zeros((H, W), np.uint8); m[560:795, 258:445] = 255; ring = (cv2.dilate(m, np.ones((81, 81), np.uint8)) > 0) & (m == 0)
    turn = lambda a, f: cv2.warpAffine(p[:, ::-1] if f else p, cv2.getRotationMatrix2D((539.5, 959.5), a, 1), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    e = lambda a, f: np.abs(turn(a, f)[ring].astype(int) - p[ring]).mean()
    g = min((e(a, f), a, f) for f in (0, 1) for a in range(-180, 180, 1) if f or abs(a) > 38); g = min((e(g[1] + d, g[2]), g[1] + d, g[2]) for d in np.arange(-1, 1.01, .1)); print("ground fill", g)
    k = cv2.GaussianBlur(m, (0, 0), 6)[..., None] / 255.; return (p * (1 - k) + turn(g[1], g[2]) * k).round().astype(np.uint8)


PLATE = plate()
def mend():                                                                # the whole U from his PNG on the pose of the U's navy
    navy = lambda a: ((a[..., 0] > 50) & (a[..., 2] < 60) & (a[..., 1] < 70)).astype(np.uint8); bl = lambda a, s: cv2.GaussianBlur(a.astype(np.float32), (0, 0), s)
    png = last.copy(); png[lab != lab[700, 365]] = 0; al = png[..., 3]; ref = navy(png) * (al > 200); ys, xs = np.where(ref); c0 = np.array([xs.mean(), ys.mean()]); pm = np.dstack([png[..., :3] * (al[..., None] / 255.), al]).astype(np.float32); p0 = None; bad = []
    for i in range(JOIN):
        n, lb, st, ce = cv2.connectedComponentsWithStats(navy(VID[i])); j = min((j for j in range(1, n) if st[j][4] > 700), key=lambda j: math.hypot(ce[j][0] - 365, ce[j][1] - (550 if i else 670))); m = lb == j
        def mat(p): a, s = p[2] / 50, p[3] / 50; R = np.array([[math.cos(a), -math.sin(a)], [math.sin(a), math.cos(a)]]) @ np.diag([s, p[4] / 50]); return np.float32(np.c_[R, ce[j] + p[:2] - R @ c0])
        def iou(p): q = cv2.warpAffine(ref, mat(p), (W, H)) > 0; return (q & m).sum() / (q | m).sum()
        if p0 is None or iou(p0) < .985:                                       # turn, and width and height apart: he stretches it as it pops
            s0 = 50 * math.sqrt(m.sum() / ref.sum()); best = None
            for sg in (9, 2):
                sm, rf = bl(m, sg)[150:950, 60:660], bl(ref, sg); cost = lambda p: float(((cv2.warpAffine(rf, mat(p), (W, H))[150:950, 60:660] - sm) ** 2).sum())
                starts = [best.x] if best is not None else [np.array([0, 0, a, s0, s0]) for a in (-14, -5, 4)]; st_ = 12 if sg == 9 else 2
                best = min((minimize(cost, q, method="Nelder-Mead", options=dict(maxiter=900, initial_simplex=[q] + [q + st_ * np.eye(5)[w] * (1, 1, .5, .3, .3)[w] for w in range(5)])) for q in starts), key=lambda r: r.fun)
            p0 = best.x
        bad.append(iou(p0)); a8 = cv2.warpAffine(pm, mat(p0), (W, H), flags=cv2.INTER_LINEAR); VID[i] = (VID[i] * (1 - a8[..., 3:] / 255) + a8[..., :3]).round().clip(0, 255).astype(np.uint8)
    print("U on its pose: worst", round(min(bad), 3), "first frames", [round(b, 2) for b in bad[:6]])
mend()


def key(k):                                                                # off magenta, premultiplied, edges unmixed; specks inside the drawing closed
    a = cv2.imread(f"{D}/boom_v/{k:02d}.png")[..., :3]; sp = np.minimum(a[..., 0], a[..., 2]).astype(int) - a[..., 1]; hole = (sp > 24).astype(np.uint8); n, lb, st, _ = cv2.connectedComponentsWithStats(hole, connectivity=8)
    speck = np.isin(lb, [j for j in range(1, n) if st[j][4] < 60]).astype(np.uint8)
    if speck.any(): a = cv2.inpaint(a, cv2.dilate(speck, np.ones((3, 3), np.uint8)), 3, cv2.INPAINT_TELEA); sp = np.minimum(a[..., 0], a[..., 2]).astype(int) - a[..., 1]
    q = np.clip(sp, 0, 255).astype(np.float32); f = a.astype(np.float32) - q[..., None] * np.float32([1, 0, 1]); return np.dstack([f.clip(0, 255), 255 - q])


def star(r, seed):
    g = np.random.default_rng(seed); n = 15; return np.int32([(540 + q * math.cos(a), 960 + q * math.sin(a)) for i in range(2 * n) for a, q in [(math.pi * i / n + .1, r * (g.uniform(.95, 1.15) if i % 2 == 0 else g.uniform(.66, .78)))]])


def boom(k):                                                               # -> BGRA straight
    M = fit(SIZE.get(k, 1)); f = cv2.warpAffine(key(k), M, (W, H), flags=cv2.INTER_AREA); al = f[..., 3:] / 255
    if k >= 9: g = np.zeros((H, W, 4), np.float32)
    else:
        sh = cv2.warpAffine(f[..., 3], np.float32([[1, 0, 8], [0, 1, 12]]), (W, H))[..., None] / 255; g = np.dstack([PLATE * (1 - sh) + np.float32([60, 147, 222]) * sh, np.full((H, W), 255, np.float32)])
        if k == 7:                                                         # his ring opens: only the ground inside it goes
            m = (f[..., 3] < 128).astype(np.uint8); n, lb = cv2.connectedComponents(m, connectivity=4); h = cv2.dilate((lb == lb[960, 540]).astype(np.uint8), np.ones((7, 7), np.uint8)) > 0; print("hole share", round(h.mean(), 2)); g[h] = 0
        if k == 8:
            p = star(860, 4); m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [p], 255, cv2.LINE_AA); e = np.zeros((H, W), np.uint8); cv2.polylines(e, [p], True, 255, 13, cv2.LINE_AA); g *= 1 - m[..., None] / 255.; e = e[..., None] / 255.; g = g * (1 - e) + np.float32([18, 23, 33, 255]) * e
    o = f + g * (1 - al); a = o[..., 3:]; return np.dstack([np.where(a > 0, o[..., :3] * 255 / np.maximum(a, 1), 0), a]).round().clip(0, 255).astype(np.uint8)


def lifted(i):
    d = cv2.absdiff(VID[i], PLATE).max(2); k = cv2.GaussianBlur(cv2.dilate((d > 14).astype(np.uint8) * 255, np.ones((5, 5), np.uint8)), (0, 0), 1.2); M = fit(S0)
    a = cv2.warpAffine(VID[i], M, (W, H), flags=cv2.INTER_AREA); k = cv2.warpAffine(k, M, (W, H))[..., None] / 255.; return np.dstack([a * k + PLATE * (1 - k), np.full((H, W), 255)]).round().astype(np.uint8)


SR = 48000; rng = np.random.default_rng(5); o = np.zeros(int((END + 1.5) * SR)); tt = lambda d: np.arange(int(d * SR)) / SR
bp = lambda x, a, b: sosfilt(butter(2, (a, b), "band", fs=SR, output="sos"), x)
def add(x, t, g): i = int(t * SR); o[i:i + len(x)] += x * g
def bang():
    t = tt(1.0); lo = np.sin(2 * np.pi * np.cumsum(42 + 90 * np.exp(-t * 14)) / SR) * np.exp(-t * 5); nz = bp(rng.standard_normal(len(t)), 80, 3200) * np.exp(-t * 7) + .5 * bp(rng.standard_normal(len(t)), 2000, 9000) * np.exp(-t * 22)
    return np.tanh(1.8 * (lo + .8 * nz)) * np.minimum(1, t / .002)
def chip(f): t = tt(.07); return (np.sin(2 * np.pi * f * t) + .5 * np.sin(2 * np.pi * f * 1.6 * t)) * np.exp(-t * 60) + .6 * bp(rng.standard_normal(len(t)), 1500, 6000) * np.exp(-t * 110)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", CLIP, "-ar", str(SR), "-ac", "1", f"{OUT}/his.wav"], check=True); his = sf.read(f"{OUT}/his.wav")[0]; o[:len(his)] += his
add(bang(), BLAST, .75)
for d, g in zip(np.sort(rng.uniform(.12, .75, 11)), np.linspace(.12, .03, 11)): add(chip(rng.uniform(900, 2600)), BLAST + d, g)
o = o[:round(END * SR)]; o *= min(1, .72 / abs(o).max()); o[-1800:] *= np.linspace(1, 0, 1800); sf.write(f"{OUT}/sound.wav", np.stack([o, o], 1), SR, subtype="PCM_24")
for i in range(JOIN): cv2.imwrite(f"{OUT}/{i:03d}.png", lifted(i))
for k in range(1, 17):
    f = boom(k)
    for j in range(TW): cv2.imwrite(f"{OUT}/{JOIN + (k - 1) * TW + j:03d}.png", f)
