"""Her Version, part 2 (Tomas, 29 Dec, 15:39-15:40: two parts; the second in another mood, to Mr. Vale's music). The throw, then the evening on the sofa from the mute on.
  python3 part2_v1.py sound <mix.wav> | picture <whole film.mp4> <out.mp4 without sound>"""
import sys, os, re, subprocess, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); W, H = 1080, 1920
src = open(HERE + "/film_v1.py").read(); LEN = eval(re.search(r"^LEN = (.*)$", src, re.M).group(1)); D = 1 / 15; A, t = {}, 0
for n, k in LEN: A[n] = t; t += k
HIT, CUT, END = dict(LEN)["hit"], A["mute"], t; to2 = lambda d: d - CUT + HIT                       # a drawing of the whole film -> of part 2
def sound(out):
    import soundfile as sf
    s = open(HERE + "/sound_v1.py").read().replace("while q < BACK - .1: add(", "while False: add(", 1); G = {"__name__": "s", "__file__": HERE + "/sound_v1.py"}; exec(compile(s, "sound_v1.py", "exec"), G); SR = G["SR"]; mix, vo, mus, fx, spans, _ = G["build"]()
    air = mix - vo - mus - fx; cut = lambda x: np.concatenate([x[:round(HIT * D * SR)], x[round(CUT * D * SR):]]); vo, fx, tv, air = map(cut, (vo, fx, mus, air)); N = len(vo); T = lambda d: to2(d) * D
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", HERE + "/../../../location-pack/vale/music/vale_podcast_theme.mp3", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout; m = np.frombuffer(raw, np.float32).astype(float); m = m / m[:int(20 * SR)].std() * 10 ** (-24 / 20)
    B = 60 / 116; back = T(A["sip"] + 10); press = T(A["again"] + 28); v = np.zeros(N)
    def put(t0, t1, at, fo):                                                                          # his theme from t0 to t1, at a time of the film
        x = m[int(t0 * SR):int(t1 * SR)].copy(); f = int(fo * SR); x[-f:] *= np.linspace(1, 0, f); g = int(.004 * SR); x[:g] *= np.linspace(0, 1, g); i = int(at * SR); x = x[:N - i]; v[i:i + len(x)] += x
    put(.03, .03 + 24 * B, back - 24 * B, .012)                                                       # six bars, and he stops it on the bar line, with the remote
    put(.03 + 36 * B, 20.9, press - 3 * B, .12)                                                       # the brass: its last note is his thumb on the button
    e = int(.15 * SR); v[-e:] *= np.linspace(1, 0, e); tv[int(T(A["again"]) * SR):] = 0; duck = np.ones(N)
    for f, a, b in spans:
        if a >= CUT * D: a, b = a - CUT * D + HIT * D, b - CUT * D + HIT * D; duck[int((a - .08) * SR):int((b + .1) * SR)] = 10 ** (-7 / 20); print("%-8s %.2f-%.2f" % (f, a, b))
    k = 2400; duck = np.convolve(np.pad(duck, k, mode="edge"), np.ones(k) / k, "same")[k:k + N]; v *= duck; print("theme %.2f-%.2f, brass from %.2f, the press %.2f, end %.2f" % (back - 24 * B, back, press - 3 * B, press, N / SR)); sf.write(out, (vo + fx + tv + v + air).astype(np.float32), SR, subtype="FLOAT")
def evening():
    """the room later at night: one lamp on the two of them, the corners go dark; her skin and hair stay as in part 1 (30 Dec, 07:32). It stands still"""
    y, x = np.mgrid[0:H, 0:W].astype(np.float32); r = np.sqrt(((x - 600) / 760) ** 2 + ((y - 900) / 800) ** 2); k = np.clip((r - .45) / .95, 0, 1); k = (k * k * (3 - 2 * k))[..., None]; return np.float32([.92, .96, 1.0]) * (1 - k) + np.float32([.50, .47, .50]) * k
def picture(film, out):
    dec = subprocess.Popen(["ffmpeg", "-v", "error", "-i", film, "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE); enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "%dx%d" % (W, H), "-r", "30", "-i", "-", "-c:v", "libx264", "-crf", "17", "-preset", "medium", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", out], stdin=subprocess.PIPE)
    L = evening(); f = 0; dark = lambda d: d >= CUT and not A["forgive"] <= d < A["again"]; prev = None
    while 1:
        b = dec.stdout.read(W * H * 3)
        if len(b) < W * H * 3: break
        d = f // 2; f += 1
        if HIT <= d < CUT: continue
        if dark(d): b = (np.frombuffer(b, np.uint8).reshape(H, W, 3) * L).clip(0, 255).astype(np.uint8).tobytes()
        enc.stdin.write(b)
    enc.stdin.close(); enc.wait()
if __name__ == "__main__": {"sound": sound, "picture": picture}[sys.argv[1]](*sys.argv[2:])
