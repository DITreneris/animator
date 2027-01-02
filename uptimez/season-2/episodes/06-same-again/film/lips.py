# E06 lip-sync: per line, the speaker's mouth swaps between library mouths by the take's phonemes (repo method,
# uptimez/src/day1_visemes.py: phonemes spread over the voiced part of the take, 12 fps drawing grid, m/b/p close).
# Only the mouth changes (mouths.py: erase the drawn mouth, paste the library mouth).
import os, sys, json
import numpy as np, cv2
os.environ.setdefault("KOKORO_DIR", "/home/claude/kokoro")
sys.path.insert(0, "/home/claude/repo/uptimez/src")
import sound_on as so
import mouths as MO
import voice_e06 as VE

SR = so.SR
MAP = {"a": "A", "æ": "A", "ɐ": "A", "ɑ": "A", "ʌ": "A", "ə": "C", "ɛ": "E", "e": "E", "ɪ": "E", "i": "E",
       "ɜ": "E", "o": "O", "ɔ": "O", "u": "U", "ʊ": "U", "w": "U", "ɹ": "U", "p": "M", "b": "M", "m": "M", "f": "F", "v": "F"}
VOWELS = set("aæɐɑʌəɛeɪiɜoɔuʊ"); SKIP = set("ˈˌ.?!, ")
SHAPE = {"M": 0, "F": 0, "C": 1, "E": 1, "U": 1, "A": 2, "O": 2}     # closed / half / open

# line start -> shot, speaker, head box in the 1080 frame at the line's start, eye spacing, own mouth (0 closed / 2 open), tracked
CFG = {
    0.7:  (2, 'flora', (600, 1040, 800, 1200), 80, 0, False),
    2.7:  (3, 'don',   (150, 1040, 340, 1220), 66, 2, True),
    4.13: (4, 'don',   (330, 1000, 530, 1180), 64, 2, False),
    5.84: (4, 'flora', (610, 1000, 800, 1180), 79, 0, False),
    7.2:  (5, 'don',   (320, 1000, 520, 1180), 69, 2, False),
    9.0:  (5, 'flora', (610, 1000, 820, 1180), 80, 0, False),
    11.3: (7, 'don',   (330, 1000, 530, 1180), 65, 0, False),
    12.8: (7, 'flora', (610, 1000, 820, 1180), 80, 0, False),
    14.6: (8, 'don',   (330, 1000, 530, 1180), 65, 2, False),
    16.7: (9, 'flora', (450, 1380, 650, 1560), 62, 0, False),
}
DON_IDS = {0: (None, 76, 77), 2: (75, 76, None)}                      # own closed / own open
SHOT_SPAN = {3: (2.6, 4.1), 4: (4.1, 6.5), 5: (6.5, 9.8), 8: (13.8, 16.6)}   # Don's open-grin shots
FLO_IDS = (None, 37, 37)                                              # Flora: her own lips / small round 37 / the same round, bigger (31 Dec)


def _phones(K, text):
    out = []
    for ch in K.tokenizer.phonemize(text, "en-us"):
        if ch == "ː" and out: out[-1][1] += 1.0
        elif ch not in SKIP: out.append([MAP.get(ch, "C"), 2.2 if ch in VOWELS else (1.3 if MAP.get(ch) == "M" else 1.0)])
    return out


def build(lines, out='/home/claude/e06g/e06_visemes.json'):
    from kokoro_onnx import Kokoro
    KD = os.environ["KOKORO_DIR"]
    K = Kokoro(os.path.join(KD, "kokoro-v1.0.int8.onnx"), os.path.join(KD, "voices-v1.0.bin"))
    res = {}
    for t0, who, txt in lines:
        a = np.asarray(so.dry(txt, VE.VOICE[who], VE.speed(t0, who)), float)
        n30 = int(len(a) / SR * 30) + 1
        env = np.array([np.sqrt(np.mean(a[int(f * SR / 30):int((f + 1) * SR / 30)] ** 2) + 1e-12) for f in range(n30)])
        env /= env.max(); voiced = np.where(env > 0.12)[0]
        ts, te = t0 + voiced[0] / 30, t0 + (voiced[-1] + 1) / 30
        ph = _phones(K, txt); tot = sum(w for _, w in ph)
        bounds, acc = [], 0.0
        for c, w in ph: bounds.append((acc / tot, (acc + w) / tot, c)); acc += w
        n = max(1, int(round((te - ts) * 15)))
        seq = [next(c for a_, b_, c in bounds if a_ <= (i + .5) / n < b_ or b_ == 1.0) for i in range(n)]
        for a_, b_, c in bounds:
            if c in ("M", "F"):
                i = min(n - 1, int((a_ + b_) / 2 * n))
                if c not in seq[max(0, i - 1):i + 2]: seq[i] = c
        res[str(t0)] = {"start": ts, "end": te, "seq": [SHAPE[c] for c in seq], "codes": "".join(seq), "env": [float(x) for x in env]}
    json.dump(res, open(out, 'w'), indent=1)
    return res


VIS = json.load(open("/home/claude/e06g/e06_visemes.json")) if os.path.exists("/home/claude/e06g/e06_visemes.json") else None
_REF = {}


def shape_at(t0, t):
    v = VIS[str(t0)]
    if not (v["start"] <= t < v["end"]): return None
    i = min(len(v["seq"]) - 1, int((t - v["start"]) * 15))
    if CFG[t0][1] == 'flora':                                         # 31 Dec: her lips on consonants, the small round on E, the wide round on A/O
        seq = [2 if c in "AO" else 1 if c == "E" else 0 for c in v["codes"]]
    else:
        seq = list(v["seq"])
    for j in range(2, len(seq)):                                       # never three drawings alike in a row
        if seq[j] == seq[j - 1] == seq[j - 2]:
            seq[j] = (1 if seq[j] != 1 else 0) if CFG[t0][1] == 'flora' else (2 if seq[j] == 1 else 1)
    return seq[i]


def jaw(t0, t):
    v = VIS[str(t0)]; e = v["env"]; f = int((t - t0) * 30)
    amp = 4.5 if CFG[t0][0] in (4, 5, 6, 7) else 6.0               # about 3 px on the phone screen, waist or wide shot
    if t0 == 12.8: amp = 6.5                                         # Flora k07: her small mouth needs a little more jaw
    if t0 == 4.13: amp = 5.5                                          # Don k04: 58 % of frames moved, 60 needed (31 Dec)
    return amp * e[f] if 0 <= f < len(e) else 0.0


def _setup(t0, img):
    shot, who, (x0, y0, x1, y1), eyes, own, tracked = CFG[t0]
    r = img[y0:y1, x0:x1].astype(int)
    ring = np.ones(r.shape[:2], bool); ring[6:-6, 6:-6] = False
    # the drawn mouth: dark/red/white blob in the lower half of the head box, nearest its centre line
    skin = np.median(r[(r.max(2) - r.min(2) > 25) & (r.min(2) > 100)], 0)
    m = (np.abs(r - skin).max(2) > 45); m[:int(r.shape[0] * 0.45)] = False
    n, l, st, c = cv2.connectedComponentsWithStats(m.astype(np.uint8))
    guess = np.array([r.shape[1] * 0.5, r.shape[0] * 0.65])
    cand = [j for j in range(1, n) if 60 < st[j, 4] < 6000 and st[j, 2] < r.shape[1] * 0.6 and st[j, 3] < r.shape[0] * 0.4]
    j = min(cand, key=lambda j: np.hypot(*(c[j] - guess)))
    bx, by, bw, bh = st[j, :4]
    ctr = (x0 + bx + bw / 2, y0 + by + bh / 2)
    ebox = (x0 + bx - 6, y0 + by - 6, x0 + bx + bw + 6, y0 + by + bh + 6)
    tmpl = cv2.cvtColor(img[y0:y1, x0:x1], cv2.COLOR_BGR2GRAY) if tracked else None
    mm = cv2.dilate((l == j).astype(np.uint8), np.ones((5, 5), np.uint8))[by - 6:by + bh + 6, bx - 6:bx + bw + 6]
    own_rgba = np.dstack([img[y0 + by - 6:y0 + by + bh + 6, x0 + bx - 6:x0 + bx + bw + 6], mm * 255]).astype(np.uint8)
    _REF[t0] = dict(ctr=ctr, ebox=ebox, tmpl=tmpl, own_rgba=own_rgba, box=(x0, y0, x1, y1), who=who, eyes=eyes, own=own, last=(0, 0))


def apply(img, k, t):
    global VIS
    if VIS is None: VIS = json.load(open('/home/claude/e06g/e06_visemes.json'))
    for t0, cfg in CFG.items():
        if cfg[0] != k: continue
        s = shape_at(t0, t)
        if s is None:
            if not (cfg[1] == 'don' and cfg[4] == 2 and SHOT_SPAN[cfg[0]][0] <= t < SHOT_SPAN[cfg[0]][1]): continue
            s = 0                                                    # not speaking: lips shut (his own drawn mouth is open)
        if t0 not in _REF: _setup(t0, cv2.imread(f'/home/claude/e06g/lips_ref/{t0}.png'))   # frame at t0+0.3, where the box was measured
        R = _REF[t0]; dx = dy = 0
        if R['tmpl'] is not None:                                   # the head walks: find it again
            x0, y0, x1, y1 = R['box']
            sx0, sy0 = 0, max(0, y0 - 160)
            area = cv2.cvtColor(img[sy0:min(img.shape[0], y1 + 160), :], cv2.COLOR_BGR2GRAY)
            res = cv2.matchTemplate(area, R['tmpl'], cv2.TM_CCOEFF_NORMED); _, _, _, ml = cv2.minMaxLoc(res)
            dx, dy = sx0 + ml[0] - x0, sy0 + ml[1] - y0; R['last'] = (dx, dy)
        ids = DON_IDS[R['own']] if R['who'] == 'don' else FLO_IDS
        i = ids[s]
        step = int((t - VIS[str(t0)]['start']) * 15)                  # a third library mouth on every other drawing
        if t0 == 4.13 and s == 1 and step % 2: i = 82                  # Don k04: half 76 / 82
        if t0 == 12.8 and s == 2 and step % 2: i = 41                 # Flora k07: round 37 / open 41
        if t0 == 12.8 and s == 0 and step % 3 == 1: i = 37            # and a small round inside her lip runs
        e = R['ebox']; eb = (int(e[0] + dx), int(e[1] + dy), int(e[2] + dx), int(e[3] + dy))
        jy = jaw(t0, t)                                               # the jaw follows the take's loudness, 0-4 px at 1080
        ctr = (R['ctr'][0] + dx, R['ctr'][1] + dy + jy)
        o, _ = MO.erase(img, eb, (ctr[0], ctr[1] - jy))
        if i is None:
            rgba, sc = R['own_rgba'], 1.0
        else:
            rgba, lib_eyes = (MO.don_mouth if R['who'] == 'don' else MO.flora_mouth)(i)
            sc = R['eyes'] / lib_eyes * (1.35 if R['who'] == 'don' else 0.85)
            if R['who'] == 'flora' and s == 2 and i == 37: sc *= 1.6   # her open: her own red round, wider (an outlined mouth is another style)
        img = MO.paste(o, rgba, sc, ctr)
    return img
