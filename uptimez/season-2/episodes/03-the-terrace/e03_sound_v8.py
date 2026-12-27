"""E03 film v8, sound (v7 with the new line): the love theme plays only while the red lamp is on; effects synthesised (cs_sfx) on their drawings; voices dry; the city under all.
  python3 e03_sound_v8.py <out.wav>   34.0 s, 48 kHz mono float, before the master"""
import os, sys, subprocess, numpy as np, soundfile as sf
HERE = os.path.dirname(os.path.abspath(__file__)); S2 = os.path.normpath(HERE + "/../.."); sys.path.insert(0, S2 + "/../src")
import cs_sfx as X
SR, DUR = 48000, 34.0; N = int(SR * DUR); rng = np.random.default_rng(3); D = 1 / 15.
AT = {n: a * D for n, a in {'1': 0, '2': 9, 'lens': 23, 'dive': 47, 'date': 56, 'enter': 73, 'sit': 99, 'flirt': 130, 'busy': 148, '4': 163, 'ins': 187, '5': 201, '6': 211, '8': 235, '8b': 246, 'drop': 259, '9': 265, '10': 273, 'off': 300, '12': 345, '13': 366, '14': 391, 'trio': 400, 'sign': 430, 'leave': 452, '16': 484}.items()}
VOICES = [("perfect", "lens", 10, -19), ("interrupting", "enter", 9, -19.5), ("signature", "sit", 6, -19.5), ("dinner", "flirt", 5, -19.5), ("busy", "busy", 2, -19), ("oops", "8b", 3, -19.5), ("anything", "sign", 4, -19), ("bestdate", "leave", 2, -19), ("friend_v8", "4", 4, -19.5), ("paying", "10", 2, -19), ("thoughtful", "12", 4, -19.5)]; OFF, ON = AT["off"] + 4 * D, AT["off"] + 33 * D
tt = lambda d: np.arange(int(d * SR)) / SR
n = lambda d: rng.standard_normal(int(d * SR))
def lp(x, k): c = np.cumsum(np.pad(x, (k // 2 + 1, k - k // 2 - 1), mode="edge")); return (c[k:] - c[:-k])[:len(x)] / k if len(c) - k >= len(x) else np.convolve(x, np.ones(k) / k, "same")
db = lambda x, v: x / (np.sqrt(np.mean(x ** 2)) + 1e-9) * 10 ** (v / 20)
env = lambda x, a, b: x * np.minimum(1, tt(len(x) / SR)[:len(x)] / a) * np.minimum(1, (len(x) / SR - tt(len(x) / SR)[:len(x)]) / b)
def liquid(d, seed=0):
    """pouring: soft noise and many small rising bubbles"""
    g = np.random.default_rng(seed); x = n(d); x = (lp(x, 7) - lp(x, 60)) * .5
    for _ in range(int(d * 38)): a = g.uniform(0, max(.01, d - .07)); q = tt(.055); f = g.uniform(420, 1100); s = np.sin(2 * np.pi * (f * q + f * 5 * q * q)) * np.exp(-q * 70) * np.sin(np.minimum(1, q / .004) * np.pi / 2); i = int(a * SR); x[i:i + len(s)] += s[:len(x) - i] * g.uniform(.4, 1.3)
    return env(x, .04, .06)
def drip(f=900): q = tt(.09); return np.sin(2 * np.pi * (f * q + 3800 * q * q)) * np.exp(-q * 48)
def splat(): q = tt(.34); a = n(.34); return (lp(a, 5) - lp(n(.34), 40)) * np.exp(-q * 15) + 1.1 * np.sin(2 * np.pi * (150 * q - 90 * q * q)) * np.exp(-q * 20) + np.pad(drip(700), (int(.10 * SR), 0))[:len(q)] if False else (lp(a, 5) - lp(a, 40)) * 2.2 * np.exp(-q * 15) + .9 * np.sin(2 * np.pi * (150 * q - 90 * q * q)) * np.exp(-q * 20)
def ding(f=2093, d=1.1): q = tt(d); return sum(np.sin(2 * np.pi * f * m * q) * np.exp(-q * e) * g for m, e, g in ((1, 4.2, 1), (2.76, 9, .45), (5.4, 18, .2)))
def clack(f=1500): q = tt(.07); return (n(.07) - lp(n(.07), 6)) * np.exp(-q * 160) + .9 * np.sin(2 * np.pi * f * q) * np.exp(-q * 110)
def paper(d, k=16, seed=0):
    g = np.random.default_rng(seed); x = n(d); x = (x - lp(x, 9)) * .3
    for _ in range(int(d * k * 2)): a = int(g.uniform(0, .95) * len(x)); q = g.standard_normal(int(.012 * SR)); q = (q - lp(q, 5)) * np.exp(-np.arange(len(q)) / (.002 * SR)); m = min(len(q), len(x) - a); x[a:a + m] += q[:m] * g.uniform(.5, 2)
    return env(x, .02, .05)
def cloth(d=.2): x = n(d); return (lp(x, 9) - lp(x, 80)) * np.sin(np.pi * tt(d)[:len(x)] / d) ** 2
def rush(d, up): x = n(d); q = tt(d) / d; a, b = lp(x, 60), lp(x, 12); k = q if up else 1 - q; return (a * (1 - k) * 2.2 + (b - a) * k) * np.sin(np.pi * q ** (1.5 if up else .7)) ** 1.5


FXD = S2 + "/fx/terrace/"
def rec(name, a=0., b=None, fade=.02):
    """one of the Runway recordings, a cut of it (seconds), with short fades"""
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", FXD + name + ".mp3", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout; x = np.frombuffer(raw, np.float32).astype(float)[int(a * SR):int(b * SR) if b else None].copy(); k = min(int(fade * SR), len(x) // 3); x[:min(k, 96)] *= np.linspace(0, 1, min(k, 96)); x[-k:] *= np.linspace(1, 0, k); return x


def build():
    fx, vo = np.zeros(N), np.zeros(N); log = []
    def add(x, t, v): w = int(.06 * SR); e = np.sqrt(np.convolve(x ** 2, np.ones(w) / w, "same").max()) if len(x) < SR * 3 else x.std(); i = np.arange(len(x)) + int(t * SR); np.add.at(fx, i % N, x / (e + 1e-9) * 10 ** (v / 20)); log.append((round(t, 2), len(x) / SR, v))
    A = AT
    add(rec("wine-pour", 0, 2.1, .3), 0, -20); add(rec("wine-splash", .22, .7), A["2"] + 5 * D, -21); [add(drip(500), A["lens"] + t, -28) for t in (.55, 1.1)]                                            # his fright
    add(ding(1318, .5), A["lens"] + 2 * D, -23); add(ding(2093, .8), A["lens"] + 7 * D, -20); add(cloth(.14), A["lens"] + 12 * D, -31); add(ding(1760, .5), A["lens"] + 16 * D, -23)                                    # the lens, the grin, the hand, the wider grin
    add(rush(.8, True), A["dive"] - .05, -23)
    ST = (.19, .64, 1.14, 1.61, 2.09, 2.59); cnt = [0]
    def heel(t, v): k = ST[cnt[0] % 6]; cnt[0] += 1; add(rec("high-heels-on-wood", k, k + .27, .08), t, v + 2)
    add(cloth(.2), A["date"] + D, -30); add(ding(1318, .7), A["date"] + 3 * D, -24); add(ding(1568, .8), A["date"] + 9 * D, -25)                                                # two of them, and it goes well
    [heel(A["enter"] + k * D, v) for k, v in ((0, -25), (2, -22), (4, -20), (6, -17))]; add(clack(210), A["enter"] + 7 * D, -15); [add(ding(3100 + 300 * i, .3), A["enter"] + (7.3 + .8 * i) * D, -29) for i in range(3)]; add(paper(.2, 20, 21), A["enter"] + 9 * D, -27)
    add(X.whoosh(.2), A["sit"], -25); add(rec("folder-slap", .33, .75, .1), A["sit"] + 4 * D, -12)      # the folder on his dinner
    add(cloth(.18), A["flirt"] + D, -29); add(ding(1760, .5), A["flirt"] + 3 * D, -24); add(cloth(.18), A["flirt"] + 10 * D, -29); add(ding(2093, .6), A["flirt"] + 12 * D, -23)
    add(paper(.26, 26, 23), A["sign"], -22); add(rec("pen-signature", .1, .62, .04), A["sign"] + 6 * D, -18); add(paper(.24, 30, 25), A["sign"] + 14 * D, -19); add(ding(2093, .9), A["leave"], -23)
    [heel(A["leave"] + k * D, v) for k, v in ((17, -19), (19, -20), (21, -22), (23, -25), (25, -28))]; add(cloth(.2), A["leave"] + 26 * D, -29)
    add(paper(.22, 24, 4), A["4"] + 3 * D, -26); add(paper(.2, 24, 5), A["ins"] + 1.5 * D, -25); add(rec("folder-slap", .33, .6, .08), A["ins"] + 4 * D, -16); add(paper(.35, 30, 6), A["ins"] + 4.3 * D, -21); add(paper(.3, 14, 7), A["5"] + D, -28)
    [add(cloth(.16), A["6"] + k * D, -32) for k in (0, 8)]; add(rec("spoon-on-glass"), A["6"] + 12.4 * D, -18); add(rec("spoon-on-glass"), A["6"] + 17.7 * D, -15); add(X.whoosh(.3), A["6"] + 20 * D, -26); add(rec("wine-splash", .22, .85, .1), A["8"] + 2 * D, -12); add(clack(1200), A["8b"], -25); add(drip(520), A["8b"] + .7, -28)
    add(rush(.55, False), A["drop"], -23); [add(paper(.09, 30, 10 + i), A["9"] + .13 * i, -25) for i in range(4)]; w_ = rec("wine-splash", .22, .6); add(lp(w_, 14) - lp(w_, 90), A["9"] + 3 * D, -22)          # the same hit, small, out of his set
    add(clack(900), OFF, -12); add(clack(260), OFF + .05, -15); t = tt(.35); add(np.sin(2 * np.pi * np.cumsum(520 - 900 * t)[:len(t)] / SR) * np.exp(-t * 9), OFF + .02, -29)     # the lamp, and the show going down with it
    [add(cloth(.2), OFF + .95 + .4 * i, -36) for i in range(2)]; add(clack(900), ON, -16); add(ding(1568, .7), ON + .03, -24)
    [add(cloth(.16), A["12"] + t, -30) for t in (.05, .32)]; [add(drip(640), A["12"] + t, -31) for t in (.6, 1.5)]
    add(cloth(.2), A["13"] + 3 * D, -28); add(X.whoosh(.26), A["13"] + 8 * D, -23); add(splat(), A["13"] + 11 * D, -17)
    def squeak(f, d): q = tt(d); u = q / d; x = np.sin(2 * np.pi * np.cumsum(f * (1 + .35 * np.sin(np.pi * u))) / SR) * (1 + .5 * np.sin(2 * np.pi * 46 * q)); y = n(d); return (x * .5 + (lp(y, 6) - lp(y, 50)) * 1.2) * np.sin(np.pi * u) ** .7
    add(squeak(820, .24), A["13"] + 15 * D, -20); add(squeak(980, .24), A["13"] + 20 * D, -19); add(cloth(.3), A["14"] + D, -25); add(drip(420), A["trio"] + D, -24); add(ding(1318, .5), A["trio"] + 7 * D, -22); add(ding(2093, .8), A["trio"] + 11 * D, -19); add(ding(1760, .8), A["trio"] + 13 * D, -21); [add(clack(1900), A["trio"] + k * D, -30) for k in (22, 25)]
    add(rec("wine-pour", .3, 2.1, .3), A["16"], -20); [add(drip(500), A["16"] + t, -28) for t in (.5, 1.2)]; add(rush(1.05, True), A["16"] + 10 * D, -25)
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", S2 + "/music-bank/terrace/terrace-romance-b-bolero.mp3", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout; m = np.frombuffer(raw, np.float32).astype(float); g = m[:16 * SR].copy(); c = int(.012 * SR); g[-c:] *= np.linspace(1, .0, c); g[:c] *= np.linspace(0, 1, c)
    i = np.arange(N); t = i / SR; mus = np.where(t < ON - .01, g[i % len(g)], g[(i - N) % len(g)]); mus = db(mus, -27.0); on = np.where(t < OFF + 1, np.clip((OFF + .03 - t) / .05, 0, 1), np.clip((t - ON) / .02, 0, 1))
    room = lp(mus, 40) * .0; far = np.clip((t - A["9"]) / .02, 0, 1) * np.clip((A["off"] - t) / .02, 0, 1); q = lp(mus, 14); q = (q - lp(mus, 90)) * 1.1; mus = mus * (1 - far) + q * .8 * far                                         # in Dad's office the show comes from the set
    duck, fd, spans = np.ones(N), np.ones(N), []
    for f, s, d, v in VOICES: a, r = sf.read(HERE + "/voices/%s.wav" % f); a = np.interp(np.arange(int(len(a) * SR / r)) / SR, np.arange(len(a)) / r, a); t0 = A[s] + d * D; j = int(t0 * SR); vo[j:j + len(a)] += db(a, v); a0, a1 = int((t0 - .08) * SR), j + len(a) + int(.1 * SR); duck[a0:a1] = 10 ** (-8 / 20); fd[a0:a1] = .55; spans.append((f, t0, t0 + len(a) / SR))
    z = rng.standard_normal(N + SR); air = lp(z, 90) + .15 * lp(z, 12); e = np.linspace(0, 1, SR); a2 = air[:N].copy(); a2[:SR] = a2[:SR] * np.sqrt(e) + air[N:] * np.sqrt(1 - e); air = db(a2, -46) * (1 - .7 * far)
    sm = lambda x, k: lp(np.pad(x, k, mode="wrap"), k)[k:k + N]; mus = mus * sm(duck, 2400) * on; fx = fx * sm(fd, 1200); return vo + mus + fx + air, vo, mus, fx, spans, log
if __name__ == "__main__":
    mix, vo, mus, fx, spans, log = build(); sf.write(sys.argv[1], mix.astype(np.float32), SR, subtype="FLOAT"); L = lambda x: 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9)
    for f, a, b in spans: i, j = int(a * SR), int(b * SR); print("%-10s %.2f-%.2f voice %.1f music %.1f effects %.1f" % (f, a, b, L(vo[i:j]), L(mus[i:j]), L(fx[i:j])))
    lo = [(t, v, round(L(mus[int(t * SR) % N:int(t * SR) % N + 2900]), 1)) for t, d, v in log]; print("effects under the music + 3 dB:", [x for x in lo if x[1] < x[2] + 3])
