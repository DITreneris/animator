"""Scene 1: the guards carry Mom out (Tomas's Gemini clip on green, 30 Dec), in our studio; then Ruby alone. 1080x1920, 30 fps.
UPTIMEZ_CANON=<uptimez> python3 scene1.py <clip.mp4> <out.mp4>            the clip is not in git"""
import sys, os, subprocess, glob; CLIP, O = map(os.path.abspath, sys.argv[1:3]); W_ = "/tmp/mom-leaving-s1/"; os.makedirs(W_, exist_ok=True); sys.argv = ["x", W_]
from board import *
import soundfile as sf, scipy.signal as sg
_c = os.getcwd(); sys.path.insert(0, PT.RM); import gags as GG; GD = os.getcwd(); os.chdir(_c)          # the shelf's acting: wind up, jump, pass the pose, settle
FPS, F0, SPEED, T1, T2 = 30, 29, 1.4, 3.6, 1.9; S, FEET, LEFT = 2.05, 2060, -40; X0 = LEFT - 116 * S; Y0 = FEET - 700 * S
if not glob.glob(W_ + "c_*.png"): subprocess.check_call(["ffmpeg", "-v", "error", "-i", CLIP, W_ + "c_%03d.png"])
C_ = sorted(glob.glob(W_ + "c_*.png")); N = lambda t: min(204, int(F0 + t * 24 * SPEED))
def key(i):
    """the three off the green, premultiplied, on the studio's pixels; and where their shoes stand"""
    a = cv2.imread(C_[i]); a = cv2.resize(a, None, fx=S, fy=S, interpolation=cv2.INTER_CUBIC).astype(np.float32); d = cv2.GaussianBlur(a[..., 1] - np.maximum(a[..., 0], a[..., 2]), (0, 0), 1.3)
    al = np.clip((118 - d) / 70, 0, 1); n, l, st, _ = cv2.connectedComponentsWithStats((al > .4).astype(np.uint8)); keep = cv2.dilate(np.isin(l, [q for q in range(1, n) if st[q, 4] > 4000]).astype(np.uint8), np.ones((7, 7), np.uint8)); al = al * keep
    a[..., 1] = np.where(d > 6, np.minimum(a[..., 1], np.maximum(a[..., 0], a[..., 2])), a[..., 1]); q = np.dstack([a * al[..., None], al * 255]).clip(0, 255).astype(np.uint8)
    xs = np.nonzero((al[int(655 * S):int(705 * S)] > .5).any(0))[0]; c = (xs.min() + xs.max()) // 2; L, R_ = xs[xs < c], xs[xs >= c]; o = np.zeros((2688, 1512, 4), np.uint8); h, w = q.shape[:2]; x0, y0 = int(round(X0)), int(round(Y0)); a0, a1 = max(0, x0), min(1512, x0 + w); o[y0:y0 + h, a0:a1] = q[:, a0 - x0:a1 - x0]; return o, (L.min() + x0, L.max() + x0, R_.min() + x0, R_.max() + x0)
def ruby(im, seq, t):
    n, le, sq, q, d = GG.acting(seq, t); os.chdir(GD); l = GG.layers(n)["R"]; os.chdir(_c); b = GG.bend(l, le, sq); im = im.copy(); im[GG.Y0:GG.Y0 + b.shape[0]] = over(im[GG.Y0:GG.Y0 + b.shape[0]], b); return im
BACK = over(NO_R, CL); CAPS = [("down", .12, "MOM", "Put me down!"), ("stay", 1.75, "MOM", "I'm not leaving!"), ("finally", T1 + .62, None, "Finally.")]
A = {k: sf.read(D + "voices/%s.wav" % k) for k, *_ in CAPS}
def frame(t):
    if t < T1:
        im = ruby(BACK, [(0, 7, 0, 0), (1.15, 16, -1, 1.), (2.6, 6, 1, .8)], t); q, (a, b, c, d) = key(N(t)); sh = im.copy()
        for u, v in ((a, b), (c, d)): cv2.ellipse(sh, (int((u + v) / 2), FEET - 12), (int((v - u) / 2 + 26), 26), 0, 0, 360, (38, 30, 120), -1, cv2.LINE_AA)
        im = over(cv2.addWeighted(im, .55, sh, .45, 0), q); im = lens(im)
    else:
        u = t - T1; z = 1 + .22 * GG.ss(u / T2); im = ruby(BACK, [(0, 16, 0, 0), (.35, 8, 1, 1.1)], u); im = lens(im, z, 540 - 330 * (z - 1) / z, 167 + (z - 1) * 760)
    im = live(im)
    for k, at, w, s in CAPS:
        if at - .04 <= t < at + len(A[k][0]) / A[k][1] + .3: im = say(im, w, s)
    return im
SR = 48000; rng = np.random.default_rng(5)
def sound(n):
    a = np.zeros(n + SR); put = lambda x, t, g: a.__setitem__(slice(int(t * SR), int(t * SR) + len(x)), a[int(t * SR):int(t * SR) + len(x)] + x * g); bp = lambda x, p, q: sg.sosfilt(sg.butter(2, [p, q], "band", fs=SR, output="sos"), x)
    w = [];                                                                                                                       # a step sounds where the stride is widest: the heel is down
    for i in range(F0, N(T1) + 1): m = cv2.imread(C_[i]).astype(int); m = (m[..., 1] - np.maximum(m[..., 0], m[..., 2]) < 60)[640:704]; xs = np.nonzero(m.any(0))[0]; c = (xs.min() + xs.max()) // 2; xs = xs[xs < c]; w.append(xs.max() - xs.min())
    st = [i for i in range(3, len(w) - 3) if w[i] == max(w[max(0, i - 6):i + 7]) and w[i] > 140]; print("steps", [round(i / 24 / SPEED, 2) for i in st])
    for j, i in enumerate(st):
        for dt, g in ((0, 1.), (.035, .7)): t = np.arange(int(.22 * SR)) / SR; put(np.sin(2 * np.pi * (82 - 90 * t) * t) * np.exp(-t * 24) + bp(rng.normal(size=len(t)), 200, 900) * np.exp(-t * 40) * .5, i / 24 / SPEED + dt, .34 * g)
        t = np.arange(int(.26 * SR)) / SR; f = 420 + 120 * (j % 2) + 160 * t / .26; put(sg.sawtooth(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * t / .26) ** 2 * (np.sin(2 * np.pi * 38 * t) > -.2), i / 24 / SPEED + .08, .018)
    for k, at, *_ in CAPS: x, sr = A[k]; x = sg.resample_poly(x, SR // np.gcd(SR, sr), sr // np.gcd(SR, sr)); put(x / np.sqrt((x ** 2).mean()), at, .13 if k != "finally" else .10)
    t = np.arange(int(.5 * SR)) / SR; put(bp(rng.normal(size=len(t)), 700, 2300) * np.sin(np.pi * t / .5) ** 1.5, T1 + .22, .10); a += bp(rng.normal(size=len(a)), 120, 900) * .004; return np.tanh(a[:n] * 2.6) * .70
if __name__ == "__main__":
    n = round((T1 + T2) * FPS); sf.write(W_ + "a.wav", sound(int(n / FPS * SR)), SR)
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1080x1920", "-r", str(FPS), "-i", "-", "-i", W_ + "a.wav", "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv", "-c:v", "libx264", "-crf", "17", "-preset", "fast", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", O], stdin=subprocess.PIPE)
    for i in range(n): p.stdin.write(np.ascontiguousarray(frame(i / FPS)).tobytes())
    p.stdin.close(); assert p.wait() == 0; print(O, n / FPS)
