"""Ruby TV 2, How to Be a Politician's Wife: first moving version (24 Dec).
Mouths: her own lips (wom_cain_suzan_lips.talk) where they are drawn closed; the drawn open mouths are squeezed and opened, never replaced. Timing from Kokoro's phonemes (e02_lips), 12 drawings a second, 2 frames ahead.
python3 film.py <season-2> <uptimez repo> <tmp> [stills t1 t2 ...]"""
import sys, os, json, math, subprocess, wave
from paths import *
sys.path[:0] = [WOM_]
import cv2, numpy as np, soundfile as sf, scipy.signal as sg
import suzan_board_v4 as S
from suzan_board_v4 import *
import wom_cain_suzan_lips as SL
FPS = 30; D = WORK
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); ss = lambda q: q * q * (3 - 2 * q); st = lambda a, b, v: ss(np.clip((v - a) / (b - a), 0, 1)); clip01 = lambda q: min(1., max(0., q)); sm = lambda q: ss(clip01(q))

# ---------------------------------------------------------------- lips
MAP = {"a": "A", "æ": "A", "ɐ": "A", "ɑ": "A", "ʌ": "A", "ə": "C", "ɛ": "E", "e": "E", "ɪ": "E", "i": "E", "ɜ": "E", "o": "O", "ɔ": "O", "u": "U", "ʊ": "U", "w": "U", "ɹ": "U", "p": "M", "b": "M", "m": "M", "f": "F", "v": "F", "A": "E", "I": "A", "W": "A", "O": "O", "Y": "O"}
VOW = set("aæɐɑʌəɛeɪiɜoɔuʊAIWOY"); SKIP = set("ˈˌ.?!, —…"); TAKES = json.load(open(VOX + 'takes.json')); _T = []
def phones(text):
    if not _T:
        from kokoro_onnx.tokenizer import Tokenizer; _T.append(Tokenizer())
    out = []
    for ch in _T[0].phonemize(text, 'en-us'):
        if ch == 'ː' and out: out[-1][1] += 1.
        elif ch not in SKIP: out.append([MAP.get(ch, 'C'), 2.2 if ch in VOW else 1.3 if MAP.get(ch) == 'M' else 1.])
    return out
class Line:
    def __init__(s, k, start):
        a, sr = sf.read(VOX + '%s.wav' % k); s.k, s.a, s.sr, s.t0 = k, a, sr, start; s.end = start + len(a) / sr; h = sr // 100; e = np.array([np.sqrt((a[i:i + h] ** 2).mean()) for i in range(0, len(a) - h, h)]); s.e = e / e.max(); v = np.nonzero(s.e > .07)[0]; T = TAKES[k]['text']; parts = [T] if k != 'r1' else ["Rule one.", "Smile."]; spans = [(v[0], v[-1] + 1)]
        if len(parts) > 1: i = int(np.argmin(s.e[len(s.e) // 3:2 * len(s.e) // 3])) + len(s.e) // 3; spans = [(v[0], i - 1), (i + 2, v[-1] + 1)]
        s.seq = []
        for (p, q), t in zip(spans, parts):
            ph = phones(t); tot = sum(w for _, w in ph); b, acc = [], 0.
            for c, w in ph: b.append((acc / tot, (acc + w) / tot, c)); acc += w
            n = max(1, round((q - p) / 100 * 12)); o = [next(c for x, y, c in b if x <= (i + .5) / n < y + 1e-9) for i in range(n)]
            for x, y, c in b:
                if c in 'MF':
                    i = min(n - 1, int((x + y) / 2 * n))
                    if c not in o[max(0, i - 1):i + 2]: o[i] = c
            d = (q - p) / 100 / n; s.seq += [(start + p / 100 - 2 / FPS + i * d, start + p / 100 - 2 / FPS + (i + 1) * d, c) for i, c in enumerate(o)]
    def at(s, t):
        for a, b, c in s.seq:
            if a <= t < b: i = max(0, int((a + 2 / FPS - s.t0) * 100)); return c, .74 + .5 * float(s.e[i:i + 8].mean() if i < len(s.e) else 0)
        return '', 1.

# ---------------------------------------------------------------- warps
class Warp:
    """output -> source maps, built up from small moves."""
    def __init__(s): s.x, s.y = xx.copy(), yy.copy()
    def shift(s, dx, dy, w=1.): s.x -= dx * w; s.y -= dy * w; return s
    def turn(s, a, px, py, w): s.x += a * (yy - py) * w; s.y -= a * (xx - px) * w; return s
    def squeeze(s, cx, top, bot, hw, k, wide=1., anchor=0., give=.9, taper=0.):
        """the drawing between top and bot gets k times as tall; anchor 0 holds the top, 1 the bottom, .5 the middle. The skin around gives way."""
        h = bot - top; ay = top + h * anchor; x0, x1, y0, y1 = int(max(0, cx - hw * 1.6)), int(min(W, cx + hw * 1.6)), int(max(0, top - h * give)), int(min(H, bot + h * (give + max(0, k - 1)))); X, Y = xx[y0:y1, x0:x1], yy[y0:y1, x0:x1]; hy = hw * (1 - taper * np.clip((Y - top) / (h * (1 + give)), 0, 1)); wx = 1 - ss(np.clip((np.abs(X - cx) - hy) / (hy * (.28 if taper else .55)), 0, 1)); u = Y - ay; up, dn = (ay - top), (bot - ay); src = u / k
        a, b = dn * k, dn + h * give; src = np.where(u > a, dn + (u - a) * (b - dn) / max(1e-3, b - a), src); a, b = up * k, up + h * give; src = np.where(-u > a, -(up + (-u - a) * (b - up) / max(1e-3, b - a)), src); s.y[y0:y1, x0:x1] += (src - u) * wx
        if wide != 1: wy = np.exp(-((Y - (top + bot) / 2) / (h * .9)) ** 2); s.x[y0:y1, x0:x1] += (X - cx) * (1 / wide - 1) * wx * wy
        return s
    def do(s, im, border=cv2.BORDER_REPLICATE): return cv2.remap(im, s.x, s.y, cv2.INTER_LINEAR, borderMode=border)
def shut(im, eyes, a, b, lw, skin_at):
    """the eye painted shut: her skin over it, the lash line and three lashes. eyes: centres; a, b: half width, half height."""
    x, y = skin_at; sk = np.median(im[y - 6:y + 7, x - 8:x + 9, :3].reshape(-1, 3), 0)[::-1] / 255.; o = np.ascontiguousarray(im[..., :3])
    def f(c):
        c.set_line_cap(1)
        for i, (ex, ey) in enumerate(eyes):
            c.save(); c.translate(ex, ey); c.scale(a * 1.16, b * 1.14); c.arc(0, 0, 1, 0, 7); c.restore(); c.set_source_rgb(*sk); c.fill(); c.save(); c.translate(ex, ey - b * .1); c.scale(a, b * .62); c.arc(0, 0, 1, .18, math.pi - .18); c.restore(); c.set_source_rgb(*INK); c.set_line_width(lw); c.stroke()
            d = -1 if i == 0 else 1
            for q in (.30, .62, .95): px, py = ex + d * a * math.cos(q), ey - b * .1 + b * .62 * math.sin(q); c.move_to(px, py); c.line_to(px + d * a * .2, py + b * .2); c.set_line_width(lw * .8); c.stroke()
    q = ink(o, f)[..., :3]; return np.dstack([q, im[..., 3]]) if im.shape[2] == 4 else q
class Mouth:
    """a drawn open mouth as its own piece: lifted out, the skin filled in behind, put back taller or flatter from its upper lip."""
    def __init__(s, im, box, skin_at, tol=30):
        x0, y0, x1, y1 = s.box = box; p = np.ascontiguousarray(im[y0:y1, x0:x1, :3]); sx, sy = skin_at; sk = np.median(im[sy - 5:sy + 6, sx - 8:sx + 9, :3].reshape(-1, 3), 0); m = (np.abs(p.astype(int) - sk).max(2) > tol).astype(np.uint8); m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8)); n, l, q, _ = cv2.connectedComponentsWithStats(m); m = (l == 1 + q[1:, 4].argmax()).astype(np.uint8); c, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); m = np.zeros_like(m); cv2.drawContours(m, c, -1, 255, -1); m = cv2.dilate(m, np.ones((3, 3), np.uint8)); s.m, s.p = m, p
        ys, xs = np.nonzero(m); s.top, s.bot, s.cx = ys.min(), ys.max(), (xs.min() + xs.max()) / 2; z = 3 if p.shape[1] > 150 else 1; b = cv2.inpaint(cv2.resize(p, None, fx=1 / z, fy=1 / z, interpolation=cv2.INTER_AREA), cv2.dilate(cv2.resize(m, (round(p.shape[1] / z), round(p.shape[0] / z))), np.ones((5, 5), np.uint8)), 4, cv2.INPAINT_TELEA); b = cv2.GaussianBlur(cv2.resize(b, (p.shape[1], p.shape[0]), interpolation=cv2.INTER_CUBIC), (0, 0), 2); w = cv2.GaussianBlur(cv2.dilate(m, np.ones((5, 5), np.uint8)), (5, 5), 0)[..., None] / 255.; s.bare = p * (1 - w) + b * w
    def set(s, im, k, wide=1.):
        if abs(k - 1) < .02 and abs(wide - 1) < .02: return im
        h, w = s.m.shape; an = s.top + (s.bot - s.top) * .10; M = np.float32([[wide, 0, s.cx * (1 - wide)], [0, k, an * (1 - k)]]); a = cv2.warpAffine(cv2.GaussianBlur(s.m, (3, 3), 0), M, (w, h), flags=cv2.INTER_LINEAR)[..., None] / 255.; q = cv2.warpAffine(s.p, M, (w, h), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); o = im.copy(); x0, y0, x1, y1 = s.box; o[y0:y1, x0:x1, :3] = np.clip(s.bare * (1 - a) + q * a, 0, 255).astype(np.uint8); return o
gauss = lambda cx, cy, a, b: np.exp(-(((xx - cx) / a) ** 2 + ((yy - cy) / b) ** 2) / 2)
def lid(t, *at):
    """1 open .. .1 shut; a blink of 6 frames starting at each time."""
    k = 1.
    for a in at:
        j = (t - a) * FPS
        if 0 <= j < 6: k = min(k, (.55, .12, .1, .1, .45, .8)[int(j)])
    return k
OPEN = {'A': (1., 1.), 'E': (.72, 1.04), 'O': (.86, .82), 'U': (.5, .72), 'C': (.5, 1.), 'F': (.34, 1.), 'M': (.14, .97), '': (1., 1.)}

# ---------------------------------------------------------------- Suzan close up
import suzan_board_v4
_a = S.FULL[..., 3]; _c, _ = cv2.findContours((_a[:1400] > 60).astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); _f = np.zeros_like(_a); cv2.drawContours(_f, _c, -1, 255, -1); _f[1290:] = 0; S.FULL[..., 3] = np.maximum(_a, _f)      # no holes in the whites of the tired eyes
def figure(n):
    x = 30 + 418 * n; f = key(FACE[945:1416, x:x + 418], 14).copy(); hole = f[..., 3].copy(); cc, _ = cv2.findContours((hole > 60).astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); cv2.drawContours(hole, cc, -1, 255, -1); f[..., 3] = cv2.erode(hole, np.ones((3, 3), np.uint8)); lay = S.FULL.copy()
    if n != 3:
        c = np.zeros((H, W, 4), np.uint8); z = cv2.resize(f, None, fx=2.6, fy=2.6, interpolation=cv2.INTER_CUBIC); x0 = int(540 - z.shape[1] / 2); c[150:150 + z.shape[0], x0:x0 + z.shape[1]] = z; c[S.CUT + 1:, :, 3] = 0; lay[:S.CUT, :, 3] = 0; a = lay[..., 3:] / 255.; lay = np.dstack([(c[..., :3] * (1 - a) + lay[..., :3] * a).astype(np.uint8), np.maximum(c[..., 3], lay[..., 3])])
    k = 3.15 / 2.6; return cv2.warpAffine(lay, np.float32([[k, 0, 540 * (1 - k)], [0, k, 250 - 150 * k]]), (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
FIG = [figure(n) for n in range(5)]
EYE = {0: [(388, 865), (688, 865)], 1: [(388, 865), (688, 865)], 2: [(388, 865), (688, 865)], 3: [(383, 886), (691, 886)], 4: [(388, 890), (698, 890)]}; EH = {0: 66, 1: 66, 2: 66, 3: 40, 4: 42}
MOUTH = {0: (538, 1066, 1206, 172), 1: (538, 1066, 1236, 172), 2: (540, 1062, 1178, 142)}
SEAM = {3: ([(438, 1161), (470, 1142), (502, 1131), (540, 1132), (574, 1130), (608, 1141), (640, 1161)], 44, 6.), 4: ([(412, 1103), (440, 1119), (480, 1130), (530, 1132), (580, 1125), (630, 1105), (684, 1070)], 40, 6.)}
RING = [(238, 1090), (840, 1090)]
LIPS = {1: Mouth(FIG[1], (350, 1050, 728, 1262), (540, 985)), 2: Mouth(FIG[2], (395, 1045, 690, 1200), (540, 985))}
W_BODY = 1 - st(1250, 1900, yy); W_HEAD = 1 - st(1270, 1420, yy); W_HAIR = st(150, 380, np.abs(xx - 540)) * st(950, 1300, yy) * (1 - st(1500, 1680, yy)); W_RING = [gauss(x, y + 62, 52, 66) * st(y - 14, y + 40, yy) for x, y in RING]


def suzan(n, t, line=None, tt=0., on=True, nod=0., tilt=0., swing=0., breath=0., eyes=1., push=1., drop=0.):
    f = FIG[n]; code, jaw = line.at(tt) if line else ('', 1.)
    if n in SEAM and code and code != 'M':
        s, low, lw = SEAM[n]; r = SL.talk(f, s, code, low, jaw * (1.05 if n == 3 else 1.), lw); f = np.dstack([r[..., :3], f[..., 3]])
    if eyes < .3: f = shut(f, EYE[n], 88, EH[n] - 4, 9, (540, 860)); eyes = 1.
    w = Warp(); w.shift(0, -5 * breath + drop, W_BODY); w.shift(0, nod, W_HEAD); w.turn(math.radians(tilt), 540, 1330, W_HEAD); w.shift(-tilt * 2.2 - swing * .25, 0, W_HAIR)
    for i, g in enumerate(W_RING): w.shift(swing, -abs(swing) * .16, g)
    if eyes < 1:
        for x, y in EYE[n]: w.squeeze(x, y - EH[n] - 8, y + EH[n], 112, eyes, anchor=.62, give=.22)
    if n in LIPS and line:
        k, wd = OPEN[code]
        if n == 2: k = {'A': 1.10, 'E': 1.0, 'O': .95, 'U': .82, 'C': .9, 'F': .8, 'M': .66, '': 1.}[code]; wd = {'O': .92, 'U': .86}.get(code, 1.)
        elif code: k = max(.2, k * (.72 + .33 * jaw))
        f = LIPS[n].set(f, k, wd)
    q = w.do(f); a = q[..., 3]; a = cv2.merge([a] * 3); im = cv2.add(cv2.multiply(q[..., :3], a, scale=1 / 255), cv2.multiply(BG, 255 - a, scale=1 / 255)); return cam(im, push, 540, 900)


def cam(im, z=1., px=540, py=900, dx=0, dy=0): return im if z == 1 and not dx and not dy else cv2.warpAffine(im, np.float32([[z, 0, px * (1 - z) + dx], [0, z, py * (1 - z) + dy]]), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
spring = lambda t, hz=2.6, d=4.: math.exp(-d * t) * math.sin(2 * math.pi * hz * t) if t >= 0 else 0.

# ---------------------------------------------------------------- Ruby
R05 = cv2.warpAffine(X.lib('R05'), np.float32([[1, 0, 0], [0, 1, 236]]), (W, H), borderMode=cv2.BORDER_REPLICATE); G_HEAD = st(-40, 60, 700 - np.abs(xx - 440) * 1.2) * 0 + gauss(440, 560, 300, 300)
LIP_R, LIP_S = Mouth(R05, (335, 742, 590, 862), (330, 740)), Mouth(sofa, (250, 868, 358, 926), (262, 860))
def ruby(t, line, tt):
    code, jaw = line.at(tt); R_ = R05; w = Warp(); talkw = 1 if code else 0; w.shift(0, 6 * spring(t, 2.2, 3) + 7 * spring(t - .42, 2.6, 6), G_HEAD); w.turn(math.radians(2.4 * spring(t, 1.4, 2.2) + 1.6 * sm((t - .3) / .5)), 440, 900, G_HEAD); w.turn(math.radians(7 * math.sin(t * 8) * math.exp(-t * 1.4)), 800, 1150, gauss(810, 930, 80, 130)); w.shift(9 * spring(t, 2.4, 2.5), 0, gauss(735, 780, 30, 70))
    k, wd = OPEN[code]; R_ = LIP_R.set(R05, max(.22, k) if code else .62, wd); e = lid(t, .02)
    if e < .3: R_ = shut(R_, [(380, 632), (550, 632)], 58, 42, 8, (440, 560))
    elif e < 1: [w.squeeze(x, 580, 682, 84, e, anchor=.6, give=.2) for x in (378, 552)]
    return cam(w.do(R_), 1 + .05 * sm(t / 1.2), 460, 760)
def two(t, line, tt):
    code, jaw = line.at(tt); P = sofa; w = Warp(); g = gauss(255, 830, 120, 110); w.shift(0, 5 * spring(t - .1, 2.4, 5) + 5 * spring(t - 1.2, 2.4, 5), g); w.turn(math.radians(-1.8 * sm((t - .1) / .18) + 3.8 * sm((t - 1.2) / .2)), 300, 960, g); w.turn(math.radians(-2.2 * sm((t - .9) / .4)), 810, 960, gauss(820, 820, 120, 100)); w.shift(4 * spring(t - .1, 2.4, 2.5) - 5 * spring(t - 1.2, 2.4, 2.5), 0, gauss(393, 890, 9, 22))
    k, wd = OPEN[code]; P = LIP_S.set(sofa, max(.3, k) if code else 1., wd)
    for x, a in ((267, 1.45), (344, 1.45)):
        e = lid(t, a)
        if e < .3: P = shut(P, [(267, 820), (344, 820)], 25, 14, 3.4, (305, 800)) if x == 267 else P
        elif e < 1: w.squeeze(x, 803, 838, 34, e, anchor=.6, give=.3)
    for x in (741, 807):
        e = lid(t, .75, 1.95)
        if e < .3: P = shut(P, [(743, 823), (807, 823)], 20, 17, 3.4, (775, 800)) if x == 741 else P
        elif e < 1: w.squeeze(x, 803, 846, 28, e, anchor=.6, give=.3)
    im = w.do(P); im[1650:] = (36, 13, 173); return cam(im, 1.07 + .03 * t / 2.3, 900, 960, -14, -190)

# ---------------------------------------------------------------- rule two, rule three
_s = cain("turn_04"); MIKE_ = put(np.dstack([np.full((H, W, 3), (214, 205, 236), np.uint8)]), _s, 3.7, 500, 470)
_m = (MIKE_.min(2) > 232); _m[:1480] = False; _m[:, 330:660] = False; _m = cv2.dilate(_m.astype(np.uint8), np.ones((5, 5), np.uint8)); MIKE = MIKE_.copy(); MIKE[_m > 0] = (214, 205, 236)
def _finger():
    """Benny's own pointing hand (bodies_v2 cell 2). The tip touches the cell's border there, so the ground is poured in from above and below only and the tip is closed round."""
    q = cv2.imread(CH + "new_faces_library/bodies_v2/benny_01-08.jpg")[340:480, 651:800]; k = 3.4; q = cv2.resize(q, None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC); h, w = q.shape[:2]; m = np.zeros((h + 2, w + 2), np.uint8); g = q.copy()
    for p in [(x, y) for x in range(4, w - 4, 7) for y in (2, h - 3)]:
        if m[p[1] + 1, p[0] + 1] == 0: cv2.floodFill(g, m, p, 0, (16,) * 3, (16,) * 3, 4 | cv2.FLOODFILL_MASK_ONLY | cv2.FLOODFILL_FIXED_RANGE | (255 << 8))
    a = 255 - m[1:-1, 1:-1]; n, l, z, _ = cv2.connectedComponentsWithStats((a > 0).astype(np.uint8)); a = np.where(l == 1 + z[1:, 4].argmax(), 255, 0).astype(np.uint8); a = cv2.erode(a, np.ones((3, 3), np.uint8)); ys = np.nonzero(a[:, 16])[0]; y0, y1 = ys.min(), ys.max(); r = (y1 - y0) / 2; cy = (y0 + y1) / 2; e = int(r * .95)
    sk = np.median(q[int(cy - 6):int(cy + 7), 30:60].reshape(-1, 3), 0); X_, Y_ = np.meshgrid(np.arange(w), np.arange(h)); out = (X_ < e) & (((X_ - e) / e) ** 2 + ((Y_ - cy) / r) ** 2 > 1); band = (X_ < e) & ~out; a[out] = 0; f = np.dstack([q, a]); ln = 9.; edge_ = band & (((X_ - e) / max(1, e - ln)) ** 2 + ((Y_ - cy) / (r - ln)) ** 2 > 1); f[band & ~edge_, :3] = sk; f[edge_, :3] = (26, 26, 38); f[band, 3] = 255; f[..., 3] = cv2.GaussianBlur(f[..., 3], (3, 3), 0)
    pad = np.zeros((H, W + 600, 4), np.uint8); x0, y = 780, int(690 - cy); pad[y:y + h, x0:x0 + w] = f; pad[y:y + h, x0 + w - 4:] = f[:, w - 8:w - 7]; return pad
FINGER = _finger(); rg = np.random.default_rng(5); CRUMB = [dict(x=rg.uniform(170, 880), v=rg.uniform(-240, 60), u=rg.uniform(-120, 120), s=rg.uniform(12, 30) if i % 5 else rg.uniform(44, 60), d=rg.uniform(0, .22), r=rg.uniform(0, 6), w=rg.uniform(-7, 7), k=rg.uniform(.75, 1.1, 7)) for i in range(26)]
TOK = 1.72
_h = cv2.cvtColor(MIKE, cv2.COLOR_BGR2HSV); HAIRM = ((_h[..., 1] < 60) & (_h[..., 2] > 150)).astype(np.uint8); HAIRM[900:] = 0; HAIRM[np.abs(MIKE.astype(int) - (214, 205, 236)).max(2) < 14] = 0; HAIRM = cv2.GaussianBlur(cv2.morphologyEx(HAIRM, cv2.MORPH_OPEN, np.ones((9, 9), np.uint8)) * 255, (7, 7), 0).astype(np.float32) / 255
def glint(t):
    """a shine runs over the lacquered hair."""
    if not .0 < t < .75: return MIKE
    p = 80 + 1500 * t; b = np.clip(1 - np.abs(xx + .45 * (yy - 600) - p) / 46, 0, 1) * .85 + np.clip(1 - np.abs(xx + .45 * (yy - 600) - p + 95) / 16, 0, 1) * .7; a = (np.clip(b, 0, 1) * HAIRM)[..., None]; return (MIKE * (1 - a) + 255 * a).astype(np.uint8)
def hair(t):
    """a finger comes in, touches: TOK. The hair does not give, the plaster does."""
    peek = 190 * sm((t - .18) / .2) * (1 - sm((t - .78) / .14)) + 9 * math.sin((t - .38) * 26) * sm((t - .38) / .05) * (1 - sm((t - .62) / .1))      # it peeks in, trembles, loses its nerve
    x = 370 - peek * 1.2 if t < 1.1 else 370 * (1 - sm((t - 1.1) / (TOK - 1.1))) if t < TOK else (10 * math.exp(-(t - TOK) * 9) if t < TOK + .25 else 420 * sm((t - TOK - .25) / .28)); u = t - TOK; w = Warp(); look = sm((t - .3) / .1) * (1 - sm((t - .95) / .1)) + sm((t - 1.22) / .16) * (1 - sm((u - .3) / .2))
    if u >= 0: w.turn(math.radians(-2.6 * spring(u, 7, 7)), 480, 1230, 1 - st(1180, 1330, yy)); w.shift(0, 8 * math.exp(-u * 8) * math.cos(u * 40), 1 - st(1180, 1330, yy))
    w.turn(math.radians(-1.7 * look), 500, 1230, (1 - st(1180, 1330, yy)) * (t < TOK)); w.shift(13 * look, -3 * look, gauss(392, 965, 24, 20) + gauss(590, 965, 24, 20)); e = min(lid(t, 1.02), lid(t, TOK + .02), lid(t, TOK + .75))
    G_ = glint(t)
    if e < .3: G_ = shut(G_, [(392, 968), (590, 968)], 52, 30, 7, (492, 915))
    elif e < 1: [w.squeeze(x_, 940, 1004, 62, e, anchor=.6, give=.15) for x_ in (392, 590)]
    w.squeeze(495, 1110, 1190, 110, 1 + .1 * math.sin(t * 24) * (.4 + look), anchor=.5, give=.4); im = w.do(G_); f = cv2.warpAffine(FINGER, np.float32([[1, 0, x], [0, 1, 0]]), (W, H)); a = f[..., 3:] / 255.; im = (im * (1 - a) + f[..., :3] * a).astype(np.uint8)
    if u >= 0:
        def d(c):
            for i, (x_, y_, r) in enumerate(((770, 720, 60), (690, 800, 44), (850, 800, 40), (230, 800, 46), (520, 520, 50))):
                q = min(1, u / .5); c.arc(x_ + (x_ - 500) * .25 * q, y_ + 60 * q * q, r * (.5 + 1.1 * q), 0, 7); c.set_source_rgba(.95, .93, .89, .85 * (1 - q) ** .7); c.fill()
            for p in CRUMB:
                v = u - p['d']
                if v < 0: continue
                X_, Y_ = p['x'] + p['u'] * v, 560 + abs(p['x'] - 500) * .55 + p['v'] * v + 1500 * v * v
                if Y_ > 1980: continue
                c.new_path(); [c.line_to(X_ + p['s'] * m * math.cos(q + p['r'] + p['w'] * v), Y_ + p['s'] * m * math.sin(q + p['r'] + p['w'] * v)) for q, m in zip(np.linspace(0, 6.283, 8)[:-1], p['k'])]; c.close_path(); c.set_source_rgb(.95, .93, .89); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
            if u < .2: [(c.move_to(775 + 70 * math.cos(q), 690 + 70 * math.sin(q)), c.line_to(775 + (120 + 180 * u) * math.cos(q), 690 + (120 + 180 * u) * math.sin(q)), c.set_source_rgb(*INK), c.set_line_width(12), c.stroke()) for q in (4.1, 4.6, 5.1, 5.6)]
        im = ink(im, d)[..., :3]
    return cam(im, 1.02 + .05 * sm(u / .12) * (u >= 0), 520, 850, *((7 * math.exp(-u * 9) * math.sin(u * 80), 9 * math.exp(-u * 9)) if u >= 0 else (0, 0)))
# Suzan's reusable walk (Runway take r1, 40 frames = two steps, the planted shoe runs 12.27 px a frame): played frame for frame, the room runs under her at the shoe's own speed
WK = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-c:v', 'libvpx-vp9', '-i', WALK_ + 'suzan_walk_take_keyed.webm', '-frames:v', '72', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-'], capture_output=True).stdout, np.uint8).reshape(-1, 1280, 720, 4); WS = 1.49; WV = 12.27 * WS; RS = 1.9
_city = STUDIO[505:990].copy()
for x in (216, 432, 648, 864): _city[:, x - 7:x + 1] = _city[:, x - 8:x - 7]; _city[:, x + 1:x + 8] = _city[:, x + 8:x + 9]
_city = cv2.resize(_city, None, fx=RS, fy=RS, interpolation=cv2.INTER_CUBIC); GOLDC, WALLC, FLOORC = [tuple(int(v) for v in STUDIO[y, 560]) for y in (996, 1100, 1300)]
_l = STUDIO[968:1362, 955:1066]; _d = _l.astype(int); _bg = np.zeros_like(_l); _bg[:22] = 0
def _stand():
    """the studio's light on its stand, cut from the set."""
    m = np.zeros(_l.shape[:2], np.uint8); cv2.fillPoly(m, [np.int32([(6, 40), (24, 22), (94, 5), (104, 84), (34, 99), (12, 90)])], 255); cv2.line(m, (69, 86), (69, 376), 255, 9); cv2.line(m, (69, 336), (32, 376), 255, 8); cv2.line(m, (69, 336), (106, 376), 255, 8); m[100:][_l[100:].max(2) > 95] = 0; return np.dstack([_l, m])
STAND = cv2.resize(_stand(), None, fx=RS, fy=RS, interpolation=cv2.INTER_CUBIC); Y_SILL, Y_FLOOR = 1052, 1484
def lay(im, q, x, y):
    x, y = int(round(x)), int(round(y)); x0, y0, x1, y1 = max(0, x), max(0, y), min(W, x + q.shape[1]), min(H, y + q.shape[0])
    if x1 > x0 and y1 > y0: r = q[y0 - y:y1 - y, x0 - x:x1 - x]; a = cv2.merge([r[..., 3]] * 3); im[y0:y1, x0:x1] = cv2.add(cv2.multiply(r[..., :3], a, scale=1 / 255), cv2.multiply(im[y0:y1, x0:x1], 255 - a, scale=1 / 255))
def case(t):
    """rule three: she really walks out; near things pass fast, the city slowly."""
    g = min(71, round(t * FPS)); go = WV * g; me = .9 * g; run = go - me; im = np.empty((H, W, 3), np.uint8); im[:] = FLOORC; im[Y_SILL:Y_FLOOR] = WALLC; cx = int(300 + run * .12); top = Y_SILL - _city.shape[0]; im[top:Y_SILL] = _city[:, cx:cx + W]; im[:top] = _city[0, 700]
    for k in range(-1, 8):
        x = int(round(150 + k * 432 - run))
        if x < W and x + 20 > 0: im[:Y_SILL, max(0, x):x + 20] = GOLDC
    im[Y_SILL:Y_SILL + 24] = GOLDC; im[Y_SILL + 24:Y_SILL + 28] = (28, 32, 40); im[Y_FLOOR:Y_FLOOR + 22] = GOLDC; lay(im, STAND, 1290 - run, Y_FLOOR + 60 - STAND.shape[0] + 30)
    f = WK[g]; fx = -66 + me; fy = 1620 - 1092 * WS; sh = im.copy(); cv2.ellipse(sh, (int(fx + 385 * WS), 1622), (int(262 * WS), 20), 0, 0, 360, (22, 6, 118), -1, cv2.LINE_AA); im = sh; lay(im, cv2.resize(f, None, fx=WS, fy=WS, interpolation=cv2.INTER_CUBIC), fx, fy); return im

# ---------------------------------------------------------------- the cut
MONT = cv2.VideoCapture(WORK + 'Ruby_TV_2_Record_montage_v3.mp4'); MF = []
while True:
    ok, f = MONT.read()
    if not ok: break
    MF.append(f)
T0 = 0.; SH = []
def shot(name, d): global T0; SH.append((name, T0, d)); T0 = round(T0 + round(d * FPS) / FPS, 5); return SH[-1][1]
L = {}
a = shot('tired', .6); a = shot('smile', .95); a = shot('sofa', 2.35); L['q1'] = Line('q1', a + .12); a = shot('slowly', 2.6); L['a1'] = Line('a1', a + .15); L['a2'] = Line('a2', L['a1'].end + .32); a = shot('one', 1.65); L['r1'] = Line('r1', a + .12); a = shot('off', 2.05); L['off1'] = Line('off1', a + .3)
a = shot('hair', 3.); L['r2'] = Line('r2', a + .1); L['r2b'] = Line('r2b', L['r2'].end + .12); a = shot('case', 2.3); L['r3'] = Line('r3', a + .1); L['r3b'] = Line('r3b', L['r3'].end + .14); a = shot('news', 2.2); L['news'] = Line('news', a + .12); a = shot('ruby', 1.2); L['q2'] = Line('q2', a + .12)
a = shot('record', len(MF) / FPS); L['hands'] = Line('hands', a + .06); a = shot('last', 3.1); L['never'] = Line('never', a + .92); END = T0; OFF = .52


def frame(g):
    T = g / FPS; name, a, d = next(s for s in SH[::-1] if T >= s[1] - 1e-6); t = T - a; C = lambda im, who, s: cap(im, who, s)
    if name == 'record': return MF[min(len(MF) - 1, round(t * FPS))]
    if name == 'tired': return lampb(head(suzan(3, t, breath=math.sin(2 * math.pi * T / 3.), eyes=1., drop=0)), False)
    if name == 'smile': return lampb(head(suzan(0, t, swing=26 * spring(t, 2.2, 2.4), nod=-9 * spring(t, 2.6, 6), eyes=lid(t, .62), breath=0, push=1 + .02 * sm(t / .9))), True)
    if name == 'sofa': return C(lampb(head(two(t, L['q1'], T)), True), None, "How do you become|a politician's wife?")
    if name == 'slowly':
        two_ = T >= L['a2'].t0 - .05; im = suzan(4, t, L['a2'] if two_ else L['a1'], T, tilt=-2.2 * sm(t / .5) + 3.4 * sm((T - L['a2'].t0) / .3), swing=9 * spring(T - L['a2'].t0, 1.8, 2.) + 7 * spring(t, 2, 2.5), eyes=lid(t, 1.02, 2.3), push=1 + .035 * t / 2.6); return C(lampb(head(im)), "SUZAN", "Slowly.|Then it's too late." if two_ else "Slowly.")
    if name == 'one': return C(lampb(head(suzan(2, t, L['r1'], T, swing=8 * spring(t, 2.2, 2.4), tilt=.5 * math.sin(t * 38) * sm((t - .75) / .2), nod=2 * math.sin(t * 44) * sm((t - .75) / .2), push=1 + .06 * sm(t / 1.5)))), "SUZAN", "Rule one. Smile.")
    if name == 'off': return C(lampb(head(suzan(3, t, L['off1'], T, on=False, drop=10 * sm(t / .35), push=1 + .025 * t / 2, tilt=-1.4 * sm((t - .3) / .8), swing=10 * spring(t, 2, 2.2), eyes=lid(t, 1.75))), False), "SUZAN", "Until the red light|goes off.") if t > .2 else lampb(head(suzan(3, t, on=False, drop=10 * sm(t / .35), swing=10 * spring(t, 2, 2.2), push=1 + .025 * t / 2)), False)
    if name == 'hair': return C(head(hair(t)), "SUZAN", "Rule two.|Never touch his hair." if T >= L['r2b'].t0 - .05 else "Rule two.")
    if name == 'case':                                      # the caption stands clear of the suitcase
        q = np.roll(lampb(head(case(t)))[..., :3], -112, 1); return np.roll(C(np.ascontiguousarray(q), "SUZAN", "Rule three.|Pack a suitcase." if T >= L['r3b'].t0 - .05 else "Rule three.")[..., :3], 112, 1)
    if name == 'news': return C(lampb(head(suzan(1, t, L['news'], T, nod=-10 * spring(t, 2.2, 4) - 11 * spring(t - 1.12, 2.4, 4), tilt=-2.4 * sm((t - .1) / .16) + 4.8 * sm((t - 1.12) / .16), swing=15 * spring(t, 2.2, 2.) - 20 * spring(t - 1.12, 2.2, 1.8), eyes=lid(t, 1.0), push=1.01 + .05 * sm(t / 1.9)))), "SUZAN", "My husband wants|a world record!")
    if name == 'ruby': return C(lampb(head(ruby(t, L['q2'], T))), None, "In marriage?")
    if name == 'last':
        if t < OFF: return lampb(head(suzan(0, t, swing=20 * spring(t, 2.2, 2.4), tilt=0)), True)
        u = t - OFF; im = lampb(head(suzan(3, t, L['never'], T, swing=13 * spring(u, 1.9, 1.9), breath=math.sin(2 * math.pi * (T - END) / 3.), drop=8 * math.sin(math.pi * sm(u / 1.1)) * (u < 1.1), tilt=-1.2 * sm((u - .3) / .4) * (1 - sm((t - 2.5) / .45)), eyes=lid(t, 2.5))), False); return C(im, "SUZAN", "He never|shakes mine.") if L['never'].t0 - .05 <= T < END - .28 else im


def sound():
    SR = 48000; n = int(END * SR); au = np.zeros(n + SR); q = np.arange(n + SR) / SR; vo = np.zeros(n + SR); rng = np.random.default_rng(2)
    def add(b, t, s): i = int(t * SR); m = min(len(s), len(b) - i); b[i:i + m] += s[:m]
    def tone(f, d, dec): z = np.arange(int(d * SR)) / SR; return np.sin(2 * np.pi * f * z) * np.exp(-z * dec)
    for l in L.values(): add(vo, l.t0, sg.resample_poly(l.a, 2, 1))
    m = subprocess.run(['ffmpeg', '-v', 'error', '-i', sys.argv[1] + '/music-bank/ruby/good-morning-ruby-theme-a.mp3', '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True).stdout; m = np.frombuffer(m, np.float32).astype(float); m = np.tile(m, int(np.ceil((n + SR) / len(m))))[:n + SR]; m /= np.sqrt((m ** 2).mean())
    lo = sg.sosfilt(sg.butter(2, 420, 'low', fs=SR, output='sos'), m); A = {s[0]: (s[1], s[1] + s[2]) for s in SH}; onair = np.ones(n + SR)                       # lamp off: the show plays on next door, dull and far
    for a_, b_ in (A['tired'], A['off'], (A['last'][0] + OFF, END + 1)): onair[int(a_ * SR):int(b_ * SR)] = 0
    k = np.ones(1200) / 1200; onair = np.convolve(onair, k, 'same'); env = np.convolve((np.abs(vo) > .01).astype(float), np.ones(9600) / 9600, 'same'); duck = 1 - .55 * np.clip(env * 1.6, 0, 1); rec = np.ones(n + SR); rec[int(A['record'][0] * SR):int(A['record'][1] * SR)] = 1.25; music = (m * onair * .030 * rec + lo * (1 - onair) * .016) * duck
    click = lambda up: np.concatenate([.5 * tone(2300 if up else 1500, .02, 160), .35 * tone(900 if up else 520, .05, 70)])
    for t, up in ((.6, 1), (A['off'][0], 0), (A['last'][0] + OFF, 0)): add(au, t, .55 * click(up)); add(au, t, .10 * rng.normal(size=900) * np.exp(-np.arange(900) / 120))
    h = A['hair'][0] + TOK; add(au, h, .55 * tone(330, .12, 34) + .3 * tone(880, .12, 60)); [add(au, h + d_, g_ * rng.normal(size=int(.05 * SR)) * np.exp(-np.arange(int(.05 * SR)) / 500)) for d_, g_ in ((.03, .16), (.34, .07), (.41, .06), (.47, .08), (.55, .05), (.62, .04))]
    for i in range(4): add(au, A['case'][0] + .02 + i * 20 / 30, .10 * tone(190, .06, 60) + .05 * tone(1400, .06, 200))
    ro = sg.sosfilt(sg.butter(2, [180, 700], 'band', fs=SR, output='sos'), rng.normal(size=int(2.3 * SR))); add(au, A['case'][0], .045 * ro * np.hanning(len(ro)) ** .3)
    w, sr = sf.read(WORK + 'mont3/a.wav'); add(au, A['record'][0], w * .52); x = (au + music) + vo * 1.45; x = np.tanh(x[:n] * 1.15); x *= .84 / np.abs(x).max(); x[:240] *= np.linspace(0, 1, 240); x[-240:] *= np.linspace(1, 0, 240); sf.write(D + 'mix.wav', x, SR, subtype='PCM_16')


if __name__ == '__main__':
    print('length %.2f' % END, [(s[0], round(s[1], 2)) for s in SH]); a = sys.argv[4:]
    if a and a[0] == "sound": sound()
    elif a and a[0] == 'clip':
        g0, g1 = [round(float(q) * FPS) for q in a[1:3]]; p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-ss', str(g0 / FPS), '-t', str((g1 - g0) / FPS), '-i', D + 'mix.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-crf', '15', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', a[3]], stdin=subprocess.PIPE)
        for g in range(g0, g1): p.stdin.write(cv2.cvtColor(frame(g)[..., :3], cv2.COLOR_BGR2RGB).tobytes())
        p.stdin.close(); p.wait()
    elif a and a[0] == "stills":
        for t in a[1:]: cv2.imwrite(WORK + 't%s.jpg' % t, cv2.resize(frame(round(float(t) * FPS)), (540, 960), interpolation=cv2.INTER_AREA))
    else:
        i, n = int(a[0]), int(a[1]); N = round(END * FPS); p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-c:v', 'libx264', '-crf', '15', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', D + 'part%d.mp4' % i], stdin=subprocess.PIPE)
        for g in range(N * i // n, N * (i + 1) // n): p.stdin.write(cv2.cvtColor(frame(g)[..., :3], cv2.COLOR_BGR2RGB).tobytes())
        p.stdin.close(); p.wait()
        if i == 0: sound()
    print('faults', B.FAULTS or 'none')
