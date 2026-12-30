"""Dad's investment, the final picture and sound (Tomas, 30 Dec 14:00: "Good investment.", the camera takes the blows). 1080x1920.
python3 wom_puppets_film_v5.py <v1's five arguments> [--only 1,320 | --sound]; also what v4 needs /tmp/m/good_investment.wav (wom_good_investment.py) and /tmp/m/orders (wom_father_orders.py)"""
import sys, os, subprocess, cv2, numpy as np, soundfile as sf, multiprocessing as mp
import wom_puppets_film_v3 as B
D, V = B.D, B.V; X = B.X; ADD = 13; O0 = B.SIP, B.DON, B.IN0, B.IN1
B.SIP, B.DON, B.IN0, B.IN1 = [v + ADD for v in O0]; B.N = X + B.IN1; B.LEVEL = tuple((k + ADD if k > X + O0[0] - 4 else k, v) for k, v in B.LEVEL); B.LINES["good"] = ("/tmp/m/good_investment.wav", X + B.GOOD, 1.06); B.LINES["visit"] = ("/tmp/m/orders/visit_1_100.wav", B.VI + 4, 1.); B.LINES["polite"] = ("/tmp/m/orders/polite_1_092.wav", B.POL + 2, 1.)      # the clear takes (wom_father_orders.py)
B.LEVEL = tuple(sorted(B.LEVEL + ((B.TWO - 3, .125), (B.TWO, .045), (B.TWO + 11, .045)))); B.LEVEL = tuple(p for p in B.LEVEL if p[0] != B.J5 - 3); B.LINES["two"] = B.LINES["two"][:2] + (1.,)      # her song steps back for his "Two."
J = [84, 88, 94, 97, 99, 101, 98, 94, 90, 96, 99, 101, 97, 92, 90, 95, 99, 102, 103, 104, 104, 104, 104, 104, 104]      # one shout: three quick jerks out of the clip's slow drop; the blows are the 6th, 12th and 18th
B.CLIP[:75] = [(k, 0) for k in J] + [(k + 52, 0) for k in J] + [(k, 1) for k in J]; HIT = [s + h for s in (0, 25, 50) for h in (6, 12, 18)] + [80]
import wom_puppets_film_v4 as W
W.TALK["good"] = ("Good investment.",) + W.TALK["good"][1:]; N = B.N; T0 = V.S.tv; F = V.F
W.LINES["good"] = B.LINES["good"]; L0 = W.FB.Line; W.FB.Line = lambda w, *a, **k: L0(w, *a, avoid=((250, 1160, 408, 1370),) if w == "Good investment." else (), **k)      # the bubble stands clear of the cup
def blow(r): return sum((-1) ** (r - h) * np.exp(-(r - h) / 1.6) for h in HIT if 0 <= r - h < 6)
_r = [0]
def tv(clip, jay, f, n, z=1, sofia=None, flip=False):                                                            # the lit can jumps; in the wide picture the television's own picture takes the blow
    s = T0(clip, jay, f, n, z, sofia, flip); r = _r[0]; S = V.S; w = int(290 * z); x0, y0 = int((S.TW // 2 + S.DX) * z) - w // 2, int(16 * z); h = int(188 * w / (S.STR[1] - S.STR[0])); b = B.SAY.get({2: "two", 3: "three", 4: "four", 5: "five"}[max(2, min(5, n))], 0)
    if 0 <= r - b < 8 and r < B.CUP:
        k = 1 + .75 * np.exp(-(r - b) / 2.2); c = w / 5; i = max(2, min(5, n)) - 1; a, e = int(x0 + i * c + 3 * z), int(x0 + (i + 1) * c - 1 * z); p = s[y0 + int(6 * z):y0 + h - int(6 * z), a:e].copy(); pad = s[y0 + int(8 * z), a + 2].astype(int); q = cv2.resize(p, None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC); al = np.float32(np.abs(q.astype(int) - pad).max(2) > 24); al = cv2.GaussianBlur(cv2.morphologyEx(al, cv2.MORPH_CLOSE, np.ones((9, 9))), (0, 0), 1.2)
        cx, cy = (a + e) // 2, y0 + h // 2; F.put(s, q, al, max(2, cx - q.shape[1] // 2), max(2, cy - q.shape[0] // 2))
    d = blow(r)
    if abs(d) > .03 and B.OUT0 < r < B.FIVE: s = cv2.warpAffine(s, np.float32([[1.03, 0, -.015 * s.shape[1]], [0, 1.03, -.015 * s.shape[0] + 8 * d * z]]), (s.shape[1], s.shape[0]), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    return s
V.S.tv = tv; E0 = W.ending
def ending(r):
    _r[0] = r; o = E0(r); d = blow(r); full = r <= B.OUT0 or B.FIVE <= r < B.CUP
    if abs(d) > .03 and full: a = np.deg2rad(.7 * d); z = 1.045; c, s = z * np.cos(a), z * np.sin(a); o = cv2.warpAffine(o, np.float32([[c, -s, 540 - c * 540 + s * 960], [s, c, 960 - s * 540 - c * 960 + 34 * d]]), (1080, 1920), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    return o
W.ending = ending
def frame(f):                                                                                                    # his last line in two rows, clear of the cup
    q = W.FB.speech.MAX_W; a = q[0]; q[0] = 130 if f > X else a; o = W.bubble(W.picture(f), f); q[0] = a; return o
def job(f): cv2.imwrite("/tmp/m/out5/%04d.png" % f, frame(f)); return dict(W._c.get("faults", {}))
def fx():                                                                                                        # made sounds, as in E03 (e03_sound_v8.py) and the spoon (spoon_sound_v4.py)
    SR = B.SR; g = np.random.default_rng(12); L = int(N / 24 * SR); m = np.zeros(L + SR); tt = lambda d: np.arange(int(d * SR)) / SR; n = lambda d: g.standard_normal(int(d * SR)); bp = lambda x, a, b: B.sg.sosfilt(B.sg.butter(2, (a, b), "band", fs=SR, output="sos"), x)
    def put(x, f, v, w=None): x = x / (np.abs(x).max() + 1e-9) * 10 ** (v / 20); a = int((f - 1) / 24 * SR); a = max(0, a); m[a:a + len(x)] += x[:len(m) - a]
    def clack(f=900): q = tt(.08); return bp(n(.08), 700, 5000) * np.exp(-q * 150) * .7 + np.sin(2 * np.pi * f * q) * np.exp(-q * 95) + .5 * np.sin(2 * np.pi * f * 1.62 * q) * np.exp(-q * 120)
    def static(d=.15): q = tt(d); return bp(n(d), 900, 8000) * np.exp(-q * 16) * (.6 + .4 * np.sign(np.sin(2 * np.pi * 60 * q)))
    def cloth(d=.24): q = tt(d); return bp(n(d), 250, 1700) * np.sin(np.pi * q / d) ** 2
    def thud(): q = tt(.24); return np.sin(2 * np.pi * np.cumsum(62 + 85 * np.exp(-q * 38)) / SR) * np.exp(-q * 17) + .35 * bp(n(.24), 180, 1500) * np.exp(-q * 34)
    def pop(f): q = tt(.34); return np.sin(2 * np.pi * f * q) * np.exp(-q * 13) + .4 * np.sin(2 * np.pi * f * 2.76 * q) * np.exp(-q * 24)
    def flick(d=.13): q = tt(d); x = bp(n(d), 1800, 9000) * np.sin(np.pi * (q / d) ** .6) ** 2; return x * (.55 + .45 * np.sin(2 * np.pi * 95 * q))
    def rush(d, up): q = tt(d) / d; return (bp(n(d), 180, 700) * (1 - (q if up else 1 - q)) + bp(n(d), 500, 2200) * (q if up else 1 - q)) * np.sin(np.pi * q) ** 1.5
    def sip(d=.46):
        q = tt(d) / d; u = q ** 1.3; o = bp(n(d), 700, 1700) * (1 - u) + bp(n(d), 1600, 4200) * u; o /= np.abs(o).max(); return o * (.25 + .75 * np.abs(np.sin(np.pi * np.cumsum(24 + 22 * q) / SR)) ** .7) * np.clip(q / .12, 0, 1) * np.clip((1 - q) / .1, 0, 1)
    for f in (B.SO, B.J5, X + B.DON): put(clack(1500), f, -21); put(static(), f, -24)
    put(rush(.6, False), 1, -29); put(rush(.55, False), X + B.OUT0, -25); put(rush(.66, True), X + B.IN0, -27)
    for f, k, v in ((16, 820, -25), (21, 930, -28), (40, 760, -26), (66, 880, -25), (72, 980, -28), (B.J5 + 12, 820, -29), (B.J5 + 20, 900, -29), (B.J5 + 28, 820, -29), (B.J2 + 9, 800, -24), (B.J2 + 14, 640, -23)): put(clack(k), f, v)                 # the wooden puppets
    put(cloth(.12), B.VI, -34); put(thud(), B.VI + 9, -30)
    for h in HIT: k = 0 if h <= B.OUT0 or h == 80 else -5; put(cloth(.16), X + h - 3, -19 + k); put(thud(), X + h, -11 + k)
    for i, k in enumerate(("two", "three", "four", "five")): put(pop((784, 988, 1175, 1568)[i]), X + B.SAY[k], -22 if k != "five" else -18)
    for r in (33, 38, 44, 50, 57, 63, 69, 75): put(flick(), X + r, -25 if r % 2 else -27)                          # the notes
    put(sip(.36), X + B.CUP, -25); put(sip(.5), X + B.SIP + 8, -23); return m[:L]
S0 = B.sound
def sound(p): S0(p); x, r = sf.read(p); sf.write(p, np.clip(x + fx()[:len(x)], -.98, .98), r)
B.sound = sound
VC = ["-c:v", "libx264", "-crf", "15", "-preset", "medium", "-pix_fmt", "yuv420p", "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709"]
if __name__ == "__main__":
    if sys.argv[6:] == ["--sound"]: os.replace(D.OUT, "/tmp/m/_pic.mp4"); B.mux(["-i", "/tmp/m/_pic.mp4"], ["-c:v", "copy"]); sys.exit()
    os.makedirs("/tmp/m/out5", exist_ok=True); cv2.setNumThreads(1); ks = [int(x) for x in sys.argv[7].split(",")] if len(sys.argv) > 7 else range(1, N + 1)
    with mp.get_context("fork").Pool(4, maxtasksperchild=60) as p: r = p.map(job, ks, chunksize=6)
    print(N, "bubble faults", {k: v for q in r for k, v in q.items()})
    if len(sys.argv) <= 7: B.mux(["-framerate", "24", "-i", "/tmp/m/out5/%04d.png"], VC)
