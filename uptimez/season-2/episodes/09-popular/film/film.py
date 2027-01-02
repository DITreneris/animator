"""E09 Popular, the film shot by shot at 24 fps: python3 film.py [shot ...] -> f/<shot>.mp4 (540) ; the night's shots are nightmove.py, client3.py, move35.py. SH = order and length; VO = which line starts when in its shot."""
import where as WH
import sys; sys.path.insert(0, WH.E); WHAT = sys.argv[1:]; sys.argv = ["x"]
import stills6 as T, stills4 as S, lines2 as L, don_sheet as D, don_curl as C, key as Q, motion as M, ending as EN, pluck_move as P, tv_asset as TV, say as Y, move7 as M7, cv2, cairo, numpy as np, soundfile as sf, subprocess, os
from functools import lru_cache
W, H, FPS, E = 1080, 1920, 24, WH.E; ez = P.ez; I = S.Cam(1, 0, 0, 0, 0); img = lambda p: cv2.imread(E + p, -1)
SH = [("1a", 1.5), ("1c", 1.8), ("2a", 2.65), ("2c", 2.0), ("2b", 1.9), ("3a", 2.45), ("3q", 1.7), ("3b", 1.35), ("n1", 1.5), ("n2", .85), ("4a", .7), ("n4", .75), ("4b", 1.55), ("5a", 3.5), ("5b", 2.0), ("6a", 1.1), ("7a", 1.25), ("7f", 2.55), ("7c", .85), ("8a", .7), ("8b", 1.2), ("9a", .6), ("9b", .9), ("10b", 1.6), ("10g", 1.95), ("10d", 1.05), ("10c", .4)]          # v6.5 (2 Jan 11:36): the night, other cameras, a faster end
NEW = ("3q", "6a", "7a", "7f", "7c", "8a", "8b", "9a", "9b", "10g")          # drawn in angles.py
VO = {"1_don": ("1c", .22), "2_dad": ("2a", .42), "2c_don": ("2c", .46), "3_dad": ("2b", .22), "4_guard_A": ("3a", .80), "5_dad": ("3q", .20), "6_don": ("7a", .16), "7_dad": ("7f", .22), "10_guard": ("10g", .26)}
TXT = {"4_guard_A": "O", "1_don": "O", "2_dad": "A C.O E C O A C", "2c_don": "E C.C O O", "3_dad": "C E C A O E C", "5_dad": "C A C O A E C.O A C", "6_don": "O O C E E C E", "7_dad": "E C A A C", "10_guard": "O E C O A C E C E C O E C"}
@lru_cache(None)
def sounds(n):
    """per picture: the letter of the mouth and how loud; None = shut. Letters lie over the loud part in order, a silent picture is shut"""
    a, s = sf.read(E + "voices/%s.wav" % n); m = s // FPS; e = np.array([np.sqrt((a[i:i + m] ** 2).mean()) for i in range(0, len(a), m)]); on = np.nonzero(e > .035)[0]; words = TXT[n].split("."); let = [c for w in words for c in w.split()]; u = np.linspace(0, len(let) - 1e-6, len(on)).astype(int); r = [None] * len(e)
    for i, k in zip(on, u): r[i] = (let[k], min(1., e[i] / .22))
    for i in range(1, len(r) - 1):
        if r[i] and not r[i - 1] and not r[i + 1]: r[i] = None
    return r
def mouth_at(n, sh, t):
    s, t0 = VO[n]
    if s != sh: return None
    i = int((t - t0) * FPS + 1e-6); r = sounds(n); return r[i] if 0 <= i < len(r) else None
def spoken(n, sh, t, tail=.12): s, t0 = VO[n]; return s == sh and t0 - .04 <= t < t0 + len(sounds(n)) / FPS + tail
def lips(q, at, w, let, wipe, skin, ang=0., ink=(18, 10, 52)):
    """an open mouth in the drawings' own hand on a drawing: the old line goes under skin, then ink, dark red, tongue, teeth"""
    q = q.copy(); c, l = let; sx, sy = dict(C=(.62, .34), E=(1., .42), A=(.86, .92), O=(.50, .66))[c]; sy *= .55 + .6 * l; x, y = at; z = np.ascontiguousarray(q[..., :3]); cv2.ellipse(z, (int(x * 16), int(y * 16)), (int(wipe[0] * 16), int(wipe[1] * 16)), ang, 0, 360, skin, -1, cv2.LINE_AA, 4); K = 4; r = int(w * 1.1); b = cv2.resize(z[y - r:y + r, x - r:x + r], None, fx=K, fy=K, interpolation=cv2.INTER_CUBIC); o = (r * K, r * K); ax = (int(w * sx * K / 2), int(w * sy * K / 2)); m = np.zeros(b.shape[:2], np.uint8); cv2.ellipse(m, o, ax, ang, 0, 360, 255, -1); f = b.copy(); f[:] = (30, 22, 110); cv2.ellipse(f, (o[0], o[1] + int(ax[1] * .9)), (int(ax[0] * .7), int(ax[1] * .62)), ang, 0, 360, (92, 92, 214), -1, cv2.LINE_AA)
    if c in "EA": cv2.rectangle(f, (o[0] - ax[0], o[1] - ax[1]), (o[0] + ax[0], o[1] - ax[1] + int(ax[1] * .55)), (250, 250, 250), -1)
    b[m > 0] = f[m > 0]; cv2.ellipse(b, o, ax, ang, 0, 360, ink, max(2, int(w * .085 * K)), cv2.LINE_AA); z[y - r:y + r, x - r:x + r] = cv2.resize(b, (2 * r, 2 * r), interpolation=cv2.INTER_AREA); q[..., :3] = z; return q
def whole(o, q, cam, x, yb, k, sq=1., ang=0., foot=.5):
    """a drawing by its feet, sq: taller or lower for a moment (one settle, no swaying)"""
    a = q[..., 3:].astype(np.float32) / 255; h, w = q.shape[:2]; kx = k * cam.z / sq ** .5; ky = k * cam.z * sq; fx = x * cam.z + cam.x; fy = yb * cam.z + cam.y; A_ = np.float64([[kx, 0, fx + w * (k * cam.z - kx) / 2], [0, ky, fy - h * ky], [0, 0, 1]]); R_ = np.vstack([cv2.getRotationMatrix2D((fx + w * k * cam.z * foot, fy), ang, 1), [0, 0, 1]]); c = cv2.warpAffine(np.dstack([q[..., :3] * a, a]), np.float32((R_ @ A_)[:2]), (W, H), flags=cv2.INTER_AREA); return np.uint8(np.clip(o * (1 - c[..., 3:]) + c[..., :3], 0, 255))
settle = lambda t, a=.03, d=10, f=20: 1 - a * (1 - ez(t / .24)) if t >= 0 else 1.          # one way, no springing
def near(o, s, ax, ay):
    """the camera comes nearer; the point (ax, ay) stays where it is"""
    return o if abs(s - 1) < .002 else cv2.warpAffine(o, np.float32([[s, 0, ax * (1 - s)], [0, s, ay * (1 - s)]]), (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
def click(o, x, y, t):
    """the phone takes its picture: a small burst, three pictures long, never the whole screen"""
    if not 0 <= t < .15: return o
    f = t / .15; z = o.copy()
    for a in np.radians(np.arange(0, 360, 45)): p = [(int((x + r * np.cos(a)) * 16), int((y + r * np.sin(a)) * 16)) for r in (30 + 34 * f, 58 + 60 * f)]; cv2.line(z, *p, (20, 14, 44), 16, cv2.LINE_AA, 4); cv2.line(z, *p, (150, 240, 255), 8, cv2.LINE_AA, 4)
    return z
@lru_cache(None)
def room1():
    c = S.Cam(1.17, 455, 990, 500, 385); o = c.room(Q.hall()); kd = .76; o = c.put(o, Q.cairo_base(W, H, 232, S.FLOOR), 0, 0, 1); o = c.put(o, Q.border(Q.clean(Q.smiling())), 232 - 368 * kd, S.FLOOR - 1060 * kd, kd); return S.shadow(o, c, 592, S.FLOOR, 165, 16), c
import donclip as DC
def don(o, c, i, x, yb, k, let=None):
    """Tomas's clip, drawing i, standing where cut(1) stands: x its left edge, yb its feet"""
    q = DC.plain(i)
    if let: (mx, my), a, sk = DC.mouth(i); q = lips(q, (int(round(mx)), int(round(my))), 50, let, (58, 19), sk, a)
    return whole(o, q, c, x - DC.PADX * k, yb + (q.shape[0] - 1078 - DC.PADY) * k, k)
def track(t, *K): return int(round(float(np.interp(t, *zip(*K)))))
def s1a_old(t, hit=.25):
    """his picture; then he lowers the phone and turns to the other one: the hand of 1c is on its way"""
    o, c = room1(); k = 790 / 1078.
    if t < .56: q = D.cut(1); o = whole(o, q, c, 592 - 258 * k, S.FLOOR + 8 + (q.shape[0] - 1078) * k, k, 1 - .07 * ez((t - .44) / .12)); return click(o, 890, 470, t - hit)
    q = L.turn_phone(); return whole(o, q, c, 592 - 330 * k, S.FLOOR + 8 + (q.shape[0] - 1078) * k, k, settle(t - .56, .07, 7, 14))
def s1a(t, hit=.20):
    """his picture; he lowers the phone, steps round to the other one and lifts his hand to the curl (Tomas's clip)"""
    o, c = room1(); k = 790 / 1078.; i = 1 if t < .12 else track(t, (.12, 7), (.42, 13)) if t < .43 else track(t, (.43, 107), (.68, 117)) if t < .70 else track(t, (.70, 121), (.80, 123), (.84, 143), (1.28, 156), (1.5, 160)); o = don(o, c, i, 592 - 258 * k, S.FLOOR + 8, k); return click(o, 890, 470, t - hit)
@lru_cache(None)
def close0(dx, dy): return C.close(dx=dx, dy=dy)
def s1c(t):
    """his hand comes, sets the curl with two small touches, and goes"""
    dx = 820 * np.clip(1 - t / .62, 0, 1) ** 1.1 + 620 * ez((t - 1.26) / .52); dy = -90 * (1 - ez(t / .44)) - 30 * sum(np.sin(np.pi * np.clip((t - a) / .30, 0, 1)) for a in (.66,)); o = close0(round(dx), round(dy)); return fade(o, Y.say(o, *Y.LINES["1c"]), "1_don", "1c", t) if spoken("1_don", "1c", t) else o
NO = open(os.devnull, "w")
@lru_cache(None)
def face(n, l=1.):
    """Father's drawing with his mouth as open as the picture's own loudness"""
    q = cv2.imread(E + "dadp/%s.png" % n, -1)
    if l == 1. or n[-1] not in "CEA": return q
    k = .62 + .62 * l; r = cv2.imread(E + "dadp/%s.png" % ("v_6.5" if n[0] == "v" else "front"), -1); Y0, Y1, X0, X1 = 820, 1030, 660, 840; c = r[Y0:Y1, X0:X1, :3].copy(); ln = np.zeros(c.shape[:2], np.uint8); ln[75:140] = np.uint8(c[75:140].max(2) < 100); skin = np.median(c[75:140][(c[75:140].min(2) > 120)].reshape(-1, 3), 0); c[cv2.dilate(ln, np.ones((9, 9), np.uint8)) > 0] = skin; b = q[Y0:Y1, X0:X1, :3].copy(); m = np.uint8(np.abs(b.astype(int) - c).max(2) > 14); nn, lab, st, ce = cv2.connectedComponentsWithStats(m); m = np.uint8(lab == 1 + st[1:, 4].argmax()); m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((25, 25), np.uint8))          # the mouth alone is pressed or opened; the chin and the folds stay as drawn
    h, w = m.shape; yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); sy = 106 + (yy - 106) / k; a = cv2.remap(cv2.GaussianBlur(np.float32(m), (0, 0), .7), xx, sy, cv2.INTER_LINEAR)[..., None]; q[Y0:Y1, X0:X1, :3] = np.uint8(np.clip(c * (1 - a) + cv2.remap(b, xx, sy, cv2.INTER_LINEAR) * a, 0, 255)); return q
@lru_cache(None)
def club(): return cv2.imread(E + "dad_club.png")
@lru_cache(48)
def dadtv(n, l=1., lean=0., ang=0., nod=0.):
    """Father on the club TV, whole: he leans to the camera, turns his head a little, nods; the club behind him stands"""
    q = face(n, l); a = q[..., 3:].astype(np.float32) / 255; M_ = cv2.getRotationMatrix2D((750, 1420), ang, 1 + lean); M_[:, 2] += (450, -120 + nod); b = club(); w = cv2.warpAffine(np.dstack([q[..., :3] * a, a]), np.float32(M_), b.shape[1::-1], flags=cv2.INTER_LINEAR); return np.uint8(np.clip(b * (1 - w[..., 3:]) + w[..., :3], 0, 255))
def ease(t, *K): return float(np.interp(0, [0], [0])) + (lambda i: K[0][1] if t <= K[0][0] else K[-1][1] if t >= K[-1][0] else [a[1] + (b[1] - a[1]) * ez((t - a[0]) / (b[0] - a[0])) for a, b in zip(K, K[1:]) if a[0] <= t < b[0]][0])(0)
def dsay(n, sh, t, rest="v_6.5", lean=0., ang=0., nod=0.): m = mouth_at(n, sh, t); r = lambda v, k: round(v * k) / k; return dadtv("v_" + {"O": "C"}.get(m[0], m[0]) if m else rest, r(m[1], 12) if m else 1., r(lean, 250), r(ang, 5), float(round(nod)))
def fade(o, b, n, sh, t):
    """a bubble comes in over three pictures"""
    k = (t - VO[n][1] + .04) * FPS + 1; left = (VO[n][1] + len(sounds(n)) / FPS + .12 - t) * FPS          # and goes over two
    if n != "7_dad" and 0 < left <= 2.01: k = 1 if left <= 1.01 else 2.5
    return b if k >= 3 else np.uint8(np.clip(o + (b.astype(np.float32) - o) * (.35 if k < 2 else .75), 0, 255))
@lru_cache(64)
def hall_tv(key, on):
    """the club on the hall's TV; on < 1: it is just lighting up, a line first, then the picture"""
    p = dadtv(*key)
    if on < 1:
        h, w = p.shape[:2]; yy = np.abs(np.mgrid[0:h, 0:w][0] - h * .47) / h; op = np.float32(yy < .012 + .5 * max(on - .35, 0) / .65)[..., None]; p = np.uint8(np.float32((57, 43, 37)) * (1 - op) + np.clip(p * (.55 + .45 * on) + 150 * (1 - on), 0, 255) * op)
    r = TV.on_hall(p); c = S.Cam(1.05, 514, 191, 540, 262); o = c.room(r); kd = .76; o = c.put(o, Q.cairo_base(W, H, 170, 1759), 0, 0, 1); o = c.put(o, Q.border(Q.clean(Q.smiling())), 170 - 368 * kd, 1759 - 1060 * kd, kd); return S.shadow(o, c, L.FX, 1760, 150, 14), c
def stand(o, c, q, fx, h, sq=1., ang=0.): return whole(o, q, c, L.FX - fx * L.KD, 1768 + (q.shape[0] - h) * L.KD, L.KD, sq, ang)
def key(n, sh, t, rest="v_6.5", lean=0., ang=0., nod=0.): m = mouth_at(n, sh, t); r = lambda v, k: round(v * k) / k; return ("v_" + {"O": "C"}.get(m[0], m[0]) if m else rest, r(m[1], 12) if m else 1., r(lean, 250), r(ang, 5), float(round(nod)))
def hug(t, at): return ease(t, (at - .30, 0.), (at - .04, 7.), (at + .22, 7.), (at + .50, 0.))          # he leans to his cardboard for the photograph
def donL(o, c, i, let=None): return don(o, c, i, L.FX - 258 * L.KD, 1768, L.KD, let)
def PIC2(t): return track(t, (0, 1), (.70, 7), (1.50, 23)) if t < 1.96 else track(t, (1.96, 35), (2.05, 46), (2.45, 56), (2.65, 60))
def s2a(t):
    """"Son." with a nod; "We need to talk." and he leans in; Don has another picture to take"""
    o, c = hall_tv(key("2_dad", "2a", t, lean=ease(t, (.86, 0), (1.34, .04)), nod=ease(t, (.38, 0), (.60, 56), (.90, 0), (1.00, 0), (1.36, -46)), ang=ease(t, (1.0, 0), (1.36, 3.))), round(float(np.clip(t / .25, 0, 1)) * 6) / 6); o = donL(o, c, PIC2(t)); o = click(o, 878, 1208, t - 1.78); return fade(o, Y.say(o, *Y.LINES["2a"]), "2_dad", "2a", t) if spoken("2_dad", "2a", t) else o
@lru_cache(None)
def turned2(let): q = L.turn_phone(); sk = tuple(int(v) for v in np.median(q[345:352, 290:310, :3].reshape(-1, 3), 0)); return lips(q, (300, 327), 50, let, (52, 21), sk) if let else q
def s2c(t):
    """he lowers the phone, turns to his cardboard and hands it the call: an open arm, "It's for you.", then the curl again"""
    u = t - .50; lid = "v_13.5" if 1.12 <= u < 1.18 or u >= 1.36 else "v_17" if 1.18 <= u < 1.36 else "v_6.5"; o, c = hall_tv((lid, 1., round(ease(u, (1.05, .04), (1.44, 0)) * 250) / 250, round(ease(u, (1.05, 3.), (1.44, 0)) * 5) / 5, float(round(ease(u, (1.05, -46), (1.44, 0))))), 1.); m = mouth_at("2c_don", "2c", t); m = (m[0], round(m[1] * 8) / 8) if m else None
    i = track(t, (0, 101), (.30, 117)) if t < .31 else track(t, (.31, 121), (.40, 123), (.44, 143), (.62, 148), (1.02, 149), (1.34, 157), (2., 166)); o = donL(o, c, i, m if i >= 121 else None); return fade(o, L.over_curl(o), "2c_don", "2c", t) if spoken("2c_don", "2c", t) else o
def s2b(t):
    """tired: he shuts his eyes a moment, leans in, says it, and sits back"""
    o = T.s2b(dadtv(*key("3_dad", "2b", t, "v_13.5" if t < .16 else "v_6.5", lean=.05, ang=ease(t, (.06, 0), (.46, -4.), (1.30, -4.), (1.72, 0)), nod=ease(t, (.06, 64), (.46, -22), (.84, -22), (1.04, 30), (1.24, -12), (1.34, -12), (1.76, 60))))); return fade(o, Y.say(o, *Y.LINES["2b"]), "3_dad", "2b", t) if spoken("3_dad", "2b", t) else o
@lru_cache(None)
def base3():
    Y_, kd, kg = M.Y, M.kd, M.kg; z = np.zeros((H, W, 4), np.float32)
    return None
def under3(k):
    """M.base with the picture on the TV from dadtv"""
    Y_, kd, kg = M.Y, M.kd, M.kg; r = TV.on_hall(dadtv(*k)); r = Q.put(r, Q.cairo_base(W, H, 132, int(Y_ + 802 * kd)), 0, 0, 1); r = Q.put(r, M.parts()[1], 132 - 368 * kd, Y_ - 258 * kd, kd); return Q.put(r, M.far(), 1000 - 947 * kg, M.GY - 8 - M.bottom() * kg, kg)
def s3a(t):
    """he still has his phone up when they come in; he sees them and takes the cardboard's own pose; then the question"""
    Y_, kd, kg = M.Y, M.kd, M.kg; r = "v_6.5"
    if True:
        for a, n in ((1.90, "v_10"), (1.96, "v_13.5"), (2.03, "v_17"), (2.10, "v_20.5"), (2.46, "v_13.5"), (2.53, "v_6.5")):
            if t >= a: r = n
    o = under3(key("5_dad", "3a", t, r, lean=ease(t, (2.50, 0), (2.84, .085)), nod=ease(t, (1.86, 0), (2.14, 46), (2.44, 46), (2.60, 0), (3.20, 0), (3.36, 30), (3.60, 0)), ang=ease(t, (2.50, 0), (2.84, 3.0)))); o = Q.put(o, M.guard(min(118, int(round(10 + t * FPS)))), 846 - 949 * kg, M.GY - M.bottom() * kg, kg)
    if t < .30: q = D.cut(1); k = 790 / 1078.; o = whole(o, q, I, 395 - 258 * k, Y_ + 802 * kd + 8 + (q.shape[0] - 1078) * k, k, 1 - .10 * ez((t - .18) / .12))
    else: u = t - 1.78; s = settle(t - .30, .09) * (1 + (.027 * ez(u / .25) if u > 0 else 0)); o = M.stretch(o, DC.phone_mike(), 381 - 338 * kd, Y_ - 228 * kd + M.parts()[0].shape[0] * kd, kd, s)
    if spoken("4_guard_A", "3a", t): o = fade(o, M.bubble(o, "Which one?", (418, 560, 46), (418, 590), 118, others=[], avoid=[], safe=(246, 330, 522, 720), pin=(250, 502, 362, 600)), "4_guard_A", "3a", t)
    if spoken("5_dad", "3a", t): o = fade(o, M.bubble(o, "The quiet one.", (289, 211, 84), (289, 250), 300, others=[(66, 575, 52), (190, 575, 52), (418, 560, 46)], safe=(18, 300, 522, 480)), "5_dad", "3a", t)
    return o
@lru_cache(None)
def room6():
    c = S.Cam(1.62, 520, 1500, 540, 1010); o = c.room(Q.hall()); k = 790 / 1078.; o = S.shadow(o, c, 300 + 380 * k, S.FLOOR, 200, 15); o = S.shadow(o, c, 318, S.FLOOR + 6, 120, 9); h = S.heap(325, S.FLOOR - 2, 128, 62); h = np.dstack([np.uint8(np.clip(h[..., :3] / np.maximum(h[..., 3:] / 255., 1e-3), 0, 255)), h[..., 3:]]); return c.put(o, h, 0, 0, 1), c
def s6a(t): o, c = room6(); q = D.cut(3); k = 790 / 1078.; return whole(o, q, c, 300, S.FLOOR + 6 + (q.shape[0] - 820) * k, k, 1., ease(t, (0, 0), (.45, 3.2)))
@lru_cache(None)
def ash0(r, x, y): return C.ash(rot=r, hx=x, hy=y)
def s6b(t):
    """it stands; he lets go, as careful as a doctor; it leans, and falls"""
    d = ez((t - .48) / .34); a = np.clip((t - .84) / .30, 0, 1) ** 2 * -84; a += 8 * np.exp(-(t - 1.14) * 11) * np.sin((t - 1.14) * 24) if t > 1.14 else 0; return ash0(round(float(a), 1), round(560 * d), round(-120 * np.sin(np.pi * min(d, .5)) * 1.))
@lru_cache(None)
def room7():
    c, o = T.room(1.62, 520, 1500, 540, 1120); yb = 1392; HT = 946 * 790 / 1078. * 1.62 * .93
    for x_, w_ in ((96, 150), (330, 170), (700, 150)): o = S.shadow(o, I, x_, yb - 2, w_, 13)
    o = T.whole(o, T.smoked(-1), 92, yb - 16, HT * T.GUARD); return T.whole(o, T.smoked(1), 700, yb - 16, HT * T.GUARD), c, yb, HT
@lru_cache(None)
def cut4():
    """the curl in his fingers gets a thin light edge: on the guard's black suit it was lost"""
    q = D.cut(4).copy(); y0, y1, x0, x1 = 262, 320, 78, 162; p = q[y0:y1, x0:x1].astype(np.float32); al = p[..., 3:] / 255; d = cv2.GaussianBlur(cv2.dilate(q[y0:y1, x0:x1, 3], cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9))), (0, 0), .7)[..., None] / 255.; out = al + d * (1 - al); c = (p[..., :3] * al + np.float32((214, 236, 246)) * d * (1 - al)) / np.maximum(out, 1e-3); q[y0:y1, x0:x1] = np.uint8(np.clip(np.dstack([c, out * 255]), 0, 255)); return q
@lru_cache(None)
def sad(let): q = cut4(); sk = tuple(int(v) for v in np.median(q[330:338, 290:310, :3].reshape(-1, 3), 0)); return lips(q, (286, 312), 46, let, (34, 20), sk, 18) if let else q
@lru_cache(None)
def dadn(n, l):
    """him whole, with the mouth as loud as the picture"""
    f = T.dadq; T.dadq = lambda _: face(n, l)
    try: return T.dadw.__wrapped__(n)
    finally: T.dadq = f
@lru_cache(None)
def spot7(): q = dadn("front", 1.); y0, y1, x0, x1 = T.box(q); hx = np.nonzero((q[y0:y0 + int((y1 - y0) * .2), :, 3] > 60).any(0))[0]; return y0, y1, (hx.min() + hx.max()) / 2
def father7(o, key_, yb, HT, ang):
    y0, y1, hx = spot7(); q = dadn(*key_); k = HT * T.DAD / float(y1 - y0); a = q[..., 3:].astype(np.float32) / 255; A_ = np.float64([[k, 0, 340 - hx * k], [0, k, yb - y1 * k], [0, 0, 1]]); R_ = np.vstack([cv2.getRotationMatrix2D((340, yb), ang, 1), [0, 0, 1]]); c = cv2.warpAffine(np.dstack([q[..., :3] * a, a]), np.float32((R_ @ A_)[:2]), (W, H), flags=cv2.INTER_AREA); return np.uint8(np.clip(o * (1 - c[..., 3:]) + c[..., :3], 0, 255))
def s7a(t):
    o, c, yb, HT = room7(); m = mouth_at("7_dad", "7a", t); o = father7(o, ("f_" + {"O": "C"}.get(m[0], m[0]), round(m[1] * 12) / 12) if m else ("f_sid5" if 1.26 <= t < 1.31 or 1.62 <= t < 1.67 else "f_side" if 1.31 <= t < 1.62 else "front", 1.), yb, HT, ease(t, (1.30, 0), (1.72, -6.))); y = yb - 16 - HT * T.GUARD + 6; o = T.over(o, T.surf(lambda x: (M7.smoke(x, 70, y, t + 5, 120, .8), M7.smoke(x, 722, y, t + 5.9, 120, .8)))); k = 790 / 1078.; h = S.heap(372, S.FLOOR - 2, 128, 62); h = np.dstack([np.uint8(np.clip(h[..., :3] / np.maximum(h[..., 3:] / 255., 1e-3), 0, 255)), h[..., 3:]]); o = S.shadow(o, c, 452 + 380 * k, S.FLOOR, 200, 15); o = c.put(o, h, 0, 0, 1); m = mouth_at("6_don", "7a", t); q = sad((m[0], round(m[1] * 8) / 8) if m else None)
    o = whole(o, q, c, 452, S.FLOOR + 6 + (q.shape[0] - 882) * k, k, 1., ease(t, (0, 12.), (.46, 0.)))          # he comes up from the ash to his father
    o = near(o, ease(t, (1.34, 1.), (1.74, 1.34)), 344, 836)          # to Father, for his answer; his chin keeps its place, so the bubble does too
    if spoken("6_don", "7a", t): o = fade(o, Y.say(o, *Y.LINES["7a"]), "6_don", "7a", t)
    return fade(o, Y.say(o, *Y.LINES["7a2"]), "7_dad", "7a", t) if spoken("7_dad", "7a", t, .25) else o
def s8a(t): return near(cached8(), ease(t, (.05, 1.), (.75, 1.10)), 600, 800)
def s8c(t): return EN.s8c(t)
@lru_cache(None)
def cached8():
    """only his face: the curl in his hand stays outside"""
    c = S.Cam(2.35, 700, 1400, 540, 860); o = c.room(Q.hall()); q = EN.parts8(); k = 2.75; return I.put(o, C.big(q, k), 560 - 330 * k, 800 - 250 * k, 1)
@lru_cache(None)
def dad8(n, dy=0): return T.s8b(n, dy)
def s8b(t):
    """Father close, from the rig itself (clean lines): he looks down at his son, shuts his eyes, his head sinks, and he is soft"""
    r = "down"
    for a, n in ((.34, "d_mid"), (.42, "d_shut"), (.58, "d_mid"), (.66, "soft")):
        if t >= a: r = n
    c, o = T.room(3.0, 560, 1120, 540, 760); k = 1.56; u = ease(t, (.26, 0), (.84, 1)); q = T.dadq(r); a = q[..., 3:].astype(np.float32) / 255; M_ = cv2.getRotationMatrix2D((750, 1490), 6 * u, k * (1 + .12 * u)); M_[:, 2] += (540 - 750, 330 + (1490 - 397) * k - 1490 + 70 * u); w = cv2.warpAffine(np.dstack([q[..., :3] * a, a]), np.float32(M_), (W, H), flags=cv2.INTER_LINEAR); return np.uint8(np.clip(o * (1 - w[..., 3:]) + w[..., :3], 0, 255))
@lru_cache(None)
def press():
    """the library's dad_press: hand up, then flat on the money"""
    c = cv2.VideoCapture((WH.UZ + "the-blueprint/rough_work/gags/library_v1/dad_press/take.mp4")); return [c.read()[1] for _ in range(40)]
@lru_cache(None)
def pressed(i):
    f = press()[i].astype(np.float32); bg = np.median(f[20:80, 20:200].reshape(-1, 3), 0); d = cv2.GaussianBlur(np.abs(f - bg).max(2), (0, 0), .7); m = np.uint8(d < 16); m = cv2.copyMakeBorder(m, 1, 1, 1, 1, cv2.BORDER_CONSTANT, value=1); k, l, s, _ = cv2.connectedComponentsWithStats(m, connectivity=4); lab = l[0, 0]; g = np.isin(l, [lab] + [j for j in range(1, k) if s[j, 4] > 1500]); a = cv2.GaussianBlur(np.float32(~g[1:-1, 1:-1]), (0, 0), .9); return np.uint8(np.dstack([f, a * 255]))[:, 540:1380]
def s9a(t):
    p0 = T.payer; i = min(int(t * FPS) + PRESS0, PRESS0 + 26); T.payer = lambda: pressed(i)
    try: return T.s9b()
    finally: T.payer = p0
PRESS0 = 4
@lru_cache(None)
def set0(dy): return T.s9a(dy)          # whole, with its curl
def s9b(t): return set0(round(56 * (1 - ez((t - .04) / .44))))
@lru_cache(None)
def give(u, l): return EN.s10a(u, l)
def s10a(t): return give(round(430 * (1 - ez(t / .48))), round(1000 * ez((t - .86) / .42)) if t > .86 else 0)
GB = None
def pg(t):
    """Dad's hand and the real Don beside his new cardboard, both heads in the picture: whose curl comes off is seen"""
    global GB
    if GB is None:
        P.HEAD = 1100; P.FALL = False; z = 1.62; c = S.Cam(z, 540, 1130, 590, 1010); k = 790 / 1078.; kd = .76; o = c.room(Q.hall()); o = c.put(o, Q.cairo_base(W, H, 232, S.FLOOR), 0, 0, 1); o = c.put(o, Q.border(Q.clean(Q.smiling())), 232 - 368 * kd, S.FLOOR - 1060 * kd, kd); g = k * z / P.K; ox, oy = (592 - 258 * k) * z + c.x, (S.FLOOR + 8 - 1078 * k) * z + c.y
        GB = np.float64([[g, 0, ox - (P.P.AX - P.P.CX * P.K) * g], [0, g, oy - (P.P.AY - P.P.CY * P.K) * g], [0, 0, 1]]), o
    return P.frame(t, *GB)
def s10b(t): return pg(float(np.interp(t, (0, .70, 1.06, 1.60), (.50, 1.72, 2.33, 2.95))))
def s10d(t): return pg(float(np.interp(t, (0, .24, .40, .50, .64, .94, 1.15), (3.28, 3.53, 3.61, 3.67, 3.75, 3.99, 4.03))))
def s10c(t): return s1a(-1)
@lru_cache(None)
def pair(j, let):
    c, o = T.room(1.5, 620, 1000, 540, 900)
    for s, cx in ((-1, 262), (1, 818)):
        q0 = T.gw(1, s, False); y0, y1, x0, x1 = T.box(T.sg(1, s)); k = 1250 / (y1 - y0); q = T.gw(j, s, False)
        if let and s < 0: sk = tuple(int(v) for v in np.median(q[500:508, 440:460, :3].reshape(-1, 3), 0)); q = lips(q, GM, 62, let, (40, 15), sk, 0, (8, 6, 8))
        o = I.put(o, q, cx - (x0 + x1) / 2 * k, 575 - y0 * k, k)
    return o
GM = (541, 498)
def s10g(t):
    m = mouth_at("10_guard", "10g", t); o = pair(int(np.clip(32 - t * 24 * 2.6, 1, 32)), (m[0], round(m[1] * 8) / 8) if m and t > .40 else None); return fade(o, M.bubble(o, "Which one did we burn?", (150, 398, 95), (206, 518), 330, below=True, chin=(190, 555), pin=(70, 583, 340, 673)), "10_guard", "10g", t) if spoken("10_guard", "10g", t) else o
def shot(n, t):
    if n in NEW: import angles; return getattr(angles, "m_" + n)(t)
    return globals()["s" + n](t)
DONE = {"3b": "E09_3b", "n1": "E09_n1", "n2": "E09_n2", "n4": "E09_n4", "4a": "E09_4a", "4b": "E09_4b", "5a": "E09_5a", "5b": "E09_5b", "7b": "E09_7b"}
if __name__ == "__main__":
    os.makedirs(E + "f", exist_ok=True); so = sys.stdout
    for n in WHAT:
        LN = dict(SH)[n]; p = subprocess.Popen(f"ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 540x960 -r 24 -i - -c:v libx264 -crf 12 -pix_fmt yuv420p {E}f/{n}.mp4", shell=True, stdin=subprocess.PIPE); G = []; N = int(round(LN * FPS)); sys.stdout = NO
        for i in range(N): q = cv2.resize(shot(n, i / FPS), (540, 960), interpolation=cv2.INTER_AREA); p.stdin.write(q.tobytes()); G.append(q)
        sys.stdout = so; p.stdin.close(); p.wait(); cv2.imwrite("/tmp/f_%s.jpg" % n, np.hstack([cv2.resize(G[int(i)], (300, 533), interpolation=cv2.INTER_AREA) for i in np.linspace(0, N - 1, 8)])); print(n, N, flush=True)
