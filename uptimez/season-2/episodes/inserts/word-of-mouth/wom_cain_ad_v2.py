"""v2 (23 Dec 15:58): the fire and the water are Tomas's two Runway takes: Mike burning (medium) and the table (wide).   RW=/tmp/rw (frames f1, f2)
Vote for Cain: Mr. Vale's campaign film for Mike and Suzan Cain (Tomas, 23 Dec 15:41). Animatic on his Gemini picture: held drawing, blinks, simple mouths, candle, smoke, fire and water move.
    KOKORO_DIR=/tmp/kkm python3 wom_cain_ad_v2.py  -> board/wom_cain_ad_v2.mp4"""
import os, sys, math, subprocess, cairo, cv2, numpy as np, soundfile as sf, scipy.signal as sg
H = os.path.dirname(os.path.abspath(__file__)); V = os.path.join(H, "voices_cain"); W, HH, FPS, SR = 1080, 1920, 30, 48000; SRC = cv2.imread(os.path.join(H, "gemini_cain", "cain_dinner_16x9.jpg")); INK = (.12, .07, .06); BL, RD = (.12, .30, .72), (.85, .14, .15)
LINES = {"meet": ("Meet Mike Cain. And his lovely wife, Suzan.", "bm_george", .92, "en-gb"), "listens": ("Mike listens to both sides.", "bm_george", .92, "en-gb"), "yes1": ("Yes.", "am_michael", .9, "en-us"), "yes2": ("Yes!", "am_michael", 1., "en-us"), "everyone": ("He says yes to everyone.", "ef_dora", .95, "en-us"),
         "fire": ("Mike Cain. On fire, for you.", "bm_george", .9, "en-gb"), "vote": ("Vote for Cain.", "bm_george", .9, "en-gb"), "please": ("Please.", "ef_dora", .85, "en-us")}


def voices():
    from kokoro_onnx import Kokoro
    d = os.environ.get("KOKORO_DIR", "/tmp/kkm"); k = Kokoro("/tmp/kk/kokoro-v1.0.onnx", os.path.join(d, "voices-v1.0.bin"))
    for n, (t, v, s, l) in LINES.items():
        a, sr = k.create(t, voice=v, speed=s, lang=l); sf.write(os.path.join(V, n + ".wav"), a, sr)


def load(n):
    a, sr = sf.read(os.path.join(V, n + ".wav")); q = np.nonzero(np.abs(a) > .012)[0]; a = a[max(0, q[0] - 300):q[-1] + 1800]; a = sg.resample_poly(a, SR // 1000, sr // 1000).astype(np.float32); a[-600:] *= np.linspace(1, 0, 600); return a / np.sqrt((a ** 2).mean()) * .11


def ink(im, fn):
    s = np.dstack([im, np.full(im.shape[:2], 255, np.uint8)]).copy(); c = cairo.Context(cairo.ImageSurface.create_for_data(s, cairo.FORMAT_ARGB32, s.shape[1], s.shape[0], s.shape[1] * 4)); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); fn(c); return s[..., :3].copy()


def ell(c, x, y, a, b, col):
    c.save(); c.translate(x, y); c.scale(a, b); c.arc(0, 0, 1, 0, 7); c.restore(); c.set_source_rgba(*col); c.fill()


def flame(c, x, y, h, f, lean=0.):
    for k, col in ((1, (.96, .45, .10)), (.66, (1, .75, .20)), (.34, (1, .95, .70))):
        q = h * k * (1 + .10 * math.sin(f * 1.3 + k * 4)); w = q * .34; t = lean + w * .5 * math.sin(f * .9 + k); c.move_to(x + t, y - q); c.curve_to(x + w * 1.1, y - q * .45, x + w * 1.1, y, x, y); c.curve_to(x - w * 1.1, y, x - w * 1.1, y - q * .45, x + t, y - q); c.set_source_rgb(*col)
        if k == 1:
            c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4)
            c.stroke()
        else:
            c.fill()


def puffs(c, x, y, f, n, size, dark=.82):
    P = [(x + 26 * math.sin(i * 2.3 + f * .05) + ((f * 4 + i * 47) % (47 * n)) * .10, y - (f * 4 + i * 47) % (47 * n), size * (.5 + .9 * ((f * 4 + i * 47) % (47 * n)) / (47 * n))) for i in range(n)]
    for d, col in ((4, INK + (1,)), (0, (dark, dark, dark + .02, 1))):
        for a, b, r in P:
            if r < size * 1.3:
                ell(c, a, b, r + d, r * .85 + d, col)


def people(f, talk=None, amp=0., wet=False, calm=False):
    """his picture with a blink, a mouth that shuts between the syllables, and the candle alive."""
    im = SRC.copy()

    def fn(c):
        def lid(x, y, a, b, col):
            ell(c, x, y, a, b, col); c.move_to(x - a * .95, y + 4); c.curve_to(x - a * .4, y + b * .75, x + a * .4, y + b * .75, x + a * .95, y + 2); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
        if f % 97 in (40, 41, 42, 43):
            lid(1093, 323, 33, 25, (.76, .49, .34, 1)); lid(1206, 321, 27, 24, (.76, .49, .34, 1))
        if (f + 30) % 83 in (0, 1, 2, 3):
            lid(1860, 329, 19, 17, (.93, .73, .60, 1)); lid(1938, 329, 22, 18, (.93, .73, .60, 1))
        if (talk == "suzan" and amp < .35) or calm:
            ell(c, 1150, 430, 55, 27, (.80, .53, .37, 1)); c.move_to(1112, 422); c.curve_to(1130, 414, 1140, 418, 1150, 421); c.curve_to(1160, 418, 1172, 413, 1190, 418); c.curve_to(1172, 443, 1130, 446, 1112, 422); c.set_source_rgb(.60, .24, .19); c.fill(); c.move_to(1104, 416); c.curve_to(1125, 432, 1175, 432, 1197, 412); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
        if talk == "mike" and amp < .35:
            ell(c, 1912, 424, 46, 22, (.94, .75, .62, 1)); c.move_to(1868, 418); c.curve_to(1885, 436, 1930, 436, 1953, 409); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
        flame(c, 1785, 806, 50, f)
    return ink(im, fn)


def crop(im, x, y, w):
    h = w * 16 / 9; return cv2.warpAffine(im, np.float32([[W / w, 0, -x * W / w], [0, HH / h, -y * HH / h]]), (W, HH), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)


def text(c, s, x, y, size, col=(1, 1, 1), line=0, face="Lilita One"):
    c.select_font_face(face, 0, 0); c.set_font_size(size); e = c.text_extents(s); c.move_to(x - e.width / 2 - e.x_bearing, y); c.text_path(s)
    if line:
        c.set_source_rgb(*INK); c.set_line_width(line); c.stroke_preserve()
    c.set_source_rgb(*col); c.fill()


def sub(im, who, s):
    def fn(c):
        c.select_font_face("Lilita One", 0, 0); c.set_font_size(54); w = c.text_extents(s).width + 70; c.rectangle(540 - w / 2, 1310, w, 92); c.set_source_rgba(.07, .05, .08, .82); c.fill(); text(c, s, 540, 1374, 54, {"suzan": (.55, .95, .78), "mike": (1, .82, .5)}.get(who, (1, 1, 1)))
    return ink(im, fn)


def two(im, g, d):
    """both of them in the campaign's own frame."""
    w = 1470 - 60 * g / d; x = 1555 - w / 2; k = W / w; h = 1180; y0 = 60 + 12 * g / d; p = cv2.warpAffine(im, np.float32([[k, 0, -x * k], [0, k, -y0 * k]]), (W, h), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE)[:1010]; o = np.zeros((HH, W, 3), np.uint8); o[:, :540] = [int(v * 255) for v in BL[::-1]]; o[:, 540:] = [int(v * 255) for v in RD[::-1]]; o[420:1430] = p

    def fn(c):
        c.set_source_rgb(1, 1, 1); c.rectangle(0, 404, W, 16); c.rectangle(0, 1430, W, 16); c.fill(); text(c, "MIKE CAIN", 540, 345, 150, line=16); text(c, "HE SAYS", 330, 1580, 84, line=12); text(c, "YES.", 720, 1590, 150, (1, .85, .30), 16)
    return ink(o, fn)


def splash(c, u):
    """a sheet of water from the left, over the hair and the face; crop coordinates."""
    x = -500 + 1500 * u; c.set_line_width(9)
    for dx, dy, r in ((0, 0, 210), (-190, 60, 170), (150, -70, 150), (170, 110, 130), (-360, 120, 120), (290, 20, 90)):
        ell(c, x + dx, 430 + dy, r + 7, r * .62 + 7, INK + (1,))
    for dx, dy, r in ((0, 0, 210), (-190, 60, 170), (150, -70, 150), (170, 110, 130), (-360, 120, 120), (290, 20, 90)):
        ell(c, x + dx, 430 + dy, r, r * .62, (.58, .82, .96, 1))
    for dx, dy, r in ((40, -50, 110), (-150, 10, 80), (180, 70, 60)):
        ell(c, x + dx, 430 + dy, r, r * .28, (.88, .96, 1, 1))
    for i in range(12):
        a = i * 2.4; ell(c, x + 200 + 260 * math.cos(a) * (.6 + u), 540 + 250 * math.sin(a), 22, 26, INK + (1,)); ell(c, x + 200 + 260 * math.cos(a) * (.6 + u), 540 + 250 * math.sin(a), 16, 20, (.58, .82, .96, 1))


# id, seconds before the line, line, seconds after
S = [("1", .35, "meet", .35), ("2", .15, "listens", .2), ("2b", .1, "yes1", .3), ("2c", .1, "yes2", .35), ("3", .3, "everyone", .5), ("4", .25, "fire", .75), ("5", 2.25, None, 0), ("5b", 1.5, None, 0), ("6", .3, "vote", .35), ("6b", .15, "please", .75)]
VO, T, N = {}, {}, 0


import cain_burning_key as K
ROOM = cv2.GaussianBlur(crop(SRC, 20, 0, 640), (0, 0), 14).astype(np.float32)


def plan():
    global N
    for n in LINES:
        VO[n] = load(n)
    for i, a, l, b in S:
        d = round((a + (len(VO[l]) / SR if l else 0) + b) * FPS); T[i] = (N, d, N + round(a * FPS), l); N += d


def frame(f):
    i = [k for k in T if T[k][0] <= f < T[k][0] + T[k][1]][0]; t0, d, l0, l = T[i]; g = f - t0; amp = 0.; on = False
    if l:
        q = int((f - l0) / FPS * SR); on = -2 <= f - l0 and q < len(VO[l]) + 2400; z = VO[l][max(0, q):max(1, q + 1600)]; amp = float(np.sqrt((z ** 2).mean()) / .11) if on and len(z) else 0.
    tx = LINES[l][0] if l else ""
    if i == "1":
        im = two(people(f), g, d); return sub(im, "vale", "Meet Mike Cain." if g < d * .45 else "And his lovely wife, Suzan.") if on else im
    if i in ("2", "2b", "2c"):
        p = people(f, "mike" if i != "2" else None, amp); w = {"2": 700 - 50 * g / d, "2b": 560, "2c": 560}[i]; im = crop(p, 1610 if i == "2" else 1680, 0 if i == "2" else 20, w)
        if i == "2c":                                                # the other side: the same man from the mirror, his colours stay his
            q = crop(p, 1690, 20, 560)[:, ::-1].copy(); r = q.astype(np.int16); red = (r[..., 2] - np.maximum(r[..., 1], r[..., 0]) > 95) & (r[..., 1] < 85); blue = (r[..., 0] - r[..., 2] > 55) & (r[..., 1] - r[..., 2] > 8); red[:760] = blue[:760] = False; v = q.max(2)[..., None] / 215.
            im = np.where(red[..., None], np.clip(np.float32((180, 86, 40)) * v, 0, 255), np.where(blue[..., None], np.clip(np.float32((48, 44, 215)) * v * 1.15, 0, 255), q)).astype(np.uint8)
        return sub(im, "vale" if i == "2" else "mike", tx) if on else im
    if i == "3":
        im = crop(people(f, "suzan" if on else None, amp), 790 + 10 * g / d, 40, 610 - 30 * g / d); return sub(im, "suzan", tx) if on else im
    if i == "4":                                                     # medium: the take on the green, in the restaurant
        n = min(121, 13 + int(g / FPS * 24)); k = K.key(n); e = min(1, max(0, (g / d - .50) / .22)); e = e * e * (3 - 2 * e); w = 640 + 100 * e; cx = 545 - 40 * e; M = np.float32([[W / w, 0, -(cx - w / 2) * W / w], [0, W / w, -245 * W / w]]); k = k.astype(np.float32); k[..., :3] *= k[..., 3:] / 255; k = cv2.warpAffine(k, M, (W, HH), flags=cv2.INTER_CUBIC); im = np.clip(ROOM * (1 - np.clip(k[..., 3:] / 255, 0, 1)) + k[..., :3], 0, 255).astype(np.uint8); return sub(im, "vale", tx) if on else im
    if i in ("5", "5b"):
        n = (23 if i == "5" else 80) + int(g / FPS * 24); q = cv2.imread(os.path.join(K.RW, "f1", "%03d.png" % min(121, n)))
        if i == "5b":
            return crop(q, 1075, 0, 607)
        if n < 48:                                                   # his whole hair burned a moment ago in the medium: the same fire here until the water lands
            z = K.key(60 + n - 23)[:640].astype(np.float32); hs = cv2.cvtColor(z[..., :3].astype(np.uint8), cv2.COLOR_BGR2HSV); z[..., 3] *= ((hs[..., 0] < 32) & (hs[..., 1] > 190) & (hs[..., 2] > 190)); z = cv2.resize(z[260:640, 270:850][:, ::-1], None, fx=.56, fy=.50, interpolation=cv2.INTER_AREA); h, w = z.shape[:2]; x, y = 1190, 165 - h + 6; c0 = max(0, -y); al = z[c0:, :, 3:] / 255; q[y + c0:y + h, x:x + w] = q[y + c0:y + h, x:x + w] * (1 - al) + z[c0:, :, :3] * al
        im = two(np.zeros((1449, 2576, 3), np.uint8), 0, 1); im[420:1430] = 0; k = 1010 / 1080.; ww = W / k; im[420:1430] = cv2.warpAffine(q, np.float32([[k, 0, -(1040 - ww / 2) * k], [0, k, 0]]), (W, 1010), flags=cv2.INTER_AREA); return im
    o = np.zeros((HH, W, 3), np.uint8); o[:, :540] = [int(v * 255) for v in BL[::-1]]; o[:, 540:] = [int(v * 255) for v in RD[::-1]]; k = (g if i == "6" else 99); z = 1 + .25 * max(0, 1 - k / 5)

    def fn(c):
        c.translate(540, 760); c.scale(z, z); c.translate(-540, -760); text(c, "VOTE FOR", 540, 560, 150, line=16); text(c, "CAIN", 540, 890, 380, line=28); c.rectangle(140, 960, 800, 14); c.set_source_rgb(1, 1, 1); c.fill(); text(c, "YES.", 540, 1160, 170, (1, .85, .30), 16); text(c, "a film by Mr. Vale", 540, 1270, 48)
    im = ink(o, fn); return sub(im, "suzan", tx) if i == "6b" and on else im


def mix(mus=None):
    a = np.zeros(int(N / FPS * SR) + SR, np.float32); r = np.random.default_rng(3); tt = lambda d: np.arange(int(d * SR)) / SR; bp = lambda x, lo, hi: sg.sosfilt(sg.butter(2, (lo, hi), "band", fs=SR, output="sos"), x).astype(np.float32); nz = lambda x: r.normal(0, 1, len(x)); m = np.zeros_like(a)

    def at(b, t, x, g=1.):
        i = int(t * SR); x = x[:max(0, len(b) - i)]; b[i:i + len(x)] += g * x
    chord = ((0, 4, 7), (5, 9, 12), (7, 11, 14), (0, 4, 7)); beat = .5
    for n in range(int(N / FPS / beat) + 1):                          # a campaign piano, too warm; it stops dead at the water
        for j, s in enumerate(chord[n // 4 % 4] if n % 4 == 0 else (chord[n // 4 % 4][n % 3] + 12,)):
            x = tt(1.4); q = 261.6 * 2 ** (s / 12) / (2 if n % 4 == 0 else 1); at(m, n * beat, sum(np.sin(2 * np.pi * q * h * x) / h ** 2 for h in (1, 2, 3)) * np.exp(-x * 3.2) * np.minimum(1, x * 200), .030)
    m = m if mus is None else mus[:len(m)]                            # the film's own music (v3)
    s5, s6 = T["5"][0] / FPS + .92, T["6"][0] / FPS; m[int(s5 * SR):int(s6 * SR)] = 0
    env = np.ones_like(a)
    for i, (t0, d, l0, l) in T.items():
        if l:
            at(a, l0 / FPS, VO[l]); env[int((l0 / FPS - .1) * SR):int(l0 / FPS * SR) + len(VO[l])] = .5 if mus is None else .34
    a += m * sg.sosfiltfilt(sg.butter(1, 6, fs=SR, output="sos"), env).astype(np.float32)
    t4, d4 = T["4"][0] / FPS, T["4"][1] / FPS; x = tt(d4 * .85 + .95); at(a, t4 + .45, bp(nz(x), 200, 3500) * (.4 + .6 * (r.random(len(x)) > .9995)) * np.minimum(1, x * 1.2), .05); x = tt(.3); at(a, t4 + .10, bp(nz(x), 100, 1200) * np.sin(np.pi * x / .3), .25)
    x = tt(.7); at(a, s5, bp(nz(x), 300, 6000) * np.exp(-x * 6), .55); x = tt(1.1); at(a, s5 + .18, bp(nz(x), 4000, 12000) * np.exp(-x * 3), .16)
    
    for j, z in enumerate((.95, 1.6, 2.0, 2.45)):                      # drops
        x = tt(.09); at(a, s5 + z, np.sin(2 * np.pi * (900 + 160 * j + 5000 * x) * x) * np.exp(-x * 45), .10)
    x = tt(.4); at(a, s6, np.sin(2 * np.pi * 110 * x) * np.exp(-x * 12), .3); return a[:int(N / FPS * SR)]


if __name__ == "__main__":
    if sys.argv[1:] == ["voices"]:
        voices(); sys.exit()
    plan(); w = "/tmp/cain.wav"; sf.write(w, mix(), SR); os.makedirs(os.path.join(H, "board"), exist_ok=True); out = os.path.join(H, "board", "wom_cain_ad_v2.mp4"); G = []
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1080x1920", "-r", "30", "-i", "-", "-i", w, "-af", "loudnorm=I=-13.6:TP=-1.8:LRA=9,aresample=48000", "-vf", "scale=720:1280:out_color_matrix=bt709:out_range=tv", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    for f in range(N):
        i = np.ascontiguousarray(frame(f)); p.stdin.write(i.tobytes())
        if f % 15 == 7:
            G.append(cv2.resize(i, (230, 409), interpolation=cv2.INTER_AREA))
    p.stdin.close(); p.wait(); G += [np.full_like(G[0], 255)] * (-len(G) % 10); cv2.imwrite("/tmp/pol/cain.png", np.vstack([np.hstack(G[k:k + 10]) for k in range(0, len(G), 10)])); print("%.2f s" % (N / FPS), {k: round(v[0] / FPS, 2) for k, v in T.items()})
