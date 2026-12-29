"""The Zoe film, whole (Tomas 28 Dec 14:16: her voice B). 16:41: nobody knows the man is a politician, so Ruby says it first. The loop: at the end Ruby is on Cain's TV again, starting her show, and the camera goes in to the first frame.
    python3 wom_zoe_film_v1.py part <a> <b> <dir>   frames a..b-1 as jpg (540 wide with W540=1);  ... sound <out.wav>"""
import os, sys, math; ARGS = sys.argv[1:]; sys.argv = ["x", "x", "B"]
import cv2, numpy as np, soundfile as sf
import wom_zoe_studio_v1 as S; S.ruby("R01", 0.); sys.argv = ["x"]                          # Ruby's face loads now, while the arguments it reads are there
import wom_03_film_v1 as F3
Z, B, K, LF, WG = S.Z, S.B, F3.K, F3.LF, F3.WG; W, HH, FPS = 1080, 1920, 30; ease = S.ease; cam, put = Z.cam, Z.put; SR = 48000
# ---- times
for _n in ("ruby_scandal", "ruby_sale"): S.WAV[_n] = sf.read("%s/%s.wav" % (S.D, _n), dtype="float32")[0]; S.LEN[_n] = len(S.WAV[_n]) / SR
o1 = .27; o2 = o1 + S.LEN["ruby_scandal"] + .22; OP = math.ceil((o2 + S.LEN["ruby_sale"] + .28) * FPS) / FPS; OPEN = {"ruby_scandal": o1, "ruby_sale": o2}; S.SAY.update(OPEN)
a1, a2, a3, a5 = OP + .75, OP + 2.55, OP + 4.15, OP + 4.15 + 159 / 30.; a4 = a5; ST0 = a5; h1 = ST0 + S.END; q1 = h1 + .45; CAIN = sf.read(S.D + "/cain_anybody.wav", dtype="float32")[0]; LC = len(CAIN) / SR; h2 = q1 + LC + .35; h3 = h2 + 1.35; h4 = h3 + .55; h4 = h3 + .35; h5 = round((h4 + .5) * FPS) / FPS
# 18:27: Cain asks who SHE is, Ruby answers about HIM
for _n in ("ruby_know", "ruby_next"): S.WAV[_n] = sf.read("%s/%s.wav" % (S.D, _n), dtype="float32")[0]; S.LEN[_n] = len(S.WAV[_n]) / SR
k1 = h5 + .08; m1 = k1 + S.LEN["ruby_know"] + .18; m2 = m1 + 1.25; k2 = m2 + .1; END = round((k2 + S.LEN["ruby_next"] + .40) * FPS) / FPS; CLOSE = {"ruby_know": k1, "ruby_next": k2}; S.SAY.update(CLOSE); N = round(END * FPS)
PH = (470, 900, 770); PHOTO = cam(Z.ST[0], *PH)
def lay(img, f, a): a = a[..., None].astype(np.float32) / 255.; return np.uint8(img * (1 - a) + f * a + .5)
def lids(img, eyes, s, skin, k=1.):
    """0 open, 1 half, 2 shut, over painted eyes (x, y, rx, ry)."""
    if not s: return img
    z = 8; P = lambda x, y: (int(x * z), int(y * z)); q = tuple(int(v) for v in skin) + ((255,) if img.shape[2] == 4 else ()); ink = (26, 20, 30, 255)[:img.shape[2]]
    for x, y, rx, ry in eyes:
        cv2.ellipse(img, P(x, y), P(rx, ry), 0, *((180, 360) if s == 1 else (0, 360)), q, -1, cv2.LINE_AA, 3); g = max(2, int(6 * k))
        cv2.ellipse(img, P(x, y + (0 if s == 1 else ry * .3)), P(rx, ry * (.12 if s == 1 else .35)), 0, 0, 180, ink, g, cv2.LINE_AA, 3)
    return img
def blink(u, *at): return next(((1, 2, 2, 2, 1)[int((u - t) * 30 + 1e-6)] for t in at if 0 <= u - t < .165), 0)


# ---- 0 who the film is about
# order 55 (19:10): her arm goes through drawings, nothing is bent, she does not sway. Each drawing gives only its arm, over her library picture with the live face
def _arm(n):
    q = cv2.imread(os.path.join(Z.F.H, "wom_zoe/ruby_open/%s.jpg" % n))
    if n == "half": cv2.polylines(q, [np.int32([(597, 890), (612, 872), (632, 860), (649, 859)]) * 8], False, (20, 26, 40), 6, cv2.LINE_AA, 3)      # the hem of the sleeve
    return cv2.resize(q, (W, HH), interpolation=cv2.INTER_CUBIC)
ARM = {n: _arm(n) for n in ("wag", "rub1", "rub2", "half")}; _am = {}
def armed(o, face, n):
    """the picture o of her library pose `face` with the arm of drawing n."""
    if n not in ARM: return o
    if face != "R05": q = S.ruby("R05", 0.)[0]; q[:600, :760] = o[:600, :760]; o = q; face = "R05"        # all drawings were made on R05's body: her head stays, the body is that one
    if (face, n) not in _am:
        m = np.uint8(cv2.absdiff(ARM[n], S.ruby(face, 0., None, 0., False, 0., False)[0]).max(2) > 26); m[:, :640] = 0; m[:615, :800] = 0; m[:560] = 0; m[1400:] = 0; m = cv2.morphologyEx(cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8)), cv2.MORPH_OPEN, np.ones((8, 8), np.uint8)); m = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (19, 19))); _am[face, n] = cv2.GaussianBlur(m * 255, (5, 5), 0)
    return lay(o, ARM[n], _am[face, n])
GO = ((0., "R05", "R05"), (.27, "R05", "wag"), (.40, "R05", "R05"), (.53, "R05", "wag"), (.67, "R05", "R05"), (.80, "R05", "wag"), (.93, "R05", "R05"), (o2 - .27, "R05", "half"), (o2 - .17, "R04", "half"), (o2 - .07, "R04", "R04"), (o2 + .23, "R04", "half"), (o2 + .33, "R04", "R04"))
_s = o2 + .74; GO += ((_s - .10, "R04", "rub1"),) + tuple((_s + .10 * i, "R04", ("rub2", "rub1")[i % 2]) for i in range(8)) + ((_s + .80, "R04", "half"), (_s + .87, "R04", "R04"))
# 29 Dec 07:01, Tomas's green screen clips of Ruby (from our drawing R01, same size to the pixel), keyed over our own sharp studio. c = his third clip, a = his first (0.9256 of its size)
RPL = cv2.resize(cv2.imread(os.path.join(Z.F.H, "wom_zoe/ruby_studio_plate.png")), (W, HH), interpolation=cv2.INTER_AREA); _gk = {}; RPL2 = cv2.warpAffine(RPL, np.float32([[1.1, 0, -106], [0, 1.1, -70]]), (W, HH), flags=cv2.INTER_CUBIC)
def gr(n, cam2=False):
    if n not in _gk:
        L_ = lambda k: cv2.imread(os.path.join(Z.F.H, "wom_zoe/ruby_green/%s.png" % k)); q = L_(n)
        if n[0] == "a":
            q = cv2.warpAffine(q, np.float32([[.9256, 0, -26.06], [0, .9256, -45.7]]), (720, 1280), flags=cv2.INTER_AREA, borderValue=(4, 166, 68)[::-1]); q = np.uint8(np.clip(q * np.float32([1.035, 1.045, 1.03]), 0, 255)); hem = lambda z: 1040 + int(np.nonzero(z[1040:1099, 235:265].max(2).mean(1) < 110)[0][-1]) + 1; h, c = hem(q), L_("c001"); hc = hem(c); q[h:] = np.vstack([c[hc:], np.repeat(c[-1:], 99, 0)])[:1280 - h]          # her legs end at its frame: c's legs from the skirt's edge down
        if n[0] == "d": q = np.uint8(np.clip(q * np.float32([1.035, 1.045, 1.03]), 0, 255))
        q = cv2.resize(q, (W, HH), interpolation=cv2.INTER_CUBIC); q = cv2.addWeighted(q, 1.35, cv2.GaussianBlur(q, (0, 0), 1.6), -.35, 0); f = q.astype(np.int16); ex = f[..., 1] - np.maximum(f[..., 0], f[..., 2])
        a = np.clip((66 - cv2.GaussianBlur(ex.astype(np.float32), (0, 0), 1.9)) / 36., 0, 1);          # the clip's colour is half size: the key is smoothed first, or the line has steps
        q[..., 1] = np.minimum(f[..., 1], np.maximum(f[..., 0], f[..., 2]) + 0); m = np.uint8(a > .5); k, l, s, _ = cv2.connectedComponentsWithStats(m); a[(l != 1 + s[1:, 4].argmax()) & (m > 0)] = 0
        if n[0] == 'd' and int(n[1:]) > 170:          # white specks left between her fingers: see through
            wh = np.uint8((f.min(2) > 178) & (f.max(2) - f.min(2) < 42)) * 255; wh[:, :800] = 0; wh[:640] = 0; wh[1160:] = 0; a *= 1 - cv2.GaussianBlur(cv2.dilate(wh, np.ones((5, 5), np.uint8)), (0, 0), .8) / 255.
        _gk[n] = q, np.uint8(a * 255)
    return lay(RPL.copy(), *_gk[n]) if not cam2 else lay(RPL2.copy(), *(cv2.warpAffine(x, np.float32([[1, 0, -104], [0, 1, 0]]), (W, HH)) for x in _gk[n]))
# 07:15 his fourth clip, d: the last two lines and the first two in one breath, so the film's last frame runs into its first
def dk(k, cam2=False, lo=20): k = int(np.clip(round(k * 24) + 1, lo, 212)); return gr("d%03d" % {126: 127, 54: 53, 55: 58, 56: 58, 57: 58}.get(k, k), cam2)          # 208-212: his mouths on the hand of 207 (there her arm drops)
# the lips by dynamic time warping of the clip's own voice against ours (07:22)
RSC = ((-o1, 5.085), (0., 5.23), (.08, 5.33), (.16, 5.45), (.24, 5.59), (.32, 5.79), (.40, 5.99), (.48, 6.15), (.56, 6.28), (.64, 6.39), (.72, 6.49), (.80, 6.58), (.88, 6.66), (.96, 6.70), (1.18, 6.90))
RSA = ((0., 7.24), (.16, 7.39), (.32, 7.57), (.48, 7.75), (.64, 7.91), (.80, 8.06), (.88, 8.12), (1.04, 8.18), (1.12, 8.25), (1.20, 8.37), (1.28, 8.49), (1.36, 8.60), (1.44, 8.70), (1.52, 8.77), (1.60, 8.80))
def said(i, n, tx, x=242): return B.bubble(i, n, tx, (x, 205, 128), (x, 296), (x, 332), avoid=((370, 280, 540, 430),) if n in ("ruby_next", "ruby_sale") else (), now=(x, 332))      # her hand stays in sight
def opening(u):
    if u < o2 - .1: i = dk(float(np.interp(u - o1, *zip(*RSC)))); return said(i, "ruby_scandal", "Tonight, a scandal!") if u >= o1 - .02 else i
    i = dk(float(np.interp(u - o2, *zip(*RSA))), True, 176); z = 1 + .05 * ease((u - o2 - 1.0) / .18)                     # the show's second camera: her money hand clear of the phone's buttons
    if z > 1: i = cv2.warpAffine(i, np.float32([[z, 0, 380 * (1 - z)], [0, z, 592 * (1 - z)]]), (W, HH), flags=cv2.INTER_CUBIC)
    return said(i, "ruby_sale", "A politician for sale!", 190) if u >= o2 - .02 else i
FIRST = opening(0.); KNOW = dk(.80)
RKN = ((-.08, .80), (0., .90), (.85, 1.74), (1.12, 1.95), (1.32, 2.12)); RNX = ((-.1, 2.42), (0., 2.50), (1.76, 4.30), (END - k2 - 1 / FPS, 5.05))
def closing(u):
    """she knows; and on the next show it is the first frame again."""
    n, t, tx, q = ("ruby_know", k1, "I know who he is.", RKN) if u < m1 else ("ruby_next", k2, "And I'll tell you on the next show!", RNX); i = dk(float(np.interp(u - t, *zip(*q))))
    return said(i, n, tx) if t - .02 <= u < t + S.LEN[n] + .12 else i


# ---- 1 the photo, then who takes it
_k = Z.kiosk(); m = np.uint8(cv2.absdiff(_k, Z.ST[0]).max(2) > 14); m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8)); c_, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); m[:] = 0; cv2.drawContours(m, [max(c_, key=cv2.contourArea)], -1, 1, -1); m = cv2.morphologyEx(m, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13)))
KZ, KM = _k, cv2.GaussianBlur(m * 255, (3, 3), 0); C1 = (60, 560, 1130)
def view(u):
    o = PHOTO.copy(); v = min(ease((u - .1) / .12), 1.)
    if v > 0:
        q = o.copy(); g = int(46 + 30 * (1 - v))
        for x, sx in ((g, 1), (W - g, -1)):
            for y, sy in ((g + 170, 1), (HH - g - 170, -1)): cv2.line(q, (x, y), (x + 120 * sx, y), (255, 255, 255), 12); cv2.line(q, (x, y), (x, y + 120 * sy), (255, 255, 255), 12)
        o = cv2.addWeighted(q, v, o, 1 - v, 0)
    s = u - .45                                                                       # the shutter: two dark blades meet and open, no white frame
    if 0 <= s < .2: h = int(HH / 2 * math.sin(math.pi * (s + .017) / .2)); o[:h] = (22, 18, 20); o[HH - h:] = (22, 18, 20)
    return o
# order 56 (20:11): she photographs, looks at it, gets a fright, looks back at him and leaves. Each step is a drawing; only the walk also slides, whole
ZB = cam(Z.ST[0], *C1)
def _girl(n):
    q = cv2.imread(os.path.join(Z.F.H, "wom_zoe/kiosk/%s.jpg" % n)); q = cv2.resize(q, (W, HH), interpolation=cv2.INTER_CUBIC); m = np.uint8(cv2.absdiff(q, ZB).max(2) > 26); m[:530] = 0; m[:, 650 + 100 * (n == "up"):] = 0; m = cv2.morphologyEx(cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)), cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
    if n[0] == "w":                                                                  # behind her Gemini redrew the poster and the man's hand: her head by its own colours, and nothing of him beside her bag
        h = cv2.cvtColor(q, cv2.COLOR_BGR2HSV); m[:1135, 500:] = 0; z = m[1135:1420, 500:]; z[(h[1135:1420, 500:, 1] > 150) & (h[1135:1420, 500:, 2] > 60)] = 0; z[:] = cv2.morphologyEx(z, cv2.MORPH_OPEN, np.ones((9, 9), np.uint8)); c = np.uint8(((h[..., 0] > 78) & (h[..., 0] < 98) & (h[..., 1] > 70) & (h[..., 2] > 90)) | ((h[..., 0] > 4) & (h[..., 0] < 20) & (h[..., 1] > 40) & (h[..., 1] < 165) & (h[..., 2] > 150)))
        c[:, 520:] = 0; c = cv2.morphologyEx(c, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)); k, l, st, _ = cv2.connectedComponentsWithStats(cv2.morphologyEx(c[:1000], cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8))); g = np.uint8(l == 1 + st[1:, 4].argmax()); ct, _ = cv2.findContours(g, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); cv2.drawContours(g, ct, -1, 1, -1); m[:960] = cv2.dilate(g, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13)))[:960]
    k, l, st, _ = cv2.connectedComponentsWithStats(m); m = np.uint8(l == 1 + st[1:, 4].argmax()); k, l, st, _ = cv2.connectedComponentsWithStats(1 - m)
    for c in range(1, k):
        if st[c, 4] < 2600: m[l == c] = 1
    m = cv2.erode(m, np.ones((3, 3), np.uint8)); return q, cv2.GaussianBlur(m * 255, (3, 3), 0)
GIRL = {n: _girl(n) for n in ("up", "scare", "look", "walk1", "walk2")}
DO = ((0., "up"), (.40, None), (.62, "scare"), (.95, "look"), (1.17, "walk1"), (1.30, "walk2"), (1.43, "walk1"), (1.57, "walk2"), (1.70, "walk1")); GO1 = 1.17
def kiosk(u):
    v = u - a1; n = [q for t, q in DO if t <= v + 1e-6][-1]; x, y, w = C1; k = W / w
    if n is None: M = np.float32([[k, 0, -x * k], [0, k, -y * k]]); return lay(ZB, cv2.warpAffine(KZ, M, (W, HH), flags=cv2.INTER_AREA), cv2.warpAffine(KM, M, (W, HH)))
    q, m = GIRL[n]
    if n[0] == "w": s = 1.16; M = np.float32([[s, 0, -60 - 900 * (v - GO1)], [0, s, 552 - 584 * s]]); q, m = (cv2.warpAffine(z, M, (W, HH), flags=cv2.INTER_LINEAR) for z in (q, m))
    return lay(ZB, q, m)
    v = u - a1; f = KZ.copy(); lids(f, ((435, 1396, 33, 28), (531, 1402, 24, 27)), blink(u, a1 + .85), np.median(KZ[1440:1446, 420:440].reshape(-1, 3), 0), .9); dy = 16 * ease(v / .2) - 16 * ease((v - .95) / .35) + 3.5 * math.sin(2 * math.pi * v / 1.5); x, y, w = C1; k = W / w; M = np.float32([[k, 0, -x * k], [0, k, (dy * 1. - y) * k]]); p = cam(Z.ST[0], *C1); return lay(p, cv2.warpAffine(f, M, (W, HH), flags=cv2.INTER_AREA), cv2.warpAffine(KM, M, (W, HH)))


# ---- 2 nobody looks: she pulls the page down once more, and it is still 0
_i = Z.L("episodes/04-first-contract/set/set_gemini/insert/33_insert_waitress_shifted.png"); _p = cv2.resize(cam(Z.ST[0], *PH)[60:60 + 1149], (940, 1000), interpolation=cv2.INTER_AREA)
def phone(u):
    v = u - a2; pull = 190 * ease((v - .10) / .25) * (1 - ease((v - .62) / .14)); s = np.full((HH, W, 3), (250, 247, 246), np.uint8)
    if pull > 20: cv2.ellipse(s, (540, int(pull * .55) + 40), (44, 44), v * 700, 0, 280, (150, 140, 138), 13, cv2.LINE_AA)
    t = np.full((HH, W, 3), (250, 247, 246), np.uint8); t[210:1210, 70:1010] = _p; cv2.rectangle(t, (70, 210), (1010, 1210), (190, 186, 184), 4); t = Z.text(t, "MY VIDEO", 540, 140, 84, (.12, .12, .15)); z = 1 + .22 * math.sin(math.pi * min(1, max(0, (v - .74) / .2)))
    if not .30 < v < .74: t = Z.text(t, "0", 540, 1590 + (z - 1) * 150, 400 * z, (.88, .11, .2))
    t = Z.text(t, "VIEWS", 540, 1790, 170, (.1, .1, .12)); d = int(pull); s[d if d < 20 else d + 0:] = t[:HH - d] if d else t
    q = np.float32([(782, 1072), (1164, 1092), (1116, 1908), (734, 1872)]); M = cv2.getPerspectiveTransform(np.float32([(0, 0), (W, 0), (W, HH), (0, HH)]), q); h, w = _i.shape[:2]; m = cv2.erode(cv2.warpPerspective(np.full((HH, W), 255, np.uint8), M, (w, h), flags=cv2.INTER_AREA), np.ones((5, 5), np.uint8)); r = lay(_i, cv2.warpPerspective(cv2.GaussianBlur(s, (0, 0), 1.2), M, (w, h), flags=cv2.INTER_LINEAR), m); e = ease(v / 1.5); return cam(r, 130 + 60 * e, 560 + 60 * e, 1130 - 90 * e)


# ---- 3 DOWNTIME: the photo for money, Tomas's own film of 28 Dec 16:37 (Zoe_Ruby.mp4, 159 frames), its different pictures in wom_zoe/handover
import json; HD = os.path.join(Z.F.H, "wom_zoe/handover"); HT = json.load(open(HD + "/times.json")); _h = {}
def hand(u):
    n = HT[min(158, max(0, int((u - a3) * FPS + 1e-4)))]
    if n not in _h: _h.clear(); _h[n] = cv2.imread(HD + "/%02d.jpg" % n)
    return _h[n].copy()


# ---- 4-6 the studio, order 57 (20:30): Ruby hides her eyes and peeks, the anonymous Zoe waves at the camera. Drawings only, nobody sways
def _st(n):
    q = cv2.imread(os.path.join(Z.F.H, "wom_zoe/studio/%s.jpg" % n))
    if n in ("cover", "peek"): cv2.line(q, (612, 632), (547, 672), (20, 26, 40), 8, cv2.LINE_AA)          # the under-edge of the sleeve
    return cv2.resize(q, (W, HH), interpolation=cv2.INTER_CUBIC)
STU = {n: _st(n) for n in ("cover", "peek", "wave1", "wave2")}; _sm = {}
def over(o, base, n, zone):
    """drawing n over o, only where it differs from the picture it was made from, inside the zones."""
    if n not in _sm:
        m = np.uint8(cv2.absdiff(STU[n], base).max(2) > 26); k = np.zeros_like(m)
        for x0, y0, x1, y1 in zone: k[y0:y1, x0:x1] = 1
        m = cv2.morphologyEx(cv2.morphologyEx(m * k, cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8)), cv2.MORPH_OPEN, np.ones((7, 7), np.uint8)); m = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (19, 19))) * k; _sm[n] = cv2.GaussianBlur(m * 255, (5, 5), 0)
    return lay(o, STU[n], _sm[n])
def rub(p, a, c, l, bl=False):
    i, P = S.ruby(p, 0., c, l, bl)
    return (over(S.ruby("R05", 0., c, l)[0], S.ruby("R05", 0., None, 0., False, 0., False)[0], a, ((160, 200, 1080, 505), (640, 505, 1080, 1400))) if a in STU else armed(i, p, a)), P
def zo(a, strap, sy=0.):
    i = S.ZC[a].copy() if isinstance(a, int) else over(S.ZC[0].copy(), S.ZC[0], a, ((90, 120, 800, 1420),)); Z.square(i, *((352, 350, 340, 146) if a == 1 else (384, 340, 304, 130)))
    if strap: y = int(1290 + sy); cv2.rectangle(i, (90, y), (990, y + 130), (40, 30, 170), -1); cv2.rectangle(i, (90, y), (990, y + 130), (236, 244, 250), 8); i = Z.text(i, strap, 540, y + 92, 74, (1, .97, .9))
    return i
pick = lambda q, v: [g[1:] for g in q if g[0] <= v + 1e-6][-1]
WIT = ((-9., "R01", "R01"), (.30, "R05", "half"), (.40, "R05", "cover"), (1.02, "R05", "peek"), (1.32, "R05", "cover"), (1.42, "R05", "peek"))
WHO = ((-9., "R05", "R05"), (.07, "R05", "half"), (.17, "R04", "R04"), (.42, "R04", "half"), (.52, "R04", "R04"))
THX = ((-9., "R05", "half"), (.10, "R07", "R07"), (.43, "R05", "half"), (.53, "R07", "R07"))
WAVE = ((0., 0),) + tuple((.20 + .15 * i, ("wave1", "wave2")[i % 2]) for i in range(12)); OUT = ((0., "wave1"), (.15, "wave2"), (.30, "wave1"), (.45, "wave2"), (.72, 1), (1.05, 3))
TAKE = {"ruby_witness": ("c", 5, 74, (-.42, .17), (-.22, .20), (-.10, .36), (0., .54), (.16, .75), (.32, .96), (.48, 1.18), (.64, 1.38), (.80, 1.62), (.96, 1.87), (1.12, 2.05), (1.28, 2.22), (1.40, 2.30), (1.72, 2.55)), "ruby_who": ("a", 112, 148, (-.1, 4.63), (.05, 4.64), (.65, 5.15), (1.04, 5.60)), "ruby_thanks": ("c", 174, 213, (-.1, 7.21), (0., 7.29), (.80, 8.10), (1.21, 8.50))}
S.c1 = .30          # the finger on her lips: half of what it was, a still
def studio(u):
    if u < S.c1 or S.c4 <= u < S.c5: return S.at(u) if u >= S.c1 else S.ruby("R12" if u < .20 else "R19", 0., talk=False)[0]
    if S.c2 <= u < S.c3: v = u - S.c2; return zo(pick(WAVE, v)[0], "???" if v > .5 else None, 700 * (1 - ease((v - .5) / .2)))
    if u >= S.c6: v = u - S.c6; f = .55; return zo(pick(OUT, v)[0], "???" if v < f else "WAITRESS, DOWNTIME", 230 * (ease((v - f + .12) / .12) if v < f else 1 - ease((v - f) / .14)) * (v > f - .12))
    n, t, tx, q = ("ruby_witness", S.w1, "Our witness is anonymous.", WIT) if u < S.c2 else ("ruby_who", S.w2, "Who is he?", WHO) if u < S.c4 else ("ruby_thanks", S.w4, "Thank you, Zoe.", THX); T_ = TAKE[n]; i = gr("%s%03d" % (T_[0], int(np.clip(round(float(np.interp(u - t, *zip(*T_[3:]))) * 24) + 1, T_[1], T_[2])))); P = lambda x, y: (x, y)
    if n == "ruby_who": z = 1 + .10 * ease((u - t + .02) / .16) + .08 * ease((u - t - .30) / .55); i = cv2.warpAffine(i, np.float32([[z, 0, 480 * (1 - z)], [0, z, 640 * (1 - z)]]), (W, HH), flags=cv2.INTER_CUBIC)          # she stands still in this take: the camera leans in to the question
    return S.bubble(i, n, tx, (445, 430, 270), (463, 640), (463, 707), P(463, 700)) if u >= t - .02 else i


# ---- 7 the Cains at home
def up(img, f, k, x, y, piv, foot, s, a=0.):
    """put() with the figure s times taller, its foot line fixed: the breath."""
    M = cv2.getRotationMatrix2D((0, 0), a, k); p = M[:, :2] @ np.float64(piv); M[:, 2] = (x - p[0], y - p[1]); T = np.float64([[1, 0, 0], [0, s, foot * (1 - s)], [0, 0, 1]]); M = (T @ np.vstack([M, [0, 0, 1]]))[:2]; g = f.astype(np.float32); g[..., :3] *= g[..., 3:] / 255.; r = cv2.warpAffine(g, M, (W, HH), flags=cv2.INTER_CUBIC).clip(0, 255); q = r[..., 3:] / 255.; img[:] = (img * (1 - q) + r[..., :3]).clip(0, 255); return img
LF.BREATH["cain"] = (0, (h1 + .30) / 3. + .2); LF.BLINK["cain"] = [h1 + .12, h2 + .55]; WG.LIES = (); _c = LF.c; LF.CUE["cain"] = [_c(0., 1)]
REACT = 5; LCAIN = S.LIPS["cain_anybody"]; TVR = (295, 456, 490, 275)
def plate(q): return K.P.s2_tv.on_plate(K.bare(), q, hang=False, std=K.FLAT_TV)
_z = Z.zoe(0, True, None, 1.75, 500); TV_Z = plate(cv2.resize(_z[470:1077], (1280, 720), interpolation=cv2.INTER_AREA)); _t = cv2.copyMakeBorder(cv2.resize(KNOW, (405, 720), interpolation=cv2.INTER_AREA), 0, 0, 437, 438, cv2.BORDER_WRAP); _pl = cv2.resize(cv2.imread(os.path.join(Z.F.H, "wom_zoe/ruby_studio_plate.png")), (405, 720), interpolation=cv2.INTER_AREA)[:, ::-1]; _t[:, 32:437] = _pl; _pr = _pl.copy(); _pr[385:] = np.median(_pl[385:], 1, keepdims=True); _t[:, 842:1247] = _pr; _t[:, :32] = _pl[:, ::-1][:, -32:]; _t[:, 1247:] = _pr[:, -33:]; TV_P = plate(_t); FD = os.path.join(Z.F.H, "wom_zoe/family")
def fam(n, x0, eyes=None):
    """a Gemini cut of the same room (order 53a, 18:45) at its place, open / half / shut lids."""
    i = cv2.imread("%s/%s.png" % (FD, n)); o = []
    for s in (0, 1, 2) if eyes else (0,): p = i.copy(); lids(p, eyes[0] if eyes else (), s, np.median(i[eyes[1][1]:eyes[1][1] + 6, eyes[1][0]:eyes[1][0] + 14].reshape(-1, 3), 0) if eyes else 0, 1.1); o.append(cv2.warpAffine(p, np.float32([[.75, 0, x0], [0, .75, 893.75]]), (W, HH), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE))
    return o
def reg(x0, x1): m = np.zeros((HH, W), np.uint8); m[902:1560, x0:x1] = 255; m = cv2.GaussianBlur(m, (15, 15), 0); m[902:1550, :5] = 255 * (x0 == 0); m[902:1550, -5:] = 255 * (x1 == W); return m
SUZ = {1: fam("suzan_1", 0, (((152, 282, 46, 24), (293, 282, 46, 24)), (215, 200))), 2: fam("suzan_2", 0, (((152, 284, 46, 24), (293, 284, 46, 24)), (215, 200))), 3: fam("suzan_3", 0)}; BOY = {1: fam("boy_1", 540, (((455, 343, 42, 42), (580, 343, 42, 42)), (510, 300))), 2: fam("boy_2", 540)}; RS, RB_ = reg(0, 344), reg(772, W)
REF = cv2.imread(FD + "/home_ref.jpg"); _fm = {}
def drawn(o, n, x0, x1, y0=1040):
    """order 58 (20:47): a Gemini drawing over the family, only where it differs from the still it was made from. Nobody breathes by bending any more."""
    if n not in _fm:
        q = cv2.warpAffine(cv2.imread("%s/%s.jpg" % (FD, n)), np.float32([[1.17391, 0, 0], [0, 1.17391, 586.96]]), (W, HH), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); m = np.uint8(cv2.absdiff(q, REF).max(2) > 30); k = np.zeros_like(m); k[y0:1500, x0:x1] = 1; h = cv2.cvtColor(q, cv2.COLOR_BGR2HSV); H_, S_ = h[..., 0], h[..., 1]
        if n == "cain_point": k[1436:] = 0; k[1436:1470, 726:818] = 1                       # only his elbow comes over the table's edge
        else:                                                                               # his sleeves are his: they must not stay when he goes under the table
            s = np.uint8(((H_ > 105) & (H_ < 125) & (S_ > 150)) | (((H_ < 5) | (H_ > 174)) & (S_ > 175))); s[:, :285] = 0; s[:, 815:] = 0; s[:1220] = 0; k[cv2.dilate(cv2.morphologyEx(s, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)), np.ones((19, 19), np.uint8)) > 0] = 0; k[1390:, 326 if x0 == 0 else 772:772 if x0 == 0 else 806] = 0
        m = cv2.morphologyEx(cv2.morphologyEx(m * k, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)), cv2.MORPH_OPEN, np.ones((7, 7), np.uint8)); m = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (17, 17))) * k
        if n == "cain_point": m[1400:1438, 660:806] = 1
        if n == "boy_hide":                                                             # Cain hid this elbow in the drawing: it is his other elbow, turned over
            f_ = cv2.warpAffine(q, np.float32([[-1, 0, 1876], [0, 1, 0]]), (W, HH), borderMode=cv2.BORDER_REPLICATE); h = cv2.cvtColor(f_, cv2.COLOR_BGR2HSV); s = np.uint8((h[..., 0] > 16) & (h[..., 0] < 34) & (h[..., 1] > 120) & (h[..., 2] > 150)); s = cv2.morphologyEx(s, cv2.MORPH_CLOSE, np.ones((13, 13), np.uint8)); s = cv2.dilate(s, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (11, 11)))
            z = np.s_[1296:1437, 760:884]; b = TV_Z.copy(); b[s > 0] = f_[s > 0]; q[z] = b[z]; m[z] = 1
            pl = lambda p, w, c=(18, 24, 66): cv2.polylines(q, [np.int32([((740 + x_ / 5.) * 16, (1240 + y_ / 5.) * 16) for x_, y_ in p])], False, c, w, cv2.LINE_AA, 4)      # the joins, drawn over
            Y_ = tuple(int(c) for c in q[1322, 838]); cv2.fillPoly(q, [np.int32([(740 + x_ / 5., 1240 + y_ / 5.) for x_, y_ in ((440, 262), (560, 285), (690, 262), (735, 300), (735, 325), (700, 322), (670, 330), (490, 322), (420, 330))])], Y_, cv2.LINE_AA)
            pl(((415, 180), (400, 230), (400, 300), (385, 390), (330, 540)), 3); pl(((437, 215), (480, 250), (540, 272), (590, 268)), 3); pl(((668, 335), (690, 400), (672, 480)), 3); pl(((715, 325), (800, 370)), 2)
            pl(((380, 850), (440, 862), (510, 845), (580, 800), (632, 745), (652, 680)), 3); pl(((640, 780), (622, 985)), 3); m[1236:1300, 815:890] = 1
        _fm[n] = q, cv2.GaussianBlur(m * 255, (5, 5), 0)
    return lay(o, *_fm[n])
SZ = ((h1, "suzan_sip"), (h1 + .30, "suzan_mug"), (q1 + 1.0, "suzan_sip"), (h2 + .62, "suzan_mug"), (h3 + .05, "suzan_sip"), (h4 + .3, "suzan_mug"), (m1 + .62, "suzan_sip")); BY = ((h1, None), (h2 + .72, "boy_hide")); PT = ((h1, 0), (h1 + .20, 1), (q1 + .12, 0), (q1 + .30, 1), (q1 + .55, 0), (q1 + .70, 1), (q1 + .95, 0), (q1 + 1.10, 1), (q1 + LC + .10, 0)); FACE = ((h1, 1), (h2 + .10, 3), (h2 + .62, -3), (h3 + .1, 4), (h5, REACT)); at_ = lambda q, u: [n for t, n in q if t <= u + 1e-6][-1]
Y_F = S.Y_
fc = lambda x, y: (560 + (x - 154.5) * 2.25, 1438 + (y - 276) * 2.25); G = LF.G; fq = lambda how, p, t=None: fc(*(v * G for v in LF.point("cain", (p[0] / G, p[1] / G), t)))
# 29 Dec 06:29, Tomas's own clip for Cain's question (from our first and last frame). Walls, TV and tablecloth stay our sharp plate; the mouth follows our voice with this clip's own mouths
_cc = {}
def cclip(k):
    if k not in _cc: _cc[k] = cv2.imread(os.path.join(Z.F.H, "wom_zoe/cain_clip/%03d.jpg" % k))
    return _cc[k]
MO = {"C": 27, "E": 35, "M": 31, "A": 29, "O": 33, "U": 21}
def asks(u):
    v = u - h1; w = np.interp(v, (0, .45, 1.97, h3 - h1, h5 - h1), (.10, .70, 2.58, 4.30, 4.80)); k = int(np.clip(round(w * 24) + 1, 1, 121)); q = cclip(k).copy(); s = u - q1
    c = next((c for x, y, c in LCAIN if x <= s + .03 < y), "M" if 0 <= s < LC else None)
    if c:
        d = cclip(MO[c]); T = d[722:754, 322:388]; R = cv2.matchTemplate(q[702:784, 296:416], T, cv2.TM_CCOEFF_NORMED); _, sc, _, (tx, ty) = cv2.minMaxLoc(R); dx, dy = tx + 296 - 322, ty + 702 - 722
        if sc > .8: e = np.zeros(q.shape[:2], np.uint8); cv2.ellipse(e, (354 + dx, 777 + dy), (43, 23), 0, 0, 360, 255, -1); q = lay(q, cv2.warpAffine(d, np.float32([[1, 0, dx], [0, 1, dy]]), (720, 1280), borderMode=cv2.BORDER_REPLICATE), cv2.GaussianBlur(e, (9, 9), 0))
    q = cv2.resize(q, (W, HH), interpolation=cv2.INTER_CUBIC); q = cv2.addWeighted(q, 1.35, cv2.GaussianBlur(q, (0, 0), 1.6), -.35, 0)
    if "m" not in _cc: m = np.zeros((HH, W), np.uint8); m[812:1496] = 255; _cc["m"] = cv2.GaussianBlur(m, (1, 25), 0)
    return lay((TV_P if u >= h3 else TV_Z).copy(), q, _cc["m"])
def home(u):
    LF.NOW[0] = u; tv = TV_P if u >= h3 else TV_Z; o = tv.copy(); ns = 1 if u < h2 + .12 else 2 if u < m1 + .50 else 3; nb = 1 if u < h2 + .30 else 2
    o = lay(o, SUZ[1][0], RS); o = drawn(o, at_(SZ, u), 0, 344); b = at_(BY, u); o = lay(o, BOY[1][blink(u, h1 + .2, h1 + 1.2, h1 + 2.1) if not b else 0], RB_)
    if b: o = drawn(o, b, 772, W)
    table = o[1438:].copy()
    v = u - q1; code, loud = None, 0.
    if -.03 <= v < LC: i = int(max(0, v) * SR); loud = min(1., float(np.sqrt((CAIN[max(0, i - 700):i + 700] ** 2).mean())) / .16); code = next((c for x, y, c in LCAIN if x <= v + .03 < y), None)
    F3.cain_talks(code, loud); K.cain, f = F3._cain, K.cain; m, ln = f(abs(at_(FACE, u)), 2.25); dk = int(425 * ease((u - m1 - .38) / .22) - 26 * math.sin(math.pi * min(1, max(0, (u - m1 - .60) / .2)))) if u >= m1 else 0; K.V.blit(o, m, int(560 - m.shape[1] / 2), int(1438 - ln) + dk)       # he goes down behind the table, the wig stays in sight
    if at_(FACE, u) < 0:                                                              # to the boy: his own painted eyes the other way round
        for ex in (507, 607): e = np.zeros((HH, W), np.uint8); cv2.ellipse(e, (ex, 1088), (35, 25), 0, 0, 360, 255, -1); e = cv2.GaussianBlur(e, (5, 5), 0); g_ = o.copy(); g_[1055:1121, ex - 45:ex + 45] = o[1055:1121, ex - 45:ex + 45][:, ::-1]; o = lay(o, g_, e)
    if at_(PT, u): o[1438:, 640:830] = table[:, 640:830]; o = drawn(o, "cain_point", 640, 830, 1090)
    if dk > 0: o[1438:] = table
    if u < h5: o = asks(u)
    if q1 - .02 <= u < h2:
        low = max(fq("", (152, 172), q1 + (h2 - q1) * i / 24.)[1] for i in range(25)); mw, B.speech.MAX_W[0] = B.speech.MAX_W[0], 200; o = S.bubble(o, "cain_anybody", "Anybody know who she is?", (*fc(152, 118), 118 * 1.), fq("", (152, 153)), (fc(152, 172)[0], low), fq("", (152, 172))); B.speech.MAX_W[0] = mw
    if h3 <= u < h5:
        x, y, w, h = TVR; w1 = h * 9 / 16.; x1 = x + w / 2. - w1 / 2; t = min(1., (u - h4) / (h5 - 1 / FPS - h4)); e = 0 if t <= 0 else t * t * (3 - 2 * t); ww = W * (w1 / W) ** e; r = (W - ww) / (W - w1); X, Y = x1 * r, y * r; k = W / ww
        if e: o = cam(o, X, Y, ww); M = np.float32([[w1 / W * k, 0, (x1 - X) * k], [0, h / HH * k, (y - Y) * k]]); a = cv2.warpAffine(np.full((HH, W), 255, np.uint8), M, (W, HH), flags=cv2.INTER_AREA); o = lay(o, cv2.warpAffine(KNOW, M, (W, HH), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE), a)
    return o


def at(u):
    if u < OP: return opening(u)
    if u < a1: return view(u - OP)
    if u < a2: return kiosk(u)
    if u < a3: return phone(u)
    if u < a5: return hand(u)
    if u < h1: return studio(u - ST0)
    return home(u) if u < h5 or m1 <= u < m2 else closing(u)


# ---- the sound: voices and Ruby's theme are real files; every effect and the plucked line before the studio are synthesised
def sound(out):
    import wom_03_sound_v1 as SD, subprocess; y, bp, T_, noise = SD.syn, SD.bp, SD.T_, SD.noise; n = int(END * SR); V, M, X = (np.zeros(n + 2 * SR) for _ in range(3))
    def pt(x, a, t, g=1.): s = int(round(t * SR)); x[s:s + len(a)] += a[:len(x) - s] * g
    for k, t in S.SAY.items(): pt(V, S.WAV[k], t if k in OPEN or k in CLOSE else ST0 + t, 1.4)
    pt(V, CAIN, q1, 1.4)
    d = lambda f, g: (lambda t: (np.sin(2 * np.pi * f * t) + .5 * np.sin(4 * np.pi * f * t) * np.exp(-6 * t) + .25 * np.sin(6 * np.pi * f * t) * np.exp(-12 * t)) * np.exp(-6.5 * t) * np.clip(t / .004, 0, 1) * g)(T_(.8))
    for i, f in enumerate((110, 0, 130.8, 0, 146.8, 0, 155.6, 146.8, 110, 0, 130.8, 0, 146.8, 164.8, 155.6, 0, 110, 0, 130.8, 0, 146.8, 0, 155.6, 164.8, 110, 0, 130.8, 0, 146.8, 164.8, 174.6, 185, 110, 0, 130.8, 0)):
        t = a1 + .05 + i * .25
        if f and t < a5 - .1: pt(M, d(f, .20) + d(2 * f, .06), t)
    th = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", os.path.join(Z.S2, "music-bank/ruby/good-morning-ruby-theme-a.mp3"), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout, np.float32).astype(float); L_ = h4 + .5 - ST0; x = np.r_[th[:12 * SR], th[4 * SR:12 * SR]][:int(L_ * SR)]; t = np.arange(len(x)) / SR; hm = h1 - ST0; w = 1 / (1 + np.exp(-(t - hm) * 400)); tel = bp(x, 450, 3000) * .5; pt(M, x * .34 * (1 - w) + tel * .34 * w * np.interp(t, [0, h3 - ST0 - .02, h3 - ST0 + .02, L_], [1, 1, 0, 0]), ST0)       # in his room it comes out of the TV, and stops when the photo is up
    x = np.r_[th, th][int(4 * SR):int((4 + END - h5) * SR)]; t = h5 + np.arange(len(x)) / SR; w = ((t >= m1) & (t < m2)).astype(float); w = np.convolve(w, np.ones(240) / 240, 'same'); pt(M, (x * (1 - w) + bp(x, 450, 3000) * .5 * w) * .34 * np.interp(t, [h5, h5 + .02, END - .12, END], [0, 1, 1, 0]), h5)
    x = th[:int(OP * SR)] * np.interp(np.arange(int(OP * SR)) / SR, [0, .02, OP - .12, OP], [0, 1, 1, 0]); pt(M, x * .34, 0.)
    e = np.sqrt(SD.sg.sosfiltfilt(SD.sg.butter(2, 6, fs=SR, output="sos"), V ** 2).clip(0)); M *= 1 - .6 * np.clip(e / .05, 0, 1)
    snap = lambda: np.r_[y.click(.5) + 0, np.zeros(int(.05 * SR)), y.click(.6)]
    pt(X, bp(snap(), 700, 7000) * 2.2, OP + .45); pt(X, y.thup(), OP + .46, .5); pt(X, y.cloth(.18), a1 + .36, .8); pt(X, y.cloth(.15), a1 + .62, 1.); [pt(X, y.thup(), a1 + t_, .5) for t_ in (1.22, 1.47, 1.73)]; pt(X, y.rub(.25), a2 + .1, 1.6); pt(X, y.pop(False), a2 + .74, .8); pt(X, y.thup(), a2 + .78, .7); H = lambda f: a3 + f / 30.
    for f in (3, 9): pt(X, y.thup(), H(f), .35)
    pt(X, y.thup(), H(13), .8); pt(X, y.rub(.12), H(14), 1.2); pt(X, y.rub(.18), H(36), 1.4); pt(X, y.thup(), H(47), .6); pt(X, y.rub(.35), H(65), 2.4); pt(X, y.flutter(.3), H(79), 1.); pt(X, y.thup(), H(88), .6); pt(X, y.thup(), H(110), .7); pt(X, y.rub(.25), H(128), 1.6); pt(X, y.cloth(.2), H(139), .8)
    for t in (S.c2 + .5, S.c6 + .43): pt(X, y.whoosh(.2, 400, 2200), ST0 + t, .8); pt(X, y.thup(), ST0 + t + .13, 1.5)
    for t in (.15, .65, 1.15): pt(X, y.clock(), h2 + t, 1.)
    pt(X, y.click(.3), h3, 1.); pt(X, y.whoosh(h5 - h4 + .1, 250, 2200), h4, .8); pt(X, y.whoosh(.25, 250, 1500), m1 + .38, .8); pt(X, y.thup(), m1 + .60, 2.)
    A = bp(noise(END + 2), 120, 900); u = np.arange(len(A)) / SR; A = A / A.std() * np.interp(u, [OP - .05, OP + .05, a3 - .05, a3 + .05, a5 - .05, a5 + .05, h1, END - .5, END], [.004, .012, .012, .009, .009, .004, .003, .003, .004]); x = (V + M + X + A[:len(V)])[:n]; x[:SR // 4] += (V + M + X)[n:n + SR // 4]; g = .89 / np.abs(x).max(); sf.write(out, x * min(1, g), SR)
    [sf.write(out[:-4] + "_%s.wav" % k, q[:n] * min(1, g), SR) for k, q in (("voice", V), ("music", M), ("fx", X))]


if __name__ == "__main__":
    print("%.2f s, %d frames" % (END, N), dict(a1=a1, a2=a2, a3=a3, a4=a4, studio=ST0, h1=round(h1, 2), h2=round(h2, 2), h3=round(h3, 2), h4=round(h4, 2)))
    if ARGS and ARGS[0] == "sound": sound(ARGS[1])
    elif ARGS:
        a, b, o = int(ARGS[1]), int(ARGS[2]), ARGS[3]; os.makedirs(o, exist_ok=True); w = 540 if os.environ.get("W540") else 1080
        for f in range(a, min(b, N)): i = at(f / FPS); cv2.imwrite("%s/%05d.jpg" % (o, f), i if w == W else cv2.resize(i, (w, w * 16 // 9), interpolation=cv2.INTER_AREA), [1, 96])
        print("FAULTS", len(B.FAULT), sorted(set(B.FAULT))[:6])
