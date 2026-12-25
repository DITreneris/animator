"""Word of Mouth #1 "Dr. Otto": rough v1: the board's sketches (v3 1a-6a, v4 6b-7b) cut to the recorded lines, to hear the tempo. Not animation: held stills, small pushes, the falling plaster and the shakes move.
    E02_DIR=... python3 wom_01_rough_v1.py -> board/wom_01_rough_v1.mp4"""
import os, sys, subprocess
import cv2, numpy as np, soundfile as sf, scipy.signal as sg
import wom_01_board_v4 as B
A, F, W, HH, H = B.A, B.F, B.W, B.HH, B.A.H; FPS, SR = 30, 48000; B.OT_FALL, B.OT_AFTER = 17, 21; R = np.random.default_rng(7)
def L(n):
    a, sr = sf.read(os.path.join(H, "voices01", n + ".wav")); a = F.tight(a.astype(np.float32), sr); a = F.up(a, sr) if sr != SR else a; return a / np.sqrt((a ** 2).mean()) * .11
VO = {k: L(n) for k, n in dict(teeth="ruby_teeth", much="otto_how_much", chair="vale_empty_chair", life="ruby_changed", need="client_need_that", sue="client_friday_or_i_sue", sell="client_sell_him").items()}
rd = lambda n: cv2.imread(os.path.join(A.OUT, n + ".png")); plain = {}
_say = A.say; A.say = lambda im, *a, **k: im                                   # the same stills without their bubble, for before and after the line
P_ = dict(teeth=A.s2a(), much=A.s3(0), sue=B.after("", 0), sell=B.after("", 1)); P_["need"] = A.sore(rd("_off_cu")); A.say = _say
base6 = B.patient(B.with_otto(B.surgery(), B.OT_FALL)); base6a = B.patient(B.with_otto(B.surgery(), 8))
# id, still, still with its line, line, pad, tail, push (px of width over the shot), min length
S = [("1a", rd("01_1a"), None, None, .75, 0, 0), ("1b", rd("02_1b"), None, None, 1.35, 0, 30), ("2a", P_["teeth"], rd("03_2a"), "teeth", .15, .15, 0), ("2b", rd("04_2b"), None, None, .95, 0, 60),
     ("3a", P_["much"], rd("05_3a"), "much", .45, .15, 0), ("3b", P_["much"], rd("06_3b"), "chair", .25, .30, 0), ("3c", rd("07_3c"), None, None, .9, 0, 0),
     ("4a", rd("08_4a"), None, None, 1.0, 0, 40), ("4b", rd("09_4b"), None, None, 1.15, 0, 40), ("4c", rd("10_4c"), None, None, 1.3, 0, 0),
     ("5a", rd("11_5a"), None, "life", .15, .15, 40), ("5b", P_["need"], rd("12_5b"), "need", .35, .3, 0),
     ("6a", rd("13_6a"), None, None, .95, 0, 90), ("6b", "drill", None, None, 1.75, 0, 0), ("6c", P_["sue"], rd("v4_6c"), "sue", .75, .35, 0), ("6d", P_["sell"], rd("v4_6d"), "sell", .4, .35, 0),
     ("7a", "hum", None, None, 1.05, 0, 0), ("7b", rd("v4_7b"), None, None, 1.35, 0, 0), ("7c", "out", None, None, .35, 0, 0)]
T, t = {}, 0
for s in S:
    d = round((s[4] + (len(VO[s[3]]) / SR if s[3] else 0) + s[5]) * FPS); T[s[0]] = (t, d, t + round(s[4] * FPS)); t += d
N = t; hum = [B.vale(0), None]; flat7 = rd("v4_7b")
CH = [(420, 420, 3.2), (560, 610, 2.3), (330, 690, 1.7), (500, 790, 1.4), (610, 330, 1.5), (250, 520, 1.2)]
def frame(f):
    s = [q for q in S if T[q[0]][0] <= f < sum(T[q[0]][:2])][0]; t0, d, l0 = T[s[0]]; g = f - t0; im = s[1]; sh = 0
    if s[3] and s[2] is not None and l0 - 2 <= f < l0 + len(VO[s[3]]) / SR * FPS + 6:
        im = s[2]
    if str(s[1])[:5] == "drill":                                                        # he drills; from 0.7 s the ceiling answers
        im = base6a if g < 18 else base6; sh = (g % 2 * 2 - 1) * (4 if g < 18 else 9); q = g - 20; im = B.word(im, "DR" + "R" * min(5, 1 + g // 5), 90, 1500, 190, -.08, (.95, .93, .88))
        if q >= 0:
            im = B.dust(im, [(470 + np.sin(k * 2.1) * 90, min(860, 120 + k * 60 + q * 14), 30 + k * 3, .5) for k in range(10)]); im = F.bits(im, [(x, -60 - 90 * i + 1.1 * (q - 2 * i) ** 2 * 2.2, k, q * .16 + i, 0) for i, (x, y, k) in enumerate(CH) if q > 2 * i and -60 - 90 * i + 2.4 * (q - 2 * i) ** 2 < 830 + 60 * (i % 2)])
    elif str(s[1])[:5] == "hum":
        im = hum[0]; sh = (g % 2 * 2 - 1) * 2
    elif str(s[1])[:5] == "out":
        u = min(1, (g + 1) / 5); return cv2.addWeighted(flat7, 1 - u, S[0][1], u, 0) if g >= 4 else cv2.convertScaleAbs(flat7, alpha=1 - .5 * u)
    z = s[6] * g / d; hit = {"4c": 14, "6c": 0, "7b": 12, "1b": 0}.get(s[0], 0); sh += hit * [1, -.8, .5, -.3, .1][g] if g < 5 and hit else 0
    return F.crop(im, z / 2, z * .8 + sh, W - z) if z or sh else im
def mix():
    a = np.zeros(int(N / FPS * SR) + SR, np.float32); r = R; tt = lambda d: np.arange(int(d * SR)) / SR; bp = lambda x, lo, hi: sg.sosfilt(sg.butter(2, (lo, hi), "band", fs=SR, output="sos"), x).astype(np.float32); nz = lambda x: r.normal(0, 1, len(x))
    def at(f, x, g=1.):
        i = int(f / FPS * SR); a[i:i + len(x)] += g * x[: len(a) - i]
    a += bp(nz(a), 60, 500) * .004; T0 = lambda k: T[k][0]
    for s in S:
        if s[3]:
            at(T[s[0]][2], VO[s[3]] if s[0] != "5a" else bp(VO["life"], 200, 7000))
    x = tt(1.1); ting = (np.sin(2 * np.pi * 2093 * x) + .5 * np.sin(2 * np.pi * 3136 * x)) * np.exp(-x * 5); at(T0("1b"), ting, .11); at(T0("7b") + 10, ting, .09); x = tt(.9); at(T0("2b") + 4, (np.sin(2 * np.pi * 1568 * x) + .4 * np.sin(2 * np.pi * 3140 * x)) * np.exp(-x * 6), .07)
    x = tt(.35); at(T0("3c") + 4, bp(nz(x), 400, 2500) * np.sin(np.pi * x / .35), .10)                                  # the statuette slides
    x = tt(.05)
    for k in (6, 13, 20):
        at(T0("4b") + k, bp(nz(x), 700, 4000) * np.exp(-x * 70), .22)                                                   # chewing
    x = tt(.30); at(T0("4c"), bp(nz(x), 1200, 8000) * np.exp(-x * 45) * 1.4 + np.sin(2 * np.pi * 180 * x) * np.exp(-x * 30), .55)
    x = tt(T["6b"][1] / FPS + .8); f_ = 330 + 60 * np.sin(2 * np.pi * 5 * x) + 90 * (x > .8); ph = np.cumsum(f_) / SR; dr = bp(sg.sawtooth(2 * np.pi * ph) + .5 * sg.sawtooth(2 * np.pi * 7.02 * ph), 300, 7000) * np.minimum(1, x * 4); e = (T0("6b") - T0("6a")) / FPS * .25; at(T0("6b") - 24, dr, .075)
    for i in range(6):
        y = tt(.25); at(T0("6b") + 34 + 3 * i, np.sin(2 * np.pi * (95 + 12 * i) * y * np.exp(-y * 3)) * np.exp(-y * 20) + .5 * bp(nz(y), 300, 3000) * np.exp(-y * 28), .38)
    y = tt(1.); at(T0("6b") + 26, bp(nz(y) * (r.random(len(y)) > .98), 900, 7000) * np.exp(-y * 2.5), 1.0)
    y = tt(T["7a"][1] / FPS); ph = np.cumsum(330 + 60 * np.sin(2 * np.pi * 5 * y)) / SR; at(T0("7a"), bp(sg.sawtooth(2 * np.pi * ph), 80, 420) * np.minimum(1, y * 5), .10)      # the same drill through the floor
    y = tt(.25); at(T0("7b"), np.sin(2 * np.pi * 95 * y * np.exp(-y * 3)) * np.exp(-y * 20) + .5 * bp(nz(y), 300, 3000) * np.exp(-y * 28), .5); y = tt(.04); at(T0("7c"), bp(nz(y), 800, 5000) * np.exp(-y * 150), .4)
    return a[: int(N / FPS * SR)]
if __name__ == "__main__":
    w = "/tmp/wom01.wav"; sf.write(w, mix(), SR); out = os.path.join(H, "board", "wom_01_rough_v1.mp4")
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1080x1920", "-r", "30", "-i", "-", "-i", w, "-af", "loudnorm=I=-14:TP=-2:LRA=9,aresample=48000", "-vf", "scale=720:1280:out_color_matrix=bt709:out_range=tv", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out], stdin=subprocess.PIPE); G = []
    for f in range(N):
        i = np.ascontiguousarray(frame(f)[..., :3]); p.stdin.write(i.tobytes())
        if f % 15 == 7:
            G.append(cv2.resize(i, (216, 384), interpolation=cv2.INTER_AREA))
    p.stdin.close(); p.wait(); G += [np.full_like(G[0], 255)] * (-len(G) % 13); cv2.imwrite("/tmp/g1.png", np.vstack([np.hstack(G[k:k + 13]) for k in range(0, len(G), 13)])); print("%.2f s" % (N / FPS), {k: round(v[0] / FPS, 2) for k, v in T.items()})
