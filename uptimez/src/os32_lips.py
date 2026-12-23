"""One Star v32 (Tomas 22 Dec 17:56 "lip sync"): mouths driven by the takes themselves. Each line's take (the one the
mix plays: os32_mix.TAKES / TAKE_OVERRIDE) gives its loudness per 1/30 s; that picks
  - Don's Gemini talk triples (closed / half / open) where his face has one (1.4, 2.1, 3.1), and
  - the series' coded mouth shapes (iwry_mouths: M closed, C small, E wide, O round, A open) laid over the face where it
    has none: Pam, the Client, Sofía (her red lips) and Don's painted faces without a triple (5.4d, 3.3).
Opt-in: os32_anim's hold(lips=...) and its key shots call it; nothing else changes."""
import math
import os
import numpy as np
import soundfile as sf
import cairo
from PIL import Image

import kit
import iwry_mouths as im
import os32_mix as MX

FPS = 30
_ENV = {}
# where the mouth sits under the logged head centre, and its size, in head radii (measured 22 Dec on 4.1, 6.3b-b, 6.5,
# 5.4d); lips: Sofía's red
WHO = {"pam": dict(dy=0.72, w=0.50, lip=None), "client": dict(dy=0.60, w=0.42, lip=None),
       "sofia": dict(dy=0.78, w=0.56, lip=(0.82, 0.10, 0.14)), "don": dict(dy=0.685, w=0.52, lip=None)}


def env(key):
    """loudness 0..1 per 1/30 s of line `key` (its own peak = 1), lightly smoothed"""
    if key not in _ENV:
        p = MX.TAKE_OVERRIDE.get(key) or os.path.join(MX.TAKES, key + ".wav")
        x, sr = sf.read(p)
        if x.ndim > 1:
            x = x.mean(1)
        hop = sr // FPS
        r = np.array([np.sqrt(np.mean(x[i:i + hop] ** 2)) for i in range(0, len(x) - hop + 1, hop)])
        r = np.convolve(r, [0.25, 0.5, 0.25], mode="same")
        _ENV[key] = r / (r.max() + 1e-9)
    return _ENV[key]


def level(key, t):
    """the line's loudness at t seconds into it (0 outside)"""
    if t < 0:
        return 0.0
    e = env(key); i = int(t * FPS)
    return float(e[i]) if i < len(e) else 0.0


def triple(a):
    """0 closed, 1 half, 2 open"""
    return 0 if a < 0.15 else (1 if a < 0.55 else 2)


def code(a, i):
    """a viseme for loudness a; mid levels alternate wide and round every few frames so it reads as words"""
    if a < 0.15:
        return "M"
    if a < 0.38:
        return "C"
    if a < 0.68:
        return "O" if (i // 3) % 3 == 2 else "E"
    return "A" if (i // 2) % 3 != 2 else "E"                     # a held loud vowel still moves: a beat of E


def draw(img, head, who, c_):
    """the mouth `c_` over the face of a head dict (540 space, os32_stop3.HEADS) in a 1080 x 1920 PIL image"""
    if c_ is None:
        return img
    w = WHO[who]
    hx, hy, r = head["x"] * 2, head["y"] * 2, head["r"] * 2
    mx, my = hx, hy + w["dy"] * r
    s = w["w"] * r / 26.0                                         # iwry's mouths are ~26 units across (erase 19+)
    pts = [(mx + dx * r, my + dy_ * r) for dx in (-0.36, -0.30, 0.30, 0.36) for dy_ in (-0.22, -0.12)]
    skin = tuple(int(v) for v in np.median([img.getpixel((int(x), int(y)))[:3] for x, y in pts], axis=0))   # the
    # cheek's tone (a single sample hit the Client's stubble lines and painted a dark patch)
    W, H = img.size
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    a = np.ndarray((H, surf.get_stride() // 4, 4), np.uint8, surf.get_data())
    rgba = np.asarray(img.convert("RGBA"))
    a[:, :W, 0], a[:, :W, 1], a[:, :W, 2], a[:, :W, 3] = rgba[..., 2], rgba[..., 1], rgba[..., 0], 255
    surf.mark_dirty()
    c = cairo.Context(surf)
    c.translate(mx, my); c.scale(s, s)
    k = kit.Ctx(c, 0)
    sk = tuple(v / 255.0 for v in skin[:3])
    im.mouth(k, 0, 0, c_, sk, lip_col=w["lip"], erase=(16, 9), seed=5)
    surf.flush()
    b = np.ndarray((H, surf.get_stride() // 4, 4), np.uint8, surf.get_data())[:, :W]
    return Image.fromarray(np.dstack([b[..., 2], b[..., 1], b[..., 0]]).copy(), "RGB")
