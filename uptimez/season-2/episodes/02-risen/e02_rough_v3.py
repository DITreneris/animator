"""E02 Risen, rough v3 (lips, blinks, RESTORED out: Tomas 23 Dec) (script v5: Tomas's flow and lines, 23 Dec): the sketches of script v4 in time with the dry voices, simple moves (a slow push, the halo's slide,
Mom's states, the falling mug, the bag going down) and the first sound effects. For the rhythm only: no lips yet. Theme A plays in the studio only.
  python3 e02_rough_v1.py <out.mp4>      needs the two finished gag takes: E02_TAKES (R1_halo_v1.mp4, R2_line_v1.mp4 from e02_head_v1.py)
E02_PICTURE=<an earlier cut.mp4> keeps that picture and only changes the sound."""
import os, sys, json, subprocess
import numpy as np, soundfile as sf
HERE = os.path.dirname(os.path.abspath(__file__)); DST = sys.argv[1]; TK = os.environ.get("E02_TAKES", "/tmp/e2"); sys.argv = [sys.argv[0], "/tmp/e2/sk"]; sys.path.insert(0, HERE)
import e02_sketches_v2 as E
import e02_lips as LP
import e02_show_look as LK                     # E01's show dressing (Tomas 23 Dec: "trūksta E01 vaibo" -> "perdarom")
import cv2, cairo
from PIL import Image, ImageDraw, ImageFont
THEME = os.path.join(HERE, "../../music-bank/ruby/good-morning-ruby-theme-a.mp3")
W, H, FPS, SR = 720, 1280, 24, 48000
CUTS = [("1a", 0), ("1b", 4.5), ("3a", 6), ("3b", 8.1), ("tv", 10), ("2a", 13.9), ("2b", 15.2), ("4a", 18), ("4b", 21.4), ("5a", 24.3), ("6a", 26.1), ("6b", 28.1), ("m1", 29.9), ("b1", 31.5), ("m2", 33.1), ("b2", 34.5), ("m3", 36.1), ("6d", 38.7), ("7a", 40.1), ("gl", 44.35), ("8", 44.95), ("end", 45.85)]      # gl: the signal breaks after the backdrop, and the show is back as if nothing (Tomas 23 Dec)
AT = dict(CUTS); DUR = AT["end"]; BLAST = 2.88; LEAN = (2.18, 2.50)                # he leans in to answer; the squeal cuts her second question
SAY = [("1a_ruby", 0.1, "Don, was it a miracle?", None), ("2_ruby", 4.75, "How were you found?", None), ("3a_don", 6.1, "The robot restored me from backup—", None), ("3b_ruby", 9.05, "Risen.", None),
       ("4a_don", 10.25, "", None), ("4b_don", 12, "", None),                      # on the TV: their captions are in its picture
       ("2a_client", 14.2, "Keep him?", (590, 565, 392, 660)), ("2b1_father", 15.4, "Of course.", (336, 800, 336, 672)), ("2b2_father", 16.9, "He sells.", (336, 800, 336, 672)), ("4a_father", 18.2, "You'll be the Charlie. Echo. Oscar.", (352, 150, 14, 330)),
       ("4b_father", 21.85, "I run the business.", (240, 270, 160, 360)), ("4b_client", 23.45, "Fine.", (600, 160, 590, 265)), ("5a_mom", 24.65, "DONNIE!", (150, 700, 285, 815)),
       ("7_mom1", 30.15, "Did you see that?!", (262, 752, 240, 655)), ("7_robot1", 31.7, "A bag was delivered.", (360, 1010, 360, 850)), ("7_mom2", 33.25, "It's MONEY!", (350, 850, 330, 725)),
       ("7_robot2", 34.7, "Is there a receipt?", (360, 1010, 360, 850)), ("7_mom3", 37.1, "Just record.", (350, 850, 330, 725)), ("7a_ruby", 43.1, "We'll be right back.", None)]
FLIP = 9.68                                   # the wall screen: DECEASED -> RISEN, just after her word
ft = lambda z: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", z)
rs = lambda im: cv2.resize(im[..., :3], (W, H), interpolation=cv2.INTER_AREA)
ease = lambda x: (lambda u: u * u * (3 - 2 * u))(min(1, max(0, x)))


CAP = {}
CODE = lambda u: "You'll be the Charlie." if u < 1.50 else "You'll be the Charlie. Echo." if u < 2.06 else None      # the code word by word, in one still bubble


def text(im, line, box, shown=None):
    if box is None and shown in (0, 1):                      # her pauses: the whole strap stands still, the words not said yet are blank
        full = text(im, line, None); y0, y1, x0, x1, a, t = CAP[line]; x = x0 + int((x1 - x0) * (.277, .584)[shown]); full[y0 + 5:y1 - 5, x:x1 - 5] = full[y0 + 7, x1 - 9]; return full
    if box is None:                                          # live: the show's caption, drawn once per line
        if line not in CAP:
            a, b = (rs(LK.caption(np.full((E.H, E.W, 3), g, np.uint8), line)).astype(np.float32) for g in (0, 255)); ys, xs = np.nonzero((b - a).max(2) < 254); y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
            CAP[line] = (y0, y1, x0, x1, a[y0:y1, x0:x1], (b - a)[y0:y1, x0:x1] / 255)
        y0, y1, x0, x1, a, t = CAP[line]; im = im.copy(); im[y0:y1, x0:x1] = np.clip(im[y0:y1, x0:x1] * t + a, 0, 255).astype(np.uint8); return im
    P = Image.fromarray(im[..., ::-1]); d = ImageDraw.Draw(P)
    if True:
        x, y, tx, ty = box; f = ft(34); w = d.textlength(line, font=f) / 2 + 24; x = min(max(x, w + 14), W - w - 14); s = 1 if ty > y else -1
        bx = min(max(tx, x - w + 40), x + w - 40); d.polygon([(bx - 16, y + s * 30), (bx + 16, y + s * 30), (tx, ty)], fill="white", outline="black")
        d.rounded_rectangle((x - w, y - 34, x + w, y + 34), 22, fill="white", outline="black", width=4); d.polygon([(bx - 13, y + s * 28), (bx + 13, y + s * 28), (bx, y + s * 36)], fill="white"); d.text((x - w + 24, y), line if shown is None else shown, font=f, fill="black", anchor="lm")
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


def glitch(a, b, p, i):
    """the broadcast breaks: a = the fallen set, b = the show in order. Torn bands, split colours, snow; b wins as p goes 0..1. No full flash."""
    g = np.random.default_rng(900 + i // 2); H_, W_ = a.shape[:2]; o = (a if p < .45 else b).copy(); other = b if p < .45 else a; k = 1 - abs(p - .45) / .55
    y = 0
    while y < H_:
        h = int(g.integers(14, 150)); r = g.random()
        if r < .30 * k + .12: o[y:y + h] = other[y:y + h]
        if r < .75 * k + .10: o[y:y + h] = np.roll(o[y:y + h], int(g.normal(0, 95 * k + 4)), 1)
        y += h
    d = int(4 + 16 * k); o = np.dstack([np.roll(o[..., 0], d, 1), o[..., 1], np.roll(o[..., 2], -d, 1)])
    for _ in range(int(2 + 5 * k)):                                     # bands of snow
        y = int(g.integers(0, H_ - 60)); h = int(g.integers(6, 54)); n = cv2.resize(g.integers(30, 215, (max(1, h // 3), W_ // 5), np.uint8), (W_, h), interpolation=cv2.INTER_NEAREST); o[y:y + h] = (o[y:y + h] * .35 + n[..., None] * .65).astype(np.uint8)
    o[::4] = (o[::4] * .82).astype(np.uint8); return np.roll(o, int(46 * k * np.sin(i * 1.9)), 0)


def picture():
    from e02_lean_v1 import frame as lean
    import mom_s2 as MS
    import e02_bag_shot_v1 as BS
    import e02_window_v1 as WG
    H6 = (190, 366, 3.0); HD, PC, RC = E.CM.SETUPS["H-D"][1], E.CU.CAMS["H-PCU"], E.CU.CAMS["H-RCU"]; C, cuts, base = {}, {}, MS.cut
    LN = {n: LP.Line(n, t) for n, t, *_ in SAY if n in LP.SAID}; L = {n: sf.info(os.path.join(HERE, "voices", n + ".wav")).duration for n, *_ in SAY}
    # Mom: her own library mouths (faces M065-M080), by the same shapes
    calm_m = {"": 65, "M": 65, "C": 67, "E": 70, "A": 75, "O": 76, "U": 77, "F": 71}; loud = {"": 65, "M": 65, "C": 68, "E": 41, "A": 42, "O": 53, "U": 76, "F": 71}
    POSE = {"see": ("heart", 53, 49, calm_m), "money": ("hands_up", 53, 51, loud), "rec": ("crossed", 35, 16, calm_m), "shout": MS.STATES["donnie"][:3] + (loud,)}
    for n, (ps, br, ey, mm) in POSE.items():
        for c, m in mm.items(): MS.STATES[n + ":" + c] = (ps, br, ey, m)
    os.makedirs("/tmp/e2/momcut", exist_ok=True)

    def mcut(n):
        if n not in cuts:
            if ":" not in n: cuts[n] = base(n)
            else:
                f = "/tmp/e2/momcut/%s_%d_%d_%d.npy" % MS.STATES[n]
                if not os.path.exists(f): np.save(f, MS.build(*MS.STATES[n]))
                cuts[n] = np.load(f)
        return cuts[n]
    MS.cut = mcut

    def memo(key, fn):
        if key not in C: C[key] = fn()
        return C[key]
    LK.set_tv("deceased"); LK.set_tv("risen"); A, soft = E.office(), E.office(face="warm"); D = LK.dress(E.calm); room = E.hall(PC); rp = E.CU.rp; keep = rp.HEAD_ROT[0]
    K = {"2a": E.K_(A, "K1"), "2b": E.K_(A, "K4"), "4a0": E.K_(A, "K5"), "4a": E.K_(soft, "K5"), "4b": E.K_(soft, "K2"), "b1": E.hall(RC, rlook=(-1.0, -.1)), "6d0": E.hall(H6, "smug", feet=503), "6d": E.hall(H6, "smug", state="RECORDING", feet=503)}
    rp.HEAD_ROT[0] = -.14; K["b2"] = E.hall(RC, rlook=(-1.0, -.3)); rp.HEAD_ROT[0] = keep
    N2 = E.K_(A, "K2"); m = np.zeros((E.H, E.W), np.float32); cv2.ellipse(m, (828, 690), (112, 56), 0, 0, 360, 1, -1); m = cv2.GaussianBlur(m, (0, 0), 7)[..., None]; K["4b_open"] = (K["4b"][..., :3] * (1 - m) + N2[..., :3] * m).astype(np.uint8)      # to speak, his smile lets go: the plain mouth's own skin and stubble
    r1, r2 = take("R1_halo_v1.mp4"), take("R2_line_v1.mp4"); rm = E.ruby_mask(E.K[2]); empty = E.nohalo; up = lambda f: cv2.resize(f, (E.W, E.H), interpolation=cv2.INTER_CUBIC)
    BLINK = {"1a": ("don", .62), "1b": ("ruby", 5.72), "3a": ("don", 7.72), "3b": ("ruby", 8.62), "2b": ("father_k4", 16.5), "4a": ("client_k5", 20.7)}

    def face(im, who, lid, t, sid=None):
        """a source picture with the speaker's mouth (and the shot's blink) at time t; returns it and its cache key"""
        code, jaw = LN[lid].at(t) if lid else ("", 1.0); b = sid in BLINK and BLINK[sid][1] <= t < BLINK[sid][1] + 3 / FPS; im = LP.say(im, who, code, jaw) if code else im
        return (LP.blink(im, BLINK[sid][0]) if b else im), (code, jaw, b)
    key = lambda who, lid, t, sid=None: (LN[lid].at(t) if lid else ("", 1.0)) + (sid in BLINK and BLINK[sid][1] <= t < BLINK[sid][1] + 3 / FPS,)

    def tvshot(t):
        lid, line = ("4a_don", "UptimeZ found me.") if t < 11.95 else ("4b_don", "It can find your business."); line = line if t >= 10.2 else ""; code = LN[lid].at(t)[0]

        def mk(): LK.set_tv_don(line, LP.say(E.calm, "don", code)); return rs(E.CM.frame_units_crop(E.office(), 270, 322, 1.32)[0])
        return memo(("tv", line, code), mk)
    for i in range(int(round(DUR * FPS))):
        t = i / FPS; s = [n for n, a in CUTS if a <= t + 1e-6][-1]; u = t - AT[s]; nx = CUTS[[n for n, _ in CUTS].index(s) + 1][1]; p = u / (nx - AT[s])
        if s == "1a":
            v = (t - LEAN[0]) / (LEAN[1] - LEAN[0]); q = "1a_ruby" if t < BLAST - .04 else None
            if v <= 0: f = memo(("1a",) + key("ruby", q, t, s), lambda: rs(LK.dress(face(E.calm, "ruby", q, t, s)[0])))
            elif v < 1: f = rs(LK.dress(face(lean(1 - (1 - v) ** 2), "ruby", q, t)[0]))
            else: f = rs(LK.dress(face(up(r1[min(24 - int((BLAST - t) * FPS + .5), 61)]), "ruby_lean", q, t)[0]))
        elif s == "1b": f = push(memo(("1b",) + key("ruby", "2_ruby", t, s), lambda: rs(E.crop(LK.dress(face(E.calm_lens, "ruby", "2_ruby", t, s)[0]), 350, 867, 1.54))), p)
        elif s == "3a": f = push(memo(("3a",) + key("don", "3a_don", t, s), lambda: rs(E.crop(LK.dress(face(E.calm, "don", "3a_don", t, s)[0]), 800, 1073, 1.62))), p)
        elif s == "3b":                                       # the halo slides over from his chair and stops, a little late
            q = ease((u - .15) / .55); x = 620 + (228 - 620) * q; wob = 9 + 7 * np.exp(-max(0, u - .7) * 5) * np.sin(max(0, u - .7) * 22) * (u > .7); im = face(empty, "ruby", "3b_ruby", t, s)[0]
            f = rs(E.crop(LK.dress(E.halo(im, rm, dx=x - E.C0[0], dy=690 - E.C0[1], ang=wob, s=1.28), "risen" if t >= FLIP else "deceased"), 350, 867, 1.54))
        elif s == "tv": f = push(tvshot(t), p, .05)
        elif s == "2a": f = push(memo(("2a",) + key("", "2a_client", t), lambda: rs(face(K["2a"], "client_k1", "2a_client", t)[0])), p)
        elif s == "2b":
            q = "2b1_father" if t < 16.6 else "2b2_father"; f = push(memo(("2b",) + key("", q, t, s), lambda: rs(face(K["2b"], "father_k4", q, t, s)[0])), p)
        elif s == "4a":
            w = ease((u - 1.80) / .25); g = memo(("4a",) + key("", None, t, s), lambda: rs(face(K["4a"], "client_k5", None, t, s)[0])); f = push(cv2.addWeighted(memo("4a0", lambda: rs(K["4a0"])), 1 - w, g, w, 0), p)
        elif s == "4b":
            q, r = LN["4b_father"].at(t), LN["4b_client"].at(t); f = push(memo(("4b", q, r), lambda: rs(LP.say(LP.say(K["4b_open" if r[0] else "4b"], "father_k2", *q), "client_k2", *r))), p)
        elif s == "5a":
            q = LN["5a_mom"].at(t)[0]; g = memo(("5a", q), lambda: (LK.set_tv("risen"), E.hall(HD, "shout:" + q, feet=503))[1]); v = max(0, u - .30)
            y = min(372 - 60 * v + 420 * v * v, 497); f = rs(mug(g, HD, 104 - 16 * min(v, .7), y, -.8 - 3.2 * min(v, .62)))
        elif s == "6a": f = rs(WG.at(u))
        elif s == "6b": f = rs(BS.at(u))
        elif s == "m1": q = LN["7_mom1"].at(t)[0]; f = push(memo(("m1", q), lambda: rs(E.hall(H6, "see:" + q, feet=503, rlook=(-1.0, -.2)))), p)
        elif s in ("m2", "m3"): n, q = {"m2": ("money:", "7_mom2"), "m3": ("rec:", "7_mom3")}[s]; q = LN[q].at(t)[0]; f = push(memo((s, q), lambda: rs(MS.place(room, PC, n + q))), p, .06 if s == "m2" else .035)
        elif s in ("b1", "b2"): q = LN["7_robot1" if s == "b1" else "7_robot2"].at(t); f = push(memo((s,) + q, lambda: rs(LP.led(K[s], *q))), p)
        elif s == "6d": f = push(memo("6d" + str(u > .45), lambda: rs(K["6d" if u > .45 else "6d0"])), p)
        elif s == "7a": f = last7 = rs(LK.dress(face(up(r2[min(int(u * FPS), 100)]), "ruby", "7a_ruby", t)[0], "risen"))
        elif s == "gl": f = glitch(last7, rs(D), p, i)
        else: f = memo("8", lambda: rs(D))
        if s == "1a" and .08 <= t < BLAST: f = text(f, *(("What do you—", None) if t >= 2.33 else ("Don... was it... a miracle?", None, 0 if t < .90 else 1 if t < 1.68 else 2)))      # her pauses: the strap waits, the words come with her
        for n, a, line, box in SAY[1:]:
            if not line: continue
            if a - .05 <= t <= max(a + L[n] + .3, a + .8) and t < min([c for _, c in CUTS if c > a]): f = text(f, line, box, CODE(t - a) if n == "4a_father" else None)
        yield f


def music():
    """Ruby's theme A under the whole film, as in E01 (120 BPM, bars of 2.0 s). Groove (4-12 s of the file) in the studio, thin through the office TV,
    the softer half (12-20 s) under the office and the hall; it stops for the jokes: the squeal, "Risen.", "DONNIE!", the receipt, the backdrop's thud."""
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", THEME, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    a = np.frombuffer(raw, np.float32).astype(float); n1 = lambda x: x / np.sqrt(np.mean(x ** 2)); g, q = n1(a[4 * SR:12 * SR]), n1(a[12 * SR:20 * SR]); N = int(DUR * SR); t = np.arange(N) / SR; I = np.arange(N)
    lp8 = lambda x, off: x[(I + int(off * SR)) % len(x)]; d = lambda v: 10 ** (v / 20); on = lambda t0, t1, i, o: np.clip((t - t0) / i, 0, 1) * np.clip((t1 - t) / o, 0, 1); duck = np.ones(N)
    f = np.fft.rfftfreq(N, 1 / SR); thin = n1(np.fft.irfft(np.fft.rfft(lp8(g, 2)) * (1 / (1 + (450 / np.maximum(f, 1)) ** 6)) * (1 / (1 + (f / 2800) ** 6)), N))
    for n, t0, *_ in SAY:
        L = sf.info(os.path.join(HERE, "voices", n + ".wav")).duration; duck[int(max(0, t0 - .08) * SR):int((t0 + L + .08) * SR)] = d(-8)
    k = int(.06 * SR); duck = np.convolve(np.pad(duck, k, mode="edge"), np.ones(2 * k + 1) / (2 * k + 1), mode="valid")
    st = np.where(t < BLAST, np.clip((BLAST - t) / .04, 0, 1), 0) + on(AT["1b"], AT["3b"] + .80, .01, .05)
    out = lp8(g, 2) * st * d(-25) + thin * on(AT["tv"], AT["2a"], .02, .05) * d(-33)
    for t0, t1 in ((AT["2a"], AT["5a"] + .32), (AT["6a"] + .1, AT["b2"] + 1.25), (AT["6d"] + .3, AT["7a"] + 2.30)): out = out + lp8(q, 0) * on(t0, t1, .05, .03) * d(-26)
    return out * duck + d(-25) * g[(I - int(round((DUR - 2) * SR))) % len(g)] * on(AT["8"] + .3, DUR + 1, .03, .1)


def sound():
    N = int(DUR * SR); rng = np.random.default_rng(23); fx, vo = np.zeros(N), np.zeros(N); tt = lambda d: np.arange(int(d * SR)) / SR
    lp = lambda x, n: np.convolve(x, np.ones(n) / n, mode="same"); db = lambda x, v: x / (np.sqrt(np.mean(x ** 2)) + 1e-9) * 10 ** (v / 20)
    def add(b, x, t, g=1.0): i = int(t * SR); n = min(len(x), N - i); b[i:i + n] += x[:n] * g
    # 1a: the feedback squeal, from a hum at frame 0 to the howl, cut dead with the picture
    t = tt(2.0); fr = 620 + 1900 * np.clip((t - .05) / .45, 0, 1) ** 2 + 18 * np.sin(2 * np.pi * 6.5 * t); ph = 2 * np.pi * np.cumsum(fr) / SR
    q = (np.sin(ph) + .35 * np.sin(2.003 * ph) + .15 * np.sin(3.01 * ph)) * (.10 + .90 * np.clip((t - .30) / .18, 0, 1)) * np.where(t < 1.985, 1, 0); add(fx, np.tanh(q * 1.6), BLAST - .46, .085)
    w = rng.standard_normal(int(1.4 * SR)); w = lp(w, 6) - lp(w, 60); tw = tt(1.4); add(fx, db(w * np.minimum(1, tw / .03) * np.exp(-tw * 1.3), -24), BLAST - .02)
    def rattle(d, f, r): x = tt(d); return sum(np.where(x > j / r, np.sin(2 * np.pi * f * (1 + .03 * (j % 3)) * (x - j / r)) * np.exp(-(x - j / r) * 70), 0) for j in range(int(d * r))) * np.exp(-x * 2)
    add(fx, rattle(1.0, 2300, 17), BLAST + .09, .03)
    thud = lambda f=70, d=.5: (np.sin(2 * np.pi * np.cumsum(f * (1 + .8 * np.exp(-tt(d) * 40))) / SR) + .5 * lp(rng.standard_normal(int(d * SR)), 20) * 3) * np.exp(-tt(d) * 9)
    creak = lambda d, f0, f1: (lambda x: lp(np.sign(np.sin(2 * np.pi * np.cumsum(f0 + (f1 - f0) * x / d + 25 * np.sin(2 * np.pi * 7 * x)) / SR)) * (.5 + .5 * np.sin(2 * np.pi * 31 * x)), 9) * np.sin(np.pi * x / d))(tt(d))
    beep = lambda f, d: np.sin(2 * np.pi * f * tt(d)) * np.minimum(1, tt(d) / .005) * np.minimum(1, (d - tt(d)) / .02)
    add(fx, creak(.5, 420, 300), AT["3b"] + .15, .035); add(fx, rattle(.5, 1500, 14), AT["3b"] + .68, .03)                                   # the halo's slide
    x = tt(.60); nz = rng.standard_normal(len(x)); gate = (np.sin(2 * np.pi * 13 * x + 3 * np.sin(2 * np.pi * 5 * x)) > -.35).astype(float)                       # the signal breaks: snow in bursts, a mains buzz, a click back in
    add(fx, (nz - lp(nz, 900)) * gate * np.clip((.60 - x) / .06, 0, 1) * .5 + np.sign(np.sin(2 * np.pi * 100 * x)) * (1 - gate) * .35, AT["gl"], .085); add(fx, thud(140, .10), AT["8"], .10)
    x = tt(.35); add(fx, np.sin(2 * np.pi * (90 + 80 * np.exp(-x * 30)) * x) * np.exp(-x * 14) + .5 * rng.standard_normal(len(x)) * np.exp(-x * 60), FLIP, .24)   # E01's stamp: DECEASED -> RISEN
    sys.path.insert(0, os.path.join(HERE, "../../ruby-tv")); import ruby_tv_hero_sound_v1 as S1; add(fx, S1.chime(), AT["1b"], .05)                              # the show's sting, back on air
    m = AT["5a"] + .85; x = tt(.6); br = sum(np.sin(2 * np.pi * f * x) * np.exp(-x * e) for f, e in ((2100, 22), (3270, 28), (4480, 35), (5900, 45))) + rng.standard_normal(len(x)) * np.exp(-x * 45) * 1.5; add(fx, br, m, .045)  # the mug
    x = tt(.16); add(fx, np.sin(2 * np.pi * np.cumsum(np.linspace(520, 1150, len(x))) / SR) * np.sin(np.pi * x / .16), AT["6a"] + .80, .035)                                                                       # her eyes come up: a finger-on-glass squeak
    add(fx, thud(62, .45), AT["6b"] + .72, .26); add(fx, db(lp(rng.standard_normal(int(.35 * SR)), 5) * np.sin(np.pi * tt(.35) / .35), -34), AT["6b"] + .40)
    add(fx, beep(440, .22), AT["6d"] + .45, .05); add(fx, beep(1175, .07), AT["b1"] + .06, .03); add(fx, beep(1175, .07), AT["b2"] + .05, .03); add(fx, beep(784, .10), AT["b2"] + 1.32, .03)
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
