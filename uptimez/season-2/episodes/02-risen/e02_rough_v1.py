"""E02 Risen, rough v1: the sketches of script v4 in time with the dry voices, simple moves (a slow push, the halo's slide,
Mom's states, the falling mug, the bag going down) and the first sound effects. For the rhythm only: no lips yet. Theme A plays in the studio only.
  python3 e02_rough_v1.py <out.mp4>      needs the two finished gag takes: E02_TAKES (R1_halo_v1.mp4, R2_halo_v1.mp4)
E02_PICTURE=<an earlier cut.mp4> keeps that picture and only changes the sound."""
import os, sys, json, subprocess
import numpy as np, soundfile as sf
HERE = os.path.dirname(os.path.abspath(__file__)); DST = sys.argv[1]; TK = os.environ.get("E02_TAKES", "/tmp/e2"); sys.argv = [sys.argv[0], "/tmp/e2/sk"]; sys.path.insert(0, HERE)
import e02_sketches_v2 as E
import e02_show_look as LK                     # E01's show dressing (Tomas 23 Dec: "trūksta E01 vaibo" -> "perdarom")
import cv2, cairo
from PIL import Image, ImageDraw, ImageFont
THEME = os.path.join(HERE, "../../music-bank/ruby/good-morning-ruby-theme-a.mp3")
W, H, FPS, SR = 720, 1280, 24, 48000
CUTS = [("1a", 0.0), ("1b", 2.0), ("2a", 3.9), ("2b", 5.3), ("3a", 7.0), ("3b", 9.2), ("4a", 11.2), ("4b", 14.5), ("5a", 17.5), ("5b", 19.3), ("6a", 20.3), ("6b", 21.4), ("6c", 23.2), ("6d", 24.5), ("7a", 25.9), ("8", 30.3), ("end", 31.7)]
AT = dict(CUTS); DUR = AT["end"]
SAY = [("1b_ruby", 2.3, "Don, was it a miracle?", None), ("2a_client", 4.25, "Keep him?", (590, 565, 392, 660)), ("2b_father", 5.6, "He sells.", (336, 800, 336, 672)),
       ("3a_don", 7.15, "The robot restored me from backup—", None), ("3b_ruby", 10.15, "Risen.", None), ("4a_father", 11.4, "You'll be the CEO.", (300, 190, 14, 330)),
       ("4a_client", 13.65, "Fine.", (560, 900, 400, 640)), ("4b_father", 14.7, "I run the business.", (240, 270, 160, 360)), ("4b_client", 16.8, "Fine.", (600, 160, 590, 265)), ("5a_mom", 17.85, "DONNIE!", (150, 700, 285, 815)), ("7a_ruby", 28.95, "We'll be right back.", None)]
FLIP = 10.78                                   # the wall screen: DECEASED -> RISEN, just after her word
ft = lambda z: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", z)
rs = lambda im: cv2.resize(im[..., :3], (W, H), interpolation=cv2.INTER_AREA)
ease = lambda x: (lambda u: u * u * (3 - 2 * u))(min(1, max(0, x)))


def text(im, line, box):
    if box is None: return rs(LK.caption(cv2.resize(im, (E.W, E.H), interpolation=cv2.INTER_CUBIC), line))   # live: the show's caption
    P = Image.fromarray(im[..., ::-1]); d = ImageDraw.Draw(P)
    if True:
        x, y, tx, ty = box; f = ft(34); w = d.textlength(line, font=f) / 2 + 24; x = min(max(x, w + 14), W - w - 14); s = 1 if ty > y else -1
        bx = min(max(tx, x - w + 40), x + w - 40); d.polygon([(bx - 16, y + s * 30), (bx + 16, y + s * 30), (tx, ty)], fill="white", outline="black")
        d.rounded_rectangle((x - w, y - 34, x + w, y + 34), 22, fill="white", outline="black", width=4); d.polygon([(bx - 13, y + s * 28), (bx + 13, y + s * 28), (bx, y + s * 36)], fill="white"); d.text((x, y), line, font=f, fill="black", anchor="mm")
    return np.array(P)[..., ::-1].copy()


def push(im, u, z=0.035):
    k = 1 + z * u; return cv2.warpAffine(im, np.float32([[k, 0, W / 2 * (1 - k)], [0, k, H * .42 * (1 - k)]]), (W, H), flags=cv2.INTER_LINEAR)


def take(n):
    c = cv2.VideoCapture(os.path.join(TK, n)); o = []
    while True:
        ok, f = c.read()
        if not ok: return o
        o.append(f)


def mug(im, cam, x, y, a):
    from kit import Ctx
    b = np.dstack([im[..., :3], np.full((E.H, E.W), 255, np.uint8)]).copy(); f = cairo.ImageSurface.create_for_data(b, cairo.FORMAT_RGB24, E.W, E.H); c = cairo.Context(f)
    c.scale(2, 2); E.SP.R.view(c, *cam); c.translate(x, y); c.rotate(a); E.mfs.mug(Ctx(c, 0), 0, 0, 0.42); f.flush(); return b[..., :3].copy()


def picture():
    LK.set_tv("deceased"); A = E.office(); LK.set_tv("risen"); warm0, soft = E.office(), E.office(face="warm"); D = LK.dress(E.calm); HD, H6 = E.CM.SETUPS["H-D"][1], (190, 366, 3.0); PC = E.CU.CAMS["H-PCU"]
    k = {"1b": D, "2a": E.K_(A, "K1"), "2b": E.K_(A, "K4"), "3a": E.crop(D, 800, 1073, 1.62), "4a0": E.K_(warm0, "K5"), "4a": E.K_(soft, "K5"), "4b": E.K_(soft, "K2"),
         "5b0": E.hall(E.CU.CAMS["H-RCU"]), "5b": E.hall(E.CU.CAMS["H-RCU"], state="RESTORED"), "6a": E.hall(PC, "notice"), "6c": E.hall(PC, "judge"),
         "6d0": E.hall(H6, "smug", feet=503), "6d": E.hall(H6, "smug", state="RECORDING", feet=503), "8": D}
    k = {n: rs(v) for n, v in k.items()}; m0, m1 = E.hall(HD, "donnie_shut", feet=503), E.hall(HD, "donnie", feet=503); room = E.hall(PC)
    r1, r2 = take("R1_halo_v1.mp4"), take("R2_halo_v1.mp4"); rm = E.ruby_mask(E.K[2]); empty = E.nohalo
    import e02_bag_shot_v1 as BS
    L = {n: len(sf.read(os.path.join(HERE, "voices", n + ".wav"))[0]) / SR for n, *_ in SAY}
    for i in range(int(round(DUR * FPS))):
        t = i / FPS; s = [n for n, a in CUTS if a <= t + 1e-6][-1]; u = t - AT[s]; nx = CUTS[[n for n, _ in CUTS].index(s) + 1][1]; p = u / (nx - AT[s])
        if s == "1a": f = rs(LK.dress(r1[min(12 + int(u * FPS), 60)]))
        elif s == "7a": f = rs(LK.dress(r2[min(int(u * FPS), 100)], "risen"))
        elif s == "3b":                                       # the halo slides over from his chair and stops, a little late
            q = ease((u - .15) / .55); x = 620 + (228 - 620) * q; wob = 9 + 7 * np.exp(-max(0, u - .7) * 5) * np.sin(max(0, u - .7) * 22) * (u > .7)
            f = rs(E.crop(LK.dress(E.halo(empty, rm, dx=x - E.C0[0], dy=690 - E.C0[1], ang=wob, s=1.28), "risen" if t >= FLIP else "deceased"), 350, 867, 1.54))
        elif s == "4a": f = push(cv2.addWeighted(k["4a0"], 1 - ease((u - .5) / .25), k["4a"], ease((u - .5) / .25), 0), p)
        elif s == "5a":
            v = max(0, u - .30); g = m1 if .33 < u < 1.05 else m0
            y = min(372 - 60 * v + 420 * v * v, 497); f = rs(mug(g, HD, 104 - 16 * min(v, .7), y, -.8 - 3.2 * min(v, .62)))
        elif s == "5b": f = push(k["5b" if u > .25 else "5b0"], p)
        elif s == "6b": f = rs(BS.at(u))
        elif s == "6c":
            nod = np.sin(np.pi * min(1, max(0, (u - .55) / .4))); f = push(rs(E.MS.place(room, PC, "nod" if .5 < u < 1.0 else "judge", dy=2.2 * nod)), p)
        elif s == "6d": f = push(k["6d" if u > .45 else "6d0"], p)
        else: f = push(k[s], p if s not in ("8", "1b") else 0)
        for n, a, line, box in SAY:
            if a - .05 <= t <= max(a + L[n] + .3, a + .8) and t < min([c for _, c in CUTS if c > a]): f = text(f, line, box)
        yield f


def music():
    """Ruby's theme A (120 BPM, bars of 2.0 s; the groove is 4.0-12.0 s of the file). One clock, so bars land on 0, 2, 4 ... s:
    the squeal kills it, it comes back under Ruby, goes thin through the office TV, stops with the halo before "Risen.",
    stays out until the last shot, and there leads over the loop's seam into the bar that frame 0 starts on."""
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", THEME, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    a = np.frombuffer(raw, np.float32).astype(float); g = a[4 * SR:12 * SR]; g = g / np.sqrt(np.mean(g ** 2)); N = int(DUR * SR); t = np.arange(N) / SR
    b = g[(np.arange(N) + 2 * SR) % len(g)]; lead = g[(np.arange(N) - int(round((DUR - 2) * SR))) % len(g)]       # lead: the bar before frame 0's bar
    X = np.fft.rfft(b); f = np.fft.rfftfreq(N, 1 / SR); tv = np.fft.irfft(X * (1 / (1 + (450 / np.maximum(f, 1)) ** 6)) * (1 / (1 + (f / 2800) ** 6)), N)
    d = lambda v: 10 ** (v / 20); on = lambda t0, t1, i, o: np.clip((t - t0) / i, 0, 1) * np.clip((t1 - t) / o, 0, 1); duck = np.ones(N)
    for n, t0, *_ in SAY:
        L = sf.info(os.path.join(HERE, "voices", n + ".wav")).duration; duck[int((t0 - .08) * SR):int((t0 + L + .08) * SR)] = d(-8)
    k = int(.06 * SR); duck = np.convolve(np.pad(duck, k, mode="edge"), np.ones(2 * k + 1) / (2 * k + 1), mode="valid")
    st = np.where(t < .5, on(-1, .50, .1, .05), 0) + on(AT["1b"], AT["2a"], .004, .01) + on(AT["3a"], AT["3b"] + .80, .01, .05)
    out = d(-25) * duck * (b * st + tv / np.sqrt(np.mean(tv ** 2)) * d(-11) * on(AT["2a"], AT["3a"], .01, .01))
    out = out + d(-25) * lead * on(AT["8"] + .40, DUR + 1, .03, .1)
    if os.environ.get("E02_MUSIC") == "studio": return out
    # as in E01, the theme runs under the whole film: its softer half (12-22 s of the file) under the office and the hall, on the same bars;
    # it drops out for three jokes only: "Risen.", "DONNIE!", and dead on the backdrop's thud
    q = a[12 * SR:22 * SR]; lev = np.sqrt(np.mean(q ** 2))
    for t0, t1, c in ((AT["4a"], AT["5a"] + .32, 2.0), (20.0, AT["7a"] + 2.30, -8.0)):
        i = np.arange(int(t0 * SR), int(t1 * SR)); out[i] += a[i + int(c * SR)] / lev * d(-26) * duck[i] * on(t0, t1, .05, .02)[i]
    return out


def sound():
    N = int(DUR * SR); rng = np.random.default_rng(23); fx, vo = np.zeros(N), np.zeros(N); tt = lambda d: np.arange(int(d * SR)) / SR
    lp = lambda x, n: np.convolve(x, np.ones(n) / n, mode="same"); db = lambda x, v: x / (np.sqrt(np.mean(x ** 2)) + 1e-9) * 10 ** (v / 20)
    def add(b, x, t, g=1.0): i = int(t * SR); n = min(len(x), N - i); b[i:i + n] += x[:n] * g
    # 1a: the feedback squeal, from a hum at frame 0 to the howl at 0.46 s, cut dead with the picture at 2.0
    t = tt(2.0); fr = 620 + 1900 * np.clip((t - .05) / .45, 0, 1) ** 2 + 18 * np.sin(2 * np.pi * 6.5 * t); ph = 2 * np.pi * np.cumsum(fr) / SR
    q = (np.sin(ph) + .35 * np.sin(2.003 * ph) + .15 * np.sin(3.01 * ph)) * (.10 + .90 * np.clip((t - .30) / .18, 0, 1)) * np.where(t < 1.985, 1, 0); add(fx, np.tanh(q * 1.6), 0, .085)
    w = rng.standard_normal(int(1.4 * SR)); w = lp(w, 6) - lp(w, 60); tw = tt(1.4); add(fx, db(w * np.minimum(1, tw / .03) * np.exp(-tw * 1.3), -24), .44)
    def rattle(d, f, r): x = tt(d); return sum(np.where(x > j / r, np.sin(2 * np.pi * f * (1 + .03 * (j % 3)) * (x - j / r)) * np.exp(-(x - j / r) * 70), 0) for j in range(int(d * r))) * np.exp(-x * 2)
    add(fx, rattle(1.0, 2300, 17), .55, .03)
    thud = lambda f=70, d=.5: (np.sin(2 * np.pi * np.cumsum(f * (1 + .8 * np.exp(-tt(d) * 40))) / SR) + .5 * lp(rng.standard_normal(int(d * SR)), 20) * 3) * np.exp(-tt(d) * 9)
    creak = lambda d, f0, f1: (lambda x: lp(np.sign(np.sin(2 * np.pi * np.cumsum(f0 + (f1 - f0) * x / d + 25 * np.sin(2 * np.pi * 7 * x)) / SR)) * (.5 + .5 * np.sin(2 * np.pi * 31 * x)), 9) * np.sin(np.pi * x / d))(tt(d))
    beep = lambda f, d: np.sin(2 * np.pi * f * tt(d)) * np.minimum(1, tt(d) / .005) * np.minimum(1, (d - tt(d)) / .02)
    add(fx, creak(.5, 420, 300), AT["3b"] + .15, .035); add(fx, rattle(.5, 1500, 14), AT["3b"] + .68, .03)                                   # the halo's slide
    x = tt(.35); add(fx, np.sin(2 * np.pi * (90 + 80 * np.exp(-x * 30)) * x) * np.exp(-x * 14) + .5 * rng.standard_normal(len(x)) * np.exp(-x * 60), FLIP, .24)   # E01's stamp: DECEASED -> RISEN
    sys.path.insert(0, os.path.join(HERE, "../../ruby-tv")); import ruby_tv_hero_sound_v1 as S1; add(fx, S1.chime(), AT["1b"], .05)                              # the show's sting, back on air
    m = AT["5a"] + .85; x = tt(.6); br = sum(np.sin(2 * np.pi * f * x) * np.exp(-x * e) for f, e in ((2100, 22), (3270, 28), (4480, 35), (5900, 45))) + rng.standard_normal(len(x)) * np.exp(-x * 45) * 1.5; add(fx, br, m, .045)  # the mug
    add(fx, beep(880, .09), AT["5b"] + .25, .05); add(fx, beep(1320, .16), AT["5b"] + .36, .05)
    add(fx, thud(62, .45), AT["6b"] + .72, .26); add(fx, db(lp(rng.standard_normal(int(.35 * SR)), 5) * np.sin(np.pi * tt(.35) / .35), -34), AT["6b"] + .40)
    add(fx, beep(440, .22), AT["6d"] + .45, .05)
    a = AT["7a"]; add(fx, creak(.55, 170, 130), a + .45, .06); add(fx, creak(.9, 150, 75), a + 1.45, .10); x = tt(.6); wh = lp(rng.standard_normal(len(x)), 14) * np.sin(np.pi * x / .6) ** 2; add(fx, db(wh, -24), a + 1.75)
    add(fx, thud(46, 1.2), a + 2.30, .55); x = tt(.9); add(fx, db(lp(rng.standard_normal(len(x)), 40) * np.exp(-x * 4), -24), a + 2.32); add(fx, rattle(1.1, 900, 11), a + 2.55, .05)
    duck = np.ones(N)
    for n, t0, *_ in SAY:
        v, _r = sf.read(os.path.join(HERE, "voices", n + ".wav")); add(vo, db(v, -20 if n != "5a_mom" else -18), t0); duck[int((t0 - .05) * SR):int((t0 + len(v) / SR + .1) * SR)] = .5
    return vo + music() + fx * lp(duck, 1200) + db(lp(rng.standard_normal(N), 30), -58)


if __name__ == "__main__":
    sf.write("/tmp/e2/mix.wav", sound().astype(np.float32), SR)
    m = subprocess.run("ffmpeg -hide_banner -i /tmp/e2/mix.wav -af loudnorm=I=-15.5:TP=-1.7:LRA=11:print_format=json -f null -".split(), capture_output=True, text=True).stderr; j = json.loads(m[m.rindex("{"):])
    af = "loudnorm=I=-15.5:TP=-1.7:LRA=11:measured_I=%s:measured_TP=%s:measured_LRA=%s:measured_thresh=%s:offset=%s,aresample=48000" % (j["input_i"], j["input_tp"], j["input_lra"], j["input_thresh"], j["target_offset"])
    if os.environ.get("E02_PICTURE"):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", os.environ["E02_PICTURE"], "-i", "/tmp/e2/mix.wav", "-map", "0:v", "-map", "1:a", "-af", af, "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", DST], check=True); sys.exit()
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "720x1280", "-r", "24", "-i", "-", "-i", "/tmp/e2/mix.wav", "-af", af, "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p",
                          "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", DST], stdin=subprocess.PIPE)
    n = 0
    for f in picture(): p.stdin.write(f.tobytes()); n += 1
    p.stdin.close(); p.wait(); print(n, "frames", n / FPS, "s")
