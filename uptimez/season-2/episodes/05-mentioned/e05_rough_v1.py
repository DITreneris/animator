"""E05 Mentioned: the moving draft (720x1280, 24 fps, 12 drawings a second, 28 s = 14 bars at 120). Board v2, voices/, Ruby's theme A.
The ending is intercut (Dr. Otto with his TV and his sticker, then Don's stamp, then the THUMP on his ceiling), so cause and effect meet in one cut.
  python3 e05_rough_v1.py <out.mp4>        E05_FRAMES=<dir>: drawings only, a list in E05_ONLY"""
import os, sys, math, json, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); DST = sys.argv[1] if len(sys.argv) > 1 else "/tmp/e2/E05.mp4"; sys.argv = ["x"]; sys.path.insert(0, HERE)
import e05_stills_v1 as S, cv2, numpy as np, soundfile as sf
GA, SP, F, TV, H, W = S.GA, S.SP, S.F, S.TV, S.H, S.W; FPS, TF, SR = 24, 12, 48000; THEME = os.path.join(HERE, "../../music-bank/ruby/good-morning-ruby-theme-a.mp3")
CUTS = [("1", 0), ("1b", 1.2), ("1c", 3.1), ("2", 3.75), ("3", 4.85), ("4", 6.5), ("5", 8.2), ("6", 9.2), ("6b", 10.3), ("7a", 11.5), ("7", 12.4), ("8a", 13.4), ("8", 14.6), ("8b", 15.5), ("9", 17.1), ("10a", 17.75), ("10b", 18.85), ("10c", 20.65), ("10d", 22.25), ("12a", 23.8), ("12b", 24.9), ("11", 25.9), ("12c", 26.5)]; BANG, LAND, RUN = .6, .85, 1.6
DUR = 28.0; AT = dict(CUTS); SAY = {"4_don": AT["4"] + .30, "8_robot": AT["8b"] + .35, "10a_don": AT["10a"] + .18, "10c_don": AT["10c"] + .35, "10d_robot": AT["10d"] + .16}
V = {n: sf.read(os.path.join(HERE, "voices", n + ".wav")) for n in SAY}; NOTV = (TV[0], TV[1] - 200, TV[2]); BARE = {}
ease = lambda x: (lambda q: q * q * (3 - 2 * q))(min(1, max(0, x))); snap = lambda x: 1 - (1 - min(1, max(0, x))) ** 3


sys.path.insert(0, os.path.join(HERE, "../02-risen")); import e02_lips as LP
LP.HERE = HERE; LP.SAID = {"4_don": ["Want to be found?"], "10a_don": ["Any more?"], "10c_don": ["Great lighting."], "8_robot": ["Mentioned Don."]}; LN = {}
def lips(n, t):
    """(shape, jaw) from the take's phonemes, 2 frames ahead of the sound"""
    if n not in LN: LN[n] = LP.Line(n, SAY[n])
    return LN[n].at(t)
def bl(u, *at): return any(a <= u < a + .16 for a in at)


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
ONCE = {}
def once(k, fn):
    if k not in ONCE: ONCE[k] = fn()
    return ONCE[k]


def debris(c, w, land, hx, hy, k0=0):
    """plaster out of the crack above the TV: one slab onto his head at `land`, the rest past the TV to the floor; dust where it breaks and where it hits"""
    if w < 0: return
    for j in range(13):
        g = np.random.default_rng(j + 40 + k0); v = w - .035 * j; fl = 1500 + g.integers(0, 300); vl = (-180 + math.sqrt(180 ** 2 + 4 * 2300 * (fl - 205))) / 4600; vx = g.uniform(70, 650); r_ = int(g.integers(11, 23)); q = min(v, vl)
        if v > 0: S.chunk(c, 545 + g.integers(-12, 26) + vx * q, 205 + 180 * q + 2300 * q * q, r_, j + 5, 6, g.uniform(-6, 6) * q)
    p = w / land
    if p < .97: S.chunk(c, 545 + (hx - 545) * p, 215 + (hy - 215) * p * (.35 + .65 * p), 54, 5, 6, -.9 * p)
    S.puff(c, 548, 215, 95, w / .45, 1); S.puff(c, hx, hy, 135, (w - land) / .5 if w >= land else -1, 2)


SMASH = (0, 12, 22, 27, 31, 33, 35, 37, 39, 41, 43, 45, 47, 49, 53); HIT = 4 / 12        # Runway take 4362c2a9: its frames (24 a second); the fall is sped up, the break is every drawing of the take
def otto(face=None, sticker=False, dust=False, **k):
    q = (face, sticker, k.get("cell", 0), k.get("sheet"), dust, k.get("wink", False))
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
    if n == "1b":                                                            # he tries his drill; Ruby's REPLAY of the blast and his own ceiling come in one instant, so he blames UptimeZ
        i = int(u * TF + .01); im = S.news((14, 11, 11, 9, 8, 6, 6, 4, 3, 1, 0)[min(10, i)]).copy(); w = u - BANG; sh = dict(cell=5, sheet="otto_09-16_A.jpg"); out = snap((u - RUN) / .26) if u > RUN else 0; cx, dy = 300, 34
        if w < -.01: o = once(("dr", i % 2), lambda: S.drilling(None, i)); cx = 345
        elif u < LAND - .01: o = otto(19, **sh); cx, dy = 430, 34 + 50 * w / (LAND - BANG)
        elif u < LAND + .25: o = once("cow", lambda: S.dusty(*S.cower(*S.otto(30, **sh)))); cx, dy = 430, 95
        elif out: o = otto(23, dust=True, sheet="otto_09-16_A.jpg", cell=7); dy = 40 - 24 * abs(math.sin(u * 15))
        else: o = otto(17 if u < LAND + .4 else 22, dust=True); dy = 34 + 40 * max(0, 1 - (u - LAND - .25) / .1)
        def dr(c):                                                          # the drill leaves his hand, turns once, lies on the floor (behind him when he runs)
            q = min(1, w / .42); c.save(); c.translate(700 + 85 * q, 1060 - 260 * q + 890 * q * q - 60 * math.sin(math.pi * min(1, max(0, (w - .42) / .2)))); c.rotate(.4 + (1.75 - .4) * q); c.scale(1.5, 1.5); S.drill(c, 0, True); c.restore()
        if w >= .42: s_, c = F.surf(); dr(c); out and debris(c, w, LAND - BANG, 400, 905); s_.flush(); im = F.over(im, s_)
        if out < .85: F.paste(im, o[0], o[1], cx + 1150 * out, H + dy - o[0].shape[0] * 1.5, 1.5)
        s_, c = F.surf(); None if out else debris(c, w, LAND - BANG, 400, 905)
        if w < 0:                                                           # while he drills, the crack above runs on and sheds: his drill does it
            S.puff(c, 552, 232, 46 + 5 * i, .55 + .1 * (i % 3), i)
            for j in range(2 + 2 * i):
                g = np.random.default_rng(j + 9); v = (u * 1.5 + g.random()) % .8; S.chunk(c, 548 + g.uniform(-34, 60) + 130 * v * g.uniform(-.2, 1), 200 + 1500 * v * v + 120 * v, g.uniform(9, 17), j, 5, 5 * v)
            for a_ in (-2.75, -2.35, -.75, -.35): d_ = 7 * (i % 2); c.move_to(556 + (92 + d_) * math.cos(a_), 168 + (60 + d_) * math.sin(a_)); c.line_to(556 + (128 + d_) * math.cos(a_), 168 + (84 + d_) * math.sin(a_)); c.set_line_width(7); c.set_line_cap(1); c.set_source_rgb(.15, .11, .10); c.stroke()
        if w < 0: c.save(); c.translate(760 + 5 * (i % 2), 960); c.rotate(-.10); c.select_font_face("Lilita One"); c.set_font_size(92); c.move_to(0, 0); c.text_path("DRRR"); c.set_line_join(1); c.set_source_rgb(.13, .09, .09); c.set_line_width(15); c.stroke_preserve(); c.set_source_rgb(.95, .93, .88); c.fill(); c.restore()
        elif w < .42: dr(c)
        s_.flush(); return shake(F.over(im, s_), w, 24, 7)
    if n == "1c":                                                            # up from the ground floor: DENTIST, the lift, 1 to 6
        if u > .29: return S.lobby(min(6, 2 + int((u - .29) * TF * 1.3 + .01)))
        o = otto(23, dust=True, sheet="otto_09-16_A.jpg", cell=7); im = S.lobby(); F.paste(im, o[0], o[1], 250 + 620 * u / .29, H + 60 - o[0].shape[0] * 1.8 - 34 * abs(math.sin(u * 17)), 1.8); return im
    if n == "2":
        C = (186, 322, 3.3); im = SP.render(C, NOTV, [S.don(99 if u < .62 else 118, x=226, mark=False, wink=bl(u, .54))]); img, al = otto(23, dust=True, sheet="otto_09-16_A.jpg", cell=7); x = 372 - 620 * (1 - snap(u / .4)); F.paste(im, img, al, x, H + 6 - img.shape[0] * 1.5 + abs(math.sin(u * 15)) * 22 * (u > .3), 1.5); return im
    if n == "3":
        q = 1 - snap(u / .35); im = S.phone(up=int(1100 * q), zero=u > .85, face=22 if u < .94 else 41); return im
    if n == "4":
        C = (208, 296, 3.0); tv = (TV[0], TV[1] - 60, TV[2]); im = bare(C, tv); img, al = otto(1 if u < 1.35 else 32, dust=True, wink=bl(u, .42)); F.paste(im, img, al, 842, H + 6 - img.shape[0] * 1.6 + 26 * math.sin(min(1, max(0, (u - 1.3) / .35)) * math.pi), 1.6)
        im = over(im, C, tv, [S.don(81, say=lips("4_don", t), wink=bl(u, 1.5), x=150, mark=False, pose="rest/~palm", turn=(0, .75 * (1 - snap(u / .35))))]); return said(im, "4_don", t, "Want to be found?", S.to540((150 + .35 * 24.15, 318.8 - .86 * 24.15), C), "over", 40)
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
        h = .42 if n == "7a" else .36; q = 1 - snap((u - h + .16) / .16) if u > h - .16 else 1; d = (-22 - 44 * q, -327 + 20 * q) if n == "11" else (-9 - 57 * q, -331 + 24 * q); sq = 1 - .07 * math.exp(-max(0, u - h) * 11) if u >= h else 1; on = u >= h
        im = SP.render((150, 350, 4.9), NOTV, [S.stamp_hit((31 if on else 116) if n == "7a" else 104, n == "11", burst=on and u < h + .3, tip=d, sq=sq)]); return shake(im, u - h, 12)
    if n in ("7", "8"):
        C = (158, 352, 5.4) if n == "7" else (158, 362, 4.6); a = .035 * math.sin(u * 9) * (n == "7"); z = 1 + (.02 * abs(math.sin(u * 7)) if n == "8" else 0)
        def L(k): c = k.c; c.save(); c.translate(158, 500); c.rotate(a); c.scale(z, z); c.translate(-158, -500); S.don(57 if n == "7" else 47, pose="rest" if n == "7" else "heart/rest", turn=(0, 0))(k); c.restore()
        return SP.render(C, TV if n == "8" else TV, [L])
    if n == "8a":
        C = (716, 300, 3.3); one = u > .55; q = -.12 + .46 * snap((u - .3) / .25) - .10 * ease((u - .75) / .3); b, a = pam("mug/press", 690, turn=(0, q), look=(.7, .6) if .15 < u < 1.0 else (0, 0))
        im = SP.render(C, NOTV, [S.shards, lambda k: S.laptop(k.c, 768, S.DESK + 2, .92, "MENTIONS", "1" if one else "0", (.10, .62, .38) if one else (.86, .12, .14)), a], behind=[b])
        if bl(u, .92):                                                       # one slow blink after the 1: that is all she gives it
            for x in (246, 385): cv2.rectangle(im, (x, 617), (x + 106, 672), (173, 219, 254), -1, cv2.LINE_AA); cv2.line(im, (x + 9, 656), (x + 97, 656), (26, 30, 40), 14, cv2.LINE_AA)
        return im
    if n == "8b":
        C = (163, 243, 2.18); keep = S.shown(S.DP.ruby_still("E05"))
        try: im = SP.render(C, TV, [S.robot(None, (-1, -.5), pose="point" if u > .25 else "rest"), S.don(98, x=88, pose="heart/rest", wink=bl(u, .16, 1.38))])
        finally: SP.ruby_16x9 = keep
        
        im = LP.led(im, *lips("8_robot", t)) if lips("8_robot", t)[0] else im; return said(im, "8_robot", t, "Mentioned: Don.", S.to540((236, 308.2), C), "antenna", 30)
    if n == "9":
        q = ease((u - .15) / .3); x, f, s = S.CU.ROBOT; return SP.render((256, 366, 5.0), NOTV, [lambda k: GA.armless_only(k, "robot", x, f, s, None, (.8 * q, .95 * q), head_rot=.18 * q, head_dx=8 * q), lambda k: S.contract(k.c, x + 37, f - 49, 29, 35, head=11), lambda k: GA.lay(k, "robot", "rest/sheet", x, f, s)])
    if n in ("10a", "10c"):
        C = (199, 352, 3.55); v = n + "_don"; ro = S.robot(None, (-1, 0)) if n == "10a" else S.robot(1.5, (-1, 0), (372, 900), 1.0); lean = 7 * ease(u / .4) if n == "10c" else 0; dn = t > SAY[v] + len(V[v][0]) / V[v][1]; f = (114 if dn else 96) if n == "10a" else (98 if dn else 99); im = SP.render(C, TV, [ro, S.don(f, x=160 + lean, say=lips(v, t), wink=bl(u, .94) if n == "10a" else bl(u, .10))])
        return said(im, v, t, "Any more?" if n == "10a" else "Great lighting.", S.to540((160 + lean, 318.8 + .90 * 24.15), C))
    if n == "10b":
        im = cv2.resize(S.CC.cctv(min(u, 1.68), S.BS), (W, H), interpolation=cv2.INTER_LINEAR)
        if u < .17 or .98 < u < 1.08:                                        # the signal catches: rows slip, a pale bar
            g = np.random.default_rng(int(t * TF)); y = 0
            while y < H: h = int(g.integers(24, 170)); im[y:y + h] = np.roll(im[y:y + h], int(g.integers(-110, 110)), axis=1); y += h
        return im
    if n == "10d":
        C3 = (236, 356, 4.2); im = SP.render(C3, TV, [S.robot(1.6, at=S.AT, zoom=S.ZM, pose="shrug" if u > .16 else "rest")]); z = 1 + .10 * ease(u / 1.5); im = cv2.warpAffine(im, np.float32([[z, 0, (1 - z) * 540], [0, z, (1 - z) * 760]]), (W, H), flags=cv2.INTER_AREA); q = S.to540(S.HEAD["antenna"], C3); return said(im, "10d_robot", t, "Recipient: unknown.", ((q[0] - 270) * z + 270, (q[1] - 380) * z + 380), "antenna")
    if n[:2] == "12":
        if "OTTO" not in BARE: BARE["OTTO"] = S.rooms()
        im = BARE["OTTO"][1 if n == "12c" else 0].copy(); s_, c = F.surf(); debris(c, 5, .25, 300, 905); c.translate(785, 1690); c.rotate(1.75); c.scale(1.5, 1.5); S.drill(c, 0, True); s_.flush(); im = F.over(im, s_)          # he has not swept: the first ceiling and the drill still lie there
        if n == "12c":                                                      # the same blow as in 1b, on a customer who has paid: he grins
            o = otto(19, sticker=True) if u < .24 else once("cow2", lambda: S.dusty(*S.cower(*S.otto(30, sticker=True)))) if u < .5 else otto(1, sticker=True, dust=True, wink=bl(u, 1.0)); dy = 34 + (54 if u < .5 else 54 * max(0, 1 - (u - .5) / .1)) * (u >= .24) - 26 * math.sin(min(1, u / .22) * math.pi)
            F.paste(im, o[0], o[1], 300, H + dy - o[0].shape[0] * 1.5, 1.5); s_, c = F.surf(); debris(c, u, .25, 300, 905, 60); s_.flush(); return shake(F.over(im, s_), u, 26, 6)
        img, al = otto({"12a": 29 if u > .15 else 28, "12b": 26 if u < .5 else 31}[n], sticker=True, wink=n == "12a" and bl(u, .62)); F.paste(im, img, al, 300, H + 34 - img.shape[0] * 1.5, 1.5); return im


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
    add(fx, wh(.3), AT["1b"] + RUN); [add(fx, thud(95, .12), AT["1b"] + RUN + .04 + .1 * i, .09) for i in range(3)]
    x = tt(BANG + .04); ph = np.cumsum(330 + 70 * np.minimum(1, x / .12) + 14 * np.sin(2 * np.pi * 27 * x)) / SR; z = 2 * (ph % 1) - 1; z = z - lp(z, 30); add(fx, db(z * np.minimum(1, x / .03) * np.minimum(1, (x[-1] - x) / .03 + 1e-6), -27), AT["1b"])          # his drill, till the blow
    for i, d in enumerate((0, .16, .27)): add(fx, clink(900 + 260 * i), AT["1b"] + BANG + .42 + d, .05 - .013 * i)                # it hits the floor
    add(fx, clap(), AT["12c"] + .25, .13); add(fx, thud(150, .12), AT["12c"] + .25, .16)
    [add(fx, beep(620 + 90 * i, .05), AT["1c"] + .29 + i / 15, .022) for i in range(5)]; add(fx, beep(1568, .3), AT["1c"] + .60, .05)          # the floors, the ding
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
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", str(TF), "-i", os.environ["E05_DRAWN"] + "/%04d.png", "-i", "/tmp/e2/e05mix.wav", "-r", str(FPS), "-af", "volume=%.2fdB,alimiter=limit=0.66:level=disabled:attack=3:release=60" % (-11.6 - float(j["input_i"])), "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-t", str(DUR), "-movflags", "+faststart", DST], check=True)
