"""Word of Mouth #0 "Get me this client": rough cut v1 (code only, no credits). 1080x1920, 30 fps, a loop.
    python3 wom_00_cut_v1.py [vale voice]  -> board/wom_00_rough_v1.mp4 + the checks (exit 1 on a fault)"""
import os, sys, subprocess, cairo, cv2, numpy as np, soundfile as sf
H = os.path.dirname(os.path.abspath(__file__)); UZ = os.path.abspath(os.path.join(H, "..", "..", "..", "..")); S2 = os.path.join(UZ, "season-2"); VD = os.path.join(S2, "location-pack", "vale"); ARG = sys.argv[1] if len(sys.argv) > 1 else "bm_george"; sys.argv = sys.argv[:1]
sys.path[:0] = [VD, H, os.path.join(UZ, "src")]
import vale_people_v1 as P, vale_plates_v1 as R, vale_set_v2 as V, vale_sting_phone_v1 as PH, speech, speech_gate
from vale_people_v1 import surf, over, C
speech.series_look(); FPS, SR, W, HH = 30, 48000, 1080, 1920; TV0 = cv2.imread(os.path.join(S2, "location-pack", "dentist", "tv", "tv_ruby_don.png")); E = R.EDGE["living"] + 1; X, K = 292, .78
VO = lambda n: sf.read(os.path.join(H, "voices00", n + ".wav"))


def up(a, sr):
    import scipy.signal as s; return s.resample_poly(a, SR, sr).astype(np.float32)


def tight(a, sr):
    e = np.array([np.abs(a[i:i + sr // 100]).max() for i in range(0, len(a), sr // 100)]); on = np.nonzero(e > .02)[0]; return a[max(0, on[0] * (sr // 100) - sr // 50):(on[-1] + 4) * (sr // 100)]


v, sr = VO("vale_" + ARG); q = np.abs(v) < 1e-4; run = 0; cutp = None                                            # the audition file holds both lines with 0.35 s between
for i in range(len(v)):
    run = run + 1 if q[i] else 0
    if run == int(.3 * sr):
        cutp = i; break
LINES = {"vale1": up(tight(v[:cutp], sr), sr), "vale2": up(tight(v[cutp:], sr), sr), "ruby1": up(tight(*VO("ruby_the_bald_one")), 24000), "ruby2": up(tight(*VO("ruby_dinner_it_is")), 24000), "don": up(tight(*VO("don_want_to_be_found")), 24000)}
LEN = {k: len(a) / SR for k, a in LINES.items()}
#        id, start pad, line, tail
SHOTS = [("s1", 2.8, None, 0), ("s2", .75, "don", .55), ("s3", .65, "vale1", .35), ("s4", .35, "ruby1", .45), ("s5", .30, "vale2", .35), ("s6", .55, "ruby2", 1.0), ("s7", .8, None, 0)]
T, t = {}, 0
for n, pad, line, tail in SHOTS:
    d = round((pad + (LEN[line] if line else 0) + tail) * FPS); T[n] = (t, d, line, t + round(pad * FPS)); t += d
N = t


def level(line, f0, f):
    """0 shut, 1 small, 2 open, held two frames."""
    a = LINES[line]; i = (f - f0) // 2 * 2; s = a[max(0, int(i / FPS * SR)):int((i + 2) / FPS * SR)]
    if i < 0 or not len(s):
        return 0
    r = np.sqrt((s ** 2).mean()) / (np.sqrt((a ** 2).mean()) + 1e-6); return 2 if r > 1.05 else 1 if r > .28 else 0


# ------------------------------------------------------------------ the room
def tv(open_):
    if open_:
        return TV0
    o = TV0.copy(); x0, y0, x1, y1 = 706, 246, 808, 284; m = o[y0:y1, x0:x1]; h = y1 - y0; s = cv2.resize(m, (x1 - x0, h // 2)); o[y0:y1, x0:x1] = np.median(o[y1 + 2:y1 + 6, 740:770].reshape(-1, 3), 0); o[y0 + 8:y0 + 8 + h // 2, x0:x1] = s; return o


base = R.load(("living", 1)); ROOM = {o: V.s2_tv.on_plate(base.copy(), tv(o), hang=True, std=V.s2_tv.STD) for o in (0, 1)}


def sit(body, hand, line_y, talk=1, x=X, dy=0):
    img = ROOM[talk].copy(); r = cv2.resize(body, None, fx=K, fy=K, interpolation=cv2.INTER_AREA); V.blit(img, r[: int(line_y * K) + 6], int(x - C / 2 * K), E - int(round(line_y * K)) + dy); img[E:] = base[E:]
    h = cv2.resize(hand, None, fx=K, fy=K, interpolation=cv2.INTER_AREA); V.blit(img, h, int(x - C / 2 * K), E - int(round(line_y * K))); return img


P.CAST["dust_out"] = ("31b_vale_moves_A.jpg", 1); flat, d_in, d_out = P.who("vale"), P.who("vale_dust"), P.who("dust_out")


def head(onto, frm):
    """the turned head of the dust cell on another body: the cells share the neck and the scarf; the hands beside the jaw stay with their body."""
    o = onto.copy(); o[60:395, 280:712] = frm[60:395, 280:712]; o[395:428, 290:690] = frm[395:428, 290:690]; o[428:500, 290:628] = frm[428:500, 290:628]; return o


turned = head(flat[0], d_in[0]); out_turned = head(d_out[0], d_in[0])
SH = (int(X + (652 - 512) * K), E - int((847 - 462) * K))                                                         # his shoulder in the room


def bits(img, L):
    if not L:
        return img
    b, s, c = surf()
    for x, y, k, a, dust in L:
        if dust:
            c.arc(x, y, k, 0, 7); c.set_source_rgba(.86, .83, .78, a); c.fill(); continue
        c.save(); c.translate(x, y); c.rotate(a); c.scale(k, k); c.move_to(-24, 5)
        for p in ((-11, -17), (12, -15), (25, 2), (10, 15), (-12, 14)):
            c.line_to(*p)
        c.close_path(); c.restore(); V.fs(c, (.80, .77, .72), 4)
    s.flush(); return over(img, b)


rng = np.random.default_rng(5); PUFF = rng.uniform(-1, 1, (9, 2)); LAND, F1, F2 = 18, 53, 60


def s1(f):
    b, h, ln = flat; dy = 0; L = []
    if f < 10:
        pass
    elif f < LAND:
        u = (f - 10) / (LAND - 10); L.append((SH[0] - 4, -30 + (SH[1] - 14 + 30) * u * u, 1.15, u * 3, 0))
    elif f < F1:
        L.append((SH[0] - 4, SH[1] - 14 + (3 if f < LAND + 2 else 0), 1.15, 3.0, 0))
    if LAND <= f < LAND + 16:
        u = (f - LAND) / 16; dy = 4 if f < LAND + 2 else 2 if f < LAND + 4 else 0
        L += [(SH[0] + p[0] * 95 * u ** .6, SH[1] - 20 - (1 + p[1]) * 34 * u ** .6, 15 * (1 - u) + 5, .55 * (1 - u), 1) for p in PUFF]
        L += [(SH[0] + sx * 110 * u, SH[1] - 120 * u + 250 * u * u, .38, 5 * u, 0) for sx in (-.5, .7, 1.2)]
    if 32 <= f < 46:
        b = turned
    elif 46 <= f < F1 or F1 + 4 <= f < F2 or F2 + 4 <= f < 74:
        b, h, ln = d_in
    elif F1 <= f < F1 + 4 or F2 <= f < F2 + 4:
        b, h, ln = out_turned, d_out[1], d_out[2]
    if F1 <= f < F1 + 14:                                                                                            # flicked away to the right
        u = (f - F1) / 14; L.append((SH[0] + 40 + 760 * u, SH[1] - 30 - 260 * u + 330 * u * u, 1.15, 3 + 9 * u, 0))
    if F2 <= f < F2 + 10:
        u = (f - F2) / 10; L += [(SH[0] + 30 + s_ * 300 * u, SH[1] - 20 - 90 * u + 150 * u * u, .34, 6 * u, 0) for s_ in (.6, 1)]
    return bits(sit(b, h, ln, 0, dy=dy), L)


def crop(im, x, y, w):
    return cv2.warpAffine(im, np.float32([[W / w, 0, -x * W / w], [0, W / w, -y * W / w]]), (W, HH), flags=cv2.INTER_CUBIC if w < W else cv2.INTER_AREA)


# ------------------------------------------------------------------ lines
BUB = {}


def bubble(shot, img, text, face, mouth, chin):
    if shot not in BUB:
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, HH); c = cairo.Context(s); c.scale(2, 2); box, tip = speech.draw(c, text, face, mouth=mouth, chin=chin, below=True); s.flush()
        a = np.ndarray((HH, W, 4), np.uint8, s.get_data()).copy(); BUB[shot] = (a, box, tip)
    a = BUB[shot][0].astype(np.float32); return (img * (1 - a[..., 3:] / 255) + a[..., :3]).astype(np.uint8)


VF, VM, VC = (257, 275, 115), (257, 364), (258, 384); RF, RM, RC = (232, 227, 130), (240, 310), (238, 345)
RUBY = {n: crop(cv2.imread(os.path.join(H, "board", "ruby", n + ".png")), 40, 0, 1000) for n in ("base_X", "base_blink", "base_C", "base_A", "base_E", "onair_X", "onair_A", "onair_E", "onair_O")}
cache = {}


def vale_close(mouth, shut):
    k = (mouth, shut)
    if k not in cache:
        b = PH.patch(PH.body, PH.src[mouth], PH.MOUTH); b = PH.patch(b, PH.src["shut"], PH.EYES) if shut else b; cache[k] = crop(sit(b, PH.hand, PH.T, x=300), 0, 700, 640)
    return cache[k]


def frame(f):
    n = [s for s in T if T[s][0] <= f < T[s][0] + T[s][1]][0]; t0, d, line, l0 = T[n]; g = f - t0; said = line and l0 - 2 <= f < l0 + round(LEN[line] * FPS) + 8
    if n == "s1":
        return s1(g)
    if n == "s7":
        return sit(*flat, 0)
    if n == "s2":
        u = min(1, g / 20); u = u * u * (3 - 2 * u); w = 1080 + (800 - 1080) * u; return crop(sit(*flat, 1 if level(line, l0, f) else 0), 141 * u, 70 * u, w)
    if n in ("s3", "s5"):
        m = ("closed", "mid", "open")[level(line, l0, f)]; im = vale_close(m, 3 <= g < l0 - t0 + 14 if n == "s5" else 6 <= g < 10); return bubble(n, im, "Ruby. Get me this client." if n == "s3" else "The one who pays him.", VF, VM, VC) if said else im
    L = level(line, l0, f)
    if n == "s4":
        im = RUBY[("base_X", "base_C", "base_A" if (f // 4) % 2 else "base_E")[L]] if L else RUBY["base_blink" if 3 <= g < 7 else "base_X"]; return bubble(n, im, "The bald one?", RF, RM, RC) if said else im
    on = l0 - 7 <= f < t0 + d - 12; im = (RUBY[("onair_X", "onair_E", "onair_A" if (f // 4) % 2 else "onair_O")[L]] if on else RUBY["base_X"]); return bubble(n, im, "Dinner it is.", RF, RM, RC) if said else im


# ------------------------------------------------------------------ sound
def mix():
    a = np.zeros(int(N / FPS * SR) + SR // 2, np.float32); r = np.random.default_rng(1); at = lambda f, x, g=1.0: a.__setitem__(slice(int(f / FPS * SR), int(f / FPS * SR) + len(x)), a[int(f / FPS * SR):int(f / FPS * SR) + len(x)] + g * x[: len(a) - int(f / FPS * SR)])
    tt = lambda d: np.arange(int(d * SR)) / SR; import scipy.signal as s; bp = lambda x, lo, hi: s.sosfilt(s.butter(2, (lo, hi), "band", fs=SR, output="sos"), x).astype(np.float32)
    a += bp(r.normal(0, 1, len(a)), 60, 500) * .004
    x = tt(.09); at(9, bp(r.normal(0, 1, len(x)), 1500, 6000) * np.exp(-x * 60), .5)                                       # the ceiling cracks
    x = tt(.25); at(LAND, np.sin(2 * np.pi * 95 * x * np.exp(-x * 3)) * np.exp(-x * 22) + .5 * bp(r.normal(0, 1, len(x)), 300, 3000) * np.exp(-x * 30), .55)
    x = tt(.4); at(LAND + 2, bp(r.normal(0, 1, len(x)) * (r.random(len(x)) > .985), 1500, 7000) * np.exp(-x * 8), .8)          # crumbs
    for f, g in ((F1, .5), (F2, .32)):
        x = tt(.10); at(f, bp(r.normal(0, 1, len(x)), 900, 5000) * np.sin(np.pi * x / .10) ** 2, g); y = tt(.02); at(f, bp(r.normal(0, 1, len(y)), 1800, 6000) * np.exp(-y * 250), g)
    at(F1 + 16, bp(r.normal(0, 1, SR // 8), 200, 1500) * np.exp(-tt(.125) * 40), .22)
    x = tt(.42); at(T["s3"][0] + 1, np.sin(2 * np.pi * 425 * x) * np.minimum(1, np.minimum(x, .42 - x) * 60), .09)                   # the line rings once
    x = tt(.03); at(T["s4"][0], bp(r.normal(0, 1, len(x)), 1000, 5000) * np.exp(-x * 160), .35)
    x = tt(.7); at(T["s6"][3] - 7, (np.sin(2 * np.pi * 2093 * x) + .5 * np.sin(2 * np.pi * 3136 * x)) * np.exp(-x * 7), .07)              # the smile goes on
    x = tt(.05); at(T["s6"][0] + T["s6"][1] - 12, np.sin(2 * np.pi * 170 * x) * np.exp(-x * 90) + bp(r.normal(0, 1, len(x)), 800, 4000) * np.exp(-x * 200), .35)
    for n in T:
        if T[n][2]:
            y = LINES[T[n][2]]; y = y / np.sqrt((y ** 2).mean()) * .11; y = bp(y, 260, 4200) * 1.0 if n == "s2" else y; at(T[n][3], y)
    return a[: int(N / FPS * SR)]


if __name__ == "__main__":
    OUT = os.path.join(H, "board"); wav, mp4 = os.path.join(OUT, "wom_00_v1.wav"), os.path.join(OUT, "wom_00_rough_v1.mp4"); sf.write(wav, mix(), SR); bad = []
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1080x1920", "-r", "30", "-i", "-", "-i", wav, "-af", "loudnorm=I=-13.6:TP=-2:LRA=9,aresample=48000", "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-c:v", "libx264", "-crf", "17", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", mp4], stdin=subprocess.PIPE)
    keep, pick = {}, [0, 14, 20, 40, 50, 55, 66, T["s2"][3] + 6, T["s3"][3] + 14, T["s4"][3] + 10, T["s5"][3] + 6, T["s5"][3] + 24, T["s6"][3] - 3, T["s6"][3] + 8, N - 3]; first = last = None
    for f in range(N):
        i = frame(f); p.stdin.write(i.tobytes()); first = i if f == 0 else first; last = i
        if f in pick:
            keep[f] = cv2.resize(i, (360, 640), interpolation=cv2.INTER_AREA)
    p.stdin.close(); p.wait(); d = np.abs(first.astype(int) - last).mean(); bad += ["seam %.2f" % d] if d > .5 else []
    for s, (_, box, tip) in BUB.items():
        print("bubble", s, [round(v) for v in box], "tip", [round(v) for v in tip]); bad += [s + " bubble off the safe area"] if box[0] < 18 or box[2] > 522 or box[3] > 720 else []
    print("length %.2f s" % (N / FPS), {k: (round(v[0] / FPS, 2), round(v[1] / FPS, 2)) for k, v in T.items()}, "| faults:", bad or 0); r = [keep[k] for k in pick]; r += [np.full_like(r[0], 255)] * (-len(r) % 8); cv2.imwrite("/tmp/g.png", np.vstack([np.hstack(r[:8]), np.hstack(r[8:16])])); sys.exit(bool(bad))
