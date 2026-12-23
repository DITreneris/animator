"""E02 Risen: lip sync and blinks on the painted faces, E01's method (../01-breaking/e01_lips.py, docs/rules-lipsync.md): the Day One
mouth set (iwry_mouths.mouth), Kokoro's phonemes spread over the take's voiced span (a pause inside a line stays a pause), 12 drawings/s
at 24 fps, the picture 2 frames ahead of the sound, the jaw following the loudness. The drawing goes on the SOURCE picture, before the show's
dressing and the crop, so it moves with the camera. Mouths and eyes were read off the stills in source px (measure sheet 23 Dec)."""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "src"))
import numpy as np, cv2, cairo, soundfile as sf
import kit, iwry_mouths as IM

FPS = 24; LEAD = 2 / FPS; MODELS = os.environ.get("KOKORO_DIR", "/home/claude/models/kokoro"); _K = []
MAP = {"a": "A", "æ": "A", "ɐ": "A", "ɑ": "A", "ʌ": "A", "ə": "C", "ɛ": "E", "e": "E", "ɪ": "E", "i": "E", "ɜ": "E", "o": "O", "ɔ": "O", "u": "U", "ʊ": "U", "w": "U", "ɹ": "U", "p": "M", "b": "M", "m": "M", "f": "F", "v": "F"}
VOW = set("aæɐɑʌəɛeɪiɜoɔuʊ"); SKIP = set("ˈˌ.?!, —…")
# what is said, in stretches: a list has one entry per stretch between audible pauses
SAID = {"1a_ruby": ["Don.", "Was it.", "A miracle?", "What do you"], "2_ruby": ["How were you found?"], "3a_don": ["The robot restored me from backup"], "3b_ruby": ["Risen."], "4a_don": ["Uptime Zee found me."], "4b_don": ["It can find your business."],
        "2a_client": ["Keep him?"], "2b1_father": ["Of course."], "2b2_father": ["He sells."], "4b_father": ["I run the business."], "4b_client": ["Fine."], "5a_mom": ["Donnie!"], "7_mom1": ["Did you see that?"], "7_robot1": ["A bag was delivered."],
        "7_mom2": ["It's money!"], "7_robot2": ["Is there a receipt?"], "7_mom3": ["Just", "record."], "7a_ruby": ["We'll be right back."]}
# source px (1080 wide): mouth centre, width, height, lips (None: ink lips)
RED = (.66, .10, .27)
# who: centre, the old mouth to clear (w, h), the new shape's scale, how tall the open shapes may be, lips (None: ink)
MOUTH = {"ruby": (267, 777, 90, 50, 2.35, .66, RED), "ruby_lean": (264, 778, 92, 52, 2.35, .66, RED), "don": (853, 777, 92, 52, 2.75, .80, None), "client_k1": (542, 986, 66, 18, 2.0, .80, None),
         "client_k2": (824, 692, 118, 30, 3.7, .80, None), "father_k4": (487, 966, 142, 34, 3.7, .74, None), "father_k2": (147, 805, 92, 22, 2.35, .74, None)}
EYES = {"ruby": ((235, 705, 31, 21), (316, 705, 28, 21)), "don": ((806, 712, 26, 26.5), (885, 716, 27, 27.5)), "father_k4": ((397, 836, 63, 36), (581, 836, 63, 36)), "client_k5": ((395, 668, 62, 50), (577, 668, 60, 50))}


def phones(text):
    if not _K:
        import glob; from kokoro_onnx import Kokoro
        _K.append(Kokoro(sorted(glob.glob(MODELS + "/*.onnx"))[0], sorted(glob.glob(MODELS + "/voices*"))[0]))
    out = []
    for ch in _K[0].tokenizer.phonemize(text, "en-us"):
        if ch == "ː" and out: out[-1][1] += 1.0
        elif ch not in SKIP: out.append([MAP.get(ch, "C"), 2.2 if ch in VOW else (1.3 if MAP.get(ch) == "M" else 1.0)])
    return out


class Line:
    def __init__(self, lid, start):
        a, sr = sf.read(os.path.join(HERE, "voices", lid + ".wav")); h = sr // 100; e = np.array([np.sqrt((a[i:i + h] ** 2).mean()) for i in range(0, len(a) - h, h)]); self.e = e / e.max(); self.t0 = start
        v = np.nonzero(self.e > .07)[0]; parts = SAID[lid]; spans = [(v[0], v[-1] + 1)]
        if len(parts) > 1:                                                              # cut at the longest gaps
            g = sorted([(v[i + 1] - v[i], v[i] + 1, v[i + 1]) for i in range(len(v) - 1)], reverse=True)[:len(parts) - 1]; g = sorted(g, key=lambda x: x[1]); ed = [v[0]] + [x for _, p, q in g for x in (p, q)] + [v[-1] + 1]; spans = list(zip(ed[::2], ed[1::2]))
        self.seq = []
        for (p, q), text in zip(spans, parts):
            ph = phones(text); tot = sum(w for _, w in ph); b, acc = [], 0.
            for c, w in ph: b.append((acc / tot, (acc + w) / tot, c)); acc += w
            n = max(1, int(round((q - p) / 100 * 12))); s = [next(c for x, y, c in b if x <= (i + .5) / n < y + 1e-9) for i in range(n)]
            for x, y, c in b:
                if c in ("M", "F"):
                    i = min(n - 1, int((x + y) / 2 * n))
                    if c not in s[max(0, i - 1):i + 2]: s[i] = c
            st = (q - p) / 100 / n; self.seq += [(start + p / 100 - LEAD + i * st, start + p / 100 - LEAD + (i + 1) * st, c) for i, c in enumerate(s)]

    def at(self, t):
        """(shape, jaw) at film time t; ("", 1) at rest"""
        for a, b, c in self.seq:
            if a <= t < b:
                i = int((t + LEAD - self.t0) * 100); l = float(self.e[i:i + 5].mean()) if 0 <= i < len(self.e) - 5 else 0.; return c, round((.74 + .52 * l) * 12) / 12
        return "", 1.0


def skin(im, x, y, w, h):
    r = im[int(y - 1.6 * h - 6):int(y + 1.5 * h + 6), int(x - w * .8):int(x + w * .8)].reshape(-1, 1, 3); v = cv2.cvtColor(r, cv2.COLOR_BGR2HSV).reshape(-1, 3).astype(int); la = cv2.cvtColor(r, cv2.COLOR_BGR2LAB).reshape(-1, 3).astype(int)
    return tuple(float(k) / 255 for k in np.median(r.reshape(-1, 3)[(v[:, 2] > 140) & (la[:, 1] < 162) & (v[:, 1] > 25)], 0)[::-1])


def over(im, s):
    s.flush(); a = np.ndarray((s.get_height(), s.get_width(), 4), np.uint8, s.get_data()).astype(np.float32); al = a[..., 3:] / 255.; return np.clip(im[..., :3] * (1 - al) + a[..., :3], 0, 255).astype(np.uint8)


def say(im, who, code, jaw=1.0):
    if not code: return im
    im = im[..., :3]; x, y, w, h, z, tall, lip = MOUTH[who]; sk = skin(im, x, y, w * .8, h); s = cairo.ImageSurface(cairo.FORMAT_ARGB32, im.shape[1], im.shape[0]); c = cairo.Context(s); k = kit.Ctx(c, 0)
    t = np.linspace(0, 2 * math.pi, 80); q = .55                                       # a rounded box, so the old smile's corners go too
    for i, (u, v) in enumerate(zip(np.sign(np.cos(t)) * abs(np.cos(t)) ** q, np.sign(np.sin(t)) * abs(np.sin(t)) ** q)): (c.line_to if i else c.move_to)(x + u * w / 2, y + v * h / 2)
    c.close_path(); c.set_source_rgb(*sk); c.fill()
    c.translate(x, y); c.scale(z, z * (jaw * (tall if code in ("A", "O") else 1.0) if code != "M" else 1.0)); IM.mouth(k, 0, 0, code, sk, lip_col=lip, inner=(.40, .07, .08), erase=(8, 3), seed=11); o = over(im, s)
    if who == "don":                                     # the headset's little microphone stays in front
        m = np.zeros(im.shape[:2], np.uint8); cv2.fillPoly(m, [np.int32([(888, 789), (894, 783), (914, 782), (925, 779), (925, 800), (908, 804), (892, 803)])], 255); m = cv2.GaussianBlur(m, (3, 3), 0)[..., None] / 255.; o = (o * (1 - m) + im * m).astype(np.uint8)
    return o


def blink(im, who):
    im = im[..., :3]; s = cairo.ImageSurface(cairo.FORMAT_ARGB32, im.shape[1], im.shape[0]); c = cairo.Context(s); c.set_line_cap(1)
    mx = (EYES[who][0][0] + EYES[who][1][0]) / 2
    for x, y, a, b in EYES[who]:
        r = im[int(y - 16):int(y + 6), int(mx - 16):int(mx + 16)].reshape(-1, 3); r = r[r.sum(1) >= np.percentile(r.sum(1), 55)]; sk = np.median(r, 0)[::-1] / 255.
        c.save(); c.translate(x, y); c.scale(a + 5, b + 4); c.arc(0, 0, 1, 0, 7) if who != "client_k5" else c.rectangle(-1.0, -.86, 2.0, 1.86); c.restore(); c.set_source_rgb(*sk); c.fill()
        c.save(); c.translate(x, y - b * .15); c.scale(a, b * .75); c.arc(0, 0, 1, .35, math.pi - .35); c.restore(); c.set_source_rgb(.11, .08, .08); c.set_line_width(max(4, a * (.17 if who == "ruby" else .13))); c.stroke()
    return over(im, s)


def led(im, code, jaw=1.0):
    """the robot speaks on its screen: its smile becomes a light-blue mouth (its own colour), the same shapes"""
    if not code: return im
    im = im[..., :3].copy(); g = im.astype(int); m = ((abs(g[..., 0] - 255) < 14) & (abs(g[..., 1] - 250) < 16) & (abs(g[..., 2] - 184) < 26)).astype(np.uint8); n, l, st, ct = cv2.connectedComponentsWithStats(m); big = [i for i in range(1, n) if st[i, 4] > 400]
    j = max(big, key=lambda i: ct[i][1]); x0, y0, w, h, _ = st[j]; r = im[y0 - 14:y0 - 6, x0:x0 + w].reshape(-1, 3); bg = np.median(r, 0); im[y0 - 5:y0 + h + 5, x0 - 6:x0 + w + 6] = bg
    W_, H_ = {"M": (.62, .10), "C": (.50, .30), "E": (.74, .34), "A": (.62, .66), "O": (.44, .62), "U": (.30, .36), "F": (.60, .20)}[code]; H_ = H_ if code == "M" else H_ * jaw
    cv2.ellipse(im, (int((x0 + w / 2) * 16), int((y0 + h * .45) * 16)), (int(w * W_ / 2 * 16), int(w * H_ / 2 * 16)), 0, 0, 360, (255, 250, 184), -1, cv2.LINE_AA, 4); return im


if __name__ == "__main__":
    import e02_rough_v3 as R
    for n, t, *_ in R.SAY:
        if n in SAID: print(n, "".join(c for _, _, c in Line(n, t).seq))
