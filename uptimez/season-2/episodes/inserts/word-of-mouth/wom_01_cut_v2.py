"""Word of Mouth #1 "Dr. Otto", rough cut v2: v1 with the plot mended (Tomas 25 Dec 12:09-13:17: "An ad? How much?"; "Fix it by Friday." / "Or I sue."; Otto's own ad comes on, "Don. He buys ads." / "Sell him.") and the audit's pictures (wom_01_fix_v8): motion, voices, effects. 30 fps, a loop.
    RW=/tmp/rw E02_CUT=... python3 wom_01_cut_v2.py [out.mp4 | sheet f f f ... | sound]"""
import sys; ARGS = sys.argv[1:]; sys.argv = sys.argv[:1]
import os, json, math, subprocess, cv2, numpy as np, soundfile as sf, scipy.signal as sg
import wom_01_board_v6 as B
S, K, E, A, F, C = B.S, B.K, B.E, B.A, B.F, B.F; W, HH, FPS, SR = 1080, 1920, 30, 48000; H = A.H; S2 = E.S2
sys.path.insert(0, os.path.join(S2, "episodes", "02-risen")); import e02_lips as LP
import wom_01_board_v4 as D4, wom_01_fix_v8 as X, wom_01_end_v7 as Y, wom_01_alive as V
LIPS = json.load(open(os.path.join(H, "voices01", "lips.json"))); PH = F.PH
ez = lambda u: (lambda q: q * q * (3 - 2 * q))(min(1., max(0., u))); eo = lambda u: 1 - (1 - min(1., max(0., u))) ** 3
ring = lambda g, hz=2.2, tau=6.: math.exp(-g / tau) * math.cos(2 * math.pi * hz * g / 30) if g >= 0 else 0.


def L(n):
    a, sr = sf.read(os.path.join(H, "voices01", n + ".wav")); a = a.astype(np.float32); a = F.up(a, sr) if sr != SR else a; return a / np.sqrt((a[np.abs(a) > .01] ** 2).mean()) * .13


LOOP = os.environ.get("LOOP", "B")      # the seam: A the camera sinks through the floor; B (his idea, 25 Dec 20:59) Mr. Vale looks up at the ad with Ruby and the camera goes into it
VAR = os.environ.get("VAR", "B")      # after his idea (Tomas 25 Dec 16:11): A Ruby asks "New idea?", Vale "Obviously."; B Vale says both (his pick, 17:40)
N_ = dict(teeth="ruby_teeth", new=("ruby_new_idea" if VAR == "A" else "vale_new_idea"), obv="vale_obviously", much="otto_an_ad", chair="vale_empty_chair", life="ruby_changed", need="client_need_that", fix="client_fix_it", sue="client_or_i_sue", life2="ruby_changed", ads="client_he_buys_ads", sell="client_sell_him"); VO = {k: L(n) for k, n in N_.items()}; ln = lambda k: len(VO[k]) / SR
# shot, seconds before the line, line, seconds after
PLAN = [("1a", .74, None, 0), ("1b", 1.0, None, 0), ("1c", .86, None, 0), ("2a", .16, "teeth", .10), *([("2b", .98, None, 0), ("2c", .10, "new", .12), ("2d", .22, "obv", .30)] if VAR == "A" else [("2b", .98, None, 0), ("2c", .02, "new", .20), ("2d", .04, "obv", .30)]), ("3a", .34, "much", .12), ("3b", .16, "chair", .14), ("3c", .92, None, 0), ("4a", 1.67, None, 0), ("4b", 1.1, None, 0), ("4c", .72, None, 0), ("4d", .86, None, 0),
        ("5a", .14, "life", .12), ("5b", .94, None, 0), ("5c", .26, "need", .22), ("6a", 1.32, None, 0), ("6r", .72, None, 0), ("6b", 1.6, None, 0), ("6c1", .48, "fix", .40), ("6c2", .14, "sue", .34), ("6d", .70, "life2", .10), ("6e1", .24, "ads", .16), ("6e2", .08, "sell", .28), ("7a", .92, None, 0), ("7b", 1.36, None, 0), ("7z", .97, None, 0)]
T, L0, N = {}, {}, 0
for n, a, l, z in PLAN:
    d = round((a + (ln(l) if l else 0) + z) * FPS); T[n] = (N, d, l)
    if l: L0[l] = N + round(a * FPS)
    N += d


def shape(l, f):
    t = (f - L0[l]) / FPS; return next((c for a, b, c in LIPS[N_[l]] if a <= t < b), "")
def loud(l, f):
    i = int((f - L0[l]) / FPS * SR); x = VO[l][max(0, i - 800):i + 1600]; return min(1., float(np.sqrt((x ** 2).mean())) / .17) if len(x) else 0.
def said(l, f): return L0[l] - 1 <= f < L0[l] + round(ln(l) * FPS) + 6


LP.MOUTH.update(otto3=(806, 930, 233, 105, 4.6, .82, None), ruby5=(300, 632, 158, 84, 3.9, .66, LP.RED), need=(492, 882, 170, 74, 3.7, .85, None), near=(150, 150, 150, 34, 4.1, .85, None))
_talk = {}; _bits = F.bits
def bits(im, l):
    big = [p[:4] for p in l if not p[4] and p[2] > 1.1]; im = _bits(im, [p for p in l if p[4] or p[2] <= 1.1]); return X.lumps(im, big) if big else im
F.bits = bits
def talk(im, who, code, jaw): return LP.say(im, who, code, round(jaw * 8) / 8) if code else im
def near_talk(im, code, jaw, at=(556, 919), ang=-33.):
    """the mouth of a tilted head: the patch is turned upright, drawn on, turned back."""
    if not code: return im
    R = cv2.getRotationMatrix2D(at, ang, 1); R[:, 2] += (150 - at[0], 150 - at[1]); p = cv2.warpAffine(im, R, (300, 300), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); q = LP.say(p.copy(), "near", code, round(jaw * 8) / 8); m = np.zeros((300, 300), np.float32); cv2.ellipse(m, (150, 158), (92, 72), 0, 0, 360, 1, -1); m = cv2.GaussianBlur(m, (0, 0), 3)
    Q = cv2.invertAffineTransform(R); a = cv2.warpAffine(m, Q, (W, HH))[..., None]; return (im * (1 - a) + cv2.warpAffine(q, Q, (W, HH), flags=cv2.INTER_CUBIC) * a).astype(np.uint8)


# ---- the surgery in layers: the wall, Otto, the patient with the chair and the sheet
def layers(client):
    r = K.room(); back = S.empty(E.OFF)
    if client:
        g = cv2.resize(cv2.imread(os.path.join(E.BACK, "40b_client_B.jpg")), (W, HH), interpolation=cv2.INTER_AREA); g = S.tv(g, r, E.OFF); back = g
    else: g = S.scene("40a_ruby")
    m, line = S.sheet_edge(g if client else r); m[1500:] = 255
    if not client:
        m[1200:, 430:513] = 255; o = np.zeros((HH, W), np.uint8); cv2.fillPoly(o, [np.int32(S.PATIENT["40a_ruby"])], 255); m = np.maximum(m, ((cv2.absdiff(g, S.empty(E.OFF)).max(2) > 14) & (o > 0)).astype(np.uint8) * 255)
    return back, g, cv2.GaussianBlur(m, (3, 3), 0)[..., None] / 255., line


LR, LC = layers(0), layers(1); LR = (X.no_stool(LR[0], 0), X.no_stool(LR[1], 0, 1)) + LR[2:]; LC = (X.no_stool(LC[0], 0), X.no_stool(LC[1], 0)) + LC[2:]; CALM = B.ruby_calm(LR[1]); OT = {k: E.cell(*v) for k, v in dict(grin=("39a_otto_2b_drill_teal", 2), blind=("39a_otto_2", 0), peep=("39a_otto_2", 1), up=("39a_otto_2b_drill_teal", 3)).items()}
def room(lay, cell, at, lean=0., sq=0., front=None, extra=None):
    """Otto turns and squashes about the edge of the sheet."""
    back, g, a, line = lay; o = OT[cell]; h, w = o.shape[:2]; z = .95; px, py = w / 2 - 12, 700; t = math.radians(lean); sx, sy = z * (1 + sq * .6), z * (1 - sq)
    M = np.float32([[sx * math.cos(t), -sy * math.sin(t), 0], [sx * math.sin(t), sy * math.cos(t), 0]]); X, Y = at[0], at[1] + (py - 251) * z; M[0, 2] = X - M[0, 0] * px - M[0, 1] * py; M[1, 2] = Y - M[1, 0] * px - M[1, 1] * py
    c = o.astype(np.float32); al = c[..., 3:] / 255; f = cv2.warpAffine(c[..., :3] * al, M, (W, HH), flags=cv2.INTER_AREA); q = np.clip(cv2.warpAffine(o[..., 3], M, (W, HH)), 0, 255)[..., None] / 255.; im = back * (1 - q) + f
    if extra is not None: im = extra(np.clip(im, 0, 255).astype(np.uint8), M)
    im = (im * (1 - a) + (g if front is None else front) * a).astype(np.uint8); cv2.polylines(im, [line], False, (32, 34, 40), 7, cv2.LINE_AA); return im


CAM = (8, 205, 962)
def cam(im, z=0., sh=0., cx=.42, cy=.42):
    w = CAM[2] - z; return C.crop(im, CAM[0] + z * cx, CAM[1] + z * cy * 16 / 9 + sh, w)
def bub(k, im, text, fc, mo, ch): return F.bubble(k, im, text, tuple(v / 2 for v in fc), tuple(v / 2 for v in mo), tuple(v / 2 for v in ch))


def s1(n, g, d):
    if n == "1a":                                                            # frame 0 is whole: he is cheerful in the dark, she has not smiled yet
        im = room(LR, "grin", (690, 800 - 5 * math.sin(g / 30 * 5)), lean=1.2 * math.sin(g / 30 * 4), front=CALM); return cam(B.dark(im), 14 * g / d)
    if n == "1b":
        u = eo((g - 3) / 7.); at = (690 + 85 * u, 800); lean = (13 * u + 3 * ring(g - 9)) if g >= 3 else 0; im = room(LR, "grin" if g < 3 else "blind", at, lean, .05 * ring(g - 4, 3, 3) if g >= 4 else 0); k = 1.35 - .35 * eo(g / 8.); size = 105 * (1.55 * eo(g / 4.) if g < 4 else 1 + .55 * ring(g - 4, 1.6, 5)) + 5 * math.sin(g * .5)
        q = light(im, k, max(8, size)); q = cv2.convertScaleAbs(q, alpha=1, beta=[120, 70, 30][g]) if g < 3 else q; return cam(q, 14 + 20 * g / d, sh=11 * ring(g, 5, 3))
    u = eo(g / 8.); im = room(LR, "blind" if g < 3 else "peep", (775 - 10 * u, 800), 13 * (1 - u) if g >= 3 else 13, -.045 * ring(g - 4, 2.4, 5) if g >= 4 else 0); return cam(light(im, 1 - .55 * u, 105 - 43 * u + 6 * math.sin(g * .5)), 34 + 10 * g / d)


_l = {}
def light(im, k, size):
    if "d" not in _l: yy, xx = np.mgrid[0:HH, 0:W].astype(np.float32); _l["d"] = np.clip(1 - np.hypot(xx - B.TEETH[0], yy - B.TEETH[1]) / 1250, 0, 1)[..., None] ** 1.6 * np.float32((95, 118, 128))
    return A.sparkle.draw(np.clip(im * (1 - .16 * k) + _l["d"] * k, 0, 255).astype(np.uint8), B.TEETH[0] + 34, B.TEETH[1] - 22, size, .45)


def s2(n, g, d, f):
    if n == "2a":
        c = shape("teeth", f); deg = 2.2 * math.sin(g / 30 * 2.6) - 3 * loud("teeth", f); im = C.ruby("base_blink" if g in (4, 5, 6) else "onair_" + (c or "X"), deg)
        im = A.sparkle.draw(im, 545, 585, 34 + 14 * abs(math.sin(g * .22)), .5); return bub("2a", im, "Everyone's asking about my teeth.", (464, 454, 260), (480, 620), (476, 690)) if said("teeth", f) else im
    if n == "2c" and VAR == "A":
        c = shape("new", f); im = C.ruby("onair_" + (c or "X"), 3 + 2 * math.sin(g / 30 * 5)); return bub("2c", im, "New idea?", (464, 454, 260), (480, 620), (476, 690)) if said("new", f) else im
    own = VAR == "B" or n == "2b"; g0 = g + (T["2b"][1] if n != "2b" else 0) + (T["2c"][1] if n == "2d" else 0); l = {"2c": "new", "2d": "obv"}.get(n); sp = l and said(l, f); c = shape(l, f) if sp else ""; mo = {"A": "open", "O": "open", "E": "mid", "U": "mid", "F": "mid", "C": "mid"}.get(c, "closed")
    if own: k = "b" if g0 < 9 else "s" if g0 < 13 else "b" if g0 < 17 else "i1" if g0 < 19 else "i2" if n != "2d" else "b"; zw = 560 - 34 * ez((g0 - 17) / 18.)
    else: k = "s" if g in (2, 3) else "b"; zw = 500      # "Obviously.": flat, tired that she has to ask; nearer
    if n == "2d" and VAR == "B": k = "s" if g < 2 else "b"
    key = (k, mo if k in ("b", "s") or l else "own")
    if key not in _l:
        b = PH.body.copy()
        if k == "s": b = PH.patch(b, PH.src["shut"], PH.EYES)
        elif k != "b":
            q = F.idea(.5 if k == "i1" else 1.); m = np.zeros((1024, 1024), np.float32); m[225:462, 380:650] = 1; m = cv2.GaussianBlur(m, (15, 15), 0)[..., None]; b[..., :3] = (b[..., :3] * (1 - m) + q[..., :3] * m).astype(np.uint8)
        if key[1] != "own" and not (k[0] == "i" and mo == "closed"): b = PH.patch(b, PH.src[mo] if PH.src[mo] is not None else PH.body, PH.MOUTH)
        _l[key] = F.sit(b, PH.hand, PH.T, x=300, ck=0)
    q = g0 - 17; up = ez(q / 5.) * (1 - ez((g0 - T["2b"][1] - T["2c"][1]) / 6.)) if own else 0; no = ez(g / 5.) if n == "2d" else 0; tap = (g0 if g0 < 15 else g - 26 if n == "2d" and g > 26 else -1); P_ = [([(120, 1440), (120, 1240), (205, 1120), (170, 880), (440, 880), (450, 1000), (520, 1240), (470, 1440)], 40, dict(dy=-9 * up + 3 * no)), ([(175, 880), (430, 880), (430, 1100), (350, 1165), (250, 1165), (170, 1090)], 16, dict(rot=2.6 * up - 3.4 * no + (1.2 * math.sin(g * .9) * loud(l, f) if sp else 0), at=(300, 1170), dy=5 * no * abs(math.sin(math.pi * min(1, g / 14.)))))]
    if tap >= 0: P_ += [(("c", x, 1480, 13, 20), 5, dict(dy=-9 * max(0, math.sin(math.pi * (((tap - 2 * i) % 12) / 5.))) if (tap - 2 * i) % 12 < 5 and tap >= 2 * i else 0)) for i, x in enumerate((134, 104, 73))]
    im = V.move(_l[key], P_); im = F.crop(im, 305 - 514 * zw / 1080, 1026 - 550 * zw / 1080 + (7 * ring(g0 - 17, 3, 4) if own and g0 >= 17 else 0) - 3 * (loud(l, f) if sp else 0), zw)
    return bub(n, im, "New idea?" if l == "new" else "Obviously.", (512, 590, 250), (512, 770), (512, 870)) if sp else im


# ---- the counter
RM3 = A.zoom(cv2.resize(cv2.imread(os.path.join(A.DENT, "gemini", "27b_front_room.jpg")), (W, HH), interpolation=cv2.INTER_AREA), 0, 800, 620, 1.4); V3 = F.P.who("vale"); VM = {"closed": V3[0], "mid": PH.patch(V3[0], PH.src["mid"], PH.MOUTH) if PH.src.get("mid") is not None else PH.patch(V3[0], PH.src["open"], PH.MOUTH), "open": PH.patch(V3[0], PH.src["open"], PH.MOUTH)}
OTT, OTP = F.P.who("otto_talk"), F.P.who("otto_price"); TOOTH = cv2.resize(cv2.imread(os.path.join(A.DENT, "props", "tooth_model.png"), -1), None, fx=1.2, fy=1.2, interpolation=cv2.INTER_CUBIC); _3 = {}
OE, OSK = (725, 897), (158, 198, 244)
def counter(vm, shut, ot, tx, vy=0., oy=0., ta=0.):
    k = (vm, shut, ot)
    if k not in _3:
        b = PH.patch(VM[vm], PH.src["shut"], PH.EYES) if shut else VM[vm]; t = OTP if ot else OTT; _3[k] = (b, t)
    b, t = _3[k]; y, z = 1430, 1.34; im = A.put(RM3.copy(), b, z, 512, V3[2], (282, y + 4 + vy)); im = A.put(im, t[0], z, 512, t[2], (803, y + 4 + oy)); im = A.counter(im, y); im = A.put(im, V3[1], z, 512, V3[2], (282, y + 4)); im = A.put(im, t[1], z, 512, t[2], (803, y + 4)); q = TOOTH
    if ta: h, w = q.shape[:2]; p = np.pad(q, ((60, 0), (80, 80), (0, 0))); q = cv2.warpAffine(p, cv2.getRotationMatrix2D((w / 2 + 80, h + 60), ta, 1), (w + 160, h + 60))
    return A.put(im, q, .62, q.shape[1] / 2, q.shape[0], (tx, y + 190))


def s3(n, g, d, f):
    if n == "3a":                                                             # "An ad?": he starts, a hop
        c = shape("much", f); q = f - L0["much"]; hop = -30 * math.sin(math.pi * min(1, max(0, (q + 1) / 7.))) - 6 * ring(q - 6, 2.4, 4) * (q >= 6) - 5 * loud("much", f) * said("much", f); im = counter("closed", 6 <= g < 9, 0, 556, oy=hop); LP.MOUTH["otto3"] = (806, 930 + hop, 233, 105, 4.6, .82, None); im = talk(im, "otto3", c or "M", .75 + .4 * loud("much", f)); LP.MOUTH["otto3"] = (806, 930, 233, 105, 4.6, .82, None); return bub("3a", im, "An ad? How much?", (803, 850, 260), (800, 990), (800, 1068)) if said("much", f) else im
    if n == "3b":
        c = shape("chair", f) if said("chair", f) else ""; m = {"": "closed", "M": "closed", "A": "open", "O": "open"}.get(c, "mid"); im = talk(counter(m, 0, 0, 556, vy=-5 * loud("chair", f)), "otto3", "M", 1); lk = ez((g - 9) / 4.) * (1 - ez((g - 50) / 4.)); im = V.pupils(im, [(x, 819) for x in OE], -13 * lk, 0) if not (7 <= g < 10 or 48 <= g < 51) else V.blink(im, [(x, 819) for x in OE], OSK); return bub("3b", im, "Less than an empty chair.", (282, 850, 260), (312, 1000), (342, 1090)) if said("chair", f) else im
    u = ez((g - 6) / 11.); im = counter("closed", 19 <= g < 22, 1, 556 - 252 * u, oy=-6 * ring(g - 1, 2, 5), ta=9 * math.sin(math.pi * u) - 5 * ring(g - 17, 3, 4) * (g >= 17)); return A.sparkle.draw(im, 356, 1395, 70 * math.sin(math.pi * min(1, max(0, (g - 18) / 9.))) + 1, .45) if 18 < g < 27 else im


# ---- the bagel
CH = [cv2.imread(os.path.join(S2, "kiosk-pay-library", "client_chew", "chew_%02d.png" % (i + 1)))[..., :3] for i in range(16)]; CA, CB = B.g("39b_client_crack_A"), B.g("39b_client_crack_B"); SALE = os.path.join(S2, "runway", "reusable", "bagel-sale"); sys.path.insert(0, SALE); import bagel_sale_mend as BS; _c = cv2.VideoCapture(os.path.join(SALE, "bagel_sale.webm")); KIOSK = [_c.read()[1] for _ in range(97)]; rr = np.random.default_rng(2); CR = [(rr.uniform(-1, 1), rr.uniform(.5, 1.3), rr.uniform(5, 13), rr.uniform(0, 1)) for _ in range(26)]
_st = np.zeros((HH, W, 3), np.uint8) + np.uint8((1, 2, 3)); _s = A.star(_st, 540, 960); STAR = np.dstack([_s, (np.abs(_s.astype(int) - (1, 2, 3)).max(2) > 2).astype(np.uint8) * 255])
def s4(n, g, d):
    if n == "4a": return BS.push(KIOSK[min(96, 8 + int(g * 1.28))], ez((g - 6) / 20.))      # he takes it and never pays
    if n == "4b": z = 60 * ez(g / d); return F.crop(A.zoom(CH[(g // 2 * 2) * 16 // 30 % 16], 0, 130, 900), z / 2, z * .55, W - z)
    if n == "4c":
        im = A.zoom(CA, 0, 130, 900); s = .74 * (eo((g + 1) / 3.) * 1.1 if g < 3 else 1 + .1 * ring(g - 3, 3, 4)); im = A.put(im, STAR, s, 540, 960, (262, 440)); t = g / 30.

        def fn(c):
            for a, v, r, p in CR:
                x, y = 330 + a * 620 * t * v, 660 - 700 * v * t + 1500 * t * t
                if y < 1900: c.arc(x, y, r, 0, 7); c.set_source_rgb(.90, .66, .28); c.fill_preserve(); c.set_source_rgb(.13, .09, .09); c.set_line_width(3.5); c.stroke()
        return F.crop(A.ink(im, fn), 0, 20 * ring(g, 6, 3), W)
    lk = ez((g - 6) / 4.); im0 = V.blink(CB, [(410, 565), (533, 573)], (104, 158, 236)) if 4 <= g < 7 else CB; im0 = V.pupils(im0, [(421, 573), (517, 583)], -11 * lk, 10 * lk) if not 4 <= g < 7 else im0; im0 = V.move(im0, [([(330, 330), (420, 270), (720, 280), (780, 560), (740, 720), (640, 830), (420, 830), (320, 700)], 34, dict(rot=-3.2 * lk, at=(520, 860))), (("c", 285, 722, 42, 42), 10, dict(rot=9 * math.sin(g * .8) * math.exp(-g / 12.), at=(280, 760)))])
    z = 40 * ez(g / d); im = A.zoom(im0, 60 + z * .3, 300 + z * .5, 700 - z); u = (g - 9) / 10.; return A.sparkle.draw(im, 372, 560, 60 * math.sin(math.pi * u), .45) if 0 < u < 1 else im


W5 = B.show(); G5 = {k: B.g("39c_" + k) for k in ("1_scream", "2_both_hands", "3_teeth", "4_one_eye", "5_hope")}
for _k in G5: G5[_k] = G5[_k].copy(); G5[_k][:40] = G5[_k][41:42]                   # the old set's crooked lower edge at the top of these pictures
W5C = W5.copy(); W5C[:888] = np.clip(W5[902, 60].astype(np.float32) * np.linspace(1.05, 1., 888)[:, None, None], 0, 255).astype(np.uint8)      # a clean wall above the chair
cv2.line(W5C, (352, 1756), (394, 1812), tuple(int(v) for v in W5C[1780, 345]), 9, cv2.LINE_AA); cv2.line(W5C, (338, 1824), (388, 1852), tuple(int(v) for v in W5C[1850, 320]), 9, cv2.LINE_AA)      # a stray red line under the chair
_Z5 = np.float32([[1.24, 0, 540 - 541 * 1.24], [0, 1.24, 566 - 486 * 1.24]]); _P5 = cv2.warpAffine(W5C, cv2.invertAffineTransform(_Z5), (W, HH), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE)
def office_tv(src):
    """5a: the season's own hanging set, whole, with its frame (Tomas, 25 Dec 18:13), as in 6d; src: the show picture with the mouth on it."""
    pic = cv2.resize(src[250:872, 0:1080], (1080, 608), interpolation=cv2.INTER_AREA); t = cv2.warpAffine(F.V.s2_tv.on_plate(_P5.copy(), pic, hang=True), _Z5, (W, HH), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); im = W5C.copy(); im[:884] = t[:884]; return im


def s5(n, g, d, f):
    if n == "5a":
        z = 56 * ez(g / d); im = office_tv(talk(W5, "ruby5", shape("life", f), .8 + .35 * loud("life", f))); th = max(0, math.sin(g * .42)) ** 3; lk = ez((g - 14) / 5.); jo = ring(g - 32, 3, 4) * (g >= 32)
        im = V.move(im, [([(370, 930), (720, 930), (740, 1200), (640, 1310), (330, 1330), (340, 1180)], 30, dict(rot=.9 * math.sin(g * 1.9) + 2.4 * lk - 2.5 * jo, at=(550, 1330), dy=-6 * jo)), (("c", 470, 1200, 62, 70), 22, dict(k=1 + .13 * th, at=(480, 1200))), ([(250, 1330), (830, 1300), (850, 1500), (240, 1520)], 50, dict(dy=-5 * jo + 1.5 * math.sin(g * 1.9)))]); return F.crop(im, z / 2, z * .55, W - z)
    if n == "5b":
        k = "2_both_hands" if g < 4 else "1_scream" if g < 17 else "2_both_hands" if g < 22 else "4_one_eye"; j = 9 * math.sin(g * 2.4) * math.exp(-(g - 4) / 9.) if 4 <= g < 17 else 0; z = 36 * eo((g - 4) / 4.) * (1 - ez((g - 15) / 6.)) if g >= 4 else 0; return F.crop(G5[k], z / 2 + j, z * .6 + (15 if k[0] == "1" else 0) * 0, W - z)
    im = talk(G5["5_hope" if g >= 3 else "4_one_eye"], "need", shape("need", f) if said("need", f) else "", .75 + .4 * loud("need", f)); th = max(0, math.sin(g * .42)) ** 3; ln_ = ez((g - 4) / 7.); q = loud("need", f) if said("need", f) else 0
    im = V.move(im, [([(180, 330), (760, 330), (770, 800), (640, 980), (400, 1060), (130, 1050), (120, 740)], 44, dict(k=1 + .05 * ln_, at=(500, 1010), dy=12 * ln_ + 5 * q, rot=-1.8 * ln_)), (("c", 335, 830, 78, 84), 26, dict(k=1 + .10 * th, at=(340, 830)))]); z = 26 * ez(g / d); im = F.crop(im, z / 2, z * .5, W - z); return bub("5c", im, "I need that.", (540, 760, 300), (548, 905), (548, 985)) if said("need", f) else im


# ---- from his mouth
_c = cv2.VideoCapture(E.MOUTH); POV = [_c.read()[1] for _ in range(80)]; _m = cv2.imread(os.path.join(os.path.dirname(E.MOUTH), "mouth_client.png"), -1); MA = _m[..., 3:].astype(np.float32) / 255
def s6a(n, g, d):
    if n == "6a": return F.crop(POV[min(79, 18 + g)], 0, 0, W)
    u = eo(g / 5.); im = F.crop(POV[70], 3 + 5 * (g % 2 * 2 - 1) + 20 * u, 14 + 4 * ((g // 2) % 2 * 2 - 1) + 30 * u, W - 44 * u); im = (im * (1 - MA) + np.roll(_m[..., :3], int(2 * math.sin(g * 2.8)), 0) * MA).astype(np.uint8); return D4.word(im, "DR" + "R" * min(5, 1 + g // 2), 120 + 3 * (g % 3), 520 + 4 * (g % 2), 210, -.08, (.95, .93, .88))


# x, rest y, size, start angle, delay; the first ones hit him, the sheet and the floor
FALLS = [(205, 985, 2.4, .2, 4), (420, 1205, 1.8, 2.2, 7), (640, 1240, 1.5, 1.0, 9), (120, 1690, 2.1, 2.8, 8), (505, 1700, 2.6, 1.4, 11), (330, 1640, 1.4, .6, 13), (880, 1255, 1.3, 2.0, 12), (60, 1500, 1.5, .9, 15)]; UPS = 14
def piece(q, x, y1, k, a):
    """falls from above the frame, one small bounce, rests."""
    v = -80 + 5.2 * q * q
    if v < y1: return (x, v, k, a + q * .22, 0)
    t = math.sqrt((y1 + 80) / 5.2); b = q - t; return (x + 5 * min(8, b), y1 - max(0, 34 * math.sin(math.pi * b / 8.)) if b < 8 else y1, k, a + t * .22 + .04 * min(8, b), 0)


def ceiling(g):
    sh = 7 * (g % 2 * 2 - 1) if g < UPS + 6 else 0; up = g >= UPS; dst = eo((g - 4) / 12.) * (1 - .55 * ez((g - 22) / 26.))

    def chip(im, M):                                                          # one chip sticks to his mirror; he never notices
        q = g - 17
        if q < 0: return im
        x, y = M @ np.float32([452, 184, 1]); return F.bits(im, [(x + max(0, 5 - q) * -60, y - max(0, 5 - q) * 70, 1.15, .5 + max(0, 5 - q) * .5, 0)])
    im = room(LC, "up" if up else "grin", (790 if up else 740, 800 + (sh * .5 if not up else 0)), lean=(4 * ring(g - UPS, 2, 6) if up else sh * .15), extra=chip if up else None)
    im = E.dust(im, [(250 + 105 * math.sin(k * 2.1), -60 + k * 44 + 9 * max(0, g - 4), 62 + 9 * (k % 4), .6 * dst) for k in range(26)] + [(200 + 70 * k, 1010 + 40 * (k % 2), 60 + 2.5 * g, .5 * dst * (g > 16)) for k in range(6)]); return F.bits(im, [piece(g - q, x, y, k, a) for x, y, k, a, q in FALLS if g >= q]), sh


_n = {}; REST = [p + (0,) for p in X.REST]
def near(phone, lid=0., look=0.):
    key = (phone, round(lid, 2), round(look, 1))
    if key not in _n: im = X.near(phone, None); im = X.cold(im, key[1]) if lid else im; _n[key] = Y.look(im, 17 * key[2], -13 * key[2]) if look else im
    return _n[key]
CLOSE = {"6c1": ("fix", "Fix it by Friday."), "6c2": ("sue", "Or I sue."), "6e1": ("ads", "Don. He buys ads."), "6e2": ("sell", "Sell him.")}
def s6(n, g, d, f):
    if n == "6b":
        im, sh = ceiling(g); return cam(im, 30 * ez((g - 22) / 20.), sh=sh + 14 * ring(g - 12, 5, 4) * (g >= 12), cx=.3)
    if n == "6d": return tv(g, d)
    l, text = CLOSE[n]; lid = {"6c2": .42 * min(1, (g + 1) / 4.), "6e1": .42 if g < 2 else 0}.get(n, 0); look = min(1., max(0., (g - 2) / 3.)) if n == "6e1" else max(0., 1 - (g + 1) / 3.) if n == "6e2" else 0
    im = near(n[1] == "e", lid, look); im = near_talk(im, shape(l, f) if said(l, f) else "", .7 + .35 * loud(l, f)); R = list(REST)
    if n == "6c1":
        k = math.exp(-g / 14.); im = E.dust(im, [(250, 520 + 2 * g, 85, .7 * k), (420, 470 + 3 * g, 70, .6 * k), (700, 300 + 9 * g, 130, .6 * k), (930, 900 + 6 * g, 110, .5 * k)], 18)
        if g < 40: R += [(x, y + 26 * g, .5, g * .3 + x, 0) for x, y in ((180, 200), (760, -80), (560, 420), (980, 260))]
        q = g - (d - 13)                                                      # the silence between his two lines: one more piece, on the head, and off
        if q >= 0: y = -60 + 21 * q * q if q < 5 else 465 - 30 * (q - 5) + 5 * (q - 5) ** 2; R.append((470 if q < 5 else 470 + 17 * (q - 5), y, 1.5, q * .4, 0))
    if n == "6c2" and g < 14: q = g + 8; R.append((470 + 17 * q, 465 - 30 * q + 5 * q * q, 1.5, (q + 5) * .4, 0))
    g0 = {"6c2": T["6c1"][1], "6e2": T["6e1"][1]}.get(n, 0); full = T[n[:2] + "1"][1] + T[n[:2] + "2"][1]; z = 34 * ez((g + g0) / full); im = bits(im, [p for p in R if p[1] < 1980]); age = f - T["6b"][0]; sw = 3.0 * math.exp(-age / 150.) * math.sin(age * .16); P_ = [([(385, 330), (560, 215), (840, 170), (1000, 120), (1040, 330), (985, 440), (850, 492), (560, 494), (410, 440)], 14, dict(rot=sw, at=(930, 170)))]
    if n[1] == "e":
        a_ = -3.0 * ez((g - 3) / 7.) if n == "6e1" else -3.0 + 4.2 * ez(g / 6.); q = loud(l, f) if said(l, f) else 0; P_.append(([(30, 760), (120, 520), (330, 440), (500, 500), (640, 590), (790, 620), (860, 760), (760, 900), (700, 1050), (560, 1130), (420, 1150), (180, 1080), (90, 930)], 40, dict(rot=a_ + 1.4 * q, at=(560, 1160), dy=-7 * q)))
    im = F.crop(V.move(im, P_), z * .3, z * .7, W - z); return bub(n, im, text, (430, 800, 300), (560, 915), (600, 1090)) if said(l, f) else im


_tv = {}; OT6 = [None]
def tv(g, d):
    """a late lump hits the set: it flickers and comes on by itself, with OTTO'S AD; the real Otto stands under it with the same smile."""
    HIT = 7; ZT = 1.24; on = g in (HIT + 3, HIT + 4, HIT + 8) or g >= HIT + 11; f = T["6d"][0] + g; key = "base"
    if key not in _tv: _tv[key] = A.zoom(S.empty(), 176, 520, 140, 6); OT6[0] = Y.dusty(E.cell("39a_otto_2b_drill_teal", 2))
    if on: pic = cv2.resize(talk(W5, "ruby5", shape("life2", f) if said("life2", f) else "", .8 + .35 * loud("life2", f))[250:872, 0:1080], (1080, 608), interpolation=cv2.INTER_AREA)
    im = F.V.s2_tv.on_plate(_tv[key], pic if on else E.OFF, hang=True); im = cv2.warpAffine(im, np.float32([[ZT, 0, 540 - 541 * ZT], [0, ZT, 600 - 486 * ZT]]), (W, HH), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    a = 2.6 * ring(g - HIT, 2.4, 9) if g >= HIT else 0; im = cv2.warpAffine(im, cv2.getRotationMatrix2D((540, 0), a, 1), (W, HH), borderMode=cv2.BORDER_REPLICATE) if abs(a) > .02 else im
    if on and g < HIT + 14: im = cv2.convertScaleAbs(im, alpha=1.12, beta=8)
    dy = 10 * ring(g - HIT, 3, 4) * (g >= HIT) - 6 * abs(math.sin(g * .16)) * (g > 20); o = OT6[0]; im = A.put(im, o, 1.72, o.shape[1] / 2 - 12, 0, (540, 985 + dy))
    if g > HIT + 24: u = (g - HIT - 24) / 12.; im = A.sparkle.draw(im, 640, 1640 + dy, 80 * math.sin(math.pi * min(1, u)) if u < 1 else 1, .45) if u < 1 else im
    y = -60 + 7.0 * g * g; q = g - HIT; im = E.dust(im, [(420, 290 + 5 * max(0, q), 60 + 6 * max(0, q), .7 * math.exp(-q / 9.) if q >= 0 else 0)])
    P = [(420, y, 3.0, g * .3, 0)] if g < HIT else [(420 - 26 * q, 270 - 34 * q + 5.2 * q * q, 3.0, 2 + q * .35, 0)] + [(430 + s_ * 30 * q, 270 - v * q + 4.6 * q * q, k, q * .5, 0) for s_, v, k in ((.9, 38, .8), (1.7, 26, .6), (-.8, 48, .5), (2.4, 34, .45))]
    return bits(im, [p for p in P if p[1] < 1960] + [(625, 1146 + dy, 3.4, .3, 0), (472, 1287 + dy, 1.9, .5, 0), (365, 1790 + dy, 2.4, 2.0, 0)])


# ---- the seam (Tomas, 25 Dec 20:56): the light goes and the camera sinks through Mr. Vale's floor, which is Otto's ceiling, and stops on picture 0
SLAB, _sl = 330, []
def slab(top, bot):
    """floor, boards, concrete with a crack, plaster; in the dark. top, bot: the rows it has to meet."""
    im = np.zeros((SLAB, W, 3), np.uint8); im[:] = np.median(top, 0); ink = (30, 20, 16); R = np.random.default_rng(11)
    cv2.rectangle(im, (0, 34), (W, 92), (70, 74, 88), -1); [cv2.line(im, (x, 40), (x, 92), ink, 5) for x in (130, 405, 640, 930)]; cv2.rectangle(im, (0, 92), (W, 268), (92, 80, 74), -1)
    for _ in range(46): x, y, q = int(R.integers(0, W)), int(R.integers(112, 250)), int(R.integers(5, 15)); cv2.ellipse(im, (x, y), (q, int(q * .7)), float(R.integers(0, 180)), 0, 360, (112, 100, 94) if _ % 2 else (74, 62, 56), -1, cv2.LINE_AA)
    cv2.rectangle(im, (0, 268), (W, SLAB), tuple(int(v) for v in np.median(bot, 0)), -1); C_ = np.int32([(690, 34), (672, 96), (712, 140), (676, 196), (708, 240), (690, 268), (704, 304)]); cv2.polylines(im, [C_], False, ink, 9, cv2.LINE_AA); cv2.polylines(im, [np.int32([(712, 140), (770, 170), (790, 214)])], False, ink, 6, cv2.LINE_AA)
    for y in (34, 92, 268): cv2.line(im, (0, y), (W, y), ink, 8)
    return im


def sink(g, d, up):
    """up: Mr. Vale's room at this moment. The last step lands on picture 0."""
    if not _sl: z = s1("1a", 0, T["1a"][1])[..., :3]; _sl.extend([z, slab(B.dark(up)[-6:].reshape(-1, 3), z[:6].reshape(-1, 3))])
    k = min(1., (g + 1) / 5.); a = cv2.addWeighted(B.dark(up), k, up, 1 - k, 0); full = np.vstack([a, _sl[1], _sl[0]]); H_ = HH + SLAB; u = lambda q: (lambda x: x ** 3 * (10 - 15 * x + 6 * x * x))(min(1., max(0., q / (d - 3)))); y, v = H_ * u(g - 2), H_ * (u(g - 1) - u(g - 3)) / 2; im = full[int(round(y)): int(round(y)) + HH]; b = int(v * .3) // 2 * 2 + 1
    if v > 60: rr_ = np.random.default_rng(3); im = im.copy(); [cv2.circle(im, (int(690 + dx), int(HH + 300 + dy + 26 * g - y)), int(q), (150, 140, 132), -1, cv2.LINE_AA) for dx, dy, q in zip(rr_.uniform(-90, 90, 14), rr_.uniform(-60, 900, 14), rr_.uniform(4, 12, 14))]
    return cv2.blur(im, (1, b)) if b > 1 else im.copy()


# ---- the seam B: into the ad on his screen; the ad's next picture is picture 0
SCR = (160, 272, 762, 430); _ad = {}
def on_screen(im, pic): x, y, w, h = SCR; im = im.copy(); im[y:y + h, x:x + w] = cv2.resize(pic[..., :3], (w, h), interpolation=cv2.INTER_AREA); return im
def the_ad(tw=0.):
    """Ruby and Otto, as on the two other screens; tw: her smile flashes."""
    if "a" not in _ad: _ad["a"] = cv2.resize(W5[250:872, 0:1080, :3], (1080, 608), interpolation=cv2.INTER_AREA)
    return A.sparkle.draw(_ad["a"].copy(), 330, 372, 210 * tw, .45) if tw > .03 else _ad["a"]


def dive(im, g, d):
    """im: his room, uncropped. The ad cuts to Otto's surgery, an upright picture between its own blurred sides; the camera goes in until it is picture 0."""
    if "c" not in _ad:
        z = s1("1a", 0, T["1a"][1])[..., :3]; bl = cv2.GaussianBlur(cv2.resize(z[420:1028], (540, 304), interpolation=cv2.INTER_AREA), (0, 0), 14); c = cv2.resize((bl * .8).astype(np.uint8), (3416, 1920), interpolation=cv2.INTER_LINEAR); c[:, 1168:2248] = z; cv2.rectangle(c, (1168, -20), (2247, 1940), (22, 12, 10), 0)
        _ad["c"] = [cv2.resize(c, None, fx=1 / q, fy=1 / q, interpolation=cv2.INTER_AREA) if q > 1 else c for q in (1, 2, 4)]
    x, y, w, h = SCR; t = h / 1920.; X1, Y1, W1 = x + w / 2 - 540 * t, y, 1080 * t; u = min(1., max(0., (g - 4) / (d - 4.))); u = u ** 3 * (10 - 15 * u + 6 * u * u); w0 = UPC[2]; ww = w0 * (W1 / w0) ** u; f = (ww - W1) / (w0 - W1); xx, yy = X1 + (UPC[0] - X1) * f, Y1 + (UPC[1] - Y1) * f; k = W / ww
    o = cv2.warpAffine(im, np.float32([[k, 0, -xx * k], [0, k, -yy * k]]), (W, HH), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); q = t * k; i = 2 if q < .3 else 1 if q < .6 else 0; L_ = _ad["c"][i]; p = q * (1, 2, 4)[i]; M_ = np.float32([[p, 0, (x + w / 2 - 1708 * t - xx) * k], [0, p, (y - yy) * k]]); c = cv2.warpAffine(L_, M_, (W, HH), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    a = [int(round(v)) for v in ((x - xx) * k, (y - yy) * k, (x + w - xx) * k, (y + h - yy) * k)]; a = [max(0, a[0]), max(0, a[1]), min(W, a[2]), min(HH, a[3])]; o[a[1]:a[3], a[0]:a[2]] = c[a[1]:a[3], a[0]:a[2]]; return o


# ---- one floor up
FL = [F.flat[0], F.BLINK]; WINK = FL[0].copy(); _w = np.zeros((1024, 1024), np.float32); _w[300:372, 516:636] = 1; _w = cv2.GaussianBlur(_w, (9, 9), 0)[..., None]; WINK[..., :3] = (WINK[..., :3] * (1 - _w) + F.BLINK[..., :3] * _w).astype(np.uint8); UPC = (108, 118, 972); _7 = {}
def s7(n, g, d):
    TH, FLASH = 7, 16
    if n == "7z": g += T["7b"][1]
    wink = LOOP == "A" and n != "7a" and g >= FLASH + 3; up_ = LOOP == "B" and n != "7a" and g >= 17; key = "u2" if up_ and g >= 19 else "u1" if up_ else "w" if wink else "b" if n == "7a" and 8 <= g < 11 else "f"
    if key[0] == "u" and key not in _7: b = F.flat[0].copy(); i_ = F.idea(.5 if key == "u1" else 1.); m = np.zeros((1024, 1024), np.float32); m[225:462, 380:650] = 1; m = cv2.GaussianBlur(m, (15, 15), 0)[..., None]; b[..., :3] = (b[..., :3] * (1 - m) + i_[..., :3] * m).astype(np.uint8); _7[key] = F.sit(b, F.flat[1], F.flat[2], ck=0)
    if key not in _7: _7[key] = F.sit({"w": WINK, "b": FL[1], "f": FL[0]}[key], F.flat[1], F.flat[2], ck=0)
    im = _7[key]
    if LOOP == "B": tw = 0. if n == "7a" else math.sin(math.pi * min(1., max(0., (g - 22) / 13.))); im = on_screen(im, the_ad(tw))
    T0 = A.TOOTH0; hum = n == "7a"; j = 6 * (g % 2 * 2 - 1) if hum else 5 * ring(g - TH, 3, 4) if g >= TH else 0; q = np.pad(T0, ((40, 0), (60, 60), (0, 0))); h, w = q.shape[:2]; q = cv2.warpAffine(q, cv2.getRotationMatrix2D((w / 2, h), j * .5, 1), (w, h)); im = A.put(im, q, .52, w / 2, h, (690 + (j * .5 if hum else 0), F.E + 40))
    if not hum:
        y = F.PY; L_ = [(F.PX, -40 + (y + 40) * (g / TH) ** 2, F.BIG, g * .5, 0)] if g < TH else [(F.PX, y + (5 if g < TH + 2 else 0), F.BIG, 3., 0)]; u = (g - TH) / 18.
        if 0 <= u < 1: L_ += [(F.PX + (.15 + abs(p[0])) * 190 * u ** .5, y - 30 - (1 + p[1]) * 85 * u ** .5, 34 * (1 - u) + 8, .62 * (1 - u), 1) for p in F.PUFF]
        im = F.bits(im, L_); q = 17 * ring(g - TH, 2.6, 4.5) if g >= TH else 0; im = V.move(im, [(("c", F.PX - 30, F.PY + 45, 95, 90), 45, dict(dy=q)), (("c", F.PX - 130, F.PY - 120, 130, 150), 30, dict(rot=-.28 * q, at=(F.PX - 130, F.PY + 20)))])
    if n == "7z" and LOOP == "B": return dive(im, g - T["7b"][1], d)
    im = F.crop(im, UPC[0], UPC[1] + (4 * (g % 2) if hum else 10 * ring(g - TH, 5, 3) * (g >= TH)), UPC[2])
    if hum: return D4.word(im, "drrr", 700 + 4 * (g % 2), 1130, 130, -.05, (.95, .93, .88))
    if n == "7z": return sink(g - T["7b"][1], d, im)
    if g >= FLASH and LOOP == "A":
        k = eo((g - FLASH) / 4.); s = 230 * k * (1 + .16 * math.sin((g - FLASH) * .45)); _ = 0
        if "gl" not in _7: yy, xx = np.mgrid[0:HH, 0:W].astype(np.float32); _7["gl"] = np.exp(-((xx - 836) ** 2 + (yy - 758) ** 2) / 2 / 330 ** 2)[..., None] * np.float32((70, 92, 105))
        im = np.clip(im + _7["gl"] * k, 0, 255).astype(np.uint8)
        im = A.sparkle.draw(im, 836, 758, max(6, s), .45)
    return im


A.TOOTH0 = cv2.imread(os.path.join(A.DENT, "props", "tooth_model.png"), -1); 
def frame(f):
    n = next(k for k in T if T[k][0] <= f < T[k][0] + T[k][1]); t0, d, _ = T[n]; g = f - t0
    if n == "6b": return s6(n, g, d, f)
    return s1(n, g, d) if n[0] == "1" else s2(n, g, d, f) if n[0] == "2" else s3(n, g, d, f) if n[0] == "3" else s4(n, g, d) if n[0] == "4" else s5(n, g, d, f) if n[0] == "5" else s6a(n, g, d) if n in ("6a", "6r") else s6(n, g, d, f) if n[0] == "6" else s7(n, g, d)


# ------------------------------------------------------------------ sound
def music(p, dur, start=0.):
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(start), "-t", str(dur), "-i", p, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout; return np.frombuffer(r, np.float32).copy()


def mix():
    a = np.zeros(int(N / FPS * SR) + 2 * SR, np.float32); r = np.random.default_rng(7); tt = lambda d: np.arange(int(d * SR)) / SR; bp = lambda x, lo, hi: sg.sosfilt(sg.butter(2, (lo, hi), "band", fs=SR, output="sos"), x).astype(np.float32); nz = lambda x: r.normal(0, 1, len(x)); T0 = lambda k: T[k][0]

    def at(f, x, g=1.):
        i = int(f / FPS * SR); a[i:i + len(x)] += g * x[: len(a) - i]
    a += bp(nz(a), 60, 420) * .0035
    for l in L0: at(L0[l], bp(VO[l], 200, 7000) if l in ("life", "life2") else VO[l])
    def ting(f, g, base=2093): x = tt(1.2); at(f, (np.sin(2 * np.pi * base * x) + .5 * np.sin(2 * np.pi * base * 1.5 * x) + .25 * np.sin(2 * np.pi * base * 2.01 * x)) * np.exp(-x * 5), g)
    def thud(f, g, p=95): y = tt(.28); at(f, np.sin(2 * np.pi * p * y * np.exp(-y * 3)) * np.exp(-y * 18) + .5 * bp(nz(y), 300, 3000) * np.exp(-y * 28), g)
    def swoosh(f, d, g, lo=500, hi=3500): x = tt(d); at(f, bp(nz(x), lo, hi) * np.sin(np.pi * x / d) ** 2, g)
    def crumble(f, d, g): y = tt(d); at(f, bp(nz(y) * (r.random(len(y)) > .985), 900, 7000) * np.exp(-y * 2.5 / d), g)
    ting(T0("1b"), .12); x = tt(.5); at(T0("1b"), np.sin(2 * np.pi * (500 * x + 900 * x * x)) * np.exp(-x * 7), .05); swoosh(T0("1b") + 3, .25, .10); ting(T0("1c") + 6, .035, 2637); swoosh(T0("1c") + 3, .2, .05)
    ting(T0("2a") + 2, .03, 2637); ting(T0("2b") + 17, .075, 1568); swoosh(T0("3c") + 6, .38, .10, 300, 1800); thud(T0("3c") + 17, .10, 160); ting(T0("3c") + 19, .045)
    x = tt(T["4a"][1] / FPS + T["4b"][1] / FPS); at(T0("4a"), bp(nz(x), 250, 1200) * (.7 + .3 * np.sin(2 * np.pi * .7 * x)) * np.minimum(1, x * 6), .012)                                  # people at the kiosk
    swoosh(T0("4a") + 8, .22, .07, 400, 2200)
    x = tt(.05)
    for k in (3, 10, 18, 25): at(T0("4b") + k, bp(nz(x), 700, 4000) * np.exp(-x * 70), .20)
    x = tt(.30); at(T0("4c"), bp(nz(x), 1200, 8000) * np.exp(-x * 45) * 1.4 + np.sin(2 * np.pi * 180 * x) * np.exp(-x * 30), .55); crumble(T0("4c") + 3, .6, .5); ting(T0("4d") + 10, .05, 2349)
    th = music(os.path.join(S2, "music-bank", "ruby", "good-morning-ruby-theme-a.mp3"), 3.2)
    if len(th): d = T["5a"][1] / FPS; m = th[: int(d * SR)] * np.minimum(1, np.arange(int(d * SR)) / 1500.); at(T0("5a"), bp(m, 200, 6000), .16)
    x = tt(.46); e = np.minimum(1, x * 30) * np.exp(-np.maximum(0, x - .3) * 14); at(T0("5b") + 4, bp(sg.sawtooth(2 * np.pi * np.cumsum(330 - 120 * x + 14 * np.sin(2 * np.pi * 7 * x)) / SR), 400, 3200) * e, .10); [at(T0("5b") + 4 + 4 * i, bp(nz(tt(.05)), 2500, 9000) * np.exp(-tt(.05) * 60), .14) for i in range(3)]      # a cartoon yelp, not a voice
    ting(T0("6a") + 5, .04, 2637); swoosh(T0("6a") + 18, .20, .12); swoosh(T0("6a") + 25, .16, .10, 800, 5000); thud(T0("6a") + 31, .16, 240)
    d = (T["6r"][1] + UPS + 5) / FPS; x = tt(d); fr = 330 + 60 * np.sin(2 * np.pi * 5 * x) + 110 * (x > T["6r"][1] / FPS); ph = np.cumsum(fr) / SR; at(T0("6r"), bp(sg.sawtooth(2 * np.pi * ph) + .5 * sg.sawtooth(2 * np.pi * 7.02 * ph), 300, 7000) * np.minimum(1, x * 8) * np.minimum(1, (d - x) * 12), .085)
    for x_, y_, k, a_, q in FALLS: thud(T0("6b") + q + math.sqrt((y_ + 80) / 5.2), .16 * k, 120 - 14 * k)
    y = tt(1.1); at(T0("6b") + 3, bp(nz(y), 50, 260) * np.sin(np.pi * np.minimum(1, y / 1.1)), .16); crumble(T0("6b") + 8, 1.4, .8); crumble(T0("6c1"), .9, .3); thud(T0("6c2") - 8, .22, 230); ting(T0("6d") + 33, .045, 2349); ting(T0("6b") + 22, .05, 1760)
    thud(T0("6d") + 7, .55, 130); crumble(T0("6d") + 8, .7, .5); x = tt(.09); [at(T0("6d") + q, bp(nz(x), 1500, 9000) * np.exp(-x * 30), .10) for q in (10, 15, 18)]
    if len(th): d = (T["6d"][1] - 18) / FPS; m = np.r_[th, th][: int(d * SR)]; m = m * np.minimum(1, (len(m) - np.arange(len(m))) / (.4 * SR)); at(T0("6d") + 18, bp(m, 250, 5000), .11)
    y = tt(T["7a"][1] / FPS); ph = np.cumsum(330 + 60 * np.sin(2 * np.pi * 5 * y)) / SR; at(T0("7a"), bp(sg.sawtooth(2 * np.pi * ph), 80, 420) * np.minimum(1, y * 8), .12); [at(T0("7a") + 2 * i, bp(nz(tt(.03)), 1800, 6000) * np.exp(-tt(.03) * 150), .10) for i in range(T["7a"][1] // 2)]      # through the floor; the tooth rattles
    thud(T0("7b") + 7, .5); crumble(T0("7b") + 8, .7, .4); ting(T0("7b") + (16 if LOOP == "A" else 22), .10)
    if LOOP == "A": swoosh(T0("7z") + 2, .85, .16, 120, 900); thud(T0("7z") + 1, .10, 70)
    else:
        swoosh(T0("7z") + 6, .80, .14, 200, 2200); d = (T["7b"][1] + 14) / FPS                                   # the ad's tune, small, from his set; it goes under as the camera enters
        if len(th): m = np.r_[th, th][: int(d * SR)]; at(T0("7b"), bp(m * np.minimum(1, (len(m) - np.arange(len(m))) / (.5 * SR)), 350, 4000), .05)
    x = tt(.5); at(T0("7z") + 17, bp(sg.sawtooth(2 * np.pi * np.cumsum(300 + 30 * np.sin(2 * np.pi * 5 * x)) / SR), 200, 2500) * np.sin(np.pi * x / .5) ** 2, .012); e = int(N / FPS * SR); t_ = a[e:].copy(); a = a[:e].copy(); a[:len(t_)] += t_[:e]; return a      # what still rings at the end goes on under the beginning


if __name__ == "__main__":
    if ARGS[:1] == ["sheet"]:
        G = []
        for q in ARGS[1:]: f = int(q); i = cv2.resize(frame(f)[..., :3], (270, 480), interpolation=cv2.INTER_AREA); cv2.putText(i, str(f), (6, 24), 0, .7, (0, 0, 255), 2); G.append(i)
        G += [np.full_like(G[0], 255)] * (-len(G) % 8); cv2.imwrite("/tmp/sheet.png", np.vstack([np.hstack(G[k:k + 8]) for k in range(0, len(G), 8)])); print({k: v[:2] for k, v in T.items()}, N, round(N / FPS, 2)); sys.exit()
    w = "/tmp/wom01.wav"; sf.write(w, mix(), SR); out = ARGS[0] if ARGS else os.path.join(H, "board", "wom_01_cut_v2.mp4")
    if out == "sound": sys.exit()
    f0, f1 = (T[ARGS[1]][0], sum(T[ARGS[2]][:2])) if len(ARGS) == 3 else (0, N)      # out.mp4 2a 3b: only these shots
    if f1 - f0 < N: a = mix(); sf.write(w, a[int(f0 / FPS * SR): int(f1 / FPS * SR)], SR)
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920", "-r", "30", "-i", "-", "-i", w, "-af", "volume=9dB,alimiter=limit=0.5:attack=2:release=60:level=false,loudnorm=I=-15:TP=-3:LRA=11,aresample=48000", "-vf", "scale=%s:flags=area:out_color_matrix=bt709:out_range=tv" % ("1080:1920" if os.environ.get("FULL") else "720:1280"), "-c:v", "libx264", "-preset", "medium", "-crf", "16" if os.environ.get("FULL") else "18", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    for f in range(f0, f1): p.stdin.write(np.ascontiguousarray(frame(f)[..., 2::-1]).tobytes())
    p.stdin.close(); p.wait(); print(f1 - f0, "frames of", N, round(N / FPS, 2), "s")
