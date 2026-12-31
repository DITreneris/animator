"""E04 film v2, sound: v1's effects on their own drawings, the twelve new lines, small foley under the talking shots.
  python3 e04_sound_v2.py <out.wav>"""
import os, sys, numpy as np, soundfile as sf
import e04_film_v2 as F, e04_sound_v1 as S
A = dict(F.AT); A["2.1"] = A["d1"] - .02; A["4.1p"] = A["4.1b"] - 2.6; A["10.1f"] = A["b5"] + .96 - 1.42
S.BED = ("e17/e17-bed-2.mp3", .35, 1.0); S.AT = A; S.DUR = F.DUR; S.N_ = int(round(S.SR * F.DUR)); S.VOICES = [(f, shot, at, {"passer": -19.5}.get(f, -19.0)) for shot, L in F.SAY.items() for f, t, at in L]
def more(add, A):
    X = S.X; W = lambda d, t, v: add_(X.whoosh(d), t, v)
    add_ = lambda x, t, v: add(FX[0], x, t, v)
    W(.16, A["b1"] + .18, -31); add_(X.rustle(.2), A["b1"] + .30, -33); add_(X.pop(620), A["d1"] + .20, -25); add_(S.thud(170, .14), A["b2"] + .20, -25); W(.2, A["d2"] + .08, -33); W(.24, A["d2"] + F.SAY["d2"][1][2] - .10, -29); W(.2, A["b3"] + .08, -29); add_(S.thud(170, .14), A["b3"] + 1.08, -27)
    add_(X.rustle(.25), A["b4"] + .66, -31); add_(X.key(), A["d3"] + 1.16, -31); add_(X.rustle(.2), A["d4"] + .02, -33); add_(S.thud(170, .14), A["b5"] + 1.0, -28)
    tail(add_, W, A); W(.26, A["1.1"] + 8.4 / 15, -20); add_(X.tap(150), A["1.1"] + 10.5 / 15, -24); W(.34, A["10.2"] + 24.4 / 15, -21); add_(X.pop(560), A["1.1"] + 4 / 15, -23)
def creak(d, f0, f1):
    """the door under strain: a stick-slip buzz that climbs"""
    t = S.tt(d); f = f0 + (f1 - f0) * (t / d) ** 1.5; p = np.cumsum(f) / S.SR; x = np.exp(-(p % 1) * 9) * np.sin(2 * np.pi * np.cumsum(f * 9) / S.SR); return x * np.sin(np.pi * np.clip(t / d, 0, 1)) ** .5
def tail(add_, W, A):
    """rolls in, hits the door, two pulls, the pop, Don's head, the desk; the pen"""
    X = S.X; f = lambda shot, d: A[shot] + d / 15.
    for i in range(4): add_(S.paper(.11, 26, 40 + i), f("6.1", .5 + 1.8 * i), -24)
    add_(S.thud(120, .22), f("6.1", 8), -19); add_(S.paper(.10, 30, 50), f("6.1", 8), -25); add_(creak(.26, 34, 62), f("6.1", 13.2), -21); add_(S.thud(150, .14), f("6.1", 14), -18); add_(creak(.30, 40, 96), f("6.1", 17.4), -24)
    add_(X.pop(420), f("6.1", 21), -15); add_(S.slap(), f("6.1", 21), -20); add_(S.thud(105, .25), f("6.1", 23), -21); add_(S.thud(105, .16), f("6.1", 24.5), -27)
    add_(creak(.22, 40, 70), f("6.2", .4), -30); W(.22, f("6.2", 5), -26); add_(X.pop(300), f("6.2", 8), -11); add_(S.slap(), f("6.2", 8), -11); W(.3, f("6.2", 9.5), -31); add_(S.thud(140, .2), f("6.2", 14), -17); add_(S.paper(.12, 28, 60), f("6.2", 14), -26); add_(S.thud(140, .1), f("6.2", 16), -28)
    add_(X.rustle(.2), f("7.1", 5.6), -30); add_(X.key(), f("7.1", 8), -23)
FX = [None]
def longer(m, out=34.75, lo=3.0, hi=28.0):       # 34.75 (31 Dec): under "He signed.", match .77; 38.0 was .53
    """the bed goes back once where it sounds the same: the best match of the 1.5 s before `out`, joined over 60 ms"""
    k = 8; a = m[::k]; r = S.SR // k; q = a[int((out - 1.5) * r):int(out * r)]; w = a[int(lo * r):int(hi * r)]; import scipy.signal as sg; c = sg.fftconvolve(w, q[::-1], mode="valid"); e = np.sqrt(np.convolve(w ** 2, np.ones(len(q)), mode="valid") + 1e-9); i = int(np.argmax(c / e)); back = int(lo * S.SR) + i * k + len(q) * k; o = int(out * S.SR); f = int(.06 * S.SR); t = np.linspace(0, np.pi / 2, f)
    print("bed: %.2f s goes back to %.2f s, match %.2f" % (out, back / S.SR, float((c / e)[i] / np.sqrt((q ** 2).sum())))); return np.r_[m[:o], m[o:o + f] * np.cos(t) + m[back:back + f] * np.sin(t), m[back + f:int(45.6 * S.SR)]]
S.LONG = longer; S.TAIL = True
if __name__ == "__main__":
    def M_(add, A_):
        import inspect; fr = inspect.currentframe().f_back; FX[0] = fr.f_locals["fx"]; more(add, A_)
    S.MORE = M_; mix, vo, fx, mus, spans, log = S.build(True); sf.write(sys.argv[1], mix.astype(np.float32), S.SR, subtype="FLOAT"); L = lambda x: 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9)
    for f, a, b in spans: i, j = int(a * S.SR), int(b * S.SR); print("%-8s %.2f-%.2f voice %.1f music %.1f effects %.1f" % (f, a, b, L(vo[i:j]), L(mus[i:j]), L(fx[i:j])))
