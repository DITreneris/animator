"""E04 draft film v1, sound: voices dry, effects synthesised (cs_sfx, the series' own) on their contact drawings, the season's bed, room tone; loops.
  python3 e04_sound_v1.py <out.wav>          -> 28.0 s, 48 kHz mono float, before the master"""
import os, sys, math, json, subprocess, numpy as np, soundfile as sf
HERE = os.path.dirname(os.path.abspath(__file__)); S2 = os.path.normpath(os.path.join(HERE, "../..")); sys.path.insert(0, os.path.normpath(os.path.join(S2, "../src")))
import cs_sfx as X
SR, DUR = 48000, 28.0; N_ = int(SR * DUR); rng = np.random.default_rng(8); D = 1 / 15.
AT = {"1.1": 0, "1.2": .5, "1.3": 1.5, "2.1": 3, "4.1": 4.5, "4.2": 7.5, "4.3": 8.5, "4.4": 10.5, "5.1": 11.5, "5.1s": 12.5, "5.2": 13.5, "5.3": 14.5, "5.4": 15, "6.1": 17, "6.2": 18, "7.1": 19.5, "7.2": 21, "7.3": 22, "8.2": 23, "10.1": 24, "10.2": 26, "4.1p": 4.5, "10.1f": 24}          # 4.1p: the pop of 4.1; 10.1f: where the wave falls (v2 cuts both apart)
tt = lambda d: np.arange(int(d * SR)) / SR
lp = lambda x, k: np.convolve(x, np.ones(k) / k, mode="same")
db = lambda x, v: x / (np.sqrt(np.mean(x ** 2)) + 1e-9) * 10 ** (v / 20)
n = lambda d: rng.standard_normal(int(d * SR))
VOICES = [("don", "2.1", .12, -19.5), ("passer", "5.4", .36, -19.5)]


def paper(d, grain=22, seed=0):
    """paper running: crackle grains under a soft hiss"""
    x = n(d); x = (x - lp(x, 9)) * .35; g = np.random.default_rng(seed)
    for i in range(int(d * grain * 2)): a = int(g.uniform(0, .97) * len(x)); q = g.standard_normal(int(.012 * SR)); q = (q - lp(q, 5)) * np.exp(-np.arange(len(q)) / (.002 * SR)); m = min(len(q), len(x) - a); x[a:a + m] += q[:m] * g.uniform(.5, 2)
    return x * np.minimum(1, tt(d)[:len(x)] / .03) * np.minimum(1, (d - tt(d)[:len(x)]) / .05)
def shutter():
    a = tt(.16); c = lambda t0: (n(.16) - lp(n(.16), 6)) * np.exp(-np.maximum(0, a - t0) * 160) * (a >= t0); return c(0) + .8 * c(.07)
def thud(f=80, d=.35): t = tt(d); return np.sin(2 * np.pi * np.cumsum(f * (1 + .9 * np.exp(-t * 40))) / SR) * np.exp(-t * 14) + .35 * (n(d) - lp(n(d), 6)) * np.exp(-t * 90)
def slap(): t = tt(.12); return (n(.12) - lp(n(.12), 5)) * np.exp(-t * 55) + .7 * np.sin(2 * np.pi * 190 * t) * np.exp(-t * 45)
def bell(f, d=.5): t = tt(d); return sum(np.sin(2 * np.pi * f * m * t) * np.exp(-t * e) * g for m, e, g in ((1, 7, 1), (2.01, 12, .4), (3.9, 22, .2)))
def nope(): return np.concatenate([X.beep(392, .10), np.zeros(int(.02 * SR)), X.beep(262, .24)])


def build(parts=False):
    fx, vo = np.zeros(N_), np.zeros(N_)
    log = []
    def add(b, x, t, v):
        """v: the effect's loudness over its loudest 60 ms, dB"""
        w = int(.06 * SR); e = np.sqrt(np.convolve(x ** 2, np.ones(w) / w, mode="same").max()); x = x / (e + 1e-9) * 10 ** (v / 20); i = np.arange(len(x)) + int(t * SR); np.add.at(b, i % N_, x); log.append((round(t, 3), len(x) / SR, v))
    A = AT
    add(fx, shutter(), A["1.1"] + (2 if TAIL else 6) * D, -20); add(fx, nope(), A["1.1"] + 4 * D if TAIL else A["1.2"] + 3 * D, -19 if TAIL else -23)
    for shot, first, gap, num in (("1.3", .04, .50, 3), ("10.1", .0, .488, 3 if "b5" in A else 4)): [add(fx, X.step(), A[shot] + first + gap * i, -27) for i in range(num)]
    [add(fx, X.step(), A["10.2"] + .03 + .265 * i, -34) for i in range(7)]
    add(fx, X.whoosh(.22), A["2.1"] + .16, -32)
    add(fx, X.whoosh(.32), A["4.1"] + .60, -28); add(fx, bell(1318, .4), A["4.1"] + .90, -27)
    [add(fx, X.pop(520 + 60 * i), A["4.1"] + 1.30 + .13 * i, -28) for i in range(4)]; [add(fx, X.pop(700 + 70 * i), A["4.1"] + 1.93 + .09 * i, -28) for i in range(6)]
    add(fx, X.pop(300), A["4.1p"] + 2.73, -17); add(fx, slap(), A["4.1p"] + 2.73, -21); add(fx, thud(150, .2), A["4.1p"] + 2.86, -23)
    add(fx, X.whoosh(.26), A["4.2"] + .20, -27); add(fx, thud(95, .3), A["4.2"] + .55, -20); add(fx, thud(105, .25), A["4.2"] + .80, -24); [add(fx, bell(f, .5), A["4.2"] + .24 + .07 * i, -28) for i, f in enumerate((1047, 1319, 1568))]
    add(fx, paper(1.24, 26, 1), A["4.3"], -23); add(fx, X.tape(.18), A["4.3"] + 1.27, -21); add(fx, thud(120, .2), A["4.3"] + 1.27, -23); add(fx, X.tape(.14), A["4.3"] + 1.63, -24)
    add(fx, X.whoosh(.2), A["4.4"] + .10, -27); [add(fx, X.key(), A["4.4"] + .62 + .385 * i, -26) for i in range(1)]; add(fx, X.key(), A["4.4"] + .24, -22)
    add(fx, X.scratch(.48), A["5.1"] + .14, -23); add(fx, X.scratch(.62), A["7.2"] + .10, -22)
    add(fx, X.whoosh(.3), A["5.1s"] + .06, -28); add(fx, slap(), A["5.1s"] + 5 * D, -15); add(fx, thud(130, .2), A["5.1s"] + 5 * D, -19); add(fx, bell(1760, .5), A["5.1s"] + 5 * D + .02, -26)
    [add(fx, X.step(), A["5.2"] + .05 + .31 * i, -23) for i in range(3)]; add(fx, paper(1.0, 14, 2), A["5.2"], -29); add(fx, paper(.62, 34, 3), A["5.3"] - .15, -24); add(fx, X.whoosh(.35), A["5.3"] + .12, -28)
    [add(fx, X.step(), A["5.4"] + t, -26) for t in (.05, .13, .32, .38, 1.84, 1.92)]
    if not TAIL: add(fx, paper(.72, 22, 4), A["6.1"] + .10, -24); add(fx, X.tap(150), A["6.1"] + .84, -24)
    x = n(1.5); mur = lp(x - lp(x, 40), 14) * (.45 + .55 * np.clip(np.sin(2 * np.pi * 3.1 * tt(1.5)) + .4 * np.sin(2 * np.pi * 5.3 * tt(1.5) + 1), 0, 1)); add(fx, mur * np.minimum(1, tt(1.5) / .05) * np.minimum(1, (1.5 - tt(1.5)) / .1), A["6.2"], -38)        # the TV: a murmur, no words
    [add(fx, paper(.16, 26, 5 + i), A["6.2"] + .15 + .385 * i, -31) for i in range(0 if TAIL else 3)]
    if not TAIL: add(fx, X.rustle(.3), A["7.1"] + .52, -31); add(fx, X.key(), A["7.1"] + .86, -23)
    if "7.3" in A: add(fx, X.whoosh(.24), A["7.3"] + .14, -30); add(fx, thud(110, .3), A["7.3"] + 6 * D, -17); add(fx, X.key(), A["7.3"] + 6 * D, -19); add(fx, np.concatenate([X.beep(659, .09), X.beep(988, .2)]), A["7.3"] + 8 * D, -25)
    add(fx, thud(85, .3), A["8.2"] + 6 * D, -16); add(fx, slap(), A["8.2"] + 6 * D, -20); add(fx, bell(1568, .8), A["8.2"] + 7 * D, -21); add(fx, bell(2093, .8), A["8.2"] + 8 * D, -22)
    t = tt(.5); add(fx, np.sin(2 * np.pi * np.cumsum(430 - 170 * t / .5) / SR) * np.minimum(1, t / .03) * np.minimum(1, (.5 - t) / .15), A["10.1f"] + 1.42, -29)          # the wave falls
    [add(fx, X.key(), A["10.2"] + q, -31) for q in (.0, .10)]; add(fx, nope(), A["10.2"] + 5 * D, -21)
    MORE(add, A)
    duck, fd = np.ones(N_), np.ones(N_); spans = []
    for f, shot, at, v in VOICES:
        a, r = sf.read(os.path.join(HERE, "voices", f + ".wav")); a = np.interp(np.arange(int(len(a) * SR / r)) / SR, np.arange(len(a)) / r, a); t0 = A[shot] + at; i = int(t0 * SR); vo[i:i + len(a)] += db(a, v); i0, i1 = int((t0 - .08) * SR), i + len(a) + int(.10 * SR); duck[i0:i1] = 10 ** (-7.5 / 20); fd[i0:i1] = .6; spans.append((f, t0, t0 + len(a) / SR))
    # the bed: Ruby's 120 BPM groove is hers; the season's e17-bed-2 (the steady one), 28 s of its body, its tail folded over its head for the seam
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", os.path.join(S2, "music-bank", BED[0]), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout; m = np.frombuffer(raw, np.float32).astype(float); m = LONG(m); s0 = int(BED[1] * SR); c = int(BED[2] * SR); mus = m[s0:s0 + N_].copy(); k = np.sin(np.linspace(0, np.pi / 2, c)); mus[:c] = mus[:c] * k + m[s0 + N_:s0 + N_ + c] * np.cos(np.linspace(0, np.pi / 2, c)); mus = db(mus, -24.5)
    hold = np.ones(N_); t = np.arange(N_) / SR
    hold *= 1 - .75 * np.clip((t - A["10.1f"] - 1.42) / .08, 0, 1) * np.clip((A["10.2"] + .40 - t) / .15, 0, 1)          # the wave falls: the music steps back until his 0 has landed
    room = db(lp(rng.standard_normal(N_ + 2 * SR), 30), -55); q = np.linspace(0, 1, SR); room2 = room[:N_].copy(); room2[:SR] = room2[:SR] * np.sqrt(q) + room[N_:N_ + SR] * np.sqrt(1 - q)
    mix = vo + mus * lp(np.pad(duck * hold, 1200, mode="wrap"), 2400)[1200:-1200] + fx * lp(np.pad(fd, 600, mode="wrap"), 1200)[600:-600] + room2; return (mix, vo, fx, mus * duck * hold, spans, log) if parts else mix
MORE = lambda add, A: None
LONG = lambda m: m
TAIL = False       # v2: the contract's tail has its own sounds (e04_sound_v2.tail)
BED = ("e17/e17-bed-2.mp3", 6.0, 1.5)


if __name__ == "__main__":
    mix, vo, fx, mus, spans, log = build(True); sf.write(sys.argv[1], mix.astype(np.float32), SR, subtype="FLOAT"); L = lambda x: 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9)
    for f, a, b in spans: i, j = int(a * SR), int(b * SR); print("%-7s %.2f-%.2f voice %.1f  music %.1f  effects %.1f dB" % (f, a, b, L(vo[i:j]), L(mus[i:j]), L(fx[i:j])))
