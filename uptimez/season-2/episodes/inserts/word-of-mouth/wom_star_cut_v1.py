"""Word of Mouth "A star for you", rough cut v1 (Tomas, 23 Dec 18:17: "darom", the new ending, a calm "Obviously.", "I'll return the favor.", and Ruby says that her show goes on air). Board v3; all from finished assets, no credits.
    RW=/tmp/rw E02_CUT=... python3 wom_star_cut_v1.py [out.mp4 | stills]"""
import os, sys, math, json, subprocess, cv2, numpy as np, soundfile as sf
ARGS = sys.argv[1:]; sys.argv = sys.argv[:1]; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import wom_00_cut_v5 as C, wom_cain_ad_v5 as B, wom_star_board_v3 as BD, wom_star_voices as VO
A, sg = B.A, B.V.sg; AT, S5, AN = dict(B.V.T), B.SAY, B.V.N; FPS, SR, W, HH = 30, 48000, 1080, 1920; ST, edit, glow, INK = BD.ST, BD.edit, BD.glow, A.INK; LIPS = json.load(open(os.path.join(H, "voices_star", "lips.json"))); LN = {n: sf.read(os.path.join(H, "voices_star", n + ".wav"))[0].astype(np.float32) for n in VO.L}; ln = lambda n: len(LN[n]) / SR
#      id, seconds before the line, line, seconds after (or the shot's length)
SH = [("ad1", AT["1"][1] / 30, None, 0), ("cut", 1.0, None, 0), ("v1", .12, "star", .05), ("r1", .10, "who", .10), ("look", .80, None, 0), ("v2", .12, "see", .12), ("r2", .10, "favor", .12), ("v3", .26, "obv", .12), ("r3", .27, "air", .33), ("play", .80, None, 0), ("ad2", (AT["6b"][0] - AT["2"][0]) / 30, None, 0), ("pls", (S5["please"] - AT["6b"][0]) / 30 + .95, None, 0), ("btn", .43, None, 0), ("end", 1.45, None, 0)]
T, N = {}, 0
for n, a, l, b in SH:
    d = round((a + (ln(l) if l else 0) + b) * FPS); T[n] = (N, d, l, N + round(a * FPS)); N += d
e3 = lambda u: (lambda q: q * q * (3 - 2 * q))(min(1., max(0., u))); half = S5["meet"] + len(B.V.VO["meet"]) / SR * FPS * .409; hold = lambda f: B.hold(f // 2 * 2, AT["h"][0], half + 6)
TX, TY, TS = 160, 272, 762 / 1080.                                  # where the screen stands on the wall, and its scale (measured)
P1 = hold(AT["1"][1] - 1)[98:547, 60:1140]; P2 = hold(AT["2"][0])[0:514, 444:1680]; P0 = hold(0)[20:469, 800:1880]; HEAD = AT["1"][1] / AN
CAM0, WIDE, TIGHT = (TX + 317 * TS, TY - 64 * TS, 542 * TS), (0, 0, 1080), (92, 118, 930); CAM2 = (160, -24, 762); CAME = (TX + 279 * TS, TY - 6 * TS, 586 * TS)      # crops of the room in which the picture on the screen lies exactly over the ad's full-screen picture
mixc = lambda a, b, u: tuple(p + (q - p) * u for p, q in zip(a, b))
PHB = C.PH.body.copy()


def wrist(deg):
    """the phone hand turned a little about the wrist, so that the three close shots are not one drawing."""
    y, x = np.mgrid[0:1024, 0:1024].astype(np.float32); r = np.sqrt(((x - 716) / 74) ** 2 + ((y - 356) / 120) ** 2); m = np.clip((1.5 - r) / .7, 0, 1); m = m * m * (3 - 2 * m) * np.clip((x - 640) / 26, 0, 1); a = math.radians(deg); return cv2.remap(PHB, x + m * (y - 440) * a, y - m * (x - 716) * a, cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))


WR = {"v1": wrist(0), "v2": wrist(-6), "v3": wrist(5)}
PHONE = [C.PH.patch(PHB, C.SMIRK[i], (440, 384, 592, 466)) for i in range(4)]


def room(scr, body=None, phone=None, cam=WIDE, light=None, **k):
    """the room with `scr` on the screen; phone: he holds it (index of the smirk)."""
    ST.update(dict(run=0., jog=.4, play=False, cut=False, reach=0)); ST.update(k); C.TV.append(scr); C._room.clear(); K = len(C.TV) - 1
    im = C.sit(PHONE[phone], C.PH.hand, C.PH.T, K, x=300) if phone is not None else C.sit(C.flat[0] if body is None else body, C.flat[1], C.flat[2], K); C.TV.pop(); C._room.clear(); ST.update(dict(run=0., jog=.4, play=False, cut=False, reach=0))
    im = glow(im, *light) if light else im; return im if cam == WIDE else C.crop(im, *cam)


WARM = (BD.WARM, BD.WARM, .20); COLD = (BD.BLU, BD.RDD, .34)


def onair(im, lit, f):
    """the lamp on her studio wall; lit, it reddens her side."""
    if lit:
        y, x = np.mgrid[0:HH, 0:W].astype(np.float32); m = (np.exp(-((x - 935) / 420) ** 2 - ((y - 120) / 620) ** 2) * (.26 + .05 * math.sin(f * .9)))[..., None]; im = np.clip(im * (1 - m * .5) + np.float32((40, 30, 235)) * m, 0, 255).astype(np.uint8)

    def fn(c):
        c.rectangle(822, 66, 226, 92); c.set_source_rgb(*((.90, .10, .12) if lit else (.34, .13, .14))); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke(); A.text(c, "ON AIR", 935, 131, 54, (1, .97, .90) if lit else (.60, .42, .40))
    return A.ink(im, fn)


def shape(l, f):
    t = (f - T[[k for k in T if T[k][2] == l][0]][3]) / FPS; return next((c for a, b, c in LIPS[l] if a <= t < b), "")


def end_pic(f):
    p = B.frame(f)[1196:1920]; side = lambda c: np.full((p.shape[0], 330, 3), [int(v * 255) for v in c[::-1]], np.uint8); return np.hstack([side(B.V.BL), p, side(B.V.RD)])


BLINK = C.BLINK
def frame(f):
    n = [k for k in T if T[k][0] <= f < T[k][0] + T[k][1]][0]; t0, d, l, l0 = T[n]; g = f - t0; g2 = g // 2 * 2; said = l and l0 - 2 <= f < l0 + round(ln(l) * FPS) + 5
    if n == "ad1":
        return B.frame(f)
    if n == "ad2":
        return B.frame(AT["2"][0] + g)
    if n == "cut":                                                  # his hand is on CUT: the picture stops, and the camera falls back out of the screen
        return room(edit(P1, HEAD), body=BLINK if g in (17, 18, 19) else None, cam=mixc(CAM0, WIDE, e3((g - 2) / 13.)), light=WARM, cut=g < 9, reach=84 * (1 - e3((g - 11) / 8.)))
    if n == "look":                                                 # the yellow frame closes on her; the corner of his mouth goes up
        u = e3((g - 2) / 9.); q = .16 * (1 - u); return room(edit(P1, HEAD, (.33 - q, .03 - q * .1, .67 + q, .90 + q * .5) if g >= 2 else None), phone=[0, 1, 2, 3][min(3, max(0, (g - 9) // 2))], cam=mixc((60, 90, 980), TIGHT, e3(g / d)), light=WARM)
    if n in ("v1", "v2", "v3"):
        c = shape(l, f); m = {"": "closed", "M": "closed", "A": "open", "O": "open", "E": "mid"}.get(c, "mid"); w = {"v1": 600, "v2": 540, "v3": 480}[n]; C.PH.body = WR[n]; im = C.vale_close(m, {"v1": g in (3, 4, 5), "v2": 4 <= g < 8, "v3": 1 <= g < 6}[n], 0, w); C.PH.body = PHB; return C.bubble("st" + n, im, VO.L[l][0], BD.face(w), (257, BD.at(364, w)), (258, BD.at(384, w))) if said else im
    if n in ("r1", "r2", "r3"):
        c = shape(l, f); deg = {"r1": 4 * e3((g - 1) / 7.), "r2": 4 - 8 * e3((g - 1) / 8.), "r3": -4 * (1 - e3((g - 3) / 5.))}[n]; lit = n == "r3" and g >= 4 and g not in (6,)
        if n == "r1":
            art = "base_" + (c or "X")
        elif n == "r2":
            art = ("onair_" + c) if c else ("base_X" if f < l0 else "onair_X")
        else:                                                       # the lamp: a blink, and the smile of the show snaps on
            art = "base_X" if g < 4 else "base_blink" if g < 7 else "onair_" + (c or "X")
        im = onair(C.ruby(art, deg), lit, f); return C.bubble("st" + n, im, VO.L[l][0], C.RF, C.RM, C.RC) if said else im
    if n == "play":                                                 # the lamp of the table lights, the reels turn, and the camera goes into the screen
        p = g >= 6; r = max(0, g2 - 6) / 26.; return room(edit(P1 if not p else P2, HEAD, play=p), cam=mixc(WIDE, CAM2, e3((g - 9) / (d - 10.))), light=WARM, play=p, run=r, jog=.4 + r * 5)
    if n == "pls":
        im = room(edit(end_pic(AT["6b"][0] + g), .94 + .045 * g / d, play=True), body=BLINK if g in (20, 21, 22, 23) else None, cam=mixc(TIGHT, (100, 132, 900), g / d), light=COLD, play=True, run=g2 / 26., jog=g2 / 6.); q = S5["please"] - AT["6b"][0]; return A.strap(im, "Please.", min(1, (g - q + 3) / 5.), 772) if g >= q - 2 else im
    if n == "btn":
        return BD.insert(room(edit(end_pic(AT["6b"][0] + T["pls"][1] - 1), .985), light=COLD, cut=g >= 6, reach=40 + 44 * e3(g / 5.)))
    s = edit(P1, .985) if g < 27 else edit(P0, .02, play=True)      # the tired face is gone; the smile again; he plays it, and we are in frame 0
    if g < 3:
        o = np.roll(edit(end_pic(AT["6b"][0] + T["pls"][1] - 1), .985), 60 - 40 * g, 1); s = np.where((np.arange(s.shape[0]) // 37 % 3 == g % 3)[:, None, None], o, s).astype(np.uint8)
    p = g >= 27; r = max(0, g2 - 27) / 26.; return room(s, body=C.SMIRK[[0, 1, 2, 3][min(3, max(0, (g - 7) // 3))]], cam=mixc(TIGHT, CAME, e3((g - 30) / (d - 31.))), light=WARM, cut=g < 3, reach=84 * (1 - e3((g - 14) / 9.)), play=p, run=r, jog=.4 + r * 5)


def mix():
    M = B.mix(); a = np.zeros(int(N / FPS * SR) + SR, np.float32); r = np.random.default_rng(4); tt = lambda d: np.arange(int(d * SR)) / SR; bp = lambda x, lo, hi: sg.sosfilt(sg.butter(2, (lo, hi), "band", fs=SR, output="sos"), x).astype(np.float32); F = lambda f: int(f / FPS * SR); nz = lambda x: r.normal(0, 1, len(x)); t0 = lambda k: T[k][0]

    def at(f, x, g=1.):
        i = F(f); x = x[:max(0, len(a) - i)]; a[i:i + len(x)] += (g * x).astype(np.float32)

    def click(f, g=.5):
        x = tt(.07); at(f, np.sin(2 * np.pi * 150 * x) * np.exp(-x * 70) + .8 * bp(nz(x), 1200, 6000) * np.exp(-x * 170), g)

    def reels(f, s, g=.05):                                         # the table's motor
        x = tt(s); sp = np.minimum(1, x * 4); ph = np.cumsum(sp) / SR; at(f, (bp(nz(x), 250, 1500) * (.6 + .4 * np.sin(2 * np.pi * 13 * ph)) * .8 + .25 * np.sin(2 * np.pi * 118 * ph)) * sp * np.minimum(1, (s - x) * 12), g)
    i = F(AT["1"][1]); y = M[:i].copy(); y[-300:] *= np.linspace(1, 0, 300); at(0, y); s = np.linspace(1, .12, int(.42 * SR)); y = np.interp(i + np.cumsum(s), np.arange(len(M)), M) * np.linspace(1, 0, len(s)) ** 1.3; at(t0("cut"), y, .9); click(t0("cut"))      # the tape stops
    y = M[F(AT["2"][0]):F(AT["6b"][0])].copy(); y[:300] *= np.linspace(0, 1, 300); at(t0("ad2"), y); y = M[F(AT["6b"][0]):F(AT["6b"][0] + T["pls"][1])].copy(); y = .55 * y + .75 * bp(y, 250, 5200)[:len(y)]; at(t0("pls"), y)                                           # the last word comes from the screen
    a[:] += bp(r.normal(0, 1, len(a)), 60, 420) * .003
    x = tt(.32); at(t0("cut") + 19, np.sin(2 * np.pi * 425 * x) * np.minimum(1, np.minimum(x, .32 - x) * 60), .08); x = tt(.03); at(t0("v1"), bp(nz(x), 1000, 5000) * np.exp(-x * 160), .35)
    for j in (0, 1):
        x = tt(.05); at(t0("look") + 5 + 5 * j, np.sin(2 * np.pi * (1500 + 500 * j) * x) * np.exp(-x * 60), .10)                                                                            # the frame locks on
    x = tt(.8); at(t0("r3") + 4, (np.sin(2 * np.pi * 2093 * x) + .5 * np.sin(2 * np.pi * 3136 * x)) * np.exp(-x * 7), .07); click(t0("r3") + 4, .22); x = tt(.05); at(t0("r3") + T["r3"][1] - 4, np.sin(2 * np.pi * 170 * x) * np.exp(-x * 90) + bp(nz(x), 800, 4000) * np.exp(-x * 200), .35)
    click(t0("play") + 6, .3); reels(t0("play") + 6, (T["play"][1] - 6) / FPS); reels(t0("pls"), T["pls"][1] / FPS, .03); click(t0("btn") + 6, .75); x = tt(.16); at(t0("end"), bp(nz(x), 900, 7000) * np.exp(-x * 24), .22); click(t0("end") + 27, .3); reels(t0("end") + 27, (T["end"][1] - 27) / FPS)
    a[F(t0("btn") + 6):F(t0("btn") + 6) + 1] *= 1
    for k in T:
        if T[k][2]:
            at(T[k][3], LN[T[k][2]])
    return a[:F(N)]


if __name__ == "__main__":
    print("%.2f s" % (N / FPS), {k: round(v[0] / FPS, 2) for k, v in T.items()})
    if ARGS == ["stills"]:
        q = [T["ad1"][1] - 1, T["cut"][0], T["cut"][0] + 6, T["cut"][0] + 28, T["v1"][3] + 30, T["r1"][3] + 8, T["look"][0] + 5, T["look"][0] + 22, T["v2"][3] + 12, T["r2"][3] + 14, T["v3"][3] + 12, T["r3"][0] + 5, T["r3"][3] + 8, T["play"][0] + 8, T["ad2"][0] - 1, T["ad2"][0], T["pls"][0] + 18, T["btn"][0] + 9, T["end"][0] + 1, T["end"][0] + 20, T["end"][0] + 30, N - 6, N - 1, 0]; P = [cv2.resize(frame(f), (300, 533), interpolation=cv2.INTER_AREA) for f in q]; cv2.imwrite("/tmp/rw/st.png", np.vstack([np.hstack(P[:8]), np.hstack(P[8:16]), np.hstack(P[16:])])); sys.exit()
    w = "/tmp/star1.wav"; sf.write(w, mix(), SR); out = ARGS[0] if ARGS else os.path.join(H, "board", "wom_star_v1.mp4"); G = []
    if out == "sound":
        sys.exit()
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1080x1920", "-r", "30", "-i", "-", "-i", w, "-af", "loudnorm=I=-13.2:TP=-1.8:LRA=9,aresample=48000", "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    for f in range(N):
        p.stdin.write(np.ascontiguousarray(frame(f)).tobytes())
    p.stdin.close(); p.wait()
