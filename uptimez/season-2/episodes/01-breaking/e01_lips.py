"""E01 Breaking: lip sync on the painted faces (Runway and Gemini stills), the repo's method (docs/rules-lipsync.md).
Shapes: the Day One set, iwry_mouths.mouth (an erase in the face's own skin, then the shape), never a new mouth.
Timings: tg_visemes's method (Kokoro's phonemes spread over the take's voiced span, vowels longer, every m/b/p and f/v
kept, 12 drawings/s), led 2 frames ahead of the sound. Where: each speaker's own drawn mouth, MEASURED on its source
still (find_mouth: below the measured eye pair, the largest dark / lip-red blob), then carried through the shot's
crop. Size: the drawn mouth's width; skin and lip colour sampled beside it.
  python3 e01_lips.py  -> /home/claude/out/e01_lips_sheet_v1.png (every speaker, every shape, at the shot's size)
"""
import os
import sys
import math
import wave
import numpy as np
import cv2
import cairo

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import e01_board as B
import e01_scenes as S
import kit
import iwry_mouths as IM

FPS = 30
LEAD = 2 / FPS
SRC = os.path.join(HERE, "../../../src")
_K = []


def kokoro():
    if not _K:
        from kokoro_onnx import Kokoro
        _K.append(Kokoro(os.path.join(SRC, "models/kokoro-v1.0.int8.onnx"), os.path.join(SRC, "models/voices-v1.0.bin")))
    return _K[0]


MAP = {"a": "A", "æ": "A", "ɐ": "A", "ɑ": "A", "ʌ": "A", "ə": "C", "ɛ": "E", "e": "E", "ɪ": "E", "i": "E",
       "ɜ": "E", "o": "O", "ɔ": "O", "u": "U", "ʊ": "U", "w": "U", "ɹ": "U", "p": "M", "b": "M", "m": "M",
       "f": "F", "v": "F"}
VOWELS = set("aæɐɑʌəɛeɪiɜoɔuʊ")
SKIP = set("ˈˌ.?!, ")


def phones(text):
    out = []
    for ch in kokoro().tokenizer.phonemize(text, "en-us"):
        if ch == "ː" and out:
            out[-1][1] += 1.0
        elif ch not in SKIP:
            out.append([MAP.get(ch, "C"), 2.2 if ch in VOWELS else (1.3 if MAP.get(ch) == "M" else 1.0)])
    return out


def loudness(path):
    w = wave.open(path); sr = w.getframerate()
    a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32)
    if w.getnchannels() > 1:
        a = a.reshape(-1, w.getnchannels()).mean(1)
    hop = sr // FPS
    e = np.array([np.sqrt((a[i:i + hop] ** 2).mean() + 1e-9) for i in range(0, len(a) - hop, hop)])
    return e / max(e.max(), 1e-9)


def visemes(line):
    """[(t0, t1, code)] in film seconds, on the 12/s grid, led 2 frames."""
    e = loudness(os.path.join(HERE, "voices", line["id"] + ".wav"))
    voiced = [i for i, v in enumerate(e) if v > 0.12]
    ts, te = line["start"] + voiced[0] / FPS, line["start"] + (voiced[-1] + 1) / FPS
    ph = phones(line["text"])
    total = sum(w for _, w in ph)
    bounds, acc = [], 0.0
    for code, w in ph:
        bounds.append((acc / total, (acc + w) / total, code)); acc += w
    n = max(1, int(round((te - ts) * 15)))                    # 15 drawings/s: every shape holds 2 frames
    seq = [next(c for a, b, c in bounds if a <= (i + 0.5) / n < b or b == 1.0) for i in range(n)]
    for a, b, code in bounds:
        if code in ("M", "F"):
            i = min(n - 1, int((a + b) / 2 * n))
            if code not in seq[max(0, i - 1):i + 2]:
                seq[i] = code
    step = (te - ts) / n
    return [(ts - LEAD + i * step, ts - LEAD + (i + 1) * step, c) for i, c in enumerate(seq)]


# ---- where the mouths are: measured on the source stills ----------------------------------------------------------
def find_mouth(img, ex, ey, d, down=0.45):
    x0, x1 = int(ex - 0.9 * d), int(ex + 0.9 * d); y0, y1 = int(ey + down * d), int(ey + 1.7 * d)
    r = img[y0:y1, x0:x1]
    lab = cv2.cvtColor(r, cv2.COLOR_BGR2LAB).astype(int); hsv = cv2.cvtColor(r, cv2.COLOR_BGR2HSV)
    m = ((hsv[..., 2] < 95) | ((lab[..., 1] > 162) & (lab[..., 0] < 170))).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
    n, _, st, c = cv2.connectedComponentsWithStats(m)
    best = None
    for i in range(1, n):
        x, y, w, h, a = st[i]
        if a < 20 or w > 1.6 * d:
            continue
        score = a - abs(c[i][0] + x0 - ex) * 3
        if best is None or score > best[0]:
            best = (score, x + x0, y + y0, w, h)
    assert best, ("no mouth found", ex, ey, d)
    return best[1:]


def sample(img, box):
    """skin beside the mouth and the lip colour inside it (None when the lips are ink)."""
    x, y, w, h = box
    ring = img[max(0, y - h):y + 2 * h, max(0, x - w // 2):x + w + w // 2].reshape(-1, 3)
    lab = cv2.cvtColor(ring.reshape(-1, 1, 3), cv2.COLOR_BGR2LAB).reshape(-1, 3).astype(int)
    hsv = cv2.cvtColor(ring.reshape(-1, 1, 3), cv2.COLOR_BGR2HSV).reshape(-1, 3).astype(int)
    sk = ring[(hsv[:, 2] > 140) & (lab[:, 1] < 160) & (hsv[:, 1] > 25)]
    skin = tuple(float(v) / 255 for v in np.median(sk, 0)[::-1])
    inner = img[y:y + h, x:x + w].reshape(-1, 3)
    il = cv2.cvtColor(inner.reshape(-1, 1, 3), cv2.COLOR_BGR2LAB).reshape(-1, 3).astype(int)
    lips = inner[(il[:, 1] > 160) & (il[:, 0] < 150)]
    lip = tuple(float(v) / 255 for v in np.median(lips, 0)[::-1]) if len(lips) > 30 else None
    return skin, lip


def measure():
    """speaker -> (cx, cy, width, height, skin, lip) on its source, from find_mouth (eye pairs measured by
    e01_scenes.eyes on the 540 key; Pam's window starts lower: her glasses sit where a mouth search would begin)."""
    k3, k5 = cv2.imread(B.KEY3), cv2.imread(B.KEY5)
    hall, smirk = cv2.imread(B.HALL), cv2.imread(B.HALL_SMIRK)
    import e01_motion as M
    o_open, o_stand, o_wave = M.office("open", False), M.office("stand", True), M.office("wave", True)
    p4 = M.p_frames(B.P4)[-1]
    src = {"ruby_k3": (k3, 260, 774, 91, 0.45), "pam_k3": (k3, 742, 808, 99, 0.75), "ruby_k5": (k5, 273, 775, 94, 0.45),
           "sofia_hall": (hall, 486, 1266, 75, 0.45), "sofia_smirk": (smirk, 486, 1266, 75, 0.45)}
    for name, img in (("don_stand", o_stand), ("don_wave", o_wave), ("don_open", o_open)):
        sm = cv2.resize(img, (540, 960), interpolation=cv2.INTER_AREA)
        es = [e for e in S.eyes(sm) if e[1] > 400]
        if es:                                                    # Don: the left face below the TV
            ex, ey, d = min(es, key=lambda e: e[0])
            src[name] = (img, ex * 2, ey * 2, d * 2, 0.45)
        else:                                                     # OPEN: his eyes are closed arcs (the grin): his
            src[name] = (img,) + src["don_stand"][1:]             # head is on the same mark, the mouth search is his
    lean = M.don_key(o_wave, "lean")                             # 9a: Don leans into the webcam (his head moved)
    sm = cv2.resize(lean, (540, 960), interpolation=cv2.INTER_AREA)
    ex, ey, d = min([e for e in S.eyes(sm) if e[1] > 400], key=lambda e: e[0])
    src["don_lean"] = (lean, ex * 2, ey * 2, d * 2, 0.45)
    sm = cv2.resize(o_stand, (540, 960), interpolation=cv2.INTER_AREA)
    fx, fy, fd = max([e for e in S.eyes(sm) if e[1] > 400], key=lambda e: e[0])   # Father: the right face below the TV
    src["father_office"] = (o_stand, fx * 2, fy * 2, fd * 2, 0.45)
    src["client_office"] = (o_stand, 539, 923, 58, 0.6)         # the Client: eye pair read off a 25 px grid (heavy lids)
    src["client_p4"] = (p4, 495, 405, 170, 0.8)                   # P4 close: eye pair read off a 100 px grid (the lids defeat eyes())
    out = {}
    for name, (img, ex, ey, d, down) in src.items():
        x, y, w, h = find_mouth(img, ex, ey, d, down)
        skin, lip = sample(img, (x, y, w, h))
        if not name.startswith(("ruby", "sofia")):
            lip = None                                            # ink lips (don_mouth, Pam, the Client): lesson 273
        out[name] = (x + w / 2, y + h / 2, w, h, skin, lip, img, (ex, ey, d))
    return out


# shot -> [(speaker source, transform)]: transform maps a source px to the shot's px (x, y) -> (x', y'), and a scale
IDENT = (lambda x, y: (x, y), 1.0)
CLOSE = (lambda x, y: (x * 1080 / 500, (y - 520) * 1920 / 889), 1080 / 500)          # Ruby close (8b, 9b, 9d)
LIFT4 = (lambda x, y: (x, y - 130), 1.0)                                               # 4a lifted 130 px (row `below`, 21 Dec)
PUSH7 = (lambda x, y: (x * 1080 / 756, (y - 576) * 1080 / 756), 1080 / 756)          # 7a
SPLIT = (lambda x, y: (x, 800 + (y - 720)), 1.0)                                      # 9a: the call below the show
import math as _m


def _turn(x, y, ang=7.0, lift=10.0, cx=850, cy=1112):        # e01_motion.father_turn's head turn, carried to the mouth
    a = _m.radians(-ang)
    dx, dy = x - cx, y - cy
    return (cx + dx * _m.cos(a) - dy * _m.sin(a), cy + dx * _m.sin(a) + dy * _m.cos(a) - lift)


TURN = (_turn, 1.0)
TOP = (lambda x, y: (x, y - 520), 1.0)                                                 # 9c: the show on top
_E = (340, 780, 1080, 1548)
END = (lambda x, y: ((x - _E[0]) * 1080 / (_E[2] - _E[0]), 800 + (y - _E[1]) * 1120 / (_E[3] - _E[1])),
       1080 / (_E[2] - _E[0]))                                                         # 9c: the call, pushed in
WHO = {"01b_sofia": ("1b", "sofia_hall", IDENT), "01_ruby": ("2a", "ruby_k3", IDENT), "02_ruby": ("3a", "ruby_k3", IDENT),
       "03_pam": ("3a", "pam_k3", IDENT), "04_sofia": ("4a", "sofia_smirk", LIFT4), "05_ruby": ("5a", "ruby_k5", IDENT),
       "06_don": ("7a", "don_open", PUSH7), "07_don": ("7b", "don_stand", IDENT), "08b_ruby": ("8b", "ruby_k3", CLOSE),
       "08c_client": ("8d", "client_p4", IDENT), "09a_don": ("9a", "don_lean", SPLIT), "09_ruby": ("9b", "ruby_k3", CLOSE),
       "10_ruby": ("9c", "ruby_k3", TOP),
       "06b_father": ("6a", "father_office", TURN), "06c_client": ("7a", "client_office", PUSH7),
       "07b_client": ("7b", "client_office", IDENT), "09b_father": ("9a", "father_office", SPLIT),
       "11_father": ("9c", "father_office", END), "10b_client": ("9c", "client_office", END)}

# 08_ruby ("Joining us live...") is spoken over the office (8a): she is off screen, no mouth.


def shot_at(t):
    for s in S.SHOTS:
        if s[2] <= t < s[3]:
            return s[0]


def draw(img, mouth_m, tf, code, jaw=1.0):
    """the Day One mouth over the drawn one, sized to it; jaw: the opening follows the take's loudness frame by frame
    (Perfect Date's way: louder opens wider), so the mouth lives between the shape changes."""
    cx, cy, w, h, skin, lip = mouth_m[:6]
    f, sc = tf
    x, y = f(cx, cy)
    s = w * sc / 26.0                                            # the set's mouths are ~26 units at rest width
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, img.shape[1], img.shape[0])
    c = cairo.Context(surf); k = kit.Ctx(c, 0)
    c.translate(x, y)
    er = (w * sc / s / 2 + 3, h * sc / s / 2 + 3)
    ellipse_er = (er[0] * s, er[1] * s * max(jaw, 1.0))
    kit.ellipse(k, 1, -1, ellipse_er[0], ellipse_er[1], skin, 101, shadow=False, outline=False)
    c.scale(s, s * (jaw if code != "M" else 1.0))
    IM.mouth(k, 0, 0, code, skin, lip_col=lip, inner=(0.40, 0.07, 0.08), erase=er, seed=11)
    a = np.ndarray((img.shape[0], img.shape[1], 4), np.uint8, surf.get_data()).astype(np.float32)
    al = a[..., 3:4] / 255.0
    return np.clip(img * (1 - al) + a[..., :3], 0, 255).astype(np.uint8)


class Lips:
    def __init__(self):
        self.m = measure()
        self.v = {l["id"]: visemes(l) for l in S.T["lines"] if l["id"] in WHO}
        self.e = {l["id"]: (l["start"], loudness(os.path.join(HERE, "voices", l["id"] + ".wav")))
                  for l in S.T["lines"] if l["id"] in WHO}

    def apply(self, img, t):
        sid = shot_at(t)
        for lid, (shot, who, tf) in WHO.items():
            if shot != sid:
                continue
            for a, b, code in self.v[lid]:
                if a <= t < b and code:
                    t0, e = self.e[lid]
                    i = int((t + LEAD - t0) * FPS)
                    loud = float(e[i]) if 0 <= i < len(e) else 0.0
                    return draw(img, self.m[who], tf, code, jaw=0.74 + 0.52 * loud)
        return img


def sheet():
    L = Lips()
    rows = []
    for lid, (shot, who, tf) in WHO.items():
        base = cv2.imread(f"/home/claude/out/e01_board_v2/{shot}.png")
        cx, cy = tf[0](*L.m[who][:2]); w = L.m[who][2] * tf[1]
        row = []
        for code in ["", "M", "C", "E", "A", "O", "U", "F"]:
            img = draw(base, L.m[who], tf, code) if code else base
            r = int(max(w * 1.3, 60))
            crop = img[max(0, int(cy - r)):int(cy + r), max(0, int(cx - r)):int(cx + r)]
            if crop.size == 0:
                print("EMPTY", lid, who, cx, cy, r); crop = np.zeros((10, 10, 3), np.uint8)
            t = cv2.resize(crop, (150, 150)); cv2.putText(t, code or "rest", (4, 16), 0, 0.5, (255, 255, 255), 2)
            row.append(t)
        lab = np.full((150, 170, 3), 255, np.uint8); cv2.putText(lab, lid, (4, 80), 0, 0.45, (0, 0, 0), 1)
        rows.append(np.hstack([lab] + row))
    cv2.imwrite("/home/claude/out/e01_lips_sheet_v1.png", np.vstack(rows))
    for who, m in L.m.items():
        print(who, [round(float(v)) for v in m[:4]])
    for lid, v in L.v.items():
        print(lid, "".join(c or "_" for _, _, c in v))


if __name__ == "__main__":
    sheet()
