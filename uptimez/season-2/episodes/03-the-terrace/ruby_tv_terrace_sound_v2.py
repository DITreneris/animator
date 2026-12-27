"""Ruby TV v2, sound: v1's kit on the v2 cut.  python3 ruby_tv_terrace_sound_v2.py <out.wav>   18.0 s"""
from ruby_tv_terrace_sound_v1 import *
N = int(SR * 18.); A = {n: a * D for n, a in {"throw": 0, "hit": 12, "studio": 20, "fist": 37, "crash": 60, "pow": 68, "naps": 79, "slow": 117, "hit2": 135, "shout": 143, "cry": 157, "say": 213, "lips": 241}.items()}; OFF, ON = A["say"] + 24 * D, A["lips"] + 18 * D
def geyser(d):
    x = n(d); q = tt(d)[:len(x)]; return env((lp(x, 5) - lp(x, 50)) * (1 + .25 * np.sin(2 * np.pi * 7 * q)) + .5 * liquid(d, 9)[:len(x)], .08, .25)
def build():
    fx, vo = np.zeros(N), np.zeros(N)
    def add(x, t, v): w = int(.06 * SR); e = np.sqrt(np.convolve(x ** 2, np.ones(w) / w, "same").max()); i = np.arange(len(x)) + int(t * SR); np.add.at(fx, i % N, x / (e + 1e-9) * 10 ** (v / 20))
    add(X.whoosh(.35), .22, -22); add(splat(), .50, -16); add(splat(), A["hit"], -12); add(horn(330, 210, .32, 4), A["hit"] + .08, -23); [add(drip(560 + 50 * k), A["hit"] + .2 + .12 * k, -27) for k in range(3)]
    add(gasp(), A["studio"] + .05, -22); add(horn(196, 185, .45, 3, .4), A["studio"] + 9 * D, -24)
    q = tt(.9); add(np.sin(2 * np.pi * np.cumsum(500 + 1100 * (q / .9) ** 2) / SR) * (.3 + q) * np.minimum(1, (.9 - q) / .03), A["fist"] + .25, -29); add(X.whoosh(.22), A["crash"] - .17, -19); add(boom(), A["crash"], -10); add(clack(2400), A["crash"] + .03, -19); [add(ding(2300 + 400 * k, .3), A["crash"] + .12 + .1 * k, -24) for k in range(4)]; add(boom(), A["pow"], -12); add(alarm(.6), A["pow"] + .12, -28)
    t = A["naps"]; add(X.whoosh(.35), t, -20); [add(paper(.16, 20, 20 + k), t + .1 + .13 * k, -25) for k in range(9)]; add(horn(420, 620, .4, 9), t + .25, -25); add(cloth(.22), t + 1.10, -21); add(X.pop(300), t + 20 * D, -18); add(horn(180, 150, .45, 3, .4), t + 1.75, -24)
    t = A["slow"]; add(lp(np.repeat(X.whoosh(.5), 2), 9), t + .05, -21); add(horn(150, 95, 1.0, 2, .4), t + .1, -24); add(splat(), A["hit2"], -12); add(horn(330, 210, .3, 4), A["hit2"] + .08, -23)
    for k in range(3): add(horn(430 + 40 * k, 300, .16, 7), A["shout"] + k * 5 * D, -20); add(horn(380, 470, .12, 7), A["shout"] + k * 5 * D + .17, -23)
    t = A["cry"]; add(geyser(2.55), t + 5 * D, -20); add(splat(), t + 7 * D, -19); [add(horn(440 * a, 300 * a, .34, 6, .5), t + 6 * D + .46 * k, -23) for k, a in enumerate((1, 1.06, 1.12, 1.06, 1.12))]; [add(X.tap(140), t + s, -26) for s in (1.35, 1.6)]; add(gasp()[:int(.18 * SR)], t + 51 * D, -25); [add(drip(520 + 40 * k), t + 46 * D + .15 * k, -28) for k in range(3)]
    add(clack(700), OFF, -16); add(clack(280), OFF + .045, -20); q = tt(.35); add(np.sin(2 * np.pi * np.cumsum(520 - 900 * q) / SR) * np.exp(-q * 9), OFF + .02, -27)
    [add(cloth(.16), A["lips"] + k * D, -30) for k in (1, 6)]; add(clack(900), ON, -16); q = tt(.16); add(np.sin(2 * np.pi * np.cumsum(900 + 2600 * q / .16) / SR) * np.minimum(1, (.16 - q) / .02), A["lips"] + 20 * D, -19); add(horn(620, 380, .3, 5), A["lips"] + 23 * D, -23)
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", S2 + "/music-bank/ruby/good-morning-ruby-theme-a.mp3", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout; m = np.frombuffer(raw, np.float32).astype(float); g = m[4 * SR:12 * SR].copy(); c = int(.03 * SR); k = np.linspace(0, 1, c); g[:c] = g[:c] * k + m[12 * SR:12 * SR + c] * (1 - k)
    i = np.arange(N); t = i / SR; mus = db(np.where(t < ON - .01, g[i % len(g)], g[(i + 6 * SR) % len(g)]), -28); on = np.where(t < 17, np.clip((OFF + .03 - t) / .05, 0, 1), np.clip((t - ON) / .02, 0, 1))
    a, r = sf.read(HERE + "/voices/forgive.wav"); a = np.interp(np.arange(int(len(a) * SR / r)) / SR, np.arange(len(a)) / r, a); t0 = A["say"] + 5 * D; j = int(t0 * SR); vo[j:j + len(a)] = db(a, -19); duck = np.ones(N); duck[int((t0 - .15) * SR):j + len(a) + 4800] = 10 ** (-9 / 20)
    sm = lambda x, k: lp(np.pad(x, k, mode="wrap"), k)[k:k + N]; z = rng.standard_normal(N + SR); air = lp(z, 90) + .15 * lp(z, 12); e = np.linspace(0, 1, SR); a2 = air[:N].copy(); a2[:SR] = a2[:SR] * np.sqrt(e) + air[N:] * np.sqrt(1 - e); print("line %.2f-%.2f" % (t0, t0 + len(a) / SR)); return vo + mus * sm(duck, 2400) * on + fx + db(a2, -47)
if __name__ == "__main__": sf.write(sys.argv[1], build().astype(np.float32), SR, subtype="FLOAT")
