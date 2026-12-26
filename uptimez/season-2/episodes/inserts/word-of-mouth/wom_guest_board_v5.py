"""Be My Guest: the opening played, not only said (Tomas, 24 Dec 18:57: it is unclear that Vale invites Don to his podcast and that Benny is already Don's client).
Bodies from characters/new_faces_library (Gemini, his): Vale with the microphone, thinking; Benny pointing, counting money.
    RW=/tmp/rw E02_CUT=... python3 wom_guest_board_v5.py -> /tmp/Be_My_Guest_pradzia.png"""
import sys, cv2, numpy as np, wom_guest_cut_v3 as F, wom_guest_board_v4 as R
from PIL import Image, ImageDraw
G, S, E, B3, B1, C0, N6 = F.G, F.S, F.E, F.B3, F.B1, F.C0, F.N6; LIB = N6.S2 + "characters/new_faces_library/"
def cell(sheet, cols, rows, i, bar=0):
    im = cv2.imread(LIB + sheet); h, w = im.shape[0] / rows, im.shape[1] / cols; r, c = divmod(i, cols); m = 7; o = im[int(r * h) + m:int((r + 1) * h) - m, int(c * w) + m:int((c + 1) * w) - m].copy()
    if bar: o[:52, :56] = o[60:62, 60:62].mean((0, 1))             # the cell's number
    return o


def alpha(o, tol=9):
    """the plain wall round the figure goes, whatever is closed by an outline stays."""
    H, W = o.shape[:2]; b = cv2.GaussianBlur(o, (0, 0), 1).astype(int); bg = np.median(np.r_[b[:20].reshape(-1, 3), b[:, :8].reshape(-1, 3)], 0); wall = ((np.abs(b - bg).max(2) < tol + 8) & (o.min(2) > 150)).astype(np.uint8)
    n, lb, st, _ = cv2.connectedComponentsWithStats(wall, connectivity=4); keep = set(np.r_[lb[0], lb[:, 0], lb[:, -1]]) - {0}; m = ~np.isin(lb, list(keep))
    m = m.astype(np.uint8); n, lb, st, _ = cv2.connectedComponentsWithStats(m); m = (lb == 1 + st[1:, 4].argmax()).astype(np.uint8); m = cv2.erode(m, np.ones((5, 5), np.uint8)); return np.dstack([o, cv2.GaussianBlur(m * 255, (0, 0), .8)])


_v = {}
SC, CUT, EYE = 1.40, 108, {7: (314, 163.3), 3: (315.8, 160.8)}                # scale; above this row the cell's border; the middle between his eyes in the cell
def vale(sheet, cols, rows, i, bar=0):
    """a library body as this film's 1024 cell: its eyes on our eyes, so our mouths and lids fit."""
    k = (sheet, i)
    if k not in _v:
        a = alpha(cell(sheet, cols, rows, i, bar)); s, (ex, ey) = SC, EYE[i]; o = cv2.warpAffine(a, np.float32([[s, 0, 511.5 - s * ex], [0, s, 322.5 - s * ey]]), (1024, 1024), flags=cv2.INTER_CUBIC); o[:CUT] = 0; x = np.nonzero(o[CUT + 1, :, 3] > 128)[0]; cap = np.zeros((1024, 1024), np.uint8); cv2.ellipse(cap, (int(x.mean()), CUT + 1), (int(np.ptp(x) / 2), 11), 0, 180, 360, 255, -1, cv2.LINE_AA); z = cap[:CUT + 1]; o[:CUT + 1][z > 0, :3] = o[CUT + 3, int(x[0]) + 6, :3]; o[:CUT + 1, :, 3] = np.maximum(o[:CUT + 1, :, 3], z); _v[k] = o
    return _v[k]


POSE = {"mic": ("bodies_v2/vale_01-08.jpg", 4, 2, 7, 1), "think": ("bodies_v2/vale_01-08.jpg", 4, 2, 3, 1)}
def patch(b, m=None, smirk=0):
    b = b.copy()
    if m: b = G.PH.patch(b, B1.who("vale_" + m)[0], G.PH.MOUTH)
    return b


def kiosk(v, over=False):
    """v: a 1024 cell; over: his hand passes in front of Don."""
    t = B1.who("vale_open")[2]; G.DYN["v"] = (v, np.zeros((1024, 1024, 4), np.uint8), t); im = B3.kiosk("@v", "@d")
    if over: N = im.copy(); G.V.blit(N, v[:t], int(B3.XL - 512), B3.KE - t); im = N
    return im


# ---- Benny: the library's body behind his counter (Gemini, his), his face from the library as in E04
UP = {"money": 452, "point": 436, "stop": 440}; SHEET = {"stop": "bodies/benny_D_basic.jpg"}
BB = {"stop": (9, (247, 210)), "money": (5, (237.5, 214)), "point": (15, (250, 208))}     # cell of bodies/benny_E_moods; the middle between his eyes there
Qz, BS = N6.Q, .645                                                 # E04's plate; one library head in the body's own pixels
def benny(body, face, cam=(195, 425, 700), bx=640, k=1.62):
    """k: the body's size on the plate; the counter hides the rest."""
    i, (ex, ey) = BB[body]; a = alpha(cell(SHEET.get(body, "bodies/benny_E_moods.jpg"), 4, 4, i)); x0, y0, x1, y1 = {"money": (252, 340, 296, 378), "point": (232, 344, 292, 412), "stop": (232, 330, 296, 412)}[body]; z = a[y0:y1, x0:x1, :3]; hs = cv2.cvtColor(z, cv2.COLOR_BGR2HSV); m = ((hs[..., 1] < 14) & (hs[..., 2] > 236)).astype(np.uint8)
    m = cv2.dilate(m, np.ones((5, 5), np.uint8)).astype(bool) & (hs[..., 2] > 225) & ((hs[..., 0] < 34) | (hs[..., 1] < 14)); z[m] = np.median(a[300:330, 225:260, :3].reshape(-1, 3), 0)      # no hand print on his apron in E04
    if face: a[:266, 160:] = 0                                       # his painted head goes, the library head comes
    s = k * Qz; big = cv2.resize(a, None, fx=s, fy=s, interpolation=cv2.INTER_CUBIC); p = cv2.resize(cv2.imread(N6.SET + "bagel_kiosk_gemini_picked.jpg"), (1449, 2576), interpolation=cv2.INTER_CUBIC); fy = int(N6.FY * Qz); x = int(bx * Qz - ex * s); y = fy - int(UP[body] * s)
    big = big[:fy - y]; N6.put(p, big, x, y); 
    if face: h = cv2.imread(LIB + "benny/%02d.png" % face, -1); kk = BS * s; N6.put(p, cv2.resize(h, None, fx=kk, fy=kk, interpolation=cv2.INTER_CUBIC), int(x + ex * s - 160 * kk), int(y + ey * s - 186 * kk))
    o = C0.crop(p, *[int(v * Qz) for v in cam]); z = 1080 / cam[2]

    def st_(c):
        c.save(); c.translate(((420 + 85 * 0) - cam[0] + 95) * z, 200 + (N6.CAM[1] - cam[1]) * z + 60); c.rotate(-.13); G.V.rr(c, -122, -52, 244, 104, 52); G.V.fs(c, (.16, .62, .60), 8); N6.txt(c, "FIND", 0, 24, 68, (1, 1, 1)); c.restore()
    return N6.paint(o, st_)


def bsay(n, im, text, x=344, y=(250, 318, 352)):
    return C0.bubble("b9" + n, im, text, (x, y[0], 80), (x, y[1]), (x, y[2]))


def msay(n, im, text, x=182):
    """the box under the hand with the microphone: the microphone is the invitation, nothing covers it."""
    return C0.bubble("m9" + n, C0.crop(im, *E.KSK), text, (132, 300, 95), (164, 372), (x, 492))


def micmask():
    m = np.zeros((1024, 1024), np.uint8); cv2.ellipse(m, (459, 499), (39, 41), 0, 0, 360, 255, -1); m[497:, 380:530] = 255; return m > 0


def sly_mic():
    """the microphone still in his hand, the sly face on (library 01), laid on this body's own outline."""
    v = vale(*POSE["mic"]).copy(); f = cv2.imread(LIB + "vale/01.png", -1); ys, xs = np.nonzero(f[..., 3] > 128); f = f[ys.min():ys.max() + 1, xs.min():xs.max() + 1]; mm = micmask()
    x = np.nonzero(v[330, :, 3] > 128)[0]; x = x[(x > 300) & (x < 720)]; top = np.nonzero(v[:, 512, 3] > 128)[0][0]; w = x.max() - x.min() + 1; h = 486 - top; q = cv2.resize(f, (int(w), int(h)), interpolation=cv2.INTER_AREA if w < f.shape[1] else cv2.INTER_CUBIC); sk = lambda z: np.median(z[(z[..., 3] > 250) & (z[..., 2] > 215) & (z[..., 0] > 130) & (z[..., 0] < 215)][:, :3].astype(float), 0); g = sk(v[250:380, 400:620]) / sk(q); m = q[..., :3].max(2) > 90; t = q[..., :3].astype(float); t[m] *= g; q[..., :3] = np.clip(t, 0, 255)
    keep = v.copy(); v[:444, 300:720] = 0; a = q[..., 3:] / 255.; P = v[top:top + h, x.min():x.min() + w]; pa = P[..., 3:] / 255.; P[..., :3] = q[..., :3] * a + P[..., :3] * (1 - a); P[..., 3] = np.maximum(q[..., 3], P[..., 3]); v[mm] = keep[mm]; return v


def quiet():
    """he listens: the same body, mouth shut."""
    v = vale(*POSE["mic"]).copy(); r = vale(*POSE["think"]); m = np.zeros((1024, 1024), bool); m[396:458, 446:584] = True; m &= ~micmask(); v[m] = np.median(v[380:394, 470:560].reshape(-1, 4), 0); z = (r[..., :3].max(2) < 110) & m; z[:408] = 0; z[438:] = 0; z[:, :482] = 0; z[:, 566:] = 0; v[z] = r[z]; return v


def still(n):
    if n == 0: G.don("point", ring=1); return S.ksay("91", kiosk(B1.who("vale_open")[0]), "Benny, you need an ad.")
    if n == 1: return bsay("2", benny("point", 11), "I already pay him!")
    if n == 2: return benny("money", 9)
    if n == 3: G.don("point", ring=1); return C0.crop(kiosk(vale(*POSE["think"])), *E.KSK)
    if n == 4: G.don("point", ring=1); return msay("5", kiosk(vale(*POSE["mic"]), True), "Come on my podcast.")
    if n == 5: G.don("calm", "A", ring=1, lean=-16); return S.ksay("96", kiosk(quiet(), True), "For free?!", "calm")
    G.don("calm", ring=1); return msay("7", kiosk(sly_mic(), True), "Be my guest.")


CAP = [("Vale siūlo reklamą", "Benny vardas pasakytas."), ("Benny jau turi Doną", "Rodo į jį pirštu."), ("...ir jam moka", "Skaičiuoja pinigus, mirkteli."), ("Vale supranta", "Žvilgsnis į Doną. Be žodžių."), ("Kvietimas", "Mikrofonas jau rankoje."), ("Donas nudžiunga", "Jis klausia, ar nemokamai."), ("„Be my guest.“", "Skamba kaip „žinoma“. Bus 100 $ už žodį.")]
if __name__ == "__main__":
    import sys, subprocess, soundfile as sf
    P = [still(n) for n in range(7)]; print([(k, v[1]) for k, v in C0.BUB.items() if "9" in k[-3:]]); f = N6.A.f; w = 500; h = 889
    g = Image.new("RGB", (4 * (w + 24) + 24, 2 * (h + 110) + 24), "white"); d = ImageDraw.Draw(g)
    for i, im in enumerate(P):
        x, y = 24 + (i % 4) * (w + 24), 24 + (i // 4) * (h + 110); g.paste(Image.fromarray(cv2.resize(im, (w, h), interpolation=cv2.INTER_AREA)[..., ::-1]), (x, y)); d.text((x, y + h + 8), "%d. %s" % (i + 1, CAP[i][0]), font=f(27), fill=(20, 20, 20)); d.text((x, y + h + 48), CAP[i][1], font=f(22, False), fill=(90, 90, 90))
    [cv2.imwrite("/tmp/rv/st%d.png" % i, im) for i, im in enumerate(P)]; g.save("/tmp/Be_My_Guest_nauja_pradzia.png")
    # a sound sketch of the opening: the stills, his flip from the film, the acted lines
    SR = 48000; VO = {k: sf.read(F.G.H + "/voices_guest_v2/%s.wav" % k)[0].astype(np.float32) for k in ("need", "payhim", "podcast", "free", "guest")}; d = lambda k: len(VO[k]) / SR
    T = [(0, "need", .06, d("need") + .16), (1, "payhim", .10, d("payhim") + .16), (2, None, 0, .60), (3, None, 0, .75), (4, "podcast", .22, d("podcast") + .34), (5, "free", .06, d("free") + .16), (6, "guest", .30, d("guest") + .75)]; t = 27 / 30.; fr = [F.frame(i) for i in range(27)]; a = np.zeros(int(16 * SR), np.float32); fx = F.G.mix()[:int(.9 * SR)]; a[:len(fx)] = fx
    for n, k, o, l in T:
        m = int(round(l * 30)); fr += [P[n]] * m
        if k: i = int((t + o) * SR); a[i:i + len(VO[k])] += VO[k]
        t += m / 30.
    fr += [F.frame(q) for q in range(F.T["call"][0], F.T["call"][0] + F.T["call"][1])]; c = F.G.mix(); q0, q1 = [int(v / 30 * SR) for v in (F.T["call"][0], F.T["call"][0] + F.T["call"][1])]; i = int(t * SR); a[i:i + q1 - q0] += c[q0:q1]; a = a[:int(len(fr) / 30 * SR)]; sf.write("/tmp/rv/op.wav", a, SR); print("opening %.2f s, call from %.2f" % (len(fr) / 30, t))
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1080x1920", "-r", "30", "-i", "-", "-i", "/tmp/rv/op.wav", "-af", "loudnorm=I=-15:TP=-1.8:LRA=11,aresample=48000", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", "/tmp/Be_My_Guest_pradzios_eskizas.mp4"], stdin=subprocess.PIPE)
    for im in fr: p.stdin.write(np.ascontiguousarray(im).tobytes())
    p.stdin.close(); p.wait()
