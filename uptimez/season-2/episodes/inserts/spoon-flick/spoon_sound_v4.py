"""The spoon flick v3, second sound track (Tomas, 28 Dec): E03's waltz comes back while she is proud with her eyes shut and stops ON the coffee, its last chord ringing;
Dad's slurps are loud and his steps grow: the viewer hears him coming, she does not. "I'm so sorry." stays without music.
  With the revenge in times.json (spoon_film_v4.py) it plays that too.
  python3 spoon_sound_v4.py <work dir with times.json> <silent.mp4> <out.mp4>"""
import os, sys, json, re, subprocess, numpy as np, soundfile as sf; from scipy import signal
W, SRC, DST = sys.argv[1:4]; HERE = os.path.dirname(os.path.abspath(__file__)); SR = 48000; T = json.load(open(W + "/times.json")); N = int(T["n"] / T["tf"] * SR); h, s = T["hit"], T["say"]; out = np.zeros(N); G = np.random.default_rng(5)
def load(p): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).astype(float)
def band(x, a, b): return signal.sosfilt(signal.butter(2, (a, b), "band", fs=SR, output="sos"), x)
def from_hit(a): e = np.abs(a); i = int(np.argmax(e > .25 * e.max())); return a[max(0, i - 120):]          # starts at its first loud sample
def put(a, t, g):
    a = a / np.abs(a).max() * g; i = (int(t * SR) + np.arange(len(a))) % N; np.add.at(out, i, a)          # tails run over the seam
def swish(): n = int(.16 * SR); t = np.arange(n) / n; return band(G.normal(0, 1, n), 700, 4200) * np.sin(np.pi * t) ** 2 * t
def splat(k):
    """coffee on a hard floor, out of E03's wine: short, darker, then three late drops"""
    a = from_hit(load(HERE + "/fx/wine-splash.mp3"))[:int(.42 * SR)]; a = signal.resample_poly(a, 5, 4 + k); a = signal.sosfilt(signal.butter(2, 5200, "low", fs=SR, output="sos"), a) * np.linspace(1, 0, len(a)) ** 1.6; return a
def plop(f=520): n = int(.13 * SR); t = np.arange(n) / SR; return np.sin(2 * np.pi * np.cumsum(f + 900 * t / .13) / SR) * np.exp(-t / .028) + .25 * band(G.normal(0, 1, n), 1500, 6000) * np.exp(-t / .006)
def slam():
    """e07_rough's blinds let go: a run of slats, then the rail on the sill"""
    o = np.zeros(int(.6 * SR))
    for i, q in enumerate(np.linspace(0, .23, 11)): n = int(.018 * SR); j = int(q * SR); o[j:j + n] += band(G.normal(0, 1, n), 1800, 6500) * np.exp(-np.arange(n) / (.004 * SR)) * (.35 + .04 * i)
    n = int(.25 * SR); t = np.arange(n) / SR; j = int(.25 * SR); o[j:j + n] += np.sin(2 * np.pi * 120 * t) * np.exp(-t / .045) * 1.1 + band(G.normal(0, 1, n), 500, 4000) * np.exp(-t / .02) * 1.2; return o
clink = from_hit(load(HERE + "/fx/spoon-on-glass.mp3")); china = signal.resample_poly(clink, 4, 5)[:int(.30 * SR)]; china *= np.linspace(1, 0, len(china)) ** 2
put(china, max(0, h["flick1"] - .40), .16); put(china, T["n"] / T["tf"] - .16, .13); put(china, h["flick2"] - .32, .14)          # the spoon in the cup, over the seam too
for q, k in ((h["flick1"], 0), (h["flick2"], 1)): put(swish(), q - .10, .22); put(splat(k), q + .22, .42); [put(plop(f), q + d, .07) for f, d in ((700, .50), (560, .63))]
put(from_hit(load(HERE + "/fx/wine-splash.mp3"))[:int(.9 * SR)], h["wine"], .52); put(clink[:int(.5 * SR)], h["wine"] - .05, .16)
big = plop(300); big = np.concatenate([big, np.zeros(SR // 2)]); [big.__setitem__(slice(int(d * SR), None), big[int(d * SR):] + g * big[:len(big) - int(d * SR)]) for d, g in ((.055, .35), (.12, .2))]; put(big, h["drip"], .95)          # one tiny drop, far too loud
n = int(.15 * SR); cloth = lambda: band(G.normal(0, 1, n), 300, 2400) * np.sin(np.pi * np.arange(n) / n) ** 2; cup_ = signal.resample_poly(clink, 3, 4)[:int(.22 * SR)]; cup_ = cup_ * np.linspace(1, 0, len(cup_)) ** 2
def sip(d=.46, glass=False):
    """a rude slurp: air through the lips that climbs, fluttering, with small bubbles in it; behind the glass it loses its top"""
    n = int(d * SR); t = np.arange(n) / n; z = G.normal(0, 1, n); up = t ** 1.3; o = band(z, 700, 1700) * (1 - up) + band(z, 1600, 4200) * up
    o /= np.abs(o).max(); fl = np.abs(np.sin(np.pi * np.cumsum(24 + 22 * t) / SR)) ** .7; o *= (.25 + .75 * fl) * np.clip(t / .12, 0, 1) * np.clip((1 - t) / .10, 0, 1) * (.55 + .45 * t)
    for q in np.linspace(.08, .9, 15): j = int(q * n); m = int(.022 * SR); k = np.arange(m) / SR; w_ = np.sin(2 * np.pi * np.cumsum(500 + 700 * q + G.uniform(-120, 160) + 16000 * k) / SR) * np.exp(-k / .006) * .5; e_ = min(m, n - j); o[j:j + e_] += w_[:e_]
    return signal.sosfilt(signal.butter(2, 2600, "low", fs=SR, output="sos"), o) if glass else o
def step(): n = int(.10 * SR); t = np.arange(n) / SR; return np.sin(2 * np.pi * 95 * t) * np.exp(-t / .018) + .5 * band(G.normal(0, 1, n), 700, 3000) * np.exp(-t / .008)
put(sip(glass=True), h["sip"] + .04, .34); put(china, h["clink"] + .02, .24); put(cup_, h["sip"] + .40, .05); put(sip(.42, True), h["gone"] + .70, .26); put(sip(.50), h["walk"] + .60, .50); [put(signal.sosfilt(signal.butter(2, 900, "low", fs=SR, output="sos"), step()), h["gone"] + .55 + i * .36, .06) for i in range(3)]
for i in range(4): put(step(), h["walk"] + .10 + i * .36, (.12, .19, .28, .38)[i])
put(step(), h["bump"], .46); put(cloth(), h["bump"] - .04, .16); put(cup_, h["bump"] + .03, .30); put(cup_, h["bump"] + .13, .16)
put(swish(), h["bump"] + .16, .20); put(from_hit(load(HERE + "/fx/wine-splash.mp3"))[:int(.8 * SR)], h["spill"], .62); [put(plop(f), h["spill"] + d, .10) for f, d in ((640, .40), (520, .80), (700, 1.10))]
w = load(HERE + "/fx/terrace-romance-a-waltz.mp3"); a0, a1 = h["memory"], h["back"]; e = np.sqrt(np.convolve(w[:20 * SR] ** 2, np.ones(SR // 4) / (SR // 4), "same")); j = int(np.argmax(e > .5 * e.max())); m = w[j:j + int((a1 - a0 + .25) * SR)].copy(); t = np.arange(len(m)) / SR; m *= np.clip(t / .03, 0, 1) * np.clip((a1 - a0 + .22 - t) / .22, 0, 1); put(band(m, 250, 5200), a0, .30)
b0, b1 = h["gone"] + .06, h["spill"]; k = int((b1 - b0) * SR); m = w[j:j + k].copy(); t = np.arange(k) / SR; m *= np.clip(t / .05, 0, 1); last = m[-int(.22 * SR):] * np.hanning(int(.22 * SR)); q = np.arange(int(.75 * SR)) / SR          # the same tune as in the memory
ring = signal.fftconvolve(last, G.normal(0, 1, len(q)) * np.exp(-q / .16)); ref = np.sqrt(np.mean(m[-int(.22 * SR):] ** 2)); ring *= ref * .8 / np.sqrt(np.mean(ring[:int(.3 * SR)] ** 2)); ring = ring[:int(.80 * SR)]; ring *= np.linspace(1, 0, len(ring)); m[-240:] *= np.linspace(1, 0, 240); o = np.zeros(k + len(ring)); o[:k] = m; i = k - int(.12 * SR); o[i:i + len(ring)] += ring * np.clip(np.arange(len(ring)) / (.10 * SR), 0, 1); put(band(o, 250, 5200), b0, .17)
if "slap" in h:          # the revenge: her spoon, the coffee in his face, three drips into the silence, a dry slurp from an empty cup
    put(china, h["dip"] + .02, .22); put(swish(), h["flick3"] - .08, .26); put(from_hit(load(HERE + "/fx/wine-splash.mp3"))[:int(.7 * SR)], h["slap"], .60); put(splat(0), h["slap"] + .02, .34); put(china, h["clink2"] + .02, .24)
    [put(plop(f), q, .13) for f, q in ((620, h["sip2"] - .20), (540, h["dip2"] - .12))]; put(sip(.55), h["sip2"] + .03, .46); put(cup_, h["sip2"] + .60, .10); put(china, h["dip2"] + .04, .18)
for k, q in s.items():
    k = k.rstrip("2")
    v, r = sf.read(HERE + "/voices/%s.wav" % k); v = signal.resample_poly(v, SR, r); v = v / np.sqrt(np.mean(v[np.abs(v) > .02] ** 2)) * .125 * {"dad": .92, "dadfake": 1.0, "cry": .74, "dress": 1.1}.get(k, 1.0); v = np.tanh(v * 1.6) / 1.6; i = int(q * SR); out[i:i + len(v)] += v[:N - i]
f = np.fft.rfftfreq(N, 1 / SR); room = np.fft.irfft(np.fft.rfft(G.normal(0, 1, N)) / (1 + (f / 500) ** 2), N); out += room / room.std() * 10 ** (-55 / 20)          # circular: no click at the seam
sf.write(W + "/mix.wav", np.stack([out, out], 1) * .8, SR); lu = lambda p: [float(x) for x in re.findall(r"(?:I:|Peak:)\s+(-?[\d.]+)", subprocess.run(["ffmpeg", "-i", p, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr)][-2:]
g = -15 - lu(W + "/mix.wav")[0]
for _ in range(3):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", SRC, "-i", W + "/mix.wav", "-filter_complex", "[1:a]volume=%.2fdB,alimiter=limit=0.62:level=disabled[a]" % g, "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", DST], check=True); L = lu(DST); print("gain %.1f  LUFS %.1f  peak %.1f" % (g, *L)); g += max(-3, min(3, -15 - L[0]))
    if abs(L[0] + 15) < .5: break
