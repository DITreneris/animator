"""Crisis Management, the whole film in motion (27 Dec 16:50 "1 tinka 2 A"). frame(t) at 1080; the stills' own builders, with living faces put under their names before every frame.
    python3 wom_03_film_v1.py part <a> <b> <dir>      frames a..b-1 as jpg (540 wide with W540=1)
    python3 wom_03_film_v1.py sound <out.wav>"""
import sys, os, json, math, subprocess, cv2, cairo, numpy as np, soundfile as sf
HERE = os.path.dirname(os.path.abspath(__file__)); ARGS = sys.argv[1:]; sys.path.insert(0, HERE); sys.argv = ["x", os.environ.get("CLIP", "/tmp/g"), "x"]
import wom_03_ceiling_v1 as L
import wom_03_board_v1 as B, wom_03_props_v1 as K, wom_03_open_v1 as OP, wom_03_guest_v1 as GU, wom_03_loop_v1 as LO, wom_03_voices as VO
import vale_sting_phone_v1 as PH, wom_03_times as TM, wom_03_life_v1 as LF, wom_03_wig_v1 as WG
P, V = K.P, K.V; FPS = 30; AT = B.AT; ORD = sorted(AT, key=lambda k: AT[k]); T0 = {k: (AT[ORD[i - 1]] if i else 0.) for i, k in enumerate(ORD)}; TT = AT["12b"]; N = int(TT * FPS)
B.shut(); B.eyes("vale", 9, 2, "vale_side"); B.eyes("vale", 7, 6, "vale_cap"); B.eyes("vale_phone_shut", 0, -9, "vale_phone_up"); GU.host(); P.CAST["dust_out"] = ("31b_vale_moves_A.jpg", 1); _o, _d = P.who("dust_out"), P.who("vale_dust")[0]; _b = _o[0].copy(); _q = np.zeros(_b.shape[:2], bool); _q[:425, :705] = True; _q[425:478, :640] = True; _b[_q] = _d[_q]; B.P_["vale_brush_out"] = (_b, _o[1], _o[2]); sm = LO.sm; shake = LO.shake
WAV = {n: sf.read("%s/voices03/%s.wav" % (HERE, n), dtype="float32")[0] for n in VO.TIMES}; LIPS = json.load(open(HERE + "/voices03/lips.json"))
VALE = [k for k in ("vale", "vale_mid", "vale_side", "vale_cap", "vale_host", "vale_phone", "vale_phone_shut", "vale_phone_up")]; BEN = ["benny_glad", "benny_half", "benny_dazed", "benny_hello"]
import wom_03_hello_v1 as HE; B.P_["benny_hello"] = HE.figure()
P.CAST.setdefault("vale_mid", P.CAST.get("vale_mid", P.CAST["vale"])); BASE = {k: P.who(k) for k in VALE + BEN}; MO = {"closed": PH.src["closed"] if PH.src["closed"] is not None else BASE["vale"][0], "mid": BASE["vale_mid"][0], "open": PH.src["open"]}
SHUT = {w: tuple(TM.T0[k] + o for k, o in v) for w, v in TM.BLINK.items()}


def said(name, t):
    """(letter, loudness) of a line at film time t."""
    u = t - VO.TIMES[name]; a = WAV[name]
    if not -.08 <= u < len(a) / 48000: return None, 0.
    i = int(u * 48000); l = float(np.sqrt((a[max(0, i - 700):max(1, i + 700)] ** 2).mean())) / .16; return next((c for x, y, c in LIPS[name] if x <= u + .03 < y), None), min(1., l)


#          middle of the mouth's top edge in the 1024 cell, half width to cover, the two eyes
BF = {"benny_hello": ((494, 503), 74, ((443, 414), (547, 414))), "benny_glad": ((494, 503), 74, ((443, 414), (547, 414))), "benny_half": ((495, 664), 72, None), "benny_dazed": ((494, 505), 74, ((442, 413), (546, 412)))}
SH = {"A": (27, 25, 7, 1), "E": (30, 16, 7, 1), "O": (16, 23, 0, 1), "U": (11, 13, 0, 0), "C": (25, 11, 6, 0), "F": (22, 6, 6, 0), "M": (20, 0, 0, 0)}          # as in Toothgate


def benny(name, code, loud, blink, dy=0):
    b, h, T = BASE[name]; (x, y), hw, ey = BF[name]
    if not (code or (blink and ey) or dy): return b, h, T
    o = b.copy(); z = hw / 37.
    if code or (blink and ey):
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, o.shape[1], o.shape[0]); c = cairo.Context(s); c.set_line_cap(1); c.set_line_join(1)
        if code:
            sk = [float(v) / 255 for v in np.median(b[y + 34:y + 44, x - 62:x - 48, :3].reshape(-1, 3), 0)[::-1]]; w, hh, te, to = SH[code]; hh *= .72 + .5 * loud; c.save(); c.translate(x, y); c.scale(z * .9, z * .9)
            c.move_to(-38, 0); c.line_to(38, 0); c.curve_to(38, 16, 22, 27, 0, 27); c.curve_to(-22, 27, -38, 16, -38, 0); c.set_source_rgb(*sk); c.fill()
            if hh < 1: q_ = 9 if name == "benny_glad" else 3; c.move_to(-w, 6); c.curve_to(-w * .4, q_, w * .4, q_, w, 6); c.set_source_rgb(.11, .08, .10); c.set_line_width(3); c.stroke()
            else:
                def D(): c.move_to(-w, 1); c.line_to(w, 1); c.curve_to(w * .95, hh * .8, w * .5, hh, 0, hh); c.curve_to(-w * .5, hh, -w * .95, hh * .8, -w, 1); c.close_path()
                D(); c.save(); c.clip(); c.set_source_rgb(.33, .07, .09); c.paint()
                if to: c.save(); c.translate(0, hh * 1.02); c.scale(w * .62, hh * .42); c.arc(0, 0, 1, 0, 7); c.restore(); c.set_source_rgb(.78, .36, .36); c.fill()
                if te: c.rectangle(-w, 0, 2 * w, min(te, hh * .5)); c.set_source_rgb(.99, .98, .96); c.fill()
                c.restore(); D(); c.set_source_rgb(.13, .08, .10); c.set_line_width(3.4); c.stroke()
            c.restore()
        if blink and ey:
            for ex, eyy in ey:
                sk = [float(v) / 255 for v in np.median(b[eyy + 36:eyy + 44, ex - 10:ex + 10, :3].reshape(-1, 3), 0)[::-1]]; c.save(); c.translate(ex, eyy); c.scale(39, 36); c.new_path(); c.arc(0, 0, 1, *((math.pi, 2 * math.pi) if blink == 1 else (0, 7))); c.restore(); c.set_source_rgb(*sk); c.fill(); c.new_path()
                if blink == 1: c.move_to(ex - 30, eyy); c.line_to(ex + 30, eyy); c.set_source_rgb(.11, .08, .10); c.set_line_width(6); c.stroke(); continue
                c.save(); c.translate(ex, eyy - 4); c.scale(31, 18); c.arc(0, 0, 1, .3, math.pi - .3); c.restore(); c.set_source_rgb(.11, .08, .10); c.set_line_width(7); c.stroke()
        s.flush(); a = np.ndarray((o.shape[0], o.shape[1], 4), np.uint8, s.get_data()).astype(np.float32); al = a[..., 3:] / 255.; o[..., :3] = np.clip(o[..., :3] * (1 - al) + a[..., :3], 0, 255)
    if dy > 0: q = np.zeros_like(o); q[int(dy):] = o[:-int(dy)]; o = q
    elif dy: q = o.copy(); q[:int(dy)] = o[int(-dy):]; o = q
    return o, h, T


LID = (398, 294, 632, 372)                                                              # under his brows: the raised one stays whole when he blinks
CK = {}; _cain = K.cain
def cain_talks(code, loud):
    """he speaks through the smile: the lower teeth and the chin go down, the upper row stays."""
    d = {"A": 17, "O": 15, "E": 10, "C": 8, "U": 9, "F": 4}.get(code, 0) * (.7 + .5 * loud)
    def f(i, k):
        if (i, k) not in CK: CK[i, k] = _cain(i, k)
        m, ln = CK[i, k]
        if d < 1 or k < 2: return m, ln
        s = k / 2.25; m = m.copy(); x0, x1, cx = int(278 * s), int(408 * s), 342 * s; Y0, Y1 = int(318 * s), int(412 * s); X, Y = np.meshgrid(np.arange(x0, x1, dtype=np.float32), np.arange(Y0, Y1, dtype=np.float32)); r = np.clip(np.abs(X - cx) / (56 * s), 0, 1); b = np.clip(1 - r ** 2.2, 0, 1); y0 = 345 * s - 13 * s * r ** 2; e = d * s * b; v = Y - y0; room_ = (Y1 - y0)
        src = np.where(v < 0, Y, np.where(v < e, Y, y0 + (v - e) * room_ / np.maximum(1, room_ - e))); q = cv2.remap(m, X, src.astype(np.float32), cv2.INTER_LINEAR); g = np.clip(np.minimum(v, e - v) + .5, 0, 1)[..., None]; dark = np.float32([34, 20, 78, 255]); m[Y0:Y1, x0:x1] = np.clip(q * (1 - g) + dark * g, 0, 255).astype(np.uint8); return m, ln
    def alive(i, k):
        m, ln = f(i, k); s = LF.lid("cain", LF.NOW[0])
        if s and i <= 2:
            m = m.copy(); sk = tuple(int(v) for v in np.median(m[int(134 * k):int(138 * k), int(118 * k):int(124 * k), :3].reshape(-1, 3), 0)) + (255,); z = 8; P8 = lambda x, y: (int(x * k * z), int(y * k * z))
            for x in (132, 174.5):
                if s == 2: cv2.ellipse(m, P8(x, 116), P8(13, 9), 0, 0, 360, sk, -1, cv2.LINE_AA, 3); cv2.ellipse(m, P8(x, 115), P8(11, 5), 0, 15, 165, (24, 16, 22, 255), max(2, int(1.9 * k)), cv2.LINE_AA, 3)
                else: cv2.ellipse(m, P8(x, 116), P8(13, 9), 0, 180, 360, sk, -1, cv2.LINE_AA, 3); cv2.line(m, P8(x - 12, 116), P8(x + 12, 116), (24, 16, 22, 255), max(2, int(1.7 * k)), cv2.LINE_AA, 3)
        h, a = WG.now(LF.NOW[0]); H0 = m.shape[0]; m = WG.hop(m, _cain, i, k, h, a); p = m.shape[0] - H0                                # he lies: the wig jumps (D106)
        return LF.body("cain", m, T=ln / (LF.G * k), g=LF.G * k, ox=0., oy=p / (LF.G * k)), ln + p
    K.cain = alive


def host_mouth(b, op):
    """his turned head speaks: the open mouth of his own drawing, moved to where the turned head has it."""
    if not op: return b
    f = cv2.warpAffine(MO["mid"], np.float32([[1, 0, 23], [0, 1, 1]]), (1024, 1024)); return PH.patch(b, f, (498, 392, 588, 452))


def half_lid(b, k):
    """on the way down and up: the skin of his shut lid down to the middle of the eye, and its edge."""
    s = PH.patch(b, PH.src["shut"], PH.EYES if k.startswith("vale_phone") else LID); o = b.copy(); y = 333; d = cv2.absdiff(s, b).max(2) > 12; d[y:] = False; o[d] = s[d]
    for ex in (456, 567): cv2.line(o, (ex - 26, y), (ex + 26, y), (22, 16, 20, 255), 5, cv2.LINE_AA)
    return o


def dress(t, speaker=None, dy=0):
    """puts the faces of this moment under the names the stills use."""
    LF.NOW[0] = t; who = speaker and speaker.split("_")[0]; c, l = said(speaker, t) if speaker else (None, 0.); bl = lambda w: LF.lid(w, t)
    m = {None: "closed", "M": "closed", "F": "closed", "C": "mid", "E": "mid", "U": "mid", "A": "open", "O": "open"}[c if who == "vale" else None]
    for k in VALE:
        b, h, T = BASE[k]; b = PH.patch(b, MO[m], PH.MOUTH) if m != "closed" or k in ("vale_phone", "vale_mid") else b
        if bl("vale") and k not in ("vale_host", "vale_cap"): b = half_lid(b, k) if bl("vale") == 1 else PH.patch(b, PH.src["shut"], PH.EYES if k.startswith("vale_phone") else LID)
        if k == "vale_host": b = host_mouth(BASE[k][0], m != "closed")
        B.P_[k] = (b, h, T)
    for k in BEN: B.P_[k] = benny(k, c if who == "benny" and not (k == "benny_half" and c in ("A", "O", "E")) else None, l, bl("benny"), dy)
    cain_talks(c if who == "cain" else None, l)


def on(name, t, pre=.02): return VO.TIMES[name] - pre <= t


def mic(img, t, shaken=0.):
    j = shaken; P.lay(img, P.prop("mic"), int(915 + 9 * j), 1486, .36 * (1 + .02 * j)); return img


def swing(u): return 10. - 10. * math.exp(-5.5 * u) * math.cos(15 * u)                       # the neon after the blow: falls to one hook and rocks out


def dive(img_, cam, u, d): return B.crop(img_, *cam)
def lerp(a, b, u): return tuple(int(round(x * (1 - u) + y * u)) for x, y in zip(a, b))


def morph(u):                                                                            # no longer used
    """from the lump to the wave, both read as 200 points round."""
    def pts(Q):
        s = cairo.ImageSurface(cairo.FORMAT_A8, 8, 8); c = cairo.Context(s); K.path(c, Q); q = np.float32([p[1][:2] if len(p[1]) >= 2 else (np.nan, np.nan) for p in c.copy_path_flat() if len(p[1]) >= 2]); q = np.vstack([q, q[:1]]); d = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))]; w = np.linspace(0, d[-1], 201)[:-1]; q = np.stack([np.interp(w, d, q[:, i]) for i in (0, 1)], 1)
        if cv2.contourArea(q.astype(np.float32), True) < 0: q = q[::-1]
        return np.roll(q, -int(np.argmin(q[:, 0] - .8 * q[:, 1])), 0)
    if "m" not in CK: CK["m"] = (pts(K.HILL), pts(K.WAVE))
    a, b = CK["m"]; return [tuple(p) for p in a * (1 - u) + b * u]


CELL = lambda c: (c.translate(int(285 - K.C / 2 * .84), 1439 - int(round(BASE["vale"][2] * .84))), c.scale(.84, .84))
FALL, LAND, SAY = AT["6"], AT["7b"] + .1, VO.TIMES["vale_opportunity"]; TI = [int(round(q)) for q in L.times()]; WAVE = cv2.dilate(np.uint8(cv2.absdiff(L.CW, L.C).max(2) > 6) * 255, np.ones((7, 7), np.uint8))


def fallen(t):
    """the clip's fall, the lump, the wave, his line."""
    j = int(round((t - FALL) * FPS)); k = TI[j] if j < len(TI) else None; key = ("f", k)
    f = L.C if k is None else L.frame(k)
    if k and k >= 106: a = (L.OUTF - k) / 17.; f = cv2.addWeighted(f, a, L.C, 1 - a, 0)
    if j < 14: lit, dk = L.A, "k6"; CK.setdefault(dk, B.shadow(L.A.copy())[..., :3].astype(np.float32).mean() / L.A.mean()); a = CK[dk] + (1 - CK[dk]) * (j / 14) ** 2; f = cv2.convertScaleAbs(f, alpha=a)
    g = int(round((t - LAND) * FPS))
    if g >= 9 or t >= SAY - .02:
        dress(t, "vale_opportunity"); s = K.shot7b("vale_mid"); s = B.say(s, "7c", "...is the joke of tomorrow.", "vale", B.XV, B.KV) if t >= SAY - .02 else s; m = cv2.dilate(np.uint8(cv2.absdiff(s, L.C).max(2) > 6) * 255, np.ones((9, 9), np.uint8)); return L.over(f, s, m)
    if g < -5: return f if j < 14 else shake(f, 22 * math.exp(-(j - 14) / 4.), j)
    # one and the same piece from the ceiling to his head (Tomas 27 Dec 18:52: it fell as a cone and grew into the wave): only its height gives a little when it lands
    if g < 0: return K.cv(f.copy(), lambda c: (CELL(c), K.plaster(c, (0, -1100 * (-g / 6.), .10 * g / 6.))))
    sy = (.84, .90, 1.05, 1.03, .99, 1., 1., 1., 1.)[g]; return K.cv(f.copy(), lambda c: (CELL(c), c.translate(516, 222), c.scale(1 + (1 - sy) * .35, sy), c.translate(-516, -222), K.plaster(c, (0, 0, 0.))))


def wide(tv, deg, vale, ben, t, name=None, text=None, who="vale", mic_=1, dyb=0, shaken=0., phone=1):
    img, base = B.room(tv, deg); K.cells(img, vale, B.XV, B.KV, None, base=base); ben and K.cells(img, ben, B.XB, B.KB, base=base); img = mic(img, t, shaken) if mic_ == 1 else K.flat_mic(img, 905, 1500, .52) if mic_ == 2 else img; img = B.phone_flat(img, 556)
    if text and on(name, t):
        img = B.say(img, name, text, "vale", B.XV, B.KV) if who == "vale" else B.say(img, name, text, who, B.XB, B.KB, tag=who)
    return img


HEAD = np.zeros((1024, 1024), np.uint8); cv2.fillPoly(HEAD, [np.int32([(330, 60), (700, 60), (712, 330), (650, 420), (606, 474), (424, 474), (376, 420), (318, 330)])], 255); HEAD = HEAD[..., None] > 0
def nod(b, a):
    """his own head turned about the chin; the body keeps still."""
    if abs(a) < .05: return b
    h = np.where(HEAD, b, 0).astype(np.uint8); o = b.copy(); o[:, :, 3] = np.where(HEAD[..., 0] & (np.arange(1024)[:, None] < 440), 0, o[:, :, 3]); M = cv2.getRotationMatrix2D((512, 470), -a, 1); p = cv2.warpAffine(np.dstack([h[..., :3].astype(np.float32) * (h[..., 3:] / 255.), h[..., 3].astype(np.float32)]), M, (1024, 1024)); al = p[..., 3:] / 255.
    A = o[..., 3:] / 255.; na = al + A * (1 - al); o[..., :3] = np.clip((p[..., :3] + o[..., :3] * A * (1 - al)) / np.maximum(na, 1e-3), 0, 255); o[..., 3] = na[..., 0] * 255; return o


HOST = (15, 779, 520)                                                                 # Vale close, the guest's chair out of the picture: nobody may appear in a chair we are looking at (Tomas 27 Dec 19:33, 19:34 "A")
AIR = (55, 640, 610)                                                                    # Vale close with the whole ON AIR lamp
K.SHOW = None; _b = BASE["vale_phone"]; B.P_["vale_phone"] = (PH.patch(_b[0], MO["closed"], PH.MOUTH), _b[1], _b[2]); K.SHOW = np.ascontiguousarray(K.shot7b("vale_phone", 0, "wave_call")[..., :3]).copy(); B.P_["vale_phone"] = _b      # what Cain's TV shows
def shot(t): return next(k for k in ORD if t < AT[k])


CX, KC = 600, 2.25; Dc = lambda x, y: ((CX + (x - 154.5) * KC) / 2, (1438 + (y - 276) * KC) / 2); FC = (*Dc(152, 118), 59.)
def cain_shot(t, i, name=None, text=None, cam=None):
    dress(t, None); B.P_["vale_phone"] = (PH.patch(BASE["vale_phone"][0], MO["closed"], PH.MOUTH), *BASE["vale_phone"][1:]) if not LF.lid("vale", t) else B.P_["vale_phone"]; K.SHOW = np.ascontiguousarray(K.shot7b("vale_phone", 0, "wave_call")[..., :3]).copy()      # on his TV Vale is alive too
    dress(t, name); im = K.shot9(i); z = 1080. / cam[2] if cam else 1.; im = B.cut(im, cam) if cam else im
    if not text or not on(name, t): return im
    chin = lambda how: m(Dc(*(v * LF.G for v in (LF.low if how == "low" else LF.point)("cain", (152 / LF.G, 172 / LF.G)))))
    m = (lambda q: ((q[0] * 2 - cam[0]) * z / 2, (q[1] * 2 - cam[1]) * z / 2)) if cam else (lambda q: q); return B.bubble(im, name, text, (*m(FC[:2]), FC[2] * z), m(Dc(152, 153)), (lambda q: (q[0], q[1] - 2))(chin("low")), now=chin(True))


def vale_hole(t, name, text, cam):
    dress(t, name); im = B.cut(K.shot7b("vale_phone", 0, "wave_call"), cam); return B.say(im, name, text, "vale_phone", B.XV, B.KV, cam) if text and on(name, t) else im


def ring_in(t):
    """8a: the phone buzzes in bursts, the hundred comes down from above."""
    u = t - T0["8a"]; bz = 7 * math.sin(u * 190) if (u % .5) < .34 else 0.; q = min(1., max(0., (u - .06) / .34)); y = -500 + 1900 * q ** 1.5; return B.K.insert(True, (300 + 60 * math.sin(6 * q) * (1 - q), y, .30 + 1.1 * (1 - q)), bz)


def frame(t):
    k = shot(t); u = t - T0[k]; n = int(round(u * FPS)); left = AT[k] - t
    if k in ("1", "1a", "1b", "2b"):
        K.DUST[:] = [t, 9.]; name, text = {"1": (None, None), "1a": ("vale_benny", "Benny."), "1b": ("vale_crisis", "You have a crisis."), "2b": ("vale_invite", "Be on my show tonight.")}[k]; dress(t, name); im = B.call("thread", "vale_phone"); im = __import__("wom_03_day_v1").light(np.ascontiguousarray(im[..., :3]), 0., False) if k in ("1b", "2b") else im; return B.say(im, name, text, "vale_phone", 300, B.KV, B.CAM1) if text and on(name, t, .05) else im
    if k == "2a": return OP.bite(int(round(u * 30)) - 11)
    if k == "2b1":                                                                      # he hangs up by day, alone; shakes the crumbs out of his hair, brushes the shoulder; the day goes dark round him; the lights of the show (Tomas 19:11 "A")
        import wom_03_day_v1 as D
        ph = D.LAY[n // 2] if n < 2 * len(D.LAY) else None; n -= D.SH; dress(t); ang = 0. if not 4 <= n < 16 else 8.5 * math.sin((n - 3.5) * 1.5) * (1 - (n - 4) / 13.); out = 23 <= n < 27
        if n < 16: b, h, T = BASE["vale"]; B.P_["vale"] = (nod(PH.patch(b, PH.src["shut"], LID) if 5 <= n < 13 else b, ang), h, T)
        def dust(c):
            g = np.random.default_rng(5); ox, oy = int(B.XV - K.C / 2 * B.KV), 1439 - int(round(BASE["vale"][2] * B.KV)); PX, PY = ox + 512 * B.KV, oy + 470 * B.KV
            for z in range(26):
                hx, hy = 524 + g.normal(0, 34), g.uniform(104, 122); r, a = g.uniform(4, 11), g.uniform(0, 6); go = 4 + g.uniform(0, 7); left_ = z % 3 == 0; sx, sy = 412 + g.uniform(-36, 34), 1132 + g.uniform(-6, 8); q = (n - go) / 30.; bx, by = ox + hx * B.KV, oy + hy * B.KV
                if q <= 0: w = math.radians(ang); x, y = PX + (bx - PX) * math.cos(w) - (by - PY) * math.sin(w), PY + (bx - PX) * math.sin(w) + (by - PY) * math.cos(w)
                elif left_: x, y = bx + (-420 - 25 * z) * q, by - 260 * q + 2300 * q * q
                else:
                    D = .30; x, y = (bx + (sx - bx) * q / D, by + (sy - by) * q / D + 3000 * q * (q - D)) if q < D else (sx, sy); e = (n - 23 - (z % 4)) / 30.
                    if e > 0: x, y = sx + (120 + 17 * z) * e, sy - (60 + 11 * z) * e + 2000 * e * e
                if y > 1430: continue
                c.new_path(); [(c.line_to if v else c.move_to)(x + r * math.cos(a + v * 1.26 + 6 * max(0, q)), y + r * .8 * math.sin(a + v * 1.26 + 6 * max(0, q))) for v in range(5)]; c.close_path(); c.set_source_rgb(*K.PL); c.fill_preserve(); c.set_source_rgb(*K.INK); c.set_line_width(2.4); c.stroke()
        m = n + D.SH; return D.scene(D.hour(m), ph, "vale" if n < 17 or n >= 28 else "vale_brush_out" if out else "vale_dust", m >= D.NEON and m not in (D.NEON + 2, D.NEON + 3), m >= D.AIR, None, dust if n < 50 else None)
    if k in ("2b2", "2c"): q = "vale_evening" if k == "2b2" else "vale_tonight"; dress(t, q); x = "Good evening." if k == "2b2" else "Three tips for any business in crisis."; im = B.cut(wide("0", 0., "vale", None, t), HOST); return B.say(im, q, x, "vale", B.XV, B.KV, HOST) if on(q, t) else im
    if k in ("2d", "2e", "2f1"): name = {"2d": "vale_hello", "2e": None, "2f1": "benny_hello"}[k]; dress(t, name); return GU.take(t - T0["2d"], AT["2d"] - T0["2d"], "Say hello, Benny." if k == "2d" and on(name, t) else None, k, "Hello everybody!" if k == "2f1" and on(name, t) else None)
    if k == "2g": dress(t, "vale_help"); return wide("0", 0., "vale", "benny_glad", t, "vale_help", "How did you help your client?")
    if k == "2f3": dress(t, "benny_another"); return GU.close(k, "I gave him another bagel!" if on("benny_another", t) else None)
    if k == "3a": dress(t, "vale_one"); return wide("1", 0., "vale", "benny_glad", t, "vale_one", "And what do we say, Benny?")
    if k == "3b":
        d = [0, 34, 100][n] if n < 3 else 0; dress(t, "benny_so_sorry", d); im = B.two("1", 0., "vale", "benny_glad" if n < 3 else "benny_half", phone=1); e = max(0., 1 - left * FPS / 3.); cam = lerp(B.CAMB, (B.CAMB[0], B.CAMB[1] + 60, B.CAMB[2]), e); im = B.cut(im, cam)
        return B.say(im, "3b", "I'm SO sorry!", "benny_half", B.XB, B.KB, B.CAMB, tag="benny_half") if n >= 3 and on("benny_so_sorry", t) and left > .09 else im
    if k in ("3c", "6b"):
        two_ = k == "6b"; dress(t); img, base = B.room("3" if two_ else "1", 10. if two_ else swing(u)); K.cells(img, "vale", B.XV, B.KV, None, base=base); img = B.down(img, base); img = B.phone_flat(img, 556)
        img = K.flat_mic(img, 905, 1500, .52) if two_ else mic(img, t, math.sin(u * 95) * math.exp(-4 * u)); img = B.puff(img, ((800, 1440, 120),)) if n < 7 else img; img = B.hit(img, 800, 1400) if n < 5 else img
        N = [(x, y0 + 900 * (u + .05) ** 2 * 2, .05 + .02 * i, i) for i, (x, y0) in enumerate(((610, 0), (760, -120), (900, 40), (430, -60)))]; img = K.cv(img, lambda c: [K.lump(c, *q) for q in N]); return shake(img, 24 * math.exp(-u * 9), n)
    if k == "5a": d = [240, 170, 90, 36, 0][n] if n < 5 else -8 if n < 7 else 0; dress(t, None, d); return wide("1", 10., "vale", "benny_dazed", t)                      # he comes up and looks at the ceiling; no line (19:24 "A")
    if k == "5b":
        dress(t); cam = (590, 870, 440)
        if n < 4: im = B.two("1", 10., "vale", "benny_dazed", phone=1, mic=1); y = 1000 + 390 * ((n + 1) / 4.) ** 1.6; return B.cut(K.cv(im, lambda c: K.lump(c, 890, y, .52, .1 * n)), cam)
        q = u - 4 / 30.; im = B.two("1", 10., "vale", "benny_dazed", phone=1, mic=2); im = B.hit(im, 880, 1470, 120) if n < 9 else im; im = K.cv(im, lambda c: [K.lump(c, 890 + vx * q, 1420 + vy * q + 2200 * q * q, z, a + 6 * q) for vx, vy, z, a in ((-420, -760, .10, .4), (400, -900, .12, 2), (210, -1150, .07, 1), (-620, -520, .07, 3))]); return shake(B.cut(im, cam), 26 * math.exp(-q * 10), n)
    if k == "5c": dress(t, "vale_two"); return wide("2", 10., "vale", "benny_dazed", t, "vale_two", "It's only a ceiling, Benny.", mic_=2)
    if k == "6a": d = max(0, [0, 0, 26, 90][min(3, max(0, int(4 - left * FPS)))]); dress(t, "vale_tip3", d); return wide("3", 10., "vale", "benny_dazed", t, "vale_tip3", "And remember...", mic_=2)
    if k == "6":
        d = [200, 120, 50, 14][n] if n < 4 else 0; dress(t, "vale_three", d); im = wide("3", 10., "vale", "benny_dazed", t, mic_=2); a = sm(u / .3); im = cv2.addWeighted(im, 1 - a, B.shadow(im.copy())[..., :3], a, 0); sag = -230 * (1 - sm(u / .22)) + 26 * u + 5 * math.sin(u * 60) * (u > .8)
        im = K.cv(im, lambda c: (c.translate(0, sag), B.wall_crack(c, u))); return B.say(im, "6", "The crisis of today...", "vale", B.XV, B.KV) if on("vale_three", t) else im
    if k in ("7a", "7b", "7b2", "7c"): return fallen(t)
    if k == "8a": return ring_in(t)
    if k in ("8b", "8c"):                                                                # the phone, one look up, then he takes the call into the show
        w = t - T0["8b"]; talk = on("vale_next", t); dress(t, "vale_next" if talk else None); im = K.shot7b("vale_phone" if talk else "vale_phone_shut" if w < .12 or w > .6 else "vale_phone_up", 0, "wave_call"); cam = lerp((20, 640, 600), B.MV, sm((w - .4) / .25)); im = B.cut(im, cam)
        return B.say(im, "8c", "Next caller.", "vale_phone", B.XV, B.KV, B.MV) if talk else im
    if k == "9a": return cain_shot(t, 1, "cain_friend", "I'm asking for a friend.", B.MC)
    if k == "9b": q = sm(u / .2); return cain_shot(t, 2 if n < 3 else 3 if n < 6 else 4, "cain_bag", "He took a bag." if q >= 1 else None, lerp(B.MC, (0, 0, 1080), q) if q < 1 else None)
    if k == "10a": return vale_hole(t, "vale_is_he", "Is he sorry?", AIR)
    if k == "10b": return cain_shot(t, 2, "cain_no", "No!")
    if k == "10c": return vale_hole(t, "vale_know", "Does anyone know?", AIR)
    if k == "10d": return cain_shot(t, 2 if u < .75 else 1, "cain_no2", "No!")
    if k == "10e": return vale_hole(t, "vale_air", "You're on air.", AIR)
    if k == "10f": return cain_shot(t, 1 if n < 8 else 2 if n < 10 else 3 if n < 13 else 4 if n < 16 else 5)      # he goes on smiling; only the eyes understand
    if k == "11a": return vale_hole(t, "vale_now", "Now he's sorry.", (45, 716, 500))
    dress(t); K.cain = _cain if k in ("11b", "11c") else K.cain; return LO.end(t)


def sound(out): import wom_03_sound_v1 as SO; SO.mix(out, AT, T0, TT, WAV, L, LO, LAND, FALL, HERE)


if __name__ == "__main__":
    if ARGS[0] == "sound": sound(ARGS[1]); sys.exit()
    a, b, d = int(ARGS[1]), int(ARGS[2]), ARGS[3]; os.makedirs(d, exist_ok=True); half = os.environ.get("W540"); L_ = range(a, b) if len(ARGS) < 5 else [int(v) for v in ARGS[4].split(",")]
    for i in L_:
        f = np.ascontiguousarray(frame(i / FPS + 1e-4)[..., :3]); cv2.imwrite("%s/%05d.jpg" % (d, i), cv2.resize(f, (540, 960), interpolation=cv2.INTER_AREA) if half else f, [cv2.IMWRITE_JPEG_QUALITY, 96 if half else 99])
    print(a, b, "faults", sorted(set(map(tuple, B.FAULT))))
