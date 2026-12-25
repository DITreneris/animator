"""E05 Mentioned: the moving draft (720x1280, 24 fps, 12 drawings a second, 26 s = 13 bars at 120). Board v2, voices/, Ruby's theme A.
The ending is intercut (Dr. Otto with his TV and his sticker, then Don's stamp, then the THUMP on his ceiling), so cause and effect meet in one cut.
  python3 e05_rough_v1.py <out.mp4>        E05_FRAMES=<dir>: drawings only, a list in E05_ONLY; E05_MASTER=1: the release, 1080x1920, 30 fps, 15 drawings a second"""
import os, sys, math, json, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); DST = sys.argv[1] if len(sys.argv) > 1 else "/tmp/e2/E05.mp4"; sys.argv = ["x"]; sys.path.insert(0, HERE)
import e05_stills_v1 as S, e05_ruby_paid_v1 as RP, e05_tv_v1 as TVL, cv2, numpy as np, soundfile as sf
GA, SP, F, TV, H, W = S.GA, S.SP, S.F, S.TV, S.H, S.W; MASTER = os.environ.get("E05_MASTER") == "1"; FPS, TF, SR = (30, 15, 48000) if MASTER else (24, 12, 48000); THEME = os.path.join(HERE, "../../music-bank/ruby/good-morning-ruby-theme-a.mp3")
CUTS = [("1", 0), ("1b", 1.2), ("1c", 3.5), ("2", 4.1), ("2t", 5.5), ("2e", 6.3), ("2f", 6.9), ("3", 8.6), ("4", 11.35), ("5", 13.35), ("6", 14.25), ("6b", 15.3), ("7", 16.1), ("R", 17.95), ("8a", 20.5), ("8b", 21.45), ("12", 22.95)]; BANG, LAND, RUN = .6, .85, 2.02; TV2 = 0.93; NOB = 1.42          # NOB: the 0 comes on "Nobody"
DUR = 26.0; BLOW = .80; AT = dict(CUTS); WHACK = .85; AGAIN = 2.85; AT.update({"7a": AT["7"] + WHACK - .42, "7z": AT["7"] + 1.15, "12a": AT["12"], "11": AT["12"] + BLOW, "12c": AT["12"] + BLOW + .40});          # BLOW: when shot 11 starts on Dr. Otto's TV
SAY = {"1_ruby": .08, "1b_otto": AT["1b"] + 1.24, "2_angry": AT["2"] + .26, "2t_tv": AT["2t"], "2_otto": AT["2f"] + .05, "3a_don": AT["3"] + .04, "3b_don": AT["3"] + 1.36, "4a_don": AT["4"] + .06, "4c_don": AT["4"] + 1.16, "6r_ruby": AT["R"] + .54, "6s_ruby": AT["R"] + 1.62, "8_robot": AT["8b"] + .35}
V = {n: sf.read(os.path.join(HERE, "voices", n + ".wav")) for n in SAY}; NOTV = (TV[0], TV[1] - 200, TV[2]); BARE = {}
ease = lambda x: (lambda q: q * q * (3 - 2 * q))(min(1, max(0, x))); snap = lambda x: 1 - (1 - min(1, max(0, x))) ** 3


sys.path.insert(0, os.path.join(HERE, "../02-risen")); import e02_lips as LP
LP.HERE = HERE; LP.SAID = {"6r_ruby": ["We mentioned Don."], "6s_ruby": ["And now the weather."], "8_robot": ["Mentioned Don."]}; LN = {}
PHON = json.load(open(os.path.join(HERE, "voices/phones.json")))          # e05_align.py: Kokoro's own durations laid on each take
def visemes(n):
    """one mouth per drawing: [code, jaw] by drawing number, the picture 2 frames ahead of the sound; every m, b, p, f, v owns its drawing"""
    P, carry = [], None; v, r = V[n]; h = r // 100; e = np.array([np.sqrt((v[i:i + h] ** 2).mean()) for i in range(0, len(v) - h, h)]); e /= e.max(); end = (np.nonzero(e > .06)[0][-1] + 1) / 100
    for p, a, b in PHON[n]:
        if p in ".,!?:;": carry = None; continue
        if p in "\u02c8\u02cc ": carry = a if carry is None and b - a < .13 else carry; continue
        if p == "\u02d0": P[-1][2] = b; continue
        P.append([LP.MAP.get(p, "C"), carry if carry is not None else a, b]); carry = None
    for q in P:                                                                  # Kokoro counts the silence after a word into its last sound
        k = np.nonzero(e[int(q[1] * 100):int(q[2] * 100)] > .08)[0]; q[2] = min(q[2], q[1] + (k[-1] + 3) / 100) if q[0] and len(k) else q[2]
    P = [[c, SAY[n] + a - 2 / 30, SAY[n] + min(b, end) - 2 / 30] for c, a, b in P if a < end]; out = {}
    for d in range(int(P[0][1] * TF) - 1, int(P[-1][2] * TF) + 2):
        a, b = d / TF, (d + 1) / TF; w = [(min(b, y) - max(a, x), c) for c, x, y in P if min(b, y) - max(a, x) > 0]
        if w and sum(q for q, _ in w) > .3 / TF: c = max(w, key=lambda q: q[0] * (1.4 if q[1] in "AEOU" and q[1] else 1))[1]; k = int((a + 2 / 30 - SAY[n]) * 100); l = float(e[max(0, k):k + 7].max()) if 0 <= k + 6 and k < len(e) else 0; out[d] = [c, round((.74 + .52 * l) * 12) / 12]
    for c, x, y in P:                                                           # the lips really meet
        if c in ("M", "F"):
            d = int((x + y) / 2 * TF)
            if d in out and out[d][0] in ("M", "F") and out[d][0] != c: d += 1
            out[d] = [c, 1.0]
    return out
def lips(n, t):
    if n not in LN: LN[n] = visemes(n)
    return tuple(LN[n].get(int(t * TF + 1e-6), ("", 1.0)))
LP.MOUTH.update(o0=(173, 303, 118, 40, 3.1, .62, None), o7=(252, 303, 118, 40, 3.1, .62, None), o2=(317, 309, 96, 58, 3.1, .62, None)); OM = {}
def talk(n, t, **kw):
    """Dr. Otto saying it: the Day One mouths on his own shut face (docs/rules-lipsync.md, 1); the loud A is his painted shout"""
    c, w = lips(n, t); cell = kw.get("cell", 0); star = cell == 2
    if c in ("", "M") and not star: return otto(22, dust=True, **kw)
    if c == "" and star: return otto(49 if t > SAY[n] + .5 else 51, dust=True, **kw)
    if c == "A" and w >= 1.08: return otto(50 if star else 23, dust=True, **kw)
    q = (cell, c, w)
    if q not in OM: o = otto(51 if star else 22, dust=True, **kw); OM[q] = (LP.say(o[0].copy(), "o%d" % cell, c, w), o[1])
    return OM[q]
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
def paid_tv():
    sys.path.insert(0, os.path.join(HERE, "../../location-pack/dentist/tv")); import tv_stills_v1 as TS; return TS.band(S.DP.ruby_still("E05").copy(), "PAID MENTION", 470)
def bare(C, tv):
    if (C, tv) not in BARE: BARE[C, tv] = SP.render(C, tv, [])
    return BARE[C, tv].copy()
OT = {}
ONCE = {}
def once(k, fn):
    if k not in ONCE: ONCE[k] = fn()
    return ONCE[k]


RISEN = cv2.imread(os.path.join(HERE, "src_img/tv_don_risen_replay.png"))          # E02's own broadcast frame (e02_show_look.broadcast, "risen"), tagged REPLAY
def hall(C, who, pic=None):
    keep = S.shown(RISEN if pic is None else pic)
    try: return SP.render(C, TV, [who])
    finally: SP.ruby_16x9 = keep
def offcard(im, line, at=None, tip=None, big=1.0):
    """Don speaks from behind the camera: a box without a tail on the empty wall over the phone (rules-bubbles: card)"""
    if S.MUTE[0]: return im
    a = np.dstack([im, np.full((H, W), 255, np.uint8)]).copy(); f = S.cairo.ImageSurface.create_for_data(a, S.cairo.FORMAT_RGB24, W, H); c = S.cairo.Context(f); c.scale(2 * big, 2 * big); k = S.kit.Ctx(c, 0); two = isinstance(line, tuple); at, tip = [q and (q[0] / big, q[1] / big) for q in (at, tip)]; rows, size, font, bw, bh = S.speech._metrics(k, max(line, key=len) if two else line, False)
    if two: rows = list(line); bh += size * 1.15 * (len(line) - 1)
    x, y = at or (240 - bw / 2, 196); S.speech._paint(k, (x, y, x + bw, y + bh), tip, rows, size, font, False); f.flush(); return a[..., :3].copy()


def smash(f):
    """the take moves only the mugs, the pieces and the coffee: Pam, the desk and the room are our own drawing at full size"""
    q = cv2.imread(os.path.join(HERE, "src_img/mugs_smash_runway/f%03d.jpg" % f)); b = once("desk", desk); d = np.abs(cv2.GaussianBlur(q, (0, 0), 1).astype(int) - cv2.GaussianBlur(cv2.resize(b, (720, 1280), interpolation=cv2.INTER_AREA), (0, 0), 1)).max(2)
    m = cv2.morphologyEx((d > 34).astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)); n, lb, st, _ = cv2.connectedComponentsWithStats(cv2.dilate(m, np.ones((9, 9), np.uint8))); m = np.isin(lb, [i for i in range(1, n) if st[i, 4] > 160]).astype(np.uint8); m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8))
    a = cv2.GaussianBlur(cv2.resize(m * 255, (W, H), interpolation=cv2.INTER_LINEAR), (0, 0), 2)[..., None] / 255.; g = cv2.resize(q, (W, H), interpolation=cv2.INTER_LANCZOS4); g = cv2.addWeighted(g, 1.5, cv2.GaussianBlur(g, (0, 0), 1.6), -.5, 0); return (g * a + b * (1 - a)).astype(np.uint8)
def desk(): b, a = S.pam_at_desk("mug/none", 752); return S.behind((756, 296, 2.95), NOTV, [b], [a])


def flash(im, u):
    """the blast on his TV lights the room: warm, strongest under the TV, never a white frame"""
    e = np.interp(u, (.58, .60, .73, .80, 1.12), (0, .45, 1, .85, 0))
    if e <= 0: return im
    def g(): y, x = np.mgrid[0:H, 0:W].astype(np.float32); d = np.sqrt((x - 640) ** 2 + (y - 560) ** 2); m = np.exp(-(d / 760) ** 2); m[290:752, 158:930] *= .25; return cv2.GaussianBlur(m, (0, 0), 5)[..., None] * np.float32([10, 78, 150])          # BGR; the TV's own picture stays readable
    f = im.astype(np.float32); return np.clip(f * (1 - .18 * e) + once("flash", g) * e * (.35 + .65 * f / 255), 0, 255).astype(np.uint8)


def blink6(im):
    """the robot's two eyes shut: lines on its own screen"""
    a = im[:900]; m = ((a[..., 0] > 200) & (a[..., 1] > 200) & (a[..., 2] < 200)).astype(np.uint8); n, lb, st, ct = cv2.connectedComponentsWithStats(cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8)))
    for i in sorted(range(1, n), key=lambda i: -st[i, 4])[:2]:
        x, y, w, h = st[i, :4]
        if h < .6 * w: continue
        col = tuple(int(v) for v in a[int(ct[i][1]), int(ct[i][0])]); d = cv2.dilate((lb == i).astype(np.uint8), np.ones((9, 9), np.uint8)); im[:900][d > 0] = im[y - 12, x + w // 2]; cv2.line(im, (x + 4, y + h // 2 + 6), (x + w - 4, y + h // 2 + 6), col, 14, cv2.LINE_AA)
    return im
def low(im): return cv2.warpAffine(im, np.float32([[1, 0, 0], [0, 1, 40]]), (W, H), borderMode=cv2.BORDER_REPLICATE)
def debris(c, w, land, hx, hy, k0=0):
    """plaster out of the crack above the TV: one slab onto his head at `land`, the rest past the TV to the floor; dust where it breaks and where it hits"""
    if w < 0: return
    for j in range(13):
        g = np.random.default_rng(j + 40 + k0); v = w - .035 * j; fl = 1500 + g.integers(0, 300); vl = (-180 + math.sqrt(180 ** 2 + 4 * 2300 * (fl - 245))) / 4600; vx = g.uniform(70, 650); r_ = int(g.integers(11, 23)); q = min(v, vl)
        if v > 0: S.chunk(c, 545 + g.integers(-12, 26) + vx * q, 245 + 180 * q + 2300 * q * q, r_, j + 5, 6, g.uniform(-6, 6) * q)
    p = w / land
    if p < .97: S.chunk(c, 545 + (hx - 545) * p, 255 + (hy - 255) * p * (.35 + .65 * p), 54, 5, 6, -.9 * p)
    S.puff(c, 548, 255, 95, w / .45, 1); S.puff(c, hx, hy, 135, (w - land) / .5 if w >= land else -1, 2)


SMASH = (0, 12, 22, 27, 31, 33, 35, 37, 39, 41, 43, 45, 47, 49, 53); HIT = 4 / 12        # Runway take 4362c2a9: its frames (24 a second); the fall is sped up, the break is every drawing of the take
def otto(face=None, sticker=False, dust=False, **k):
    q = (face, sticker, k.get("cell", 0), k.get("sheet"), dust, k.get("wink", False))
    if q not in OT: OT[q] = S.otto(face, sticker=sticker, **k); OT[q] = S.dusty(*OT[q]) if dust else OT[q]
    return OT[q]
def take(u, a=.07, d=9, w=15):
    """squash and stretch of a reaction, u seconds after its accent: down, up, settle"""
    e = 0 if u < 0 else -a * math.exp(-u * d) * math.cos(u * w); return 1 - e * .6, 1 + e
def put(im, o, x, z, sx=1.0, sy=1.0, sh=0.0, dy=6): o = S.act(o, sx, sy, sh); F.paste(im, o[0], o[1], x, H + dy - o[0].shape[0] * z, z); return im
def over(im, C, tv, layer):
    b = bare(C, tv); f = SP.render(C, tv, layer); m = (np.abs(f.astype(int) - b).max(2) > 6).astype(np.uint8); m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)); im[m > 0] = f[m > 0]; return im


def pam(k_pose, x, turn=(0, 0), look=(0, 0)):
    s, f = .62, SP.bs.BACK; return (lambda k: (GA.armless_only(k, "pam", x, f, s, "stare", look), GA.lay(k, "pam", "none/rest", x, f, s) if k_pose.endswith("none") else 0)), (lambda k: GA.lay(k, "pam", k_pose, x, f, s, turn=turn))


def draw(n, u, t):
    if n == "1":
        i = min(len(SMASH) - 1, int(u * 12 + .01)); im = smash(SMASH[i])
        return offcard(shake(im, u + .07) if u < HIT - .01 else shake(im, u - HIT, 10), "Yesterday, UptimeZ exploded.", (120, 150))          # Ruby, heard before she is seen: the next shot is her on his TV
    if n == "1b":                                                            # he tries his drill; Ruby's REPLAY of the blast and his own ceiling come in one instant, so he blames UptimeZ
        i = int(u * 12 + .01); im = S.news((14, 11, 11, 9, 8, 6, 6, 4, 3, 1, 0)[min(10, i)], lips("1_ruby", t)[0]); im = low(im); w = u - BANG; sh = dict(cell=5, sheet="otto_09-16_A.jpg"); out = snap((u - RUN) / .26) if u > RUN else 0; cx, dy = 300, 34
        if w < -.01: o = once(("dr", i % 2), lambda: S.drilling(None, i)); cx = 345
        elif u < LAND - .01: o = otto(19, **sh); cx, dy = 430, 34 + 50 * w / (LAND - BANG)
        elif u < LAND + .25: o = once("cow", lambda: S.dusty(*S.cower(*S.otto(30, **sh)))); cx, dy = 430, 95
        elif out: o = otto(23, dust=True, sheet="otto_09-16_A.jpg", cell=7); dy = 40 - 24 * abs(math.sin(u * 15))
        else: o = otto(17, dust=True) if u < 1.16 else talk("1b_otto", t); dy = 34 + 40 * max(0, 1 - (u - LAND - .25) / .1)
        def dr(c):                                                          # the drill leaves his hand, turns once, lies on the floor (behind him when he runs)
            q = min(1, w / .42); c.save(); c.translate(700 + 85 * q, 1060 - 260 * q + 890 * q * q - 60 * math.sin(math.pi * min(1, max(0, (w - .42) / .2)))); c.rotate(.4 + (1.75 - .4) * q); c.scale(1.5, 1.5); S.drill(c, 0, True); c.restore()
        if w >= .42: s_, c = F.surf(); dr(c); out and debris(c, w, LAND - BANG, 400, 905); s_.flush(); im = F.over(im, s_)
        if out < .85: put(im, o, cx + 1150 * out, 1.5, *(take(w, .09) if 0 <= w < LAND - BANG else take(u - LAND - .33, .06) if u < 1.24 else take(u - 1.24, .09, 6, 15)), sh=.10 * (out > 0), dy=dy)
        s_, c = F.surf(); None if out else debris(c, w, LAND - BANG, 400, 905)
        if w < 0:                                                           # while he drills, the crack above runs on and sheds: his drill does it
            S.puff(c, 552, 272, 46 + 5 * i, .55 + .1 * (i % 3), i)
            for j in range(2 + 2 * i):
                g = np.random.default_rng(j + 9); v = (u * 1.5 + g.random()) % .8; S.chunk(c, 548 + g.uniform(-34, 60) + 130 * v * g.uniform(-.2, 1), 240 + 1500 * v * v + 120 * v, g.uniform(9, 17), j, 5, 5 * v)
            for a_ in (-2.75, -2.35, -.75, -.35): d_ = 7 * (i % 2); c.move_to(556 + (92 + d_) * math.cos(a_), 208 + (60 + d_) * math.sin(a_)); c.line_to(556 + (128 + d_) * math.cos(a_), 208 + (84 + d_) * math.sin(a_)); c.set_line_width(7); c.set_line_cap(1); c.set_source_rgb(.15, .11, .10); c.stroke()
        if w < 0: c.save(); c.translate(690 + 5 * (i % 2), 900); c.rotate(-.10); c.select_font_face("Lilita One"); c.set_font_size(92); c.move_to(0, 0); c.text_path("DRRR"); c.set_line_join(1); c.set_source_rgb(.13, .09, .09); c.set_line_width(15); c.stroke_preserve(); c.set_source_rgb(.95, .93, .88); c.fill(); c.restore()
        elif w < .42: dr(c)
        s_.flush(); im = shake(flash(F.over(im, s_), u), w, 24, 7); return offcard(im, "UptimeZ!", (292, 560), (236, 592)) if 1.18 <= u < RUN + .03 else im
    if n == "1c":                                                            # up from the ground floor: DENTIST, the lift, 1 to 6
        if u > .29: return S.lobby(min(6, 2 + int((u - .29) * 12 * 1.3 + .01)))
        o = otto(23, dust=True, sheet="otto_09-16_A.jpg", cell=7); im = S.lobby(); F.paste(im, o[0], o[1], 250 + 620 * u / .29, H + 60 - o[0].shape[0] * 1.8 - 34 * abs(math.sin(u * 17)), 1.8); return im
    if n in ("2", "2t"):                                                     # he storms in under the hall TV; it replays E02's interview, and the man on it stands right below
        C = (163, 232, 2.18); once("hall0", lambda: hall(C, lambda k: None)); im = hall(C, lambda k: None, TVL.replay(t - AT["2"])); mask = once(("hdon", n), lambda: hall(C, S.don(99 if n == "2" else 96, x=80, mark=False)))
        fists = dict(cell=7, sheet="otto_09-16_A.jpg", dust=True); don_ = lambda im: np.where(cv2.morphologyEx((np.abs(mask.astype(int) - once("hall0", None)).max(2) > 6).astype(np.uint8), cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))[..., None] > 0, mask, im)          # Don stays in front: he is never hidden (Tomas, 24 Dec, 0:05)
        if n == "2":
            if u > .20: im = offcard(im, ("You broke", "my ceiling!"), (262, 396), (338, 584))          # overhead, the tail tucked behind his head
            return don_(put(im, talk("2_angry", t, cell=7, sheet="otto_09-16_A.jpg") if u > .19 else otto(23, **fists), 700 - 1130 * (1 - snap(u / .3)), 1.3, 1, 1 + .025 * math.sin(u * 24), .05 * (1 - snap((u - .35) / .2)), 54 + abs(math.sin(u * 15)) * 16 * (.24 < u < 1.3)))
        look = [(-9, 23), (.10, 17), (.36, 27), (.58, 17)]; a, f = [q for q in look if q[0] <= u][-1]; sx, sy = take(u - a, .085) if a > 0 else (1, 1); return don_(put(im, otto(f, **fists) if u >= .10 else talk("2_angry", t, cell=7, sheet="otto_09-16_A.jpg"), 700, 1.3, sx, sy, {17: .07, 27: -.10}.get(f, 0) * snap((u - a) / .12), 54))          # the TV, the man, the TV again; the fists forgotten in the air
    if n == "2e":                                                            # it is him: the fists open, the eyes light up
        im = once("blur", lambda: cv2.GaussianBlur(bare((208, 296, 3.0), NOTV), (0, 0), 9)).copy(); melt = u >= .20; o = otto(49 if melt else 47, dust=True, cell=5 if melt else 7, sheet="otto_09-16_A.jpg"); sx, sy = take(u - .20, .10, 8, 14) if melt else (1 + .10 * ease((u - .07) / .13), 1 - .09 * ease((u - .07) / .13)); z = 1.75 + .20 * ease((u - .2) / .5); put(im, o, 540, z, sx, sy)
        if melt:
            s_, c = F.surf(); q = (u - .2) / .42; tp = H - o[0].shape[0] * z
            for x, y, a in ((200, tp - 40, 0), (870, tp - 70, .12), (905, tp + 210, .22)):
                v = min(1, max(0, (q - a) / .3)); r_ = 62 * math.sin(math.pi / 2 * v); c.new_path()
                if r_ < 2: continue
                for i in range(8): b = i * math.pi / 4; k_ = r_ * (1 if i % 2 == 0 else .26); c.line_to(x + k_ * math.sin(b), y - k_ * math.cos(b))
                c.close_path(); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(.15, .11, .10); c.set_line_width(6); c.set_line_join(1); c.stroke()
            s_.flush(); im = F.over(im, s_)
        return im
    if n == "2f":                                                            # he flatters; Don lets him
        C = (219, 296, 2.6); im = SP.render(C, NOTV, [S.don(75, x=150, mark=False, turn=(0, 0))]); v = t - SAY["2_otto"]; q = snap(u / .16); hop = lambda a, h: h * math.sin(math.pi * min(1, max(0, (v - a) / .26)))
        o = otto(50, dust=True, cell=2) if .46 <= v < .80 or .98 <= v < 1.08 else otto(49, dust=True, cell=2) if v >= 1.52 else talk("2_otto", t, cell=2)          # his painted shout holds through "DON"
        sx, sy = (1 + .05 * ease((v - .34) / .08), 1 - .07 * ease((v - .34) / .08)) if v < .42 else take(v - .44, -.11, 5, 14) if v < TV2 else take(v - TV2 - .04, -.08, 5, 15); put(im, o, 688 + 300 * (1 - q), 1.62, sx, sy, -.06 * math.exp(-max(0, u - .10) * 5) - .035 * ease((v - .42) / .1), 6 - hop(.42, 62) - hop(TV2 + .02, 34))
        z = 1 + .085 * snap((v - .42) / .14); im = cv2.warpAffine(im, np.float32([[z, 0, (1 - z) * 500], [0, z, (1 - z) * 1180]]), (W, H), flags=cv2.INTER_LINEAR) if z > 1 else im
        return (offcard(im, "You are\u2026", (296, 262), (352, 352)) if v < .40 else offcard(im, "DON?!", (262, 176), (352, 326), 1.9) if v < TV2 - .04 else offcard(im, "From TV!", (272, 214), (352, 346), 1.35)) if v >= -.06 else im          # rules-bubbles: side, the tail on his cheek
    if n == "3":
        q = 1 - snap(u / .35); im = S.phone(up=int(1100 * q), zero=u > NOB, face=49 if u < .92 else 17 if u < NOB + .09 else 41, pose=(*take(u - NOB - .09, -.09, 5, 11), 0) if u >= NOB + .09 else (1, 1 - .012 * abs(math.sin(u * 8)), 0)); z = 1 + .035 * ease((u - NOB - .1) / 1.4); im = cv2.warpAffine(im, np.float32([[z, 0, (1 - z) * W / 2], [0, z, (1 - z) * H / 2]]), (W, H), flags=cv2.INTER_LINEAR); return offcard(im, "You have a problem." if u < NOB - .06 else "Nobody finds you.") if u > .04 else im
    if n == "4":
        C = (219, 296, 2.6); tv = NOTV; im = bare(C, tv); img, al = otto(20 if u < .98 else 49, dust=True); sx, sy = (1.02, 1 - .045 * ease(u / .4)) if u < .98 else take(u - .98, .09, 5, 13); put(im, (img, al), 780, 1.4, sx, sy)
        e_ = snap((u - 1.38) / .17); don4 = S.don(81, say=lips("4a_don" if t < SAY["4c_don"] - .1 else "4c_don", t), wink=bl(u, 1.0), x=150, mark=False, pose="rest/~palm", turn=(0, .75 * (1 - snap(u / .35))))
        def lean(k): c = k.c; c.save(); c.translate(150, 500); c.rotate(.026 * e_); c.scale(1 - .008 * e_, 1 + .014 * e_); c.translate(-150, -500); don4(k); c.restore()
        im = over(im, C, tv, [lean]); a = "4a_don" if t < SAY["4c_don"] - .06 else "4c_don"; return said(im, a, t, {"4a_don": "Get FIND.", "4c_don": "Like me."}[a], S.to540((150 + .35 * 24.15, 318.8 - .86 * 24.15), C), "over", 40)
    if n == "5":
        C = (201, 321, 4.0); hit = u > .33; im = bare(C, NOTV); img, al = otto(8 if u < .5 else 27, sticker=hit, dust=True); put(im, (img, al), 756, 1.75, *(take(u - .33, .05, 7) if hit else (1, 1)), sh=.06 * math.exp(-(u - .33) * 7) if hit else 0); return over(im, C, NOTV, [S.don(75, x=152 - 14 * (1 - snap(u / .33)), mark=False, pose="rest/press", turn=(0, .35 * (1 - snap(u / .33)) + .25 * ease((u - .6) / .3)))])
    if n == "6":
        C = (706, 318, 2.2); x, f, s = 612, 418, .68; b, a = pam("mug/none", 791); q = -.55 * ease(u / .55) if u < .7 else -.55 * (1 - snap((u - .7) / .2)); down = u > .9
        def arm(k):
            c = k.c; sx, sy = x + 46 * s, f - 147 * s; c.save(); c.translate(sx, sy); c.rotate(q); c.translate(-sx, -sy); S.wood_stamp(c, 696, S.DESK - 9, .55); GA.lay(k, "robot", "none/~point", x, f, s); c.restore(); GA.lay(k, "robot", "rest/none", x, f, s)
        def top(k):
            c = k.c; S.laptop(c, 731, S.DESK - 1, .80, "MENTIONS", "0"); c.save(); c.translate(680, S.DESK - 13); c.transform(S.cairo.Matrix(1, 0, -.30, .60, 0, 0)); S.contract(c, 0, 0, 34, 42); c.restore()
        return shake(SP.render(C, NOTV, [S.shards, top, lambda k: GA.armless_only(k, "robot", x, f, s, None, (.8, .8), head_rot=.10, head_dx=6), arm, a], behind=[b]), u - .88)
    if n == "6b":                                                            # the robot looks at the empty box itself (reusable shot 9; a hand alone in the frame has no owner)
        q = ease((u - .06) / .20) * (1 - ease((u - .50) / .14)); x, f, z = S.CU.ROBOT; im = SP.render((258, 392, 4.5), NOTV, [lambda k: GA.armless_only(k, "robot", x, f, z, None, (.8 * q, .95 * q), head_rot=.18 * q, head_dx=8 * q), lambda k: S.contract(k.c, x + 37, f - 49, 29, 35, head=11), lambda k: GA.lay(k, "robot", "rest/sheet", x, f, z)]); return blink6(im) if .40 <= u < .52 else im          # the empty box, a blink, and up at us
    if n == "R":                                                             # the paid mention
        a = "6r_ruby" if t < SAY["6s_ruby"] - .1 else "6s_ruby"; end = SAY[a] + len(V[a][0]) / V[a][1]; c = lips(a, t)[0]; return RP.draw(u, c, {"6r_ruby": "cap_mentioned", "6s_ruby": "cap_weather"}[a] if SAY[a] - .06 <= t and (a == "6s_ruby" or t < end + .15) else None)
    if n == "8a":
        C = (731, 300, 3.3); one = u > .55; q = -.12 + .46 * snap((u - .3) / .25) - .10 * ease((u - .75) / .3); b, a = pam("mug/press", 690, turn=(0, q), look=(.7, .6) if .15 < u < 1.0 else (0, 0))
        im = SP.render(C, NOTV, [S.shards, lambda k: S.laptop(k.c, 768, S.DESK + 2, .92, "MENTIONS", "1" if one else "0", (.10, .62, .38) if one else (.86, .12, .14)), a], behind=[b])
        if bl(u, .92):                                                       # one slow blink after the 1: that is all she gives it
            for x in (147, 286): cv2.rectangle(im, (x, 617), (x + 106, 672), (173, 219, 254), -1, cv2.LINE_AA); cv2.line(im, (x + 9, 656), (x + 97, 656), (26, 30, 40), 14, cv2.LINE_AA)
        return im
    if n == "8b":
        C = (163, 234, 2.18); keep = S.shown(TVL.paid(1 + u, once("me", lambda: SP.render((158, 362, 4.6), NOTV, [S.don(98, x=158, pose="heart/rest")])))); up = ease(u / .55); sigh = ease((u - 1.12) / .22)
        def melt(k): c = k.c; c.save(); c.translate(82, 500 - 9 * up * (1 - sigh)); c.rotate(.035 * math.sin(u * 4.4) * up); c.scale(1 - .012 * up + .03 * sigh, 1 + .03 * up - .06 * sigh); c.translate(-88, -500); S.don(98, x=88, pose="heart/rest", wink=bl(u, .16) or u > 1.12)(k); c.restore()
        try: im = SP.render(C, TV, [S.robot(None, (-1, -.5) if .12 < u < 1.35 else (0, 0), pose="point" if .25 < u < 1.35 else "rest", back=18), melt])
        finally: SP.ruby_16x9 = keep
        
        im = LP.led(im, *lips("8_robot", t)) if lips("8_robot", t)[0] else im; return said(im, "8_robot", t, "Mentioned: Don.", S.to540((236, 290.2), C), "antenna", -10)
    if n == "7":                                                             # Don alone: he looks at the stamp, winds up, hits his own forehead; it peels off and leaves the word; he reels
        C = (143, 350, 4.55); h = u - WHACK; mix = lambda a, b, q: tuple(x + (y - x) * q for x, y in zip(a, b)); w = ease((u - .45) / .30)
        if h < -.14: L = S.whack(90 if u < .14 else 118 if u < .45 else 116, 0, mix(mix((-70, -232), (-74, -262), ease(u / .16)), (-86, -296), w), lean=-.085 * w, sq=1 + .035 * w)
        elif h < -.07: L = S.whack(31, 0, (-46, -340), lean=-.02, sq=1.03)
        elif h < .28: L = S.whack(31, 0, (-2, -327), front=True, lean=.055 if h < .10 else .035, sq=1 - .10 * math.exp(-max(0, h) * 9), burst=0 <= h < .20)
        else: v = h - .28; L = S.whack(57, 1, mix((-40, -318), (-76, -286), snap(v / .14)) if v < .22 else mix((-76, -286), (-64, -238), ease((v - .22) / .4)), lean=-.085 * math.exp(-v * 1.0) * math.cos(v * 6.2), sq=1 + .03 * math.exp(-v * 3) * math.cos(v * 12))
        return shake(SP.render(C, NOTV, [L]), h, 20, 7)
    if n in ("11", "11b"):                                                   # again, blissfully: on Dr. Otto's TV; 11b: once more, the blow that throws the mugs of shot 1
        h = u - .36; m = 1 if n == "11" else 2; w = ease(u / .28) if h < 0 else 0
        if h < -.06: L = S.whack(104, m, (-70 - 20 * w, -270 - 20 * w), lean=-.05 * w, sq=1 + .02 * w)
        elif h < .26: L = S.whack(104, m, (-2, -327), front=True, lean=.04, sq=1 - .08 * math.exp(-max(0, h) * 9), burst=0 <= h < .20)
        else: q = snap((h - .26) / .2); L = S.whack(104, 2, (-40 - 38 * q, -318 + 44 * q), lean=-.03 * math.exp(-(h - .26) * 3))
        return shake(SP.render((146, 350, 4.7), NOTV, [L]), h, 34, 6)
    if n == "8":
        z = 1 + .02 * abs(math.sin(u * 7))
        def L(k): c = k.c; c.save(); c.translate(158, 500); c.scale(z, z); c.translate(-158, -500); S.don(47, pose="heart/rest", turn=(0, 0))(k); c.restore()
        return SP.render((158, 362, 4.6), TV, [L])
    if n == "8p":                                                            # Pam: his forehead, the 0, and a thought
        b, a = pam("mug/none" if u < .50 else "mug/press", 690, turn=(0, 0) if u < .50 else (0, -.12 + .5 * (1 - snap((u - .44) / .26))), look=(-.9, -.7) if u < .38 else (.8, .6)); return SP.render((731, 300, 3.3), NOTV, [S.shards, lambda k: S.laptop(k.c, 768, S.DESK + 2, .92, "MENTIONS", "0", (.86, .12, .14)), a], behind=[b])
    if n == "12":                                                            # his TV carries Don's second blow LIVE; the ceiling comes down in the same picture; he is like Don now, and grins
        v = min(1.04, max(0, u - BLOW)); w = u - BLOW - .40; b2 = u - AGAIN; nm = "11b" if b2 > -.36 else "11"; key = int(round((b2 + .36 if nm == "11b" else v) * TF)); im = once(("tv", int(u * TF + .01)), lambda: S.surgery(TVL.paid(2.5 + u, once(("fd", nm, key), lambda: draw(nm, key / TF, 0))), 3.4 if b2 >= 0 else 2.9 if w >= 0 else 1.9)); im = low(im); z = 1.6
        s_, c = F.surf(); debris(c, 5, .25, 300, 837); c.translate(785, 1690); c.rotate(1.75); c.scale(1.5, 1.5); S.drill(c, 0, True); s_.flush(); im = F.over(im, s_)          # he has not swept
        if w < 0: o = otto(28 if u < .30 else 29, sticker=True, wink=bl(u, .72)); return put(im, o, 300, z, 1, 1 + .014 * math.sin(u * 9), .02 * math.sin(u * 4.5), -6)
        o = otto(19, sticker=True) if w < .24 else once("cow2", lambda: S.dusty(*S.cower(*S.otto(30, sticker=True)))) if w < .5 else otto(29 if b2 >= 0 else 1, sticker=True, dust=True, wink=bl(w, 1.0)); dy = -6 + (54 if w < .5 else 54 * max(0, 1 - (w - .5) / .1)) * (w >= .24)
        put(im, o, 300, z, *(take(w, -.08) if w < .24 else (1, 1) if w < .5 else take(b2, .07) if b2 >= 0 else take(w - .5, .09, 6, 14)), dy=dy); s_, c = F.surf(); debris(c, w, .25, 300, 837, 60); debris(c, b2, .25, 300, 837, 90) if b2 >= 0 else None
        for j, (x, a_) in enumerate(((585, .95), (520, 1.22), (610, 1.5))):          # the ceiling is not done: a crumb, and another
            q = w - a_
            if 0 < q < .85: S.chunk(c, x + 30 * q * (j - 1), 250 + 2300 * q * q, (15, 11, 18)[j], j + 3, 5, 5 * q)
        s_.flush(); im = shake(shake(F.over(im, s_), w, 26, 6), b2, 34, 5); q = 1 + .06 * ease((w - .85) / 1.3); return cv2.warpAffine(im, np.float32([[q, 0, (1 - q) * 300], [0, q, (1 - q) * 1350]]), (W, H), flags=cv2.INTER_LINEAR) if q > 1 else im


def at(t): n, a = [(n, a) for n, a in CUTS if t >= a - 1e-6][-1]; return n, t - a


# ---- sound
def sound():
    N = int(DUR * SR); rng = np.random.default_rng(5); fx, vo = np.zeros(N), np.zeros(N); tt = lambda d: np.arange(int(d * SR)) / SR; lp = lambda x, n: np.convolve(x, np.ones(n) / n, mode="same"); db = lambda x, v: x / (np.sqrt(np.mean(x ** 2)) + 1e-9) * 10 ** (v / 20)
    def add(b, x, t, g=1.0): i = int(t * SR); n = min(len(x), N - i); b[i:i + n] += x[:n] * g; b[:len(x) - n] += x[n:] * g
    thud = lambda f=70, d=.5: (np.sin(2 * np.pi * np.cumsum(f * (1 + .8 * np.exp(-tt(d) * 40))) / SR) + .5 * lp(rng.standard_normal(int(d * SR)), 20) * 3) * np.exp(-tt(d) * 9)
    beep = lambda f, d: np.sin(2 * np.pi * f * tt(d)) * np.minimum(1, tt(d) / .005) * np.minimum(1, (d - tt(d)) / .02); clink = lambda f: sum(np.sin(2 * np.pi * f * m * tt(.25)) * np.exp(-tt(.25) * e) for m, e in ((1, 28), (2.3, 40), (3.9, 60)))
    wh = lambda d, v=-30: db(lp(rng.standard_normal(int(d * SR)), 12) * np.sin(np.pi * tt(d) / d) ** 2, v); clap = lambda: (rng.standard_normal(int(.09 * SR)) - lp(rng.standard_normal(int(.09 * SR)), 5)) * np.exp(-tt(.09) * 60)
    sys.path.insert(0, os.path.join(HERE, "../../ruby-tv")); import ruby_tv_hero_sound_v1 as S1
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
    [add(fx, beep(620 + 90 * i, .05), AT["1c"] + .29 + i / 15, .022) for i in range(5)]; add(fx, beep(1568, .3), AT["1c"] + .50, .05)          # the floors, the ding
    a = AT["2"]; add(fx, wh(.35), a); [add(fx, thud(95, .12), a + .10 + .13 * i, .08) for i in range(5)]; add(fx, S1.chime(), AT["2e"] + .17, .05); add(fx, wh(.2, -34), AT["2f"])
    a = AT["3"]; add(fx, wh(.3), a); add(fx, beep(330, .12), a + NOB, .05); add(fx, beep(247, .22), a + NOB + .14, .05)
    add(fx, clap(), AT["5"] + .33, .20); add(fx, beep(1320, .08), AT["5"] + .36, .03)
    a = AT["6"]; add(fx, wh(.22), a + .68); add(fx, thud(58, .6), a + .88, .50); [add(fx, clink(f), a + 1.0 + .05 * i, .03) for i, f in enumerate((1900, 2300))]; add(fx, wh(.3, -36), AT["6b"] + .33)
    add(fx, lp(thud(50, .8), 30), AT["11"] + .36, .45)
    a = AT["12"] + AGAIN; add(fx, lp(thud(50, .8), 30), a, .60); add(fx, clap(), a, .30); add(fx, db(lp(rng.standard_normal(int(.3 * SR)), 30) * np.exp(-tt(.3) * 5), -28), a + .02)
    for n, h, g in (("7a", .42, 1.0), ("11", .36, 1.1)): a = AT[n] + h; add(fx, wh(.18), a - .17); add(fx, thud(130, .25), a, .38 * g); add(fx, clap(), a, .32 * g)
    x = tt(1.0); add(fx, np.sin(2 * np.pi * np.cumsum(520 + 160 * np.sin(2 * np.pi * 5 * x)) / SR) * np.exp(-x * 2.2) * np.minimum(1, x / .02), AT["7z"], .045)          # the dizzy
    a = AT["R"] + RP.HIT; add(fx, wh(.17, -32), a - .17); add(fx, thud(88, .3), a, .42); x = tt(.22); n_ = rng.standard_normal(len(x)); add(fx, db((n_ - lp(n_, 5)) * np.exp(-x * 16), -31), a + .13)          # the bundle lands; the paper gives
    a = AT["8a"]; add(fx, clap(), a + .54, .07); add(fx, beep(1047, .10), a + .60, .06); add(fx, beep(1568, .22), a + .70, .06)
    add(fx, S1.chime(), AT["8b"], .04)
    a = AT["12c"]; add(fx, lp(thud(44, 1.0), 60), a, 1.0); x = tt(.8); add(fx, db(lp(rng.standard_normal(len(x)), 40) * np.exp(-x * 4), -30), a + .08); [add(fx, clink(f), a + .1 + .09 * i, .025) for i, f in enumerate((2900, 3300, 2700, 3100))]
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", THEME, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout; m = np.frombuffer(raw, np.float32).astype(float); n1 = lambda x: x / np.sqrt(np.mean(x ** 2)); q = n1(m[12 * SR:20 * SR]); g = n1(m[4 * SR:12 * SR]); t = np.arange(N) / SR; I = np.arange(N); d = lambda v: 10 ** (v / 20); on = lambda t0, t1: np.clip((t - t0) / .04, 0, 1) * np.clip((t1 - t) / .04, 0, 1); duck = np.ones(N); fd = np.ones(N)
    for n, t0 in SAY.items():
        v, r = V[n]; v = np.interp(np.arange(int(len(v) * SR / r)) / SR, np.arange(len(v)) / r, v); add(vo, db(v, -23 if n == "2t_tv" else -20), t0); i, j = int((t0 - .06) * SR), int((t0 + len(v) / SR + .1) * SR); duck[i:j] = d(-7); fd[i:j] = .5
    mus = q[I % len(q)] * d(-26) * (on(.0, AT["2t"] + .10) + on(AT["2f"], AT["3"] + NOB - .03) + on(AT["4"], AT["6"] + .86) + on(AT["7z"] + .1, AT["8b"]) + on(AT["12a"], AT["11"] + .34) + on(AT["12"] + 1.8, AT["12"] + AGAIN)) + g[I % len(g)] * d(-27) * on(AT["8b"], AT["12a"])
    return vo + mus * lp(duck, 2400) + fx * lp(fd, 1200) + db(lp(rng.standard_normal(N), 30), -58)


if __name__ == "__main__":
    fd = os.environ.get("E05_FRAMES")
    if fd:
        os.makedirs(fd, exist_ok=True); a, b = map(int, os.environ.get("E05_ONLY", "0:%d" % (DUR * TF)).split(":")); st = int(os.environ.get("E05_STEP", 1))
        for i in range(a, b, st): n, u = at(i / TF); im = draw(n, u, i / TF); cv2.imwrite("%s/%04d.png" % (fd, i), im if MASTER else cv2.resize(im, (720, 1280), interpolation=cv2.INTER_AREA), [cv2.IMWRITE_PNG_COMPRESSION, 1])
        sys.exit()
    sf.write("/tmp/e2/e05mix.wav", sound().astype(np.float32), SR); m = subprocess.run("ffmpeg -hide_banner -i /tmp/e2/e05mix.wav -af loudnorm=I=-15.5:TP=-1.7:LRA=11:print_format=json -f null -".split(), capture_output=True, text=True).stderr; j = json.loads(m[m.rindex("{"):])
    # the limiter hears the film three times over and the middle one is kept: its gain runs through the loop's seam
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-stream_loop", "2", "-i", "/tmp/e2/e05mix.wav", "-af", "volume=%.2fdB,alimiter=limit=0.61:level=disabled:attack=3:release=60" % (-10.0 - float(j["input_i"])), "-c:a", "pcm_f32le", "/tmp/e2/e05x3.wav"], check=True); x3 = sf.read("/tmp/e2/e05x3.wav")[0]; n = int(DUR * SR); sf.write("/tmp/e2/e05lim.wav", x3[n:2 * n].astype(np.float32), SR, subtype="FLOAT")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", str(TF), "-i", os.environ["E05_DRAWN"] + "/%04d.png", "-i", "/tmp/e2/e05lim.wav", "-r", str(FPS), "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-c:v", "libx264", "-crf", "16", "-preset", "slow", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-t", str(DUR), "-movflags", "+faststart", DST], check=True)
