"""Ruby TV "Mom Is Leaving", the film (30 Dec), 24.1 s, a loop. 1080x1920, 30 fps. Tomas's four Gemini clips on green and his guards' picture are not in git.
UPTIMEZ_CANON=<uptimez> python3 film.py <clip Mom> <clip Ruby> <guards picture> <armchair shake clip> <microphone clip> <out.mp4> [stills t ...]"""
import sys, os, subprocess, glob, math, json; CA, CB_, PIC, CS, CM, O = map(os.path.abspath, sys.argv[1:7]); REST_ = sys.argv[7:]; W_ = os.environ.get("WORK", "/tmp/mom-leaving").rstrip("/") + "/"; os.makedirs(W_, exist_ok=True); sys.argv = ["x", W_]
from board import *
import functools, soundfile as sf, scipy.signal as sg
_c = os.getcwd(); sys.path.insert(0, PT.RM); import gags as GG; GD = os.getcwd(); os.chdir(_c)
sys.argv = ["x", "A"]; sys.path.insert(0, D + "../05-alpha/film"); 
import dadwalk as DW, importlib.util as iu; _s = iu.spec_from_file_location("alpha_film", D + "../05-alpha/film/film.py"); FM = iu.module_from_spec(_s); _s.loader.exec_module(FM); os.chdir(_c)       # Mom's drawn mouths on these takes
FPS = 30; ss, spring = GG.ss, GG.spring
# ---- time
LEN = [("out", 3.3), ("finally", 1.4), ("rew1", 1.3), ("thing", 2.75), ("coat", 1.85), ("club", 1.0), ("look", 1.0), ("leave", 1.4), ("dad", 3.05), ("ruby", 3.5), ("not", 1.85), ("lift", .7), ("rew2", .95)]; T = {}; _t = 0.
for k, l in LEN: T[k] = _t; _t = round(_t + l, 3)
TOTAL = _t; DUR = dict(LEN); _c4 = lambda v: round(math.ceil(v * FPS - 1e-6) / FPS, 5); json.dump([[k, _c4(a), _c4(b)] for k, a, b in sorted([("rew1_down", T["rew1"] + .84, T["thing"])] + [("pull", T["thing"] + .34, T["thing"] + 2.11), ("tear", T["thing"] + 2.11, T["coat"])] + [(k, T[k], T["rew1"] + .84 if k == "rew1" else T[k] + .34 if k == "thing" else T[k] + l) for k, l in LEN], key=lambda q: q[1])], open(D + "cuts.json", "w"))
LINES = [("down", T["out"] + .12, "MOM", "Put me down!"), ("stay", T["out"] + 1.5, "MOM", "I'm not leaving!"), ("finally", T["finally"] + .42, None, "Finally."), ("mthing", T["thing"] + .36, "MOM", "One more thing."), ("mcoat", T["coat"] + .5, "MOM", "Take a coat."), ("dout", T["dad"] + 1.78, "DAD", "Take her out."), ("mcall", T["ruby"] + 1.0, "MOM", "Call your mother!"), ("dnot", T["not"] + .72, "DAD", "Not her.")]
A = {k: sf.read(D + "voices/%s.wav" % k) for k, *_ in LINES}; AT = {k: t for k, t, *_ in LINES}
FM.VX = D + "voices/"; FM.TK = json.load(open(D + "voices/takes.json")); FM.SAY = AT; FM.SEQ = {k: FM.seq(k) for k in AT}; DM = dict(A="A", Æ="A", E="E", I="E", O="O", U="U", R="O", S="C", J="C", L="E", C="C", F="F", M="M")
# ---- the clips
def frames(p, n):
    if not glob.glob(W_ + n + "_*.png"): subprocess.check_call(["ffmpeg", "-v", "error", "-i", p, W_ + n + "_%03d.png"])
    return sorted(glob.glob(W_ + n + "_*.png"))
CL_ = dict(mom=(frames(CA, "a"), 2.05, -40 - 116 * 2.05, 29, 1.6, 204), ruby=(frames(CB_, "b"), 2.1, -1190, 15, 1.68, 206)); FEET = 2060
IDX = lambda n, t: min(CL_[n][5], int(CL_[n][3] + t * 24 * CL_[n][4]))
def green(a, s):
    a = cv2.resize(a, None, fx=s, fy=s, interpolation=cv2.INTER_CUBIC).astype(np.float32); d = cv2.GaussianBlur(a[..., 1] - np.maximum(a[..., 0], a[..., 2]), (0, 0), 1.3); al = np.clip((118 - d) / 70, 0, 1)
    n, l, st, _ = cv2.connectedComponentsWithStats((al > .4).astype(np.uint8)); al = al * cv2.dilate(np.isin(l, [q for q in range(1, n) if st[q, 4] > 4000]).astype(np.uint8), np.ones((7, 7), np.uint8))
    a[..., 1] = np.where(d > 6, np.minimum(a[..., 1], np.maximum(a[..., 0], a[..., 2])), a[..., 1]); return np.dstack([a * al[..., None], al * 255]).clip(0, 255).astype(np.uint8)
JOLT = ((.84, .55, -1),)                                                                 # she kicks: (s, size, side): on "Put me DOWN!" and, the other way, on "NOT leaving!"
def jolt(t):
    """how far the armchair has slipped (canvas px), how far it is tipped (degrees), how much the men's knees give, and the camera's knock when they catch it"""
    y = r_ = k = c = 0.
    for at, a, side in JOLT:
        u = t - at
        if -.09 < u < 0: y -= 14 * a * math.sin(math.pi * (u + .09) / .09)                             # up first: the kick
        elif u >= 0:
            v = ss(u / .10) if u < .19 else 1 - ss((u - .19) / .13); z = spring(u - .30, 3.4, 9.) * (u > .30)
            y += a * (78 * v - 15 * z); r_ += side * a * (5.6 * v - 1.1 * z); k += a * (ss((u - .05) / .11) if u < .23 else 1 - ss((u - .23) / .20)); c += a * 13 * spring(u - .27, 6.5, 11.) * (u > .27)
    return y, r_, k, c
def slip(q, t, x0, y0):
    """the armchair with her and the men's hands goes as one stiff piece, the sleeves give, the knees bend, the shoes stay"""
    y, r_, k, _ = jolt(t)
    if abs(y) < .4 and abs(r_) < .05 and k < .01: return q
    h, w = q.shape[:2]; X, Y = np.meshgrid(np.arange(w, dtype=np.float32), np.arange(h, dtype=np.float32)); cx = 1.4 * float(np.interp(t, np.arange(15) * .2, (538, 538, 540, 554, 574, 603, 642, 684, 720, 752, 775, 801, 823, 837, 860))) - x0; cy = 1420 - y0; f = 2045 - y0
    a = math.radians(r_); dx, dy = X - cx, Y - cy - y; sx, sy = math.cos(a) * dx + math.sin(a) * dy + cx, -math.sin(a) * dx + math.cos(a) * dy + cy
    lim = np.interp(Y + y0, (1200, 1400), (432, 560)); lo_ = np.interp(Y + y0, (1200, 1300), (388, 330)); e = np.clip((lim - np.abs(X - cx)) / (lim - lo_), 0, 1); e = e * e * (3 - 2 * e); e = e * np.clip((f - 210 - Y) / 60, 0, 1); g = np.clip((f - Y) / 520, 0, 1); g = 34 * k * g * g * (3 - 2 * g)
    # the men's heads are hard: cut out where their hair is found, moved down with the knees and laid back over the rest
    band = q[int(840 - y0):int(925 - y0)]; dark = ((band[..., :3].max(2) < 60) & (band[..., 3] > 200)).sum(0) > 40; H = np.zeros((h, w), np.uint8)
    for side in (-1, 1):
        xs = np.nonzero(dark)[0]; xs = xs[(side * (xs - cx) > 290) & (side * (xs - cx) < 800)]
        if len(xs) > 30:
            a_, b_ = float(xs.min()), float(xs.max()); b_ = max(b_, a_ + 268) if side > 0 else b_; a_ = min(a_, b_ - 268) if side < 0 else a_; c_ = (a_ + b_) / 2; w_ = int((b_ - a_) / 2); G_ = np.zeros((h, w), np.uint8); cv2.ellipse(H, (int(c_), int(1008 - y0)), (w_ + 24, 208), 0, 0, 360, 255, -1, cv2.LINE_AA); cv2.ellipse(G_, (int(c_), int(1008 - y0)), (w_ + 58, 236), 0, 0, 360, 255, -1, cv2.LINE_AA)
            near = (side * (X - c_) < -.3 * w_) & (Y + y0 > (1072 if side > 0 else 930)) & (Y + y0 < 1240) & (side * (X - cx) < 392 - (14 if side > 0 else 0)); H = np.maximum(H, np.where(near, 0, G_).astype(np.uint8))                                                      # wider everywhere but where Mom's finger and the hands on the armchair are
    H = H[..., None] / 255.; body = cv2.remap((q * (1 - H)).astype(np.uint8), (X + (sx - X) * e).astype(np.float32), (Y - g * (1 - e) + (sy - Y) * e).astype(np.float32), cv2.INTER_LINEAR); head = cv2.warpAffine((q * H).astype(np.uint8), np.float32([[1, 0, 0], [0, 1, 34 * k]]), (w, h))
    under = cv2.remap(q, X, (Y - g).astype(np.float32), cv2.INTER_LINEAR); under[(np.abs(X - cx) < 384) | (Y + y0 < 1120) | (Y + y0 > np.where(X > cx, 1560, 1420))] = 0                       # his collar and chest as they are, behind what gives: no hole at the neck
    collar = under.copy(); collar[(np.abs(X - cx) < 392 + .5 * np.clip(Y + y0 - 1345, 0, None)) | (Y + y0 > np.where(X > cx, 1520, 1345)) | (Y + y0 < 1165)] = 0
    return stack(under, body, collar, head)
import shake as SK; SHK = SK.Shake(frames(CS, "fot"), D + "clench.png"); S0 = SK.LAST; KN = [(1 / 24, 9), (8 / 24, 12), (14 / 24, 9), (20 / 24, 5)]        # the opening is Tomas's clip: the armchair jumps in their hands, then they walk; the camera is knocked each time it lands
VIS = dict(A="shout", E="clench", O="o", U="o", R="o", S="clench", C="clench", L="shout", F="clench", M="clench")
def mouth_(t):
    u = t - AT["down"]; q, d = FM.SEQ["down"][:2]
    if u < 0 or u > d: return "clench" if u < 0 else "shout"
    return VIS.get(DM.get([c for a, c in q if a <= u + 1e-6][-1:][0] if q[0][0] <= u else "M", "M"), "clench")
def opening(im, t):
    q = SHK.get(SHK.frames(t), mouth_(t)); return lay_down(im, green(q, 1476 / 1080), -549, FEET - 1435)
def knock(t): return sum(a * spring(t - at, 7., 11.) for at, a in KN if t > at) if t < S0 + .3 else 0
def carry(im, name, t, dy=0.):
    L, s, x0, *_ = CL_[name]; q = green(cv2.imread(L[IDX(name, t)]), s); x0 = int(round(x0)); y0 = int(round(FEET - 700 * s)); q = slip(q, t, x0, y0) if name == "mom" else q
    return lay_down(im, q, x0, y0 + dy, s)
def lay_down(im, q, x0, y0, s=2.05):
    x0, y0 = int(round(x0)), int(round(y0)); a0, a1 = max(0, x0), min(1512, x0 + q.shape[1]); v = q[:, a0 - x0:a1 - x0]; n_, lb, st_, _ = cv2.connectedComponentsWithStats((v[..., 3] > 60).astype(np.uint8)); drop = [k for k in range(1, n_) if st_[k, 2] < 74]
    if drop: v = v.copy(); v[cv2.dilate(np.isin(lb, drop).astype(np.uint8), np.ones((5, 5), np.uint8)) > 0] = 0; q = q.copy(); q[:, a0 - x0:a1 - x0] = v                 # a sleeve or a shoe alone at the edge is nobody's
    foot = (q[int(655 * s):int(705 * s), :, 3] > 127).any(0); xs = np.nonzero(foot)[0]; sh = im.copy(); xs = xs[(xs + x0 > -200) & (xs + x0 < 1700)]
    if len(xs):
        g = np.split(xs, np.nonzero(np.diff(xs) > 330)[0] + 1)
        for k in g:
            if len(k) > 40: cv2.ellipse(sh, (int((k[0] + k[-1]) / 2 + x0), FEET - 12), (int((k[-1] - k[0]) / 2 + 26), 26), 0, 0, 360, (38, 30, 120), -1, cv2.LINE_AA)
        im = cv2.addWeighted(im, .55, sh, .45, 0)
    r = im[max(0, y0):y0 + q.shape[0], a0:a1]; r[:] = over(r, q[max(0, -y0):, a0 - x0:a1 - x0]); return im
# ---- the two women on the shelf's acting
_l = {}; NP = [1]
def lay_(n, who, m=None):
    if (n, who, m) not in _l:
        os.chdir(GD); l = GG.layers(n)[who]; os.chdir(_c)
        if m is not None and who == "P":                                                                # what is left of the painted smile beside our mouth: ticks and dots
            if (n, m, "ok") not in _l:
                f = FM.face(n, m).copy(); z = np.zeros(f.shape[:2], np.uint8)
                for p, q, w in {18: (((1122, 1035), (1106, 1058), 20),), 17: (((974, 1081), (966, 1107), 14),), 3: (((951, 1098), (953, 1096), 16), ((1045, 1079), (1047, 1079), 14))}[n]: cv2.line(z, p, q, 1, w)
                y0, y1, x0, x1 = 960, 1200, 880, 1320; f[y0:y1, x0:x1] = cv2.inpaint(f[y0:y1, x0:x1], z[y0:y1, x0:x1], 5, cv2.INPAINT_TELEA); FM._f[n, m, None, None] = f; _l[n, m, "ok"] = 1
        if m is not None: a = l[..., 3:]; l = np.dstack([(FM.face(n, m)[..., :3] * (a / 255.)).astype(np.uint8), a])
        _l[n, who, m] = l
    return nopuff()[0] if (n, who, m) == (8, "R", None) and NP[0] else _l[n, who, m]
LOUD = {}
def loud(key, t):
    """how loud the take is now, 0..1, smoothed: the head moves with the voice, still between the words"""
    if key not in LOUD: x, sr = A[key]; x = x if x.ndim == 1 else x[:, 0]; k = sr // 60; e = np.sqrt(np.convolve(x[:len(x) // k * k].reshape(-1, k).std(1) ** 2, np.ones(7) / 7, "same")); LOUD[key] = e / e.max()
    i = (t - AT[key]) * 60; return float(np.interp(i, np.arange(len(LOUD[key])), LOUD[key], 0, 0))
def beat(seq, t):
    """from drawing to drawing: the new one arrives and she HOLDS it. No code bends a painted figure (rules-motion 5g, lesson 325; Tomas, 30 Dec: "labai daug liko lingavimo")"""
    return seq[max(k for k in range(len(seq)) if seq[k][0] <= t + 1e-6)][1], 0., 0.
EYES = {4: ((327, 982), (434, 976)), 6: ((330, 982), (440, 980)), 7: ((330, 1040), (438, 1035)), 15: ((334, 986), (433, 982)), 16: ((335, 989), (440, 986))}
@functools.lru_cache(None)
def shut(n):
    """Ruby's take n with her eyes shut: her own skin over the eyes, the lash line at the bottom"""
    l = lay_(n, "R").copy(); (x0, y0), _ = EYES[n]; sk = np.median(l[y0 + 50:y0 + 58, x0 - 6:x0 + 26].reshape(-1, 4), 0)
    for x, y in EYES[n]: cv2.ellipse(l, (x, y + 1), (39, 27), -4, 0, 360, [float(v) for v in sk], -1, cv2.LINE_AA); cv2.ellipse(l, (x, y - 4), (36, 21), -4, 12, 168, (20, 16, 30, 255), 7, cv2.LINE_AA)
    return l
def blinks(t): return any(0 <= t - b < .1 for b in BLINK)
HW = np.clip((1190 - GG.gy) / 80, 0, 1); HW = HW * HW * (3 - 2 * HW)
def nod(b, key, at, x0=700):
    """only Mom's head goes with the loud syllables; her body holds its pose"""
    return b                                                                                            # her head is not bent either
    v = 11 * loud(key, at) if key and at >= AT[key] else 0
    return b if v < .3 else cv2.remap(b, GG.gx, GG.gy - GG.Y0 - v * HW * np.clip((GG.gx - x0) / 60, 0, 1), cv2.INTER_LINEAR)
def lips(l, h, box=(1070, 1033, 1246, 1122), mid=1066):
    """her drawn mouth on take 11 opens a little more and less with the voice; nothing else on the face moves"""
    x0, y0, x1, y1 = box; p = l[y0:y1, x0:x1]; Y, X = np.mgrid[0:y1 - y0, 0:x1 - x0].astype(np.float32); w = np.clip(np.minimum(np.minimum(X, x1 - x0 - 1 - X), np.minimum(Y, y1 - y0 - 1 - Y)) / 8, 0, 1); yc = mid - y0; o = l.copy(); o[y0:y1, x0:x1] = cv2.remap(p, X, Y * (1 - w) + (yc + (Y - yc) / h) * w, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); return o
def lips_(b, h): f = np.zeros((2688, 1512, 4), np.uint8); f[GG.Y0:GG.Y0 + b.shape[0]] = b; return lips(f, h)[GG.Y0:GG.Y0 + b.shape[0]]
def act(im, who, seq, t, key=None, amp=9, dx=0.):
    n, le, sq = beat(seq, t); m = None; at = t + BASE[0]
    if key and FM.sound(key, at): m = FM.MM[FM.sound(key, at)]
    b = GG.bend(shut(n) if who == "R" and n in EYES and blinks(at) else lay_(n, who, m), le, sq); b = lips_(b, .74 + .46 * loud(key, at)) if m and n == 11 else b; b = cv2.warpAffine(b, np.float32([[1, 0, dx], [0, 1, 0]]), (b.shape[1], b.shape[0])) if abs(dx) > .3 else b; im[GG.Y0:GG.Y0 + b.shape[0]] = over(im[GG.Y0:GG.Y0 + b.shape[0]], b); return im
SIDE = 1 / (1 + np.exp(-(GG.gx - 690) / 40))
def pair(im, n, le, sq, t, key=None, hand=0., come=(0., 0., 0.), x0=800):
    """the takes where one holds the other's hand or microphone: one drawing"""
    at = t + BASE[0]; m = FM.MM[FM.sound(key, at)] if key and FM.sound(key, at) else None; b = nod(GG.bend(lay_(n, "P", m), le, sq, hand), key, at, x0)
    if any(abs(v) > .5 for v in come): R_, S_, M_ = come; b = cv2.remap(b, (GG.gx - (R_ * (1 - SIDE) + M_ * SIDE) * GG.U ** 1.3).astype(np.float32), (GG.gy - GG.Y0 - S_ * (1 - SIDE) * GG.U).astype(np.float32), cv2.INTER_LINEAR)          # the first drawings: each still on the way from the pose before
    im[GG.Y0:GG.Y0 + b.shape[0]] = over(im[GG.Y0:GG.Y0 + b.shape[0]], b); return im
for n_ in (2, 3, 17, 18): q_ = cv2.imread(PT.RM + "cutouts/%02d_%s.webp" % (n_, "mom" if n_ == 2 else "both"), -1); q_ = (q_[..., :3] * (q_[..., 3:] / 255.) + 128 * (1 - q_[..., 3:] / 255.)).astype(np.uint8); FM.SET[n_] = q_
FM.MARK[18] = FM.MARK[4]; FM.MARK[17] = [(897, 1010), (1108, 957)]; FM.MARK[3] = [(880, 1012), (1105, 990)]; FM.MARK[2] = [(x + 0, y + 0) for x, y in FM.MARK[3]]
@functools.lru_cache(None)
def nopuff():
    """take 8 without its little cloud (chin, earring and sleeve drawn whole again), and the cloud alone"""
    NP[0] = 0; l = lay_(8, "R"); NP[0] = 1; x0, y0, z = 380, 1100, 5; c = cv2.resize(l[y0:y0 + 140, x0:x0 + 160], None, fx=z, fy=z, interpolation=cv2.INTER_CUBIC); w = ((c[..., :3].min(2) > 232)).astype(np.uint8); n, L_, st, _ = cv2.connectedComponentsWithStats(w); m = (L_ == 1 + st[1:, 4].argmax()).astype(np.uint8); out = cv2.dilate(cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((25, 25), np.uint8)), cv2.getStructuringElement(2, (27, 27))); wide = cv2.dilate(m, cv2.getStructuringElement(2, (47, 47))); cv2.circle(wide, (200, 212), 34, 1, -1)
    puff = np.zeros_like(c); a = cv2.GaussianBlur(out * 255, (0, 0), 2); puff[..., :3] = np.where(cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((25, 25), np.uint8))[..., None] > 0, 255, np.array((24, 20, 33), np.uint8)); puff[..., 3] = 255; puff = (puff * (a[..., None] / 255.)).astype(np.uint8)
    d = c.copy(); ink = (12, 8, 28, 255); P_ = lambda *p: [np.int32(p)]; plum = [float(v) for v in np.median(c[380:410, 200:270].reshape(-1, 4), 0)]; skin = [float(v) for v in np.median(c[250:300, 60:120].reshape(-1, 4), 0)]; cream = [float(v) for v in np.median(c[560:640, 150:300].reshape(-1, 4), 0)]; A = np.zeros(c.shape[:2], np.uint8)
    cv2.fillPoly(d, P_((400, 130), (500, 180), (600, 460), (100, 455), (330, 240)), plum, cv2.LINE_AA); cv2.fillPoly(d, P_((497, 160), (640, 160), (640, 432), (497, 440)), (0, 0, 0, 0)); cv2.fillPoly(d, P_((150, 180), (330, 180), (330, 240), (240, 330), (150, 400), (90, 380)), skin, cv2.LINE_AA); cv2.polylines(d, P_((420, 90), (380, 170), (330, 242), (240, 330), (150, 398), (60, 446)), False, ink, 26, cv2.LINE_AA)
    cv2.ellipse(d, (458, 215), (36, 62), 0, 0, 360, ink, -1, cv2.LINE_AA); cv2.ellipse(d, (458, 212), (25, 50), 0, 0, 360, (45, 190, 245, 255), -1, cv2.LINE_AA); d[:150] = c[:150]
    cv2.fillPoly(d, P_((300, 450), (622, 440), (606, 580), (290, 580)), cream, cv2.LINE_AA); cv2.polylines(d, P_((60, 446), (300, 462), (640, 436)), False, ink, 26, cv2.LINE_AA); cv2.polylines(d, P_((440, 455), (424, 500), (420, 585)), False, ink, 24, cv2.LINE_AA)
    k = cv2.GaussianBlur(cv2.dilate(wide, np.ones((3, 3), np.uint8)) * 255, (0, 0), 2)[..., None] / 255.; d = (c * (1 - k) + d * k).clip(0, 255).astype(np.uint8); o = l.copy(); o[y0:y0 + 140, x0:x0 + 160] = cv2.resize(d, (160, 140), interpolation=cv2.INTER_AREA); return o, cv2.resize(puff, None, fx=.4, fy=.4, interpolation=cv2.INTER_AREA)
def cloud(im, u, d=.8):
    """the breath leaves her mouth, grows, sails off and is gone"""
    if not 0 <= u < d: return im
    v = u / d; z = (.35 + .85 * ss(v / .35)) * (1 - ss((v - .72) / .28)) / 2; p = nopuff()[1]
    if z < .02: return im
    x, y = 430 + 190 * v ** .8, 1172 - 120 * v ** 1.5; M = np.float32([[z, 0, x - p.shape[1] * z / 2], [0, z, y - p.shape[0] * z / 2]]); return over(im, cv2.warpAffine(p, M, (1512, 2688), flags=cv2.INTER_AREA))
def says(im, key, t):
    """Ruby's own painted open mouth (take 8) opens and shuts with the sounds"""
    if t < AT[key] - .05 or t > AT[key] + 1.: return im
    H_ = dict(A=1.08, Æ=1.08, O=.95, E=.8, I=.85, U=.7, R=.7, L=.62, C=.52, S=.52, J=.6, F=.42, M=.36); h = float(np.mean([H_.get(FM.sound(key, t + q), .5) for q in (-.08, -.05, -.02, .01, .04, .07)]))         # a drawing of its own on every frame
    x0, y0, x1, y1 = 306, 1098, 416, 1184; p = im[y0:y1, x0:x1]; skin = np.median(im[1150:1165, 290:306].reshape(-1, 3), 0); m = (np.abs(p.astype(int) - skin).max(2) > 26).astype(np.uint8); n, l, st, _ = cv2.connectedComponentsWithStats(m); m = (l == 1 + st[1:, 4].argmax()).astype(np.uint8) if n > 1 else m
    big = cv2.dilate(m, np.ones((9, 9), np.uint8)); clean = cv2.inpaint(p, cv2.dilate(m, np.ones((13, 13), np.uint8)), 5, cv2.INPAINT_TELEA); top = np.nonzero(m.any(1))[0].min(); M = np.float32([[1, 0, 0], [0, h, top * (1 - h)]]); S_ = (x1 - x0, y1 - y0)             # the lips alone are pressed; the chin and the jaw stay as painted
    a = cv2.GaussianBlur(cv2.warpAffine(big * 255, M, S_, flags=cv2.INTER_AREA), (0, 0), 1.2)[..., None] / 255.; o = im.copy(); o[y0:y1, x0:x1] = (clean * (1 - a) + cv2.warpAffine(p, M, S_, flags=cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE) * a).astype(np.uint8); return o
BLINK = [.7, 2.3, 10.4, 14.6]; BASE = [0.]; NR, NL = over(NO_R, CL), over(NO_L, CR)
# ---- Father, and his men from Tomas's picture
_d = {}
_YX = np.meshgrid(np.arange(1512, dtype=np.float32), np.arange(2688, dtype=np.float32))
def nodmap(l, dy): w = np.clip((1300 - _YX[1]) / 90, 0, 1); return _YX[0], _YX[1] - dy * w * w * (3 - 2 * w)                          # the head and the shoulders; his feet stay
DK = 1204 / 861.; DX = 660                                                                              # his size against the clip, and his one mark in the studio, for the rest of the film
@functools.lru_cache(20)
def dl(lo, up, g, x=DX):
    a = DW.pose(lo, up) if lo != up else DW.fig(up)[0]; return cv2.warpAffine(a, np.float32([[DK, 0, x + (g - DW.MX) * DK], [0, DK, 2076 - 1111 * DK]]), (1512, 2688), flags=cv2.INTER_CUBIC)
@functools.lru_cache(12)
def lipped(up, c, h=1.):
    """our mouths over the clip's shut one, on the picture he stands in"""
    def f(k): import iwry_mouths as IM; q = k.c; q.save(); q.translate(DX + ({70: 312, 71: 313, 72: 314}.get(up, 316 if up < 100 else 320) - DW.MX) * DK, 2076 + (461 - 1111) * DK); q.scale(2.1, 2.1 * h); IM.mouth(k, 0, 0, c, (.906, .753, .643), erase=(23, 11)); q.restore()
    b = dl(up, up, 0.); m = layer(f)[0]; return np.dstack([over(b[..., :3], m), b[..., 3]])
UP, C0, LX = .62, .88, -849                                                                         # Ruby: in the air after .62 s, then his clip from its second C0; the two men stand at her armchair as they do at Mom's
RATE = 36.; I0 = 26                                                                                      # clip drawings a second while he walks, and the drawing the shot opens on: he is already in the door
def enter(u): return min(DW.N - 1, I0 + int(u * RATE))
LOOK = [128, 128, 78, 76, 74, 72, 71, 70, 70, 1]; TURN = [1, 1, 70, 70, 71, 72, 74, 76, 78, 80, 128]; SIP = [80, 78, 76, 74, 72, 70, 1, 2, 4, 6, 8, 10, 12, 14, 16, 17, 18, 19, 20, 21, 22]
def pa(key, t, u, sip=None):
    """Father: walks in and stops (u in "dad"), turns to the room, talks, sips"""
    if sip is not None and 0 <= u - sip < 1.5: w = u - sip; i = int(w * 34) if w < .75 else int((1.5 - w) * 34); up = SIP[max(0, min(len(SIP) - 1, i))]; return dl(62, up, 0.) if up < 60 else dl(up, up, 0.)
    if key == "dout" and enter(u) < DW.N - 1: i = enter(u); return dl(DW.WAY[i], DW.walk_up(i), float(DW.G[i]))
    if key == "dout": i = int((u - (DW.N - 1 - I0) / RATE) * 30); up = TURN[min(i, len(TURN) - 1)]
    elif key == "dnot" and u < .58: i = int(u * 30); up = LOOK[min(i, len(LOOK) - 1)]
    elif key == "dnot": i = int((u - .58) * 30); up = TURN[i] if i < 6 else min(164, 141 + 8 * (i - 6))
    else: up = 128
    s_ = FM.sound(key, t) if key else None
    if up < 60: return dl(62, up, 0.)
    return lipped(up, DM[s_], round((.62 + .75 * loud(key, t)) * 90) / 90) if s_ else dl(up, up, 0.)
def men():
    a = cv2.imread(PIC); g = green(a, 1.); h, w = a.shape[:2]; k = 1.56; o = []
    for poly, cx in (([(60, 60), (440, 60), (440, 280), (430, 300), (466, 500), (466, 610), (470, 941), (60, 941)], 318), ([(830, 60), (830, 262), (853, 277), (872, 291), (886, 318), (886, 338), (871, 400), (879, 416), (878, 432), (868, 507), (860, 543), (890, 610), (820, 941), (1200, 941), (1200, 60)], 945)):
        m = np.zeros((h, w), np.uint8); cv2.fillPoly(m, [np.int32(poly)], 1); o.append((g * m[..., None], cx))
    return [cv2.warpAffine(l, np.float32([[k, 0, X - cx * k], [0, k, 1895 - 912 * k]]), (1512, 2688), flags=cv2.INTER_CUBIC) for (l, cx), X in zip(o, (588, 924))]
MEN = men(); BOTH = PT.bare(PT.L_, PT.R_)
def grab():
    """his picture's two men on either side of Mom's armchair, bodies and front hands apart"""
    a = cv2.imread(PIC); g = green(a, 1.); h, w = a.shape[:2]; k = 1.56; o = []
    for poly in ([(60, 60), (440, 60), (440, 280), (430, 300), (466, 500), (466, 610), (470, 941), (60, 941)], [(830, 60), (830, 262), (853, 277), (872, 291), (886, 318), (886, 338), (871, 400), (879, 416), (878, 432), (868, 507), (860, 543), (890, 610), (820, 941), (1200, 941), (1200, 60)],
                 [(440, 535), (476, 546), (476, 560), (483, 573), (491, 580), (503, 588), (528, 581), (541, 577), (548, 585), (543, 596), (527, 604), (490, 613), (462, 606), (446, 600), (425, 600)], [(860, 543), (848, 549), (849, 553), (836, 551), (822, 562), (806, 565), (797, 574), (797, 580), (785, 583), (771, 580), (767, 588), (772, 600), (800, 614), (840, 612), (866, 598), (880, 610), (900, 600), (900, 540)]):
        m = np.zeros((h, w), np.uint8); cv2.fillPoly(m, [np.int32(poly)], 1); o.append(cv2.warpAffine(g * m[..., None], np.float32([[k, 0, 127], [0, k, FEET - 912 * k]]), (1512, 2688), flags=cv2.INTER_CUBIC))
    return o
GRAB = grab()
# ---- the club
def tvpic(t): BASE[0] = 0; im = act(ROOM.copy(), "M", [(0, 1, 0, 0), (.9, 4, 1, .8)], t); return onair(act(im, "R", [(0, 15, 0, 0), (.95, 7, -1, .8)], t), "MOM IS NOT LEAVING")
_cl = {}; MAN = []; GUARD0 = DC.guard
def CLUBCAM(im): return cv2.warpAffine(im, np.float32([[1.2, 0, -108], [0, 1.2, -258]]), (1080, 1920), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
def clubf(t, what, cam=True):
    """he counts; or the bench is empty"""
    sys.path.insert(0, S2 + "split"); sys.argv = ["x", "", W_]; import club_s2_v1 as K2
    if not hasattr(K2, "oneglass"):                                           # one glass, at the same mark in every shot of the club, beside the money and never under it
        import inspect; src = inspect.getsource(K2.table); o = "((262, 344) if not GEMINI_FATHER[0] else (330, 360))"; assert o in src; exec(src.replace(o, "()"), vars(K2)); K2.oneglass = 1
    if "g" not in _cl:                                                         # his two men are the men of Tomas's picture here too, to the elbow; the table hides the rest
        a = cv2.imread(PIC); g = green(a, 1.); m = np.zeros(a.shape[:2], np.uint8); cv2.fillPoly(m, [np.int32([(60, 60), (440, 60), (440, 280), (430, 300), (452, 500), (452, 560), (60, 560)])], 1); _cl["g"] = np.ascontiguousarray(g * m[..., None])
    def man(k, x, feet, s_, flip=False, **kw):
        c = k.c; q = _cl["g"]; c.save(); c.translate(x, K2.TABLE_Y + 8); c.scale(-.46 if flip else .46, .46); c.set_source_surface(cairo.ImageSurface.create_for_data(q, cairo.FORMAT_ARGB32, q.shape[1], q.shape[0]), -318, -515); c.get_source().set_filter(cairo.FILTER_GOOD); c.paint(); c.restore()
    MAN[:] = [man]; K2.dc.guard = man; n = counting(t) if what == "count" else "gone"
    if n not in _cl: _cl[n] = club(np.full((607, 1080, 3), 90, np.uint8), cast=False) if n == "gone" else club(np.full((607, 1080, 3), 90, np.uint8), note=cell(*n))
    if n != "gone" and (n, "cup") not in _cl: _cl[n] = cup_(_cl[n]); _cl[n, "cup"] = 1
    K2.dc.guard = GUARD0; im = _cl[n].copy(); x, y, w = [2 * v for v in (K2.TV_OUT[0] + 7, K2.TV_OUT[1] + 7, K2.TV_OUT[2] - 14)]; h = int(w * 9 / 16); im[y:y + h, x:x + w] = cv2.resize(tvpic(min(t, 3.)), (w, h), interpolation=cv2.INTER_AREA)
    if what == "count": im = heap(im, t); im = glance(im, t)
    return CLUBCAM(im) if cam else im
_lk = {}
@functools.lru_cache(None)
def cell(n, eyes="down"):
    """a drawing of him counting (library money_count_v1) with his eyes on the money, shut, or up at the television: only the pupils and the lids are ours"""
    a = cv2.imread(COUNT % n, -1)
    if eyes == "down": return a
    z = 4; x0, y0 = 180, 140; p = cv2.resize(a[y0:y0 + 60, x0:x0 + 150], None, fx=z, fy=z, interpolation=cv2.INTER_CUBIC); ink = (18, 18, 36, 255); P = lambda x, y: (int((x - x0) * z), int((y - y0) * z)); sk = [float(v) for v in np.median(p[int(52 * z):int(56 * z), int(68 * z):int(80 * z)].reshape(-1, 4), 0)]
    for cx in (217.7, 293.7):
        m = np.zeros(p.shape[:2], np.uint8); cv2.ellipse(m, P(cx, 164), (int(20.6 * z), int(21 * z)), 0, 0, 360, 255, -1, cv2.LINE_AA); m[:P(0, 160)[1]] = 0; q = p.copy(); q[:] = (253, 253, 252, 255) if eyes == "up" else sk
        if eyes == "up": cv2.circle(q, P(cx, 168.5), int(9.6 * z), ink, -1, cv2.LINE_AA)
        else: cv2.ellipse(q, P(cx, 164), (int(24 * z), int(19 * z)), 0, 20, 160, ink, int(4.4 * z), cv2.LINE_AA)
        m = m[..., None] / 255.; p[:] = (p * (1 - m) + q * m).astype(np.uint8)
    a = a.copy(); a[y0:y0 + 60, x0:x0 + 150] = cv2.resize(p, (150, 60), interpolation=cv2.INTER_AREA); return a
def counting(t):
    """he counts; the note stops in the air: he has seen the television"""
    return (int(t * 12) + 12) % 16 + 1 if t < .58 else 4, "down" if t < .66 else "shut" if t < .72 else "up"
def lookup(u):
    """Father close: the note still in the air, his eyes on the television; a slow blink; the note goes down into the rest and he leans in to get up"""
    import inspect; clubf(0, "gone"); sys.path.insert(0, S2 + "split"); import club_s2_v1 as K2
    n = 4 if u < .5 else 5 + min(3, int((u - .5) * 13)); lean = int(round(8 * ss((u - .80) / .2))); k = (n, "shut" if .28 <= u < .38 else "up", lean)
    if k not in _lk:
        src = inspect.getsource(K2.render).replace("W * 2, H * 2", "W * 4, H * 4").replace("c.scale(2, 2)", "c.scale(4, 4)").replace("(H * 2, W * 2, 4)", "(H * 4, W * 4, 4)"); assert src.count("* 4") >= 4; ns = dict(vars(K2)); f0 = K2.dc.father; g0 = K2.dc.guard; a = cell(n, k[1])
        K2.dc.father = lambda k_, x, feet, s_, **q: png(k_.c, a, (x, K2.TABLE_Y + 6 + lean * .9), (256, 500), .44 * (1 + .006 * lean)); K2.dc.guard = MAN[0]; ns["ruby_call_pic"] = lambda: np.full((607, 1080, 3), 90, np.uint8)
        try: exec(src, ns); q = ns["render"]("V1", "warm")
        finally: K2.dc.father = f0; K2.dc.guard = g0
        _lk[k] = cup_(money_(q, 4), 4)
    q = _lk[k]; z = .92 + .10 * ss(u / 1.0); return cv2.warpAffine(q, np.float32([[z, 0, 540 - 1050 * z], [0, z, 300 - 1886 * z]]), (1080, 1920), flags=cv2.INTER_AREA if z < 1 else cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
def money_(q, k=2):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 540 * k, 960 * k); c = cairo.Context(s); c.scale(k, k)
    for i, (x, r) in enumerate(((378, -2), (381, 3), (375, -4), (379, 1), (384, 9))): c.save(); c.translate(x, 695 - 5.5 * i); c.rotate(math.radians(r)); c.rectangle(-33, -9, 66, 10); c.set_source_rgb(*((.50, .66, .42) if i % 2 else (.60, .75, .51))); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(2); c.stroke(); c.restore()
    s.flush(); return over(q, np.ndarray((960 * k, 540 * k, 4), np.uint8, s.get_data()))
NOTES = ((378, -2), (381, 3), (375, -4), (379, 1), (384, 9)); FALL = (.04, .22, .42, .62)
def note_(c, x, y, r, i): c.save(); c.translate(x, y); c.rotate(math.radians(r)); c.rectangle(-33, -9, 66, 10); c.set_source_rgb(*((.50, .66, .42) if i % 2 else (.60, .75, .51))); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(2); c.stroke(); c.restore()
def heap(q, t):
    """a note leaves his hand, turns over in the air and lands on the heap, and the next one"""
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1080, 1920); c = cairo.Context(s); c.scale(2, 2); note_(c, *(NOTES[0][0], 695, NOTES[0][1]), 0)
    for i, f in enumerate(FALL, 1):
        v = (t - f + .26) / .26; x, r_ = NOTES[i]
        if v >= 1: b = 2.5 * math.exp(-(t - f) * 16); note_(c, x, 695 - 5.5 * i + b, r_, i)
        elif v > 0: note_(c, 300 + (x - 300) * v, 668 - 34 * math.sin(math.pi * v) + (27 - 5.5 * i) * v ** 2, r_ - 38 * (1 - v), i)
    s.flush(); return over(q, np.ndarray((1920, 1080, 4), np.uint8, s.get_data()))
def glance(im, t):
    """the man on the right lifts his chin to the television"""
    a = 7.5 * ss((t - .4) / .12) + 2.5 * spring(t - .52, 3., 12.) if t > .4 else 0
    if a < .1: return im
    x0, y0, x1, y1 = 690, 985, 930, 1262; p = im[y0:y1, x0:x1].copy()
    if "bare" not in _cl: _cl["bare"] = club(np.full((607, 1080, 3), 90, np.uint8), cast=False)
    if "hm" not in _cl: m = cv2.morphologyEx((np.abs(p.astype(int) - _cl["bare"][y0:y1, x0:x1]).max(2) > 10).astype(np.uint8), cv2.MORPH_CLOSE, np.ones((25, 25), np.uint8)); m[-26:] = 0; _cl["hm"] = cv2.GaussianBlur(m * 255, (0, 0), 1.)
    m = _cl["hm"]; M = cv2.getRotationMatrix2D(((x1 - x0) / 2, y1 - y0 - 22), a, 1.); M[1, 2] -= a * .9; al = cv2.warpAffine(m, M, (x1 - x0, y1 - y0))[..., None] / 255.; h = cv2.warpAffine(p, M, (x1 - x0, y1 - y0), flags=cv2.INTER_CUBIC); b = _cl["bare"][y0:y1, x0:x1]; k = m[..., None] / 255.; o = p * (1 - k) + b * k; im[y0:y1, x0:x1] = (o * (1 - al) + h * al).clip(0, 255).astype(np.uint8); return im
def cup_(q, k=2, x=334, y=697):
    """his coffee, by the money: he takes it along"""
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 540 * k, 960 * k); c = cairo.Context(s); c.scale(k, k); c.translate(x, y); L = lambda col, w=1.8: (c.set_source_rgb(*col), c.fill_preserve(), c.set_source_rgb(*INK), c.set_line_width(w), c.stroke())
    c.save(); c.scale(1, .24); c.arc(0, 0, 21, 0, 7); c.restore(); L((.93, .93, .91)); c.arc(12, -13, 5.5, 0, 7); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke_preserve(); c.set_source_rgb(.95, .95, .93); c.set_line_width(2); c.stroke()
    c.move_to(-12, -21); c.curve_to(-12, -7, -7, -2, 0, -2); c.curve_to(7, -2, 12, -7, 12, -21); c.close_path(); L((.97, .97, .95)); c.save(); c.translate(0, -21); c.scale(1, .25); c.arc(0, 0, 12, 0, 7); c.restore(); L((.26, .15, .08)); s.flush(); return over(q, np.ndarray((960 * k, 540 * k, 4), np.uint8, s.get_data()))
RISE = 150
def leave(u):
    """the booth: his men go first and last, he goes between them with the cup; the money stays"""
    im = clubf(u + 2.05, "gone", False); sys.path.insert(0, S2 + "split"); import club_s2_v1 as K2; ty = 2 * K2.TABLE_Y; o = im.copy(); q = _cl["g"]
    w = max(0, u - .34); r = ss(u / .30); r += .07 * spring(u - .28, 3., 10.) * (u > .28)                # up from the bench first, leaning over the table, then away
    def bust(o, x, ph, up): f = .92; b = 9 * abs(math.sin(math.pi * (w * 2.6 + ph))) * min(1, w * 8); a = cv2.getRotationMatrix2D((318, 515), -2.5 * min(1, w * 6), f); a[0, 2] += x - 318; a[1, 2] += ty + 16 - up * ss((u - .12) / .2) - b - 515; return over(o, cv2.warpAffine(q, a, (1080, 1920), flags=cv2.INTER_AREA))
    e = lambda w: 640 * max(0, w) - 90 * ss(min(1, max(0, w) / .25)) * .5
    o = bust(o, 850 + 1.15 * e(w + .04), 0, 38); o = bust(o, 170 + e(w - .1), .4, 38)
    n = min(30, 1 + int(u * 62)) if w < .14 else 30 + int((w - .14) * 34) % 17; a, h, cx = DW.fig(n); f = .83; y0 = 870 - 250 * f - 8 * abs(math.sin(math.pi * w * 2.3)) + RISE * (1 - r); L_ = 10 * math.sin(math.pi * min(1, u / .36)) if u < .36 else 0
    M = cv2.getRotationMatrix2D((cx, 860), -L_, f); M[0, 2] += 560 + .95 * e(w) - cx; M[1, 2] += y0 + 860 * f - 860; o = over(o, cv2.warpAffine(a, M, (1080, 1920), flags=cv2.INTER_AREA))
    m = np.zeros((1920, 1080), np.uint8); band = im[ty - 150:ty + 8].astype(int); m[ty - 150:ty + 8] = cv2.dilate(cv2.morphologyEx((band[..., 1] > 92).astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)), np.ones((9, 9), np.uint8)); m[ty:] = 1; m = cv2.GaussianBlur(m * 255, (0, 0), .8)[..., None] / 255.          # the lamp, the money and the table are in front of them
    return CLUBCAM((o * (1 - m) + im * m).astype(np.uint8))
# ---- the shots
_lens = lens
def lens(im, z=1., cx=540, top=167):
    """the wide studio sits 167 px lower than on the boards (Tomas, 30 Dec: "per aukstai pakelta"): no empty red third under the shoes; a close camera keeps its own place"""
    return _lens(im, z, cx, top - 167 * max(0., 1 - (z - 1) / .5))
def near(im, v):
    """the camera on Ruby alone: Mom's armchair is out of the picture (v 1), or both of them (v 0)"""
    z = 1 + .9 * v; return lens(im, z, 540 - 256 * v, 167 + 545 * v)
# ---- the tape goes back: what we have just seen, backwards, until she sits there again
def _rock():
    """the room's own armchair on its own floor shadow, to be tipped: the painted outline, not the redrawn one"""
    m = CR[..., 3:] / 255.; c = np.dstack([(ROOM * m).astype(np.uint8), CR[..., 3]]); k = cv2.GaussianBlur(cv2.dilate(CR[..., 3], np.ones((11, 11), np.uint8)), (0, 0), 2)[..., None] / 255.; return (ROOM * (1 - k) + NO_R * k).astype(np.uint8), c
ROCK = _rock()
def at_(t):
    """the clean picture of a moment already shown, without its LIVE sign"""
    global live; k, live = live, lambda im, *a: im; b = BASE[0]
    try: return shot(t)
    finally: live = k; BASE[0] = b
def lift(v):
    """she is put down (v 1 in the air .. 0) and the two men step away backwards (v 0 .. -1)"""
    up = 178 * max(0, v); on = 1 + min(0, v); im = over(BOTH.copy(), CL); im = act(im, "R", [(0, 7, 0, 0)], 1.); m = CR.copy(); BASE[0] = 0; l = GG.bend(lay_(15 if v > .1 else 4, "M"), 0, 0); m[GG.Y0:GG.Y0 + l.shape[0]] = stack(m[GG.Y0:GG.Y0 + l.shape[0]], l)
    L, R_, HL, HR = GRAB; dl, dr = -(1 - on) * 760, (1 - on) * 760; mv = lambda l, dx: cv2.warpAffine(l, np.float32([[1, 0, dx], [0, 1, 0]]), (1512, 2688))
    if on > 0: im = shadow(im, 623 + dl, FEET - 12, 150); im = shadow(im, 1400 + dr, FEET - 12, 150); im = over(over(im, mv(L, dl)), mv(R_, dr))
    im = over(im, cv2.warpAffine(m, np.float32([[1, 0, 0], [0, 1, -up]]), (1512, 2688)))
    if on > 0: im = over(over(im, mv(HL, dl)), mv(HR, dr))
    return lens(im)
def back1(u):
    if u < .16: return at_(T["finally"] + .42 * (1 - u / .16))
    if u < .84: return at_((DUR["out"] - .04) * (1 - (u - .16) / .68))
    return lift(1 - 2 * ss((u - .84) / .4))
def back2(u):
    """all the way back: Ruby is carried in again, Father walks out backwards, and there is Mom in the air: the film's first picture"""
    if u < .30: return at_(T["ruby"] + 2.6 * (1 - u / .30) + .02)
    if u < .56: return at_(T["dad"] + 1.5 * (1 - (u - .30) / .26))
    return at_(1.02 * max(0, 1 - (u - .56) / .36))
SLIP = dict(rew1=.85, rew2=.57)
def rewind(im, t, u, d, b_):
    """a tape running back: torn lines, the colours apart, noise bars; the show's band above stays; the sign says what it is"""
    i = int(round(t * FPS)); g = np.random.default_rng(i); k = min(1, u / .06, max(0, (d - u) / .12)); p = im[241:].copy(); h = p.shape[0]
    y = np.arange(h); dx = 5 * np.sin(y / 37 + i * 1.7) * k; bars = [((i * s_ + o) % (h + 200)) - 100 for s_, o in ((83, 0), (57, 640), (131, 1100))]
    for b in bars: dx = dx + 46 * k * np.exp(-((y - b) / 34.) ** 2) * (1 if b % 2 else -1)
    X, Y = np.meshgrid(np.arange(1080, dtype=np.float32), y.astype(np.float32)); c = [cv2.remap(p[..., q], X + (dx + o * k).astype(np.float32)[:, None], Y, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE) for q, o in ((0, 7), (1, 0), (2, -7))]; p = np.dstack(c).astype(np.float32)
    p[::4] *= 1 - .16 * k
    for b in bars:
        w = np.exp(-((y - b) / 13.) ** 2)[:, None]; nz_ = cv2.resize((g.random((h // 6 + 1, 90)) > .55).astype(np.float32), (1080, h), interpolation=cv2.INTER_NEAREST) * w * k * .8; p = p * (1 - nz_[..., None]) + 245 * nz_[..., None]
    if abs(u - b_) < .06:                                                                    # the tape slips where the walk ends and the armchair comes down: the whole picture rolls for four drawings
        w = 1 - abs(u - b_) / .09; p = np.roll(p, int(230 * w) * (1 if u < b_ else -1), 0); q = cv2.resize(g.random((h // 5 + 1, 54)).astype(np.float32), (1080, h), interpolation=cv2.INTER_NEAREST)[..., None]; m = (q > 1 - .72 * w); p = np.where(m, 60 + 190 * (q - (1 - .72 * w)) / (.72 * w), p)
    o = im.copy(); o[241:] = p.clip(0, 255).astype(np.uint8); s_ = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1080, 1920); c = cairo.Context(s_); c.select_font_face("Lilita One"); c.set_font_size(72); e = c.text_extents("REWIND"); W2 = 34 + 104 + 18 + e.width + 34
    x, y0 = 40, 262; c.rectangle(x, y0, W2, 104); c.set_source_rgb(.07, .06, .08); c.fill(); c.set_source_rgb(1, 1, 1); z = 4 * math.sin(i * 1.1)
    for q in (0, 48): c.move_to(x + 34 + q - z, y0 + 52); c.line_to(x + 34 + q + 46 - z, y0 + 24); c.line_to(x + 34 + q + 46 - z, y0 + 80); c.close_path(); c.fill()
    c.move_to(x + 34 + 104 + 18 - e.x_bearing, y0 + 52 - e.y_bearing - e.height / 2); c.show_text("REWIND"); s_.flush(); return over(o, np.ndarray((1920, 1080, 4), np.uint8, s_.get_data()))
import mictug as MT; TUG = MT.Tug(frames(CM, "mic"))
def _seats():
    """the room with its armchairs' floor shadows and no armchairs: the clip brings them"""
    k = cv2.GaussianBlur(cv2.dilate(np.maximum(CL[..., 3], CR[..., 3]), np.ones((11, 11), np.uint8)), (0, 0), 2)[..., None] / 255.; o = (ROOM * (1 - k) + BOTH * k).astype(np.uint8); o[1748:1779, 1412:1460] = np.median(o[1770:1778, 1390:1405].reshape(-1, 3), 0); return o            # the end of her armchair's back leg is not in its cutout
SEATS = _seats()
import reach as RC; REACH = RC.Reach(lay_(3, "P")); HOLD, SNAP = .34, 1.63                                       # one microphone, one move: her arm gets long, then it is hers again
def drawn(v):
    """how far Mom has it: snatched on "One", held while she says the rest, then one long draw; back in three frames"""
    k = lambda a, d: ss((v - a) / d); return (54 * k(0., .34) + 8 * k(.40, .5) + 52 * min(1, max(0, (v - .96) / .55)) ** .9) * (1 - k(SNAP - .10, .10))
def pull(v, t):
    """v: seconds since her hand is on it. The clip's own grab (drawings 19-54) had a second handle in her fist: not shown (Tomas, 30 Dec: "istrink ta vieta")"""
    im = over(over(BOTH.copy(), CL), CR)
    if v >= SNAP: im = over(over(im, lay_(2, "R")), lay_(2, "M"))
    else:
        l = REACH.get(drawn(v)); s_ = FM.sound("mthing", t)
        if s_: l = l.copy(); l[940:1196, 880:1330] = lay_(3, "P", FM.MM[s_])[940:1196, 880:1330]; l = lips(l, .66 + .62 * loud("mthing", t), (930, 1086, 1086, 1172), 1122)
        im = over(im, l)
    return near2(im, 1, 470, 1.32)
@functools.lru_cache(8)
def tug(i):
    q = green(TUG.get(i), 1373 / 720)
    if 104 <= i <= 110 or 150 <= i <= 153:                                                               # the quick drawings are smeared into the green: their edges lose it
        e = cv2.dilate((q[..., 3] < 250).astype(np.uint8), np.ones((13, 13), np.uint8)) > 0; b, g, r = (q[..., c].astype(int) for c in range(3)); k = e & (b < r + 30); q[..., 1] = np.where(k, np.minimum(g, (r + b) // 2 + 4), g).clip(0, 255)
    return lay_down(SEATS.copy(), q, -464, 600)
def heave(u, at):
    """0 on the floor .. 1 in the air: a dip, the pull, one overshoot"""
    if u < at: return -.05 * math.sin(math.pi * max(0, u - at + .16) / .16) if u > at - .16 else 0.
    return ss((u - at) / .17) + .09 * spring(u - at - .14, 3.2, 10.) * (u > at + .14)
def near2(im, v, cx, z=1.6, kick=0.):
    """close on an armchair: the men's knees are out of the picture (v 1), or the whole room (v 0)"""
    z = 1 + (z - 1) * v; return lens(im, z, 540 + (cx - 540) * v, 167 + 150 * v + kick)
def shot(t):
    n = [k for k, _ in LEN if T[k] <= t + 1e-6][-1]; u = t - T[n]; BASE[0] = T[n]
    if n == "out": return live(lens(carry(act(NR.copy(), "R", [(0, 7, 0, 0), (.95, 16, -1, 1.), (2.1, 6, 1, .8)], u), "mom", u - S0) if u >= S0 else opening(act(NR.copy(), "R", [(0, 7, 0, 0), (.95, 16, -1, 1.), (2.1, 6, 1, .8)], u), u), top=167 + jolt(u - S0)[3] + knock(u)))
    if n == "finally": im = act(NR.copy(), "R", [(0, 16, 0, 0), (.2, 8, 1, 1.4)], u); im = says(im, "finally", t); return live(near(cloud(im, u - .28), ss(u / .45)))
    if n == "rew1": return rewind(back1(u), t, u, DUR[n], SLIP[n])
    if n == "rew2": return rewind(back2(u), t, u, DUR[n], SLIP[n])
    if n == "thing" and HOLD <= u < MT.WIN: return live(pull(u - HOLD, t))
    if n in ("thing", "coat"): return live(lens(tug(MT.first(u) if n == "thing" else MT.second(u))))        # Tomas's clip: the microphone, then the hand
    if n == "club": return clubf(u, "count")
    if n == "look": return lookup(u)
    if n == "leave": return leave(u)
    if n == "dad":
        im = ROOM.copy()
        for l, d in ((MEN[1], .72), (MEN[0], .95)):                                                      # his men come behind the armchairs, after him
            w = ss((u - d) / .75); im = over(im, cv2.warpAffine(l, np.float32([[1, 0, -1000 * (1 - w)], [0, 1, -12 * abs(math.sin(math.pi * 3 * w))]]), (1512, 2688))) if w > 0 else im
        im = act(over(over(im, CL), CR), "M", [(0, 4, 0, 0), (.42, 8, 1, .7), (1.62, 6, 1, 1.3)], u); im = act(im, "R", [(0, 6, 0, 0), (.9, 15, 1, 1.), (1.62, 4, 1, 1.4)], u); i = enter(u); return live(lens(over(shadow(im, DX + float(DW.G[i]) * DK, 2050, 220), pa("dout", t, u))))
    if n == "ruby":
        im = act(NL.copy(), "M", [(0, 6, 0, 0), (.3, 4, 1, 1.), (.9, 11, -1, .9), (2.3, 12, -1, 1.)], u, "mcall"); im = over(shadow(im, DX, 2050, 220), pa(None, t, u, sip=1.9)); os.chdir(GD); GG.heart(im, u, 2.4, .8, (800, 985), (215, 1010), 12); os.chdir(_c)
        if u >= UP: return live(near2(carry(im, "ruby", u - UP + C0), 1 - ss((u - .30) / .5), 337))
        up = heave(u, .2); return live(near2(carry(im, "ruby", C0, 146 * (1 - up)), 1 - ss((u - .30) / .5), 337))
    if n == "not":                                                                                      # he looks at her, she beams; he has decided
        im = act(NL.copy(), "M", [(0, 12, 0, 0), (.12, 4, -1, .8), (1.5, 6, 1, 1.4)], u); return live(near2(over(shadow(im, DX, 2050, 220), pa("dnot", t, u)), 0, 0))
    if n == "lift":                                                                                     # the men have her armchair: down on it, up, and she sees what is happening
        im = over(shadow(BOTH.copy(), DX, 2050, 220), dl(164, 164, 0.)); i = 7 if u < .2 else min(24, 7 + int((u - .2) * 24)); q = green(SHK.get(i + (i < 8), "clench" if u < .42 else "shout"), 1476 / 1080); return live(near2(lay_down(im, q, -549 + 290, FEET - 1435 + 178 * (1 - heave(u, .2))), 1, 742, 1.6, 12 * spring(u - .36, 6., 11.) * (u > .36)))
def frame(t):
    im = shot(t)
    for k, at, w, s in LINES:
        if at - .04 <= t < at + len(A[k][0]) / A[k][1] + .25 and not any(at < T[n] <= t for n, _ in LEN): im = say(im, w, s)
    return im
# ---- sound
SR = 48000; rng = np.random.default_rng(5)
def steps(name):
    w = []; L, *_ = CL_[name]; a, b = IDX(name, 0), IDX(name, DUR["out"] - S0 if name == "mom" else DUR["ruby"])
    for i in range(a, b + 1):
        m = cv2.imread(L[i]).astype(int); m = (m[..., 1] - np.maximum(m[..., 0], m[..., 2]) < 60)[640:704]; xs = np.nonzero(m.any(0))[0]
        if len(xs) < 40: w.append(0); continue
        g = np.split(xs, np.nonzero(np.diff(xs) > 150)[0] + 1)[-1 if name == "ruby" else 0]; w.append(g[-1] - g[0])
    return [i / 24 / CL_[name][4] for i in range(3, len(w) - 3) if w[i] == max(w[max(0, i - 6):i + 7]) and w[i] > 110 and w[i] > w[i - 1]]
BED = .046
def bed(n):
    """the show's own theme (music-bank/ruby/good-morning-ruby-theme-a, the 120 BPM groove 4.0-12.0 s): it plays while the show is on; from the club it comes out of the television; it stops on each of Father's two orders and rings out, and comes back when an armchair goes up; the tape runs it backwards"""
    m = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", S2 + "music-bank/ruby/good-morning-ruby-theme-a.mp3", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).astype(float); g = m[4 * SR:12 * SR]; g = g / np.sqrt((g ** 2).mean()); o = np.zeros(n + 3 * SR); K = lambda s: sg.sosfilt(sg.butter(2, s, "band", fs=SR, output="sos"), g)
    def play(src, t0, t1, at=0., v=1., tail=.03):
        k = int((t1 - t0 + tail) * SR); i = int(t0 * SR); x = src[(np.arange(k) + int(at * SR)) % len(src)] * v; e = int(tail * SR); x[-e:] *= np.linspace(1, 0, e) ** 2; x[:120] *= np.linspace(0, 1, 120); o[i:i + k] += x
    def ring(t, at):
        """the last chord rings out: the bar's sound, smeared and dying, no gate"""
        x = g[(np.arange(int(.5 * SR)) + int((at - .5) * SR)) % len(g)]; r = np.random.default_rng(3).normal(size=int(1.4 * SR)) * np.exp(-np.arange(int(1.4 * SR)) / SR * 4.2); y = sg.fftconvolve(x, r)[:int(1.5 * SR)]; y = sg.sosfilt(sg.butter(2, 2600, fs=SR, output="sos"), y); i = int(t * SR); y = y / np.abs(y).max() * 1.5; y[-SR // 4:] *= np.linspace(1, 0, SR // 4); o[i:i + len(y)] += y[:len(o) - i]
    a1, a2 = AT["dout"], AT["dnot"]; u1, u2 = T["ruby"] + .2, T["lift"] + .2
    play(g, 0, T["rew1"]); play(g[::-1], T["rew1"], T["thing"], .4, .55); play(g, T["thing"], T["club"]); play(K([450, 3200]) * 1.5, T["club"], T["dad"], T["club"] - T["thing"], .7); play(g, T["dad"], a1, tail=.05); ring(a1, a1 - T["dad"]); play(g, u1, a2 - .42, tail=.05); ring(a2 - .42, a2 - .42 - u1); play(g, u2, T["rew2"]); play(g[::-1], T["rew2"], TOTAL, .3, .55, .01); return o[:n]
def limit(x, top=.74, ahead=.004, back=.09):
    """the peaks are turned down for a moment, not bent: the old tanh over everything made the voices dirty"""
    from scipy.ndimage import maximum_filter1d; k = int(ahead * SR); e = maximum_filter1d(np.abs(x), 2 * k + 1); g = np.minimum(1, top / np.maximum(e, 1e-9)); r = np.exp(-1 / (back * SR)); o = np.empty_like(g); v = 1.
    for i, w in enumerate(g): v = w if w < v else 1 - (1 - v) * r if 1 - (1 - v) * r < w else w; o[i] = v
    return x * np.minimum(g, np.convolve(np.pad(o, (k, k), "edge"), np.ones(2 * k + 1) / (2 * k + 1), "valid"))
def sound(n):
    a = np.zeros(n + 2 * SR); x_ = lambda d: np.arange(int(d * SR)) / SR; bp = lambda x, p, q: sg.sosfilt(sg.butter(2, [p, q], "band", fs=SR, output="sos"), x); nz = lambda t: rng.normal(size=len(t))
    def put(x, t, g): i = int(t * SR); a[i:i + len(x)] += x * g
    def thud(t, g, f=82): q = x_(.22); put(np.sin(2 * np.pi * (f - 90 * q) * q) * np.exp(-q * 24) + bp(nz(q), 200, 900) * np.exp(-q * 40) * .5, t, g)
    creak = lambda t, g, d_=.2, f0=300: put(sg.sawtooth(2 * np.pi * np.cumsum(f0 + 170 * x_(d_) / d_) / SR) * np.sin(np.pi * x_(d_) / d_) ** 2 * (np.sin(2 * np.pi * 36 * x_(d_)) > -.2), t, g); rub = lambda t, g, d_=.13: put(bp(nz(x_(d_)), 900, 4200) * np.sin(np.pi * x_(d_) / d_) ** 2, t, g); ting = lambda t, g: [put(np.sin(2 * np.pi * f_ * x_(.35)) * np.exp(-x_(.35) * e_), t, g * a_) for f_, e_, a_ in ((2630, 16, 1), (4210, 24, .6), (6120, 34, .35))]
    for nm, sh in (("mom", "out"), ("ruby", "ruby")):
        S_ = steps(nm); print(nm, [round(v, 2) for v in S_])
        S_ = [v + UP - C0 for v in S_ if v > C0] if nm == "ruby" else [v + S0 for v in S_]
        for j, s in enumerate(S_): thud(T[sh] + s, .34); thud(T[sh] + s + .035, .24); q = x_(.26); put(sg.sawtooth(2 * np.pi * np.cumsum(420 + 120 * (j % 2) + 160 * q / .26) / SR) * np.sin(np.pi * q / .26) ** 2 * (np.sin(2 * np.pi * 38 * q) > -.2), T[sh] + s + .08, .018)
    sigh = lambda t: put(bp(nz(x_(.5)), 700, 2300) * np.sin(np.pi * x_(.5) / .5) ** 1.5, t, .10); sigh(T["finally"] + .12)
    pop = lambda t, g=.22: put(np.sin(2 * np.pi * (380 * x_(.1) + 1100 * x_(.1) ** 2)) * np.exp(-x_(.1) * 40), t, g);
    for f_ in FALL: q = x_(.09); put(bp(nz(q), 1500, 6000) * np.sin(np.pi * q / .09), T["club"] + max(0, f_ - .2), .11); thud(T["club"] + f_, .10, 210)                       # notes
    rub(T["look"] + .56, .16); thud(T["look"] + .74, .16, 170); creak(T["leave"] + .02, .05, .2, 230); thud(T["leave"] + .28, .26, 95); [thud(T["leave"] + .42 + .2 * k, .20 - .02 * k, 74) for k in range(5)]; q = x_(DUR["club"] + DUR["look"] + DUR["leave"]); put(np.sin(2 * np.pi * 60 * q) * .5 + bp(nz(q), 90, 300) * .3, T["club"], .018)
    q = x_(.3); [put(bp(nz(q), 300, 2200) * np.sin(np.pi * q / .3) ** 2, v, .16) for v in (T["ruby"] + .12, T["lift"] + .12)]
    for i, (k, w_) in enumerate(KN): thud(k, .042 * w_, 92); creak(k + .02, .0065 * w_, .15, 260 + 40 * (i % 2)); rub(k - .02, .014 * w_, .1)               # the armchair lands in their hands, its wood answers
    k = S0 + .84 + .27; creak(k - .25, .05, .2, 280); thud(k, .34, 92); rub(k - .02, .12)
    t_ = T["thing"]; rub(t_ + .28, .20); thud(t_ + .34, .18, 150); rub(t_ + 1.30, .24, .34); creak(t_ + .38, .02, .28, 330); creak(t_ + 1.30, .034, .5, 260); rub(t_ + 1.87, .22, .1); q = x_(.16); put(np.sin(2 * np.pi * (240 * q + 1500 * q * q)) * np.exp(-q * 20), t_ + 1.89, .15); rub(t_ + 2.09, .30, .12); thud(t_ + 2.29, .30, 100); creak(t_ + 2.29, .03, .2, 260)          # she grabs it, one long pull, it flies back to Ruby, Mom drops back
    rub(T["coat"] + .2, .14, .2); thud(T["coat"] + .42, .18, 170)
    creak(T["ruby"] + .16, .05, .24, 250); rub(T["ruby"] + .18, .22, .2); thud(T["ruby"] + .36, .20, 130); ting(T["not"] + .42, .05); thud(T["lift"] + .02, .40, 100); creak(T["lift"] + .16, .06, .24, 250); thud(T["lift"] + .36, .30, 92); rub(T["lift"] + .18, .22, .2)
    for i in range(I0, DW.N):
        if DW.WAY[i] in (28, 46, 61): thud(T["dad"] + (i - I0) / RATE, .42, 74)                             # his shoes, each when it lands
    for k in range(5): thud(T["dad"] + .9 + .17 * k, .13)                                                  # his men behind him
    for w_, g_ in ((T["dad"] + .25, .05), (T["ruby"] + 2.45, .085)): q = x_(.34); put(bp(nz(q), 1500, 5200) * (.35 + .65 * (np.sin(2 * np.pi * 27 * q) > 0)) * np.sin(np.pi * q / .34) * (q / .34), w_, g_)        # a sip
    q = x_(.13); put(np.sin(2 * np.pi * (700 * q + 3200 * q * q)) * np.exp(-q * 24), T["ruby"] + 2.32, .16); q = x_(.8); put(np.sin(2 * np.pi * (700 * q + 48 * np.sin(np.pi * q / .8))) * np.sin(np.pi * q / .8) ** 2, T["ruby"] + 2.4, .035)
    m_ = np.zeros(len(a))                                                                                  # knocks and creaks step back while somebody speaks
    for k, at, *_ in LINES: m_[int((at - .03) * SR):int((at + len(A[k][0]) / A[k][1]) * SR)] = 1
    a *= 1 - .5 * np.convolve(m_, np.ones(SR // 12) / (SR // 12), "same")
    for k, at, *_ in LINES: x, sr = A[k]; g = np.gcd(SR, sr); x = sg.resample_poly(x, SR // g, sr // g); e = np.abs(x) > .02 * np.abs(x).max(); put(x / np.sqrt((x[e] ** 2).mean()), at, dict(down=.13, stay=.13, dnot=.16).get(k, .135))
    for nm, p_, q_ in (("rew1", 0., T["rew1"]), ("rew2", T["dad"], T["rew2"])):                               # the tape's own sound: what we heard, backwards and fast, under a whine; a key goes down, a key comes up
        d = DUR[nm] - .06; x = a[int(p_ * SR):int(q_ * SR)][::-1].copy(); x = np.interp(np.linspace(0, len(x) - 1, int(d * SR)), np.arange(len(x)), sg.sosfilt(sg.butter(4, 5200, fs=SR, output="sos"), x)); x = bp(x, 350, 6500); x /= np.sqrt((x ** 2).mean()) + 1e-9; q = x_(d)[:len(x)]; en = np.minimum(1, np.minimum(q / .03, (q[-1] - q) / .03))
        put(x[:len(q)] * en, T[nm] + .02, .085); f = 900 + 1500 * np.minimum(1, q / .35) - 900 * np.clip((q - d + .16) / .16, 0, 1); put(sg.sawtooth(2 * np.pi * np.cumsum(f) / SR) * (.6 + .4 * np.sin(2 * np.pi * 23 * q)) * en, T[nm] + .02, .022)
        for w_ in (T[nm], T[nm] + DUR[nm] - .05): thud(w_, .34, 190); q = x_(.03); put(bp(nz(q), 1500, 7000) * np.exp(-q * 160), w_, .30)
    v_ = np.zeros(n)
    for k, at, *_ in LINES: v_[int((at - .06) * SR):int((at + len(A[k][0]) / A[k][1]) * SR)] = 1
    v_ = np.convolve(v_, np.ones(SR // 8) / (SR // 8), "same"); a[:n] += bed(n) * BED * (1 - .42 * v_)               # about 12 dB under the voices, a little louder between them
    a += bp(rng.normal(size=len(a)), 120, 900) * .006; o = limit(a[:n] * 2.8); k = int(.012 * SR); o[-k:] *= np.linspace(1, 0, k); o[:96] *= np.linspace(0, 1, 96); return o                            # no click where the end meets the start
if __name__ == "__main__":
    print("total", TOTAL, T)
    if REST_[:1] == ["stills"]:
        for v in REST_[1:]: cv2.imwrite(W_ + "s_%s.png" % v, frame(float(v)))
        sys.exit()
    n = round(TOTAL * FPS); sf.write(W_ + "a.wav", sound(int(n / FPS * SR)), SR)
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1080x1920", "-r", str(FPS), "-i", "-", "-i", W_ + "a.wav", "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv", "-c:v", "libx264", "-crf", "17", "-preset", "fast", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", O], stdin=subprocess.PIPE)
    for i in range(n): p.stdin.write(np.ascontiguousarray(frame(i / FPS)).tobytes())
    p.stdin.close(); assert p.wait() == 0; print(O)
