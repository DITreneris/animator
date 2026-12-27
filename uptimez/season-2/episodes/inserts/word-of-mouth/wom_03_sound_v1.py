"""Crisis Management: the whole sound (Tomas 27 Dec 18:33 "more sounds"; 18:40 "daryk"). Four stems: voice, music (ducked by the voice), effects, air.
From real sources: the bite (Toothgate), the fall and the blows (Gemini clip 49d), the claps (Tomas), the show's theme, "Vote for Cain". Everything in `syn` is synthesised.
    mix(...) is called by wom_03_film_v1.py sound <out.wav>; writes <out>_{voice,music,fx}.wav beside it for the checks."""
import os, math, subprocess, numpy as np, soundfile as sf, scipy.signal as sg
import wom_03_voices as VO
SR = 48000; R = np.random.default_rng(11)
T_ = lambda d: np.arange(int(d * SR)) / SR
def bp(x, a, b, o=2): return sg.sosfilt(sg.butter(o, [a, b], "bandpass", fs=SR, output="sos"), x)
def env(d, a, r): t = T_(d); return np.clip(t / a, 0, 1) * np.exp(-np.maximum(0, t - a) * r)
def noise(d): return R.normal(size=int(d * SR))


class syn:
    def chime(g=1.):                                                                     # a new tip on the board: F, C, F as the theme
        x = np.zeros(int(1.3 * SR))
        for i, f in enumerate((698.5, 1046.5, 1396.9)): t = T_(1.1); q = (np.sin(2 * np.pi * f * t + 1.2 * np.exp(-9 * t) * np.sin(2 * np.pi * f * 3.01 * t))) * np.exp(-4.5 * t) * np.clip(t / .003, 0, 1); s = int(i * .085 * SR); x[s:s + len(q)] += q
        return x * .16 * g
    def whoosh(d=.45, lo=300, hi=2600): t = T_(d); n = noise(d); u = t / d; a = np.sin(np.pi * u) ** 1.6; return (bp(n, lo, lo * 3) * (1 - u) + bp(n, hi / 2, hi * 1.6) * u) * a * .55
    def thup(): t = T_(.16); return (np.sin(2 * np.pi * 190 * t * (1 - 1.4 * t)) * np.exp(-28 * t) * .5 + bp(noise(.16), 900, 4000) * np.exp(-70 * t) * .25)
    def ticks(d, n, g=.12, seed=0):                                                       # crumbs on wood and hair
        q = np.random.default_rng(seed); x = np.zeros(int((d + .1) * SR))
        for _ in range(n): t = T_(.03); f = q.uniform(1800, 5200); k = np.sin(2 * np.pi * f * t) * np.exp(-t * q.uniform(180, 420)) * q.uniform(.3, 1); s = int(q.uniform(0, d) * SR); x[s:s + len(k)] += k
        return x * g
    def creak(d, f0=16, f1=46, g=1.):                                                      # the ceiling gives way: stick and slip through the wood's own tones, faster and faster
        n = int(d * SR); u = np.arange(n) / n; ph = np.cumsum(f0 + (f1 - f0) * u ** 1.7 + 5 * np.sin(2 * np.pi * 2.1 * u * d)) / SR; p = np.diff(np.floor(ph), prepend=0) * (.6 + .4 * R.random(n)); x = sum(bp(p, f * .93, f * 1.07) * w for f, w in ((310, 1.), (520, .8), (870, .6), (1480, .35), (2300, .2))); x /= np.abs(x).max() + 1e-9; return x * (.25 + .75 * u ** 1.4) * .5 * g
    def crackle(d, n, seed=1):                                                            # the neon on one hook
        q = np.random.default_rng(seed); x = np.zeros(int((d + .1) * SR))
        for _ in range(n): L = q.uniform(.01, .05); t = T_(L); k = q.normal(size=len(t)) * (np.sin(2 * np.pi * 100 * t) > 0) * np.exp(-t * 50); s = int(q.uniform(0, d) * SR); x[s:s + len(k)] += k * q.uniform(.4, 1)
        return bp(x, 1500, 9000) * .22
    def squeal(): t = T_(.42); return np.sin(2 * np.pi * (2150 * t + 160 * t * t)) * np.clip(t / .05, 0, 1) * np.exp(-6 * np.maximum(0, t - .2)) * .10       # the microphone feeds back once and dies
    def clang(): t = T_(.5); return sum(np.sin(2 * np.pi * f * t) * np.exp(-t * r) * w for f, r, w in ((412, 14, .3), (987, 18, .25), (1733, 24, .2), (2891, 30, .14))) * .6
    def pop(up=True): t = T_(.07); f = (320 + 5200 * t) if up else (650 - 4300 * t); return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * t / .07) ** .6 * .4
    def flutter(d=.5): t = T_(d); return bp(noise(d), 1800, 7000) * (.5 + .5 * np.sin(2 * np.pi * (15 + 8 * t) * t)) ** 3 * np.sin(np.pi * t / d) * .5
    def dust(d=1.8): t = T_(d); return bp(noise(d), 500, 5000) * np.clip(t / .08, 0, 1) * np.exp(-2.4 * t) * .20
    def buzz(d): u = T_(d); return .10 * np.sign(np.sin(2 * np.pi * 165 * u)) * (.6 + .4 * np.sin(2 * np.pi * 24 * u)) * ((u % .5) < .34)
    def click(g=.16): t = T_(.05); return np.exp(-t * 180) * np.clip(noise(.05), -2, 2) * g * .6
    def rub(d): t = T_(d); return np.convolve(noise(d), np.ones(9) / 9, "same") * np.sin(np.pi * t / d) ** 2 * .16
    def cloth(d=.2): t = T_(d); return bp(noise(d), 250, 1500) * (t / d) ** 2 * .45
    def clock(): t = T_(.06); return (np.sin(2 * np.pi * 1900 * t) * np.exp(-t * 130) + .5 * np.sin(2 * np.pi * 830 * t) * np.exp(-t * 90)) * .24
    def glass(n=9, d=.9, seed=3):                                                         # the chandelier
        q = np.random.default_rng(seed); x = np.zeros(int((d + .7) * SR))
        for i in range(n): f = q.uniform(2400, 5200); t = T_(.6); s = int(d * (i / n) ** 1.3 * SR); x[s:s + len(t)] += np.sin(2 * np.pi * f * t) * np.exp(-9 * t) * q.uniform(.3, 1) * (1 - .6 * i / n)
        return x * .10
    def rattle(d=.6): t = T_(d); return bp(noise(d), 700, 3500) * (np.sin(2 * np.pi * 17 * t) > .3) * np.exp(-5 * t) * .35                       # the TV on its bracket
    def scrape(d=.45): t = T_(d); return bp(noise(d), 180, 1400) * (.6 + .4 * np.sin(2 * np.pi * 38 * t)) * np.sin(np.pi * np.clip(t / d, 0, 1)) ** .7 * .8
    def fwip(): t = T_(.28); return np.sin(2 * np.pi * np.cumsum(900 - 2300 * t) / SR) * np.sin(np.pi * t / .28) * .13 + bp(noise(.28), 900, 3500) * np.sin(np.pi * t / .28) ** 2 * .2
    def cut(): t = T_(.22); return np.sin(2 * np.pi * np.cumsum(520 * np.exp(-9 * t)) / SR) * np.exp(-6 * t) * .28 + syn_pad(syn.click(.25), len(t))         # the music is pulled off


def syn_pad(a, n): return np.pad(a, (0, max(0, n - len(a))))[:n]


def mix(out, AT, T0, TT, WAV, L, LO, LAND, FALL, HERE):
    n = int(round(TT * SR)); S2 = os.path.abspath(HERE + "/../../.."); r = lambda c: np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", *c, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout, np.float32).astype(float)
    V, M, X, A = (np.zeros(n + 2 * SR) for _ in range(4))
    def put(x, a, t, g=1.): s = max(0, int(round(t * SR))); a = a[:len(x) - s]; x[s:s + len(a)] += a * g
    for k, t in VO.TIMES.items(): put(V, WAV[k], t, 1.4)
    e = np.sqrt(sg.sosfiltfilt(sg.butter(2, 6, fs=SR, output="sos"), V ** 2).clip(0)); duck = 1 - .62 * np.clip(e / .05, 0, 1)
    # ---- music. The theme opens the show and goes on low under the talk; the second blow kills it. Cain has his own tune, thin through the telephone while Vale speaks; "You're on air." pulls it off.
    th = r(["-i", S2 + "/location-pack/vale/music/vale_podcast_theme.mp3"]); f = int(.6 * SR); a = np.r_[th[:-f], th[-f:] * np.linspace(1, 0, f) + th[int(4 * SR):int(4 * SR) + f] * np.linspace(0, 1, f), th[int(4 * SR) + f:]]
    import wom_03_day_v1 as D; day = T0["2b1"]; t0 = day + D.NEON / 30; kill = T0["6b"]; d = kill - t0; m = a[:int(d * SR)]; u = np.arange(len(m)) / SR; q = lambda k: T0[k] - t0
    m = m * np.interp(u, [0, .02, q("2b2") - .02, q("2b2") + .1, q("2d") - .1, q("2d") + .05, q("2d") + .15, q("2e"), q("2e") + .1, q("2f1"), q("2g"), q("2g") + .4, d - .03, d], [0, .40, .40, .24, .24, .38, .26, .26, .42, .30, .28, .22, .22, 0]); put(M, m, t0)
    vc = r(["-i", HERE + "/music/vote_for_cain_A.mp3"]); a0, a1 = T0["9a"], T0["10e"]; c = vc[int(1.0 * SR):int((1.0 + a1 - a0) * SR)]; tel = bp(c, 450, 2600) * .30; w = np.zeros(len(c))
    for k in ("9a", "9b", "10b", "10d"): w[int((T0[k] - a0) * SR):int((AT[k] - a0) * SR)] = 1
    w = np.convolve(w, np.ones(960) / 960, "same"); put(M, (c * w * .30 + tel * (1 - w)) * np.clip(np.arange(len(c)) / 2400., 0, 1), a0); M *= duck
    # ---- the real effects, as before
    clip = HERE + "/gemini_clips/49d_ceiling_1.mp4"; put(X, r(["-ss", "%.3f" % (L.HIT / 24 - .3), "-i", clip]), FALL + 14 / 30 - .4, .8); hit = r(["-ss", "%.3f" % (L.HIT / 24 - .02), "-t", ".7", "-i", clip]); hit *= np.interp(np.arange(len(hit)) / SR, [0, .3, .7], [1, .5, 0])
    for t, g in ((T0["3c"], .55), (T0["5b"] + 4 / 30, .42), (T0["6b"], .62), (LO.HIT, .75), (LO.CUT + .22, .35)): put(X, hit, t - .02, g)
    put(X, r(["-ss", "%.3f" % (171 / 30), "-t", "0.82", "-i", os.environ.get("TOOTH", "/tmp/Toothgate_1080.mp4")]), T0["2a"], .8)
    th_ = T_(.35); put(X, .5 * np.sin(2 * np.pi * 150 * th_ * (1 - .6 * th_)) * np.exp(-th_ * 16) + .125 * noise(.35) * np.exp(-th_ * 60), LAND)
    C = [r(["-i", S2 + "/../../hoodyz/every-failure/vo/tomas/clap%d.wav" % i]) for i in (1, 2, 3, 4)]; C = [c[max(0, int(np.argmax(np.abs(c))) - 240):][:int(.16 * SR)] / (np.abs(c).max() + 1e-6) for c in C]; g_ = np.random.default_rng(3)
    for s, dur, num, gg in ((AT["2d"] + .1, .9, 46, .10), (T0["2f1"] + .9, 1.1, 80, .2)):                     # for the guest, and for his hello
        for _ in range(num): c = C[g_.integers(4)]; z = g_.uniform(0, 1); put(X, c * np.linspace(1, 0, len(c)), s + z * dur, gg * g_.uniform(.4, 1) * np.interp(z, [0, .2, .6, 1], [.4, 1, .8, .2]))
    # ---- the new ones
    put(X, syn.ticks(2.3, 46, .10, 1) * np.linspace(1, .25, int(2.4 * SR)), 0.); put(X, syn.ticks(.4, 9, .10, 2), TT - .4)
    for f0, dd in ((5, .12), (9, .12), (23, .2)): put(X, syn.rub(dd), day + (D.SH + f0) / 30)
    put(X, syn.ticks(.5, 14, .09, 4), day + D.SH / 30 + .3); put(X, syn.thup() * .8, day + 14 / 30); put(X, syn.click(.2), day + 14 / 30)
    a, b = D.DUSK[0] / 30, D.DUSK[1] / 30; z = 0.                                          # the hours: a clock that runs, the town outside goes quiet, then switch by switch the evening
    while a + z < b: put(X, syn.clock() * .8, day + a + z); z += .16 * (1 - .55 * z / (b - a))
    city = bp(noise(b + .3), 120, 900) * .035 * np.interp(T_(b + .3), [0, .1, a, b, b + .3], [0, 1, 1, .15, 0]); put(X, city, day)
    for w, q in ((.3, 3100), (.48, 3600), (.95, 3300)): t = T_(.09); put(X, np.sin(2 * np.pi * (q * t + 5200 * t * t)) * np.sin(np.pi * t / .09) * .035, day + w)                        # a bird, while it is still day
    put(X, syn.click(.26), day + (D.DUSK[0] + .68 * (D.DUSK[1] - D.DUSK[0])) / 30); put(X, syn.crackle(.22, 9, 12) * 1.3, day + D.NEON / 30); put(X, syn.click(.26), day + D.AIR / 30); put(X, syn.click(.24), T0["2d"])
    put(X, syn.whoosh(.5), T0["2e"]); put(X, syn.thup(), AT["2d"] + .52)
    for k in ("3a", "5c", "6a"): put(X, syn.chime(.75), T0[k] - .03)
    put(X, syn.cloth(), T0["3c"] - .17); put(X, syn.cloth(), T0["6b"] - .17); put(X, syn.ticks(.7, 16, .10, 5), T0["3c"] + .1); put(X, syn.crackle(.9, 12, 1), T0["3c"] + .05)
    put(X, syn.crackle(1.2, 5, 2), T0["5a"] + .2); put(X, syn.crackle(1.6, 6, 7), T0["5c"] + .4)
    put(X, syn.clang(), T0["5b"] + 4 / 30, .8); put(X, syn.squeal(), T0["5b"] + 4 / 30 + .08); put(X, syn.ticks(.4, 10, .10, 6), T0["5b"] + .2)
    put(X, syn.creak(.7, 12, 20, .5), T0["6a"] + .35); put(X, syn.crackle(.5, 12, 3), T0["6b"]); put(X, syn.ticks(2.2, 60, .11, 8), T0["6b"] + .1); put(X, syn.creak(AT["6"] - T0["6"] + .4), T0["6"])
    put(X, syn.dust(2.2), FALL + 14 / 30 + .15); put(X, syn.ticks(1.2, 22, .10, 9), FALL + 14 / 30 + .3); put(X, syn.crackle(2., 5, 5), FALL + 1.2)
    put(X, syn.buzz(AT["8a"] - T0["8a"]), T0["8a"]); put(X, syn.flutter(.5), T0["8a"]); put(X, syn.click(.2), T0["8b"] + .02); put(X, syn.whoosh(.35, 250, 1500), T0["8c"] - .02, .5)
    put(X, syn.whoosh(.3, 250, 1800), T0["9b"], .5); put(X, syn.cut(), T0["10e"] - .02)
    import wom_03_wig_v1 as WG
    for (s, d, h, _), g in zip(WG.LIES, (.55, .85, 1.)): put(X, syn.pop(True), s, g); put(X, syn.thup(), s + d, .7 * g)                      # the wig: off, and back on his head
    for z in (.1, .6): put(X, syn.clock(), T0["10f"] + z)                                 # nothing but the clock while he smiles
    put(X, syn.cloth(.28), T0["11b"]); put(X, syn.rattle(), LO.HIT + .03); put(X, syn.glass(), LO.HIT + .05); put(X, syn.flutter(.6), LO.HIT + .1, .8)
    put(X, syn.scrape(), LO.CUT + .02); put(X, syn.fwip(), LO.CUT + .16); put(X, syn.dust(.7), LO.CUT + .25, .7)
    # ---- the air: the studio hums, the flat is dead quiet; never digital zero
    N = np.cumsum(R.normal(size=len(A))); N = sg.sosfilt(sg.butter(2, [70, 900], "bandpass", fs=SR, output="sos"), N); A += N / (np.sqrt((N ** 2).mean()) + 1e-9) * .0045; tt = np.arange(len(A)) / SR; hum = (np.sin(2 * np.pi * 100 * tt) + .4 * np.sin(2 * np.pi * 200 * tt) + .2 * np.sin(2 * np.pi * 400 * tt)) * .0035; flat = np.zeros(len(A))
    for k in ("9a", "9b", "10b", "10d", "10f", "11b", "11c"): flat[int(T0[k] * SR):int(AT[k] * SR)] = 1
    A += hum * (1 - np.convolve(flat, np.ones(960) / 960, "same"))
    for q in (V, M, X, A): q[:2 * SR] += 0
    x = (V + M + X + A)[:n]; tail = (X[n:n + SR // 2]); x[:len(tail)] += tail                   # what still rings at the seam goes on in frame 0
    k = min(1., .89 / np.abs(x).max()); sf.write(out, (x * k).astype(np.float32), SR); [sf.write(out[:-4] + "_%s.wav" % s, (q[:n] * k).astype(np.float32), SR) for s, q in (("voice", V), ("music", M), ("fx", X))]
