"""E05 Mentioned: the moving draft (720x1280, 24 fps, 12 drawings a second, 28 s = 14 bars at 120). Board v2, voices/, Ruby's theme A.
The ending is intercut (Dr. Otto with his TV and his sticker, then Don's stamp, then the THUMP on his ceiling), so cause and effect meet in one cut.
  python3 e05_rough_v1.py <out.mp4>        E05_FRAMES=<dir>: drawings only, a list in E05_ONLY"""
import os, sys, math, json, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); DST = sys.argv[1] if len(sys.argv) > 1 else "/tmp/e2/E05.mp4"; sys.argv = ["x"]; sys.path.insert(0, HERE)
import e05_stills_v1 as S, cv2, numpy as np, soundfile as sf
GA, SP, F, TV, H, W = S.GA, S.SP, S.F, S.TV, S.H, S.W; FPS, TF, SR = 24, 12, 48000; THEME = os.path.join(HERE, "../../music-bank/ruby/good-morning-ruby-theme-a.mp3")
CUTS = [("1", 0), ("1b", 1.2), ("2", 2.7), ("3", 3.9), ("4", 5.7), ("5", 7.4), ("6", 8.4), ("6b", 9.5), ("7a", 10.7), ("7", 11.6), ("8a", 12.6), ("8", 13.8), ("8b", 14.7), ("9", 16.5), ("10a", 17.3), ("10b", 18.4), ("10c", 20.2), ("10d", 21.8), ("12a", 23.8), ("12b", 24.9), ("11", 25.9), ("12c", 26.5)]; BANG, LAND = .42, .67
DUR = 28.0; AT = dict(CUTS); SAY = {"4_don": AT["4"] + .30, "8_robot": AT["8b"] + .35, "10a_don": AT["10a"] + .18, "10c_don": AT["10c"] + .35, "10d_robot": AT["10d"] + .40}
V = {n: sf.read(os.path.join(HERE, "voices", n + ".wav")) for n in SAY}; NOTV = (TV[0], TV[1] - 200, TV[2]); BARE = {}
ease = lambda x: (lambda q: q * q * (3 - 2 * q))(min(1, max(0, x))); snap = lambda x: 1 - (1 - min(1, max(0, x))) ** 3


def mouth(n, t, tri):
    """a closed / small / open face by the loudness of the take, 2 frames ahead of the sound"""
    v, r = V[n]; u = t - SAY[n] + .083
    if not 0 <= u < len(v) / r: return tri[0]
    e = lambda a: np.sqrt(np.mean(v[max(0, int(a * r)):int((a + .07) * r) + 1] ** 2)); pk = np.sqrt(np.mean(v ** 2)); q = e(u) / pk; return tri[2] if q > 1.0 else tri[1] if q > .28 else tri[0]


def said(im, n, t, line, tip, row="below", dx=0): return S.bubble(im, line, tip, row, dx) if SAY[n] - .06 <= t < SAY[n] + len(V[n][0]) / V[n][1] + .35 else im
def shake(im, u, a=16, d=9):
    if u < 0 or u > .5: return im
    dy = a * math.exp(-u * d) * math.cos(u * 50); return cv2.warpAffine(im, np.float32([[1, 0, dy * .3], [0, 1, dy]]), (W, H), borderMode=cv2.BORDER_REPLICATE)
def bare(C, tv):
    if (C, tv) not in BARE: BARE[C, tv] = SP.render(C, tv, [])
    return BARE[C, tv].copy()
OT = {}
SMASH = (0, 12, 22, 27, 31, 33, 35, 37, 39, 41, 43, 45, 47, 49, 53); HIT = 4 / 12        # Runway take 4362c2a9: its frames (24 a second); the fall is sped up, the break is every drawing of the take
def otto(face=None, sticker=False, dust=False, **k):
    q = (face, sticker, k.get("cell", 0), k.get("sheet"), dust)
    if q not in OT: OT[q] = S.otto(face, sticker=sticker, **k); OT[q] = S.dusty(*OT[q]) if dust else OT[q]
    return OT[q]
def over(im, C, tv, layer):
    b = bare(C, tv); f = SP.render(C, tv, layer); m = (np.abs(f.astype(int) - b).max(2) > 6).astype(np.uint8); m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)); im[m > 0] = f[m > 0]; return im


def pam(k_pose, x, turn=(0, 0), look=(0, 0)):
    s, f = .62, SP.bs.BACK; return (lambda k: (GA.armless_only(k, "pam", x, f, s, "stare", look), GA.lay(k, "pam", "none/rest", x, f, s) if k_pose.endswith("none") else 0)), (lambda k: GA.lay(k, "pam", k_pose, x, f, s, turn=turn))


def draw(n, u, t):
    if n == "1":
        i = min(len(SMASH) - 1, int(u * TF + .01)); im = cv2.resize(cv2.imread(os.path.join(HERE, "src_img/mugs_smash_runway/f%03d.jpg" % SMASH[i])), (W, H), interpolation=cv2.INTER_CUBIC)
        return shake(im, u + .07) if u < HIT - .01 else shake(im, u - HIT, 10)
    if n == "1b":                                                            # the same THUMP on the ground floor: Ruby's blast on his TV and his own ceiling, in one instant
        i = int(u * TF + .01); im = S.news((14, 11, 8, 6, 4, 3, 1, 0)[min(7, i)]).copy(); out = snap((u - 1.22) / .24) if u > 1.22 else 0
        if out: img, al = otto(23, dust=True, sheet="otto_09-16_A.jpg", cell=7)
        else: img, al = otto(17 if u < BANG - .01 else 19 if u < LAND - .01 else 30 if u < LAND + .16 else 22, dust=u >= LAND - .01)
        hop = 22 * math.sin(min(1, max(0, (u - BANG) / .2)) * math.pi) - 14 * math.sin(min(1, max(0, (u - LAND) / .2)) * math.pi) + 24 * abs(math.sin(u * 15)) * (out > 0); (F.paste(im, img, al, 300 + 1150 * out, H + 34 - img.shape[0] * 1.5 - hop, 1.5) if out < .85 else None); s_, c = F.surf(); p = (u - BANG) / (LAND - BANG)
        if 0 <= p < .97: S.chunk(c, 330 - 26 * p, 120 + 780 * p * (.35 + .65 * p), 50, 5, 6)
        for j in range(15):
            g = np.random.default_rng(j + 40); w_ = u - BANG - .02 * j; x = 300 + g.integers(-230, 560); fl = 1480 + g.integers(0, 330)
            if w_ > 0: S.chunk(c, x, min(fl, 40 + 700 * w_ + 2300 * w_ * w_), int(g.integers(9, 22)), j, 4.5)
        s_.flush(); return shake(F.over(im, s_), u - BANG, 24, 7)
    if n == "2":
        C = (186, 322, 3.3); im = SP.render(C, NOTV, [S.don(99 if u < .62 else 118, x=226, mark=False)]); img, al = otto(23, dust=True, sheet="otto_09-16_A.jpg", cell=7); x = 372 - 620 * (1 - snap(u / .4)); F.paste(im, img, al, x, H + 6 - img.shape[0] * 1.5 + abs(math.sin(u * 15)) * 22 * (u > .3), 1.5); return im
    if n == "3":
        q = 1 - snap(u / .35); im = S.phone(up=int(1100 * q), zero=u > .85, face=2 if u < 1.25 else 27); return im
    if n == "4":
        C = (208, 296, 3.0); tv = (TV[0], TV[1] - 60, TV[2]); im = bare(C, tv); img, al = otto(1 if u < 1.35 else 32, dust=True); F.paste(im, img, al, 842, H + 6 - img.shape[0] * 1.6 + 26 * math.sin(min(1, max(0, (u - 1.3) / .35)) * math.pi), 1.6)
        im = over(im, C, tv, [S.don(mouth("4_don", t, (81, 82, 83)), x=150, mark=False, pose="rest/~palm", turn=(0, .75 * (1 - snap(u / .35))))]); return said(im, "4_don", t, "Want to be found?", S.to540((150 + .35 * 24.15, 318.8 - .86 * 24.15), C), "over", 40)
    if n == "5":
        C = (196, 311, 4.0); hit = u > .33; im = bare(C, NOTV); img, al = otto(8 if u < .5 else 27, sticker=hit, dust=True); F.paste(im, img, al, 796 + (12 if .33 < u < .45 else 0), H + 6 - img.shape[0] * 1.75, 1.75); return over(im, C, NOTV, [S.don(75, x=152 - 14 * (1 - snap(u / .33)), mark=False, pose="rest/press", turn=(0, .35 * (1 - snap(u / .33)) + .25 * ease((u - .6) / .3)))])
    if n == "6":
        C = (696, 318, 2.4); x, f, s = 612, 418, .68; b, a = pam("mug/none", 790); q = -.55 * ease(u / .55) if u < .7 else -.55 * (1 - snap((u - .7) / .2)); down = u > .9
        def arm(k):
            c = k.c; sx, sy = x + 46 * s, f - 147 * s; c.save(); c.translate(sx, sy); c.rotate(q); c.translate(-sx, -sy); S.wood_stamp(c, 696, S.DESK - 9, .55); GA.lay(k, "robot", "none/~point", x, f, s); c.restore(); GA.lay(k, "robot", "rest/none", x, f, s)
        def top(k):
            c = k.c; S.laptop(c, 731, S.DESK - 1, .80, "MENTIONS", "0"); c.save(); c.translate(680, S.DESK - 13); c.transform(S.cairo.Matrix(1, 0, -.30, .60, 0, 0)); S.contract(c, 0, 0, 34, 42); c.restore()
        return shake(SP.render(C, NOTV, [S.shards, top, lambda k: GA.armless_only(k, "robot", x, f, s, None, (.8, .8), head_rot=.10, head_dx=6), arm, a], behind=[b]), u - .88)
    if n == "6b": return shake(S.blank_cu(lift=ease((u - .33) / .35), lines=u > .42), u, 14)
    if n in ("7a", "11"):
        h = .42 if n == "7a" else .36; q = 1 - snap((u - h + .16) / .16) if u > h - .16 else 1; d = (-22 - 44 * q, -327 + 20 * q); sq = 1 - .07 * math.exp(-max(0, u - h) * 11) if u >= h else 1; on = u >= h
        im = SP.render((150, 350, 4.9), NOTV, [S.stamp_hit((31 if on else 116) if n == "7a" else 104, n == "11", burst=on and u < h + .3, tip=d, sq=sq)]); return shake(im, u - h, 12)
    if n in ("7", "8"):
        C = (158, 352, 5.4) if n == "7" else (158, 362, 4.6); a = .035 * math.sin(u * 9) * (n == "7"); z = 1 + (.02 * abs(math.sin(u * 7)) if n == "8" else 0)
        def L(k): c = k.c; c.save(); c.translate(158, 500); c.rotate(a); c.scale(z, z); c.translate(-158, -500); S.don(57 if n == "7" else 47, pose="rest" if n == "7" else "heart/rest", turn=(0, 0))(k); c.restore()
        return SP.render(C, TV if n == "8" else TV, [L])
    if n == "8a":
        C = (716, 300, 3.3); one = u > .55; q = -.12 + .46 * snap((u - .3) / .25) - .10 * ease((u - .75) / .3); b, a = pam("mug/press", 690, turn=(0, q), look=(.7, .6) if .15 < u < 1.0 else (0, 0))
        return SP.render(C, NOTV, [S.shards, lambda k: S.laptop(k.c, 768, S.DESK + 2, .92, "MENTIONS", "1" if one else "0", (.10, .62, .38) if one else (.86, .12, .14)), a], behind=[b])
    if n == "8b":
        C = (163, 243, 2.18); keep = S.shown(S.DP.ruby_still("E05"))
        try: im = SP.render(C, TV, [S.robot(None, (-1, -.5), pose="point" if u > .25 else "rest"), S.don(98, x=88, pose="heart/rest")])
        finally: SP.ruby_16x9 = keep
        return said(im, "8_robot", t, "Mentioned: Don.", S.to540((236, 308.2), C), "antenna", 30)
    if n == "9":
        q = ease((u - .15) / .3); x, f, s = S.CU.ROBOT; return SP.render((256, 366, 5.0), NOTV, [lambda k: GA.armless_only(k, "robot", x, f, s, None, (.8 * q, .95 * q), head_rot=.18 * q, head_dx=8 * q), lambda k: S.contract(k.c, x + 37, f - 60, 29, 37), lambda k: GA.lay(k, "robot", "rest/sheet", x, f, s)])
    if n in ("10a", "10c"):
        C = (199, 352, 3.55); v = n + "_don"; ro = S.robot(None, (-1, 0)) if n == "10a" else S.robot(1.5, (-1, 0), (372, 900), 1.0); lean = 7 * ease(u / .4) if n == "10c" else 0; f = mouth(v, t, (114, 99, 96)); im = SP.render(C, TV, [ro, S.don(f, x=160 + lean)])
        return said(im, v, t, "Any more?" if n == "10a" else "Great lighting.", S.to540((160 + lean, 318.8 + .90 * 24.15), C))
    if n == "10b":
        im = cv2.resize(S.CC.cctv(min(u, 1.68), S.BS), (W, H), interpolation=cv2.INTER_LINEAR)
        if u < .17 or .98 < u < 1.08:                                        # the signal catches: rows slip, a pale bar
            g = np.random.default_rng(int(t * TF)); y = 0
            while y < H: h = int(g.integers(24, 170)); im[y:y + h] = np.roll(im[y:y + h], int(g.integers(-110, 110)), axis=1); y += h
        return im
    if n == "10d":
        C3 = (236, 356, 4.2); im = SP.render(C3, TV, [S.robot(1.6, at=S.AT, zoom=S.ZM, pose="shrug" if u > .35 else "rest")]); z = 1 + .10 * ease(u / 1.8); im = cv2.warpAffine(im, np.float32([[z, 0, (1 - z) * 540], [0, z, (1 - z) * 760]]), (W, H), flags=cv2.INTER_AREA); q = S.to540(S.HEAD["antenna"], C3); return said(im, "10d_robot", t, "Recipient: unknown.", ((q[0] - 270) * z + 270, (q[1] - 380) * z + 380), "antenna")
    if n[:2] == "12":
        if "OTTO" not in BARE: BARE["OTTO"] = S.rooms()
        im = BARE["OTTO"][1 if n == "12c" else 0].copy()
        if n == "12c":                                                      # plaster comes down from the crack
            for i in range(14):
                r_ = np.random.default_rng(i); x = 470 + r_.integers(-70, 90); y = 210 + 1500 * max(0, u - .03 * i) ** 2 * (.7 + .5 * r_.random()); w_ = int(r_.integers(5, 15))
                if u > .03 * i and y < H: cv2.rectangle(im, (int(x), int(y)), (int(x + w_), int(y + w_ * .8)), (225, 228, 230), -1); cv2.rectangle(im, (int(x), int(y)), (int(x + w_), int(y + w_ * .8)), (60, 55, 55), 2)
        img, al = otto({"12a": 29 if u > .15 else 28, "12b": 26 if u < .25 else 25, "12c": 19 if u < .3 else 17}[n], sticker=True); F.paste(im, img, al, 300, H + 6 - img.shape[0] * 1.5 - (26 * math.sin(min(1, u / .22) * math.pi) if n == "12c" else 0), 1.5); return shake(im, u, 26, 6) if n == "12c" else im


def at(t): n, a = [(n, a) for n, a in CUTS if t >= a - 1e-6][-1]; return n, t - a


# ---- sound
def sound():
    N = int(DUR * SR); rng = np.random.default_rng(5); fx, vo = np.zeros(N), np.zeros(N); tt = lambda d: np.arange(int(d * SR)) / SR; lp = lambda x, n: np.convolve(x, np.ones(n) / n, mode="same"); db = lambda x, v: x / (np.sqrt(np.mean(x ** 2)) + 1e-9) * 10 ** (v / 20)
    def add(b, x, t, g=1.0): i = int(t * SR); n = min(len(x), N - i); b[i:i + n] += x[:n] * g
    thud = lambda f=70, d=.5: (np.sin(2 * np.pi * np.cumsum(f * (1 + .8 * np.exp(-tt(d) * 40))) / SR) + .5 * lp(rng.standard_normal(int(d * SR)), 20) * 3) * np.exp(-tt(d) * 9)
    beep = lambda f, d: np.sin(2 * np.pi * f * tt(d)) * np.minimum(1, tt(d) / .005) * np.minimum(1, (d - tt(d)) / .02); clink = lambda f: sum(np.sin(2 * np.pi * f * m * tt(.25)) * np.exp(-tt(.25) * e) for m, e in ((1, 28), (2.3, 40), (3.9, 60)))
    wh = lambda d, v=-30: db(lp(rng.standard_normal(int(d * SR)), 12) * np.sin(np.pi * tt(d) / d) ** 2, v); clap = lambda: (rng.standard_normal(int(.09 * SR)) - lp(rng.standard_normal(int(.09 * SR)), 5)) * np.exp(-tt(.09) * 60)
    add(fx, thud(58, .6), 0, .50); add(fx, thud(105, .22), HIT, .34)
    for i, f in enumerate((2100, 1650, 2450)):                              # three mugs break: a crack, ringing pieces, the pieces landing, coffee
        a = HIT + .018 * i; x = tt(.16); n_ = rng.standard_normal(len(x)); add(fx, (n_ - lp(n_, 7)) * np.exp(-x * 34), a, .15)
        for j in range(5): add(fx, clink(f * (1 + .37 * j) * (1 + .03 * rng.random())), a + .004 * j, .030)
    for i in range(11): add(fx, clink(rng.integers(1700, 5200)), HIT + .10 + .55 * (i / 11) ** 1.3 + .02 * rng.random(), .040 * (1 - i / 14))
    x = tt(.5); add(fx, db(lp(rng.standard_normal(len(x)), 9) * np.sin(np.pi * np.minimum(1, x / .5)) ** .7 * np.exp(-x * 5), -33), HIT + .05)
    a = AT["1b"] + BANG; add(fx, lp(thud(50, .9), 24), a, .62); x = tt(.7); add(fx, db(lp(rng.standard_normal(len(x)), 16) * np.exp(-x * 5), -24), a); add(fx, clap(), a + LAND - BANG, .13); add(fx, thud(150, .12), a + LAND - BANG, .16)      # the blast from his TV and his ceiling; the plaster lands
    for i in range(9): add(fx, clink(rng.integers(700, 1500)), a + .12 + .07 * i, .016)
    add(fx, wh(.3), AT["1b"] + 1.2); [add(fx, thud(95, .12), AT["1b"] + 1.24 + .1 * i, .09) for i in range(3)]
    a = AT["2"]; add(fx, wh(.35), a); [add(fx, thud(95, .12), a + .35 + .21 * i, .07) for i in range(5)]
    a = AT["3"]; add(fx, wh(.3), a); add(fx, beep(330, .12), a + .85, .06); add(fx, beep(247, .22), a + .99, .06)
    add(fx, clap(), AT["5"] + .33, .20); add(fx, beep(1320, .08), AT["5"] + .36, .03)
    a = AT["6"]; add(fx, wh(.22), a + .68); add(fx, thud(58, .6), a + .88, .50); [add(fx, clink(f), a + 1.0 + .05 * i, .03) for i, f in enumerate((1900, 2300))]; add(fx, wh(.3, -36), AT["6b"] + .33)
    for n, h, g in (("7a", .42, 1.0), ("11", .36, 1.1)): a = AT[n] + h; add(fx, wh(.18), a - .17); add(fx, thud(130, .25), a, .38 * g); add(fx, clap(), a, .32 * g)
    x = tt(1.0); add(fx, np.sin(2 * np.pi * np.cumsum(520 + 160 * np.sin(2 * np.pi * 5 * x)) / SR) * np.exp(-x * 2.2) * np.minimum(1, x / .02), AT["7"], .045)          # the dizzy
    a = AT["8a"]; add(fx, clap(), a + .54, .07); add(fx, beep(1047, .10), a + .60, .06); add(fx, beep(1568, .22), a + .70, .06)
    sys.path.insert(0, os.path.join(HERE, "../../ruby-tv")); import ruby_tv_hero_sound_v1 as S1; add(fx, S1.chime(), AT["8b"], .04)
    a = AT["10b"]; nz = rng.standard_normal(int(.16 * SR)); add(fx, nz, a, .05); add(fx, nz[:int(.1 * SR)], a + .98, .04); hum = np.sin(2 * np.pi * 100 * tt(1.8)) + .4 * np.sin(2 * np.pi * 200 * tt(1.8)); add(fx, hum, a, .012); add(fx, beep(1175, .07), a + 1.0, .04); add(fx, beep(880, .10), AT["10d"] + .05, .04)
    a = AT["12c"]; add(fx, lp(thud(44, 1.0), 60), a, 1.0); x = tt(.8); add(fx, db(lp(rng.standard_normal(len(x)), 40) * np.exp(-x * 4), -30), a + .08); [add(fx, clink(f), a + .1 + .09 * i, .025) for i, f in enumerate((2900, 3300, 2700, 3100))]
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", THEME, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout; m = np.frombuffer(raw, np.float32).astype(float); n1 = lambda x: x / np.sqrt(np.mean(x ** 2)); q = n1(m[12 * SR:20 * SR]); g = n1(m[4 * SR:12 * SR]); t = np.arange(N) / SR; I = np.arange(N); d = lambda v: 10 ** (v / 20); on = lambda t0, t1: np.clip((t - t0) / .04, 0, 1) * np.clip((t1 - t) / .04, 0, 1); duck = np.ones(N); fd = np.ones(N)
    for n, t0 in SAY.items():
        v, r = V[n]; v = np.interp(np.arange(int(len(v) * SR / r)) / SR, np.arange(len(v)) / r, v); add(vo, db(v, -20), t0); i, j = int((t0 - .06) * SR), int((t0 + len(v) / SR + .1) * SR); duck[i:j] = d(-7); fd[i:j] = .5
    mus = q[I % len(q)] * d(-26) * (on(.0, AT["3"] + .82) + on(AT["4"], AT["6"] + .86) + on(AT["7"] + .1, AT["8b"]) + on(AT["8b"] + .02, AT["9"]) * 0 + on(AT["10a"], AT["10b"]) + on(AT["10c"], AT["10d"]) + on(AT["12a"], AT["11"] + .34)) + g[I % len(g)] * d(-27) * on(AT["8b"], AT["9"]) + q[I % len(q)] * d(-26) * on(DUR - .5, DUR + 1)
    return vo + mus * lp(duck, 2400) + fx * lp(fd, 1200) + db(lp(rng.standard_normal(N), 30), -58)


if __name__ == "__main__":
    fd = os.environ.get("E05_FRAMES")
    if fd:
        os.makedirs(fd, exist_ok=True); a, b = map(int, os.environ.get("E05_ONLY", "0:%d" % (DUR * TF)).split(":")); st = int(os.environ.get("E05_STEP", 1))
        for i in range(a, b, st): n, u = at(i / TF); cv2.imwrite("%s/%04d.png" % (fd, i), cv2.resize(draw(n, u, i / TF), (720, 1280), interpolation=cv2.INTER_AREA), [cv2.IMWRITE_PNG_COMPRESSION, 1])
        sys.exit()
    sf.write("/tmp/e2/e05mix.wav", sound().astype(np.float32), SR); m = subprocess.run("ffmpeg -hide_banner -i /tmp/e2/e05mix.wav -af loudnorm=I=-15.5:TP=-1.7:LRA=11:print_format=json -f null -".split(), capture_output=True, text=True).stderr; j = json.loads(m[m.rindex("{"):])
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", str(TF), "-i", os.environ["E05_DRAWN"] + "/%04d.png", "-i", "/tmp/e2/e05mix.wav", "-r", str(FPS), "-af", "volume=%.2fdB,alimiter=limit=0.72:level=disabled:attack=3:release=60" % (-11.6 - float(j["input_i"])), "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-t", str(DUR), "-movflags", "+faststart", DST], check=True)
