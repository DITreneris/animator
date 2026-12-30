"""Her Version, sound v1: her theme is the TV's own sound: full when the screen fills the frame, small and boxy in the living room, gone in the truth and while the TV is muted.
  python3 sound_v1.py <out.wav>   48 kHz mono float, before the master"""
import os, sys, re, subprocess, numpy as np, soundfile as sf
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE + "/../../03-the-terrace"); import e03_sound_v8 as E
from e03_sound_v8 import *
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(HERE + "/film_v1.py").read(); LEN = eval(re.search(r"^LEN = (.*)$", src, re.M).group(1)); LINES = eval(re.search(r"^AT = (.*)$", src, re.M).group(1)); A, _t = {}, 0
for n_, k_ in LEN: A[n_] = _t * D; _t += k_
DUR = _t * D; N = int(round(SR * DUR)); HOW = dict(LEN); TVS = ("hit", "attacked", "calm", "saved", "forgive"); TRUE = ("spill", "oops", "rub", "stain", "sign"); MUTE, BACK = A["mute"] + 4 * D, A["sip"] + 10 * D
SM = A["camera"] + (LINES["camera"][1] + 3) * D + sf.info(HERE + "/voices/camera.wav").duration          # the smile of the show: a camera's shutter
def build():
    fx, vo = np.zeros(N), np.zeros(N); log = []; t = np.arange(N) / SR
    def add(x, at, v): w = int(.06 * SR); e = np.sqrt(np.convolve(x ** 2, np.ones(w) / w, "same").max()) if len(x) < SR * 3 else x.std(); np.add.at(fx, (np.arange(len(x)) + int(at * SR)) % N, x / (e + 1e-9) * 10 ** (v / 20)); log.append((round(at, 2), v))
    def click(at, v=-17): add(clack(1900), at, v); add(clack(420), at + .012, v - 5)
    def spray(d): x = n(d); return env((lp(x, 4) - lp(x, 40)) * (1 + .35 * np.sin(2 * np.pi * 7 * tt(d))), .03, .08)
    def sip(): x = n(.32); return (lp(x, 5) - lp(x, 26)) * np.sin(np.pi * tt(.32) / .32) ** 2 * (1 + .6 * np.sin(2 * np.pi * 34 * tt(.32)))
    def tick(f): q = tt(.05); return np.sin(2 * np.pi * f * q) * np.exp(-q * 160)
    add(X.whoosh(.2), 2 * D, -22); add(rec("wine-splash", .22, .85, .1), 5 * D, -11); [add(drip(500 + 60 * i), 14 * D + .13 * i, -26) for i in range(3)]
    add(cloth(.16), A["sofa"] + 2 * D, -31); add(sip(), A["sofa"] + 5 * D, -25); small = rec("wine-splash", .22, .6); add(lp(small, 14) - lp(small, 90), A["back"] + 4 * D, -24)
    add(cloth(.16), A["attacked"] + 6 * D, -26); add(clack(260), A["attacked"] + 9 * D, -15); add(clack(420), A["attacked"] + 9 * D + .01, -20)          # the napkin torn away; her palm on the table
    add(rush(.45, False), A["spill"] - .02, -27); add(rec("wine-splash", .22, .85, .1), A["spill"] + 2 * D, -13); add(cloth(.2), A["oops"] + 3 * D, -30); add(splat(), A["oops"] + 15 * D, -20); add(cloth(.18), A["oops"] + 34 * D, -30)
    add(spray(HOW["calm"] * D), A["calm"], -23); [add(drip(600 + 70 * (i % 4)), A["calm"] + .12 + .21 * i, -27) for i in range(6)]
    add(cloth(.2), A["rub"] + D, -28); add(X.whoosh(.2), A["rub"] + 3 * D, -25); add(splat(), A["rub"] + 6 * D, -17)
    def squeak(f, d): q = tt(d); u = q / d; x = np.sin(2 * np.pi * np.cumsum(f * (1 + .35 * np.sin(np.pi * u))) / SR) * (1 + .5 * np.sin(2 * np.pi * 46 * q)); y = n(d); return (x * .5 + (lp(y, 6) - lp(y, 50)) * 1.2) * np.sin(np.pi * u) ** .7
    add(squeak(820, .24), A["rub"] + 10 * D, -19); add(squeak(980, .24), A["rub"] + 14 * D, -18); add(squeak(1240, .15), A["rub"] + 23 * D, -17); add(drip(420), A["stain"] + 3 * D, -25); add(cloth(.2), A["saved"] + 2 * D, -29)
    add(rec("pen-signature", .1, 1.15, .04), A["sign"] + 8 * D, -15); add(X.whoosh(.2), A["sign"] + 25 * D, -24); add(cloth(.18), A["sign"] + 39 * D, -27)
    click(MUTE); k = 0; q = MUTE + .55
    while q < BACK - .1: add(tick(2350 if k % 2 else 1900), q, -33); q += .5; k += 1                                            # with the TV silent the clock is heard
    add(cloth(.2), A["camera"] + 13 * D, -34); add(clack(2600), SM, -23); add(clack(1500), SM + .07, -26); add(ding(2093, .5), A["aim"] + 9 * D + .82, -28); add(cloth(.16), A["sip"] + D, -31); add(sip(), A["sip"] + 4 * D, -24); click(BACK)
    add(cloth(.18), A["again"] + D, -30); add(cloth(.18), A["again"] + 26 * D, -30); click(A["again"] + 28 * D, -13)
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", S2 + "/music-bank/ruby/good-morning-ruby-theme-a.mp3", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout; m = db(np.frombuffer(raw, np.float32).astype(float), -25.)
    c = int(.03 * SR); k = np.linspace(0, 1, c); g8 = m[4 * SR:12 * SR].copy(); g8[:c] = g8[:c] * k + m[12 * SR:12 * SR + c] * (1 - k)          # E03's own 8 s phrase, which joins itself
    i = np.arange(N); g = np.where(t < MUTE + .1, g8[i % len(g8)], g8[(i - N) % len(g8)]); g = np.where((t > MUTE + .1) & (t < BACK - .1), 0, g)
    box = lp(g, 12); box = (box - lp(box, 110)) * .62; full, room = np.zeros(N), np.zeros(N)
    for s, k_ in LEN: a, b = int(A[s] * SR), int((A[s] + k_ * D) * SR); full[a:b] = s in TVS; room[a:b] = s not in TVS and s not in TRUE
    live = ((t < MUTE) | (t >= BACK)).astype(float); sm = lambda x, k: lp(np.pad(x, k, mode="wrap"), k)[k:k + N]; duck, fd, spans = np.ones(N), np.ones(N), []
    for f, (s, d) in LINES.items():
        a, r = sf.read(HERE + "/voices/%s.wav" % f); a = np.interp(np.arange(int(len(a) * SR / r)) / SR, np.arange(len(a)) / r, a); t0 = A[s] + d * D; i = int(t0 * SR); a = a[:N - i]; a = (lambda x: x - lp(x, 60))(lp(a, 7)) if f == "there" else a; vo[i:i + len(a)] += db(a, -19); a0, a1 = int((t0 - .08) * SR), i + len(a) + int(.1 * SR); duck[a0:a1] = 10 ** (-9 / 20); fd[a0:a1] = .5; spans.append((f, t0, t0 + len(a) / SR))
    mus = (g * sm(full, 960) + box * sm(room, 960)) * sm(live, 480) * sm(duck, 2400); fx = fx * sm(fd, 1200)
    z = rng.standard_normal(N + SR); air = lp(z, 90) + .15 * lp(z, 12); e = np.linspace(0, 1, SR); a2 = air[:N].copy(); a2[:SR] = a2[:SR] * np.sqrt(e) + air[N:] * np.sqrt(1 - e); return vo + mus + fx + db(a2, -47), vo, mus, fx, spans, log
if __name__ == "__main__":
    mix, vo, mus, fx, spans, log = build(); sf.write(sys.argv[1], mix.astype(np.float32), SR, subtype="FLOAT"); L = lambda x: 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9)
    for f, a, b in spans: i, j = int(a * SR), int(b * SR); print("%-9s %.2f-%.2f voice %.1f music %.1f effects %.1f" % (f, a, b, L(vo[i:j]), L(mus[i:j]), L(fx[i:j])))
