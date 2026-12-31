"""E04 *The First Contract*, draft film v1 (25 Dec): 28.0 s, 14 bars at 120 BPM, 840 frames at 30 fps, drawings on twos restarting
at each cut. Every picture is built from the approved takes and stills; nothing new is painted.
  python3 e04_film_v1.py <frames dir> [shot ...]      -> <dir>/<shot>_<drawing>.png  (1080x1920)
  python3 e04_film_v1.py <frames dir> list            -> <dir>/list.txt (ffmpeg concat, 840 frames)"""
import math, os, sys, json, functools
import cairo, cv2, numpy as np, soundfile as sf
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
os.environ.setdefault("KOKORO_DIR", "/home/claude/models/kokoro")
import e04_new_shots_v2 as N, e04_new_shots_v3 as V, e04_benny_hands_v1 as BH, e04_want_found_v1 as WF, e04_sales_bubble_v1 as SBK, e04_strip_exit_v1 as SX, e04_door_strip_v1 as DR
import e04_office_tv_v1 as OT, e04_client_mcu_v1 as CM, e04_pov_benny_final_v1 as PB, e04_pov_screens_v1 as PS, e04_sign_insert_v1 as SI
from e04_frames_v1 import surf, over
import speech, speech_gate
from kit import Ctx
F, W, H = N.F, 1080, 1920; S2 = N.S2; rd = N.rd; INK = N.INK
CUTS = [("1.1", 0), ("1.2", .5), ("1.3", 1.5), ("2.1", 3), ("4.1", 4.5), ("4.2", 7.5), ("4.3", 8.5), ("4.4", 10.5), ("5.1", 11.5), ("5.1s", 12.5), ("5.2", 13.5), ("5.3", 14.5), ("5.4", 15),
        ("6.1", 17), ("6.2", 18), ("7.1", 19.5), ("7.2", 21), ("7.3", 22), ("8.2", 23), ("10.1", 24), ("10.2", 26), ("end", 28)]
AT = dict(CUTS); LEN = {a: CUTS[i + 1][1] - t for i, (a, t) in enumerate(CUTS[:-1])}; ND = {n: math.ceil(l * 15) for n, l in LEN.items()}
VO = os.path.join(HERE, "voices"); SAY = {"don": ("2.1", .12), "passer": ("5.4", .36)}          # line -> shot, seconds into it
GATE = []
rng = np.random.default_rng(4)
ss = lambda x: (lambda u: u * u * (3 - 2 * u))(np.clip(x, 0, 1))
lerp = lambda a, b, u: a + (b - a) * u
def eio(u): return float(ss(u))
def spring(u, z=.45, w=16.): return 0. if u <= 0 else 1 - math.exp(-z * w * u) * (math.cos(w * math.sqrt(1 - z * z) * u) + z / math.sqrt(1 - z * z) * math.sin(w * math.sqrt(1 - z * z) * u))
def keys(t, *k):
    """piecewise eased values: (time, value) ..."""
    if t <= k[0][0]: return k[0][1]
    for (a, x), (b, y) in zip(k, k[1:]):
        if t <= b: return lerp(x, y, eio((t - a) / max(b - a, 1e-6)))
    return k[-1][1]
def once(fn): return functools.lru_cache(maxsize=None)(fn)


# ---------------------------------------------------------------- layers
YY, XX = np.mgrid[0:H, 0:W].astype(np.float32)
def pm(z): z = z.astype(np.float32); z[..., :3] *= z[..., 3:] / 255; return z
def layer(img, mask): return pm(np.dstack([img, (np.clip(mask, 0, 1) * 255)]))
def comp(base, L, M=None, k=1.0):
    """premultiplied layer over base, through an affine M (full frame)"""
    if M is not None: L = cv2.warpAffine(L, np.float32(M), (W, H), flags=cv2.INTER_LINEAR)
    b = base.astype(np.float32); return (L[..., :3] * k + b * (1 - L[..., 3:] / 255 * k)).clip(0, 255).astype(np.uint8)
def rot(px, py, deg, s=1., dx=0, dy=0, sx=None, sy=None):
    a = math.radians(deg); c, q = math.cos(a), math.sin(a); X, Y = (sx or s), (sy or s); L = np.float32([[c * X, -q * Y], [q * X, c * Y]]); t = np.float32([px + dx, py + dy]) - L @ np.float32([px, py]); return np.hstack([L, t[:, None]])
def bend(L, w, px, py, deg, dx=0., dy=0.):
    """a layer moved by weight map w (0..1): turned about (px, py) and shifted; inverse map, small angles"""
    a = math.radians(-deg); h, q = L.shape[:2]; yy, xx = (YY, XX) if (h, q) == (H, W) else np.mgrid[0:h, 0:q].astype(np.float32); w = w.astype(np.float32); X = xx - px - dx; Y = yy - py - dy
    mx = xx + w * (px + X * math.cos(a) - Y * math.sin(a) - xx); my = yy + w * (py + X * math.sin(a) + Y * math.cos(a) - yy); return cv2.remap(L, mx.astype(np.float32), my.astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT if L.shape[2] == 4 else cv2.BORDER_REPLICATE)
def poly(p, soft=0, shape=(H, W)):
    m = np.zeros(shape, np.uint8); cv2.fillPoly(m, [np.int32(p)], 255, cv2.LINE_AA); m = m.astype(np.float32) / 255; return cv2.GaussianBlur(m, (0, 0), soft) if soft else m
def big(m):
    n, l, st, _ = cv2.connectedComponentsWithStats(m.astype(np.uint8)); return (l == 1 + st[1:, 4].argmax()).astype(np.uint8)
def solid(m):
    cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); return cv2.drawContours(np.zeros_like(m), cs, -1, 1, -1)
def diffmask(a, b, thr, zone, op=5, cl=0, erode=0):
    d = np.abs(cv2.GaussianBlur(a, (5, 5), 0).astype(int) - cv2.GaussianBlur(b, (5, 5), 0)).max(2) > thr; m = (d & (zone > .5)).astype(np.uint8)
    if cl: m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((cl, cl), np.uint8))
    m = solid(big(cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((op, op), np.uint8)))); m = cv2.erode(m, np.ones((erode, erode), np.uint8)) if erode else m; return cv2.GaussianBlur(m.astype(np.float32), (5, 5), 0)
def under(plate, other, mask):
    """the plate with what mask covers replaced by `other`, its colours matched to the plate's round the hole"""
    m = cv2.dilate((mask > .02).astype(np.uint8), np.ones((9, 9), np.uint8)).astype(np.float32); o = (1 - m)[..., None]; d = (plate.astype(np.float32) - other) * o; d[np.abs(d).max(2) > 40] = 0
    s = (W // 4, H // 4); k = cv2.GaussianBlur(cv2.resize(o[..., 0], s), (0, 0), 22); d = cv2.GaussianBlur(cv2.resize(d, s, interpolation=cv2.INTER_AREA), (0, 0), 22) / np.maximum(k, 1e-3)[..., None]; d = cv2.resize(d, (W, H)); ms = cv2.GaussianBlur(m, (7, 7), 0)[..., None]
    return (plate * (1 - ms) + (other + d).clip(0, 255) * ms).astype(np.uint8)
def cam(im, z=1., cx=540, cy=900, dx=0, dy=0, r=0.):
    return im if z == 1 and not dx and not dy and not r else cv2.warpAffine(im, rot(cx, cy, r, z, dx, dy), (W, H), flags=cv2.INTER_CUBIC if z > 1.001 else cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)


# ---------------------------------------------------------------- voices drive the talk
@once
def env(name):
    """loudness of a line on the 15 fps drawing grid, 0..1"""
    p = os.path.join(VO, name + ".wav")
    if not os.path.exists(p): return np.zeros(1)
    a, r = sf.read(p); h = r // 15; e = np.array([np.sqrt(np.mean(a[i:i + h] ** 2)) for i in range(0, len(a), h)]); return e / e.max()
def loud(name, u): s = SAY[name][1]; e = env(name); i = int(round((u - s) * 15)); return float(e[i]) if 0 <= i < len(e) else 0.
def talk_len(name): return len(env(name)) / 15
@once
def codes(name, text):
    sys.path.insert(0, os.path.join(HERE, "..", "running-gags")); import gemini_talk as GT; a, r = sf.read(os.path.join(VO, name + ".wav"))
    if r != GT.SR: n = int(len(a) * GT.SR / r); a = np.interp(np.arange(n) / GT.SR, np.arange(len(a)) / r, a)
    return GT.viseme_codes(a, text, SAY[name][1], int(LEN[SAY[name][0]] * 30))


# ---------------------------------------------------------------- Don's one hair: his front cut-outs and the TV have it, so he has it from every side (Tomas 30 Dec)
def curl(L, x, y, k=1., flip=False):
    """(x, y): where the hair grows out of the scalp; k 1 = a head 230 px wide; L a frame or a premultiplied layer"""
    s, c = surf(); c.translate(x, y); c.scale(-k if flip else k, k); c.move_to(7, 13); c.curve_to(-9, -8, -15, -40, 1, -58); c.curve_to(14, -72, 41, -66, 38, -46); c.curve_to(36, -31, 17, -33, 20, -46); c.set_source_rgb(.12, .07, .09); c.set_line_width(5.6); c.set_line_cap(1); c.stroke(); s.flush(); m = (np.ndarray((H, W, 4), np.uint8, s.get_data())[..., 3:] / 255.).astype(np.float32)
    o = L.astype(np.float32).copy(); o[..., :3] = o[..., :3] * (1 - m) + np.float32([24, 18, 30]) * m
    if L.shape[2] == 4: o[..., 3:] = np.maximum(o[..., 3:], m * 255); return o
    return o.clip(0, 255).astype(np.uint8)


# ---------------------------------------------------------------- the kiosk
BANNER = (570, 1040, 850, 1140)
@once
def kiosk(which):
    """clean kiosk (no Benny), Don behind it as a layer, for the plates 39 (phone down) and 40 (the pen)"""
    p = rd("ic/39_take2.jpg" if which == 39 else "ic/40_take2.jpg"); q = N.benny_waves(rd("ic/43_take2.jpg"), empty=True); K = N.benny_waves(p, box=BH.BOX, empty=True)
    z = np.ones((H, W), np.float32); z[:1000] = 0; z[:, 545 if which == 39 else 720:] = 0
    if which == 40: z[:1092, 430:] = 0
    m = diffmask(p, rd("ic/43_take2.jpg"), 42, z); e = np.zeros((H, W), np.uint8); cv2.ellipse(e, (268, 1150), (116, 130), 0, 0, 360, 255, -1, cv2.LINE_AA); m = np.maximum(m, e.astype(np.float32) / 255); m = np.maximum(m, poly([(140, 1160), (396, 1175), (394, 1215), (145, 1200)])); e[:] = 0; cv2.ellipse(e, (142, 1164), (19, 42), 6, 0, 360, 255, -1, cv2.LINE_AA); m = np.maximum(m, e.astype(np.float32) / 255)
    if which in (39, 40):                                                                    # his microphone and the breaks of his outline, off the plate and on him (31 Dec: the mic stayed in the air when his head moved)
        Q = lambda r: poly([(x / 1.8 + 90, y / 1.8 + 970) for x, y in r], 1); e[:] = 0; cv2.circle(e, (153, 1019), 17, 255, -1, cv2.LINE_AA); cv2.polylines(e, [np.int32([(134, 1126), (134.5, 1108), (136, 1088), (141, 1062), (150, 1034)])], False, 255, 19, cv2.LINE_AA); m = np.maximum(m, e.astype(np.float32) / 255)
        for r in ([(500, 200), (524, 208), (534, 242), (512, 242)], [(98, 212), (126, 212), (116, 280), (94, 270)], [(166, 496), (190, 503), (207, 527), (183, 522)], [(553, 343), (565, 352), (568, 388), (553, 388)]): m = np.maximum(m, Q(r))
    if which == 40: m = np.maximum(m, diffmask(p, rd("ic/43_take2.jpg"), 24, poly([(440, 1330), (440, 1170), (500, 1120), (585, 1106), (640, 1105), (640, 1190), (600, 1270), (500, 1330)]), 3, 9))
    u = under(K, q, m); return u, curl(layer(p, m), 288, 1016), m
@once
def benny43():
    """the approved Benny of 5.2-5.3 (hands on the counter, watching left), as a layer; and the kiosk of plate 43 without him"""
    p = rd("ic/43_take2.jpg"); e = N.benny_waves(p, box=(500, 660, 850, 1146), empty=True); z = poly([(510, 670), (840, 670), (840, 1040), (826, 1044), (800, 1090), (792, 1140), (510, 1140)]); m = diffmask(p, e, 16, z, 5, 9); return e, layer(p, m), m
def sad(base, rotd=0., dx=0., dy=0., drop=0.):
    """watching left; head turned about the neck, the shoulders dropped"""
    L = benny43()[1]; L = bend(L, ss((965 - YY) / 40), 672, 960, rotd, dx, dy); L = bend(L, ss((1085 - YY) / 160), 672, 1100, 0, 0, drop) if drop else L; return comp(base, L)
@once
def pose(name, mirror=False):
    P = dict(BH.POSES, small=("bodies/benny_E_moods.jpg", 1, 3), shrug=("bodies/benny_E_moods.jpg", 1, 2), laugh=("bodies/benny_E_moods.jpg", 3, 0), wipe=("bodies/benny_F_bagels.jpg", 3, 3, 4, 4, True), chest=("bodies/benny_D_basic.jpg", 2, 0), bagelup=("bodies/benny_F_bagels.jpg", 0, 1), clasp=("bodies/benny_D_basic.jpg", 0, 1))
    a = P[name]; return BH.cut(*a, mirror=mirror)
def nod(z, deg=0., dx=0., dy=0.):
    """a library pose with only its head moved, about the neck (sprite pixels)"""
    if not (deg or dx or dy): return z
    x, t, w = BH.hat(z); n = t + 1.62 * w; h, q = z.shape[:2]; yy = np.mgrid[0:h, 0:q][0].astype(np.float32); L = bend(pm(z), ss((n - yy) / (.22 * w)), x, n, deg, dx, dy); a = np.maximum(L[..., 3:], 1e-3) / 255; return np.dstack([(L[..., :3] / a).clip(0, 255), L[..., 3]]).astype(np.uint8)
def benny(base, name, cx=655, top=700, capw=None, deg=0., dx=0., dy=0., hands=None):
    hands = 1165 if hands is None and name in ("lean", "flat", "wipe") else hands; return BH.put(base, nod(pose(name), deg, dx, dy), cx, top, capw or BH.CAP, hands_to=hands)
@once
def waver():
    """body 9, waving with his screen-left hand (1.3, 10.1 of the board), the apron print off; whole, unclipped, as a frame layer"""
    e = np.zeros((H, W, 3), np.uint8); keep = F.paste; box = {}
    F.paste = lambda b, i, a, cx, top, s, clip_below=None: box.update(i=i, a=a, cx=cx, top=top, s=s)
    try: N.benny_waves(rd("ic/39_take2.jpg"))
    finally: F.paste = keep
    i, a, s = box["i"], box["a"].astype(np.float32), box["s"]; a[int((1097 - 735) / s):] = 0; L = pm(np.dstack([i.astype(np.float32), a])); return cv2.warpAffine(L, np.float32([[s, 0, box["cx"] - i.shape[1] * s / 2], [0, s, 735]]), (W, H), flags=cv2.INTER_AREA)
def wave(base, deg, dy=0., head=0.):
    """the forearm swings about the elbow"""
    L = waver(); ex, ey = 512, 978; w = ss(((ey - YY) * .9 + (ex - XX) * .35) / 70 + .1) * ss((552 - XX) / 26) * (YY < 1010); L = bend(L, w, ex, ey, deg); L = bend(L, ss((958 - YY) / 40) * ss((XX - 560) / 20), 668, 955, head) if head else L; return comp(base, L, [[1, 0, 0], [0, 1, dy]]) if not dy else comp(base, shiftclip(L, dy))
def shiftclip(L, dy): L = cv2.warpAffine(L, np.float32([[1, 0, 0], [0, 1, dy]]), (W, H)); L[1097:] = 0; return L
def don_back(base, which=39, deg=0., dx=0., dy=0., lean=0., sway=0.):
    """Don from behind: head about the collar, shoulders lean (px at his head) with the feet out of frame"""
    L = kiosk(which)[1]; w = ss((1285 - YY) / 45); L = bend(L, w, 245, 1275, deg, dx, dy)
    if lean or sway: L = cv2.remap(L, (XX - lean * ss((1900 - YY) / 800)).astype(np.float32), (YY - sway * ss((1900 - YY) / 500)).astype(np.float32), cv2.INTER_LINEAR)
    return comp(base, L)


# ---------------------------------------------------------------- walks: the planted foot never slides
WALK = {"zoe": dict(prog=(0, 46, 103, 219), step=219, heel=118, body=566), "man": dict(prog=(0, 33, 82, 179), step=179, heel=103, body=466), "woman": dict(prog=(0, 36, 85, 174), step=174, heel=95, body=462)}
@once
def cells(who, cup=False):
    """four walk drawings facing left, premultiplied, each on its own cell grid, feet line at the bottom row"""
    out = []
    if who in ("zoe", "mustard"):
        for i in range(1, 5):
            z = cv2.imread(os.path.join(S2, "characters/npc_walkers", "waitress" if who == "zoe" else "mustard_man", ("cup_walk_L_%02d.png" if cup else "walk_L_%02d.png") % i), -1); z[..., 3] = cv2.erode(z[..., 3], np.ones((3, 3), np.uint8)); out.append((pm(z), 1.0))
    else:
        sheet, row = CROWD[who]
        for k in range(4):
            q, x0, y1 = crowd_cell(sheet, row, k); q = q.copy(); q[..., 3] = cv2.GaussianBlur(cv2.erode(q[..., 3], cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7))), (3, 3), 0); h = 520 * 3; c = np.zeros((h, 295 * 3, 4), np.float32); p = pm(q); yb = h - (int(FEET[who] * 3) - y1); a = max(0, yb - p.shape[0]); c[a:yb, x0:x0 + p.shape[1]] = p[p.shape[0] - (yb - a):][:, :c.shape[1] - x0]; out.append((c, 3.0))
    return out
CROWD = dict(man=(1, 0), woman=(3, 0), green=(2, 1), red=(2, 2), gym=(3, 1), suit=(4, 0), hipster=(4, 1), biker=(4, 2))      # sheet, row; the pink girl and the mother with a baby have holes in the cut
FEET = dict(man=501, woman=501, green=500, red=500, gym=500, suit=500, hipster=500, biker=500)
WALK["mustard"] = dict(WALK["zoe"], heel=122)
for _w, _h, _b in (("green", 104, 460), ("red", 114, 480), ("gym", 102, 461), ("suit", 103, 470), ("hipster", 104, 468), ("biker", 117, 474)): WALK[_w] = dict(prog=(0, 33, 82, 179), step=179, heel=_h, body=_b)
def crowd_cell(sheet, row, k):
    """V.crowd (soles whole) with its place in the cell: x0, y1 at 3x"""
    q = V.crowd(sheet, row, k); g = (np.abs(q[..., :3].astype(int) - (205, 216, 224)).max(2) < 13).astype(np.uint8); g = cv2.morphologyEx(g, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)); n, l, st, _ = cv2.connectedComponentsWithStats(g); g = np.isin(l, [i for i in range(1, n) if st[i, 4] > 260]).astype(np.uint8); q[..., 3] = np.minimum(q[..., 3], 255 - cv2.GaussianBlur(cv2.dilate(g, np.ones((3, 3), np.uint8)) * 255, (3, 3), 0))
    sys.path.insert(0, os.path.join(S2, "characters/npc_walkers")); import build_crowd as B
    im = cv2.imread(os.path.join(S2, "characters/npc_walkers/src/crowd", "crowd_sheet_%d.jpg" % sheet)); x, y, w, h = B.cells(im)[row][k]; c = cv2.resize(im[y:y + h, x:x + w], None, fx=3, fy=3, interpolation=cv2.INTER_CUBIC); m = (q[..., 3] > 250).astype(np.uint8); v = cv2.matchTemplate(c, q[..., :3], cv2.TM_SQDIFF, mask=cv2.merge([m] * 3)); _, _, at, _ = cv2.minMaxLoc(v); return q, at[0], at[1] + q.shape[0]
def walk(base, who, xb, x_first, hgt, feet, cup=False, flip=False, front=None, head=0., mouth=None, still=None):
    """xb: how far the body has gone (px, on screen) since a heel strike at x_first; the pose and the lean follow, the stance foot stays"""
    w = WALK[who]; C = cells(who, cup); s0 = C[0][1]; s = hgt / w["body"]; st = w["step"] * s; n = math.floor(xb / st); u = xb / s - n * w["step"]; pr = w["prog"]
    k = max(i for i in range(4) if u >= (0 if i == 0 else (pr[i - 1] + pr[i]) / 2)) if still is None else still; res = u - pr[k]; L = C[k][0]; h, q = L.shape[:2]
    ox = x_first - n * st - pr[k] * s; lean = -max(-46, min(46, res * s))                   # the sheet's drawing leans over its own planted foot
    if head or mouth: L = head_of(who, L, k, head, mouth)
    kx = s / s0; M = np.float32([[kx, -lean / hgt * kx, ox - w["heel"] * s + lean / hgt * h * kx], [0, kx, feet - h * kx]])
    if flip: M = np.float32([[-1, 0, 2 * x_first], [0, 1, 0]]) @ np.vstack([M, [0, 0, 1]])
    x = ox + (q / s0 / 2 - w["heel"]) * s; x = 2 * x_first - x if flip else x; P = cv2.warpAffine(L, M, (W, H), flags=cv2.INTER_AREA)
    sh = np.zeros((H, W), np.uint8); cv2.ellipse(sh, (int(x), feet - 6), (int(q / s0 * s * .42), int(hgt * .03)), 0, 0, 360, 255, -1); sh = cv2.GaussianBlur(sh, (0, 0), 11).astype(np.float32) / 255 * .35
    if front is not None: P = P * (1 - front[..., None]); sh = sh * (1 - front)
    return comp((base * (1 - sh[..., None])).astype(np.uint8), P)


NECK = dict(man=(128, 168), woman=(125, 160)); MOUTH = dict(man=((135, 145), (119, 167), (135, 145), (128, 135)))      # cell pixels, per drawing
def head_of(who, L, k, deg, code):
    """the head nods about the neck; a talking mouth (the series' shapes) over the drawn one"""
    dy = {0: 0, 1: 22, 2: 0, 3: -9}[k]; h, q = L.shape[:2]; L = L.copy()
    top = h - 520 * 3
    if code is not None:
        import iwry_mouths as IM; s, c = cairo.ImageSurface(cairo.FORMAT_ARGB32, q, h), None; c = cairo.Context(s); mx, my = MOUTH[who][k]; c.translate(mx * 3, my * 3 + (520 - FEET[who]) * 3); c.rotate(-.10); c.scale(1.6, 1.6)
        px_ = L[int((my - 12) * 3 + (520 - FEET[who]) * 3), int((mx + 12) * 3)]; IM.mouth(Ctx(c, 0), 0, 0, code, tuple(float(v) / 255 for v in px_[2::-1]), erase=(14, 7)); s.flush(); a = np.ndarray((h, q, 4), np.uint8, s.get_data()).astype(np.float32); L = a + L * (1 - a[..., 3:] / 255)
    if deg:
        nx, ny = NECK[who]; yy = np.mgrid[0:h, 0:q][0].astype(np.float32); y0 = (ny + dy + 520 - FEET[who]) * 3; L = bend(L, ss((y0 - yy) / 30) * ss(np.mgrid[0:h, 0:q][1].astype(np.float32) / 3 - 72), nx * 3, y0, deg)
    return L
SKIN_MAN = (.89, .64, .49)


# ---------------------------------------------------------------- bubbles: held still, the tail follows, the gate on every drawing
def bubble(base, tag, fn, faces, above=None, aim=None, avoid=()):
    s, c = surf(); c.scale(2, 2); speech.series_look(); box, tip = fn(Ctx(c, 0)); out = over(base, s)
    if box is None: return out
    s5 = cairo.ImageSurface(cairo.FORMAT_ARGB32, 540, 960); arr = np.ndarray((960, 540, 4), np.uint8, s5.get_data()); arr[:] = cv2.cvtColor(cv2.resize(out, (540, 960), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2BGRA); s5.mark_dirty()
    GATE.append((tag, [round(v) for v in box], speech_gate.check(s5, box, tip, faces, above=above, aim=aim, avoid=list(avoid)))); return out


# ---------------------------------------------------------------- 1.1, 1.2, 10.2: the POV pair, as approved; only the hand, the shutter and the result move
@once
def pov(n):
    im = rd("pov/pov_1_1_camera.png" if n == 1 else "pov/pov_1_2_result.png"); z = poly([(520, 900), (655, 900), (668, 1050), (664, 1085), (668, 1150), (690, 1200), (690, 1216), (600, 1216), (575, 1140), (560, 1060), (520, 1010)]); hole = cv2.dilate((z > .5).astype(np.uint8), np.ones((5, 5), np.uint8))
    bg = im.copy()
    for y in range(880, 1235):
        x = np.nonzero(hole[y])[0]
        if len(x): a, b = x[0] - 4, min(x[-1] + 4, 663 if y > 1060 else 700); bg[y, a:x[-1] + 1] = np.linspace(im[y, a - 6:a].mean(0), im[y, a - 6:a].mean(0) + (0, 1, 1), x[-1] + 1 - a)
    bg = np.where(hole[..., None] > 0, cv2.GaussianBlur(bg, (0, 0), 3), bg); m = diffmask(im, bg, 14, z, 3, 7); return im, bg, layer(im, m), m
def pov_wave(n, deg):
    im, bg, L, m = pov(n)
    if not deg: return im.copy()
    hole = cv2.dilate((m > .02).astype(np.uint8), np.ones((5, 5), np.uint8)); hole[:, 667:] = 0; hole[1180:, 655:] = 0; b = np.where(hole[..., None] > 0, bg, im); w = ss(((1190 - YY) * .95 + (660 - XX) * .3) / 90); return comp(b, bend(L, w, 655, 1185, deg))
C10 = PS.CORNERS * (W / 1449.)
def screen(base, fn, corners=C10):
    """draw on a phone's screen in its own units (100 wide)"""
    tl, tr, bl = corners; w, h = float(np.hypot(*(tr - tl))), float(np.hypot(*(bl - tl))); s, c = surf(); c.transform(cairo.Matrix((tr[0] - tl[0]) / w, (tr[1] - tl[1]) / w, (bl[0] - tl[0]) / h, (bl[1] - tl[1]) / h, tl[0], tl[1])); c.scale(w / 100, w / 100); fn(c); return over(base, s)
def result(base, k, y0, y1, ref):
    """k: drawings since the search began: dots, then the 0 lands with a pop; from the settle on, the approved pixels"""
    if k >= 7: return base
    def dots(c):
        c.rectangle(6, y0, 88, y1 - y0); c.set_source_rgb(*F.U.BG if hasattr(F.U, "BG") else (1, 1, 1)); c.fill()
        for i in range(3): c.arc(32 + 18 * i, (y0 + y1) / 2 - (7 if k % 3 == i else 0), 5.2, 0, 7); c.set_source_rgb(.62, .65, .70); c.fill()
    tl, tr, bl = C10; e = lambda x, y: tl + (tr - tl) * x / 100 + (bl - tl) / np.hypot(*(bl - tl)) * np.hypot(*(tr - tl)) * y / 100
    q = np.float32([e(6, y0), e(94, y0), e(94, y1), e(6, y1)]); m = poly(q); bg = base.copy(); c0 = np.median(base[(poly([e(8, y1 + 1), e(92, y1 + 1), e(92, y1 + 6), e(8, y1 + 6)]) > .5)], 0) if ref is None else ref; bg = (bg * (1 - m[..., None]) + c0 * m[..., None]).astype(np.uint8)
    if k < 3:
        def d(c):
            for i in range(3): c.arc(32 + 18 * i, (y0 + y1) / 2 - (8 if k == i else 0), 5.2, 0, 7); c.set_source_rgb(.60, .63, .69); c.fill()
        return screen(bg, d)
    z = {3: 1.34, 4: .93, 5: 1.05, 6: 1.0}[k]; L = layer(base, cv2.erode(m, np.ones((3, 3)))); c1 = e(50, (y0 + y1) / 2); d = np.abs(base.astype(int) - c0).max(2); L = layer(base, m * ss((d - 6) / 30.)); return comp(bg, L, rot(c1[0], c1[1], 0, z))
def d1_1(u, d):
    im = pov_wave(1, 0 if d < 3 else (-7, -11, -5, 0, 0)[d - 3])
    if d in (6, 7): im = screen(im, lambda c: (c.rectangle(0, 0, 100, 240 * .95), c.set_source_rgba(1, 1, 1, .92 if d == 6 else .55), c.fill())) if False else flash(im, .95 if d == 6 else .6)
    return im
def flash(im, k):
    tl, tr, bl = C10; m = poly([tl, tr, tr + bl - tl, bl])[..., None] * k; s = im.astype(np.float32); return (s * (1 - m) + 255 * m).astype(np.uint8)
def d1_2(u, d): return result(pov_wave(2, 17 * math.sin(2 * math.pi * 2.0 * u) * (1 if u < .95 else 0)), d, 103, 174, None)
@once
def hall102(): b = PB.plate(); return b, PB.foreground(b)
def d10_2(u, d):
    """Zoe crosses left to right (walk cells mirrored), behind his hand; his phone answers"""
    b, fg = hall102(); h = 335; x = 490 * u + 30; im = walk(b.copy(), "zoe", x, 55, h, 1181, cup=True, flip=True); im[fg > 0] = b[fg > 0]; im = PB.phone(im); im = result(im, d - 2 if d >= 2 else 0, 92, 165, None); return cam(im, 1 + .05 * (1 - d / 29.), 355, 1160)          # a slow drift that ends on the approved framing, the phone where frame 0 has it


# ---------------------------------------------------------------- 1.3 - 4.4
def d1_3(u, d):
    K, _, dm = kiosk(39); im = K.copy(); xb = 545 * u + 20
    if u < .92: im = wave(im, 13 * math.sin(2 * math.pi * 2.1 * u + .4) * (1 if u < .75 else .5), head=keys(u, (0, 2), (.9, -5)))
    elif u < 1.12: im = benny(im, "small", cx=664, top=737, capw=144, deg=-4, dy=6)
    else: im = sad(im, rotd=keys(u, (1.12, 2), (1.35, -2)), drop=keys(u, (1.12, -6), (1.34, 6)))
    k = np.clip((XX - 300) / 1, 0, 1); im = walk(im, "zoe", xb, 1010, 660, 1632)
    return don_back(im, 39, deg=keys(u, (0, 5), (.75, -3), (1.0, -6), (1.2, -6), (1.4, 2)), dx=keys(u, (0, 10), (1.0, -10), (1.2, -10), (1.4, 0)), dy=keys(u, (1.2, 0), (1.3, 5), (1.4, -9)))
BOX21 = (58.5, 410.0, 225.5, 497.0)
def d2_1(u, d):
    im = kiosk(39)[0].copy(); l = loud("don", u + .06); lean = keys(u, (0, 0), (.12, -8), (.3, 16), (1.3, 12), (1.5, 6)); dy = 9 * l + keys(u, (0, -2), (.12, 4)) - 3
    if u < .20: im = sad(im, rotd=-2, drop=4)
    elif u < .34: im = sad(im, rotd=5, dx=8, dy=-6)
    elif u >= .87: im = benny(im, "chest", top=700 + 34 * (1 - spring(u - .87, .45, 17)), deg=keys(u, (.87, 7), (1.0, -5), (1.17, 5), (1.33, -3), (1.5, 1)), dy=-12 * abs(math.sin(max(0, u - 1.0) * 10)))      # "me?"
    else: im = benny(im, "lean", top=700 + (1 - spring(u - .34, .5, 20)) * 26, deg=keys(u, (.34, 5), (.5, 0), (1.0, 0), (1.2, -5)), dy=-10 * max(0, math.sin(max(0, u - 1.0) * 14)) * (u < 1.3))
    if u < 1.0: im = walk(im, "zoe", 545 * (1.5 + u) + 20, 1010, 660, 1632)                      # the cut keeps the camera: she comes out on his other side (Tomas 30 Dec)
    rotd = 4 * l * (1 if int(u * 5) % 2 else -1); im = don_back(im, 39, deg=rotd, dx=2, dy=dy, lean=lean, sway=-5 * l); s0, tl = SAY["don"][1], talk_len("don")
    if u < s0 - .07: return im
    tipx, tipy = WF.SCALP[0] + (lean + 2 + 260 * math.sin(math.radians(rotd)) * .0) / 2, WF.SCALP[1] + (dy - 5 * l) / 2 + 1; hd = (WF.DON_HEAD[0] + (lean + 2) / 2, WF.DON_HEAD[1] + dy / 2, WF.DON_HEAD[2])
    def f(k): speech.TOP_FIRST[0] = True; speech.MAX_W[0] = 200; b = BOX21; speech._paint(k, b, (tipx, tipy), *METRIC(k)); return b, (tipx, tipy)
    return bubble(im, "2.1 %02d" % d, f, [hd, WF.BENNY], above=(tipx, tipy), avoid=WF.AVOID)
def METRIC(k): r, s, f, _, _ = speech._metrics(k, WF.LINE, False, 200); return r, s, f
@once
def roll():
    """the contract's rolled end, from the hall take (order 45)"""
    p, c = DR.load(), DR.load_clean(); x0, y0, x1, y1 = DR.ROLL_BOX; a = DR.paper_alpha(p, c)[y0:y1, x0:x1].copy(); yy, xx = np.mgrid[y0:y1, x0:x1]; a[(xx < 760) & (yy < 1300)] = 0; a[yy > 1400 - (xx - 780) * 25. / 145 + 7] = 0; a[(xx > 952)] = 0; a = solid(big(a > .5)).astype(np.float32); a = cv2.erode(a, np.ones((3, 3)))
    # its whole round end and nothing of the table (30 Dec: it is looked at on the counter now)
    big4 = np.zeros((a.shape[0] * 4, a.shape[1] * 4), np.uint8); cv2.ellipse(big4, (217, 442), (207, 266), -3, 0, 360, 255, -1, cv2.LINE_AA); und = np.zeros(big4.shape + (3,), np.uint8); und[:] = (196, 214, 228); cv2.ellipse(und, (217, 442), (197, 256), -3, 0, 360, (28, 24, 44), 20, cv2.LINE_AA); cv2.ellipse(und, (217, 442), (160, 212), -3, 0, 360, (60, 60, 84), 7, cv2.LINE_AA)
    cv2.fillPoly(big4, [np.int32([(215, 172), (612, 90), (665, 92), (735, 135), (800, 215), (846, 350), (846, 430), (822, 520), (765, 602), (600, 640), (250, 712)])], 255, cv2.LINE_AA); sz = (a.shape[1], a.shape[0]); m4 = cv2.resize(big4, sz, interpolation=cv2.INTER_AREA) / 255.; und = cv2.resize(und, sz, interpolation=cv2.INTER_AREA)
    a = cv2.GaussianBlur(a, (3, 3), 0)[..., None]; rgb = p[y0:y1, x0:x1] * a + und * (1 - a); return pm(np.dstack([rgb, m4 * 255]))
def rolled(base, x, y, z=1., deg=0., sy=1.):
    L = roll(); h, q = L.shape[:2]; a = math.radians(deg); c, s = math.cos(a) * z, math.sin(a) * z; A = np.float32([[c, -s * sy], [s, c * sy]]); t = np.float32([x, y]) - A @ np.float32([q * .42, h * .5]); return comp(base, cv2.warpAffine(L, np.hstack([A, t[:, None]]), (W, H), flags=cv2.INTER_AREA))
def d4_1(u, d):
    im = kiosk(39)[0].copy(); t = u; hop = [1.75 + .09 * j for j in range(len(SBK.SB.LETTERS))]; tick = sum(max(0, 1 - abs(u - h - .09) / .07) for h in hop)
    if u < 1.40: im = benny(im, "lean", deg=keys(u, (0, 0), (.25, -4), (.6, -4), (.72, 4), (.9, -3)), dy=keys(u, (.6, 0), (.7, -16), (.85, 0)), dx=keys(u, (0, 0), (.25, -8)))
    elif u < 2.55: im = benny(im, "oh", cx=655, top=703 - 20 * spring(u - 1.4, .4, 18) + 14 - 5 * tick, deg=-3 + 2 * tick, dx=-6)
    else: im = benny(im, "lean", top=700 + 22 * (1 - spring(u - 2.55, .4, 20)), deg=keys(u, (2.55, 6), (2.8, -4)), dx=-6, dy=-8 * tick)
    b8 = max(0, math.cos(2 * math.pi * u * 1.0)) ** 6; dy = 7 * b8 - 2 + (10 if 2.72 <= u < 2.86 else 0); lean = keys(u, (0, 6), (.5, 14), (1.2, 4), (2.4, 12), (2.65, -10), (3, 4)); im = don_back(im, 39, deg=keys(u, (0, 0), (.6, 3), (1.3, -3), (2.0, 3), (2.6, -4), (3, 0)), dy=dy, lean=lean)
    tip = (WF.SCALP[0] + lean / 2, WF.SCALP[1] + dy / 2 + 1); hd = (WF.DON_HEAD[0] + lean / 2, WF.DON_HEAD[1] + dy / 2, WF.DON_HEAD[2])
    if u < 2.6 + .12: return bubble(im, "4.1 %02d" % d, lambda k: (SBK.SB.draw(k, SBK.BOX, tip, min(u, 2.655) if u >= 2.6 else u), tip), [hd, WF.BENNY], above=tip, avoid=WF.AVOID)
    v = u - 2.72; s, c = surf(); cx, cy = 284, 850                                     # POP: what was the picture is now the contract
    if v < .15:
        for i in range(10): a = i * .628 + .2; r0, r1 = 120 + 260 * v, 170 + 620 * v; c.move_to(cx + r0 * math.cos(a), cy + r0 * .75 * math.sin(a)); c.line_to(cx + r1 * math.cos(a), cy + r1 * .75 * math.sin(a))
        c.set_source_rgb(*INK); c.set_line_width(9); c.set_line_cap(1); c.stroke(); im = over(im, s)
    q = min(1, v / .13); return rolled(im, cx + (ROLL[0] - cx) * q, 830 + (ROLL[1] - 830) * q ** 2 - 330 * q * (1 - q), 1.25 - .25 * q, -230 * (1 - q), .78 if .12 < v < .19 else 1.07 if .19 <= v < .25 else 1)
ROLL = (652, 1086)                                       # on the counter, between his hands: it lies there through 4.2
@once
def bg42():
    b = cv2.resize(cv2.imread(F.PLATE), (W, H)); s, c = surf(); F.sign(c); return over(b, s)
@once
def joy(): z = pose("up"); return np.vstack([z, np.repeat(z[-3:-2], 420, 0)])          # the body goes on under the counter when he jumps
def d4_2(u, d):
    """crouch, jump, land, a second hop: the whole man"""
    top = keys(u, (0, 742), (.12, 806), (.20, 800)) if u < .2 else 0
    if u < .2: z, tp, cw = nod(pose("lean"), 0, 0, (top - 742) * 1.5), 700, BH.CAP * 1.0; z = z.copy(); z[..., 3] = np.minimum(z[..., 3], cv2.morphologyEx(z[..., 3], cv2.MORPH_OPEN, np.ones((9, 9), np.uint8)))
    else:
        v = u - .2; h1 = 150 * max(0, 1 - ((v - .17) / .17) ** 2) if v < .34 else 62 * max(0, 1 - ((v - .46) / .12) ** 2) if v < .58 else 0; land = 16 * max(0, 1 - abs(v - .36) / .06) + 10 * max(0, 1 - abs(v - .62) / .06); z, tp, cw = joy(), 760 - h1 + land, BH.CAP * (1 + .02 * (land > 5))
        z = nod(z, 6 * math.sin(v * 15) * (v > .1), 0, -14 if h1 > 90 else 0)
    im = BH.put(bg42(), z, 655, tp, cw, hands_to=1165 if u < .2 else None); im = rolled(im, ROLL[0], ROLL[1] - (26 * max(0, 1 - abs(u - .62) / .07)), 1.0, 0, .8 if .52 <= u < .56 else 1); k = 1.9; sh = 5 * (1 if d % 2 else -1) if .54 <= u < .64 else 0; x0, y0 = 650 - W / k / 2, 532 + sh                    # under the sign: it was cut to GELS (30 Dec)
    return cv2.warpAffine(im, np.float32([[k, 0, -x0 * k], [0, k, -y0 * k]]), (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)


# 4.3: the contract round his shoes, from Tomas's take: the paper is cut from it and runs down its own path
PATH43 = [(200, 190), (222, 300), (205, 440), (205, 610), (285, 640), (292, 760), (285, 880), (345, 975), (450, 985), (540, 975), (650, 960), (745, 900), (700, 960), (590, 1020), (470, 1080), (340, 1125), (225, 1185), (180, 1255), (250, 1325), (360, 1290), (470, 1270), (590, 1290), (660, 1330), (760, 1370)]
@once
def wrap():
    im = rd("wrap_back/4.3_final.png"); hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV); zone = np.maximum.reduce([poly([(150, 180), (262, 172), (262, 480), (245, 500), (246, 560), (262, 632), (200, 655), (165, 560), (155, 330), (130, 235), (40, 240), (70, 200)]), poly([(258, 655), (300, 660), (330, 560), (346, 545), (346, 850), (352, 1005), (300, 960), (240, 850), (245, 640)]),
        poly([(498, 920), (584, 912), (590, 985), (555, 1040), (494, 1030)]), poly([(735, 862), (756, 880), (756, 1000), (700, 1040), (590, 1065), (500, 1130), (420, 1155), (300, 1178), (214, 1192), (205, 1186), (330, 1098), (480, 1072), (590, 975), (690, 935), (730, 905)]),
        poly([(200, 1186), (330, 1168), (308, 1200), (320, 1235), (380, 1262), (460, 1262), (560, 1228), (620, 1222), (690, 1256), (770, 1330), (824, 1280), (824, 1330), (740, 1390), (640, 1450), (560, 1430), (500, 1340), (430, 1312), (330, 1355), (230, 1345), (172, 1270), (180, 1210)])]); z = zone
    g = hsv[..., 0]; cream = (z > .5) & (hsv[..., 2] > 175) & (hsv[..., 1] < 105); m = (z > .5).astype(np.uint8); dark_edge = cv2.dilate(m, np.ones((5, 5), np.uint8))
    seed = cv2.morphologyEx(cream.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((25, 25), np.uint8)); m = solid(cv2.dilate(seed, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (11, 11)))) & cv2.dilate(m, np.ones((9, 9), np.uint8)); m = np.maximum(m, (poly([(560, 1240), (700, 1240), (780, 1320), (824, 1280), (824, 1330), (740, 1390), (640, 1450), (560, 1430)]) > .5).astype(np.uint8))
    # what is behind it: the counter and panels from the other side of the man, the trousers, the floor
    bg = im.copy(); hole = cv2.dilate(m, np.ones((9, 9), np.uint8)); L = (XX < 346) & (YY < 1192) & (YY > 160); sh = (np.abs(XX - 200) < 170) & (YY > 330) & (YY < 1190) & (XX < 352); man = (poly([(250, 0), (390, 0), (392, 170), (345, 545), (330, 500), (246, 500), (246, 300)]) > .5) | (poly([(245, 495), (330, 495), (335, 560), (329, 603), (316, 603), (314, 575), (319, 625), (312, 653), (288, 653), (262, 612), (244, 580)]) > .5) | (poly([(338, 540), (352, 540), (352, 860), (341, 860)]) > .5); man &= ~((im[..., 0] > 184) & (im[..., 2] > 236) & (YY > 502) & (YY < 870)); shoes = (poly([(316, 1190), (326, 1165), (482, 1165), (485, 1252), (400, 1261), (345, 1250), (320, 1228)]) > .5) | (poly([(598, 1165), (745, 1165), (769, 1195), (767, 1225), (735, 1244), (700, 1260), (688, 1250), (650, 1240), (600, 1240)]) > .5); m[man] = 0
    crumb = cv2.dilate(((im[..., 0] > 178) & (im[..., 2] > 222) & (YY > 503) & (YY < 870) & (XX > 236) & (XX < 344)).astype(np.uint8), np.ones((5, 5), np.uint8)) > 0; take = ((((hole > 0) & L) | sh) & ~man & ~shoes) | crumb; yy, xx = np.nonzero(take); src = (850 + (352 - xx) * .62).astype(int).clip(850, 1075); bg[yy, xx] = im[yy, src]
    khaki = np.median(im[700:850, 380:470].reshape(-1, 3), 0); T = (YY > 830) & (YY < 1172 - 10 * (XX > 560)) & (XX >= 330) & (XX < 780); red = im[1000:1020, 520:540] if False else None
    s, c = surf(); K = tuple(khaki[::-1] / 255.)
    for a in ([(342, 822), (511, 822), (500, 960), (497, 1100), (498, 1200), (346, 1200), (350, 1000)], [(567, 822), (733, 822), (738, 960), (744, 1100), (744, 1200), (586, 1200), (584, 1100), (578, 960)]): c.move_to(*a[0]); [c.line_to(*p) for p in a[1:]]; c.close_path()
    c.set_source_rgb(*K); c.fill_preserve(); c.set_source_rgb(.17, .10, .08); c.set_line_width(5.5); c.stroke()
    for pts in ([(486, 822), (488, 960), (478, 1170)], [(590, 822), (602, 960), (612, 1170)]): c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.set_source_rgba(.42, .33, .22, .35); c.set_line_width(26); c.stroke()
    for x, y in ((390, 905), (640, 900), (400, 1080), (660, 1070)): c.move_to(x, y); c.curve_to(x + 15, y + 14, x + 40, y + 14, x + 58, y + 2); c.set_source_rgba(.35, .26, .16, .8); c.set_line_width(4); c.stroke()
    s.flush(); q = im.copy(); side0 = (YY > 826) & (YY < 1192) & (XX < 346) & (XX > 300); yy, xx = np.nonzero(side0); q[yy, xx] = im[yy, (850 + (352 - xx) * .62).astype(int)]; gap = (YY > 826) & (YY < 1192) & (XX > 495) & (XX < 590); yy, xx = np.nonzero(gap); q[yy, xx] = im[yy, (900 + (xx - 495)).clip(0, 1079)]; side = (YY > 826) & (YY < 1192) & (XX > 736); yy, xx = np.nonzero(side); q[yy, xx] = im[yy, (xx + 150).clip(0, 1079)]; q = over(q, s); ts = (cv2.GaussianBlur(T.astype(np.float32), (5, 5), 0) * ss((YY - 826) / 34))[..., None]; bg = (bg * (1 - ts) + q * ts).astype(np.uint8)
    fl = ((hole > 0) | (poly([(140, 1192), (330, 1192), (330, 1262), (840, 1262), (860, 1360), (700, 1470), (560, 1450), (430, 1390), (200, 1390), (150, 1300)]) > .5)) & (YY >= 1192); sho = (poly([(316, 1190), (326, 1165), (482, 1165), (485, 1252), (400, 1261), (345, 1250), (320, 1228)]) > .5) | (poly([(598, 1165), (745, 1165), (769, 1195), (767, 1225), (735, 1244), (700, 1260), (688, 1250), (650, 1240), (600, 1240)]) > .5); fl = cv2.dilate(fl.astype(np.uint8), np.ones((9, 9), np.uint8)).astype(bool) & (YY >= 1192); bad = sho & (cv2.dilate(m, np.ones((9, 9), np.uint8)) > 0) & (YY > 1172); bg[bad] = (36, 34, 32); fl &= ~sho; yy, xx = np.nonzero(fl); bg[yy, xx] = im[yy, (905 + (xx - 140) * .2).astype(int).clip(0, 1079)]; bg = np.where(cv2.dilate(fl.astype(np.uint8), np.ones((5, 5), np.uint8))[..., None] > 0, cv2.medianBlur(bg, 5), bg)
    wall = lambda pts, src: bg.__setitem__(np.nonzero(poly(pts) > .5), bg[np.nonzero(poly(pts) > .5)[0], src]); wall([(326, 380), (341, 380), (341, 520), (344, 560), (344, 660), (322, 660), (326, 510)], 150); wall([(300, 1130), (322, 1130), (330, 1160), (326, 1177), (313, 1192), (300, 1192)], 240)
    side = (poly([(339, 380), (520, 380), (520, 826), (343, 826), (343, 545), (338, 512)]) > .5); bg[side] = im[side]; bh = hand43(); bg = comp(bg, bh)
    # each paper pixel's place along the path (nearest point; the two crossings keep apart by zone)
    P = np.float32(PATH43); seg = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; S = np.full((H, W), 1e9, np.float32); best = np.full((H, W), 1e9, np.float32); n = 700; ys, xs = np.nonzero(m); pts = np.stack([xs, ys], 1).astype(np.float32); val = np.zeros(len(pts), np.float32); bd = np.full(len(pts), 1e9, np.float32)
    for t in np.linspace(0, seg[-1], n):
        i = min(np.searchsorted(seg, t, side="right") - 1, len(P) - 2); q0 = P[i] + (P[i + 1] - P[i]) * (t - seg[i]) / (seg[i + 1] - seg[i]); dd = ((pts - q0) ** 2).sum(1); k = dd < bd; bd[k] = dd[k]; val[k] = t
    S[ys, xs] = val; S = np.where(m > 0, S, 1e9); return im, bg, layer(im, cv2.GaussianBlur(m.astype(np.float32), (3, 3), 0)), S, seg, P, m
@once
def hand43():
    """his hand, cuff and side as painted: they stand before the paper"""
    im = rd("wrap_back/4.3_final.png"); hs = cv2.cvtColor(im, cv2.COLOR_BGR2HSV); z = poly([(240, 482), (333, 482), (341, 610), (330, 622), (318, 648), (300, 660), (285, 657), (258, 640), (243, 600), (238, 520)])
    sk = ((z > .5) & (hs[..., 0] < 16) & (hs[..., 1] > 78) & (hs[..., 2] > 170)).astype(np.uint8); sk = solid(big(cv2.morphologyEx(sk, cv2.MORPH_CLOSE, np.ones((13, 13), np.uint8)))); m = cv2.dilate(sk, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13))) * (z > .5); m[:494] = 0
    m = np.maximum(m, (poly([(244, 380), (336, 380), (333, 494), (246, 494)]) > .5) & ((hs[..., 1] < 26) | (hs[..., 2] < 90))).astype(np.uint8); return layer(im, cv2.GaussianBlur(m.astype(np.float32), (3, 3), 0))
def along43(t):
    _, _, _, _, seg, P, _ = wrap(); i = min(np.searchsorted(seg, t, side="right") - 1, len(P) - 2); return P[i] + (P[i + 1] - P[i]) * (t - seg[i]) / (seg[i + 1] - seg[i])
def d4_3(u, d):
    im, bg, L, S, seg, P, m = wrap(); T = seg[-1]; r = keys(u, (0, 60), (.22, 470), (.30, 520)) if u < .30 else keys(u, (.30, 520), (.62, 1000), (.98, 1640), (1.24, T + 60)); out = im
    if u < 1.24:
        # the reveal is a window on the finished paper; its end is the roll, hidden while it is behind a leg
        k = ss((r - S) / 14.); a = cv2.dilate((m > 0).astype(np.uint8), np.ones((3, 3), np.uint8)); lay = L * k[..., None]; out = comp(bg, lay); x, y = along43(min(r, T)); behind = 960 <= r + 0 <= 1075 or 1160 <= r <= 1345 or False
        if not (352 < x < 498 and 940 < y < 1010) and not (584 < x < 735 and 905 < y < 1000 and r < 1400): out = rolled(out, x, y, .62, -r * .55)
    if u < 1.24 and y < 800: out = comp(out, hand43())                                       # the paper runs behind his hand, and so does its roll
    cinch = 1.0 * (spring(u - 1.26, .35, 22) if u > 1.26 else 0) + .55 * (spring(u - 1.62, .35, 24) if u > 1.62 else 0); jerk = (1 - spring(u - 1.26, .3, 20)) * (u > 1.26) + .6 * (1 - spring(u - 1.62, .3, 22)) * (u > 1.62); sway = 7 * math.sin(2 * math.pi * 1.1 * u) * (u < 1.26) + 20 * jerk
    if u > 1.26:                                                                       # it pulls tight: the shins come together, the bunched cloth rides up
        w = np.exp(-((YY - 1040) / 105.) ** 2) * ss((XX - 235) / 90) * ss((815 - XX) / 70); mx = XX + w * (XX - 545) * .13 * cinch; my = YY + np.exp(-((YY - 1000) / 80.) ** 2) * ss((XX - 300) / 60) * ss((800 - XX) / 60) * 6 * cinch; out = cv2.remap(out, mx.astype(np.float32), my.astype(np.float32), cv2.INTER_LINEAR)
        k = 1 + .10 * max(0, math.sin((u - 1.26) * 9)) * math.exp(-(u - 1.26) * 3); fl = np.exp(-(((YY - 1370) / 60.) ** 2 + ((XX - 770) / 90.) ** 2)); out = cv2.remap(out, XX, (YY + fl * 10 * math.sin(u * 13)).astype(np.float32), cv2.INTER_LINEAR)
    w = ss((980 - YY) / 700) * ss((XX - 236) / 25) * ss((846 - XX) / 25); out = cv2.remap(out, (XX - w * sway).astype(np.float32), YY, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); return cam(out, 1 + .05 * eio(u / 1.2), 540, 1150)


# 4.4: the pen
@once
def kiosk40():
    u40, L, m = kiosk(40); arm = poly([(286, 1300), (330, 1335), (372, 1372), (400, 1398), (470, 1350), (560, 1280), (690, 1200), (690, 1070), (540, 1080), (440, 1190), (420, 1242), (380, 1250), (330, 1282)]); a = L * arm[..., None]; head = L * (1 - arm[..., None]); un = head.copy(); b39 = kiosk(39)[1]; k39 = ss((1650 - YY) / 20)[..., None]; un = un * (1 - k39) + b39 * k39
    q = rd("ic/40_take2.jpg"); return u40, a, un, m, arm
@once
def b44(up): return BH.s44(up)
def d4_4(u, d):
    u40, a, body, m, arm = kiosk40(); up = int(round(keys(u, (0, 12), (.12, 60), (.24, 34), (.36, 40)) + 5 * (d % 2) * (u > .4))); im = b44(max(8, up)); k = cv2.dilate((m > .02).astype(np.uint8), np.ones((5, 5), np.uint8)).astype(np.float32); k[:1092, 430:] = 0; im = (im * (1 - k[..., None]) + u40 * k[..., None]).astype(np.uint8)
    t = keys(u, (0, -1.3), (.10, -1.4), (.22, 1.10), (.32, 1.0)) if u < .32 else 1.0; tap = 14 * max(0, math.sin((u - .55) * 2 * math.pi * 2.6)) * (.55 < u < .93); sh = 1 - t
    im = comp(im, a, rot(330, 1335, 7 * sh - .28 * tap, 1, -165 * sh, 118 * sh)); L = body; L = bend(L, ss((1285 - YY) / 45), 245, 1275, keys(u, (0, -3), (.12, -5), (.24, 4), (.4, 0)), 0, -4 * (tap > 7)); lean = keys(u, (0, -8), (.12, -12), (.24, 14), (.4, 6)); L = cv2.remap(L, (XX - lean * ss((1800 - YY) / 700) * ss((560 - XX) / 100)).astype(np.float32), (YY - 7 * math.sin(u * 9) * ss((YY - 1810) / 60) * ss((XX - 470) / 60)).astype(np.float32), cv2.INTER_LINEAR); return comp(im, L)


# ---------------------------------------------------------------- 5.1, 7.2: the signature is written, the hand leads it
@once
def signset(which):
    p = rd("insert/41_take1.jpg") if which == "benny" else cv2.resize(cv2.imread(os.path.join(S2, "runway/reusable/sign-and-pen/p1_last.jpg")), (W, H), interpolation=cv2.INTER_CUBIC)
    paperc = np.median(p[1040:1090, 300:800].reshape(-1, 3), 0); bg = p.copy(); edge = lambda y: np.interp(y, [340, 840, 1100], [890, 950, 962])
    zone = poly([(925, 0), (880, 90), (900, 120), (872, 260), (900, 320), (862, 400), (800, 560), (690, 640), (636, 730), (630, 840), (650, 860), (596, 960), (606, 976), (632, 976), (700, 948), (790, 958), (870, 960), (925, 925), (962, 852), (966, 640), (1000, 590), (1079, 445), (1079, 0)]); big_ = cv2.dilate(poly([(900, 0), (850, 90), (850, 260), (850, 400), (780, 560), (660, 640), (600, 730), (600, 840), (590, 985), (700, 985), (880, 985), (1079, 930), (1079, 0)]), np.ones((3, 3)))
    e = edge(YY[:, 0])[:, None]; on = (big_ > .5); wood = p[np.minimum(YY.astype(int) + 760, H - 1), np.clip(1032 + (XX.astype(int) - 885) * 47 // 195, 0, W - 1)]; top = p[YY.astype(int), np.clip(XX.astype(int) - 420, 0, W - 1)]
    fill = np.where((YY < 340)[..., None], top, np.where((XX < e)[..., None], paperc.astype(np.uint8), wood)); fill = np.where((XX > 885)[..., None] & (YY < 340)[..., None], top, fill); bg = np.where(on[..., None], fill, bg).astype(np.uint8); ln = np.int32([(np.interp(y, [340, 840, 1100], [890, 950, 962]), y) for y in range(340, 1000, 20)]); t = bg.copy(); cv2.polylines(t, [ln], False, (48, 70, 102), 5, cv2.LINE_AA); cv2.line(t, (850, 341), (890, 341), (48, 70, 102), 5, cv2.LINE_AA); bg = np.where(on[..., None], t, bg); ramp = (np.clip((XX - 765) / 85, 0, 1) * (YY < 328))[..., None]; bg = np.where((XX > 765)[..., None] & (YY < 328)[..., None], (p * (1 - ramp) + top * ramp).astype(np.uint8), bg); bg = np.where((XX > 1040)[..., None] & (YY < 328)[..., None], top, bg)      # no seam in the wood beside the narrower sleeve
    # his signature off the empty sheet, and as an ink layer; the ruled line stays
    x0, x1, y0, y1 = (322, 616, 890, 1000) if which == "benny" else (190, 612, 850, 1070); box = np.zeros((H, W), np.float32); box[y0:y1, x0:x1] = 1; dk = np.clip((205 - cv2.cvtColor(p, cv2.COLOR_BGR2GRAY).astype(np.float32)) / 90, 0, 1) * box; line = (np.abs(YY - 978) <= 3.5) & (XX > 246) & (XX < 832); ink = dk * (1 - line); ink[(zone > .5)] = 0
    pp = np.where((cv2.dilate(dk, np.ones((5, 5))) > .05)[..., None], paperc, bg).astype(np.uint8); ls = np.median(p[974:983, 640:800], axis=1).astype(np.uint8) if False else None; cv2.line(pp, (247, 978), (832, 978), (52, 44, 40), 4, cv2.LINE_AA); keep = (box < .5) & (big_ < .5) & ~((XX > 765) & (YY < 328)); pp = np.where(keep[..., None], p, pp); hm = cv2.GaussianBlur(cv2.erode((zone > .5).astype(np.uint8), np.ones((3, 3), np.uint8)).astype(np.float32), (3, 3), 0); d = np.abs(p.astype(int) - bg).max(2); near = cv2.dilate((d > 40).astype(np.uint8), np.ones((3, 3), np.uint8)); hm *= cv2.GaussianBlur(np.maximum(solid(big(near & (zone > .5))), cv2.erode((zone > .5).astype(np.uint8), np.ones((25, 25), np.uint8), borderValue=1)).astype(np.float32), (3, 3), 0)
    hand = layer(p, hm); wide = np.zeros((H, W + 460, 4), np.float32); wide[:, :W] = hand
    for e_ in range(460): sy = np.arange(H) + 2.5 * e_; ok = sy < H - 1; wide[ok, W + e_] = hand[sy[ok].astype(int), W - 3]
    e2 = np.arange(460)[None, :]; y2 = np.arange(H)[:, None]; sl = (y2 < 296 + .2 * e2) & (y2 < 438 - 2.5 * e2); ed = sl & ((y2 > 420 - 2.5 * e2) | (y2 > 288 + .2 * e2)); wide[:, W:][sl] = (246, 248, 247, 255); wide[:, W:][ed] = (24, 28, 42, 255); import e04_sleeve_v1 as SLV; wide = SLV.whole(wide, p)
    up = SI.overlay(pp, x_mark=which == "benny", seal="bagel", head=True); final = SI.overlay(p, x_mark=which == "benny", seal="bagel", head=True); c = ink > .4; cols = np.arange(x0, x1); mid = [float(np.nonzero(c[:, x])[0].mean()) if c[:, x].any() else np.nan for x in cols]; mid = np.array(mid); good = ~np.isnan(mid); mid = np.interp(cols, cols[good], mid[good]); return up, final, wide, ink, (x0, x1), mid
def signing(which, u, t0, t1, rest):
    up, final, wide, ink, (x0, x1), mid = signset(which); v = np.clip((u - t0) / (t1 - t0), 0, 1)
    if v >= 1 and u > rest: return SI.nudge(final)
    q = v if which == "benny" else v ** .85; tx = x0 + (616 - x0) * q; c = ink[:, int(min(tx, x1 - 1))] > .4; ys = np.nonzero(c)[0]; ty = 965 if v >= 1 else float(ys[0] if (int(u * 15) % 2) else ys[-1]) if len(ys) else float(np.interp(tx, np.arange(x0, x1), mid)); ty = min(985., .55 * float(np.interp(tx, np.arange(x0, x1), mid)) + .45 * ty) if v < 1 else ty; lift = 60 * (1 - eio(u / t0)) if u < t0 else 0
    im = up.copy(); r = (ink * ss((tx - XX) / 8 + 1))[..., None] if u >= t0 else 0; im = (im * (1 - r) + np.array([52, 44, 40]) * r).astype(np.uint8) if u >= t0 else im
    dx, dy = tx - 616 + (0 if u >= t0 else 40 * (1 - u / t0)), ty - 965 - lift; a = 3.2 * math.sin(u * 40) * (0 < v < 1); L = cv2.warpAffine(wide, rot(616, 965, a, 1, dx, dy), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); sh = cv2.GaussianBlur(np.roll(L[..., 3], (16, 10), (0, 1)), (0, 0), 9) / 255 * .16; im = (im * (1 - sh[..., None])).astype(np.uint8); return SI.nudge(comp(im, L))
def d5_1(u, d): return cam(signing("benny", u, .14, .62, .7), 1 + .03 * eio(u), 440, 960)
def d7_2(u, d): return cam(signing("client", u, .10, .72, .8), 1 + .03 * eio(u), 440, 960)


# 5.1s: the sticker, slapped
@once
def sign51():
    im = N.benny_waves(SX.load("43_take2.jpg"), empty=True); z = N.Z51; M = np.float32([[z, 0, 400 - 330 * z], [0, z, 740 - 440 * z]]); return cv2.warpAffine(im, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE), M @ np.float32([N.STICK[0], N.STICK[1], 1])
def d5_1s(u, d):
    im, (x, y) = sign51(); hit = .333; r0 = N.STICK[2] * N.Z51 * 1.15; v = u - hit; ring = 0 if v < 0 else math.exp(-v * 9) * math.sin(v * 46)
    if v >= 0: w = poly([(-40, 580), (750, 560), (770, 900), (-30, 920)], 16); im = bend(im, w, 60, 610, -1.5 * ring, 0, 5 * ring)
    if v < 0: k = 1 - (u / hit) ** 2.4; X, Y, z, sq = x + 40 * k, y + 1010 * k, 1.18, 1.
    else: X, Y, z, sq = x, y, 1. + .0 * v, {0: (1.22, .80), 1: (.95, 1.06), 2: (1.03, .98)}.get(round(v * 15), (1, 1))
    s, c = surf(); c.translate(X, Y)
    c.scale(*(sq if isinstance(sq, tuple) else (1, 1))); c.scale(z, z); N.find_sticker(c, 0, 0, r0); im = over(im, s)
    if 0 <= v < .14:
        s, c = surf(); [(c.move_to(x + (118 + 300 * v) * math.cos(a), y + (118 + 300 * v) * math.sin(a)), c.line_to(x + (150 + 520 * v) * math.cos(a), y + (150 + 520 * v) * math.sin(a))) for a in (-2.6, -1.9, -1.2, -.5, 2.7)]; c.set_source_rgb(*INK); c.set_line_width(9); c.set_line_cap(1); c.stroke(); im = over(im, s)
    back = 0 if v < .20 else 560 * ((v - .20) / .46) ** 2; return V.don_press(im, X + 24 + back, Y + 40 + back * .85 + (12 if 0 <= v < .05 else 0), -.50, 1.45)


# ---------------------------------------------------------------- 5.2 - 5.4
def joined(S, r=75):
    """the ribbon's two drawings met in a corner: the stretch between them is drawn again as one curve that leaves and arrives at their own slopes"""
    ed = lambda x: (lambda y: np.float32([y[0], y[-1]]))(np.nonzero(S[1640:1800, x, 3] > 128)[0] + 1640); x0, x1 = W - r, W + r; a, b = ed(x0), ed(x1); sa, sb = (a - ed(x0 - 24)) / 24, (ed(x1 + 24) - b) / 24; t = np.linspace(0, 1, 60)[:, None]; L = x1 - x0
    e = (2 * t ** 3 - 3 * t ** 2 + 1) * a + (t ** 3 - 2 * t ** 2 + t) * L * sa + (-2 * t ** 3 + 3 * t ** 2) * b + (t ** 3 - t ** 2) * L * sb; xs = x0 + L * t[:, 0]; col = S[int(a.mean()), x0 - 6, :3]; S = S.copy(); col = np.float32([226, 236, 238])
    for x in range(x0, x1): q = ed(x); S[int(q[0]) - 4:int(q[1]) + 5, x] = 0
    m = np.zeros(S.shape[:2], np.uint8); ln = m.copy(); top = np.stack([xs, e[:, 0] + 2.4], 1); bot = np.stack([xs, e[:, 1] - 2.8], 1); fx = lambda q: np.int32(np.round(q * 16)); cv2.fillPoly(m, [fx(np.r_[top, bot[::-1]])], 255, cv2.LINE_AA, 4); [cv2.polylines(ln, [fx(q)], False, 255, 3, cv2.LINE_AA, 4) for q in (top, bot)]
    for q, c in ((m, col), (ln, np.float32([28, 20, 40]))): q = q.copy(); q[:, :x0 - 1] = 0; q[:, x1 + 1:] = 0; k = q[..., None] / 255.; S = S * (1 - k) + np.concatenate([np.broadcast_to(c, S.shape[:2] + (3,)), np.full(S.shape[:2] + (1,), 255.)], 2) * k
    return S.astype(np.float32)
@once
def leaver():
    """42 take 2 in parts: Don above the belt with the fist and the ribbon; his drawn legs; the ribbon 42 -> 44 as one long strip"""
    p, e = SX.load("42_take2.jpg"), SX.load("43_take2.jpg"); z = np.ones((H, W), np.float32); z[:870] = 0; z[:1140, 340:] = 0; z[1100:, 470:] = 0; z[1690:, 380:] = 0; m = diffmask(p, e, 30, z, 5); m[1000:, :3] = m[1000:, 3:4]; legs = np.maximum(poly([(130, 1440), (175, 1452), (300, 1448), (306, 1470), (345, 1580), (420, 1690), (400, 1790), (-20, 1790), (-20, 1660), (100, 1540)]), 0); legs *= (YY > 1436); fist = poly([(325, 1390), (440, 1390), (475, 1440), (470, 1530), (335, 1525)]); legs *= 1 - fist
    heel = poly([(374, 1684), (409, 1684), (401, 1706), (392, 1714), (385, 1709), (380, 1726), (374, 1740)]); body = m * (1 - legs); lz = np.maximum(m * legs, heel); a, al = SX.load("42_take2.jpg").astype(np.float32), None; zr = poly([(436, 1395), (520, 1395), (560, 1620), (1080, 1620), (1080, 1800), (440, 1800)]); d = np.abs(a - e).max(2); r1 = np.clip((d - 10) / 40, 0, 1) * zr; r1[(XX < 452) & (YY > 1500)] = 0; col2, r2 = SX.ribbon_layer()
    strip = np.zeros((H, 2 * W, 4), np.float32); strip[:, :W] = layer(p, r1); q = layer(col2.astype(np.uint8), r2[..., 0]); band = lambda im_, x: (lambda y: (y[0], y[-1]))(np.nonzero((im_[1640:1800, x].min(1) > 175))[0] + 1640); (a1, a2), (b1, b2) = band(a, W - 3), band(col2, 3); e_ = ss((230 - XX) / 230); m1 = (b1 + b2) / 2; tgt = (a1 + a2) / 2; sc = 1 + ((b2 - b1) / (a2 - a1) - 1) * e_; q = cv2.remap(q, XX, (m1 * e_ + YY * (1 - e_) + (YY - tgt) * sc * e_).astype(np.float32), cv2.INTER_LINEAR); print("ribbon join", (a1, a2), (b1, b2)); strip[:, W:] = q; strip = joined(strip)
    # his legs from his own walk sheet (S1 cells, below the vest only: no badge there), mirrored, by the head's size
    sh = cv2.imread(os.path.join(V.CANON, "the-blueprint/rough_work/pic_hands/don_gemini/library_v2/don_library_W_walk.png")); L = [layer(p, lz)]; s = 2.98
    for r, c in ((0, 1), (0, 2), (0, 3), (1, 0)):
        k = sh[r * 256 + 3:(r + 1) * 256 - 3, c * 256 + 3:(c + 1) * 256 - 3]; k = cv2.resize(k, None, fx=6, fy=6, interpolation=cv2.INTER_CUBIC)[:, ::-1]; hs = cv2.cvtColor(k, cv2.COLOR_BGR2HSV); blue = (k[..., 0].astype(int) - k[..., 2] > 4) & (k.min(2) > 170); fg = ~blue; fg[:172 * 6] = False; hsk = (hs[..., 1] > 60) & (hs[..., 2] > 225) & (hs[..., 0] < 16); whi = k.min(2) > 215; navy = (k[..., 0].astype(int) - k[..., 2] > 25); fg &= ~cv2.dilate((hsk | whi | navy).astype(np.uint8), np.ones((19, 19), np.uint8)).astype(bool); under_ = cv2.dilate(fg[241 * 6:242 * 6].any(0).astype(np.uint8)[None], np.ones((1, 9), np.uint8))[0] > 0; fg[242 * 6:] &= under_; fg[248 * 6 + 2:] = False; fg[243 * 6:] &= k[243 * 6:].max(2) < 130
        f = solid(big(cv2.morphologyEx(fg.astype(np.uint8), cv2.MORPH_OPEN, np.ones((9, 9), np.uint8)))).astype(np.float32); kk = np.median(k[215 * 6:222 * 6][f[215 * 6:222 * 6] > .5], 0); z_ = np.zeros(f.shape, np.uint8)
        for y in range(168 * 6, (203 if (r, c) in ((0, 2), (0, 3)) else 187) * 6): h_ = np.nonzero(f[max(y, 178 * 6)] > .5)[0]; z_[y, h_[0]:h_[-1] + 1] = 1
        add = (z_ > 0) & ((f < .5) | (cv2.erode(z_, np.ones((25, 25), np.uint8)) > 0)); k = np.where(cv2.dilate(add.astype(np.uint8), np.ones((5, 5), np.uint8))[..., None] > 0, kk, k).astype(np.uint8); f = np.maximum(f, z_.astype(np.float32)); L.append((pm(np.dstack([k, cv2.GaussianBlur(f, (0, 0), 3.2) * 255])), s / 6))
    return curl(layer(p, body), 168, 893, 1.05), L, strip
def d5_2(u, d):
    """he walks off screen-left on his own legs, the paper after him, then faster than him"""
    body, L, strip = leaver(); e = benny43()[0]; go = 505 * u; im = e.copy(); im = sad(im, rotd=keys(u, (0, 1), (.6, -3), (1, -2)), dx=keys(u, (0, 0), (.7, -8)), drop=0); im = comp(im, cv2.warpAffine(strip, np.float32([[1, 0, -rib(u)], [0, 1, 0]]), (W, H)))
    k = int(go / 79); pose_ = k % 4; bob = (0, 9, -3, -7)[pose_]
    if k == 0: im = comp(im, L[0], [[1, 0, -go], [0, 1, 0]])
    else:
        q, s = L[1 + (pose_ - 1) % 4]; h, w = q.shape[:2]; foot = {1: 271, 2: 228, 3: 184, 0: 138}[pose_] / 2 - 3; fx = w - foot * 6 if False else w - (foot * 6); x = 215 - go + 0; hip = w - (118 * 6 if False else HIP[pose_] * 6); im = comp(im, cv2.warpAffine(q, np.float32([[3.5 / 6, 0, x - hip * 3.5 / 6], [0, 4.75 / 6, 1754 - 243 * 4.75]]), (W, H), flags=cv2.INTER_AREA) * (1 - ((YY < 1442) & (XX > 304 - go)))[..., None])      # no trousers above the vest's hem beside it
    B = bend(body, ss((1300 - YY) / 300), 215, 1300, 1.2 * math.sin(u * 12)); im = comp(im, B, [[1, 0, -go], [0, 1, bob]]); return SX.lift(N.stuck(im, False))
HIP = {1: 128, 2: 128, 3: 133, 0: 124}
def rib(u): return 505 * u if u < .8 else 404 + 505 * (u - .8) + 1500 * (u - .8) ** 2
def d5_3(u, d):
    body, L, strip = leaver(); im = benny43()[0].copy(); im = sad(im, rotd=keys(u, (0, -2), (.3, -6), (.5, -4)), dx=keys(u, (0, -4), (.3, -12)), dy=keys(u, (.3, 0), (.42, 7)), drop=keys(u, (.25, 0), (.45, 9))); im = comp(im, cv2.warpAffine(strip, np.float32([[1, 0, -rib(1 + u)], [0, 1, 0]]), (W, H))); return SX.crop_ms(SX.lift(N.stuck(im, False)))
def d5_4(u, d):
    """they walk past him gossiping and never stop (30 Dec); quicker in and out, a stroll while he talks"""
    im = benny43()[0].copy(); t_in, t_out = .33, 1.78; SP = 165.; f = lambda v: SP * (t_out - t_in) + 420 * (t_in - v) if v < t_in else SP * (t_out - v) if v < t_out else -470 * (v - t_out)
    if u < .95: im = benny(im, "lean", cx=672, top=700, deg=keys(u, (0, 5), (.4, 2), (.9, -2)), dy=-9 * abs(math.sin(u * 7)) * (u < .5))
    else: im = sad(im, rotd=keys(u, (.95, 4), (1.2, 1), (1.6, 0), (2, -5)), drop=keys(u, (.95, -4), (1.3, 7)))
    im = N.stuck(SX.lift(im), True); l = loud("passer", u + .05); cd = codes("passer", "Did you hear about UptimeZ?") if os.path.exists(os.path.join(VO, "passer.wav")) else [""] * 60; c = cd[min(len(cd) - 1, int(u * 30))]; stop = t_in <= u < t_out; g0 = f(u) / 2
    for who, x, h, ft, dl, n in (("woman", 845, 690, 1478, .05, 5 * math.sin(max(0, u - 1.2) * 13) * (1.2 < u < 1.7)), ("man", 610, 650, 1500, 0, 5 * l - 3)):
        w = WALK[who]; s = h / w["body"]; v = u - dl; gone = -f(v); still = None; base_ = w["prog"][1] * s; im = walk(im, who, base_ + gone + 40 * w["step"] * s, x - (w["body"] * 0) + 0 + 40 * w["step"] * s + (w["heel"] - w["prog"][1] * 0 - 147) * s * 0 + PX[who], h, ft, head=n if stop else 0, mouth=c if who == "man" and c else None, still=still)
    s0 = SAY["passer"][1]
    if u < s0 - .07 or u >= t_out: return im
    pin = (22 + g0, 486, 258 + g0, 573); return bubble(im, "5.4 %02d" % d, lambda k: (speech.TOP_FIRST.__setitem__(0, False), speech.draw(k, "Did you hear about UptimeZ?", (302 + g0, 512, 30), (284 + g0, 530), others=[(350, 337, 46), (402 + g0, 492, 34)], avoid=[(48, 96, 286, 185), speech_gate.RAIL], aim=(277 + g0, 529), pin=pin))[1], [(302 + g0, 512, 30), (350, 337, 46), (402 + g0, 492, 34)], aim=(277 + g0, 529), avoid=[(48, 96, 286, 185)])
PX = dict(man=0, woman=0)


# ---------------------------------------------------------------- the office
@once
def door(): c = DR.load_clean(); return DR.erase_tail(DR.load(), c), c
def d6_1(u, d): img, c = door(); v = keys(u, (0, 0), (.10, .0), (.80, 1.0)); return cam(DR.frame(min(.995, v ** 1.25), img, c), 1 + .05 * eio(u), 560, 1180)
@once
def office():
    im = G62(); hs = cv2.cvtColor(im, cv2.COLOR_BGR2HSV); don = poly([(735, 1300), (735, 1060), (750, 1010), (840, 1005), (905, 1050), (905, 1270), (925, 1330), (905, 1470), (890, 1770), (690, 1790), (700, 1500), (640, 1400), (630, 1290), (690, 1270)], 9); return im, don
@once
def G62(): return curl(OT.frame(), 776, 1078, .66)
def d6_2(u, d):
    """Ruby and Don talk on the TV; the Client does not take his eyes off it; Don winds the contract in"""
    im, don = office(); out = im.copy(); a = math.sin(2 * math.pi * 2.0 * u); b = math.sin(2 * math.pi * 1.5 * u + 1)
    tv1 = poly([(200, 300), (430, 280), (430, 590), (200, 590)], 14); tv2 = poly([(470, 300), (700, 290), (700, 590), (470, 590)], 14); out = bend(out, tv1, 330, 600, 1.8 * a, 0, 3 * b); out = bend(out, tv2, 590, 600, 2.6 * b, 0, 5 * a)
    hd = ss((1010 - YY) / 40) * ss((XX - 400) / 60) * ss((660 - XX) / 40) * ss((YY - 780) / 30); out = bend(out, hd * 1., 520, 1010, keys(u, (0, 0), (.5, -2.4), (.9, -2.4), (1.3, .6)), 0, keys(u, (.4, 0), (.55, -5), (1.0, 0)))
    w = don * ss((1700 - YY) / 330); k = math.sin(2 * math.pi * 2.6 * u); out = cv2.remap(out, (XX - w * 5 * k).astype(np.float32), (YY + w * 7 * abs(k)).astype(np.float32), cv2.INTER_LINEAR)
    fl = ss((YY - 1690) / 40) * ss((XX - 730) / 80) * ss((1850 - YY) / 40); out = cv2.remap(out, (XX + fl * 0).astype(np.float32), (YY + fl * 12 * np.sin(XX / 58. + u * 13)).astype(np.float32), cv2.INTER_LINEAR); return cam(out, 1 + .06 * eio(u / 1.5), 520, 880)
@once
def hand71():
    A = cv2.resize(cv2.imread(os.path.join(S2, "runway/reusable/sign-and-pen/p10_first.jpg")), (W, H), interpolation=cv2.INTER_CUBIC); B = rd("office/48_take1.jpg"); z = poly([(395, 1085), (420, 1040), (560, 1020), (640, 985), (790, 975), (815, 1040), (812, 1110), (780, 1142), (700, 1152), (625, 1146), (600, 1160), (560, 1185), (470, 1185), (430, 1120)]); m = diffmask(B, A, 24, z, 5, 9); rest = under(B, A, np.where(XX < 648, m, 0)); r = m.copy(); bgm = cv2.dilate((m > .02).astype(np.uint8), np.ones((5, 5), np.uint8))
    bg = B.copy(); q = (cv2.dilate((np.maximum(z, np.maximum(poly([(372, 1062), (480, 1050), (480, 1192), (372, 1192)]), poly([(560, 1090), (656, 1090), (656, 1165), (560, 1195)]))) > .02).astype(np.uint8), np.ones((9, 9), np.uint8)) > 0) & (XX < 656); bg[q] = A[q]; s, c = surf(); c.move_to(652, 1060); c.line_to(800, 1050); c.line_to(800, 1108); c.line_to(764, 1146); c.line_to(652, 1148); c.close_path(); w_ = B[1150, 690]; c.set_source_rgb(*[float(v) / 255 for v in w_[::-1]]); c.fill(); c.move_to(652, 985); c.line_to(712, 975); c.line_to(706, 1058); c.line_to(660, 1062); c.close_path(); w_ = B[960, 700]; c.set_source_rgb(*[float(v) / 255 for v in w_[::-1]]); c.fill(); bg = over(bg, s); return A, B, bg, layer(B, m)
def d7_1(u, d):
    """the near hand leaves the armrest, finds the pen blind"""
    A, B, bg, arm = hand71()
    if u < .54: im = A.copy(); im = bend(im, poly([(640, 1010), (800, 1010), (810, 1260), (640, 1260)], 8) * 1., 720, 1030, 0, 0, -10 * eio((u - .36) / .16))
    elif u < 1.0: im = comp(bg, arm, rot(770, 1075, keys(u, (.54, -44), (.72, -8), (.80, 7), (.90, 0)), keys(u, (.54, .86), (.74, 1.02), (.9, 1))))
    else: im = B.copy()
    pen = poly([(380, 1080), (620, 1180), (900, 1500), (900, 1700), (640, 1500), (520, 1330), (390, 1170)], 12) if u < .8 else None
    if pen is not None: im = bend(im, pen * ss((YY - 1050) / 40), 640, 1300, 2.2 * math.sin(u * 11), 0, 0)
    hd = ss((835 - YY) / 60) * ss((XX - 190) / 40) * ss((600 - XX) / 30); im = bend(im, hd, 420, 830, keys(u, (0, 0), (.3, -2.2), (.7, -2.2), (1.05, 1.6), (1.5, 0)), 0, keys(u, (.9, 0), (1.05, -6), (1.25, 0))); z = 1.32; im = cv2.warpAffine(im, M71, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    return blink71(im, u)
M71 = np.float32([[CM.ZOOM, 0, 0], [0, CM.ZOOM, CM.AY * 2 * (1 - CM.ZOOM)]])
def blink71(im, u): return im
def d7_3(u, d):
    hit = .40; v = u - hit; im = N.s73(False).copy(); down = {0: .90, 1: .92, 2: 1.03}.get(round(v * 15), 1.) if v >= 0 else 1.
    if down != 1.: y0, y1, x0, x1 = 820, 1052, 168, 832; q = im[y0:y1, x0:x1].copy(); pc = im[800, 300].tolist(); im[y0:y1, x0:x1] = pc; w, h = int((x1 - x0) * (1 + (down - 1) * .4)), int((y1 - y0) * down); q = cv2.resize(q, (w, h), interpolation=cv2.INTER_AREA); q = np.where((np.abs(q.astype(int) - pc).max(2) > 14)[..., None], q * (.82 if down < 1 else 1.), q).astype(np.uint8); a, b = y1 - h if down < 1 else y1 - h, (x0 + x1 - w) // 2; im[a:a + h, b:b + w] = q
    if v >= .13:
        s, c = surf(); k = min(1, (v - .13) / .16); r = 40 + 420 * k; c.set_source_rgba(.10, .62, .38, .55 * (1 - k)); c.set_line_width(16 * (1 - k) + 1); F.U.rr(c, 180 - 60 * k, 830 - 60 * k, 640 + 120 * k, 210 + 120 * k, 50); c.stroke(); im = over(im, s)
    k = 1 - eio(u / hit) if v < 0 else max(0, (v - .27) / .3) ** 1.6 * .8; pr = 8 if 0 <= v < .13 else 0; ant = -26 * math.sin(math.pi * np.clip((u - .20) / .16, 0, 1)); im = V.don_press(im, 640 + 460 * k, 1000 + 560 * k + pr + ant, -.45, 1.75); return cam(im, 1 + .03 * eio(u), 500, 900)
def d8_2(u, d):
    hit = .40; v = u - hit; a, b = N.s82(0), N.s82(1); im = a.copy(); s = 0
    if v >= 0:
        q = round(v * 15); f = {0: .5, 1: 1.14}.get(q, 1.); y0, y1, x0, x1 = 560, 930, 330, 710; bg = np.median(a[545:556, 330:710].reshape(-1, 3), 0); im[y0:y1, x0:x1] = bg; src = b[y0:y1, x0:x1]; h = int((y1 - y0) * f); r = cv2.resize(src, (x1 - x0, h), interpolation=cv2.INTER_AREA); oy = y0 + (y1 - y0 - h) // 2; oy = max(540, oy); im[oy:oy + h, x0:x1] = r[:max(0, H - oy)]
        m = np.zeros((H, W), np.float32); cv2.circle(m, (262, 1110), 60, 1, -1, cv2.LINE_AA); z = {0: 1.55, 1: .92, 2: 1.05}.get(q, 1.); im = comp(im, layer(b, m), rot(262, 1110, {0: -14}.get(q, 0), z)); s = {0: 12, 1: -7, 2: 3}.get(q, 0)
        if q < 3: S_, c = surf(); [(c.move_to(262 + (82 + 14 * q) * math.cos(t), 1110 + (82 + 14 * q) * math.sin(t)), c.line_to(262 + (106 + 26 * q) * math.cos(t), 1110 + (106 + 26 * q) * math.sin(t))) for t in np.arange(.3, 6.3, .785)]; c.set_source_rgb(.82, .56, .06); c.set_line_width(9); c.set_line_cap(1); c.stroke(); im = over(im, S_)
    else:
        q = 0; s = 0; im = bend(im, np.ones((H, W), np.float32), 520, 300, 1.4 * math.exp(-u * 7) * math.cos(u * 26))
    k = 1 - eio(u / hit) if v < 0 else max(0, (v - .14) / .46) ** 1.5 * 1.05; im = V.don_press(im, 286 + 560 * k, 1128 + 520 * k + (10 if 0 <= v < .1 else 0) - 26 * math.sin(math.pi * np.clip((u - .20) / .16, 0, 1)), -.45, 1.75)      # his finger sets the tick (30 Dec)
    return cam(im, 1 + .04 * eio(u), 520, 900, 0, s)
def d10_1(u, d):
    """she comes back, he waves with everything he has; the wave slows, stops, falls"""
    im = benny43()[0].copy(); amp = keys(u, (0, 17), (.95, 17), (1.25, 6), (1.38, 0)); ph = 2 * math.pi * 2.3 * u if u < .95 else 2 * math.pi * (2.3 * .95 + 1.3 * (u - .95))
    if u < 1.42: im = wave(im, amp * math.sin(ph) - keys(u, (1.2, 0), (1.4, 10)), dy=-10 * abs(math.sin(ph / 2)) * (u < .95), head=keys(u, (0, 3), (1.0, -5)))
    elif u < 1.55: im = benny(im, "small", cx=664, top=739, capw=144, deg=-5, dy=8)
    else: im = sad(im, rotd=keys(u, (1.55, 0), (1.8, -4)), drop=keys(u, (1.55, -4), (1.78, 11)))
    return walk(N.stuck(SX.lift(im), True), "zoe", 525 * u + 60, 960, 660, 1480, cup=True)


DRAW = {"1.1": d1_1, "1.2": d1_2, "1.3": d1_3, "2.1": d2_1, "4.1": d4_1, "4.2": d4_2, "4.3": d4_3, "4.4": d4_4, "5.1": d5_1, "5.1s": d5_1s, "5.2": d5_2, "5.3": d5_3, "5.4": d5_4, "6.1": d6_1, "6.2": d6_2, "7.1": d7_1, "7.2": d7_2, "7.3": d7_3, "8.2": d8_2, "10.1": d10_1, "10.2": d10_2}
def main():
    out = sys.argv[1]; os.makedirs(out, exist_ok=True); names = sys.argv[2:] or list(DRAW)
    if names == ["list"]:
        with open(os.path.join(out, "list.txt"), "w") as f:
            for i in range(840): n, t = [(n, t) for n, t in CUTS[:-1] if i >= round(t * 30)][-1]; f.write("file '%s_%02d.png'\nduration 0.0333333333\n" % (n, (i - round(t * 30)) // 2))
        return
    step = int(os.environ.get("E04_STEP", 1))
    for n in names:
        for d in range(0, ND[n], step): im = DRAW[n](d / 15., d); assert im.shape == (H, W, 3), (n, d, im.shape); cv2.imwrite(os.path.join(out, "%s_%02d.png" % (n, d)), im, [cv2.IMWRITE_PNG_COMPRESSION, 2])
        g = [x for x in GATE if x[0].startswith(n)]; print(n, ND[n], "drawings", "gate %d ok %d" % (len(g), sum(not x[2] for x in g)) if g else "", [x for x in g if x[2]][:4], flush=True)
    if GATE: json.dump(GATE, open(os.path.join(out, "gate_%s.json" % names[0]), "w"))


if __name__ == "__main__": main()
