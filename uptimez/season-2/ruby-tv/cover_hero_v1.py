"""GOOD MORNING, RUBY! - HERO SAVES TWO: covers v1, three concepts (rules-covers 0-2; lessons 45-48). Drawn with the
film's own pieces (Ruby's library + rig face, the set screen, the interview footage window, the cleaned mic hand), not
a film frame. A: "ALL GOOD!" (her OK, the office blowing up behind her). B: "SOME BLOW UP." (sooty Pam, deadpan; the
picture answers the rest of her line). C: "SADLY." (her grin under the MISSING CEO).
  python3 cover_hero_v1.py <dir with v1..v4.mp4> <runway dir> <out dir>"""
import sys, os, cv2, numpy as np, cairo
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
SRC, RW, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
_argv = sys.argv; sys.argv = [_argv[0], SRC, RW, "/dev/null"]
import ruby_tv_hero_cut_v4 as V4                                   # its main does not run on import
sys.argv = _argv
C2, L = V4.C2, V4.L
from ruby_tv_hero_lib import W, H, font, bgra, over, screen_layer

GOLD = (0.99, 0.80, 0.25); INK = (0.13, 0.07, 0.07)


def title(img, text, size=190, y=410):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    font(c, size, "Lilita One", 0); e = c.text_extents(text)
    x = (W - e.x_advance) / 2
    c.move_to(x, y); c.text_path(text)
    c.set_source_rgb(*INK); c.set_line_width(22); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke_preserve()
    c.set_source_rgb(*GOLD); c.fill()
    return over(img, bgra(s))


def brand(img, y=470):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    font(c, 38, "Lilita One", 0); t = "GOOD MORNING, RUBY!"; e = c.text_extents(t)
    x = (W - e.x_advance) / 2 + 26
    L.sunrise(c, x - 40, y - 4, 22)
    c.move_to(x, y); c.text_path(t); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke_preserve()
    c.set_source_rgb(0.99, 0.94, 0.86); c.fill()
    return over(img, bgra(s))


def zoom_pair(img, her, z, cx, cy, tx, ty):
    M = np.float32([[z, 0, tx - z * cx], [0, z, ty - z * cy]])
    a = cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    b = cv2.warpAffine(her.astype(np.float32), M, (W, H), flags=cv2.INTER_LINEAR)
    return a, (b[..., None] if b.ndim == 2 else b)


def studio(rid, kind, still, rect):
    img, her = C2.talking(rid, "onair", split=True)["X"]
    img, her = zoom_pair(img, her, 1.30, 432, 860, 400, 1080)     # her face ~340 px, low in the frame
    keep = L.SCR; L.SCR = rect
    try:
        lay = screen_layer(kind, still)
    finally:
        L.SCR = keep
    img = (over(img, lay) * (1 - her) + img * her).astype(np.uint8)
    sky = img[300:320].mean(axis=(0, 1))                          # the set's own logo strip goes for the cover: the
    img[:300] = sky.astype(np.uint8)                              # brand is said once, small, under the title (1.8)
    g = np.linspace(0, 1, 40)[:, None, None]
    img[300:340] = (img[300:340] * g + sky * (1 - g)).astype(np.uint8)
    return img


def cover_a():
    still = C2.clips["v4"].at(0.92)                               # the starburst (film frame 15)
    img = studio("R06", "blast", still, (500, 520, 560, 470))      # the blast as big as the frame allows: 120 px read
    return brand(title(img, "ALL GOOD!"))


def cover_c():
    img = studio("R01", "missing", None, (590, 560, 420, 400))
    return brand(title(img, "SADLY."))


def cover_b():
    f = C2.clips["inter"].at(3.0)                                 # deadpan, mouth closed
    fh = int(W * f.shape[0] / f.shape[1]); y0 = H - fh - 80          # v1.1 (review): Pam 80 px (4 %) higher, less wall
    img = np.zeros((H, W, 3), np.uint8)
    img[y0:y0 + fh] = cv2.resize(f, (W, fh), interpolation=cv2.INTER_CUBIC)
    img[y0 + fh:] = img[y0 + fh - 1]                              # her jacket's last row, under the app's bottom bar
    top = img[y0:y0 + 6].mean(axis=(0, 1)).astype(np.uint8)       # the wall's own colour above the footage
    img[:y0] = top
    g = np.linspace(0, 1, 60)[:, None, None]                      # a soft join, no band
    img[y0:y0 + 60] = (img[y0:y0 + 60] * g + top * (1 - g)).astype(np.uint8)
    h, w = V4._mm.shape
    X, Y = 690, y0 + int(0.56 * fh) - 40
    xs, xe = X, min(W, X + w)
    a = V4._mm[:, :xe - xs][..., None]
    img[Y:Y + h, xs:xe] = (img[Y:Y + h, xs:xe] * (1 - a) + V4._mc[:, :xe - xs] * a).astype(np.uint8)
    return brand(title(img, "SOME BLOW UP.", size=136))


def checks(name, img):
    small = cv2.resize(img, (120, 213), interpolation=cv2.INTER_AREA)
    feed = cv2.resize(small, (240, 426), interpolation=cv2.INTER_NEAREST)
    grid = img[240:1680].copy()
    ov = img.copy(); cv2.rectangle(ov, (0, 0), (W, 240), (255, 0, 255), -1); cv2.rectangle(ov, (0, 1670), (W, H), (0, 0, 255), -1)
    cv2.rectangle(ov, (940, 760), (W, 1720), (0, 140, 255), -1); ov = cv2.addWeighted(ov, 0.3, img, 0.7, 0)
    sheet = np.full((960, 540 * 2 + 240 + 405 + 40, 3), 245, np.uint8)
    sheet[:, :540] = cv2.resize(img, (540, 960)); sheet[:, 560:1100] = cv2.resize(ov, (540, 960))
    sheet[20:446, 1120:1360] = feed
    sheet[480:480 + 456, 1120:1120 + 342] = cv2.resize(grid, (342, 456))
    cv2.putText(sheet, "full", (10, 950), 0, 0.8, (0, 0, 0), 2); cv2.putText(sheet, "dead zones", (570, 950), 0, 0.8, (0, 0, 0), 2)
    cv2.putText(sheet, "120x213 (x2)", (1120, 470), 0, 0.6, (0, 0, 0), 2); cv2.putText(sheet, "grid 1080x1440", (1120, 955), 0, 0.6, (0, 0, 0), 2)
    cv2.imwrite(os.path.join(OUT, f"cover_hero_{name}_checks.png"), sheet)
    return small


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    smalls = []
    for n, fn in (("A", cover_a), ("B", cover_b), ("C", cover_c)):
        img = fn(); cv2.imwrite(os.path.join(OUT, f"cover_hero_{n}_v1.png"), img); smalls.append(checks(n, img))
    row = np.hstack([np.pad(cv2.resize(s, (240, 426), interpolation=cv2.INTER_NEAREST), ((10, 10), (10, 10), (0, 0)), constant_values=255) for s in smalls])
    cv2.imwrite(os.path.join(OUT, "cover_hero_ABC_feed.png"), row)
    print("covers in", OUT)
