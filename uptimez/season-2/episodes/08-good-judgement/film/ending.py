"""E08, the ending v3 as a rough with sound: three presses, each lifts Sofia, sinks the Client and makes Ruby do one more thing. python3 ending.py OUT.mp4 | OUT.jpg t t t"""
import sys, os, subprocess, json, cv2, cairo, numpy as np, soundfile as sf
ARG = sys.argv[1:]; sys.argv = ["x"]
import stage as T, plate as K, ruby_air2 as Y, board_post as BP
import paths
FPS, Z = 24, T.Z; r = T.ROOM; ROOM = cv2.resize(r[60:], None, fx=T.TW / r.shape[1], fy=T.TW / r.shape[1], interpolation=cv2.INTER_AREA)[:T.TH]
PRESS = (1.7, 4.75, 8.5)
# name, words, speed, when (every take has about .4 s of silence before the voice), who
N0 = 74; ON, LV = -2.63, -.68          # the opening: N0 frames before second 0; he switches it on, he levels the chairs
LINES = (("scandal", "Tonight, a scandal!", 1.0, -2.68, "r"), ("stay", "Stay with me!", 1.0, -1.56, "r"), ("vol", "Volume up.", .85, -.42, "c"), ("hand", "What is my hand doing?!", 1.0, 2.05, "r"), ("oops", "Oops!", 1.0, 3.25, "s"),
         ("stop", "Somebody stop my hand!", 1.05, 5.1, "r"), ("didnt", "I didn't want that!", 1.05, 6.5, "s"), ("hee2", "Hee hee hee hee!", .85, 7.6, "s"), ("work", "I am NOT open to work!", 1.0, 8.7, "r"), ("mistake", "My mistake.", .95, 10.22, "s")); DUR = 454 / 24; SN = 11.75; CH = (12.7, 13.8, 14.9); OFF_T = 17.95
VO = {"r": ("af_sarah", "en-us"), "s": ("af_bella", "en-us"), "c": ("am_fenrir", "en-us")}
def lips():
    import wom_vote_lips as L; from kokoro_onnx import Kokoro
    S = L.clock(); k = Kokoro(os.environ["KOKORO"] + "/kokoro-v1.0.onnx", os.environ["KOKORO"] + "/voices-v1.0.bin"); out = {}
    for n, t, sp, at, w in LINES:
        a, ph = L.say(S, k, VO, w, t, sp); sf.write("v/%s.wav" % n, a, 24000)
        q = L.sounds(S, k, VO, w, t, sp, a); le = L.letters(q, len(a) / 24000)
        le = list(le[0]) if isinstance(le, tuple) else le
        if w == "c": r_ = 2 ** (4 / 12); q = [[x * r_, y * r_, z] for x, y, z in q]; le = [(x * r_ - .05, y * r_ - .05, c) for x, y, c in le]; a = np.interp(np.arange(0, len(a), 1 / r_), np.arange(len(a)), a); sf.write("v/%s.wav" % n, a, 24000)          # the canon: four semitones down
        en = lambda q: float(np.sqrt((a[max(0, int(q * 24000)):int(q * 24000) + 1000] ** 2).mean() + 1e-12)); pk = max(en(q / 24) for q in range(int(len(a) / 1000)))
        while le and en(le[-1][0] + .06) < .12 * pk: le.pop()
        le = [next((c for x, y, c in le if x <= j / FPS + .02 < y), "") for j in range(int(len(a) / 24000 * FPS) + 2)]; print("".join(c or "." for c in le))
        out[n] = le
    json.dump(out, open("v/lips.json", "w")); return out
if not os.path.exists("v/lips.json"): lips()
LP = json.load(open("v/lips.json"))
def _env(n):
    x, q = sf.read("v/%s.wav" % n); h = q // FPS; x = np.r_[x, np.zeros(h)]; e = np.array([np.sqrt((x[k * h:(k + 1) * h] ** 2).mean()) for k in range(len(x) // h)]); return e / e.max()
_E = {}
def loud(i, who="r"):
    """how far a speaking mouth opens in this frame: .55 for a soft sound, 1.27 for the loudest"""
    for n, _, _, at, w in LINES:
        j = i - round(at * FPS)
        if w == who and 0 <= j < len(LP[n]): e = _E.setdefault(n, _env(n)); return .55 + .72 * float(e[min(j, len(e) - 1)])
    return 1.
def code(i, who="r"):
    for n, _, _, at, w in LINES:
        if w != who: continue
        j = i - round(at * FPS)
        if 0 <= j < len(LP[n]) and LP[n][j]: return LP[n][j]
    return "M"
OFF = (640, 900); C = (446, 492); E_ = Y.TIP; a, b, c = PRESS
SHK = ((2.75, 3.75), (5.55, 6.8))          # she fights her own hand while she speaks
def ruby(t, i):
    Y.OPEN[0] = loud(i)
    a = PRESS[0] + .32          # the cut back comes first, then her hand: the button is seen to cause it
    i -= i % 2 if code(i) == code(i - 1) else 0
    pk = [(0, OFF), (a + .04, OFF), (a + .20, C), (a + .30, C), (a + .42, E_), (b + .04, E_), (b + .2, tuple(Y.TA[0]))]
    if t < b + .2: tip = Y.path(pk, t)
    elif t < b + .85: u = (t - b - .2) / .65; tip = Y.TA[min(len(Y.TA) - 1, int(u * len(Y.TA)))]
    else: tip = Y.path([(b + .85, tuple(Y.TA[-1])), (b + 1.05, E_)], t)
    sm = np.clip((t - a - .30) / .12, 0, 1); ta = np.clip((t - b - .2) / .65, 0, 1); lean = -3.2 * T.spring(t, a + .3) * (1 - T.ease(t, a + .95, a + 1.15)) + 2.2 * T.ease(t, b + .1, b + .25) * (1 - T.ease(t, b + .8, b + .95)) - 2.0 * T.spring(t, 5.6) * (t < c)
    nod = 3.4 * T.ease(t, -2.1, -1.98) * (1 - T.ease(t, -1.5, -1.38)) - 3.4 * T.ease(t, -1.38, -1.2) * (1 - T.ease(t, -.6, -.4)); sk = (i // 2 % 2 * 2 - 1) if any(x <= t < y for x, y in SHK) else 0; tip = (tip[0] + 15 * sk, tip[1] - 9 * sk); f = Y.figure(code(i), t >= a + .16, sm, ta, tip if t > a + .04 else None, lean + nod + 1.5 * sk, t < a); return f
CX, CY, RR = 205, T.TH // 2, 168
def post(f, t):
    face = Y.view(f, np.full((336, 336, 3), (120, 160, 235), np.uint8), 336, 336, 380, 215, 390); p = np.full((T.TH, T.TW, 3), (238, 242, 243), np.uint8); q = p.copy(); q[CY - RR:CY + RR, CX - RR:CX + RR] = face; m = np.zeros((T.TH, T.TW), np.uint8); cv2.circle(m, (CX, CY), RR, 255, -1, cv2.LINE_AA); m = m[..., None] / 255.; p = np.uint8(p * (1 - m) + q * m); b_, x = BP.ctx(p)
    x.set_line_width(40); x.set_source_rgb(.22, .62, .30); x.arc(CX, CY, RR - 18, .75, 2.4); x.stroke(); x.set_line_width(12); x.set_source_rgb(.10, .08, .10); x.arc(CX, CY, RR + 2, 0, 7); x.stroke()
    BP.text(x, "OPEN", 585, 150, 80, (.12, .10, .14)); BP.text(x, "TO WORK", 585, 236, 80, (.12, .10, .14)); x.set_source_rgb(.10, .42, .75); x.arc(462, 330, 34, 0, 7); x.fill(); x.set_source_rgb(1, 1, 1); x.rectangle(445, 326, 9, 22); x.fill(); x.move_to(458, 347); x.line_to(458, 327); x.line_to(468, 309); x.curve_to(476, 309, 474, 318, 472, 324); x.line_to(482, 325); x.line_to(478, 347); x.close_path(); x.fill()
    BP.text(x, format(int(12604 * T.ease(t, c + .5, c + 2.2)), ","), 512, 349, 54, (.12, .10, .14), mid=False); return b_[..., :3].copy()
def tv(t, i):
    f = ruby(t, i)
    if t < c + .08: return Y.view(f, ROOM, T.TW, T.TH)
    q = post(f, t); u = T.ease(t, c + .08, c + .42)
    if u >= 1: return q
    v = Y.view(f, ROOM, T.TW, T.TH); s = 1 - u * .56; w, h = int(T.TW * s), int(T.TH * s); x = int((CX - w / 2) * u); y = int((T.TH - h) / 2); g = np.full_like(q, (238, 242, 243)); g[y:y + h, max(0, x):x + w] = cv2.resize(v, (w, h), interpolation=cv2.INTER_AREA)[:, max(0, -x):]; cv2.rectangle(g, (x, y), (x + w - 1, y + h - 1), (26, 20, 26), 6); return g
import sofia_faces as SF
def env(n):
    x, q = sf.read("v/%s.wav" % n); h = q // FPS; e = np.array([np.sqrt((x[k * h:(k + 1) * h] ** 2).mean()) for k in range(len(x) // h)]); return e / e.max()
GIG = [(round(at * FPS), env(n)) for n, _, _, at, _w in LINES if n.startswith("hee")]
def her(i, on):
    """her drawing at this frame, and how far the giggle lifts her"""
    for j, e in GIG:
        v = np.nonzero(e > .12)[0]
        if v[0] - 1 <= i - j <= v[-1] + 5: k = i - j; x = e[k] if k < len(e) else 0.; return SF.sofia(331 if x > .42 else 323, on), 15 * min(1, x * 1.3), False
    c_ = code(i, "s"); f = {"A": "m314", "O": "m339", "U": "m339", "E": "m323", "C": "m313", "L": "m313"}.get(c_)
    if f is None and i / FPS > 11.4: f = "m343"
    return SF.sofia(f, on, loud(i, "s") if f and f != "m343" else 1.), 0., True
import client_p5 as CP, client_say, finger as FG, ruby_air as RA, ruby_air2 as RY
EXT = [None]          # the wall beyond the picture's edge: mirrored from the pose with no hand near the edge
def channel(n, top, h, ch):
    """a library pose of Ruby with the lipstick still on her, on the studio wall made wider; the channel's number in the corner"""
    r_ = cv2.imread(paths.RUBY + "ruby_R%s.png" % n); M, _ = RA.reg(r_, RY.BASE, (150, 250, 950, 1000)); w = cv2.warpAffine(r_, RA.up(M), (RY.W, RY.H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE).astype(np.float32); p = RY.stroke(RY.stroke(w, RY.SM[105:], RY.SW[105:], 1), RY.TA, RY.TWD, 1); M2 = np.float32(M).copy(); M2[0, 2] += 33
    b_ = cv2.warpAffine(r_, RA.up(M2), (950 * 2, RY.H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE).astype(np.float32); b_[:, 66:66 + RY.W] = p; e_ = np.hstack([b_[:, -1:-361:-1], b_[:, -360:]]) if EXT[0] is None else EXT[0]; EXT[0] = e_; b_ = np.hstack([b_, e_]); s_ = T.TH / h / 2; o = cv2.warpAffine(b_, np.float32([[s_, 0, 0], [0, s_, -top * 2 * s_]]), (T.TW, T.TH), flags=cv2.INTER_AREA); o = np.uint8(np.clip(o, 0, 255))
    q_, x = BP.ctx(o); x.select_font_face("Lilita One"); x.set_font_size(62); e = x.text_extents(ch); x.move_to(T.TW - 34 - e.width - e.x_bearing, 74); x.text_path(ch); x.set_source_rgb(.06, .06, .08); x.set_line_width(12); x.set_line_join(1); x.stroke_preserve(); x.set_source_rgb(.35, .95, .40); x.fill(); return q_[..., :3].copy()
_c4 = channel("18", 150, 640, "CH 4"); CHN = [channel("20", 150, 640, "CH 2"), channel("11", 235, 690, "CH 3"), _c4]
DARK = np.full((T.TH, T.TW, 3), (38, 32, 30), np.uint8); cv2.fillPoly(DARK, [np.int32([[470, 0], [600, 0], [380, T.TH], [250, T.TH]])], (46, 40, 38))
def screen_at(t, i):
    if t < ON: return DARK
    if t < ON + .17: u = (t - ON) / .17; h = max(4, int(T.TH * u ** 2)); y = (T.TH - h) // 2; o = DARK.copy(); o[y:y + h] = cv2.resize(tv(t, i), (T.TW, h)); return o
    if t < CH[0]: return tv(t, i)
    if t < OFF_T:
        k = sum(t >= c_ for c_ in CH) - 1; z = 1 + .07 * max(0, 1 - (t - CH[k]) / .17) ** 2; return CHN[k] if z == 1 else cv2.warpAffine(CHN[k], cv2.getRotationMatrix2D((T.TW / 2, T.TH / 2), 0, z), (T.TW, T.TH))
    u = (t - OFF_T) / .17; o = DARK.copy()
    if u < 1: h = max(4, int(T.TH * (1 - u) ** 2)); y = (T.TH - h) // 2; o[y:y + h] = cv2.addWeighted(cv2.resize(CHN[2], (T.TW, h)), 1 - .3 * u, np.full((h, T.TW, 3), 255, np.uint8), .3 * u, 0)
    return o
KZ = 4.9; CXI = 800 - 1948 * Z + (888 + 621) * Z + 34; CYI = T.BASE - 1190 * Z + 40 + 610 * Z + 2; BGI = cv2.GaussianBlur(cv2.warpAffine(T.P, np.float32([[KZ, 0, 540 - CXI * KZ], [0, KZ, 960 - CYI * KZ]]), (1080, 1920), flags=cv2.INTER_CUBIC), (0, 0), 3)
def look_at(q, d): return SF.blink(q) if d[2] else T.eyes_sofia(q, *d)
def frame(i):
    t = i / FPS; s = [T.spring(t, p + .08) for p in PRESS]; he = -75 * s[0] - 90 * s[1] - 105 * s[2]; she = 40 - 45 * s[0] - 45 * s[1] - 45 * s[2]
    y = [T.spring(t, SN)] + [T.spring(t, p + .08) for p in CH]; w = np.clip((t - SN + .24) / .24, 0, 1) ** 2; he += 252 * w + 26 * (y[1] + y[2] + y[3]); she += 95 * w + 82 * (y[1] + y[2] + y[3]); dx = 58 * w if t < SN else 58 * np.exp(-(t - SN) * 6)          # he springs up and rolls to her: the remote is in one place when it changes hands
    if t >= SN: he += 14 * np.exp(-(t - SN) * 9) * np.sin((t - SN) * 24)
    if t < 1: g0, g1 = T.spring(t, ON + .08), T.spring(t, LV + .08); he, she, dx = 60 + 40 * g0 - 100 * g1, 246 + 31 * g0 - 237 * g1, 46 * T.ease(t, -.55, -.15)
    if t < 1:
        k_ = code(i, "c"); f_ = None if t < LV else {"A": "say_A", "O": "say_O", "U": "say_O", "E": "say_C", "C": "say_C", "L": "say_C"}.get(k_, "curious"); cl = CP.client(f_, t, (ON, LV)); up = 0; q = T.SO; bl = 1. if any(abs(t - v) < .07 for v in (-2.2, -1.05)) else 0.; d = (-15, 0, bl) if t < ON + .2 or t > -.1 else (-9, -8, bl); look = 0. if f_ else T.ease(t, -1.4, -1.25) * (1 - T.ease(t, -.95, -.8))
    elif t < SN:
        talk = any(i0 - 3 <= i <= i0 + len(LP[n]) for n, i0 in ((n, round(at * FPS) + 9) for n, _, _, at, w in LINES if w == "s")); q, up, eyes = her(i, False); q = FG.press(q, t, PRESS); bl = 1. if any(abs(t - v) < .07 for v in (1.1, 3.1, 6.2, 10.6)) else 0.
        look = min(1, T.ease(t, 3.75, 3.9) * (1 - T.ease(t, b - .1, b + .05)) + T.ease(t, 7.4, 7.55) * (1 - T.ease(t, c - .1, c + .05)) + T.ease(t, 11.6, 11.75)); d = ((0, 1, bl) if talk else (-8, -10, bl)) if eyes else (0, 0, 0)
        if 1 <= t < PRESS[0] + .34: return K.put(BGI, look_at(q, d), 540 + (800 - 1948 * Z - CXI) * KZ, 960 + (T.BASE - 1190 * Z + she - up - CYI) * KZ, Z * KZ)          # the first press, close: the finger is the cause of everything after it
        cl = T.CL
    else:
        f_, t0 = None, SN; 
        for x0, x1, n_ in ((SN, 13.38, "anger"), (CH[0] + .17, CH[1] - .3, "surprise"), (CH[1] + .17, CH[2] - .3, "annoyed"), (CH[2] + .17, 16.62, "curious"), (16.62, 17.95, "love")):
            if t >= x0: t0 = x0
            if t >= x1: t0 = x1
            if x0 <= t < x1: f_ = n_
        cl = CP.client(f_, t, CH + (OFF_T,)); he += 9 * np.exp(-(t - t0) * 14) * np.cos((t - t0) * 26) * (t0 > SN); up = 0; q = T.SO; bl = 1. if any(abs(t - v) < .07 for v in (13.45, 15.5, 18.9)) else 0.; aside = t < CH[0] - .1 or 16.9 < t < 18.3 or t > OFF_T + .3
        d = (-15, 0, bl) if aside else (-9, -8, bl); look = 0. if f_ else T.ease(t, 17.95, 18.05) * (1 - T.ease(t, 18.25, 18.35)) + T.ease(t, 18.75, 18.9) * (1 - T.ease(t, 19.2, 19.32))          # he feels her eyes on him, looks down at her, and switches it off
    o = T.P.copy(); o[T.TY:T.TY + T.TH, T.TX:T.TX + T.TW] = screen_at(t, i); o = K.put(o, T.eyes_client(cl, look), 300 + dx - 755 * Z, T.BASE - 1073 * Z - he, Z); o = K.put(o, look_at(q, d), 800 - 1948 * Z, T.BASE - 1190 * Z + she - up, Z); o[T.BASE:] = T.P[T.BASE:]; return o
def compose(o, he, she, look, s, d):
    o = K.put(o, T.eyes_client(T.CL, look), 300 - 755 * Z, T.BASE - 1073 * Z - he, Z); o = K.put(o, T.eyes_sofia(s, *d), 800 - 1948 * Z, T.BASE - 1190 * Z + she, Z); o[T.BASE:] = T.P[T.BASE:]; return o
def sound():
    sr = 48000; m = np.zeros(int((DUR + N0 / FPS) * sr)); g = np.random.default_rng(8)
    def add(x, at, k): j = int((at + N0 / FPS) * sr); x = x[:len(m) - j]; m[j:j + len(x)] += x * k
    for n, _, _, at, _w in LINES: x, q = sf.read("v/%s.wav" % n); x = np.interp(np.arange(0, len(x) / q, 1 / sr), np.arange(len(x)) / q, x); add(x / np.abs(x).max(), at, .62)
    from scipy.signal import butter, sosfilt
    for p in (ON,) + PRESS + (SN,) + CH + (OFF_T,):
        u = np.arange(int(.035 * sr)) / sr; p != SN and add(np.sin(2 * np.pi * 1900 * u) * np.exp(-u * 160), p, .30); u = np.arange(int(.5 * sr)) / sr; (p != OFF_T) and add(sosfilt(butter(2, [2200, 7000], "band", fs=sr, output="sos"), g.standard_normal(len(u))) * np.minimum(u / .03, 1) * np.exp(-u * 6), p + .08, .16)
    sf.write("v/mix.wav", np.clip(m, -.89, .89), sr)
def small(i): cv2.setNumThreads(1); return cv2.resize(frame(i), (540, 960), interpolation=cv2.INTER_AREA).tobytes()
if __name__ == "__main__":
    out = ARG[0]
    if len(ARG) > 1: L = [cv2.resize(frame(round(float(q) * FPS))[180:1420], (376, 432), interpolation=cv2.INTER_AREA) for q in ARG[1:]]; n = 4; L += [L[0] * 0] * (-len(L) % n); cv2.imwrite(out, np.vstack([np.hstack(L[j:j + n]) for j in range(0, len(L), n)])); sys.exit()
    sound(); p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "540x960", "-r", str(FPS), "-i", "-", "-i", "v/mix.wav", "-c:v", "libx264", "-crf", "17", "-vf", "scale=out_color_matrix=bt709", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    for i in range(-N0, int(DUR * FPS)): p.stdin.write(small(i))
    p.stdin.close(); p.wait()
