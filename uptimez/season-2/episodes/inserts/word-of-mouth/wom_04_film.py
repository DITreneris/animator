"""The Official Photo, the whole film, one camera and one TV (30 Dec, after a cold viewer did not get the story): Ruby says who and what, "That's not me!" (the wig hops), "Clear my name, Vale!",
the painting scene (wom_04_scene, its pauses cut), the wig lands, the bag is Vale's, LIVE, "Mr. Vale?!", "Obviously." -> cut to frame 1, where the strip asks again.
CLIP=/tmp/g python3 wom_04_film.py [--only a,b,c]     24 fps, our voices (wom_04_voices.py), our own synthesised effects"""
import sys, os; ARG2 = sys.argv[1:]; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cv2, numpy as np, soundfile as sf
import cairo
import wom_04_open as O, wom_04_scene as S, wom_04_hop as HP, wom_04_strip as ST, wom_04_bag_clip as BC, wom_04_dive as DV, wom_04_mouths as MT
W, C, P, T, V, V2 = O.W, O.C, O.P, O.T, O.V, O.V2; E = O.E; R = W.RIGHT; e = S.e; FPS = 24; VO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "voices04/%s.wav")
_cut = C.cut
def _ccut(n): return _cut(n) if n < 1000 else MT.cain_shut(_cut(n - 1000)) if n < 2000 else MT.angry(_cut, n)
C.cut = _ccut
line = lambda n: sf.read(VO % n)[0]
RUB = "wom_zoe/ruby_clip/%03d.jpg"
def env(n):
    x = line(n); m = -(-len(x) // 2000); q = np.array([np.sqrt((x[k * 2000:(k + 1) * 2000] ** 2).mean()) for k in range(m)]); return np.clip(q / np.percentile(q, 85), 0, 1)
def opening(img, box):
    """how open a drawn mouth is: the dark and the red inside it."""
    x0, y0, x1, y1 = box; g = img[y0:y1, x0:x1, :3].astype(int); return int(((g[..., 2] < 150) & (g[..., 1] < 62) & (g[..., 2] > g[..., 1] + 8)).sum())
def lips(name, ks, opens):
    """for every film frame of the line a clip frame near the last one whose mouth is as open as the voice is loud."""
    v = env(name); o = np.array([opens[k] for k in ks], float); o = (o - o.min()) / max(1e-6, np.percentile(o, 92) - o.min()); n, m = len(v), len(ks); D = np.full((n, m), 1e9); B = np.zeros((n, m), int); D[0] = np.abs(o - v[0])
    for i in range(1, n):
        for j in range(m):
            for d in (-2, -1, 1, 2, 3):
                p = j - d
                if 0 <= p < m and D[i - 1, p] + .05 * abs(d - 1) < D[i, j]: D[i, j] = D[i - 1, p] + .05 * abs(d - 1); B[i, j] = p
            D[i, j] += abs(o[j] - v[i])
    j = int(D[-1].argmin()); out = [j]
    for i in range(n - 1, 0, -1): j = B[i, j]; out.append(j)
    return [ks[j] for j in out[::-1]]
def back():
    """his back from the photo, the crumbs outside its own dark line taken away."""
    b = V.back().copy(); a = np.uint8(b[..., 3] > 100); c = b[..., :3].astype(int); edge = a - cv2.erode(a, np.ones((37, 37), np.uint8)); sat = ((c[..., 0] > c[..., 2] + 26) & (c[..., 0] < 175)) | ((c[..., 2] > c[..., 1] + 60) & (c[..., 1] < 95)); sat[235:] = False; bad = cv2.dilate(np.uint8(sat & (edge > 0)), np.ones((3, 3), np.uint8)); a[bad > 0] = 0
    m = cv2.morphologyEx(a, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7))); n, l, s, _ = cv2.connectedComponentsWithStats(m); m = np.uint8(l == 1 + s[1:, 4].argmax()); h = cv2.GaussianBlur(np.float32(m), (0, 0), 2.2); m = np.where(np.arange(len(m))[:, None] < 235, h > .5, m > 0); b[..., 3] = cv2.GaussianBlur(np.float32(m), (0, 0), .8) * 255; return b
def lay_back(o, dx=0., a=0., dy=0.):
    d = o[E:].copy(); V.put(o, BACK, 1.45, 205 + dx, E + 235 + dy, a, piv=(735 - 560, 1506 - 990)); o[E:] = d
def inset(o, n):
    x, y, w, h = 80, 400, 290, 470; i = MT.ruby(n); o[y:y + h, x:x + w] = cv2.resize(i[25:1030, 40:660], (w, h), interpolation=cv2.INTER_AREA); cv2.rectangle(o, (x, y), (x + w, y + h), (240, 244, 250), 10); cv2.rectangle(o, (x - 7, y - 7), (x + w + 7, y + h + 7), V.INK, 5)
def opening_v(n):
    """Vale's mouth: everything in the box that is not his skin."""
    g = cv2.imread("/tmp/v54/f/%04d.png" % n)[655:735, 385:495].astype(int); return int((np.abs(g - np.median(g.reshape(-1, 3), 0)).max(1 if g.ndim == 2 else 2) > 70).sum())
_tv, _d = T.vale, {}
def _off(n):
    if n not in _d: _d[n] = S.head(n)
    return _d[n]
def _vale(n, col=None):
    """1000 * n + m: frame n of the clip, only the mouth is frame m's (our voice, his own mouths)."""
    if n < 1000: return _tv(n, col)
    n, m = divmod(n, 1000); f = _tv(n, col).copy(); g = _tv(m); a, b = _off(n), _off(m); g = cv2.warpAffine(g, np.float32([[1, 0, a[0] - b[0]], [0, 1, a[1] - b[1]]]), (g.shape[1], g.shape[0])); w = np.zeros(f.shape[:2], np.float32); cv2.ellipse(w, (int(MO[0] + a[0] - 13), int(MO[1] + a[1])), (62, 28), 0, 0, 360, 1, -1); w = cv2.GaussianBlur(w, (0, 0), 3)[..., None]; return f * (1 - w) + g * w
MO = [0, 0]; T.vale = _vale
def win(o, n, x, y, w, h, cx0, cy0, cw):
    i = MT.ruby(n); ch = int(cw * h / w); o[y:y + h, x:x + w] = cv2.resize(i[cy0:cy0 + ch, cx0:cx0 + cw], (w, h), interpolation=cv2.INTER_AREA); cv2.rectangle(o, (x, y), (x + w, y + h), (240, 244, 250), 10); cv2.rectangle(o, (x - 7, y - 7), (x + w + 7, y + h + 7), V.INK, 5)
GEO = {}
def say(o, name, text, m, r, c=.56, av=()):
    """the box stays where the line began (GEO), only the tail follows."""
    m0 = GEO.setdefault(name, m); h = lambda *q: tuple(v / 2 for v in q); return V.B.bubble(o, name, text, h(m0[0], m0[1] - r, r * 1.7), h(*m0), h(m0[0], m0[1] + r * c), av, now=h(m[0], m[1] + r * c))
def split(n, a, b):
    """the quietest frame of a line between two of its frames."""
    return a + int(env(n)[a:b].argmin())
def times():
    n = lambda k: len(env(k)); q = {}; q["r1"] = 4; q["r1m"] = q["r1"] + split("ruby_pol", 15, 24); q["r1e"] = q["r1"] + n("ruby_pol"); q["r2"] = q["r1e"] + 5; q["r2m"] = q["r2"] + split("ruby_who", 10, 20); q["r2e"] = q["r2"] + n("ruby_who"); q["cut"] = q["r2e"] + 3; q["out"] = q["cut"] - 1; q["pull"] = q["r1m"] - 4; q["wide"] = q["r1m"] + 3
    q["n"] = q["out"] + 9; q["ne"] = q["n"] + n("cain_notme"); q["hop"] = q["n"] + 8; q["c"] = q["ne"] + 12; q["ce"] = q["c"] + n("cain_clear"); q["v"] = q["ce"] - 5; q["ok"] = q["ce"] + 4; q["stay"] = 28; q["join"] = q["ce"] + 19 + q["stay"]; return q          # "OK.": he stays bent over Mike for as long as he says it
HOP = (12, 32, 48, 57, 61, 62, 60, 54, 42, 24, 6, 0, 5, 2, 0)                                                      # how high the wig jumps, px of the clip
DROP = {84, 86, 88, 90, 92, 99, 102, 110, 201, 205, 208, 216, 220, 225, 226, 241, 243, 245, 148, 151, 154, 157, 162, 164, 170, 173, 176, 181, 184, 190, 192, 195, 198, 200, 202, 204, 206, 209, 210, 211, 212, 213, 215, 217, 219, 221, 228, 230, 232, 234, 236}
SAYS = set(range(9, 30)) | set(range(44, 68)) | set(range(126, 161)); STOP, HAND = 3, []                                                                              # the hit holds for 3 frames
PUSH = [3, 7, 11, 15, 18, 22, 26, 30, 34, 36, 38, 39, 40, 41, 43, 45, 47, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 59, 59, 100, 102, 104, 106, 107, 108, 109, 111, 113, 115, 116, 117, 118, 119, 120, 121, 122, 123, 125, 146, 147, 148, 149, 150, 151, 152, 153, 154, 155]      # clip 54d: up, the bag, the idea, the push, "me?", gone
HOX = -300 - 126.7 * 1.3
YELL = (-.012, -.02, .012, .036, .046, .042, .034, .026, .018, .010, .002, -.008, -.020, -.028, -.018, .022, .058, .070, .066, .056, .044, .032, .021, .012, .005)      # "Not the hair!": he shoots up from the desk on "Not" and higher on "hair"; the hand and the desk line stay
SHAKE = (24, -15, 9, -5, 2)
def cut_scene():
    """the painting scene without its waiting, then the new ending."""
    L, cain, off, land, nice = S.timeline(); sh = next(i for i, l in enumerate(L) if l[0] == 31) - 47 + S.STILL; D = {i + sh for i in DROP}; mv = lambda i: i - sum(d < i for d in D); L = [l for i, l in enumerate(L) if i not in D]; cain = {mv(i): v for i, v in cain.items()}; off, land, nice = mv(off), mv(land), mv(nice)
    for i in [k for k in cain if k >= land]: del cain[i]
    w = 7; f0 = cain[off - 1][0]; L = L[:off] + [list(L[off - 1]) for _ in range(w)] + L[off:]; cain = {i + (w if i >= off else 0): v for i, v in cain.items()}; T_ = {"press": off - 7}                      # the wig cannot hold it: 14 frames of pressing down and shaking
    for k in range(w + 7): cain[off - 7 + k] = (170 + k // 2, cain[off - 8][1])
    off += w; land += w; L = L[:land]; q = L[-1][3]; go = lambda ns: [L.append([n, S.VX, 0, q, q, 0, False, T.YEL, None]) for n in ns]
    for l in L[land - 3:]: l[0] = 216
    go([216] * 16); go([217, 219, 221, 224, 227, 224, 221, 219, 217])                                      # the hit, silence, and only then a blink
    HAND.clear(); HAND.extend(land + STOP + 9 + k for k in range(len(PUSH))); T_["bag"] = HAND[0] + PUSH.index(50); T_["live"] = HAND[-1] - 3; T_["gone"] = HAND[0] + PUSH.index(146); T_["rest"] = HAND[0] + PUSH.index(100)
    for k in range(STOP + 9): cain[land + k] = (193 + max(0, k - STOP), S.CX)                              # bald: he feels the air on his head
    go([216] * (T_["live"] - 14 - len(L))); go(range(179, 167, -1)); go([168] * 7); go(range(169, 180)); go(range(204, 217)); T_["name"] = T_["live"] + 5; T_["mr"] = T_["name"] + len(env("ruby_name")) + 14; T_["mre"] = T_["mr"] + len(env("ruby_vale"))
    k = T_["mr"] - len(L); go([216] * max(0, T_["mre"] - len(L)))                                                  # he hears his name; a pause, one blink, and only then he answers
    go([216] * 7); go([217, 219, 221, 224, 227, 224, 221, 219, 217]); go([216] * 5); T_["obv"] = len(L); go([216] * len(env("vale_obv"))); T_["obve"] = len(L); go([216] * 9); T_["dive"] = len(L); T_["fill"] = T_["dive"] + 10; T_["out"] = T_["fill"] + 5; T_["end"] = T_["out"]; go([216] * (T_["end"] - len(L))); return L, cain, off, land, nice, T_
if __name__ == "__main__":
    import glob, subprocess, multiprocessing as mp
    BACK = back(); ph = O.photo(); q = times(); N0 = q["join"]; L, cain, off, land, nice, Q = cut_scene(); Vp = P.states(L); N = N0 + Q["end"]; print(q, off, land, nice, Q, "film", N, round(N / FPS, 2), "s")
    pass
    def her(name, a, b):
        """her clip runs on slowly from frame a to b, every frame with the mouth of its sound."""
        n = len(env(name)); return [int(np.interp(j, (0, n - 1), (a, b))) * 1000 + m for j, m in enumerate(MT.shapes(MT.SETS[name[5:]], name, n))]
    def him(name): return MT.shapes("panic", name, len(env(name)))
    r1, r2, r3, r4 = her("ruby_pol", 56, 82), her("ruby_who", 94, 106), her("ruby_name", 61, 82), her("ruby_vale", 94, 101); cn, cl = him("cain_notme"), him("cain_clear"); okm = MT.shapes("vale", "vale_ok", len(env("vale_ok"))); OKM = (852, 966)
    a = next(i for i in sorted(cain) if cain[i][0] == 31); hr = him("cain_hair")
    for j in range(80):
        if a + j in cain and cain[a + j][0] < 88: cain[a + j] = (hr[j] if j < len(hr) else 75 + j % 2, cain[a + j][1])
    HAIR = a; REAL = next(i for i in sorted(cain) if cain[i][0] == 140)
    for j in range(60):
        if REAL + j in cain and REAL + j < Q["press"]: cain[REAL + j] = (MT.REAL[j] if j < len(MT.REAL) else 168 + (j - 22) // 3 % 9, cain[REAL + j][1])
    zero = N0 + land; clk = lambda i: "0:%02d" % max(0, int(np.ceil((zero - i) / FPS)))
    s, fx, fy = S.fit(); X = lambda x, ox: x * s + ox * P.K + P.TX; Y = lambda y: y * s + P.F.OY * P.K + P.TY; S.BOX = (fx - 75, fy + 5, 150, 130); MO[:] = fx + 5, int(fy + 205 / s)
    on = C.worn(); on[..., :3] *= on[..., 3:] / 255.; w0 = C.cut(184); w0[430:] = 0; w0[..., :3] *= w0[..., 3:] / 255.; mid = lambda g: [(a.min() + a.max()) / 2. for a in np.nonzero(g[..., 3] > 128)[::-1]]; wc, oc = mid(w0), mid(on); H = {n: S.head(n) for n in {l[0] for l in L[land:]}}
    ASK, ANS = "WHO TOOK THE MONEY?", "MR. VALE"; wide, close = ST.strip(O.on_air(O.WIDE, ph), ASK), ST.strip(O.on_air(O.CLOSE, ph), ASK); LX = W.LEFT + 22; cm = lambda x, y, ox: (x * C.S + ox, 1445 + (y - C.DESK) * C.S); vm = lambda ox: (X(fx + 5, ox), Y(fy) + 205); wm = (80 + 295 * 290 / 620., 400 + 360 * 290 / 620.); lm = (84 + 250 * 250 / 520., 372 + 258 * 250 / 520.); RAILM = ((229, 280, 330, 620),)
    def rest(a, b, n0, n1, i): return MT.hush(int(np.interp(i, (a, b), (n0, n1))))
    def ruby(i):
        if i < q["r1"]: return 57
        if i < q["r1e"]: return int(np.interp(i, (q["r1"], q["pull"], q["r1e"]), (57, 61.9, 82))) * 1000 + r1[i - q["r1"]] % 1000             # close, only the frames where her hand is clean
        if i < q["r2"]: return rest(q["r1e"], q["r2"], 83, 93, i)
        if i < q["r2e"]: return r2[i - q["r2"]]
        return min(108, 104 + i - q["r2e"])
    def stare(k): return int(np.interp(k, (0, 7, 23, 34, 44, 60), (101, 108, 93, 86, 93, 108)))                    # she cannot believe it; a blink
    at = lambda f, k0=0: next(i for i in range(k0, len(L)) if L[i][0] == f and L[i][8]); ca = lambda f: next(i for i in sorted(cain) if cain[i][0] == f)
    cues = [("ruby_pol", q["r1"]), ("ruby_who", q["r2"]), ("cain_notme", q["n"]), ("cain_clear", q["c"]), ("vale_ok", q["ok"])] + [(n, N0 + k) for n, k in (("vale_red", W.MARK["red"]), ("vale_blue", W.MARK["blue"]), ("cain_hair", HAIR), ("vale_forget", at(128)), ("vale_nice", nice), ("cain_real", REAL), ("ruby_name", Q["name"]), ("ruby_vale", Q["mr"]), ("vale_obv", Q["obv"]))]; CU = {n: (k, k + len(env(n))) for n, k in cues}
    for n, k in cues:                                                                                # his mouth follows our voice
        if n[:4] == "vale" and k >= N0:
            for j, m in enumerate(MT.shapes("vale", n, len(env(n)))): L[k - N0 + j][0] = L[k - N0 + j][0] * 1000 + m
    for l in L:                                                                                      # the clip talks while he paints; without a line his mouth is shut
        if l[0] in SAYS: l[0] = l[0] * 1000 + 170
    TXT = dict(cain_notme="That's not me!", cain_clear="Clear my name, Vale!", vale_ok="OK.", vale_red="Too red.", vale_blue="Too blue.", cain_hair="Not the hair!", vale_forget="Something forgettable.", vale_nice="Nice wig.", cain_real="It's REAL!", ruby_name="His name is...", ruby_vale="Mr. Vale?!", vale_obv="Obviously.")
    LINES = [("pol1", "This politician", q["r1"], q["pull"]), ("pol2", "took the money.", q["wide"], q["r2"] - 1), ("who1", "His name?", q["r2"], q["r2m"]), ("who2", "After the break.", q["r2m"], q["cut"])] + [(n, TXT[n], a, b + 5) for n, (a, b) in CU.items() if n in TXT and n != "vale_forget"]
    a, b = CU["vale_forget"]; m = a + split("vale_forget", 8, 17); LINES += [("vale_f1", "Something", a, m), ("vale_f2", "forgettable.", m, b + 5)]; GEO["vale_f1"] = GEO["vale_f2"] = vm(L[a - N0 + 2][1])
    for k, l in enumerate(LINES):
        for m in LINES:
            if m[2] > l[2] and l[3] > m[2]: LINES[k] = l = (*l[:3], m[2])
    GEO.update({n: vm(L[CU[n][0] - N0 + 2][1]) for n in ("vale_red", "vale_blue", "vale_nice", "vale_obv")})
    def talk(o, i):
        for n, t, a, b in LINES:
            if a <= i < b:
                if n[:3] in ("pol", "who"): o = say(o, n, t, wm, 60, av=RAILM)
                elif n[:4] == "ruby": o = say(o, n, t, lm, 50)
                elif n == "vale_ok": o = say(o, n, t, OKM, 100)
                elif n[:4] == "vale": o = say(o, n, t, vm(L[i - N0][1]), 100)
                elif n == "cain_real": o = say(o, n, t, cm(417, 706, S.CX), 100, .72)
                else: o = say(o, n, t, cm(465, 742, -392), 100, .72)
        return o
    def bag_at(o, j):
        """the bag is his clip's while he holds it, ours before and after; it rocks once."""
        n = PUSH[HAND.index(j)] if j in HAND else None
        if n is not None and 38 <= n <= 60: return
        if j < HAND[0] or (n is not None and n < 38): O.desk_bag(o, 640); return
        k = j - (HAND[0] + PUSH.index(100)); a = 3.2 * np.exp(-k / 4.) * np.cos(k * 1.1); b = O.bag(); h, w = b.shape[:2]; V.put(o, b, .47, 775, E + 34, a, piv=(w / 2, h - 8))
    def first():
        o = wide.copy(); inset(o, 56); lay_back(o); O.desk_bag(o, 640); return o
    def frame(i):
        j = i - N0; a = int(i)
        if i < q["wide"]:                                                                            # she opens the film close; on "took the money" the camera comes out of her window: the man, the bag, the photo
            o = DV.view(pic(a), ruby(a), DV.B, 1. if i < q["pull"] else 1 - e(min(1., (i - q["pull"] + 1) / float(q["wide"] - q["pull"]))))
            return V.B.bubble(o, "pol1", "This politician", (255, 278, 214), (259, 399), (259, 494), now=(259, 494)) if q["r1"] <= a < q["pull"] else o
        if j < Q["dive"]:
            o = talk(pic(int(i)), int(i)); z, y0 = (1.68, 470) if int(i) < NEAR_B else (1.77, 470)
            return cv2.warpAffine(o, np.float32([[z, 0, 0], [0, z, -y0 * z]]), (1080, 1920), flags=cv2.INTER_CUBIC) if near(int(i)) else o
        k = j - Q["dive"]; IN = Q["fill"] - Q["dive"]                                                # i may fall between two frames (the 30 fps master): only the camera moves by less than one
        if j < Q["fill"]: return DV.view(pic(int(i)), ruby_end(int(j)), DV.A, e(min(1., (k + 1) / float(IN))))
        n = [89, 87, 58, 57, 57][int(j - Q["fill"])] if j < Q["out"] else 56; return DV.view(FIRST, n, DV.B, 1.)
    def ruby_end(j): return int(np.interp(j, (Q["dive"], Q["fill"]), (stare(Q["dive"] - Q["mre"]), 90)))
    NEAR = ((CU["cain_hair"][0], CU["cain_hair"][1] + 5), (CU["cain_real"][0], N0 + off)) if os.environ.get("NEAR", "1") == "1" else ()          # two close shots on Mike: his line, and "It's REAL!" until the wig flies (in the wide again)
    NEAR_B = CU["cain_real"][0]
    def near(k): return any(a <= k < b for a, b in NEAR)
    def pic(i):
        if i < N0:
            if i < q["cut"]: o = wide.copy(); inset(o, ruby(i))
            else: o = close.copy(); V2.clock(o, clk(i), 84, 392)
            if i >= q["v"]: k = i - q["v"]; h = 11 + q["stay"]; n = 121 if k < h else int(np.interp(k, (h, N0 - q["v"] - 1), (121, 107))); u = e((k + 1) / 8.); t = e((k - h) / float(N0 - q["v"] - h - 1)); j = i - q["ok"]; n = n * 1000 + okm[j] if 0 <= j < len(okm) else n; nod = 3.4 * np.sin(np.pi * np.clip((j - 7) / 12., 0, 1)) ** 2; o = O.vale(o, n, (R + 430) - 240 * u + (LX - R - 190) * t, lean=24 - 11 * u - 13 * t + nod)
            if i < q["out"] + 5: k = max(0, i - q["out"] + 1); g = i - q["r1m"]; lay_back(o, -450. * e(k / 5.), 14 * e(k / 5.), -26. * e(g / 3.) + 16. * e((g - 5) / 6.))        # "took the money": he starts
            O.desk_bag(o, 640)
            if i >= q["out"] + 3:
                k = i - q["out"] - 3; ox = -900 + 508 * e((k + 1) / 6.); j = i - q["c"]; m = i - q["n"]; n = 75 + k % 2 if m < 0 else cn[m] if m < len(cn) else 75 + i % 2 if j < 0 else cl[j] if j < len(cl) else 75 + i % 2; ox -= 560 * e((i - q["ce"] - 7 - q["stay"]) / 12.); g = i - q["ok"] - 9
                if g >= 0: n = min(77 + g, 84 + (g - 7) // 2); ox += 150 * e((g - 2) / 6.)                       # "OK.": his own relief (the clip's fear into a grin); he sits up, so he comes a little to the right
                h = i - q["hop"]
                o = C.put(o, HP.hop(n, HOP[h], -HOP[h] / 8.) if 0 <= h < len(HOP) - 1 else C.cut(n), ox)
            return o
        i -= N0; l = L[i]; o = O.on_air(O.CLOSE, Vp[i])
        if i < Q["live"]: ST.strip(o, ASK); near(i + N0) or V2.clock(o, clk(i + N0), 84, 392)
        else:
            j = i - Q["mr"]; ST.strip(o, ASK if j < 0 else ANS, True, (i - Q["live"]) % 16 < 11, 1. if j < 0 or j > 4 else (.7, 1.18, 1.12, 1.05, 1.02)[j])
            win(o, r3[i - Q["name"]] if 0 <= i - Q["name"] < len(r3) else rest(Q["live"], Q["name"], 56, 61, i) if i < Q["name"] else r4[i - Q["mr"]] if 0 <= i - Q["mr"] < len(r4) else rest(Q["name"] + len(r3), Q["mr"], 85, 93, i) if i < Q["mr"] else MT.hush(stare(i - Q["mre"]) if i < Q["dive"] else ruby_end(i)), 84, 372, 250, 315, 85, 130, 520)
        o = O.vale(o, l[0], l[1], l[7])
        if i >= land:
            hx, hy = H[l[0] if l[0] < 1000 else l[0] // 1000]; k = max(0, i - land - STOP + 1); sq = (.86, 1.09, 1.05, .95, .98, 1.02, 1.)[min(k, 6)]; M = S.mat(S.WS, X(fx, l[1]) + hx * s, Y(fy) + hy * s); x0, y0 = M @ np.array([350, 600, 1]); sx = 1 + (1 - sq) * .4; Z = np.float64([[sx, 0, x0 * (1 - sx)], [0, sq, y0 * (1 - sq)], [0, 0, 1]]); o = S.hat(o, (Z @ np.vstack([M, [0, 0, 1]]))[:2], on)
        bag_at(o, i)
        if i in cain:
            n, ox = cain[i]; j = i - Q["press"]
            if i < off and j >= 0: t = min(1., j / 5.); c = HP.press(n, 1 - .13 * e(t), (1.2 + .16 * j) * (1, -1, -1, 1)[j % 4] * t)
            else: c = C.cut(n)
            if i >= off: _, lb, sc, _ = cv2.connectedComponentsWithStats(np.uint8(c[..., 3] > 40)); c[lb != 1 + sc[1:, 4].argmax()] = 0
            j = i - HAIR
            if 0 <= j < len(YELL): sy = 1 + YELL[j]; c = np.dstack([c[..., :3] * c[..., 3:] / 255., c[..., 3:]]); c = cv2.warpAffine(c, np.float64([[1 - YELL[j] * .3, 0, 330 * YELL[j] * .3], [0, sy, C.DESK * (1 - sy)]]), (720, 1280), flags=cv2.INTER_CUBIC).clip(0, 255); c[..., :3] /= np.maximum(c[..., 3:] / 255., .004)
            o = C.put(o, c, ox)
        if i in HAND:
            n = PUSH[HAND.index(i)]; c = BC.key(n, 38 <= n <= 60)
            if 98 <= n < 104: c[:, 910:] = 0
            o = BC.put(o, c, HOX - 9 * max(0, n - 148) ** 1.4)
        if land <= i < land + 5: o = cv2.warpAffine(o, np.float32([[1, 0, 0], [0, 1, SHAKE[i - land]]]), (1080, 1920), borderMode=cv2.BORDER_REPLICATE)
        if off <= i < land: k = (i - off) / float(land - off); x0, y0 = wc[0] * C.S + S.CX, 1445 + (wc[1] - C.DESK) * C.S; x1, y1 = X(fx, l[1]) + (oc[0] - 350) * S.WS, Y(fy) + (oc[1] - 530) * S.WS; x, y = x0 + (x1 - x0) * k, y0 + (y1 - y0) * k - 1000 * k * (1 - k) * (.6 if y1 > y0 else 1.); M = cv2.getRotationMatrix2D(tuple(wc), -26 * np.sin(np.pi * k), S.WS); M[0, 2] += x - wc[0]; M[1, 2] += y - wc[1]; o = S.hat(o, M, w0)
        return o
    FIRST = first()
    import json; json.dump(dict(q=q, Q={k: N0 + v for k, v in Q.items()}, N=N, N0=N0, off=N0 + off, land=N0 + land, nice=N0 + nice, zero=zero, cues=cues, cain_in=N0 + ca(24), cain_in2=N0 + ca(88), brush=[N0 + i for i, l in enumerate(L) if l[5]], taps=[N0 + i for i in range(1, len(L)) if L[i][7] == T.YEL and L[i][5] == 0 and L[i][3] is not L[i - 1][3]]), open("/tmp/v54/film.json", "w"), default=int)
    print("L332", L[332 - N0], cain.get(332 - N0), N0) if os.environ.get("DBG") else None
    for n, k in cues: print("%-12s %6.2f - %.2f" % (n, k / FPS, k / FPS + len(line(n)) / 48000))
    if ARG2[:1] == ["--master"]:                                                                     # 30 fps out of the 24 fps film: its frames as they are, the camera through Ruby's window drawn anew
        O3 = "/tmp/v54/film30"; os.makedirs(O3, exist_ok=True); [os.remove(x) for x in glob.glob(O3 + "/*")]; M3 = int(np.ceil(N * 30 / FPS / 2) * 2); cv2.setNumThreads(1)
        def j3(t):
            k = t * N / float(M3); d = "%s/%04d.png" % (O3, t)
            if q["wide"] <= k < N0 + Q["dive"] or k < q["pull"]: os.link("/tmp/v54/film/%04d.png" % int(k), d)
            else: cv2.imwrite(d, frame(k), [cv2.IMWRITE_PNG_COMPRESSION, 1])
        with mp.get_context("fork").Pool(2, maxtasksperchild=12) as p: p.map(j3, range(M3), chunksize=4)
        print("master", M3); sys.exit()
    OUT = "/tmp/v54/film"; os.makedirs(OUT, exist_ok=True); ks = [int(x) for x in ARG2[1].split(",")] if ARG2[:1] == ["--only"] else list(range(N)); full = len(ks) == N
    if full: [os.remove(x) for x in glob.glob(OUT + "/*")]
    cv2.setNumThreads(1); W_ = int(os.environ.get("JOBS", os.cpu_count()))
    def job(k): V.B.FAULT.clear(); cv2.imwrite("%s/%04d.png" % (OUT, k), frame(k), [cv2.IMWRITE_PNG_COMPRESSION, 1]); return [(k, *f) for f in V.B.FAULT]
    with mp.get_context("fork").Pool(W_, maxtasksperchild=12) as p: bad = sum(p.map(job, ks, chunksize=4), [])
    print("bubble gate", len(bad), bad[:12])
