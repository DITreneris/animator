"""Talk mouths for Gemini-painted stills (the series' practice: docs/rules-lipsync.md + the Don faces of E16).
A spoken line is three Gemini mouths of the same picture: closed / half / open ("talk triple", rv_don_faces.TALK_KEY).
Which one shows on each frame comes from the line's visemes: Kokoro's phonemes spread over the take's voiced span
(vowels longer, every m/b/p closed, f/v half), sampled on the 12 fps drawing grid (shapes hold 2 frames at 30 fps
or more), the mouth 2 frames ahead of the sound, back to closed within 3 frames of the end.
  keys = talk_keys(take, text, t0, n_frames)       # per 30 fps frame: 0 closed, 1 half, 2 open
  frame = apply(base, keys[i], (closed, half, open))  # each a (picture, alpha) mouth patch, or None to keep base"""
import numpy as np

SR, FPS, GRID = 48000, 30, 12
MAP = {"a": "A", "æ": "A", "ɐ": "A", "ɑ": "A", "ʌ": "A", "ə": "C", "ɛ": "E", "e": "E", "ɪ": "E", "i": "E",
       "ɜ": "E", "o": "O", "ɔ": "O", "u": "U", "ʊ": "U", "w": "U", "ɹ": "U", "p": "M", "b": "M", "m": "M",
       "f": "F", "v": "F"}
VOWELS = set("aæɐɑʌəɛeɪiɜoɔuʊ")
SKIP = set("ˈˌ.?!, ")
TALK_KEY = {"M": 0, "F": 1, "U": 1, "C": 1, "E": 1, "A": 2, "O": 2}   # as rv_don_faces.TALK_KEY
LEAD = 2                                                              # frames the mouth leads the sound


def phones(text, ipa=None):
    """ipa: the line's own phonemes when the engine's reading is wrong (RECORD! as the verb)."""
    import sound_iwry as si
    out = []
    for ch in (ipa or si.K.tokenizer.phonemize(text, "en-us")):
        if ch == "ː" and out:
            out[-1][1] += 1.0
        elif ch not in SKIP:
            out.append([MAP.get(ch, "C"), 2.2 if ch in VOWELS else (1.3 if MAP.get(ch) == "M" else 1.0)])
    return out


def voiced_span(a, thr=0.12):
    hop = SR // FPS
    e = np.array([np.sqrt(np.mean(a[i * hop:(i + 1) * hop] ** 2)) for i in range(len(a) // hop)])
    on = np.flatnonzero(e > thr * e.max())
    return on[0] / FPS, (on[-1] + 1) / FPS


def talk_keys(take, text, t0, n_frames):
    """per-frame 0/1/2 for a take placed at t0 (s) in a shot of n_frames."""
    return np.array([TALK_KEY.get(c, 0) for c in viseme_codes(take, text, t0, n_frames)])


def viseme_codes(take, text, t0, n_frames, ipa=None):
    """per-frame viseme code ("" = rest, M C E A O U F), for a library of mouths (Mom M065-M080)."""
    keys = [""] * n_frames
    ts, te = voiced_span(take)
    ts += t0; te += t0
    s0, s1 = int(round(ts * GRID)), max(int(round(te * GRID)), int(round(ts * GRID)) + 1)
    ph = phones(text, ipa); total = sum(w for _, w in ph)
    bounds, acc = [], 0.0
    for code, w in ph:
        bounds.append((acc / total, (acc + w) / total, code)); acc += w
    n = s1 - s0
    seq = [next(c for a, b, c in bounds if a <= (i + 0.5) / n < b or b == 1.0) for i in range(n)]
    for a, b, code in bounds:                                         # every m/b/p keeps a drawing
        if code == "M":
            i = min(n - 1, int((a + b) / 2 * n))
            if "M" not in seq[max(0, i - 1):i + 2]:
                seq[i] = "M"
    for i, code in enumerate(seq):
        f0 = int(round((s0 + i) / GRID * FPS)) - LEAD
        f1 = int(round((s0 + i + 1) / GRID * FPS)) - LEAD
        for f in range(max(0, f0), max(0, min(n_frames, f1))):
            keys[f] = code
    return keys


def apply(base, key, triple):
    p = triple[key]
    if p is None:
        return base
    pic, a = p
    return (base * (1 - a) + pic * a).astype(np.uint8)
