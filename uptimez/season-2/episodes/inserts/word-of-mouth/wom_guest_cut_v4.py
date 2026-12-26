"""Word of Mouth "Be My Guest", rough cut v4 (Tomas, 24 Dec 19:11: "proceed B"): the new opening moves (he pays Don already; the microphone is the invitation; "For free?!" / "Be my guest."), pauses and Don's minute of talking shorter, no line touched.
    RW=/tmp/rw E02_CUT=... python3 wom_guest_cut_v4.py [out.mp4 | sheet | sound]"""
import sys; ARGS = sys.argv[1:]; sys.argv = sys.argv[:1]
import os, json, math, subprocess, cv2, numpy as np, soundfile as sf, wom_guest_board_v5 as O
F, G, E, B1, B3, C0, N6, S = O.F, O.G, O.E, O.B1, O.B3, O.C0, O.N6, O.S; H, FPS, SR, e3, hit = G.H, 30, 48000, G.e3, G.hit; D2 = os.path.join(H, "voices_guest_v2")
# ---- the times
for k in ("need", "found", "guest"): G.VO.pop(k), G.J.pop(k), G.L0.pop(k)
J2 = json.load(open(D2 + "/lips.json")); G.J.update(J2); G.VO.update({k: sf.read("%s/%s.wav" % (D2, k))[0].astype(np.float32) for k in J2})
NEW = [("flip", [], 27), ("need", [(2, "need")], 2), ("payhim", [(3, "payhim")], 3), ("count", [], 13), ("eye", [], 16), ("podcast", [(5, "podcast")], 5), ("free", [(2, "free")], 2), ("guest", [(3, "guest")], 13)]
TAIL = {"mont": 36, "smear": 27, "gasp": 15, "think": 16, "another": 10, "double": 11}; LEAD = {"call": 2, "tell": 6, "who": 2, "double": 4}; SH = NEW + [(n, [(LEAD.get(n, l[0][0]), l[0][1])] + l[1:] if l else l, TAIL.get(n, t)) for n, l, t in G.SH if n not in ("flip", "need", "ben", "guest")]
G.T.clear(); G.L0.clear(); N = 0
for n, ls, tail in SH:
    t = N
    for p, k in ls: t += p; G.L0[k] = t; t += round(G.ln(k) * FPS)
    G.T[n] = (N, t + tail - N); N = t + tail
[G.VO.pop(k) for k in list(G.VO) if k not in G.L0]
F.POP = 51; F.FS = [(0, "point"), (17, "low"), (F.PR + 5, "high"), (F.PR + 14, "low"), (F.POP, "point")]; G.T["fee"] = (G.T["fee"][0], 67); F.N = G.N = N = sum(G.T["fee"]); T, L0, wd, on, shape, loud = G.T, G.L0, G.wd, G.on, G.shape, G.loud
G.PAY[:] = [L0["paying"], wd("paying")[1]]; F.MS = [(0, "calm"), (7, "point"), (12, "low"), (17, "high"), (21, "point"), (25, "low"), (28, "point"), (31, "low"), (34, "point")]
def mont(g):
    i = min(2, g // 12); a, b = G.MONT[i]; p = int(round((a + (b - a) * (g - 12 * i) / 11.) / 100.)) * 100; pose, ln, sq = F.act(F.MS, g); G.vale("vale_phone" if g >= 24 else "vale", smk=2 if g < 24 else 0); G.don(pose, F.GAB[(g // 2) % 12], lean=ln, sq=sq)
    return G.crop(G.meter(G.STU(dx=F.Q.PX.get(pose, 0)), p, z=1.05 if g % 3 == 0 else 1.), *(S.TWO, (60, 555, 900), S.TWO)[i])


F.mont = mont
# ---- Vale with the microphone: his mouth on his library head
_m = {}
def mic(code):
    k = {"": "", "M": "", "A": "open", "O": "open"}.get(code, "mid")
    if k not in _m:
        v = O.quiet()
        if k:
            m = np.zeros((1024, 1024), bool); m[396:458, 446:584] = True; m &= ~O.micmask(); src = O.vale(*O.POSE["mic"]); v[m] = np.median(src[380:394, 470:560].reshape(-1, 4), 0); r = B1.who("vale_" + k)[0]; sk = np.median(r[366:374, 470:560, :3].reshape(-1, 3), 0); z = (np.abs(r[..., :3].astype(int) - sk).max(2) > 40).astype(np.uint8); z[:374] = 0; z[456:] = 0; z[:, :452] = 0; z[:, 580:] = 0
            n, lb, st, _ = cv2.connectedComponentsWithStats(z); q = (lb == 1 + st[1:, 4].argmax()).astype(np.uint8); c, _ = cv2.findContours(q, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); q = cv2.drawContours(q * 0, c, -1, 255, -1); al = cv2.GaussianBlur(q, (0, 0), .7)[..., None] / 255. * (~O.micmask())[..., None]; v[..., :3] = v[..., :3] * (1 - al) + r[..., :3] * al
        _m[k] = v
    return _m[k]


def stand(v, over=False, lean=0., sq=0.): return O.kiosk(G.sway(v, lean, sq - G.breath(0)), over)
# ---- Benny as a layer on his kiosk: he leans and gives, the kiosk stands
_b = {}; CAM = (195, 425, 700)
def benny(body, face, lean=0., sq=0., stk=0.):
    if (body, face) not in _b:
        O.N6.STK[0] = 0; put, hold = N6.put, []; N6.put = lambda p, r, x, y: hold.append((r, x, y))
        try: O.benny(body, face, cam=CAM)
        finally: N6.put = put
        z = 1080 / (CAM[2] * O.Qz); L = np.zeros((1920, 1080, 4), np.uint8)
        for r, x, y in hold:
            q = cv2.warpAffine(r, np.float32([[z, 0, (x - CAM[0] * O.Qz) * z], [0, z, (y - CAM[1] * O.Qz) * z]]), (1080, 1920), flags=cv2.INTER_AREA if z < 1 else cv2.INTER_CUBIC); a = q[..., 3:] / 255.; al = L[..., 3:] / 255.; oa = a + al * (1 - a); L[..., :3] = np.where(oa > 0, (q[..., :3] * a + L[..., :3] * al * (1 - a)) / np.maximum(oa, 1e-6), 0); L[..., 3:] = oa * 255
        _b[(body, face)] = L
    L = _b[(body, face)]; y0 = int((N6.FY - CAM[1]) * 1080 / CAM[2]); k = lean / 600.; L = cv2.warpAffine(L, np.float32([[1, -k, k * y0], [0, 1 - sq, sq * y0]]), (1080, 1920), flags=cv2.INTER_LINEAR); L[y0:, :, 3] = 0; a = L[..., 3:] / 255.
    if "bg" not in _b:
        p = cv2.resize(cv2.imread(N6.SET + "bagel_kiosk_gemini_picked.jpg"), (1449, 2576), interpolation=cv2.INTER_CUBIC); _b["bg"] = C0.crop(p, *[int(v * O.Qz) for v in CAM])
    im = (_b["bg"] * (1 - a) + L[..., :3] * a).astype(np.uint8); z = 1080 / CAM[2]

    def st(c):
        c.save(); c.translate((515 - CAM[0]) * z, 260 + (N6.CAM[1] - CAM[1]) * z); c.rotate(-.13 + stk); G.V.rr(c, -122, -52, 244, 104, 52); G.V.fs(c, (.16, .62, .60), 8); N6.txt(c, "FIND", 0, 24, 68, (1, 1, 1)); c.restore()
    return N6.paint(im, st)


spring = lambda g, a, n=4.2: a * math.exp(-g / n) * math.cos(g * .78)
def opening(n, f, g):
    if n == "need":
        c = shape("need", f); w = wd("need"); G.vale("vale", G.vm(c), sq=.016 * loud("need", f), lean=-10 * hit(f, [w[0]]) + 8 * hit(f, [w[-1]]), shut=F.blink(g, 26)); G.don("point", ring=1, shut=F.blink(g, 12)); return G.line("need", B3.kiosk("@v", "@d"), f, "Benny, you need an ad.", G.ks("n4"))
    if n == "payhim":                                               # the finger is out before the word; the jab is on "him"
        c = shape("payhim", f); w = wd("payhim"); u = f - w[-1]; up = f >= w[-1] - 2; ln = (spring(f - w[-1] + 2, 26) if up else spring(g, 14)) - (20 * hit(f, [w[-1]], 5.)) - 6 * hit(f, w[1:3]); im = benny("point" if up else "stop", {"": 1, "M": 1, "A": 11, "O": 11, "E": 10}.get(c, 11), ln, .02 * hit(f, w), .20 * math.exp(-u / 6.) * math.sin(u * 1.1) if u > 0 else 0); return O.bsay("4", im, "Mr. Vale, I already paid Don!") if on("payhim", f) else im
    if n == "count": return benny("money", 10 if g < 5 else 9, spring(g, -14), -.03 * math.exp(-g / 3.) + .018 * hit(g, [4, 10], 3.))
    if n == "eye":                                                  # he looks at Benny still; then the hand is at the chin and the eyes are on Don
        G.don("point", ring=1, shut=F.blink(g, 13), lean=5 * math.sin(g / 5.)); v = B1.who("vale_turned")[0] if g < 4 else O.vale(*O.POSE["think"]); return C0.crop(stand(v, False, 12 * e3(g / 3.) if g < 4 else 12 + spring(g - 4, -26), -.03 * hit(g, [4], 4.)), *E.KSK)
    if n == "podcast":
        w = wd("podcast"); c = shape("podcast", f) if g >= 4 else ""; r = f - w[-1]; G.don("point", ring=1, shut=F.blink(g, 9), lean=(-9 * hit(f, [w[0] + 5], 5.)) if r < 4 else spring(r - 4, -22) - 6, sq=0 if r < 4 else -.03 * math.exp(-(r - 4) / 5.)); im = stand(mic(c), True, spring(g, -30) + 8 * hit(f, [w[-1]]), spring(g, -.03) + .014 * loud("podcast", f)); return O.msay("5", im, "Don, come on my podcast.") if on("podcast", f) else C0.crop(im, *E.KSK)
    if n == "free":
        c = shape("free", f); w = wd("free"); G.don("calm", c or ("E" if g < 4 else ""), ring=1, lean=-16 + spring(g, 18) - 10 * hit(f, [w[-1]]), sq=-.045 * hit(f, w, 5.)); im = stand(mic(""), True); return S.ksay("96", im, "For free?!", "calm") if on("free", f) else C0.crop(im, *E.KSK)
    w = wd("guest"); end = L0["guest"] + round(G.ln("guest") * FPS); done = f >= end; q = f - end; G.don("calm", ring=1, shut=F.blink(g, 20), lean=6 * math.sin(g / 6.)); im = stand(O.sly_mic() if done else mic(shape("guest", f)), True, (10 + spring(q, 16)) if done else 10 * e3((f - w[1]) / 8.), .02 * math.exp(-q / 3.) if done else .014 * loud("guest", f)); return O.msay("7", im, "Be my guest.") if on("guest", f, 9) else C0.crop(im, *E.KSK)


OPEN = ("need", "payhim", "count", "eye", "podcast", "free", "guest")
def frame(f):
    n = [k for k in T if T[k][0] <= f < T[k][0] + T[k][1]][0]
    if n not in OPEN: return F.frame(f)
    g = f - T[n][0]; g -= g % 2; f2 = T[n][0] + g; G.CAMF[0] = f; G.NOW[0] = f2; G.LIFE[0] = .011 * e3((f - 20) / 20.); return opening(n, f2, g)


def mix():
    a = G.mix(); r = np.random.default_rng(3); tt = lambda d: np.arange(int(d * SR)) / SR; t0 = lambda k: T[k][0]

    def at(f, x, g): i = int(f / FPS * SR); a[i:i + len(x)] += (g * x[:len(a) - i]).astype(np.float32)
    def swish(f, g=.12): x = tt(.13); at(f, np.convolve(r.normal(0, 1, len(x)), np.ones(9) / 9, "same") * np.sin(np.pi * x / .13) ** 2, g)
    def coin(f, hz, g=.07): x = tt(.22); at(f, (np.sin(2 * np.pi * hz * x) + .6 * np.sin(2 * np.pi * hz * 1.52 * x)) * np.exp(-x * 22), g)
    swish(t0("payhim")); swish(wd("payhim")[-1] - 1, .16); coin(t0("count") + 3, 3300); coin(t0("count") + 9, 3900); coin(t0("count") + 11, 3500, .05); swish(t0("eye") + 3); swish(t0("podcast"))
    x = tt(.10); at(t0("podcast") + 3, np.sin(2 * np.pi * 130 * x) * np.exp(-x * 45), .34); x = tt(.5); at(L0["guest"] + round(G.ln("guest") * FPS), (np.sin(2 * np.pi * 1865 * x) + .4 * np.sin(2 * np.pi * 2797 * x)) * np.exp(-x * 9), .05)      # the hand taps the microphone; a glint on the smile
    return a


if __name__ == "__main__":
    print("%.2f s" % (N / FPS), {k: round(v[0] / FPS, 2) for k, v in T.items()}); bad = lambda: [(k, v[1]) for k, v in C0.BUB.items() if v[1] is None or v[1][0] < 18 or v[1][2] > 522 or v[1][3] > 720]
    if ARGS and ARGS[0] == "sheet":
        p = [T[n][0] + int(T[n][1] * u) for n in OPEN for u in (.03, .25, .5, .7, .95)] + [T["mont"][0] + q for q in (3, 14, 20, 27, 35)] + [T["fee"][0] + q for q in (30, 40, 52, 58, 66)]; P = []
        for f in p:
            i = cv2.resize(frame(f), (252, 448), interpolation=cv2.INTER_AREA); cv2.putText(i, "%.2f" % (f / 30.), (4, 16), 0, .5, (255, 255, 255), 3); cv2.putText(i, "%.2f" % (f / 30.), (4, 16), 0, .5, (0, 0, 0), 1); P.append(i)
        P += [np.full_like(P[0], 255)] * (-len(P) % 10); cv2.imwrite("/tmp/rv/g4.png", np.vstack([np.hstack(P[k:k + 10]) for k in range(0, len(P), 10)])); print("bubbles", bad()); sys.exit()
    w = "/tmp/guest4.wav"; sf.write(w, mix(), SR); out = ARGS[0] if ARGS else "/tmp/Be_My_Guest_juodrastis.mp4"
    if out == "sound": sys.exit()
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1080x1920", "-r", "30", "-i", "-", "-i", w, "-af", "loudnorm=I=-14.5:TP=-1.8:LRA=11,aresample=48000", "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    for f in range(N): p.stdin.write(np.ascontiguousarray(frame(f)).tobytes())
    p.stdin.close(); p.wait(); print("bubbles", bad())
