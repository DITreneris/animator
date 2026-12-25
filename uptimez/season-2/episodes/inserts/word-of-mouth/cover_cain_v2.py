"""Vote for Cain: the cover after the outside audit (Tomas, 23 Dec 20:29): B's headline, C's colours and her glare, the candidate monumental, a flat campaign poster.
D campaign letters (Anton, cream) / E the same picture with the series' own gold title. The audit's three stars and second slogan stay out (no country, D104; one headline).
    RW=/tmp/rw E02_CUT=... python3 cover_cain_v2.py -> covers/cover_cain_D_v2.png, _E_v2.png + checks"""
import os, math, cv2, numpy as np
import cover_cain_v1 as C1
A, HC, OUT, W, HH = C1.A, C1.HC, C1.OUT, C1.W, C1.HH; NAVY, RED, CREAM, INK = [tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)) for h in ("173D83", "BC292E", "F2E3C4", "14192B")]


def ground():
    def f(c):
        for x, col, hi in ((0, NAVY, (.125, .285, .60)), (540, RED, (.80, .215, .235))):
            c.save(); c.rectangle(x, 0, 540, HH); c.clip(); c.set_source_rgb(*col); c.paint(); c.set_source_rgb(*hi)
            for i in range(24):
                a = (i * 15 + 3.75) * math.pi / 180; c.move_to(540, 1060); c.line_to(540 + 2300 * math.cos(a), 1060 + 2300 * math.sin(a)); c.line_to(540 + 2300 * math.cos(a + math.pi / 24), 1060 + 2300 * math.sin(a + math.pi / 24)); c.close_path(); c.fill()
            c.restore()
    return A.ink(np.zeros((HH, W, 3), np.uint8), f)


def mike():
    """his own bust from the sheet, the frayed ink at the tip of the wave drawn again."""
    s = C1.SOT.copy(); s[1040:1160, 442:452] = s[1000, 460]; s[960:1536] = A.ink(s[960:1536].copy(), lambda c: (c.set_line_cap(1), c.set_line_join(1), c.move_to(415, 81), c.curve_to(433, 101, 440, 128, 439, 152), c.curve_to(438, 170, 430, 186, 418, 193), c.set_source_rgb(.18, .11, .12), c.set_line_width(7.2), c.stroke())); c = C1.SU.PT.cut(s, 20, 985, 470, 1498, 9); return C1.tail(C1.SU.trim(c), 700)


def sticker(c, w):
    """a cream paper edge, as on a printed poster."""
    c = cv2.copyMakeBorder(c, w + 4, 0, w + 4, w + 4, cv2.BORDER_CONSTANT, value=(0, 0, 0, 0)); a = cv2.dilate(c[..., 3], cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * w + 1,) * 2)); a = cv2.GaussianBlur(a, (0, 0), .8).astype(np.float32)[..., None] / 255; k = c[..., 3:].astype(np.float32) / 255; rgb = c[..., :3] * k + np.float32([v * 255 for v in CREAM[::-1]]) * (1 - k); return np.dstack([rgb, a * 255]).clip(0, 255).astype(np.uint8)


def poster(series):
    im = A.ink(ground(), lambda c: (c.rectangle(34, 34, W - 68, HH - 68), c.set_source_rgb(*CREAM), c.set_line_width(10), c.stroke())); im = C1.put(im, sticker(mike(), 6), 1.70, 560, 742); im = C1.put(im, sticker(C1.suzan(5), 7), 1.24, 262, 1186)      # she stands over the border
    if series:
        return HC.title(HC.title(im, "VOTE FOR", size=165, y=398), "CAIN.", size=340, y=690)

    def letters(c):
        c.select_font_face("Anton", 0, 0); c.set_line_join(1)
        for s, z, y in (("VOTE FOR", 158, 396), ("CAIN", 352, 734)):
            c.set_font_size(z); w = c.text_extents(s).x_advance; c.new_path(); c.save(); sx = 1.16 if s == "CAIN" else 1.0; c.translate(540 - w * sx / 2, y); c.scale(sx, 1); c.move_to(0, 0); c.text_path(s); c.restore(); c.set_source_rgb(*INK); c.set_line_width(26 if s == "CAIN" else 20); c.stroke_preserve(); c.set_source_rgb(*CREAM); c.fill()
    return A.ink(im, letters)


if __name__ == "__main__":
    R = []; g = lambda i: cv2.resize(i, (540, 960), interpolation=cv2.INTER_AREA); t = lambda i: cv2.resize(i, (120, 213), interpolation=cv2.INTER_AREA)
    for n, s in (("D", False), ("E", True)):
        im = poster(s); cv2.imwrite(os.path.join(OUT, "cover_cain_%s_v2.png" % n), im); HC.checks("cain_%s" % n, im); R.append(im)
    old = [cv2.imread(os.path.join(OUT, "cover_cain_%s_v1.png" % n)) for n in "ABC"]; col = np.full((960, 5 * 260 - 20 - 2 * 0, 3), 255, np.uint8)
    for k, i in enumerate(old + R):
        q = cv2.resize(t(i), (240, 426), interpolation=cv2.INTER_NEAREST); y, x = (40, k * 260) if k < 3 else (520, (k - 3) * 260); col[y:y + 426, x:x + 240] = q; cv2.putText(col, "ABCDE"[k], (x + 4, y - 8), 0, .9, (0, 0, 0), 2)
    cv2.imwrite("/tmp/Vote_for_Cain_virseliai_D_E.png", np.hstack([g(R[0]), np.full((960, 20, 3), 255, np.uint8), g(R[1]), np.full((960, 20, 3), 255, np.uint8), col[:, :780]]))
