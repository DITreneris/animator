"""Dad's investment, the opening, a moving draft: two puppets, the TV answers, Jay's score, the guards. 24 fps, 1080x1920.
python3 wom_puppets_draft_v1.py <clip 55b frames %04d.png> <Sofia's clip.mp4> <DJ Jay 2.mp4> <canon repo> <out.mp4> [--only 40,100]"""
import sys, os, subprocess, glob, cv2, numpy as np, soundfile as sf, scipy.signal as sg, multiprocessing as mp
import wom_puppets_still_v1 as P
F, S2, H = P.F, P.S2, P.H; CL, SOF, JAY, CAN, OUT = sys.argv[1:6]; TV = (152, 112, 930, 550); UP = 150; T = 1372 - UP; FPS = 24
SO, J5, J2, VI, GU, POL, NOD, N = 67, 108, 150, 206, 248, 256, 284, 308                                                     # Sofia on TV, "Five out of five!", "Two. One.", "Visit him.", the guards, "Be polite.", the end
def grab(v, a, n):
    c = cv2.VideoCapture(v); c.set(cv2.CAP_PROP_POS_FRAMES, a); return [c.read()[1] for _ in range(n)]
def fit(c, y0, hh):
    w, h = TV[2] - TV[0], TV[3] - TV[1]; k = h / hh; c = cv2.resize(c[y0:y0 + hh], None, fx=k, fy=k, interpolation=cv2.INTER_AREA)[:h]; s = cv2.GaussianBlur(cv2.resize(c, (w, h)), (0, 0), 28); q = (w - c.shape[1]) // 2; s[:, q:q + c.shape[1]] = c; return s
_o = {}
def don(f):
    n = "stand" if f < 27 or f > 55 else "waveL" if f < 32 or f > 50 else ("wave", "waveR")[(f - 32) // 5 % 2]
    if n not in _o:                                                                                              # the Client and his chair painted out by the wall itself (Tomas, 30 Dec); the waving hand stays
        c = cv2.imread(S2 + "/split/gemini/e01_don_%s_gemini_v1.png" % n)[740:1310, 32:560].astype(np.float32); w = cv2.imread(S2 + "/split/gemini/e01_don_stand_gemini_v1.png")[740:1310, 32:560].astype(np.float32); wall = np.repeat(np.median(w[:, 316:338], 1, keepdims=True), c.shape[1], 1)
        B = dict(stand=((0, 314), (570, 314)), waveL=((0, 352), (186, 352), (194, 356), (206, 361), (213, 368), (222, 371), (236, 369), (250, 365), (262, 360), (272, 354), (280, 346), (290, 341), (300, 338), (320, 332), (342, 325), (355, 319), (570, 318)), wave=((0, 350), (112, 352), (122, 353), (136, 361), (150, 363), (165, 361), (180, 357), (195, 350), (205, 344), (230, 342), (250, 340), (270, 337), (285, 335), (296, 332), (304, 322), (312, 317), (570, 317)), waveR=((0, 352), (207, 352), (216, 351), (224, 355), (236, 358), (242, 362), (252, 363), (262, 360), (275, 354), (285, 348), (296, 341), (305, 333), (318, 326), (335, 320), (355, 314), (570, 312)))[n]
        e = np.interp(np.arange(570), [q[0] for q in B], [q[1] for q in B]) + 28; m = np.clip(np.arange(c.shape[1])[None] - e[:, None], 0, 1)[..., None]; c = c * (1 - m) + wall * m; _o[n] = cv2.resize(np.uint8(c)[50:331, :499], (TV[2] - TV[0], TV[3] - TV[1]), interpolation=cv2.INTER_CUBIC)
    return _o[n]
A = lambda k: cv2.imread(os.path.join(CL, "%04d.png" % k))
def mouth(i, src):                                                                                                # another frame's mouth on this face, laid by the face itself
    s = A(src); t = s[20:165, 520:760]; r = cv2.matchTemplate(i[10:180, 505:775], t, cv2.TM_SQDIFF); _, _, (x, y), _ = cv2.minMaxLoc(r); dx, dy = x + 505 - 520, y + 10 - 20
    m = np.zeros(i.shape[:2], np.float32); cv2.ellipse(m, (632 + dx, 193 + dy), (30, 16), 0, 0, 360, 1, -1); m = cv2.GaussianBlur(m, (0, 0), 2)[..., None]; w = cv2.warpAffine(s, np.float32([[1, 0, dx], [0, 1, dy]]), (i.shape[1], i.shape[0])); return np.uint8(i * (1 - m) + w * m)
def pic(f):                                                                                                       # which picture of Dad
    if f <= VI: return A(f), 0
    k = f - VI; i = A(214 - abs((k % 16) - 8)); s = 46 if 5 <= k < 10 or 16 <= k < 19 else 40 if 10 <= k < 13 or 19 <= k < 23 else 0; return (mouth(i, s) if s else i), 0
def nod(d, a, cx, n):                                                                                             # the series' nod (uptimez/src/rig_nod.py, "standard": the head drops at the neck, the face slides inside it) on the painted guard
    if n <= 0: return d, a
    H_, W_ = a.shape; top, neck, hh = 250, 566, 320; u = hh / (117 * 1.2); dr, fc = 6 * u * n, 9 * u * n; Y, X = np.mgrid[0:H_, 0:W_].astype(np.float32); y = (Y - dr - (top + 185)) / 150; x = (X - cx) / 135
    q = np.clip((1 - np.sqrt(x * x + y * y)) / .3, 0, 1); bump = q * q * (3 - 2 * q); my = np.where((Y < neck + dr) & (np.abs(X - cx) < 172), Y - dr - fc * bump, Y); return cv2.remap(d, X, my, cv2.INTER_CUBIC), cv2.remap(a, X, my, cv2.INTER_LINEAR)
def depth(t):
    e = lambda u: (lambda u: u * u * (3 - 2 * u))(min(1, max(0, u))); return 0 if t <= 0 else e(t / .14) if t < .14 else 1 if t < .24 else 1 - e((t - .24) / .24)
def guards(f):
    b = P.room()[990:1330, 20:211]; b = cv2.GaussianBlur(cv2.resize(b, (1080, 1920), interpolation=cv2.INTER_CUBIC), (0, 0), 3); L = CAN + "/the-blueprint/rough_work/pic_hands/big_men_gemini/library_v1/guard_library_D_basic.png"
    d, a = F.cut(F.cell(L, 0, 1, m=4), 3.4, pockets=True); cx = d.shape[1] // 2 + 7
    for x, fl, t0 in ((-235, 1, NOD), (275, 0, NOD + 5)):
        i, m = nod(d, a, cx, depth((f - t0) / FPS)); i, m = (i[:, ::-1], m[:, ::-1]) if fl else (i, m); F.put(b, i, m, x, 220)
    t = cv2.resize(ROOM[1366:], None, fx=1.35, fy=1.35, interpolation=cv2.INTER_CUBIC)[:, 189:1269]; b[1225:1225 + len(t)] = t[:1920 - 1225]; b[1225 + len(t):] = t[-1:]; return b
def frame(f):
    if f >= GU: return guards(f)
    o = np.vstack([ROOM[UP:], np.repeat(ROOM[-1:], UP, 0)]); tab = o.copy()
    s = don(f) if f < SO else fit(SF[f - SO], 300, 1130) if f < J5 else fit(JF[f - J5], 215, 1330) if f < J2 else fit(JG[min(f - J2, 56)], 215, 1330)
    if f in (SO, J5): s = np.uint8(np.clip(s * .35 + 150, 0, 255))
    o[TV[1]:TV[3], TV[0]:TV[2]] = s; i, _ = pic(f); i, a = P.key(i, 1.22); x, y = 533 - int(640 * 1.22), 562
    F.put(o, i, a, x, y); o[T:] = tab[T:]; b = a.copy(); b[:, int(505 * 1.22):int(780 * 1.22)] = 0; b[:T - y] = 0; F.put(o, i, b, x, y); return o
SONG = 1                                                                                                         # 0: the whole film lays her song itself (wom_puppets_film_v2.py)
def sound(p):
    SR = 48000; m = np.zeros(int(N / FPS * SR) + SR); at = lambda f: int((f - 1) / FPS * SR)
    def rd(q):
        x, r = sf.read(q); x = x if x.ndim == 1 else x.mean(1); x = sg.resample_poly(x, SR, r) if r != SR else x; return x
    def add(x, f, g): a = at(f); x = x[:len(m) - a]; m[a:a + len(x)] += x * g
    bp = lambda x: sg.sosfilt(sg.butter(2, [240, 4800], "band", fs=SR, output="sos"), x)
    def vid(v, a, n):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "%f" % (a / FPS), "-i", v, "-t", "%f" % (n / FPS), "-ac", "1", "-ar", str(SR), "/tmp/m/_v.wav"], check=True); x = bp(rd("/tmp/m/_v.wav")); e = np.ones(len(x)); e[:480] = np.linspace(0, 1, 480); e[-960:] = np.linspace(1, 0, 960); return x * e
    nrm = lambda x: x / np.sqrt((x[np.abs(x) > .02] ** 2).mean()) * .16
    add(vid(SOF, SO - 30, J5 - SO), SO, .30 * SONG); add(nrm(vid(JAY, FIVE, J2 - J5)), J5, .8); add(nrm(vid(JAY, TWO, VI - J2)), J2, .8)
    V = S2 + "/ruby-tv/03-dad/voices/"; R = H + "/../follow-the-money/office/father_rec/takes/"
    for q, f in ((V + "d1.wav", 36), (V + "d2.wav", 97), (R + "visit_him_kokoro_B2.wav", VI + 3), (R + "be_polite_kokoro_B2.wav", POL)): add(nrm(rd(q)), f, 1.0)
    sf.write(p, np.clip(m[:int(N / FPS * SR)], -.95, .95), SR)
def job(f): cv2.imwrite("/tmp/m/out/%04d.png" % f, frame(f), [cv2.IMWRITE_PNG_COMPRESSION, 1])
c = cv2.VideoCapture(JAY); FIVE = 776; ROOM = P.room(); SF = grab(SOF, SO - 30, J5 - SO); TWO = int(35.55 * FPS)
g = grab(JAY, 766, 40); d = [np.abs(g[k + 1].astype(int) - g[k]).mean() for k in range(39)]; FIVE = 766 + int(np.argmax(d)) + 1; JF, JG = grab(JAY, FIVE, J2 - J5), grab(JAY, TWO, VI - J2 + 45)
if __name__ == "__main__":
    os.makedirs("/tmp/m/out", exist_ok=True); cv2.setNumThreads(1); print("Jay's studio from", FIVE / FPS)
    ks = [int(x) for x in sys.argv[7].split(",")] if len(sys.argv) > 7 else range(1, N + 1)
    with mp.get_context("fork").Pool(4, maxtasksperchild=12) as p: p.map(job, ks, chunksize=3)
    if len(sys.argv) <= 7:
        sound("/tmp/m/mix.wav"); subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", "24", "-i", "/tmp/m/out/%04d.png", "-i", "/tmp/m/mix.wav", "-c:v", "libx264", "-af", "volume=4dB,alimiter=limit=0.8:level=false", "-crf", "17", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-vf", "scale=720:-2", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", OUT], check=True)
