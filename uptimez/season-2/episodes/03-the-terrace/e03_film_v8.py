"""E03 v8: v7 with Ruby's new line, "Sign my friend instead.", a card that says VALE ADS, and Sofia's portrait cleaned (no old brows on the band, a whole chin).  python3 e03_film_v8.py <dir> [shots] | list"""
import e03_film_v7 as V7
from e03_film_v7 import *
M.SAY["friend"] = ("Sign my friend instead.", "4", 4); SIZE["friend"] = (212, 78)
class Takes:
    """the new take of the line under the old name, so films v1-v7 still build with theirs"""
    read = staticmethod(lambda f, *a, **k: SF_.read(f.replace("/friend.wav", "/friend_v8.wav"), *a, **k))
SF_ = M.sf; M.sf = Takes
TEAL = (.0, .52, .53); CREAM = (240, 249, 252)
def word(c, t, x, y, size, col, width=None):
    """a word with its left end and baseline at (x, y), squeezed to the width"""
    c.save(); c.select_font_face("Lilita One", 0, 0); c.set_font_size(size); e = c.text_extents(t); c.translate(x, y); k = width / e.width if width else 1; c.scale(k, 1); c.move_to(-e.x_bearing, 0); c.set_source_rgb(*col); c.show_text(t); c.restore()
# ---- the card on the table, close
@once
def card_art():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 820, 480); c = cairo.Context(s); c.rectangle(10, 10, 800, 460); c.set_source_rgb(.99, .99, .98); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(14); c.stroke()
    word(c, "VALE", 110, 245, 250, TEAL, 600); word(c, "ADS", 240, 425, 190, INK, 340); s.flush(); return np.ndarray((480, 820, 4), np.uint8, s.get_data()).copy()
K.card_art = card_art
def skinmask(a):
    q = cv2.cvtColor(a, cv2.COLOR_BGR2HSV).astype(int); return (((q[..., 0] < 19) & (q[..., 1] > 70) & (q[..., 2] > 150)) | ((q[..., 0] > 165) & (q[..., 1] > 120) & (q[..., 2] > 100))).astype(np.uint8)
# ---- under her hand
CQ = ((612, 890), (725, 905), (718, 951), (606, 936))
@once
def onhand(p):
    im = T4f0_(p).copy(); q = cv2.cvtColor(im, cv2.COLOR_BGR2HSV).astype(int); t = (q[..., 0] > 80) & (q[..., 0] < 98) & (q[..., 1] > 170) & (q[..., 2] > 100); t[:, :600] = 0; t[:, 680:] = 0; t[:880] = 0; t[960:] = 0
    if t.sum() < 150: return im
    z = poly(((612, 890), (657, 896), (663, 905), (663, 944), (645, 942.3), (640, 941), (607.5, 935), (609.3, 903)), .4); im = mix(im, np.full_like(im, np.uint8(np.median(im[944:948, 690:710].reshape(-1, 3), 0))), z)
    def f(c): c.translate(615, 893); c.transform(cairo.Matrix(1, .13, -.12, 1, 0, 0)); word(c, "VALE", 0, 20, 24, TEAL, 46); word(c, "ADS", 6, 39, 21, INK, 33)
    return draw(im, f)
T4f0_ = V5.T4f; V5.T4f = onhand
# ---- in his hands: drawn at three times the painting, so the letters stay sharp
@once
def inhands():
    a = V.cardcu(); a = cv2.resize(a[880:1330, 930:1390], None, fx=3, fy=3, interpolation=cv2.INTER_CUBIC); o = lambda x, y: ((1030 + x / 3.9 - 930) * 3, (1080 + (y - 1476) / 3.9 - 880) * 3)
    sk = cv2.morphologyEx(skinmask(a), cv2.MORPH_OPEN, EL(9)); _, L, S, _ = cv2.connectedComponentsWithStats(sk); sk = np.isin(L, [n for n in range(1, len(S)) if S[n, 4] > 9000]).astype(np.uint8); hand = cv2.GaussianBlur(cv2.dilate(sk, EL(23)) * 255, (0, 0), 1.2) / 255.
    z = np.zeros(a.shape[:2], np.uint8); cv2.fillPoly(z, [np.int32([o(*v) for v in ((137, 1615), (702, 1615), (702, 1953), (137, 1953))])], 255); z = cv2.GaussianBlur(z, (0, 0), 1) / 255.; b = np.full_like(a, np.uint8(CREAM))
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, a.shape[1], a.shape[0]); c = cairo.Context(s); k = 3 / 3.9; x, y = o(172, 1778); word(c, "VALE", x, y, 205 * k, TEAL, 495 * k); x, y = o(338, 1930); word(c, "ADS", x, y, 150 * k, INK, 172 * k); s.flush(); t = np.ndarray((a.shape[0], a.shape[1], 4), np.uint8, s.get_data()).astype(np.float32); b = (b * (1 - t[..., 3:] / 255) + t[..., :3]).clip(0, 255).astype(np.uint8); return a, mix(a, b, z * (1 - hand))
def s_5(d):
    z = 400 + settle(d, 26, 1.7, .5); a = V.cardcu(); k = 1080 / z; im = cv2.warpAffine(a, np.float32([[k, 0, 540 - 1158 * k], [0, k, 960 - 1045 * k]]), (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); im = cv2.addWeighted(im, 1.6, cv2.GaussianBlur(im, (0, 0), 3), -.6, 0)
    a, b = inhands(); m = np.float32(cv2.dilate(np.uint8(cv2.absdiff(a, b).max(2) > 6), EL(3))); j = k / 3; T = np.float32([[j, 0, 540 + (930 - 1158) * k], [0, j, 960 + (880 - 1045) * k]]); return mix(im, cv2.warpAffine(b, T, (W, H), flags=cv2.INTER_AREA), cv2.warpAffine(m, T, (W, H)))
# ---- the portrait: her band without the old brows, her chin whole
hb8_ = HV.base3
@once
def base3():
    im = hb8_(); p = lambda x, y: (80 + x / 3.4, 520 + y / 3.4); fc = im[660, 160]; yl = np.median(im[546:550, 180:195].reshape(-1, 3), 0)
    im = mix(im, np.full_like(im, np.uint8(yl)), poly(tuple(p(*v) for v in ((365, 60), (800, 60), (800, 122), (365, 122))), .5)); im = mix(im, np.full_like(im, np.uint8(fc)), poly(tuple(p(*v) for v in ((365, 134), (800, 134), (800, 158), (365, 158))), .5))
    im = mix(im, np.full_like(im, np.uint8(fc)), poly(tuple(p(*v) for v in ((300, 560), (770, 560), (722, 625), (640, 668), (520, 686), (400, 664), (290, 606))), .8))
    def f(c):
        c.set_source_rgb(*INK); c.set_line_width(4.6); c.set_line_cap(1); c.set_line_join(1); c.move_to(*p(365, 128)); c.line_to(*p(800, 131)); c.stroke()
        c.move_to(*p(232, 548)); c.curve_to(*p(300, 640), *p(400, 688), *p(520, 688)); c.curve_to(*p(630, 688), *p(715, 640), *p(772, 575)); c.stroke()
    return draw(im, f)
HV.base3 = base3
pt_ = HV.patch
JAW = {((190, 648), (312, 648), (304, 706), (200, 706)): ((196, 648), (302, 648), (284, 690), (208, 695))}    # the skin under the new mouth stops short of her jaw line
HV.patch = lambda im, shapes, col: pt_(im, [JAW.get(tuple(map(tuple, s)), s) if len(s[0]) == 2 else s for s in shapes], col)
DRAW.update({"5": s_5})
if __name__ == "__main__": [DRAW.pop(n) for n in list(DRAW) if n not in {c[0] for c in CU}]; F.main()
