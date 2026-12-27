"""Ruby TV terrace, sound: E03's kit; the theme plays while the lamp is on; Sofia's shouting and Ruby's sobs are two toy horns, no words.
  python3 ruby_tv_terrace_sound_v1.py <out.wav>   18.0 s"""
import sys, subprocess, numpy as np, soundfile as sf
import e03_sound_v1 as Q
from e03_sound_v1 import *
N = int(SR * 18.); AT = {n: a * D for n, a in {"1": 0, "2": 15, "3": 37, "4": 53, "3b": 78, "5": 95, "pow": 115, "6": 126, "7": 146, "8": 168, "9": 192, "10": 217, "11": 245}.items()}; OFF, ON = AT["10"] + 24 * D, AT["11"] + 22 * D
def horn(f0, f1, d, wah=5., buzz=1.):
    q = tt(d); f = f0 + (f1 - f0) * q / d; ph = 2 * np.pi * np.cumsum(f) / SR; o = .5 + .5 * np.sin(2 * np.pi * wah * q - 1.2); x = sum(np.sin(m * ph) / m ** (1.6 - .9 * o * buzz) for m in range(1, 9)); return env(x * (.55 + .45 * o), .015, .05)
def boom(): q = tt(1.0); return 1.5 * np.sin(2 * np.pi * np.cumsum(46 + 120 * np.exp(-q * 22)) / SR) * np.exp(-q * 4.5) + (lp(n(1.0), 20) * 3 + (n(1.0) - lp(n(1.0), 5)) * .5 * np.exp(-q * 30)) * np.exp(-q * 6)
def alarm(d): q = tt(d); return env(np.sign(np.sin(2 * np.pi * np.cumsum(np.where((q * 6) % 1 < .5, 980, 740)) / SR)) * .5, .01, .1)
def gasp(): q = tt(.5); x = n(.5); return (lp(x, 8) - lp(x, 34)) * np.sin(np.pi * (q / .5) ** .6) ** 2
def build():
    fx, vo = np.zeros(N), np.zeros(N); A = AT
    def add(x, t, v): w = int(.06 * SR); e = np.sqrt(np.convolve(x ** 2, np.ones(w) / w, "same").max()); i = np.arange(len(x)) + int(t * SR); np.add.at(fx, i % N, x / (e + 1e-9) * 10 ** (v / 20))
    add(splat(), 0, -13); add(horn(330, 210, .32, 4), .10, -23); [add(drip(560 + 50 * i), .45 + .16 * i, -27) for i in range(3)]
    add(gasp(), A["2"] + .12, -22); add(horn(196, 185, .5, 3, .4), A["2"] + .45, -25)
    add(clack(420), A["3"] + .3, -29); [add(ding(1568 * r, .5), A["4"] + .1 + .12 * i, -26) for i, r in enumerate((1, 1.26, 1.5))]; q = tt(1.1); add(np.sin(2 * np.pi * np.cumsum(500 + 1100 * (q / 1.1) ** 2) / SR) * (.3 + q / 1.1) * np.minimum(1, (1.1 - q) / .03), A["4"] + .55, -29)    # the kettle in her
    add(X.whoosh(.3), A["3b"], -21); [add(paper(.18, 20, 20 + i), A["3b"] + .12 * i, -25) for i in range(7)]; add(horn(420, 620, .4, 9), A["3b"] + .25, -25)
    add(boom(), A["5"], -11); add(clack(2400), A["5"] + .03, -20); [add(ding(2300 + 400 * i, .3), A["5"] + .12 + .1 * i, -25) for i in range(4)]; add(boom(), A["pow"], -11); add(alarm(.62), A["pow"] + .14, -28)
    add(lp(np.repeat(splat(), 2), 9), A["6"] + .05, -15); add(horn(210, 130, .9, 3), A["6"] + .2, -24); [add(drip(330), A["6"] + t, -27) for t in (.6, .95, 1.2)]
    g = np.random.default_rng(2); t = 0.
    while t < 1.38: d = g.uniform(.09, .17); f = g.uniform(330, 520); add(horn(f, f * g.uniform(.75, 1.3), d, 7), A["7"] + t, -22); t += d + g.uniform(.01, .05)
    for s0, a in ((.05, 1), (.62, 1), (1.62, 1.1), (2.18, 1.1), (2.75, 1.15)): add(horn(440 * a, 330 * a, .20, 6, .5), A["8"] + s0, -25); add(horn(400 * a, 262 * a, .28, 5, .5), A["8"] + s0 + .22, -25)
    add(clack(700), OFF, -16); add(clack(280), OFF + .045, -20); q = tt(.35); add(np.sin(2 * np.pi * np.cumsum(520 - 900 * q) / SR) * np.exp(-q * 9), OFF + .02, -27)
    [add(cloth(.14), A["11"] + t, -30) for t in (.2, .62, 1.04)]; add(X.pop(620), A["11"] + 1.3, -24); add(clack(900), ON, -17)
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", S2 + "/music-bank/ruby/good-morning-ruby-theme-a.mp3", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout; m = np.frombuffer(raw, np.float32).astype(float); g = m[4 * SR:12 * SR].copy(); c = int(.03 * SR); k = np.linspace(0, 1, c); g[:c] = g[:c] * k + m[12 * SR:12 * SR + c] * (1 - k)
    i = np.arange(N); t = i / SR; mus = db(np.where(t < ON - .01, g[i % len(g)], g[(i + 6 * SR) % len(g)]), -28); on = np.where(t < 17, np.clip((OFF + .03 - t) / .05, 0, 1), np.clip((t - ON) / .02, 0, 1))
    a, r = sf.read(HERE + "/voices/forgive.wav"); a = np.interp(np.arange(int(len(a) * SR / r)) / SR, np.arange(len(a)) / r, a); t0 = A["10"] + 5 * D; j = int(t0 * SR); vo[j:j + len(a)] = db(a, -19); duck = np.ones(N); duck[int((t0 - .15) * SR):j + len(a) + 4800] = 10 ** (-9 / 20)
    sm = lambda x, k: lp(np.pad(x, k, mode="wrap"), k)[k:k + N]; z = rng.standard_normal(N + SR); air = lp(z, 90) + .15 * lp(z, 12); e = np.linspace(0, 1, SR); a2 = air[:N].copy(); a2[:SR] = a2[:SR] * np.sqrt(e) + air[N:] * np.sqrt(1 - e); print("line %.2f-%.2f" % (t0, t0 + len(a) / SR)); return vo + mus * sm(duck, 2400) * on + fx + db(a2, -47)
if __name__ == "__main__": sf.write(sys.argv[1], build().astype(np.float32), SR, subtype="FLOAT")
