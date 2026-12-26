"""One Star V33j (Tomas 23 Dec /grill-me "Rašymas tęsiasi"): the two update screens become one action split by Pam's
shot. 6.2: the red strike runs across "My lawyer will call." (left to right), UPDATE: comes, "Pam" is typed with a
blinking cursor. 6.3b-a: " found it." is typed after "Pam", then a POSTED pill pops. Both on the approved stills
(I-6.2_check, v31 61.7); nothing redrawn but the letters' reveal. Opt-in: os32_anim.s6 calls s62() / s63ba()."""
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

BG = np.array([242, 243, 250])
PURPLE = (140, 40, 115)


def _load(path):
    return np.asarray(Image.open(path).convert("RGB").resize((1080, 1920))).copy()


def _unstruck(a, bands):
    """the screen with its red strike lines inpainted away (inside the given y bands)"""
    m = np.zeros(a.shape[:2], np.uint8)
    g = a.astype(int)
    red = (g[..., 0] > 170) & (g[..., 1] < 120) & (g[..., 2] < 120)
    for y0, y1 in bands:
        m[y0:y1][red[y0:y1]] = 255
    m = cv2.dilate(m, np.ones((5, 5), np.uint8))
    return cv2.inpaint(a, m, 4, cv2.INPAINT_TELEA), m > 0


def _hide(a, box, x_from):
    """blank a text box right of x_from with the screen's paper"""
    x0, y0, x1, y1 = box
    b = a.copy()
    if x_from < x1:
        b[y0:y1, max(x0, int(x_from)):x1] = BG
    return b


def _letters(a, box):
    """the right edge of each typed letter in a text box (columns of purple ink split by gaps)"""
    x0, y0, x1, y1 = box
    g = a[y0:y1, x0:x1].astype(int)
    ink = ((g[..., 0] > 95) & (g[..., 1] < 110) & (g[..., 2] > 70) & (g[..., 0] - g[..., 1] > 40)).any(0)
    edges, on = [], False
    for x, v in enumerate(ink):
        if v and not on:
            on = True
        if on and not v:
            on = False; edges.append(x0 + x)
    return edges


def _snap(px, edges, start):
    """whole letters only: the edge of the last letter that px has passed"""
    done = [e for e in edges if e <= px + 12]
    return (done[-1] + 3) if done else start


def _cursor(a, x, y0, y1, on):
    if on:
        a[y0:y1, int(x):int(x) + 7] = PURPLE
    return a


def _ease(u):
    u = max(0.0, min(1.0, u))
    return u * u * (3 - 2 * u)


def s62(path, n=30):
    """6.2 typed: strike f0-12, UPDATE: from f10, "Pam" f13-25, the cursor blinking after"""
    a = _load(path)
    bands = ((945, 995), (1015, 1065))
    clean, red = _unstruck(a, bands)
    upd = (170, 1120, 500, 1185)                                      # UPDATE:
    pam = (170, 1205, 400, 1305)                                      # Pam
    PE = _letters(a, pam)
    out = []
    for i in range(n):
        f = a.copy()
        for k, (y0, y1) in enumerate(bands):                         # the strike grows left to right
            px = 160 + 420 * _ease((i - 4 * k) / 8.0)
            sl = (slice(y0, y1), slice(int(px), 1080))
            f[sl] = np.where(red[sl][..., None], clean[sl], f[sl])
        if i < 10:
            f = _hide(f, upd, 0)
        px = _snap(176 + (390 - 176) * ((i - 13) / 12.0), PE, 176) if i >= 13 else 176
        f = _hide(f, pam, px)
        f = _cursor(f, px + 4, 1215, 1295, i >= 10 and (i // 5) % 2 == 0)
        out.append(Image.fromarray(f))
    return out


def s63ba(img, n=33):
    """6.3b-a: " found it." typed after "Pam" f2-20, the cursor, then the POSTED pill pops at f22"""
    a = np.asarray(img.convert("RGB").resize((1080, 1920))).copy()
    box = (384, 1205, 860, 1305)
    out = []
    try:
        fnt = ImageFont.truetype("DejaVuSans-Bold.ttf", 40)
    except OSError:
        fnt = ImageFont.load_default()
    E = _letters(a, box)
    for i in range(n):
        px = _snap(384 + (860 - 384) * ((i - 2) / 18.0), E, 384) if i >= 2 else 384
        f = _hide(a, box, px)
        if i < 22:
            f = _cursor(f, px + 2, 1215, 1295, (i // 5) % 2 == 0)
        im = Image.fromarray(f)
        if i >= 22:                                                   # POSTED: a green pill with a tick, pops in
            u = min(1.0, (i - 21) / 3.0); s = 1 + 0.25 * (1 - u) * (u < 1)
            d = ImageDraw.Draw(im)
            cx, cy, w, h = 700, 1560, 300 * s, 84 * s   # inside the reply row, above the bottom dead zone
            d.rounded_rectangle((cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), radius=h / 2, fill=(40, 160, 90),
                                outline=(30, 25, 22), width=4)
            d.text((cx, cy), "\u2713 POSTED", fill=(255, 255, 255), font=fnt, anchor="mm")
        out.append(im)
    return out
