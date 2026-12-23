"""UPTIMEZ in the middle of the four bloopers, each its own way (Tomas 22 Dec: "viduryje, o ne pradzioje ... skoningai", "darom skirtingai"). His own letters.
window: they pop up on the hall wall as the riders leave, the throne coming back knocks them off · tv: the holding card after NO SIGNAL · carousel: a letter a turn (seven),
the throne stops, the letters do not · armrest: the ident before a sports replay, it bursts into REPLAY.   python3 blp_letters_in.py <1b|1a|2|3> <in.mp4> <out %s.png | out.mp4> [times]"""
import sys, subprocess, cv2, numpy as np, soundfile as sf
from blp_sfx import SR, add, thud, clink, tap, boop, bp, rng, tt
K, IN, DST, T = sys.argv[1], sys.argv[2], sys.argv[3], [float(v) for v in sys.argv[4:]]; B = "../bloopers/"; FPS = 30
W = cv2.imread(B + "letters/word_h.png", -1); _, l, s, _ = cv2.connectedComponentsWithStats((W[..., 3] > 60).astype(np.uint8)); ids = sorted([i for i in range(1, len(s)) if s[i][4] > 400], key=lambda i: s[i][0]); assert len(ids) == 7
SPR = []
for i in ids:                                                                                # each letter alone, premultiplied, with its place in the word
    x, y, w, h, _ = s[i]; m = cv2.dilate((l == i).astype(np.uint8), np.ones((5, 5), np.uint8)); q = (W * m[..., None])[max(0, y - 3):y + h + 3, max(0, x - 3):x + w + 3].astype(np.float32); q = cv2.copyMakeBorder(q, 6, 6, 6, 6, cv2.BORDER_CONSTANT); q[..., :3] *= q[..., 3:] / 255; SPR.append((q, x + w / 2 - W.shape[1] / 2, y + h / 2 - W.shape[0] / 2, w))
back = lambda u: 0 if u <= 0 else 1 if u >= 1 else 1 + 2.9 * (u - 1) ** 3 + 1.9 * (u - 1) ** 2


def put(im, i, cx, cy, sc, ang=0., op=1., blur=0, mask=None, shade=.28):
    if sc < .02: return
    q = SPR[i][0]; r = int(max(q.shape[:2]) * sc * .75) + 14 + blur; x0, y0, x1, y1 = max(0, int(cx) - r), max(0, int(cy) - r), min(1080, int(cx) + r), min(1920, int(cy) + r)
    if x1 <= x0 or y1 <= y0: return
    M = cv2.getRotationMatrix2D((q.shape[1] / 2, q.shape[0] / 2), ang, sc); M[:, 2] += [cx - q.shape[1] / 2 - x0, cy - q.shape[0] / 2 - y0]; k = cv2.warpAffine(cv2.GaussianBlur(q, (0, 0), .4 / sc) if sc < .8 else q, M, (x1 - x0, y1 - y0))
    if blur > 1: k = cv2.blur(k, (blur, 1))
    R = im[y0:y1, x0:x1].astype(np.float32); mk = 1. if mask is None else mask[y0:y1, x0:x1, None]; a = k[..., 3:] / 255 * op * mk
    if shade: R *= 1 - cv2.warpAffine(k[..., 3], np.float32([[1, 0, 7], [0, 1, 9]]), (x1 - x0, y1 - y0))[..., None] / 255 * shade * op * mk
    im[y0:y1, x0:x1] = np.clip(R * (1 - a) + k[..., :3] * op * mk, 0, 255)


c = cv2.VideoCapture(IN); V = []
while (r_ := c.read())[0]: V.append(cv2.imencode(".png", r_[1])[1])
N = len(V); L = N * SR // FPS; h = np.zeros(L + 2 * SR); get = lambda i: cv2.imdecode(V[i], 1); NOTE = (523, 587, 659, 698, 784, 880, 1047)
def pop(t, i, g=.10): add(h, boop(NOTE[i] * .8, NOTE[i], .11), t, g); add(h, tap(), t, .22)


if K == "1b":                                                                                # ---- the window
    CX, CY, SC = 505, 548, 700 / W.shape[1]; UPS = [1.72, 1.84, 1.96, 2.08, 2.2, 2.36, 2.56]                                  # left to right, each as soon as the riders are past its place
    e = get(86); mask = np.zeros((1920, 1080), np.float32); mask[312:922, 82:998] = 1; b = e.astype(int); ch = ((b.max(2) < 95) & (b[..., 2] > b[..., 0] + 6)).astype(np.uint8); ch[:770] = 0; ch[:, :380] = 0; ch[:, 740:] = 0
    n_, l_, s_, _ = cv2.connectedComponentsWithStats(cv2.morphologyEx(ch, cv2.MORPH_CLOSE, np.ones((25, 25), np.uint8))); mask[l_ == 1 + s_[1:, 4].argmax()] = 0; mask = cv2.GaussianBlur(mask, (0, 0), 1)
    ET, EX = (3.10, 3.17, 3.27, 3.37, 3.47, 3.57, 3.67, 3.77, 3.87, 3.97, 4.07), (1000, 950, 845, 751, 668, 599, 540, 488, 445, 411, 387); X = [CX + p[1] * SC for p in SPR]; Y = [CY + p[2] * SC for p in SPR]
    HIT = [float(np.interp(-(X[i] + SPR[i][3] * SC / 2 - 6), [-v for v in EX], ET)) for i in range(7)]; HIT = [min(v, 3.60 + .055 * (3 - i)) if i < 4 else v for i, v in enumerate(HIT)]; print("hit", np.round(HIT, 2))
    def draw(im, t):
        for i in range(7):
            q = t - HIT[i]
            if q <= 0: put(im, i, X[i], Y[i], SC * back((t - UPS[i]) / .22), op=.93, mask=mask, shade=.14)
            elif q < .9: v = (1.25 - .11 * (6 - i)) * 420; put(im, i, X[i] - v * q, Y[i] - (430 - 25 * i) * q + 2100 * q * q, SC, (220 + 40 * (i % 3)) * q, op=.93, mask=mask, shade=.14)
    for i in range(7): pop(UPS[i], i, .07); add(h, tap(), HIT[i], .32); add(h, clink(1500 + 170 * i), HIT[i], .05)
elif K == "1a":                                                                              # ---- the TV's holding card
    A, Z = 6.5, 7.3; x0, y0, x1, y1 = 200, 262, 882, 640; import glob
    c = cv2.VideoCapture(glob.glob("/mnt/user-data/uploads/*UptimeZ_16x9.mp4")[0]); C = []
    while (r_ := c.read())[0]: C.append(cv2.resize(r_[1], (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA))
    M = len(C); print("card frames", M)
    def draw(im, t):
        if not A <= t < Z - 1e-3: return
        u = (t - A) / .42; p = C[int(min(1, .06 + u) * (M - 4))].astype(np.float32); g = np.random.default_rng(int(t * 30)); fl = max(0, 1 - (t - A) / .12); p = p * (1 - .35 * fl) + 255 * .22 * fl; p[::4] *= .95
        if fl > 0: k = int(g.integers(20, 300)); p[k:k + 40] = np.roll(p[k:k + 40], 40, 1)
        keep = im[y1 - 6:y1 + 14, x1 - 40:x1 + 10].copy(); im[y0:y1, x0:x1] = np.clip(p, 0, 255); im[y1 - 6:y1 + 14, x1 - 40:x1 + 10] = np.where((keep[..., 2:].astype(int) > 150) & (keep[..., :1] < 90), keep, im[y1 - 6:y1 + 14, x1 - 40:x1 + 10])
    add(h, tap(), A, .8); [add(h, boop(f, f, .16), A + .05 + .11 * i, .06) for i, f in enumerate((523, 659, 784, 1047))]
elif K == "2":                                                                               # ---- a letter a turn
    CX, CY, SC = 343, 322, 575 / W.shape[1]; UPS = [2.3, 3.35, 4.1, 4.7, 5.25, 5.85, 6.75]; OFF = 7.34; X = [CX + p[1] * SC for p in SPR]; Y = [CY + p[2] * SC for p in SPR]
    def draw(im, t):
        for i in range(7):
            q = t - OFF - .035 * (6 - i)
            if q <= 0: put(im, i, X[i], Y[i], SC * back((t - UPS[i]) / .26), 5 * np.exp(-(t - UPS[i]) * 5) * np.sin((t - UPS[i]) * 22) if t > UPS[i] else 0)
            elif q < .8: d = 5200 * q * q + 260 * q; put(im, i, X[i] + d, Y[i] - 60 * q, SC, -min(16, 90 * q), blur=int(min(70, 330 * q)) | 1)
    for i in range(7): pop(UPS[i], i, .11)
    n = tt(.42); add(h, bp(rng.standard_normal(len(n)), 500, 3800) * np.sin(np.pi * (n / .42) ** .7) ** 2, OFF, .5)
else:                                                                                        # ---- the ident before the replay
    A, BOOM = 7.05, 7.80; S = {i: cv2.imread(f"/tmp/t/sa/{i:03d}.png", -1) for i in range(1, 87)}
    def draw(im, t):
        if t < A - 1e-3 or t > BOOM + .8: return
        i = int(1 + min(1, (t - A) / .46) * 55) if t < BOOM - .04 else int(62 + (t - BOOM + .04) * 30)
        if i > 86: return
        p = S[i].astype(np.float32); a = p[..., 3:] / 255; im[:] = np.clip(im * (1 - a) + p[..., :3] * a, 0, 255)
    n = tt(.3); add(h, bp(rng.standard_normal(len(n)), 400, 3000) * np.sin(np.pi * n / .3) ** 2, A - .12, .4)
    [pop(A + .03 + .062 * i, i, .08) for i in range(7)]; add(h, thud(), BOOM, 1.5); n = tt(.5); add(h, bp(rng.standard_normal(len(n)), 200, 3500) * np.exp(-n * 9), BOOM, .8); [add(h, clink(f), BOOM + b, .05) for b, f in ((.12, 2100), (.22, 2700), (.35, 1700))]


def frame(i): im = get(i % N); draw(im, i / FPS); return im
if T or "%" in DST:
    for t in T: cv2.imwrite(DST % f"{K}_{t:05.2f}", frame(round(t * FPS)))
    sys.exit()
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", IN, "-ar", str(SR), "-ac", "2", "-c:a", "pcm_s24le", f"/tmp/t/in_{K}.wav"], check=True); a, _ = sf.read(f"/tmp/t/in_{K}.wav"); a = np.vstack([a, np.zeros((L, 2))])[:L] + h[:L, None] * .6
a[-60:] = 0; sf.write(f"/tmp/t/mix_{K}.wav", a, SR, subtype="PCM_24")
p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1080x1920", "-r", "30", "-i", "-", "-i", f"/tmp/t/mix_{K}.wav", "-map", "0:v", "-map", "1:a", "-af", "aresample=192000,alimiter=limit=0.54:level=false:latency=true,aresample=48000", "-c:a", "aac", "-b:a", "256k", "-t", f"{N / 30:.4f}", "-c:v", "libx264", "-crf", "15",
    "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-pix_fmt", "yuv420p", "-movflags", "+faststart", DST], stdin=subprocess.PIPE)
for i in range(N): p.stdin.write(frame(i).tobytes())
p.stdin.close(); p.wait()
