"""Dad's investment, the quicker cut with his gestures (Tomas, 30 Dec: "pagreitinti tempa", "truksta gestikuliacijos"): v2's shots on a shorter table; "Visit him." pointed, "Be polite." with the finger.
python3 wom_puppets_film_v3.py <v1's five arguments> [--only 1,320 | --sound]"""
import sys, os, subprocess, cv2, numpy as np, soundfile as sf, scipy.signal as sg, multiprocessing as mp
import wom_puppets_film_v2 as V
D, S, P, F, ez = V.D, V.S, V.P, V.F, V.ez; FPS = 24; LIB = V.CAN + "/the-blueprint/rough_work/pic_hands/father_gemini/library_v1/"
SKIP = 13; ONE, SO, TWO, J5, J2, VI, GU, POL, X = 23, 54, 84, 95, 131, 167, 202, 224, 257                         # X: the last frame before the shaking; from there r = f - X
CLIP = [(k, 0) for k in range(80, 105)] + [(k, 0) for k in range(132, 157)] + [(k, 1) for k in range(80, 105)] + [(k, 0) for k in range(186, 240)]
SAY = dict(two=3, three=28, four=53, five=80); OUT0, OUT1, FIVE, CUP, GOOD, SIP, DON, IN0, IN1 = 19, 32, 78, 116, 124, 145, 150, 157, 173; N = X + IN1
JAY2 = [int(35.55 * FPS) + k for k in range(16)] + [int(36.8 * FPS) + k for k in range(24)]                       # "Two." and "One." without the wait between
TK = S2T = D.S2 + "/episodes/inserts/follow-the-money/office/father_rec/takes/"
LINES = dict(one=(D.S2 + "/ruby-tv/03-dad/voices/d1.wav", ONE, 1.), two=(D.S2 + "/ruby-tv/03-dad/voices/d2.wav", TWO, 1.), visit=(TK + "visit_him_kokoro_B2.wav", VI + 3, 1.16), polite=(TK + "be_polite_kokoro_B2.wav", POL + 1, 1.18), good=(TK + "good_kokoro_B2.wav", X + GOOD, 1.08))
SR = 48000; _w = {}
def wav(q, sp=1.):
    if (q, sp) not in _w: subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", q, "-ac", "1", "-ar", str(SR), "-af", "atempo=%f" % sp, "/tmp/m/_w%d.wav" % os.getpid()], check=True); _w[q, sp] = sf.read("/tmp/m/_w%d.wav" % os.getpid())[0]
    return _w[q, sp]
def lip(name, f):                                                                                                # 0 closed, 46 teeth, 40 open: by the loudness of the line, a shape for two frames
    q, a, sp = LINES[name]; x = wav(q, sp); k = (f - a) // 2 * 2; i = int(k / FPS * SR); w = x[max(0, i):i + 4000]
    if k < 0 or len(w) < 2000: return 0
    e = np.sqrt((w ** 2).mean()) / np.sqrt((x[np.abs(x) > .02] ** 2).mean()); return 40 if e > 1.15 else 46 if e > .3 else 0
def wide(src, pic, f):
    o = np.vstack([D.ROOM[D.UP:], np.repeat(D.ROOM[-1:], D.UP, 0)]); i, a = P.key(D.A(src), 1.22); x, y = 533 - int(640 * 1.22), 562; b = a.copy(); b[:, int(505 * 1.22):int(780 * 1.22)] = 0; b[:D.T - y] = 0
    def near(c, w): F.put(c, w(i), a, x, y); c[D.T:] = w(o[D.T:]); F.put(c, w(i), b, x, y)
    return V.cam(o, pic, D.TV, V.layers(near), .297, 1 - ez((f - 1) / V.OPEN))
_g = {}
def pose(r, c, k, m=0):                                                                                          # a library drawing at scale k; its mouth from clip 55b, laid where this drawing's own mouth is
    if (r, c, k, m) not in _g:
        d, a = F.cut(F.cell(LIB + "father_library_B_gestures.png", r, c, m=4), k)
        if m:
            t, _ = V.dad("cup", 0); t = cv2.resize(t[150:300, 220:400], None, fx=k / 2.05, fy=k / 2.05); q = cv2.matchTemplate(d, t, cv2.TM_SQDIFF); _, _, (x, y), _ = cv2.minMaxLoc(q); u = k / 2.05; mx, my = x + 91 * u, y + 117 * u; z = 1.4 * u
            s = cv2.warpAffine(D.A(m), np.float32([[z, 0, mx - 632 * z], [0, z, my - (199 if m == 46 else 201) * z + 2 * u]]), (d.shape[1], d.shape[0]), flags=cv2.INTER_CUBIC); w = np.zeros(a.shape, np.float32); cv2.ellipse(w, (int(mx), int(my + 5 * u)), (int(43 * u), int(25 * u)), 0, 0, 360, 1, -1); w = cv2.GaussianBlur(w, (0, 0), 3)[..., None]; d = np.uint8(d * (1 - w) + s * w)
        _g[r, c, k, m] = d, a
    return _g[r, c, k, m]
def medium(f, a, b, name):                                                                                       # Dad from the chest up in the booth: the gesture arrives in two drawings, then settles
    if "bg" not in _g:
        q = P.room()[990:1330, 20:211]; q = cv2.GaussianBlur(cv2.resize(q, (1080, 1920), interpolation=cv2.INTER_CUBIC), (0, 0), 3); t = cv2.resize(D.ROOM[1366:], None, fx=1.35, fy=1.35, interpolation=cv2.INTER_CUBIC)[:, 189:1269]; q[1465:] = np.vstack([t, np.repeat(t[-1:], 600, 0)])[:455]; _g["bg"] = q
    g = f - a; o = _g["bg"].copy(); K = 3.55; m = lip(name, f)
    if name == "visit": c, dy = ((1, 1), 0) if g < 3 else ((1, 0), (26, 10, -6, 0)[min(3, g - 3)])
    else: c, dy = ((0, 0), (22, 8)[g]) if g < 2 else ((0, (0, 1)[(g - 2) // 3 % 2 if g < 26 else 0]), 0)
    d, al = pose(*c, K, m); u = max([0] + [np.interp(g - h, (0, 2, 4, 11), (0, 1, .8, 0)) for h in ((3, 19) if name == "visit" else ())])          # he leans in on both words
    if u: k = 1 + .085 * u; d, al = [cv2.resize(i, None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC) for i in (d, al)]; al = al.clip(0, 1)
    x = 540 - d.shape[1] // 2; y = 1475 - int(np.where(al.max(1) > .5)[0].max()) + dy; F.put(o, d, al, x, y); o[1465:] = _g["bg"][1465:]
    z = 1 + .07 * ez(g / (b - a)); return cv2.warpAffine(o, np.float32([[z, 0, 540 * (1 - z)], [0, z, 800 * (1 - z)]]), (1080, 1920), flags=cv2.INTER_CUBIC)
def ending(r):
    say = [k for k in SAY if r >= SAY[k]]; n = max(1, len(say) + 1)
    if r <= len(CLIP): c, fl = CLIP[r - 1]
    else: u = (r - len(CLIP)) % 30; c, fl = 161 + (u if u < 15 else 30 - u), 0
    s = (r // 4) % 18; s = s if s < 10 else 18 - s; t = (1 - ez((r - OUT0) / (OUT1 - OUT0)) if r < FIVE else ez((r - IN0) / (IN1 - IN0))) if r < FIVE or r >= CUP else 1
    if r < CUP: d, a = V.dad("money", int((r - SAY["three"]) / 25 * 16 + 3) % 16 + 1)
    else: d, a = V.dad("cup", 1 if r < GOOD - 3 or r >= SIP else 0, lip("good", X + r) if GOOD <= r < SIP else 0)
    bg, near = V.club(d, a)
    if r >= DON:
        p = D.don(1); p = np.uint8(np.clip(p * .35 + 150, 0, 255)) if r == DON else p; return V.cam(bg, cv2.resize(p, (1050, 591), interpolation=cv2.INTER_CUBIC), V.RT, near, .297, t)
    return V.cam(bg, S.tv(V.K56, D.JAY, c, n, V.HI, s, fl), V.RT, near, (S.TW // 2 + S.DX) / S.TW, t)
def frame(f):
    if f < SO: return wide(f + SKIP, D.don(f + SKIP), f)
    if f < J5: p = D.fit(D.SF[f - SO], 300, 1130); return wide(f + SKIP, np.uint8(np.clip(p * .35 + 150, 0, 255)) if f == SO else p, f)
    if f < J2: k = f - J5; p = D.fit(D.JF[k], 215, 1330); return wide(108 + k if k < 4 else 118 + int(round(9 * (.5 - .5 * np.cos((k - 4) / 16 * 2 * np.pi)))), np.uint8(np.clip(p * .35 + 150, 0, 255)) if k == 0 else p, f)
    if f < VI: k = f - J2; return wide(min(150, 119 + k), D.fit(JT[k], 215, 1330), f)                             # the puppet comes down with the score
    if f < GU: return medium(f, VI, GU, "visit")
    if f < POL: return D.guards(D.NOD - 4 + f - GU)
    if f <= X: return medium(f, POL, X + 1, "polite")
    return ending(f - X)
def job(f): cv2.imwrite("/tmp/m/out3/%04d.png" % f, frame(f))
LEVEL = ((1, .032), (16, .032), (SO - 2, .040), (SO, .125), (J5 - 3, .125), (J5 + 3, .020), (J2, .020), (J2 + 16, .012), (VI - 6, .0), (X, .0), (X + 2, .045), (X + OUT0, .045), (X + OUT1, .028), (X + FIVE - 1, .028),
         (X + FIVE + 1, .045), (X + CUP - 1, .045), (X + CUP + 2, .022), (X + SIP - 3, .022), (X + SIP + 3, .070), (X + DON, .070), (X + DON + 4, .034), (N, .032))
def sound(p):
    L = int(N / FPS * SR); m = np.zeros(L + SR); at = lambda f: int((f - 1) / FPS * SR); bp = lambda x: sg.sosfilt(sg.butter(2, [240, 4800], "band", fs=SR, output="sos"), x); nrm = lambda x: x / np.sqrt((x[np.abs(x) > .02] ** 2).mean()) * .16
    def add(x, f, g): a = at(f); x = x[:len(m) - a]; m[a:a + len(x)] += x * g
    def vid(v, a, n): x = bp(wav(v)[int(a / FPS * SR):int((a + n) / FPS * SR)]); e = np.ones(len(x)); e[:480] = np.linspace(0, 1, 480); e[-960:] = np.linspace(1, 0, 960); return x * e
    add(nrm(vid(D.JAY, D.FIVE, J2 - J5)), J5, .8); r = nrm(np.concatenate([vid(D.JAY, JAY2[0], 16), vid(D.JAY, JAY2[16], VI - J2 - 16)])); add(r, J2, .8)
    for q, f, sp in LINES.values(): add(nrm(wav(q, sp)), f, 1.)
    for k in SAY:
        x = nrm(wav(V.SH + k + ".wav")); u = np.clip((np.arange(len(x)) / SR * FPS + SAY[k] - OUT0) / (OUT1 - OUT0), 0, 1) if k != "five" else 0; add(x * (1 - u) + bp(x) * u * .85, X + SAY[k], 1.05)
    m = m[:L]; s = wav(D.SOF); on = at(SO); i = np.arange(L) - on + int(37 / FPS * SR); x = s[np.concatenate([i[-1] + 1 + np.arange(on), i[on:]])]; f = int(.012 * SR); x[on - f:on] *= np.linspace(1, 0, f); x[on:on + f] *= np.linspace(0, 1, f); x = x / np.sqrt((s[SR:20 * SR] ** 2).mean())      # her song, as in v2
    e = np.sqrt(sg.fftconvolve(m ** 2, np.ones(4800) / 4800, "same").clip(0)); d = 1 - .45 * np.clip(e / .08, 0, 1); d = sg.fftconvolve(np.pad(d, 6000, "edge"), np.hanning(9601) / np.hanning(9601).sum(), "same")[6000:-6000]
    m = m + x * np.interp(np.arange(L) / SR * FPS + 1, [k for k, _ in LEVEL], [v for _, v in LEVEL]) * d; h = np.random.default_rng(3).normal(size=L); h = sg.sosfiltfilt(sg.butter(2, 400, fs=SR, output="sos"), h); m += h / h.std() * .0018      # the room's air: never a digital zero
    sf.write(p, np.clip(m, -.95, .95), SR)
def mux(v, c): sound("/tmp/m/mix3.wav"); subprocess.run(["ffmpeg", "-v", "error", "-y", *v, "-i", "/tmp/m/mix3.wav", "-map", "0:v", "-map", "1:a", *c, "-af", "volume=4.6dB,alimiter=limit=0.8:level=false", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", D.OUT], check=True)
def shots(p): c = cv2.VideoCapture(D.JAY); o = []; [(c.set(1, k), o.append(c.read()[1])) for k in p]; return o
JT = shots(JAY2)
if __name__ == "__main__":
    if sys.argv[6:] == ["--sound"]: os.replace(D.OUT, "/tmp/m/_pic.mp4"); mux(["-i", "/tmp/m/_pic.mp4"], ["-c:v", "copy"]); sys.exit()
    os.makedirs("/tmp/m/out3", exist_ok=True); cv2.setNumThreads(1); ks = [int(x) for x in sys.argv[7].split(",")] if len(sys.argv) > 7 else range(1, N + 1); print(N, N / FPS)
    with mp.get_context("fork").Pool(4, maxtasksperchild=40) as p: p.map(job, ks, chunksize=6)
    if len(sys.argv) <= 7: mux(["-framerate", "24", "-i", "/tmp/m/out3/%04d.png"], ["-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-vf", "scale=720:-2:out_color_matrix=bt709:out_range=tv", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709"])
