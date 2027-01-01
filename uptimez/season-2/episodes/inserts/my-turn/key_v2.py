"""*My Turn*: the one key picture, v2 after the outside audit of 31 Dec: both palms on the table, one finger taps Don's hit; jealous face 37; the TV dimmed.
  python3 key_v2.py <don_stage.png> <out.png>      no generation; the finger is cut from Vale's "shh" drawing"""
import sys, cv2, numpy as np, cairo
from stills_v1 import S2, W, H, INK, flood, green, crop, size, put, shade, draw, ruby_cut
C = cv2.INTER_CUBIC
V = cv2.imread(S2 + "/episodes/inserts/her-version/gemini/vale_1.jpg")


NF = S2 + "/characters/new_faces_library"


def vale():
    """both palms on the desk (body sheet D, last cell), face 37 on the same head; alpha: him without the desk"""
    c = cv2.imread(NF + "/bodies/vale_D_basic.jpg")[1540:2044, 1540:2044]; u = cv2.resize(c, None, fx=3, fy=3, interpolation=C); u = cv2.bilateralFilter(u, 9, 26, 7); b = u.astype(int)
    q = flood(u, 20, [(9, 9), (u.shape[1] - 12, 9), (9, 600), (u.shape[1] - 12, 600)]); wood = (b[..., 2] > b[..., 0] + 28) & (b.max(2) < 165); wood[:1240] = False; a = (q[..., 3] > 128).astype(np.uint8); a[wood] = 0
    gap = ((b.min(2) > 188) & (b.max(2) - b.min(2) < 26)).astype(np.uint8); n, l, s, _ = cv2.connectedComponentsWithStats(gap)
    for k in range(1, n):
        if s[k, 4] > 1500 and s[k, 1] > 500: a[cv2.dilate((l == k).astype(np.uint8), np.ones((5, 5), np.uint8)) > 0] = 0
    skin = ((b[..., 2] > 200) & (b[..., 1] > 140) & (b[..., 2] > b[..., 0] + 30)).astype(np.uint8); dark = (b.max(2) < 105).astype(np.uint8)
    near = cv2.dilate(skin, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (37, 37))); a[1236:] = np.where(near[1236:] > 0, skin[1236:] | dark[1236:], 0)
    a[1236:] = cv2.morphologyEx(a[1236:], cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
    n, l, s, _ = cv2.connectedComponentsWithStats(a); a = (l == 1 + np.argmax(s[1:, 4])).astype(np.uint8); a = cv2.morphologyEx(a, cv2.MORPH_OPEN, np.ones((7, 7), np.uint8)); return np.dstack([u, cv2.GaussianBlur(a * 255, (0, 0), 1.2)])


def tap(im):
    """the index finger beside the thumb hits the table: three marks under its tip, only on the contact drawing; the painted hand is left whole"""
    def f(c):
        for w, col in ((17, INK), (9, (1, .80, .16))):
            c.set_line_width(w); c.set_line_cap(1); c.set_source_rgb(*col)
            for p in ((776, 1482, 756, 1508), (806, 1494, 802, 1528), (836, 1492, 848, 1522)): c.move_to(*p[:2]); c.line_to(*p[2:]); c.stroke()
    draw(im, f)


def screen(don, w, h):
    """what the TV shows: Don close, Ruby beside him"""
    bg = cv2.imread(S2 + "/episodes/inserts/word-of-mouth/wom_zoe/ruby_studio_plate.png"); k = w / bg.shape[1]; bg = cv2.resize(bg, None, fx=k, fy=k, interpolation=C); im = bg[60:60 + h].copy()
    r = size(ruby_cut(cv2.imread(S2 + "/characters/ruby_library/ruby_R08.png")), int(h * 1.80)); put(im, r, w * .60, h * .16)
    d = size(crop(green(don)), int(h * 2.02)); put(im, d, -w * .095, h * .015); return im


def main(don, out):
    a = cv2.imread(S2 + "/location-pack/vale/gemini/tv_wall_deco.jpg"); k = 1.0; im = cv2.resize(a, (W, int(a.shape[0] * W / a.shape[1])), interpolation=cv2.INTER_AREA)[:H].copy()
    g = (im[..., 1] > 200) & (im[..., 0] < 90) & (im[..., 2] < 90); y, x = np.where(g); x0, x1, y0, y1 = x.min(), x.max() + 1, y.min(), y.max() + 1; print("screen", x0, y0, x1, y1)
    x0, y0, x1, y1 = x0 - 4, y0 - 4, x1 + 4, y1 + 4; s = screen(cv2.imread(don), x1 - x0, y1 - y0); m = cv2.GaussianBlur(cv2.dilate(g.astype(np.uint8), np.ones((9, 9), np.uint8)).astype(np.float32), (0, 0), .6)[..., None]; f = im.copy(); f[y0:y1, x0:x1] = s; im = (im * (1 - m) + f * m).astype(np.uint8)
    yy, xx = np.mgrid[0:H, 0:W]; out_ = np.clip((yy - y1) / 500, 0, 1)[..., None]; im = (im * (1 - .45 * out_)).astype(np.uint8)
    im = im.copy(); im[y0:y1, x0:x1] = (im[y0:y1, x0:x1] * .82).astype(np.uint8)
    q = vale(); k = .70; X, Y = 540 - int(740 * k), 512; T = Y + int(1246 * k); print("table", T)

    def table(c):
        for a_, b_, col in ((T, 1764, (.45, .29, .20)), (1764, 1782, (.72, .55, .26)), (1782, 1820, (.33, .20, .15)), (1820, H, (.30, .20, .16))): c.rectangle(-10, a_, W + 20, b_ - a_); c.set_source_rgb(*col); c.fill()
        c.set_source_rgb(*INK)
        for y_, l in ((T, 7), (1764, 5), (1782, 4), (1820, 7)): c.set_line_width(l); c.move_to(0, y_); c.line_to(W, y_); c.stroke()
    draw(im, table); v = size(q, int(q.shape[0] * k)); v[:876 - Y, :, 3] = 0; put(im, v, X, Y)  # his old head goes, the scarf stays; cv2.imwrite("/tmp/mt/body.png", v)
    f = cv2.imread(NF + "/vale/37.png", -1)[10:310, 27:294]; g = 1.74; put(im, size(f, int(300 * g)), 551 - int(133 * g), 946 - int(300 * g))  # the whole head, on the old one's ears and chin
    tap(im)
    return im, X, Y, k, T, out


if __name__ == "__main__": r = main(*sys.argv[1:3]); cv2.imwrite(r[5], r[0])
