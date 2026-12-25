"""Word of Mouth "Be My Guest", rough cut v2 (24 Dec 11:34, after the outside audit of v1: the monocle at 0:00.4 and a wink through it, closer studio shots, no cut ON AIR sign, Don's own close shot at $12,600, Father's face in steps, a shorter opening). Finished pictures only, no credits. Poses change on a cut; inside a shot Don leans and nods on his words (his cut-out sheared from the table up), his mouth and eyes are drawn on him.
    RW=/tmp/rw E02_CUT=... python3 wom_guest_cut_v2.py [out.mp4 | sheet | test | sound]"""
import os, sys, json, math, subprocess
ARGS = sys.argv[1:]; sys.argv = sys.argv[:1]; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import cv2, numpy as np, soundfile as sf, scipy.signal as sg, wom_don_podcast_board_v9 as Z
S, E, B1, B3, C0, INK, paint, txt = Z.S, Z.E, Z.B1, Z.B3, Z.C0, Z.INK, Z.paint, Z.S.txt; PH, P, V, RL = B1.PH, B1.P, S.V, S.RL; W, HH, FPS, SR = 1080, 1920, 30, 48000; LO = B3.AD.B.lips_on if hasattr(B3.AD, "B") else B3.AD.lips_on; T0 = B1.T
VD = os.path.join(H, "voices_guest"); J = json.load(open(VD + "/lips.json")); VO = {k: sf.read("%s/%s.wav" % (VD, k))[0].astype(np.float32) for k in J}; ln = lambda k: len(VO[k]) / SR; e3 = lambda u: (lambda q: q * q * (3 - 2 * q))(min(1., max(0., u)))

# ---- the times (frames): name, [(silence before, line)], tail
SH = [("flip", [], 27), ("need", [(3, "need")], 3), ("ben", [(3, "found")], 7), ("guest", [(2, "guest")], 11), ("call", [(4, "ruby"), (2, "hundred"), (2, "mmhm")], 3), ("tell", [(9, "tell")], 2), ("finds", [(3, "finds")], 5), ("mont", [], 57), ("twelve", [(4, "twelve")], 3), ("smear", [], 32), ("gasp", [], 17), ("paying", [(3, "paying")], 5), ("who", [(4, "who")], 3), ("think", [], 21), ("dad", [(2, "dad")], 7), ("what", [(5, "what")], 1), ("another", [(2, "another")], 15), ("silence", [(4, "silence")], 2), ("double", [(6, "double")], 14), ("fee", [], 54)]
T, L0, N = {}, {}, 0
for n, ls, tail in SH:
    t = N
    for p, k in ls: t += p; L0[k] = t; t += round(ln(k) * FPS)
    T[n] = (N, t + tail - N); N = t + tail
on = lambda k, f, tail=5: L0[k] - 1 <= f < L0[k] + round(ln(k) * FPS) + tail; shape = lambda k, f: next((c for a, b, c in J[k]["lips"] if a <= (f - L0[k]) / FPS < b), ""); wd = lambda k: [L0[k] + round(x * FPS) for x in J[k]["words"]]
def loud(k, f):
    i = int((f - L0[k]) / FPS * SR); x = VO[k][max(0, i - 800):i + 1600]; return min(1., float(np.sqrt((x ** 2).mean())) / .16) if 0 <= i < len(VO[k]) else 0.


hit = lambda f, ts, n=6.: max([math.exp(-(f - t) / n * 2.2) * min(1, (f - t + 1) / 2.) for t in ts if 0 <= f - t < 3 * n] or [0.])                    # an accent: two frames in, then it settles
# ---- the two at the table, as living cells
_w = E.who; DYN = {}
def who(n):
    return DYN["v"] if n == "@v" else DYN["d"] if n == "don_@d" else _w(n)


B1.who = P.who = who
def sway(b, lean, sq):
    """from the table line up: lean px at the head, sq = how much shorter; the waist never leaves the table."""
    if abs(lean) < .4 and abs(sq) < .002: return b
    k = lean / 480.; return cv2.warpAffine(b, np.float32([[1, -k, k * T0], [0, 1 - sq, sq * T0]]), (b.shape[1], b.shape[0]), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)


def halflid(b):
    """Vale's lids half way: the painted lid's own colour comes down over the eye, with its line."""
    lid = np.median(b[300:312, 446:466, :3].reshape(-1, 3), 0)[::-1] / 255.; full = np.zeros((HH, W, 3), np.uint8); full[:1024, :1024] = b[..., :3]

    def fn(c):
        for x, y, r_ in ((456, 324, 31), (567, 321, 31)): c.save(); c.arc(x, y, r_, 0, 7); c.clip(); c.rectangle(x - 40, y - 40, 80, 53); c.set_source_rgb(*lid); c.fill(); c.move_to(x - 40, y + 13); c.line_to(x + 40, y + 13); c.set_source_rgb(.13, .08, .06); c.set_line_width(7); c.stroke(); c.restore(); c.arc(x, y, r_, 0, 7); c.set_source_rgb(.13, .08, .06); c.set_line_width(5); c.stroke()
    o = b.copy(); o[..., :3] = paint(full, fn)[:1024, :1024]; return o


_vc = {}
def vale(pose="vale", m="", shut=0, smk=0, face=0, lean=0., sq=0.):
    k = (pose, m, shut, smk, face)
    if k not in _vc:
        b, h, t = E.sly(pose, face) if face else _w(pose); b = b.copy()
        if m: b = PH.patch(b, _w("vale_" + m)[0], PH.MOUTH)
        if not m and not smk and pose == "vale_phone": b = PH.patch(b, PH.src["closed"], PH.MOUTH)                     # he listens with his mouth shut
        if smk: b = PH.patch(b, C0.SMIRK[smk], (440, 384, 592, 466))
        if shut == 1: b = PH.patch(b, PH.src["shut"], PH.EYES)
        if shut == 2: b = halflid(b)
        _vc[k] = (b, h, t)
    b, h, t = _vc[k]; DYN["v"] = (sway(b, lean, sq - breath(0)), h, t)


vm = lambda c: {"": "", "M": "", "A": "open", "O": "open"}.get(c, "mid")
#        mouth x, y, w, h    eyes (x, y, r)                       the headset's capsule starts at
DM = {"calm": ((517, 504, 158, 104), ((437, 389, 42), (575, 397, 46)), (580, 512)), "point": ((530, 483, 142, 88), ((446, 377, 43), (585, 375, 45)), (606, 474)), "worry": ((505, 495, 90, 44), ((445, 371, 43), (582, 393, 46)), (572, 505)), "shock": ((500, 498, 80, 52), ((441, 372, 42), (578, 395, 46)), (570, 500))}
_dc, _br = {}, {}
def bare(pose, im):
    """his face without the painted mouth, corners and creases included."""
    if pose not in _br:
        (mx, my, mw, mh), _, cap = DM[pose]; x0, x1, y0, y1 = mx - mw // 2 - 16, mx + mw // 2 + 16, my - mh // 2 - 14, my + mh // 2 + 18; z = im[y0:y1, x0:x1]; sk = np.median(z[:8].reshape(-1, 3), 0); m = (np.abs(z.astype(int) - sk).max(2) > 22).astype(np.uint8); cx, cy = cap[0] - x0 + 4, cap[1] - y0 - 2; m[max(0, cy):, max(0, cx):] = 0; m = cv2.dilate(m, np.ones((9, 9), np.uint8)); m[max(0, cy):, max(0, cx):] = 0; el = np.zeros_like(m); cv2.ellipse(el, (mx - x0, my - y0), (mw // 2 + 14, mh // 2 + 9), 0, 0, 360, 1, -1); m = cv2.GaussianBlur((m & el).astype(np.float32), (0, 0), 1.2)[..., None]; o = im.copy(); o[y0:y1, x0:x1] = (z * (1 - m) + sk * m).astype(np.uint8); _br[pose] = o
    return _br[pose].copy()


def don(pose, c="", shut=0, ring=0, wink=0, pup=13, look=None, lean=0., sq=0., pop=0):
    k = (pose, c, shut, ring, look, pop, wink, pup)
    if k not in _dc:
        b, h, t = _w("don_" + pose); b = b.copy(); im = b[..., :3].copy(); (mx, my, mw, mh), ey, cap = DM[pose]; sk = np.median(im[my + 34 if pose != "worry" else my - 40:my + 44 if pose != "worry" else my - 28, mx - 90:mx - 70].reshape(-1, 3), 0)
        if c: im = LO(bare(pose, im), mx, my + {"calm": 8, "point": 4}.get(pose, 0), 6, 6, {"U": 3.7, "O": 3.9, "A": 4.5}.get(c, 4.3) * (.8 if pose == "shock" else 1), c, sk, None, .84); im[cap[1]:, cap[0]:] = b[cap[1]:, cap[0]:, :3]

        def fn(q):
            for i, (x, y, r) in enumerate(ey):
                if look:
                    q.arc(x, y, r - 5, 0, 7); q.set_source_rgb(1, 1, 1); q.fill(); q.arc(x + look[0], y + look[1], pup, 0, 7); q.set_source_rgb(.09, .05, .05); q.fill()
                if shut == 2 and not (ring and i == 0):
                    q.save(); q.arc(x, y, r - 1, 0, 7); q.clip(); q.rectangle(x - r, y - r, 2 * r, r + 2); q.set_source_rgb(*(sk[::-1] / 255.)); q.fill(); q.move_to(x - r, y + 2); q.line_to(x + r, y + 2); q.set_source_rgb(.10, .06, .06); q.set_line_width(7); q.stroke(); q.restore()
                elif (shut and not (ring and i == 0)) or (wink and i == 0):
                    q.arc(x, y, r + 3, 0, 7); q.set_source_rgb(*(sk[::-1] / 255.)); q.fill(); q.move_to(x - r, y + 3); q.curve_to(x - r * .4, y + r * .62, x + r * .4, y + r * .62, x + r, y + 3); q.set_source_rgb(.10, .06, .06); q.set_line_width(7); q.set_line_cap(1); q.stroke()
        s, su, q = V.surf(); full = np.zeros((HH, W, 3), np.uint8); full[:1024, :1024] = im; full = paint(full, fn); a = b[..., 3].copy(); b[..., :3] = full[:1024, :1024]
        if ring:                                                    # the bagel sits on his eye and goes where his head goes; it may stick out past his ink
            R0 = paint(np.zeros((HH, W, 3), np.uint8), lambda q: Z.ring(q, 443, 376, .15, k=1.10 if pop else 1.)); M0 = paint(np.zeros((HH, W, 3), np.uint8), lambda q: (q.set_fill_rule(1), q.arc(443, 376, Z.RO * (1.10 if pop else 1.), 0, 7), q.close_path(), q.new_sub_path(), q.arc(443, 376, (Z.RI - 1) * (1.10 if pop else 1.), 0, 7), q.close_path(), q.set_source_rgb(1, 1, 1), q.fill())); m = M0[:1024, :1024, :1] / 255.; b[..., :3] = (b[..., :3] * (1 - m) + R0[:1024, :1024] * m).astype(np.uint8); a = np.maximum(a, M0[:1024, :1024, 0])
        b[..., 3] = a; _dc[k] = (b, h, t)
    b, h, t = _dc[k]; DYN["d"] = (sway(b, lean, sq - breath(37)), h, t)


def talk(k, f, pose, **a):
    """he speaks: mouth from the phonemes; on every word a nod and a small push of the raised hand."""
    h_ = hit(f, wd(k)); don(pose, shape(k, f) if on(k, f, 2) else "", lean=a.pop("lean", 0) - 16 * h_, sq=.022 * h_, **a)


blink = lambda g, *at: int(any(q <= g < q + 3 for q in at))
STU = lambda v=1, d=1, dx=0, press=False: S.scene(([("@v", B1.XV, B1.KV)] if v else []) + ([("don_@d", B1.XD + dx, B1.KD)] if d else []), press=press)
def _meter(im, price, hot=False, ray=False, z=1.):
    p = price if isinstance(price, str) else "${:,}".format(price)
    if z == 1.: return B3.meter(im, p, hot, ray)
    m = B3.meter(im, p, hot, False); x0, y0, w, h = 260, 1512, 560, 252; r = cv2.resize(m[y0:y0 + h, x0:x0 + w], None, fx=z, fy=z, interpolation=cv2.INTER_LINEAR); im = B3.meter(im, p, hot, True) if ray else im.copy(); H2, W2 = r.shape[:2]; y, x = y0 + h // 2 - H2 // 2, x0 + w // 2 - W2 // 2; im[y:y + H2, x:x + W2] = r; return im


def meter(im, price, hot=False, ray=False, z=1.):
    o = _meter(im, price, hot, ray, z)
    if ray: o[:1506] = im[:1506]                                    # the rays stay off the hands on the table
    return o


crop = C0.crop; mixc = lambda a, b, u: tuple(p + (q - p) * u for p, q in zip(a, b))
def jolt(im, dx, dy): return cv2.warpAffine(im, np.float32([[1.02, 0, dx - 10.8], [0, 1.02, dy - 19.2]]), (W, HH), borderMode=cv2.BORDER_REPLICATE)


def line(k, im, f, text, fn):
    """fn puts the bubble; it is there while the line is said."""
    return fn(im, text) if on(k, f) else fn(im, None)


ks = lambda n: (lambda im, t: S.ksay("c" + n, im, t) if t else crop(im, *E.KSK)); ps = lambda n, w_, cam: (lambda im, t: S.psay("c" + n, im, t, w_, cam) if t else crop(im, *cam))
# ---- frame 0 and the last frame: Don stands in the same place at the same size
FT = B1.cell("point", *B1.MARK["point"][5]); kk = W / E.KSK[2]; fs = ((B3.XR + FT[0] - 512 - E.KSK[0]) * kk, (B3.KE - (T0 - FT[1]) - E.KSK[1]) * kk); WE = E.KSK[2] * B1.KD; ENDC = (B1.XD + (FT[0] - 512) * B1.KD - fs[0] * WE / W, B1.EP - (T0 - FT[1]) * B1.KD - fs[1] * WE / W, WE)
S.TWO = (40, 529, 920); S.VAL = (0, 588, 660); E.DN = (428, 600, 652)        # everyone 9 % bigger; the ON AIR sign is whole in every shot
S.B2.CARD = paint(np.full((HH, W, 3), (222, 242, 250), np.uint8), lambda c: (c.set_source_rgb(.98, .95, .87), c.paint(), txt(c, "DON", 540, 556, 150, (.07, .42, .44))))[:608]        # his name low on the screen: whole in every crop
# ---- Ruby
YY, XX = np.mgrid[0:1920, 0:1080].astype(np.float32); LIP0 = RL.lipstick(); BL, BX = C0.ART["base_blink"], C0.ART["base_X"]; EYE = cv2.GaussianBlur(cv2.dilate((np.abs(BL.astype(int) - BX).max(2) > 12).astype(np.uint8), np.ones((9, 9), np.uint8)).astype(np.float32), (0, 0), 1.2)[..., None]; EYE[:260] = 0; EYE[470:] = 0
LIPB = (LIP0 * (1 - EYE) + BL * EYE).astype(np.uint8); LM = np.exp(-((XX - 520) / 120) ** 2 - ((YY - 590) / 110) ** 2)
def paints(g, bl=0, amp=1.):
    a = 15 * amp * math.sin(g / 30 * 2 * math.pi * 1.15); return cv2.remap(LIPB if bl else LIP0, XX - a * LM, YY - .22 * abs(a) * LM, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)


SAYS = {"twelve": "Twelve-six.", "hundred": "A hundred a word?"}
SMR, RUBY, RSAY = {}, [], ["Mm-hm."]                                                 # RUBY: v5 puts the Runway take here
def smear(u):
    if u not in SMR: SMR[u] = S.smeared() if u >= 1 else RL.lipstick(u) if u else LIP0
    return SMR[u]


# ---- Father and his television
_tv, _rm = {}, {}; E.LID = 0; _fa = S.FA.copy(); _sk = np.median(_fa[1180:1190, 520:560].reshape(-1, 3), 0)
FSH = paint(_fa, lambda c: [(c.save(), c.translate(x, 1146), c.scale(42, 27), c.arc(0, 0, 1, 0, 7), c.restore(), c.set_source_rgb(*(_sk[::-1] / 255.)), c.fill(), c.move_to(x - 34, 1148), c.curve_to(x - 14, 1162, x + 14, 1162, x + 34, 1148), c.set_source_rgb(*INK), c.set_line_width(7), c.set_line_cap(1), c.stroke()) for x in (481, 597)])
def tv(c, price, up):
    k = (c, price, up)
    if k not in _tv: vale("vale"); don("point", c, lean=-12 * up, sq=.018 * up); _tv[k] = S.tvpic(meter(STU(), price, True))
    return _tv[k]


def room(n, text, code, scr, k, cam, phone=False, brow=0, tvon=True):
    q = (n, text, code, k, brow, E.LID)
    if q not in _rm:
        if len(_rm) > 40: _rm.clear()
        S.FA = FSH if E.LID else _fa
        _rm[q] = E.room("c" + n if text else "none", text, code or ("C" if 0 else None), scr, cam, phone, brow=brow, tv=tvon)
    return _rm[q]


PAY = [L0["paying"] + 0, wd("paying")[1]]
MONT = [(300, 4300), (4300, 8700), (8700, 12400)]
def frame(f):
    n = [k for k in T if T[k][0] <= f < T[k][0] + T[k][1]][0]; t0, d = T[n]; g = f - t0
    if n == "flip":
        P0, LA = 4, 13                                             # the finger presses; the bagel lands
        r = 0 if g < LA else math.exp(-(g - LA) / 5.) * math.cos((g - LA) * .75); vale("vale_press", shut=0); don("point", wink=int(LA + 7 <= g < LA + 11), ring=g >= LA, pop=LA <= g < LA + 2, lean=26 * r, sq=.02 * r, shut=blink(g, LA + 1))
        if g < P0 + 2:
            im = Z.rest2(B3.kiosk("@v", "@d"), 5 if g >= P0 else 0)
        else:
            im = B3.kiosk("@v", "@d"); u = (g - P0 - 1) / float(LA - P0 - 1); im = Z.flight(im, u) if g < LA else im
        im = paint(im, lambda c: Z.pops(c, (g - LA) / 6.)) if LA <= g < LA + 6 else im; j = 7 * math.exp(-(g - LA) / 2.) * (-1) ** g if g >= LA else 0; im = crop(im, *E.KSK); return jolt(im, 0, j) if abs(j) > .8 else im
    if n == "need":
        c = shape("need", f); vale("vale", vm(c), sq=.012 * loud("need", f), shut=blink(g, d - 6)); don("point", ring=1, shut=blink(g, 12)); return line("need", B3.kiosk("@v", "@d"), f, "You need an ad.", ks("n"))
    if n == "ben":
        c = shape("found", f); im = S.N.benny({"": 1, "M": 1, "A": 11, "O": 11, "E": 10}.get(c, 11) if on("found", f, 2) else 1 if g < 6 else 4); im = S.N.bsay("c2", im, "He already found me.") if on("found", f) else im; u = hit(f, wd("found")); return cv2.warpAffine(im, np.float32([[1, 0, 0], [0, 1 + .006 * u, -8 * u]]), (W, HH), borderMode=cv2.BORDER_REPLICATE) if 0 else im
    if n == "guest":
        c = shape("guest", f); done = f >= L0["guest"] + round(ln("guest") * FPS) + 1; vale("vale_welcome", "" if done else vm(c), face=1 if done else 0, lean=12 * e3(g / 6.), sq=.012 * loud("guest", f)); don("point", ring=1, shut=blink(g, 5), lean=-10 * e3((g - 12) / 6.)); return line("guest", B3.kiosk("@v", "@d"), f, "Be my guest.", ks("g"))
    if n == "call":
        k = next((q for q in ("ruby", "hundred") if on(q, f, 2)), None); c = shape(k, f) if k else ""; vale("vale_phone", vm(c), shut=blink(g, 3, 60), lean=8 * e3((f - L0["hundred"]) / 7.) - 8 * e3((f - L0["mmhm"]) / 8.), sq=.012 * (loud(k, f) if k else 0)); cam = (0, 262, 740); im = S.scene([("@v", B1.XV, B1.KV)]); LN = S.LINE
        low = S.psay("c51", im, "Ruby.", "vale", cam) if on("ruby", f, 2) else S.psay("c52", im, SAYS["hundred"], "vale", cam) if on("hundred", f, 4) and f < L0["mmhm"] else crop(im, *cam); m = f - L0["mmhm"]; nod = 0 if RUBY else 22 * math.sin(math.pi * min(1, max(0, m / 9.))) + 14 * math.sin(math.pi * min(1, max(0, (m - 10) / 9.)))
        r = paints(g, blink(g, 24, L0["mmhm"] - t0 + 2)); up = cv2.warpAffine(r, np.float32([[1, 0, 0], [0, 1, -28 + nod]]), (W, HH), borderMode=cv2.BORDER_REPLICATE)[:LN]; a = 0; o = low
        o[:LN] = np.roll(up, -int(a * LN), 0) if a > 0 else up
        if a > 0: o[LN - int(a * LN):LN] = (18, 14, 22)
        o = paint(o, lambda c_: (c_.set_source_rgb(*INK), c_.rectangle(0, LN - 14, W, 28), c_.fill(), c_.set_source_rgb(.98, .95, .87), c_.rectangle(0, LN - 7, W, 14), c_.fill())); return C0.bubble("p7mmc" + RSAY[0][:2], o, RSAY[0], (232, 200, 130), (240, 298), (240, 325)) if on("mmhm", f) else o
    if n == "tell":
        c = shape("tell", f); z = 1. if g > 14 else (.5 + .62 * e3((g - 5) / 4.) if g < 10 else 1.12 - .12 * e3((g - 9) / 4.)); vale("vale_press", vm(c), sq=.012 * loud("tell", f) + .02 * hit(g, [4])); don("calm", shut=blink(g, 20)); im = STU(press=True); im = meter(im, 0, z=z) if g >= 6 else im; return line("tell", im, f, "Tell me everything.", ps("t", "vale", S.TWO))
    if n == "finds":
        w_ = wd("finds"); q = sum(f >= x for x in w_); talk("finds", f, "point"); vale("vale", shut=blink(g, 16), smk=0 if f < w_[2] + 6 else min(2, (f - w_[2] - 4) // 2)); h_ = hit(f, w_, 4.); return line("finds", meter(STU(), 100 * q, ray=q == 3 and f < w_[2] + 12, z=1 + .09 * h_ if h_ > .05 else 1.), f, "UptimeZ finds everyone!", ps("f", "point", S.TWO))
    if n == "mont":                                                 # a minute of Don in two seconds: three jump cuts, a click a word, the wheels run
        i = min(2, g // 19); a, b = MONT[i]; u = (g - 19 * i) / 18.; p = int(round((a + (b - a) * u) / 100.)) * 100; c = "AEOCAUEMAOEC"[(g // 2) % 12]; pose = ("calm", "point", "calm")[i]; h_ = hit(g % 6, [0], 3.); vale(("vale", "vale", "vale_phone")[i], shut=blink(g, 27) if i == 1 else 0, smk=2 if i == 0 else 0); don(pose, c, lean=(-10, -4, 14)[i] - 14 * h_, sq=.02 * h_)
        im = meter(STU(), p, z=1.05 if g % 3 == 0 else 1.); return crop(im, *(S.TWO, (60, 555, 900), S.TWO)[i])
    if n == "twelve":
        c = shape("twelve", f); vale("vale_phone", vm(c), lean=6 * e3(g / 6.), sq=.012 * loud("twelve", f)); don("point", "AEOCAUE"[(g // 2) % 7] if g < 6 else "", shut=blink(g, 18), lean=-6 * hit(g, [0])); return line("twelve", meter(STU(), min(12600, 12400 + 100 * (g // 2)), z=1.05 if g in (2, 4) else 1.), f, SAYS["twelve"], ps("w", "vale", S.TWO))
    if n == "smear":                                                # the eyes stop first; the hand is still painting; then it goes on across her cheek
        if g < 11: return paints(g + 4, 0)
        u = min(1., (g - 10) / 4.); im = smear(u if u < 1 else 1.); 
        if u < 1: im = cv2.blur(im, (15, 3))
        j = 16 * math.exp(-(g - 12) / 2.6) * (-1) ** g if g >= 12 else 0; return jolt(im, -j, .4 * j) if abs(j) > .8 else im
    if n == "gasp":                                                 # he sees the number: up he goes, the pupils shrink, and he hangs there
        r = math.exp(-g / 3.) * math.cos(g * .9); don("shock", "" if g < 2 else "O" if g < 9 else "", look=(6, 0) if g < 3 else (-6 + (g > 10) * 2 * (-1) ** (g // 2), 12), pup=13 if g < 3 else 8, lean=34 * r + 6, sq=-.05 * (1 - e3((g - 9) / 7.)) - .03 * r); im = crop(STU(v=0), *mixc((326, 570, 754), (346, 596, 716), e3(g / 6.))); return jolt(im, 0, 9 * math.exp(-(g - 2) / 2.) * (-1) ** g) if 2 <= g < 6 else im
    if n == "paying":
        w_ = [L0["paying"], wd("paying")[1]]; q = sum(f >= x for x in w_); vale("vale_turned", lean=6 * e3((g - 4) / 6.)); c = shape("paying", f) if on("paying", f, 2) else ""; h_ = hit(f, w_); r = 0; don("shock", c, lean=14 * r - 14 * h_, sq=-.02 * r + .02 * h_, look=(-10, 0) if g > 8 else (-6, 12), pup=10); h2 = hit(f, w_, 4.); return line("paying", meter(STU(), 12600 + 100 * q, True, ray=q == 2, z=1 + .09 * h2 if h2 > .05 else 1.), f, "I'm paying?!", ps("p", "shock", S.TWO))
    if n == "who":
        c = shape("who", f); vale("vale", vm(c), shut=blink(g, 2), lean=0, sq=.012 * loud("who", f)); return line("who", STU(d=0), f, "Who is?", ps("o", "vale", S.VAL))
    if n == "think":
        a = e3((g - 12) / 3.); don("worry", shut=blink(g, 9), look=(round(-20 + 34 * a), round(2 - 22 * a)), lean=-10 + 18 * e3((g - 12) / 6.), sq=.02 * (1 - e3((g - 12) / 6.))); return crop(STU(v=0, dx=B1.DX["worry"]), *mixc((380, 594, 700), (400, 598, 676), e3((g if CAMF[0] is None else CAMF[0] - t0) / 26.)))
    if n == "dad":
        talk("dad", f, "point", lean=10 * math.exp(-g / 4.)); return line("dad", STU(v=0), f, "My dad!", ps("d", "point", E.DN))
    if n in ("what", "another", "silence"):
        k = n; w_ = wd("another"); q = sum(f >= x for x in w_); price = 13200 + (0 if n == "what" else 100 * q if n == "another" else 300)
        if n == "what":
            m = "AECO"[(g // 3) % 4] if g % 24 < 17 else ""; c = shape(k, f) if on(k, f, 1) else ""; key = (m, price, (g // 6) % 2); return room("w", "What am I paying for?" if on(k, f) else None, c or None, tv(*key), key, S.FAR)
        if n == "another":
            c = shape(k, f) if on(k, f, 1) else ""; key = (c, price, int(hit(f, w_) > .4)); done = f - L0[k] - round(ln(k) * FPS); br = 0 if q < 2 else 7 if q < 3 else 11 if done < 1 else 22; E.LID = 1 if 5 <= done < 9 else 0; im = room("a", None, None, tv(*key), key, S.FAR, brow=br); return S.tvline(im, "And another thing!") if on(k, f, 4) else im
        c = shape(k, f) if on(k, f, 1) else ""; return room("s", "How much for silence?" if on(k, f) else None, c or None, S.T2, 0, S.NEAR, True, tvon=False)
    if n == "double":
        c = shape("double", f); e_ = L0["double"] + round(ln("double") * FPS); vale("vale_phone", vm(c), shut=blink(g, 4), smk=0 if f < e_ + 2 else min(3, 1 + (f - e_ - 2) // 2), sq=.012 * loud("double", f)); return line("double", STU(d=0), f, "Double.", ps("b", "vale", S.VAL))
    # fee: the price turns; he presses; everything stops but Don's mouth
    PR = 21; off = g >= PR; c = "AEOCAUEMAOEC"[(g // 3) % 12]; h_ = hit(g % 9, [0], 4.) * (1 - e3((g - 46) / 8.)); vale("vale_press" if g >= PR - 2 else "vale", smk=0 if g < PR + 12 else min(3, 1 + (g - PR - 12) // 3), sq=.02 * hit(g, [PR])); last = g >= d - 7
    if last: vale("vale_press", smk=max(0, 3 - (g - d + 7) // 2))
    don("point", "" if last else c, lean=-14 * h_, sq=.02 * h_, shut=blink(g, 40)); im = S.scene([("@v", B1.XV, B1.KV), ("don_@d", B1.XD, B1.KD)], press=True); z = 1 + .10 * (hit(g, [8], 4.) + hit(g, [PR], 4.)); im = fee(im, "$13,500" if g < 8 else "$27,000" if not off else "PAID", 8 <= g < PR, z if z > 1.004 else 1.); im = offair(im) if off else im; return crop(im, *mixc(S.TWO, ENDC, e3((g - 34) / float(d - 35))))


def fee(im, s, hot, z):
    m = B3.meter(im, s, hot or s == "$13,500"); m = m if s == "$13,500" else paint(m, lambda c: (c.rectangle(290, 1532, 500, 56), c.set_source_rgb(.95, .76, .20), c.fill(), txt(c, "SILENCE FEE", 540, 1579, 52, INK)))
    if z == 1.: return m
    r = cv2.resize(m[1512:1764, 260:820], None, fx=z, fy=z); o = im.copy(); h, w = r.shape[:2]; y, x = 1638 - h // 2, 540 - w // 2; o[y:y + h, x:x + w] = r; return o


offair = lambda im: paint(im, lambda c: (V.rr(c, 426, 704, 228, 78, 14), V.fs(c, (.25, .22, .25), 7), txt(c, "OFF AIR", 540, 760, 48, (.62, .58, .60))))


PRESS, TALK = 21, (1, 20, 1.25, .4)                                # the button; his last sentence: start, frames, speed, level
CAMF, NOW, LIFE = [None], [0], [0.]; QUIET = {}                             # v3: the camera's own frame; the clock and the size of the breath
def breath(ph): return LIFE[0] * .5 * (1 - math.cos(2 * math.pi * (NOW[0] + ph) / 104.))


def mix():
    a = np.zeros(int(N / FPS * SR) + SR, np.float32); r = np.random.default_rng(7); tt = lambda d: np.arange(int(d * SR)) / SR; bp = lambda x, lo, hi: sg.sosfilt(sg.butter(2, (lo, hi), "band", fs=SR, output="sos"), x).astype(np.float32); F = lambda f: int(f / FPS * SR); nz = lambda x: r.normal(0, 1, len(x)); t0 = lambda k: T[k][0]; end = lambda k: sum(T[k])

    def at(f, x, g=1.):
        i = F(f); x = x[:max(0, len(a) - i)]; a[i:i + len(x)] += (g * x).astype(np.float32)

    def click(f, g=.4):
        x = tt(.07); at(f, np.sin(2 * np.pi * 150 * x) * np.exp(-x * 70) + .8 * bp(nz(x), 1200, 6000) * np.exp(-x * 170), g)

    def tick(f, g=.22, hz=1320):                                    # the meter: a wheel falls into place
        x = tt(.10); at(f, (np.sin(2 * np.pi * hz * x) + .4 * np.sin(2 * np.pi * hz * 2.7 * x)) * np.exp(-x * 45) + .9 * bp(nz(x), 2000, 7000) * np.exp(-x * 230), g)

    def bell(f, g=.10, hz=1568):
        x = tt(.9); at(f, (np.sin(2 * np.pi * hz * x) + .5 * np.sin(2 * np.pi * hz * 1.5 * x) + .2 * np.sin(2 * np.pi * hz * 3 * x)) * np.exp(-x * 6), g)
    MU = t0("hello") if "hello" in T else t0("tell")                  # his theme starts with his show
    off = t0("fee") + PRESS; x = np.arange(F(t0("call"))) / SR; b = bp(r.normal(0, 1, len(x)), 80, 700) * .006; b[-2400:] *= np.linspace(1, 0, 2400); at(0, b)                                             # the street at the kiosk
    m = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", os.path.join(H, "..", "..", "..", "location-pack", "vale", "music", "vale_podcast_theme.mp3"), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).copy(); m = np.tile(m, 1 + (F(off - MU) // len(m)))[:F(off - MU)]; m = m / np.sqrt((m ** 2).mean()) * .030
    g = np.ones(len(m), np.float32); thin = bp(m, 350, 3000) * .8; A = lambda f: F(f - MU)
    for k in VO:
        i = A(L0[k] - 2); j = A(L0[k] + ln(k) * FPS + 3); 
        if j > 0: g[max(0, i):max(0, j)] = QUIET.get(k, .5)
    g = np.convolve(g, np.ones(2400) / 2400, "same").astype(np.float32); y = m.copy(); i, j = A(t0("what")), A(end("silence")); y[i:j] = thin[i:j]; i, j = A(t0("smear")), A(end("smear")); y[i:j] = thin[i:j] * .4; y *= g; y[:3000] *= np.linspace(0, 1, 3000); y[-240:] *= np.linspace(1, 0, 240); at(MU, y)     # his theme: full in the studio, thin out of Father's television, and cut dead at OFF AIR
    x = tt(.05); at(4, np.sin(2 * np.pi * 190 * x) * np.exp(-x * 70), .4); x = tt(.32); at(5, bp(nz(x) * np.sin(np.pi * x / .32), 700, 3800) * np.sin(np.pi * x / .32), .28); x = tt(.28); at(5, np.sin(2 * np.pi * (380 + 900 * x) * x) * np.sin(np.pi * x / .28), .10); x = tt(.14); at(13, np.sin(2 * np.pi * 210 * x * np.exp(-x * 5)) * np.exp(-x * 28) + .3 * bp(nz(x), 500, 3000) * np.exp(-x * 60), .75); x = tt(.35); at(14, np.sin(2 * np.pi * (520 + 40 * np.sin(2 * np.pi * 14 * x)) * x) * np.exp(-x * 11), .13)
    x = tt(.16); at(t0("call"), bp(nz(x), 500, 5000) * np.sin(np.pi * x / .16) ** 2, .16); x = tt(.26); at(t0("call") + 1, np.sin(2 * np.pi * 425 * x) * np.minimum(1, np.minimum(x, .26 - x) * 60), .06)
    click(t0("tell") + 4, .6); bell(t0("tell") + 7, .07, 1175); x = tt(.12); at(t0("tell") + 6, np.sin(2 * np.pi * 120 * x) * np.exp(-x * 35), .4)
    for f in wd("finds"): tick(f, .30)
    bell(wd("finds")[2] + 2, .10)
    MD = T["mont"][1]
    for i in range(0, MD, 2): tick(t0("mont") + i, .16 + .001 * i, 1320 + 6 * i)
    c = np.concatenate([VO[k] for k in ("finds", "another", "dad", "finds", "another")]); c = c[:int(len(c) // 1)]; q = sg.resample(c, int(57 / FPS * SR)) if 0 else c[::1]; k = np.arange(0, F(MD)) * 1.9; at(t0("mont"), np.interp(k, np.arange(len(c)), c).astype(np.float32) * np.minimum(1, np.minimum(np.arange(F(MD)), np.arange(F(MD))[::-1]) / 900.), .42)                    # a minute of him, run fast
    tick(t0("twelve") + 2, .22); tick(t0("twelve") + 4, .26); x = tt(.30); at(t0("smear") + 11, bp(nz(x), 1200, 5200) * np.sin(np.pi * np.minimum(1, x / .14)) , .5); x = tt(.5); at(t0("smear") + 13, np.sin(2 * np.pi * (330 - 260 * x) * x) * np.exp(-x * 7), .28)
    x = tt(.22); at(t0("gasp") + 2, bp(nz(x), 500, 3500) * np.sin(np.pi * x / .22) ** 2, .16); bell(t0("gasp") + 2, .08, 932)
    for f in wd("paying"): tick(f + 4, .06)
    bell(L0["paying"] + round(ln("paying") * FPS) + 1, .07, 1245); bell(t0("think") + 13, .05, 2093)
    for f in wd("another"): tick(f, .10)
    tick(t0("fee") + 8, .34); bell(t0("fee") + 9, .11, 1568); bell(t0("fee") + 12, .09, 2093); click(off, .8); x = tt(.35); at(off, np.sin(2 * np.pi * (300 * x - 330 * x * x)) * np.exp(-x * 9), .20)
    y = np.interp(np.arange(F(TALK[1])) * TALK[2], np.arange(len(VO["finds"])), VO["finds"]).astype(np.float32); y[-200:] *= np.linspace(1, 0, 200); at(t0("fee") + TALK[0], y, TALK[3])                                                             # he is still going when the finger falls
    a[F(off) + int(.36 * SR):] = 0
    for k in L0: y = VO[k]; at(L0[k], bp(y, 260, 5200) * 1.1 if k == "another" else y)
    return a[:F(N)]


if __name__ == "__main__":
    print("%.2f s" % (N / FPS), {k: round(v[0] / FPS, 2) for k, v in T.items()}, "end crop", [round(v) for v in ENDC])
    bad = lambda: [(s, k[1]) for s, k in C0.BUB.items() if "c" in s and (k[1] is None or k[1][0] < 18 or k[1][2] > 522 or k[1][3] > 720)]
    if ARGS and ARGS[0] in ("sheet", "test"):
        p = sorted({t + int(d * u) for t, d in T.values() for u in (.05, .45, .9)} | {9, 11, 14, 17, 20, 21, T["smear"][0] + 10, T["smear"][0] + 11, T["smear"][0] + 12, T["smear"][0] + 13, N - 1}) if ARGS[0] == "sheet" else [T["finds"][0] + q for q in range(2, T["finds"][1], 3)] + [T["dad"][0] + q for q in range(0, T["dad"][1], 3)]; Q = []
        for f in p:
            i = cv2.resize(frame(f), (216, 384), interpolation=cv2.INTER_AREA); cv2.putText(i, "%.2f" % (f / FPS), (4, 14), 0, .45, (255, 255, 255), 3); cv2.putText(i, "%.2f" % (f / FPS), (4, 14), 0, .45, (0, 0, 0), 1); Q.append(i)
        Q += [np.full_like(Q[0], 255)] * (-len(Q) % 11); cv2.imwrite("/tmp/rv/guest_%s.png" % ARGS[0], np.vstack([np.hstack(Q[k:k + 11]) for k in range(0, len(Q), 11)])); print("seam", np.abs(frame(N - 1).astype(int) - frame(0)).mean(), "bubbles", bad()); sys.exit()
    w = "/tmp/guest2.wav"; sf.write(w, mix(), SR); out = ARGS[0] if ARGS else "/tmp/Be_My_Guest_juodrastis_v2.mp4"
    if out == "sound": sys.exit()
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1080x1920", "-r", "30", "-i", "-", "-i", w, "-af", "loudnorm=I=-14.5:TP=-1.8:LRA=11,aresample=48000", "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    for f in range(N): p.stdin.write(np.ascontiguousarray(frame(f)).tobytes())
    p.stdin.close(); p.wait(); print("bubbles", bad())
