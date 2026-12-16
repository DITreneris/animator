"""Coming to the Meeting: mouths and blinks over the animatic's frames (16 Dec, ledger 162; grill: "burnos +
mirksėjimas dialoguose", A).

The shapes are the series' own (iwry_mouths: M closed, A open, E wide, O round, U small round, F lip under teeth,
C small open with teeth), drawn at the size of each face as measured on that shot's still (FACES), over a patch of
the face's own skin. The codes come from sound_bc.visemes (12 a second, the take's phones spread over its voiced span),
closed wherever the take is silent (a pause inside a line). Blinks: 3 frames, every 2.6-3.8 s, per face.
"""
import math
import numpy as np
import cairo
import soundfile as sf

import sound_bc as bc

SR = 48000
# sid -> who -> dict(mouth=(x, y), w=half width of the talking mouth, erase=(rx, ry), lip=lip colour or None,
#                   eyes=[(x, y, rx, ry)], skin=None (sampled))
RED = (0.86, 0.10, 0.12)
FACES = {
    "2.2b": {"client": dict(mouth=(420, 449), w=21, erase=(50, 15), lip=None, eyes=[(381, 374, 19, 17), (448, 371, 18, 16)]),
             "sofia": dict(mouth=(75, 635), w=18, erase=(33, 15), lip=RED, eyes=[(42, 572, 22, 21), (104, 572, 21, 21)], lid=1.5, lash=True)},
    # 17 Dec (ledger 164): every dialogue still, measured on the plain still at 540 (2x grid crops)
    "1.5b": {"sofia": dict(mouth=(380, 601), w=18, erase=(33, 15), lip=RED, eyes=[(348, 555, 22, 21), (405, 556, 22, 21)], lid=1.5, lash=True)},
    "3.6b": {"pam": dict(mouth=(73, 253), w=10, erase=(17, 7), lip=None, eyes=[(54, 226, 11, 7), (90, 227, 11, 7)], lid=1.1)},
    "2.5": {"sofia": dict(mouth=(75, 556), w=13, erase=(24, 11), lip=RED, eyes=[(57, 527, 11, 10), (91, 527, 11, 10)], lid=1.5, lash=True),
            "client": dict(mouth=(268, 455), w=11, erase=(28, 9), lip=None, eyes=[(241, 422, 9, 8), (275, 421, 9, 8)])},
    # 2.5 pushed in on the Client (ledger 167; stills/ctm_still_2_5_push.py, WINDOW (125, 216, 365, 643), zoom 2.25)
    "2.5p": {"client": dict(mouth=(322, 538), w=25, erase=(63, 20), lip=None, eyes=[(261, 464, 20, 18), (337, 461, 20, 18)])},
    "K1a": {"don": dict(mouth=(257, 325), w=13, erase=(22, 12), lip=None, eyes=[], ang=-27)},          # asleep: no blink
    "1.7": {"father": dict(mouth=(270, 519), w=8, erase=(16, 7), lip=None, eyes=[(255, 495, 8, 6), (290, 494, 8, 6)], blink=False)},
    "3.2b": {"don": dict(mouth=(244, 565), w=9, erase=(15, 9), lip=None, eyes=[], ang=-27)},
    "3.3b": {"pam": dict(mouth=(223, 414), w=15, erase=(25, 9), lip=None, eyes=[(204, 379, 15, 8), (257, 379, 15, 8)], lid=1.1)},   # her eyes sit over the rims
    "2.3c": {"client": dict(mouth=(410, 455), w=16, erase=(38, 12), lip=None, eyes=[(377, 397, 14, 12), (427, 397, 14, 12)]),
             "sofia": dict(mouth=(192, 604), w=16, erase=(30, 14), lip=RED, eyes=[(164, 557, 20, 19), (217, 557, 20, 19)], lid=1.5, lash=True)},
}
SIZES = {"A": (0.75, 0.9), "E": (1.0, 0.45), "O": (0.62, 0.7), "U": (0.4, 0.45), "F": (0.85, 0.33), "C": (0.75, 0.45)}
_cache = {}


def codes(key, take, text):
    """the line's mouth codes on a 12 fps grid from the take's first sample; closed where the take is silent"""
    k = (key, take)
    if k not in _cache:
        a, sr = sf.read("ctm_voices/%s_%s.wav" % (key, take))
        seq = bc.visemes(a, text)
        n = int(0.02 * sr)
        e = np.sqrt(np.convolve(a ** 2, np.ones(n) / n, mode="same"))
        thr = 0.1 * e.max()
        for i in range(len(seq)):
            j0, j1 = int(i / 12 * sr), int((i + 1) / 12 * sr)
            if seq[i] and e[j0:j1].max(initial=0) < thr:
                seq[i] = "M"
        _cache[k] = seq
    return _cache[k]


def _skin(arr, x, y, rx, ry):
    """the face's own skin: the median of light, warm pixels around the patch"""
    h, w, _ = arr.shape
    x0, x1 = max(0, int(x - rx * 1.8)), min(w, int(x + rx * 1.8))
    y0, y1 = max(0, int(y - ry * 2.5)), min(h, int(y + ry * 2.5))
    p = arr[y0:y1, x0:x1].reshape(-1, 3).astype(float)
    ok = (p[:, 0] > p[:, 2] + 25) & (p.sum(1) > 300) & (p.min(1) < 235)          # warm and light, not white (Pam's pale skin is R 255)
    p = p[ok] if ok.sum() > 20 else p
    return tuple(np.median(p, axis=0) / 255.0)


def _ellipse(c, x, y, rx, ry):
    c.save(); c.translate(x, y); c.scale(rx, ry); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()


def draw_mouth(c, f, code, skin):
    if f.get("ang"):                                             # a head lying on its side: draw level, turned
        c.save(); c.translate(*f["mouth"]); c.rotate(math.radians(f["ang"]))
        _draw_mouth(c, dict(f, mouth=(0, 0), ang=0), code, skin); c.restore(); return
    _draw_mouth(c, f, code, skin)


def _draw_mouth(c, f, code, skin):
    x, y = f["mouth"]; ex, ey = f["erase"]; w = f["w"]
    INK = (0.16, 0.11, 0.09)
    c.set_source_rgb(*skin); _ellipse(c, x, y, ex, ey); c.fill()
    lip = f.get("lip")
    if code in ("", "M"):
        if lip:
            c.set_source_rgb(*lip); _ellipse(c, x, y, w * 1.1, w * 0.38); c.fill()
        c.set_source_rgb(*INK); c.set_line_width(max(1.6, w * 0.16)); c.set_line_cap(1)
        c.move_to(x - w * 1.1, y); c.curve_to(x - w * 0.4, y + w * 0.15, x + w * 0.4, y + w * 0.15, x + w * 1.1, y); c.stroke()
        return
    sx, sy = SIZES[code]
    rw, rh = w * sx, w * sy
    _ellipse(c, x, y, rw, rh)
    c.set_source_rgb(0.40, 0.07, 0.08); c.fill_preserve()
    c.set_source_rgb(*(lip or INK)); c.set_line_width(max(1.8, w * (0.28 if lip else 0.17))); c.stroke()
    if code in ("E", "F", "C"):
        c.save(); _ellipse(c, x, y, rw * 0.82, rh * 0.82); c.clip()
        c.set_source_rgb(1, 1, 1); c.rectangle(x - rw, y - rh, 2 * rw, rh * (0.75 if code == "F" else 0.55)); c.fill()
        c.restore()
    if code in ("A", "O"):
        c.save(); c.translate(x, y + rh * 0.55); c.scale(rw * 0.55, rh * 0.3); c.arc(0, 0, 1, math.pi, 2 * math.pi)
        c.restore(); c.set_source_rgb(0.80, 0.33, 0.35); c.fill()


def draw_blink(c, f, skin):
    INK = (0.16, 0.11, 0.09)
    for x, y, rx, ry in f["eyes"]:
        k = f.get("lid", 1.32)
        c.set_source_rgb(*skin); _ellipse(c, x, y, rx * k, ry * min(k, 1.32)); c.fill()
        c.set_source_rgb(*INK); c.set_line_width(max(2.0, rx * 0.16)); c.set_line_cap(1)
        c.move_to(x - rx, y); c.curve_to(x - rx * 0.4, y + ry * 0.45, x + rx * 0.4, y + ry * 0.45, x + rx, y); c.stroke()
        if f.get("lash"):                                        # her lashes stay on the shut lid, outer corner
            side = 1 if x > f["mouth"][0] else -1
            for a in (0.55, 0.85):
                px = x + side * rx * a; py = y + ry * 0.18 * (1 - a)
                c.move_to(px, py); c.line_to(px + side * rx * 0.25, py + ry * 0.35); c.stroke()


def blinking(sid, who, t_in):
    """3 frames every 2.6-3.8 s, a different phase per face"""
    seed = sum(map(ord, sid + who))
    period = 2.6 + (seed % 12) / 10.0
    phase = (t_in + (seed % 17) / 10.0) % period
    return phase < 0.1


def apply(arr, sid, t_in, lines):
    """arr: HxWx3 uint8 (the frame as drawn), t_in: seconds into the shot, lines: the shot's lines (with 'who',
    'key', 'take', 'text', 'at'). Returns a new array."""
    if sid not in FACES:
        return arr
    h, w, _ = arr.shape
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, w, h)
    buf = np.ndarray((h, w, 4), np.uint8, surf.get_data())
    buf[..., 0] = arr[..., 2]; buf[..., 1] = arr[..., 1]; buf[..., 2] = arr[..., 0]
    surf.mark_dirty()
    c = cairo.Context(surf)
    for who, f in FACES[sid].items():
        skin = f.get("skin") or _skin(arr, *f["mouth"], *f["erase"])
        code = None
        for l in lines:
            if l.get("who") == who:
                seq = codes(l["key"], l["take"], l["text"])
                i = math.floor((t_in - l["at"]) * 12)          # floor: int() opened the mouth a frame before the line
                if 0 <= i < len(seq):
                    code = seq[i] or "M"
        if code and code != "M":
            draw_mouth(c, f, code, skin)
        if f["eyes"] and f.get("blink", True) and blinking(sid, who, t_in):   # 1.7: the motion test has his own blink
            eskin = f.get("eskin") or _skin(arr, f["eyes"][0][0], f["eyes"][0][1] + f["eyes"][0][3] * 1.6,
                                             f["eyes"][0][2], f["eyes"][0][3] * 0.6)
            draw_blink(c, f, eskin)
    surf.flush()
    out = np.empty_like(arr)
    out[..., 0] = buf[..., 2]; out[..., 1] = buf[..., 1]; out[..., 2] = buf[..., 0]
    return out
