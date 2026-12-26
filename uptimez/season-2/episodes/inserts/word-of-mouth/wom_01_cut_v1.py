"""Word of Mouth #1 "Dr. Otto", rough cut v1 on board v6 (Tomas, 25 Dec 11:14: "proceed"): motion, voices, effects. 30 fps, a loop.
    RW=/tmp/rw E02_CUT=... python3 wom_01_cut_v1.py [out.mp4 | sheet f f f ... | sound]"""
import sys; ARGS = sys.argv[1:]; sys.argv = sys.argv[:1]
import os, json, math, subprocess, cv2, numpy as np, soundfile as sf, scipy.signal as sg
import wom_01_board_v6 as B
S, K, E, A, F, C = B.S, B.K, B.E, B.A, B.F, B.F; W, HH, FPS, SR = 1080, 1920, 30, 48000; H = A.H; S2 = E.S2
sys.path.insert(0, os.path.join(S2, "episodes", "02-risen")); import e02_lips as LP
import wom_01_board_v4 as D4
LIPS = json.load(open(os.path.join(H, "voices01", "lips.json"))); PH = F.PH
ez = lambda u: (lambda q: q * q * (3 - 2 * q))(min(1., max(0., u))); eo = lambda u: 1 - (1 - min(1., max(0., u))) ** 3
ring = lambda g, hz=2.2, tau=6.: math.exp(-g / tau) * math.cos(2 * math.pi * hz * g / 30) if g >= 0 else 0.


def L(n):
    a, sr = sf.read(os.path.join(H, "voices01", n + ".wav")); a = a.astype(np.float32); a = F.up(a, sr) if sr != SR else a; return a / np.sqrt((a[np.abs(a) > .01] ** 2).mean()) * .13


N_ = dict(teeth="ruby_teeth", much="otto_how_much", chair="vale_empty_chair", life="ruby_changed", need="client_need_that", sue="client_friday_or_i_sue", sell="client_sell_him"); VO = {k: L(n) for k, n in N_.items()}; ln = lambda k: len(VO[k]) / SR
# shot, seconds before the line, line, seconds after
PLAN = [("1a", .74, None, 0), ("1b", 1.0, None, 0), ("1c", .86, None, 0), ("2a", .16, "teeth", .10), ("2b", 1.2, None, 0), ("3a", .34, "much", .12), ("3b", .16, "chair", .14), ("3c", .92, None, 0), ("4a", .9, None, 0), ("4b", 1.1, None, 0), ("4c", .72, None, 0), ("4d", .86, None, 0),
        ("5a", .14, "life", .12), ("5b", .94, None, 0), ("5c", .26, "need", .22), ("6a", 1.32, None, 0), ("6r", .72, None, 0), ("6b", 1.6, None, 0), ("6c", .52, "sue", .26), ("6d", 1.1, None, 0), ("6e", .22, "sell", .34), ("7a", .92, None, 0), ("7b", 1.36, None, 0), ("7z", .20, None, 0)]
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


LP.MOUTH.update(otto3=(812, 905, 212, 96, 4.6, .82, None), ruby5=(300, 632, 158, 84, 3.9, .66, LP.RED), need=(492, 882, 170, 74, 3.7, .85, None), near=(150, 150, 150, 34, 4.1, .85, None))
_talk = {}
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


LR, LC = layers(0), layers(1); CALM = B.ruby_calm(LR[1]); OT = {k: E.cell(*v) for k, v in dict(grin=("39a_otto_2b_drill_teal", 2), blind=("39a_otto_2", 0), peep=("39a_otto_2", 1), up=("39a_otto_2b_drill_teal", 3)).items()}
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
    k = "b" if g < 9 else "s" if g < 13 else "b" if g < 17 else "i1" if g < 19 else "i2" if g < 30 else "sm"; zw = 560 - 34 * ez((g - 17) / 18.)
    if k not in _l:
        b = PH.body.copy()
        if k == "s": b = PH.patch(b, PH.src["shut"], PH.EYES)
        elif k != "b":
            q = F.idea(.5 if k == "i1" else 1.); m = np.zeros((1024, 1024), np.float32); m[225:462, 380:650] = 1; m = cv2.GaussianBlur(m, (15, 15), 0)[..., None]; b[..., :3] = (b[..., :3] * (1 - m) + q[..., :3] * m).astype(np.uint8)
        _l[k] = F.sit(b, PH.hand, PH.T, x=300, ck=0)
    return F.crop(_l[k], 305 - 514 * zw / 1080, 1026 - 550 * zw / 1080 + (7 * ring(g - 17, 3, 4) if g >= 17 else 0), zw)


# ---- the counter
RM3 = A.zoom(cv2.resize(cv2.imread(os.path.join(A.DENT, "gemini", "27b_front_room.jpg")), (W, HH), interpolation=cv2.INTER_AREA), 0, 800, 620, 1.4); V3 = F.P.who("vale"); VM = {"closed": V3[0], "mid": PH.patch(V3[0], PH.src["mid"], PH.MOUTH) if PH.src.get("mid") is not None else PH.patch(V3[0], PH.src["open"], PH.MOUTH), "open": PH.patch(V3[0], PH.src["open"], PH.MOUTH)}
OTT, OTP = F.P.who("otto_talk"), F.P.who("otto_price"); TOOTH = cv2.resize(cv2.imread(os.path.join(A.DENT, "props", "tooth_model.png"), -1), None, fx=1.2, fy=1.2, interpolation=cv2.INTER_CUBIC); _3 = {}
def counter(vm, shut, ot, tx, vy=0., oy=0., ta=0.):
    k = (vm, shut, ot)
    if k not in _3:
        b = PH.patch(VM[vm], PH.src["shut"], PH.EYES) if shut else VM[vm]; t = OTP if ot else OTT; _3[k] = (b, t)
    b, t = _3[k]; y, z = 1360, 1.22; im = A.put(RM3.copy(), b, z, 512, V3[2], (270, y + 4 + vy)); im = A.put(im, t[0], z, 512, t[2], (815, y + 4 + oy)); im = A.counter(im, y); im = A.put(im, V3[1], z, 512, V3[2], (270, y + 4)); im = A.put(im, t[1], z, 512, t[2], (815, y + 4)); q = TOOTH
    if ta: h, w = q.shape[:2]; p = np.pad(q, ((60, 0), (80, 80), (0, 0))); q = cv2.warpAffine(p, cv2.getRotationMatrix2D((w / 2 + 80, h + 60), ta, 1), (w + 160, h + 60))
    return A.put(im, q, .62, q.shape[1] / 2, q.shape[0], (tx, y + 190))


def s3(n, g, d, f):
    if n == "3a":
        c = shape("much", f); im = counter("closed", 6 <= g < 9, 0, 565, oy=-7 * loud("much", f) if said("much", f) else 0); im = talk(im, "otto3", c or "M" if not said("much", f) else c or "M", .75 + .4 * loud("much", f)); return bub("3a", im, "How much?", (815, 850, 260), (800, 960), (800, 1030)) if said("much", f) else im
    if n == "3b":
        c = shape("chair", f) if said("chair", f) else ""; m = {"": "closed", "M": "closed", "A": "open", "O": "open"}.get(c, "mid"); im = talk(counter(m, 0, 0, 565, vy=-5 * loud("chair", f)), "otto3", "M", 1); return bub("3b", im, "Less than an empty chair.", (270, 850, 260), (300, 975), (330, 1060)) if said("chair", f) else im
    u = ez((g - 6) / 11.); im = counter("closed", 19 <= g < 22, 1, 565 - 265 * u, oy=-6 * ring(g - 1, 2, 5), ta=9 * math.sin(math.pi * u) - 5 * ring(g - 17, 3, 4) * (g >= 17)); return A.sparkle.draw(im, 352, 1325, 70 * math.sin(math.pi * min(1, max(0, (g - 18) / 9.))) + 1, .45) if 18 < g < 27 else im


# ---- the bagel
CH = [cv2.imread(os.path.join(S2, "kiosk-pay-library", "client_chew", "chew_%02d.png" % (i + 1)))[..., :3] for i in range(16)]; CA, CB, K4A = B.g("39b_client_crack_A"), B.g("39b_client_crack_B"), E.old("08_4a"); rr = np.random.default_rng(2); CR = [(rr.uniform(-1, 1), rr.uniform(.5, 1.3), rr.uniform(5, 13), rr.uniform(0, 1)) for _ in range(26)]
_st = np.zeros((HH, W, 3), np.uint8) + np.uint8((1, 2, 3)); _s = A.star(_st, 540, 960); STAR = np.dstack([_s, (np.abs(_s.astype(int) - (1, 2, 3)).max(2) > 2).astype(np.uint8) * 255])
def s4(n, g, d):
    if n == "4a": z = 90 * ez(g / d); return F.crop(K4A, z * .15, z * .25, W - z)
    if n == "4b": z = 60 * ez(g / d); return F.crop(A.zoom(CH[(g // 2 * 2) * 16 // 30 % 16], 0, 130, 900), z / 2, z * .55, W - z)
    if n == "4c":
        im = A.zoom(CA, 0, 130, 900); s = .74 * (eo((g + 1) / 3.) * 1.1 if g < 3 else 1 + .1 * ring(g - 3, 3, 4)); im = A.put(im, STAR, s, 540, 960, (262, 440)); t = g / 30.

        def fn(c):
            for a, v, r, p in CR:
                x, y = 330 + a * 620 * t * v, 660 - 700 * v * t + 1500 * t * t
                if y < 1900: c.arc(x, y, r, 0, 7); c.set_source_rgb(.90, .66, .28); c.fill_preserve(); c.set_source_rgb(.13, .09, .09); c.set_line_width(3.5); c.stroke()
        return F.crop(A.ink(im, fn), 0, 20 * ring(g, 6, 3), W)
    z = 40 * ez(g / d); im = A.zoom(CB, 60 + z * .3, 300 + z * .5, 700 - z); u = (g - 9) / 10.; return A.sparkle.draw(im, 372, 560, 60 * math.sin(math.pi * u), .45) if 0 < u < 1 else im


W5 = B.show(); G5 = {k: B.g("39c_" + k) for k in ("1_scream", "2_both_hands", "3_teeth", "4_one_eye", "5_hope")}
def s5(n, g, d, f):
    if n == "5a":
        z = 80 * ez(g / d); im = talk(W5, "ruby5", shape("life", f), .8 + .35 * loud("life", f)); im = im.copy(); x = int(round(2 * math.sin(g * 1.9))); im[960:1860, 200:900] = np.roll(im[960:1860, 200:900], x, 1); return F.crop(im, 0, z * .55, W - z)
    if n == "5b":
        k = "2_both_hands" if g < 4 else "1_scream" if g < 17 else "2_both_hands" if g < 22 else "4_one_eye"; j = 9 * math.sin(g * 2.4) * math.exp(-(g - 4) / 9.) if 4 <= g < 17 else 0; z = 36 * eo((g - 4) / 4.) * (1 - ez((g - 15) / 6.)) if g >= 4 else 0; return F.crop(G5[k], z / 2 + j, z * .6 + (15 if k[0] == "1" else 0) * 0, W - z)
    im = talk(G5["5_hope" if g >= 3 else "4_one_eye"], "need", shape("need", f) if said("need", f) else "", .75 + .4 * loud("need", f)); z = 26 * ez(g / d); im = F.crop(im, z / 2, z * .5, W - z); return bub("5c", im, "I need that.", (540, 760, 300), (548, 905), (548, 985)) if said("need", f) else im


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


NR, NP = [None], [None]
def near(phone):
    s = NP if phone else NR
    if s[0] is None:
        q, b = E.dust, F.bits; B.bits = lambda im, l: im; E.dust = lambda im, *a: im; s[0] = B.near(phone); E.dust, B.bits = q, b
    return s[0]
REST = [(318, 478, 3.2, .25, 0), (905, 1010, 2.2, 2.2, 0), (640, 1560, 3.0, 1.4, 0), (880, 1700, 2.0, 2.8, 0)]
def s6(n, g, d, f):
    if n == "6b":
        im, sh = ceiling(g); return cam(im, 30 * ez((g - 22) / 20.), sh=sh + 14 * ring(g - 12, 5, 4) * (g >= 12), cx=.3)
    if n in ("6c", "6e"):
        l = "sue" if n == "6c" else "sell"; im = near(n == "6e"); im = near_talk(im, shape(l, f) if said(l, f) else "", .7 + .35 * loud(l, f)); k = math.exp(-g / 16.) if n == "6c" else 0; im = E.dust(im, [(250, 520 + 2 * g, 85, .3 + .5 * k), (420, 470 + 3 * g, 70, .2 + .5 * k), (700, 300 + 9 * g, 130, .6 * k), (930, 900 + 6 * g, 110, .5 * k)], 18); R = list(REST)
        if n == "6c" and g < 40: R += [(x, y + 26 * g, .5, g * .3 + x, 0) for x, y in ((180, 200), (760, -80), (560, 420), (980, 260))]
        z = 30 * ez(g / d); im = F.crop(F.bits(im, R), z * .3, z * .7, W - z); return bub(n, im, "Friday. Or I sue." if l == "sue" else "Sell him.", (430, 800, 300), (560, 915), (600, 1090)) if said(l, f) else im
    return tv(g, d)


_tv = {}
def tv(g, d):
    """a late lump hits the set: it flickers and comes on by itself."""
    HIT = 7; on = g in (HIT + 3, HIT + 4, HIT + 8) or g >= HIT + 11; key = "on" if on else "off"
    if key not in _tv:
        im = F.V.s2_tv.on_plate(A.zoom(S.empty(), 176, 520, 140, 6), E.DON if on else E.OFF, hang=True); z = 1.24; _tv[key] = cv2.warpAffine(im, np.float32([[z, 0, 540 - 541 * z], [0, z, 830 - 486 * z]]), (W, HH), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    im = _tv[key]; a = 2.6 * ring(g - HIT, 2.4, 9) if g >= HIT else 0; im = cv2.warpAffine(im, cv2.getRotationMatrix2D((540, 0), a, 1), (W, HH), borderMode=cv2.BORDER_REPLICATE) if abs(a) > .02 else im
    if on and g < HIT + 14: im = cv2.convertScaleAbs(im, alpha=1.12, beta=8)
    y = -60 + 11.2 * g * g; q = g - HIT; P = [(420, y, 3.0, g * .3, 0)] if g < HIT else [(420 - 26 * q, 500 - 34 * q + 5.2 * q * q, 3.0, 2 + q * .35, 0)] + [(430 + s * 30 * q, 500 - v * q + 4.6 * q * q, k, q * .5, 0) for s, v, k in ((.9, 38, .8), (1.7, 26, .6), (-.8, 48, .5), (2.4, 34, .45))]
    im = E.dust(im, [(420, 500 + 5 * max(0, q), 60 + 6 * max(0, q), .7 * math.exp(-q / 9.) if q >= 0 else 0)]); return F.bits(im, [p for p in P if p[1] < 1960])


# ---- one floor up
FL = [F.flat[0], F.BLINK]; WINK = FL[0].copy(); _w = np.zeros((1024, 1024), np.float32); _w[300:372, 516:636] = 1; _w = cv2.GaussianBlur(_w, (9, 9), 0)[..., None]; WINK[..., :3] = (WINK[..., :3] * (1 - _w) + F.BLINK[..., :3] * _w).astype(np.uint8); UPC = (108, 118, 972); _7 = {}
def s7(n, g, d):
    TH, FLASH = 7, 16
    if n == "7z": g += T["7b"][1]
    wink = n != "7a" and g >= FLASH + 3; key = "w" if wink else "b" if n == "7a" and 8 <= g < 11 else "f"
    if key not in _7: _7[key] = F.sit({"w": WINK, "b": FL[1], "f": FL[0]}[key], F.flat[1], F.flat[2], ck=0)
    im = _7[key]; T0 = A.TOOTH0; hum = n == "7a"; j = 6 * (g % 2 * 2 - 1) if hum else 5 * ring(g - TH, 3, 4) if g >= TH else 0; q = np.pad(T0, ((40, 0), (60, 60), (0, 0))); h, w = q.shape[:2]; q = cv2.warpAffine(q, cv2.getRotationMatrix2D((w / 2, h), j * .5, 1), (w, h)); im = A.put(im, q, .52, w / 2, h, (690 + (j * .5 if hum else 0), F.E + 40))
    if not hum:
        y = F.PY; L_ = [(F.PX, -40 + (y + 40) * (g / TH) ** 2, F.BIG, g * .5, 0)] if g < TH else [(F.PX, y + (5 if g < TH + 2 else 0), F.BIG, 3., 0)]; u = (g - TH) / 18.
        if 0 <= u < 1: L_ += [(F.PX + (.15 + abs(p[0])) * 190 * u ** .5, y - 30 - (1 + p[1]) * 85 * u ** .5, 34 * (1 - u) + 8, .62 * (1 - u), 1) for p in F.PUFF]
        im = F.bits(im, L_)
    im = F.crop(im, UPC[0], UPC[1] + (4 * (g % 2) if hum else 10 * ring(g - TH, 5, 3) * (g >= TH)), UPC[2])
    if hum: return D4.word(im, "drrr", 700 + 4 * (g % 2), 1130, 130, -.05, (.95, .93, .88))
    if n == "7z": k = [.55, 1.][min(1, g - T["7b"][1])]; return cv2.addWeighted(B.dark(im), k, im, 1 - k, 0)      # the light goes: the dark of picture 0
    if g >= FLASH:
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
    for l in L0: at(L0[l], bp(VO[l], 200, 7000) if l == "life" else VO[l])
    def ting(f, g, base=2093): x = tt(1.2); at(f, (np.sin(2 * np.pi * base * x) + .5 * np.sin(2 * np.pi * base * 1.5 * x) + .25 * np.sin(2 * np.pi * base * 2.01 * x)) * np.exp(-x * 5), g)
    def thud(f, g, p=95): y = tt(.28); at(f, np.sin(2 * np.pi * p * y * np.exp(-y * 3)) * np.exp(-y * 18) + .5 * bp(nz(y), 300, 3000) * np.exp(-y * 28), g)
    def swoosh(f, d, g, lo=500, hi=3500): x = tt(d); at(f, bp(nz(x), lo, hi) * np.sin(np.pi * x / d) ** 2, g)
    def crumble(f, d, g): y = tt(d); at(f, bp(nz(y) * (r.random(len(y)) > .985), 900, 7000) * np.exp(-y * 2.5 / d), g)
    ting(T0("1b"), .12); x = tt(.5); at(T0("1b"), np.sin(2 * np.pi * (500 * x + 900 * x * x)) * np.exp(-x * 7), .05); swoosh(T0("1b") + 3, .25, .10); ting(T0("1c") + 6, .035, 2637); swoosh(T0("1c") + 3, .2, .05)
    ting(T0("2a") + 2, .03, 2637); ting(T0("2b") + 17, .075, 1568); swoosh(T0("3c") + 6, .38, .10, 300, 1800); thud(T0("3c") + 17, .10, 160); ting(T0("3c") + 19, .045)
    x = tt(T["4a"][1] / FPS + T["4b"][1] / FPS); at(T0("4a"), bp(nz(x), 250, 1200) * (.7 + .3 * np.sin(2 * np.pi * .7 * x)) * np.minimum(1, x * 6), .012)                                  # people at the kiosk
    x = tt(.05)
    for k in (3, 10, 18, 25): at(T0("4b") + k, bp(nz(x), 700, 4000) * np.exp(-x * 70), .20)
    x = tt(.30); at(T0("4c"), bp(nz(x), 1200, 8000) * np.exp(-x * 45) * 1.4 + np.sin(2 * np.pi * 180 * x) * np.exp(-x * 30), .55); crumble(T0("4c") + 3, .6, .5); ting(T0("4d") + 10, .05, 2349)
    th = music(os.path.join(S2, "music-bank", "ruby", "good-morning-ruby-theme-a.mp3"), 3.2)
    if len(th): d = T["5a"][1] / FPS; m = th[: int(d * SR)] * np.minimum(1, np.arange(int(d * SR)) / 1500.); at(T0("5a"), bp(m, 200, 6000), .16)
    x = tt(.46); e = np.minimum(1, x * 30) * np.exp(-np.maximum(0, x - .3) * 14); at(T0("5b") + 4, bp(sg.sawtooth(2 * np.pi * np.cumsum(330 - 120 * x + 14 * np.sin(2 * np.pi * 7 * x)) / SR), 400, 3200) * e, .10); [at(T0("5b") + 4 + 4 * i, bp(nz(tt(.05)), 2500, 9000) * np.exp(-tt(.05) * 60), .14) for i in range(3)]      # a cartoon yelp, not a voice
    ting(T0("6a") + 5, .04, 2637); swoosh(T0("6a") + 18, .20, .12); swoosh(T0("6a") + 25, .16, .10, 800, 5000); thud(T0("6a") + 31, .16, 240)
    d = (T["6r"][1] + UPS + 5) / FPS; x = tt(d); fr = 330 + 60 * np.sin(2 * np.pi * 5 * x) + 110 * (x > T["6r"][1] / FPS); ph = np.cumsum(fr) / SR; at(T0("6r"), bp(sg.sawtooth(2 * np.pi * ph) + .5 * sg.sawtooth(2 * np.pi * 7.02 * ph), 300, 7000) * np.minimum(1, x * 8) * np.minimum(1, (d - x) * 12), .085)
    for x_, y_, k, a_, q in FALLS: thud(T0("6b") + q + math.sqrt((y_ + 80) / 5.2), .16 * k, 120 - 14 * k)
    y = tt(1.1); at(T0("6b") + 3, bp(nz(y), 50, 260) * np.sin(np.pi * np.minimum(1, y / 1.1)), .16); crumble(T0("6b") + 8, 1.4, .8); crumble(T0("6c"), .9, .3); ting(T0("6b") + 22, .05, 1760)
    thud(T0("6d") + 7, .55, 130); crumble(T0("6d") + 8, .7, .5); x = tt(.09); [at(T0("6d") + q, bp(nz(x), 1500, 9000) * np.exp(-x * 30), .10) for q in (10, 15, 18)]
    if len(th): d = (T["6d"][1] - 18) / FPS + .5; m = th[: int(d * SR)]; m = m * np.minimum(1, (len(m) - np.arange(len(m))) / (.4 * SR)); at(T0("6d") + 18, bp(m, 250, 5000), .15)
    y = tt(T["7a"][1] / FPS); ph = np.cumsum(330 + 60 * np.sin(2 * np.pi * 5 * y)) / SR; at(T0("7a"), bp(sg.sawtooth(2 * np.pi * ph), 80, 420) * np.minimum(1, y * 8), .12); [at(T0("7a") + 2 * i, bp(nz(tt(.03)), 1800, 6000) * np.exp(-tt(.03) * 150), .10) for i in range(T["7a"][1] // 2)]      # through the floor; the tooth rattles
    thud(T0("7b") + 7, .5); crumble(T0("7b") + 8, .7, .4); ting(T0("7b") + 16, .10); swoosh(T0("7z"), .22, .08); return a[: int(N / FPS * SR)]


if __name__ == "__main__":
    if ARGS[:1] == ["sheet"]:
        G = []
        for q in ARGS[1:]: f = int(q); i = cv2.resize(frame(f)[..., :3], (270, 480), interpolation=cv2.INTER_AREA); cv2.putText(i, str(f), (6, 24), 0, .7, (0, 0, 255), 2); G.append(i)
        G += [np.full_like(G[0], 255)] * (-len(G) % 8); cv2.imwrite("/tmp/sheet.png", np.vstack([np.hstack(G[k:k + 8]) for k in range(0, len(G), 8)])); print({k: v[:2] for k, v in T.items()}, N, round(N / FPS, 2)); sys.exit()
    w = "/tmp/wom01.wav"; sf.write(w, mix(), SR); out = ARGS[0] if ARGS else os.path.join(H, "board", "wom_01_cut_v1.mp4")
    if out == "sound": sys.exit()
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920", "-r", "30", "-i", "-", "-i", w, "-af", "volume=9dB,alimiter=limit=0.5:attack=2:release=60:level=false,loudnorm=I=-15:TP=-2:LRA=11,aresample=48000", "-vf", "scale=720:1280:flags=area:out_color_matrix=bt709:out_range=tv", "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    for f in range(N): p.stdin.write(np.ascontiguousarray(frame(f)[..., 2::-1]).tobytes())
    p.stdin.close(); p.wait(); print(N, "frames", round(N / FPS, 2), "s")
