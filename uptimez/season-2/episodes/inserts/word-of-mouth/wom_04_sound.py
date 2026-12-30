"""The Official Photo: the mix. Our voices, Ruby through a TV speaker, a quiet room and synthesised effects on their frames (/tmp/v54/film.json from wom_04_film.py). Muxes /tmp/v54/film.mp4.
MUSIC=none | ruby | vale | both   python3 wom_04_sound.py OUT.mp4      Ruby's theme lives in the TV (the show is on air), Vale's podcast theme is his working music; both stop dead on the joke."""
import sys, json, os, subprocess, numpy as np, soundfile as sf, scipy.signal as sg
H = os.path.dirname(os.path.abspath(__file__)); J = json.load(open("/tmp/v54/film.json")); q, Q, N, SR = J["q"], J["Q"], J["N"], 48000; T = N * 2000; R = np.random.default_rng(7); at = lambda k: int(k * 2000)
tt = lambda d: np.arange(int(d * SR)) / SR
def bp(x, a, b): return sg.sosfilt(sg.butter(2, (a, b), "band", fs=SR, output="sos"), x)
n = lambda d: R.standard_normal(int(d * SR))
def db(x, v): return x / (np.abs(x).max() + 1e-9) * 10 ** (v / 20)
VO, FX = np.zeros(T + SR * 3), np.zeros(T + SR * 3)
def put(x, k, v, w=FX): x = db(x, v); a = at(k); w[a:a + len(x)] += x
sweep = lambda d, a, b, k=6.: np.sin(2 * np.pi * np.cumsum(b + (a - b) * np.exp(-k * tt(d) / d)) / SR)
hump = lambda d, p=1.: np.sin(np.pi * (tt(d) / d) ** p) ** 2
def whoosh(d, a=300, b=2400, p=1.): return bp(n(d), a, b) * hump(d, p)
def pop(): d = .16; return sweep(d, 620, 170, 9) * np.exp(-30 * tt(d)) + .25 * bp(n(d), 1500, 7000) * np.exp(-120 * tt(d))
def boing(): d = .42; t = tt(d); return np.sin(2 * np.pi * np.cumsum(230 + 200 * np.exp(-6 * t) * np.sin(2 * np.pi * 15 * t) + 90 * t) / SR) * np.exp(-7 * t)
def plof(): d = .22; t = tt(d); return sweep(d, 170, 70, 5) * np.exp(-18 * t) + .5 * bp(n(d), 200, 1400) * np.exp(-24 * t)
def tap(f): d = .07; t = tt(d); return np.sin(2 * np.pi * f * t) * np.exp(-90 * t) + .5 * bp(n(d), 1200, 6000) * np.exp(-170 * t)
def bristle(d, dark): t = tt(d); return bp(n(d), 500 if dark else 900, 2600 if dark else 4800) * (.75 + .25 * np.sin(2 * np.pi * 23 * t)) * np.minimum(1, np.minimum(t / .04, (d - t) / .06))
def coins(): x = np.zeros(int(.35 * SR)); [x.__setitem__(slice(a, a + 2400), x[a:a + 2400] + np.sin(2 * np.pi * f * tt(.05)) * np.exp(-60 * tt(.05))) for a, f in zip((0, 2600, 5200, 8900), (3100, 4200, 3600, 4700))]; return x
def onair(): t = tt(.5); return sum(np.where(t >= s, np.sin(2 * np.pi * f * t) * np.exp(-9 * np.maximum(0, t - s)), 0) for f, s in ((784, 0), (1175, .12)))
for name, k in J["cues"]:
    x = sf.read("%s/voices04/%s.wav" % (H, name))[0]; x = np.asarray(x, float)
    if name[:4] == "ruby": y = bp(x, 260, 5200); x = y * np.sqrt((x ** 2).mean() / (y ** 2).mean())                                    # out of the TV
    a = np.abs(x) > .02 * np.abs(x).max(); x = x / np.sqrt((x[a] ** 2).mean()) * .15; x = np.tanh(x / .75) * .75; VO[at(k):at(k) + len(x)] += x
put(tap(700), q["cut"], -20); put(whoosh(.24), q["out"] + 2, -19); put(boing(), q["hop"], -13); put(plof(), q["hop"] + 10, -17); put(whoosh(.34, 200, 1500), q["v"], -21)
S2 = os.path.join(H, "../../.."); load = lambda p: np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", os.path.join(S2, p), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).astype(float); edge = lambda x, a=.01, b=.04: x * np.minimum(1, np.arange(len(x)) / (a * SR)) * np.minimum(1, np.arange(len(x))[::-1] / (b * SR))
pen, slap = load("fx/terrace/pen-signature.mp3"), load("fx/terrace/folder-slap.mp3"); first = lambda x, v=.12: int(np.argmax(np.abs(x) > v * np.abs(x).max())); pen, slap = pen[first(pen):], slap[max(0, first(slap, .3) - 200):]
b = sorted(J["brush"]); runs = []
for k in b:
    if runs and k - runs[-1][1] <= 1: runs[-1][1] = k
    else: runs.append([k, k])
for j, (a, z) in enumerate(runs): d = (z - a + 1) * 2000; x = np.resize(pen, d); put(edge(bp(x, 300, 5000 - 2200 * (j % 2)), .03, .08), a, -15)            # a real pen on paper for the brush
for j, k in enumerate(J["taps"]): put(tap((900, 1000, 1120, 820)[j % 4]), k, -14)
put(whoosh(.22), J["cain_in"], -20); put(whoosh(.24), J["cain_in2"], -23)
for i in range(12): put(tap(240 + 16 * i), Q["press"] + 2 + i, -27 + .6 * i)                                    # the wig rattles
put(pop(), J["off"], -10); put(whoosh(.5, 250, 1800), J["off"] + 1, -20); put(plof(), J["land"], -9); put(edge(slap[:int(.3 * SR)], .001, .1), J["land"], -13)
put(bristle(.42, 1), Q["bag"], -17); put(coins(), Q["bag"] + 2, -25); put(plof(), Q["rest"], -21); put(whoosh(.34, 300, 3000), Q["gone"], -14); put(onair(), Q["live"], -17); put(tap(520), Q["mr"], -13); put(plof(), Q["mr"], -14)
put(whoosh(.42, 200, 2200, .7), Q["dive"], -17); put(whoosh(.5, 180, 1700, 1.4), q["pull"] - 1, -18)
z = J["zero"]
for i in range(1, 20):
    k = z - i * 24
    if k > q["cut"]: put(tap(1900 if i % 2 else 1650), k, -30)
room = bp(np.concatenate([n(T / SR)]), 80, 900); room = room / room.std() * 10 ** (-51 / 20); k = 4800; room[:k] = room[:k] * np.linspace(0, 1, k) + room[-1] * 0; hum = .0022 * np.sin(2 * np.pi * 120 * np.arange(T) / SR)
MODE = os.environ.get("MUSIC", "both"); MU = np.zeros(T); ir = R.standard_normal(int(1.3 * SR)) * np.exp(-4.6 * tt(1.3)); ir = bp(ir, 200, 4500); ir /= np.sqrt((ir ** 2).sum())
def bed(src, f0, f1, rms, ring=True, wrap=False):
    """src from film frame f0 to f1 (past the end it runs on into frame 0); it is cut on f1 and only the room rings on."""
    d = at(f1 - f0); x = src[:d].copy(); x = x / np.sqrt((x ** 2).mean()) * rms; x = edge(x, .012, .012)
    if ring: t = sg.fftconvolve(x[-int(.5 * SR):], ir) * .55; y = np.zeros(d - int(.5 * SR) + len(t)); y[:d] = x; y[d - int(.5 * SR):] += t * np.minimum(1, np.arange(len(t)) / (.3 * SR)); x = y
    i = (at(f0) + np.arange(len(x))) % T; np.add.at(MU, i, x)
rb = load("music-bank/ruby/good-morning-ruby-theme-a.mp3"); rb = rb[4 * SR:12 * SR]; rb = np.r_[rb, rb]; tele = lambda x: bp(x, 240, 4800); vl = load("location-pack/vale/music/vale_podcast_theme.mp3")
if MODE in ("ruby", "both"): bed(tele(rb), Q["live"], Q["mr"], .040); bed(tele(rb), Q["dive"], N + q["cut"], .044)          # on air; it stops on the name; it is back with the camera and runs over the loop to the break
if MODE in ("vale", "both"): bed(vl, q["v"] + 4, J["off"], .046)                                                            # he starts to work; the wig stops it
if MODE == "vale": bed(vl[int(17.6 * SR):], Q["obve"], min(N, Q["obve"] + 48), .05)
e = np.sqrt(sg.fftconvolve(VO[:T] ** 2, np.ones(3600) / 3600, "same").clip(0)); duck = 1 - .45 * np.clip(e / .06, 0, 1); duckm = 1 - .5 * np.clip(sg.fftconvolve(e, np.ones(4800) / 4800, "same") / .05, 0, 1); m = VO[:T] + FX[:T] * duck + MU * duckm + room + hum
sf.write("/tmp/v54/mix.wav", m, SR, subtype="FLOAT"); r = subprocess.run("ffmpeg -hide_banner -i /tmp/v54/mix.wav -af ebur128 -f null -", shell=True, capture_output=True, text=True).stderr; lu = float(r.split("I:")[-1].split("LUFS")[0]); g = -15 - lu
subprocess.run('ffmpeg -v error -y -framerate 24 -i /tmp/v54/film/%04d.png -vf scale=720:-2 -c:v libx264 -crf 17 -pix_fmt yuv420p /tmp/v54/film.mp4', shell=True, check=True)
subprocess.run('ffmpeg -v error -y -i /tmp/v54/film.mp4 -i /tmp/v54/mix.wav -map 0:v -map 1:a -c:v copy -af "volume=%.2fdB,alimiter=limit=0.76:level=false:attack=2:release=60,aresample=48000" -c:a aac -b:a 224k "%s"' % (g, sys.argv[1] if len(sys.argv) > 1 else "/tmp/plan/Vale tapo juodrastis.mp4"), shell=True, check=True); print("mix", lu, "gain", g, "taps", len(J["taps"]), "strokes", runs)
