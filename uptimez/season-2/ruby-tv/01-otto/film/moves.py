"""The moving parts of the Ruby TV films, taken over unchanged from ../../02-suzan/film/film.py (24 Dec): lips from phonemes, warps, painted lids, a mouth as its own piece, the camera, a spring."""
import json, soundfile as sf
from otto_props import *
VOX = os.path.join(HERE_, 'voices') + '/'; FPS = 30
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
        a, sr = sf.read(VOX + '%s.wav' % k); s.k, s.a, s.sr, s.t0 = k, a, sr, start; s.end = start + len(a) / sr; h = sr // 100; e = np.array([np.sqrt((a[i:i + h] ** 2).mean()) for i in range(0, len(a) - h, h)]); s.e = e / e.max(); v = np.nonzero(s.e > .07)[0]; T = TAKES[k]['text']; parts = [T]; spans = [(v[0], v[-1] + 1)]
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
            c.save(); c.translate(ex, ey); c.scale(a * 1.42, b * 1.42); c.arc(0, 0, 1, 0, 7); c.restore(); c.set_source_rgb(*sk); c.fill(); c.save(); c.translate(ex + (a * .72 if ex > skin_at[0] else -a * .72), ey - b * .6); c.scale(a * .85, b * .8); c.arc(0, 0, 1, 0, 7); c.restore(); c.fill(); c.save(); c.translate(ex, ey - b * .1); c.scale(a, b * .62); c.arc(0, 0, 1, .18, math.pi - .18); c.restore(); c.set_source_rgb(*INK); c.set_line_width(lw); c.stroke()
            d = -1 if ex < skin_at[0] else 1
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

def cam(im, z=1., px=540, py=900, dx=0, dy=0): return im if z == 1 and not dx and not dy else cv2.warpAffine(im, np.float32([[z, 0, px * (1 - z) + dx], [0, z, py * (1 - z) + dy]]), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
spring = lambda t, hz=2.6, d=4.: math.exp(-d * t) * math.sin(2 * math.pi * hz * t) if t >= 0 else 0.

