"""Dad's investment, the whole draft as a loop: v1's opening, then Jay shaken, Dad's money and coffee, and through his television back to Don. 24 fps, 1080x1920.
python3 wom_puppets_film_v2.py <v1's five arguments> [--only 1,320 | --sound] ; needs /tmp/m/studio_hi (wom_jay_studio_wide.py ... 3.2), /tmp/m/k (clip 56b frames), /tmp/m/shout (wom_jay_shouts.py)"""
import sys, os, subprocess, cv2, numpy as np, soundfile as sf, scipy.signal as sg, multiprocessing as mp
import wom_puppets_draft_v1 as D, wom_puppets_tv_shake as S
P, F, CAN = D.P, D.F, D.CAN; K56, SH = "/tmp/m/k", "/tmp/m/shout/"; HI = 3.2; FPS = 24
X = D.N                                                                                                          # the last frame of the opening; from here r = f - X
CLIP = [(k, 0) for k in range(78, 107)] + [(k, 0) for k in range(130, 159)] + [(k, 1) for k in range(78, 107)] + [(k, 0) for k in range(186, 240)]
SAY = dict(two=5, three=34, four=63, five=94); OUT0, OUT1, FIVE, CUP, GOOD, SIP, DON, IN0, IN1 = 24, 38, 91, 136, 146, 170, 178, 190, 206; N = X + IN1; OPEN = 15
ez = lambda u: (lambda u: u * u * (3 - 2 * u))(min(1., max(0., u)))
def cam(bg, pic, rect, near, foc, t):                                                                            # the camera into the television: t 0 the whole room, 1 the picture alone; what stands nearer leaves faster
    x0, y0, x1, y1 = rect; w, h = x1 - x0, y1 - y0; z = (1920 / h * 1.015) ** t; fx, fy = x0 + foc * w, y0 + h / 2; q = 0 if t == 0 else (1 - 1 / z) / (1 - 1 / (1920 / h * 1.015)); cx, cy = 540 + (fx - 540) * q, 960 + (fy - 960) * q
    M = lambda z, a=1., bx=0., by=0.: np.float32([[z * a, 0, 540 + z * (bx - cx)], [0, z * a, 960 + z * (by - cy)]]); o = cv2.warpAffine(bg, M(z), (1080, 1920), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    a = w / pic.shape[1]; m = np.zeros((1920, 1080), np.uint8); p0 = M(z) @ np.float32([x0, y0, 1]); p1 = M(z) @ np.float32([x1, y1, 1]); X0, Y0, X1, Y1 = [int(round(v)) for v in (*p0, *p1)]; X0, Y0, X1, Y1 = max(0, X0), max(0, Y0), min(1080, X1), min(1920, Y1)
    if z * a < .6: pic = cv2.resize(pic, (w, h), interpolation=cv2.INTER_AREA); a = 1.
    v = cv2.warpAffine(pic, M(z, a, x0, y0), (1080, 1920), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); o[Y0:Y1, X0:X1] = v[Y0:Y1, X0:X1]
    c, al = near; zz = z ** 1.45
    if zz != 1: c, al = [cv2.warpAffine(i, M(zz), (1080, 1920), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE if zz < 1 else cv2.BORDER_CONSTANT) for i in (c, al)]
    al = np.float32(al[..., :1]) / 255; return np.uint8((o * (1 - al) + c).clip(0, 255))
def layers(fn):
    c, a = np.zeros((1920, 1080, 3), np.uint8), np.zeros((1920, 1080, 3), np.uint8); fn(c, lambda i: i); fn(a, lambda i: np.full_like(i, 255)); return c, a
def opening(f):                                                                                                  # v1's frames 1..OPEN again as layers, the camera coming out of Don's picture
    o = np.vstack([D.ROOM[D.UP:], np.repeat(D.ROOM[-1:], D.UP, 0)]); i, _ = D.pic(f); i, a = P.key(i, 1.22); x, y = 533 - int(640 * 1.22), 562; b = a.copy(); b[:, int(505 * 1.22):int(780 * 1.22)] = 0; b[:D.T - y] = 0
    def near(c, w): F.put(c, w(i), a, x, y); c[D.T:] = w(o[D.T:]); F.put(c, w(i), b, x, y)
    return cam(o, D.don(f), D.TV, layers(near), .297, 1 - ez((f - 1) / OPEN))
_l = {}
def dad(what, c, mouth=0):
    L = CAN + "/the-blueprint/rough_work/pic_hands/father_gemini/"
    if (what, c, mouth) in _l: return _l[what, c, mouth]
    if what == "money": g = cv2.imread(L + "money_count_v1/cells/count_%02d.png" % c, -1); g = cv2.resize(g, None, fx=1.3, fy=1.3, interpolation=cv2.INTER_CUBIC); d, a = g[..., :3], np.float32(g[..., 3]) / 255
    else:
        d, a = F.cut(F.cell(L + "library_v1/father_library_C_personal.png", 0, c, m=4), 2.05)
        if mouth:                                                                                                # his own mouth from clip 55b, the same face at 1.4
            s = cv2.warpAffine(D.A(mouth), np.float32([[1.4, 0, 311 - 632 * 1.4], [0, 1.4, 267 - (199 if mouth == 46 else 201) * 1.4 + (2 if mouth == 46 else 3)]]), (d.shape[1], d.shape[0]), flags=cv2.INTER_CUBIC); m = np.zeros(a.shape, np.float32); cv2.ellipse(m, (311, 272), (43, 25), 0, 0, 360, 1, -1); m = cv2.GaussianBlur(m, (0, 0), 2)[..., None]; d = np.uint8(d * (1 - m) + s * m)
    _l[what, c, mouth] = d, a; return d, a
RT = (S.TVX, S.TVY, S.TVX + S.TW, S.TVY + S.TH)
def club(d, a):
    if "r" not in _l:
        r = P.room(); _l["r"] = cv2.warpAffine(r, np.float32([[S.K, 0, 540 - 541 * S.K], [0, S.K, S.TVY - 262 * S.K]]), (1080, 1920), flags=cv2.INTER_CUBIC); t = cv2.resize(r[1366:], None, fx=S.K, fy=S.K, interpolation=cv2.INTER_CUBIC)[:, 189:1269]; b = np.zeros((548, 1080, 3), np.uint8); b[:] = t[-1:]; b[:min(548, len(t))] = t[:548]; _l["t"] = b
    def near(c, w): F.put(c, w(d), a, 540 - d.shape[1] // 2, 1385 - int(np.where(a.max(1) > .5)[0].max())); c[1372:] = w(_l["t"])
    return _l["r"], layers(near)
def ending(r):
    say = [k for k in SAY if r >= SAY[k]]; n = 1 if not say else 2 + len(say) - 1
    if r <= len(CLIP): c, fl = CLIP[r - 1]
    else: u = (r - len(CLIP)) % 30; c, fl = 161 + (u if u < 15 else 30 - u), 0
    s = (r // 4) % 18; s = s if s < 10 else 18 - s
    if r < FIVE or r >= CUP: t = 1 - ez((r - OUT0) / (OUT1 - OUT0)) if r < FIVE else ez((r - IN0) / (IN1 - IN0))
    else: t = 1
    if r < CUP:
        q = (r - 1 - 4) / 29 * 16 + 3; d, a = dad("money", int(q // 1.0) % 16 + 1)
    else:
        g = r - GOOD; m = 40 if 2 <= g < 7 else 46 if 7 <= g < 11 else 0; d, a = dad("cup", 1 if SIP <= r < SIP + 26 else 0, m)
    bg, near = club(d, a)
    if r >= DON:
        p = D.don(1); p = np.uint8(np.clip(p * .35 + 150, 0, 255)) if r == DON else p
        return cam(bg, cv2.resize(p, (1050, 591), interpolation=cv2.INTER_CUBIC), RT, near, .297, t)
    return cam(bg, S.tv(K56, D.JAY, c, n, HI, s, fl), RT, near, (S.TW // 2 + S.DX) / S.TW, t)
def frame(f): return opening(f) if f <= OPEN else D.frame(f) if f <= X else ending(f - X)
def job(f): cv2.imwrite("/tmp/m/out2/%04d.png" % f, frame(f))
LEVEL = ((1, .032), (30, .032), (D.SO - 2, .040), (D.SO, .125), (D.J5 - 3, .125), (D.J5 + 3, .020), (D.J2, .020), (D.J2 + 22, .012), (D.VI - 8, .0), (X, .0), (X + 2, .045), (X + OUT0, .045), (X + OUT1, .028), (X + FIVE - 1, .028),
         (X + FIVE + 1, .045), (X + CUP - 1, .045), (X + CUP + 2, .020), (X + SIP - 4, .020), (X + SIP + 8, .070), (X + DON - 1, .070), (X + DON + 4, .034), (N, .032))          # her song's loudness by the film's frame: loudest while she is on the television, out for "Visit him."
def song(SR, voice):                                                                                              # one running piece of the song, in step with her clip on the television; before she comes on, what follows the film's last frame, so the loop's join is not heard
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", D.SOF, "-ac", "1", "-ar", str(SR), "/tmp/m/_s.wav"], check=True); s, _ = sf.read("/tmp/m/_s.wav"); n = len(voice); on = int((D.SO - 1) / FPS * SR); c0 = int((D.SO - 30) / FPS * SR); i = np.arange(n) - on + c0
    pre = i[-1] + 1 + np.arange(on); j = np.concatenate([pre, i[on:]]); x = s[j]; f = int(.012 * SR); x[on - f:on] *= np.linspace(1, 0, f); x[on:on + f] *= np.linspace(0, 1, f); x = x / np.sqrt((s[SR:20 * SR] ** 2).mean())
    e = np.sqrt(sg.fftconvolve(voice ** 2, np.ones(4800) / 4800, "same").clip(0)); d = 1 - .45 * np.clip(e / .08, 0, 1); d = sg.fftconvolve(np.pad(d, 6000, "edge"), np.hanning(9601) / np.hanning(9601).sum(), "same")[6000:-6000]
    return x * np.interp(np.arange(n) / SR * FPS + 1, [k for k, _ in LEVEL], [v for _, v in LEVEL]) * d
def sound(p):
    SR = 48000; D.SONG = 0; D.sound("/tmp/m/_a.wav"); a, _ = sf.read("/tmp/m/_a.wav"); m = np.zeros(int(N / FPS * SR) + SR); m[:len(a)] = a; bp = lambda x: sg.sosfilt(sg.butter(2, [240, 4800], "band", fs=SR, output="sos"), x)
    nrm = lambda x: x / np.sqrt((x[np.abs(x) > .02] ** 2).mean()) * .16
    def add(q, r, g, tv=0):
        x, s = sf.read(q); x = x if x.ndim == 1 else x.mean(1); x = sg.resample_poly(x, SR, s) if s != SR else x; x = nrm(x); y = bp(x); i = int((X + r - 1) / FPS * SR)
        if tv: u = np.clip((np.arange(len(x)) / SR * FPS + r - OUT0) / (OUT1 - OUT0), 0, 1) if tv == 1 else np.zeros(len(x)); x = x * (1 - u) + y * u * .85
        m[i:i + len(x)] += x[:len(m) - i] * g
    for k in SAY: add(SH + k + ".wav", SAY[k], 1.05, 2 if k == "five" else 1)
    add(D.S2 + "/episodes/inserts/follow-the-money/office/father_rec/takes/good_kokoro_B2.wav", GOOD, 1.); m[:int(N / FPS * SR)] += song(SR, m[:int(N / FPS * SR)]); sf.write(p, np.clip(m[:int(N / FPS * SR)], -.95, .95), SR)
def mux(v, c): sound("/tmp/m/mix2.wav"); subprocess.run(["ffmpeg", "-v", "error", "-y", *v, "-i", "/tmp/m/mix2.wav", "-map", "0:v", "-map", "1:a", *c, "-af", "volume=4dB,alimiter=limit=0.8:level=false", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", D.OUT], check=True)
if __name__ == "__main__" and sys.argv[6:] == ["--sound"]: os.replace(D.OUT, "/tmp/m/_pic.mp4"); mux(["-i", "/tmp/m/_pic.mp4"], ["-c:v", "copy"]); sys.exit()
if __name__ == "__main__":
    os.makedirs("/tmp/m/out2", exist_ok=True); cv2.setNumThreads(1); ks = [int(x) for x in sys.argv[7].split(",")] if len(sys.argv) > 7 else range(1, N + 1); print(N, N / FPS)
    with mp.get_context("fork").Pool(4, maxtasksperchild=40) as p: p.map(job, ks, chunksize=6)
    if len(sys.argv) <= 7:
        mux(["-framerate", "24", "-i", "/tmp/m/out2/%04d.png"], ["-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-vf", "scale=720:-2"])
