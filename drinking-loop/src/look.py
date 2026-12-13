"""ONE MORE.: the look shared with LAST ONE - wall continued above the picture, the series title,
the maker's plate, grain, the breathing camera (adapted from smoking-loop/src/rig.py)."""
import os
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

FONT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "fonts", "Cinzel.ttf")
SHIFT = 150                                          # picture moved down: room for the title above the brain
TITLE = "ONE MORE."


def smooth(x): x = np.clip(x, 0, 1); return x * x * (3 - 2 * x)


def wall_fill(img, S):
    """The picture moves down S px; the rows above are the wall, continued: the colour of the top
    rows, blurred along the row, plus the wall's own grain."""
    H, W = img.shape[:2]
    out = np.zeros_like(img); out[S:] = img[:H - S]
    base = cv2.GaussianBlur(img[0:10].mean(0, keepdims=True), (0, 0), 30)
    t0 = img[0:60, 170:430]; t0 = t0 - cv2.GaussianBlur(t0, (0, 0), 6)                 # plain wall, above the string
    t0 = np.concatenate([t0, t0[::-1]], 0)
    tex = np.concatenate([t0] * (S // len(t0) + 1), 0)[:S]
    tex = np.concatenate([tex, tex[:, ::-1]] * (W // (2 * tex.shape[1]) + 1), 1)[:, :W]
    top = np.repeat(base, S, 0) + tex[::-1]
    top *= np.linspace(0.92, 1.0, S, dtype=np.float32)[:, None, None]
    out[:S] = top
    k = 10
    for i in range(k):
        t = (i + 1) / (k + 1)
        out[S + i] = out[S + i] * t + top[-1] * (1 - t)
    return out


def title_layer():
    ink = Image.new("L", (1080, 1920), 0); d = ImageDraw.Draw(ink)
    f = ImageFont.truetype(FONT, 86)
    try: f.set_variation_by_name("Black")
    except Exception: pass
    text, tr = TITLE, 0.10
    w = sum(d.textlength(ch, font=f) * (1 + tr) for ch in text) - d.textlength(text[-1], font=f) * tr
    x = 540 - w / 2
    for ch in text:
        d.text((x, 122), ch, font=f, fill=255); x += d.textlength(ch, font=f) * (1 + tr)
    I = np.asarray(ink, np.float32) / 255
    r = np.random.default_rng(21)
    low = cv2.GaussianBlur(r.uniform(0, 1, (1920, 1080)).astype(np.float32), (0, 0), 9); low = (low - low.min()) / (low.max() - low.min())
    fine = cv2.GaussianBlur(r.uniform(0, 1, (1920, 1080)).astype(np.float32), (0, 0), 1.3); fine = (fine - fine.min()) / (fine.max() - fine.min())
    edge = cv2.GaussianBlur(I, (0, 0), 1.6)
    a = np.clip(cv2.GaussianBlur(I, (0, 0), 0.5) * 1.05 - 0.55 * np.clip(fine - 0.62, 0, 1) * (1.25 - edge), 0, 1)
    sh = lambda dx, dy, s_: cv2.GaussianBlur(np.roll(np.roll(I, dy, 0), dx, 1), (0, 0), s_)
    col = np.array([137, 186, 210], np.float32)[None, None, :] * (0.94 + 0.12 * low[..., None])
    under = [(sh(3, 3, 1.3) * 0.85, np.array([9, 18, 28], np.float32)), (sh(-1, -1, 0.6) * 0.55, np.array([184, 224, 240], np.float32))]
    ys, xs = np.where(I > 0.1); blk = np.zeros((1920, 1080), np.float32)
    blk[ys.min() - 20:ys.max() + 14, xs.min() - 26:xs.max() + 26] = 1
    dark = cv2.GaussianBlur(blk, (0, 0), 30)[..., None] * 0.55          # gold on a lit ochre wall: darker block
    return a[..., None], col, under, dark, (xs.min(), ys.min(), xs.max(), ys.max())


def credit_plate(img, cx=418, cy=1013, text="PROMPTANATOMY.APP", size=14):
    """The maker's plate (docs/rules-loops.md), as on pain and nose: engraved brass across the crown rail of the chest
    cabinet, the rod passing behind it (the ledge at the bottom falls in the caption band)."""
    rng = np.random.default_rng(11)
    f = ImageFont.truetype(FONT, size); tr = 1.8
    d0 = ImageDraw.Draw(Image.new("L", (8, 8)))
    ws = [d0.textlength(ch, font=f) for ch in text]
    tw = sum(ws) + tr * (len(text) - 1)
    pw, ph = int(tw + 30), 24
    x0, y0 = int(cx - pw / 2), int(cy - ph / 2)
    yy, xx = np.mgrid[0:ph, 0:pw].astype(np.float32)
    under = cv2.GaussianBlur(img[y0:y0 + ph, x0:x0 + pw].mean(2), (0, 0), 14)
    light = 0.80 + 0.20 * under / (under.mean() + 1e-6)
    mott = cv2.GaussianBlur(rng.normal(0, 1, (ph, pw)).astype(np.float32), (0, 0), 4)
    mott = mott / (np.abs(mott).max() + 1e-6)
    fine = cv2.GaussianBlur(rng.normal(0, 1, (ph, pw)).astype(np.float32), (0, 0), 0.8) * 0.05
    tone = (0.92 + 0.14 * mott + fine) * light * (1.06 - 0.16 * yy / ph)
    brass = np.stack([52 * tone, 88 * tone, 126 * tone], 2)
    green = np.clip(mott - 0.35, 0, 1)[..., None] * 0.55
    brass = brass * (1 - green) + np.array([58, 84, 70], np.float32) * green * light[..., None]
    m = Image.new("L", (pw, ph), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, pw - 1, ph - 1), 3, fill=255)
    al = np.asarray(m).astype(np.float32) / 255
    inner = np.asarray(m.filter(ImageFilter.GaussianBlur(2.5))).astype(np.float32) / 255
    brass *= (0.50 + 0.50 * np.clip(inner * 1.25, 0, 1))[..., None]
    brass[1, 3:-3] *= 1.35; brass[2:-2, 1] *= 1.2; brass[-2, 3:-3] *= 0.6; brass[2:-2, -2] *= 0.7
    t = Image.new("L", (pw, ph), 0); d = ImageDraw.Draw(t)
    x = (pw - tw) / 2
    for ch, w in zip(text, ws):
        d.text((x, ph / 2 - size * 0.72), ch, font=f, fill=255); x += w + tr
    ta = np.asarray(t).astype(np.float32) / 255
    lip = np.clip(np.roll(ta, (1, 1), (0, 1)) - ta, 0, 1)[..., None]
    shade = np.clip(np.roll(ta, (-1, -1), (0, 1)) - ta, 0, 1)[..., None]
    brass = brass * (1 + 0.68 * lip) * (1 - 0.30 * shade)
    brass = brass * (1 - 0.97 * ta[..., None]) + np.array([6, 11, 18], np.float32) * 0.97 * ta[..., None]
    for sx in (9, pw - 10):
        cv2.circle(brass, (sx, ph // 2), 3, (30, 54, 80), -1, cv2.LINE_AA)
        cv2.circle(brass, (sx - 1, ph // 2 - 1), 1, (96, 150, 190), -1, cv2.LINE_AA)
        cv2.circle(brass, (sx, ph // 2), 4, (16, 28, 40), 1, cv2.LINE_AA)
    sh = np.zeros(img.shape[:2], np.float32); sh[y0 + 2:y0 + ph + 2, x0 + 1:x0 + pw + 1] = al
    img *= (1 - 0.6 * cv2.GaussianBlur(sh, (0, 0), 2.0))[..., None]
    reg = img[y0:y0 + ph, x0:x0 + pw]
    img[y0:y0 + ph, x0:x0 + pw] = reg * (1 - al[..., None]) + brass * al[..., None]
    return img


TL = None
GR = cv2.GaussianBlur(np.random.default_rng(7).normal(0, 1, (1920, 1080)).astype(np.float32) * 18, (0, 0), 0.7)
CAM_ANCHOR = (470.0, 300.0 + SHIFT)                  # the forehead, between the brain and the eye: the face barely moves, the brain stays near the title


_VIG = None


def grade(can, g):
    """The colour follows the drink. Always: a soft oval vignette. g > 0 warm (the reward: amber, a little
    bloom on the brightest parts); g < 0 cool (the refusal: sober, a touch grey and blue)."""
    global _VIG
    H, W = can.shape[:2]
    if _VIG is None:
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        r = np.sqrt(((xx - W / 2) / (W * 0.62)) ** 2 + ((yy - H * 0.45) / (H * 0.62)) ** 2)
        _VIG = (1 - 0.30 * smooth((r - 0.55) / 0.6))[..., None]
    can = can * _VIG
    if g > 0.005:
        lum = can.mean(2, keepdims=True)
        bloom = cv2.GaussianBlur(np.clip(lum - 150, 0, None), (0, 0), 14)[..., None] * 0.5 * g
        can = can * (1 + g * np.array([-0.06, 0.0, 0.08], np.float32)) + bloom * np.array([0.6, 0.85, 1.0], np.float32)
    elif g < -0.005:
        k = -g
        lum = can.mean(2, keepdims=True)
        can = can * (1 - 0.30 * k) + lum * 0.30 * k
        can = can * (1 + k * np.array([0.05, 0.0, -0.05], np.float32)) * (1 - 0.06 * k)
    return can


def finish(can, z=1.0, g=0.0):
    global TL
    if TL is None: TL = title_layer()
    TA, TC, TU, TD, _ = TL
    can = wall_fill(can, SHIFT)
    if abs(z - 1) > 1e-4:                                                      # every edge moves outward: nothing to paint
        ax, ay = CAM_ANCHOR
        M = np.float32([[z, 0, ax * (1 - z)], [0, z, ay * (1 - z)]])
        can = cv2.warpAffine(can, M, (can.shape[1], can.shape[0]), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
    can = grade(can, g)                                                        # the title, laid on after, never changes colour
    im = Image.fromarray(np.clip(can, 0, 255).astype(np.uint8))
    o = np.asarray(im.filter(ImageFilter.UnsharpMask(1.0, 60, 2)), np.float32)
    o = o * (1 - TD)
    for m, cc in TU: o = o * (1 - m[..., None]) + cc * m[..., None]
    o = o * (1 - TA) + TC * TA + GR[..., None] * 0.30
    return np.clip(o, 0, 255).astype(np.uint8)


