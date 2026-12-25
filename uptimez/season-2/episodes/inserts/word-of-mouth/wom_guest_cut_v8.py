"""Word of Mouth "Be My Guest", rough cut v8: they call each other by name (Tomas, 24 Dec 20:47: A, A). Was v7 (Tomas, 24 Dec 19:56: is the loop clear? next day; "Hello, this is Mr. Vale", podcast Word of Mouth, "today's guest is Don from UptimeZ"). NEXT DAY in the dark studio, the neon comes on, he opens his show; at the end the studio slides away like a backdrop and the two are at the kiosk again: the same people, the same place on the screen.
    RW=/tmp/rw E02_CUT=... python3 wom_guest_cut_v8.py [out.mp4 | sheet]"""
import sys; ARGS = sys.argv[1:]; sys.argv = sys.argv[:1]
import os, math, subprocess, cv2, numpy as np, soundfile as sf, wom_guest_cut_v2 as G
k = [n for n, _, _ in G.SH].index("tell"); G.SH[k:k] = [("next", [], 17), ("hello", [(1, "hello")], 3), ("today", [(1, "today")], 3)]
import wom_guest_cut_v6 as V
M, F, S, B1, C0, T, L0, SR, FPS, e3, wd = V.M, V.F, G.S, G.B1, G.C0, G.T, G.L0, 48000, 30, G.e3, G.wd
WIPE = 13; t0, d = T["fee"]; T["fee"] = (t0, d + WIPE); N = F.N = G.N = M.N = t0 + d + WIPE; FEE = d                      # the loop: thirteen pictures more
LONE, GUEST = B1.card("Mr. Vale's", "PODCAST"), B1.card("Today's guest:", "DON", "UPTIMEZ"); FULL, NEAR = (0, 0, 1080), (30, 330, 960); PEOPLE = lambda: [("@v", B1.XV, B1.KV), ("don_@d", B1.XD, B1.KD)]
_c = {}
def hall(card, key): return S.scene(PEOPLE(), card)


def nextday(g):
    """dark; the words; the lights stutter and stay."""
    G.vale("vale", smk=0); G.don("calm"); im = G.crop(hall(LONE, 0), *FULL); lit = g in (11, 12) or g >= 15
    if not lit: im = (im * np.array([.34, .22, .20])).astype(np.uint8)
    if g < 11:
        z = 1.12 - .12 * e3(g / 4.)

        def fn(c): c.save(); c.translate(540, 900); c.scale(z, z); c.select_font_face("Lilita One"); c.set_font_size(190); e = c.text_extents("NEXT DAY"); c.move_to(-e.width / 2 - e.x_bearing, 60); c.text_path("NEXT DAY"); c.set_source_rgb(.08, .05, .08); c.set_line_width(26); c.set_line_join(1); c.stroke_preserve(); c.set_source_rgb(1, .93, .72); c.fill(); c.restore()
        im = G.paint(im, fn)
    return im


def hello(f, g):
    w = wd("hello"); c = G.shape("hello", f); G.vale("vale", G.vm(c), sq=.014 * G.loud("hello", f), lean=8 * G.hit(f, [w[0], w[4]]), shut=F.blink(g, 34)); G.don("calm", shut=F.blink(g, 20, 60), lean=5 * math.sin(g / 7.)); return G.line("hello", hall(LONE, 0), f, "Hello. This is Mr. Vale.\nWord of Mouth." if 0 else ("Hello. This is Mr. Vale." if f < w[-3] - 1 else "Word of Mouth."), G.ps("h1" if f < w[-3] - 1 else "h2", "vale", FULL))


def today(f, g):
    w = wd("today"); c = G.shape("today", f); up = f >= w[2]; u = f - w[2]; G.vale("vale", G.vm(c), sq=.014 * G.loud("today", f), lean=6 * G.hit(f, [w[0]]), shut=F.blink(g, 40)); G.don("point" if up else "calm", lean=M.spring(u, -26) if up else 14 * e3((f - w[2] + 5) / 4.), sq=-.04 * math.exp(-u / 4.) if up else 0, shut=F.blink(g, 50)); return G.line("today", hall(GUEST if up else LONE, 0), f, "Today's guest: Don,\nfrom UptimeZ." if 0 else "Today's guest: Don from UptimeZ.", G.ps("h3", "vale", NEAR))


def fee(f):
    """the studio is a backdrop: it slides off to the left and the kiosk stands behind; Vale's finger is on the bagel where the button was."""
    g = f - T["fee"][0]; T["fee"] = (T["fee"][0], FEE)
    try: im = V.frame(min(f, T["fee"][0] + FEE - 1))
    finally: T["fee"] = (T["fee"][0], FEE + WIPE)
    if g < FEE: return im
    if "k" not in _c: _c["k"] = V.frame(0)
    u = e3((g - FEE + 1) / float(WIPE)); x = 1170 - u * 1280; y = np.arange(1920, dtype=np.float32)[:, None]; X = np.arange(1080, dtype=np.float32)[None]; edge = x + 110 * (1 - y / 960.) * .9; m = np.clip(X - edge, 0, 1)[..., None]; o = (im * (1 - m) + _c["k"] * m); b = ((X - edge > -34) & (X - edge < 0))[..., None]; o = np.where(b, np.array([150, 222, 250]), o); k = (((X - edge > -42) & (X - edge <= -34)) | ((X - edge >= 0) & (X - edge < 8)))[..., None]; return np.where(k, np.array([18, 18, 31]), o).astype(np.uint8)


def frame(f):
    n = [k for k in T if T[k][0] <= f < T[k][0] + T[k][1]][0]; g = f - T[n][0]
    if n == "fee": return fee(f)
    if n == "next": return nextday(g)
    if n in ("hello", "today"): g -= g % 2; f2 = T[n][0] + g; G.CAMF[0] = f; G.NOW[0] = f2; G.LIFE[0] = .011; return (hello if n == "hello" else today)(f2, g)
    return V.frame(f)


def mix():
    a = M.mix(); r = np.random.default_rng(9); tt = lambda d: np.arange(int(d * SR)) / SR

    def at(f, x, g): i = int(f / FPS * SR); x = x[:max(0, len(a) - i)]; a[i:i + len(x)] += (g * x).astype(np.float32)
    n = T["next"][0]; x = tt(.5); at(n, np.sin(2 * np.pi * (150 - 60 * x) * x) * np.exp(-x * 8), .30)                       # a low knock on the words
    for q, l in ((11, .06), (15, .30)): x = tt(l); at(n + q, (np.sign(np.sin(2 * np.pi * 100 * x)) * .5 + np.sin(2 * np.pi * 3100 * x) * .3) * np.exp(-x * 10), .07); x = tt(.05); at(n + q, r.normal(0, 1, len(x)) * np.exp(-x * 120), .12)      # the neon
    x = tt(.12); at(wd("today")[2], np.sin(2 * np.pi * 880 * x) * np.exp(-x * 30), .10)
    w = T["fee"][0] + FEE; x = tt(WIPE / FPS); y = np.convolve(r.normal(0, 1, len(x)), np.ones(14) / 14, "same") * np.sin(np.pi * x / x[-1]) ** 2; at(w, y, .30); s = np.convolve(r.normal(0, 1, len(x)), np.ones(40) / 40, "same") * np.linspace(0, 1, len(x)); at(w, s, .03); return a      # the backdrop slides; the street is back


if __name__ == "__main__":
    print("%.2f s" % (N / FPS), {k: round(v[0] / FPS, 2) for k, v in T.items()}); bad = lambda: [(k, v[1]) for k, v in C0.BUB.items() if v[1] is None or v[1][0] < 18 or v[1][2] > 522 or v[1][3] > 720]
    if ARGS and ARGS[0] == "sheet":
        f0 = lambda n, *q: [T[n][0] + x for x in q]; P = [cv2.resize(frame(f), (270, 480), interpolation=cv2.INTER_AREA) for f in f0("payhim", 2, 8, 20, 36, 48, 56) + f0("count", 2, 10) + f0("eye", 2, 10) + f0("podcast", 3, 10, 20, 40) + f0("next", 11, 13)]; cv2.imwrite("/tmp/rv/g8.png", np.vstack([np.hstack(P[:8]), np.hstack(P[8:])])); print(bad()); sys.exit()
    w = "/tmp/guest8.wav"; sf.write(w, mix(), SR); out = ARGS[0] if ARGS else "/tmp/Be_My_Guest_juodrastis.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1080x1920", "-r", "30", "-i", "-", "-i", w, "-af", "loudnorm=I=-14.5:TP=-1.8:LRA=11,aresample=48000", "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    for f in range(N): p.stdin.write(np.ascontiguousarray(frame(f)).tobytes())
    p.stdin.close(); p.wait(); print("bubbles", bad())
