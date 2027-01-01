"""*My Turn*, the ending as a moving draft, no voices (Tomas, 31 Dec: "darom"). 1080x1920, 30 fps, 14 beats of 94 BPM.
  UPTIMEZ_CANON=<uptimez> python3 ending_v1.py <out.mp4>          python3 ending_v1.py --sheet <out.png>
0-4 the finger close, on the beat | 4-8 all of him, Don and Ruby on his TV | 7.5 he looks down, the finger stops in the air | 10 it lies down | 10.9 closer: into the camera, a smile, "My turn." | back to 0."""
import os, sys, subprocess, cv2, numpy as np, cairo
CANON = os.path.join(os.environ.get("UPTIMEZ_CANON", "/home/claude/uptimez"), "src"); sys.path.insert(1, CANON)
from stills_v1 import S2, W, H, INK, size, put, draw
import rap, ruby_talk, vale_taps, speech
FPS, BPM = 30, 94; B = 60 / BPM; N = round(14 * B * FPS)
CLOSE, DOWN, AIR, LIE, NEAR, SMILE, LINE, OFF = [x * B for x in (4, 7.5, 8 + 10 / 15, 10, 10.9, 11.9, 12.4, 13.7)]
T = 1384; K = 1.144; OX, OY = 540 - int(969 * K), T - int(873 * K); SX0, SY0, SX1, SY1 = 75, 223, 1005, 749
NF = S2 + "/characters/new_faces_library/vale/"
_c = {}


def memo(k, f):
    if k not in _c: _c[k] = f()
    return _c[k]


def plate():
    """his wall and his TV, the screen's mask"""
    a = cv2.imread(S2 + "/location-pack/vale/gemini/tv_wall_deco.jpg"); im = cv2.resize(a, (W, int(a.shape[0] * W / a.shape[1])), interpolation=cv2.INTER_AREA)[:H].copy()
    g = (im[..., 1] > 200) & (im[..., 0] < 90) & (im[..., 2] < 90); m = cv2.GaussianBlur(cv2.dilate(g.astype(np.uint8), np.ones((9, 9), np.uint8)).astype(np.float32), (0, 0), .6)[..., None]
    d = np.clip((np.mgrid[0:H, 0:W][0] - SY1) / 500, 0, 1)[..., None]; return (im * (1 - .45 * d)).astype(np.uint8), m


def screen(t):
    """Don sings and moves, Ruby's thumb goes up and her smile closes; twelve drawings a second"""
    n = int(t * 12); w, h = SX1 - SX0, SY1 - SY0

    def make():
        bg = cv2.imread(S2 + "/episodes/inserts/word-of-mouth/wom_zoe/ruby_studio_plate.png"); k = w / bg.shape[1]; im = cv2.resize(bg, None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC)[60:60 + h].copy()
        r = ruby_talk.frame("witness", min(186 + int((n - int(CLOSE * 12)) * 1.3), 238) if n >= int(CLOSE * 12) else 186); put(im, size(r, 990), 480, 48)
        y, x = np.where(rap.band("DON", 0)[..., 3] > 40); q = rap.band("DON", (n * 2) % 96)[y.min() - 14:y.max() + 1, x.min() - 10:x.max() + 11]; put(im, size(q, int(h * 2.02)), -w * .05, h * .01)
        return (im * .82).astype(np.uint8)
    return memo(("tv", n), make)


def world(t):
    im, m = memo("plate", plate); f = im.copy(); f[SY0:SY1, SX0:SX1] = screen(t); im = (im * (1 - m) + f * m).astype(np.uint8); wood = [c / 255 for c in vale_taps.WOOD["tap"][::-1]]

    def table(c):
        for a, b, col in ((T, 1764, wood), (1764, 1782, (.72, .55, .26)), (1782, 1820, (.33, .20, .15)), (1820, H, (.30, .20, .16))): c.rectangle(-10, a, W + 20, b - a); c.set_source_rgb(*col); c.fill()
        c.set_source_rgb(*INK)
        for y, l in ((1764, 5), (1782, 4), (1820, 7)): c.set_line_width(l); c.move_to(0, y); c.line_to(W, y); c.stroke()
    return draw(im, table)


def face(n):
    """a head of his library in the clip's skin"""
    def make():
        f = cv2.imread(NF + "%02d.png" % n, -1); b = f.astype(int); s = (b[..., 3] > 250) & (b[..., 2] > 215) & (b[..., 1] > 160) & (b[..., 2] > b[..., 0] + 30); g = np.array((176, 203, 254)) / np.median(f[s][:, :3], 0)
        p = f.astype(np.float32); w = np.clip((p[..., 2:3] - 60) / 120, 0, 1); p[..., :3] = np.clip(p[..., :3] * (1 + (g - 1) * w), 0, 255); return p.astype(np.uint8)
    return memo(("face", n), make)


def finger(t):
    """which drawing of the tap: on the beat, then stopped in the air, then laid down without a sound"""
    if t < AIR: return vale_taps.on_beat(t + 1e-4, BPM)
    if t < LIE: return 10
    return ([10, 13, 13, 14, 14] + [3] * 999)[int((t - LIE) * FPS / 2)]


def look(t):
    if t < DOWN: return 37
    if t < NEAR: return 3
    if t < SMILE: return 26
    return 30 if t < SMILE + .10 else 32


def wide(t):
    im = world(t); i = finger(t); v = memo(("body", i), lambda: cv2.resize(vale_taps.tap(i), None, fx=K, fy=K, interpolation=cv2.INTER_CUBIC)[:1764 - OY - 4]); put(im, v, OX, OY)
    n = look(t); g = 1.756; q = memo(("head", n), lambda: size(face(n)[4:314], int(310 * g))); put(im, q, 540 - int((27 + 133.5) * g), OY + int(33.8 * K) - int(6 * g)); return im


def close(t):
    i = finger(t); s = 1.2; q = memo(("close", i), lambda: cv2.resize(vale_taps.tap(i, True), None, fx=s, fy=s, interpolation=cv2.INTER_CUBIC)); im = np.zeros((H, W, 3), np.uint8)
    im[:] = memo("near wall", lambda: cv2.resize(memo("plate", plate)[0][T - 480:T, 700:970], (W, H), interpolation=cv2.INTER_CUBIC)); foot = q.shape[0] - 6; im[foot:] = np.median(q[foot - 12:foot, :, :3].reshape(-1, 3), 0); return put(im, q, -(500 * s), 0)


def near(t):
    """closer on his face; his line in the free wall beside the jaw"""
    a = wide(t); z = 1.28; x0, y0 = int(540 - 540 / z), 240; im = cv2.resize(a[y0:y0 + int(H / z), x0:x0 + int(W / z)], (W, H), interpolation=cv2.INTER_CUBIC)
    if LINE <= t < OFF:
        speech.series_look(); mx, my = 540, (OY + 33.8 * K + 240 * 1.756 - y0) * z

        def f(c): c.scale(2, 2); _c["box"] = speech.draw(c, "My turn.", (mx / 2, my / 2 - 10, 62), aim=((mx - 178) / 2, my / 2))
        draw(im, f)
    return im


def frame(n):
    t = n / FPS; return close(t) if t < CLOSE else wide(t) if t < NEAR else near(t)


def sound(path):
    """a stand-in beat at Don's tempo, thin as from a TV, quieter once the finger stops; the clip's own knock at every hit"""
    import wave
    R = 48000; L = int(N / FPS * R); m = np.zeros(L); rng = np.random.default_rng(4); raw = subprocess.run(["ffmpeg", "-v", "error", "-i", vale_taps.gags.LIB + "/vale_tap/take.mp4", "-ac", "1", "-ar", str(R), "-f", "f32le", "-"], capture_output=True).stdout; knock = np.frombuffer(raw, np.float32)[:int(.2 * R)]

    def add(t, x, g, o=m):
        a = int(t * R); x = x[:max(0, L - a)]; o[a:a + len(x)] += x * g
    tt = np.arange(int(.32 * R)) / R; kick = np.sin(2 * np.pi * (55 * tt + 9 * (1 - np.exp(-tt * 28)))) * np.exp(-tt * 11); hat = np.diff(rng.normal(size=int(.05 * R) + 1)) * np.exp(-np.arange(int(.05 * R)) / R * 90); clap = np.diff(rng.normal(size=int(.16 * R) + 1)) * np.exp(-np.arange(int(.16 * R)) / R * 26)
    for b in range(14):
        add(b * B, kick, .5)
        for h in (0, .5): add((b + h) * B, hat, .10)
        if b % 2: add(b * B, clap, .13)
        f = (55, 55, 65.4, 49)[b // 2 % 4]
        for h, d in ((0, .4), (.75, .2)): u = np.arange(int(d * B * R)) / R; add((b + h) * B, np.tanh(3 * np.sin(2 * np.pi * 4 * f * u)) * np.minimum(1, np.minimum(u * 200, (d * B - u) * 80)), .16)
    t = np.arange(L) / R; duck = np.interp(t, [0, AIR, AIR + .12, L / R - .05, L / R], [1, 1, .3, .3, 1]); o = np.tanh(m * 3.2) * duck * .5 + rng.normal(size=L) * .0012
    for b in range(9): add(b * B, knock / np.abs(knock).max(), .75, o)
    o = np.tanh(o * 1.5); o = o / np.abs(o).max() * .68; w = wave.open(path, "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes((o * 32767).astype("<i2").tobytes()); w.close()


if __name__ == "__main__":
    if sys.argv[1] == "--sheet":
        ts = [0, .4, CLOSE, CLOSE + .4, DOWN + .06, 8 * B + .01, AIR + .3, LIE + .6, NEAR + .1, SMILE + .05, SMILE + .25, LINE + .3]; I = [cv2.resize(frame(min(N - 1, int(np.ceil(t * FPS - 1e-6)))), (450, 800), interpolation=cv2.INTER_AREA) for t in ts]
        cv2.imwrite(sys.argv[2], np.vstack([np.hstack(I[:6]), np.hstack(I[6:])])); print(N, N / FPS, _c.get("box"))
    else:
        sound("/tmp/mt/ending.wav"); p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1080x1920", "-r", "30", "-i", "-", "-i", "/tmp/mt/ending.wav", "-vf", "scale=out_color_matrix=bt709", "-c:v", "libx264", "-crf", "17", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", sys.argv[1]], stdin=subprocess.PIPE)
        for n in range(N): p.stdin.write(frame(n).tobytes())
        p.stdin.close(); p.wait(); print(N, N / FPS)
