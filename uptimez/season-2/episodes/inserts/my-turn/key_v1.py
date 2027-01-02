"""*My Turn*: the one key picture (Tomas, 31 Dec: "daryk kadra"). Vale holds down the finger that taps Don's hit; behind him his own TV with Don and Ruby.
  python3 key_v1.py <don_stage.png> <out.png>      no generation; the finger is cut from Vale's "shh" drawing"""
import sys, cv2, numpy as np, cairo
from stills_v1 import S2, W, H, INK, flood, green, crop, size, put, shade, draw, ruby_cut
C = cv2.INTER_CUBIC
V = cv2.imread(S2 + "/episodes/inserts/her-version/gemini/vale_1.jpg")


def vale():
    c = V[880:1665, 66:1140].copy(); q = flood(c, 16)
    b = c.astype(int); gap = (b.min(2) > 205) & (b.max(2) - b.min(2) < 9); n, l, s, _ = cv2.connectedComponentsWithStats(gap.astype(np.uint8))       # the ground seen between arm and body
    for k in range(1, n):
        if s[k, 4] > 900 and s[k, 1] > 420: m = cv2.dilate((l == k).astype(np.uint8), np.ones((5, 5), np.uint8)); q[m > 0, 3] = 0
    q[..., 3] = cv2.GaussianBlur(cv2.erode(q[..., 3], np.ones((3, 3), np.uint8)), (0, 0), .7); return q


def finger():
    c = V[362:470, 560:640].copy(); up = cv2.resize(c, None, fx=6, fy=6, interpolation=C); h, w = up.shape[:2]
    P = np.array([(47.5, 6), (43, 12), (40, 26), (35.5, 46), (29, 68), (24, 90), (50, 90), (56, 66), (62, 44), (64.5, 24), (63, 12), (57, 6)]) * 6
    m = np.zeros((h, w), np.uint8); cv2.fillPoly(m, [P.astype(int)], 255); m = cv2.GaussianBlur(m, (0, 0), 5); m = ((m > 120) * 255).astype(np.uint8)
    skin = np.median(up[int(h * .45):int(h * .6), int(w * .5):int(w * .62)].reshape(-1, 3), 0); o = np.zeros((h, w, 4), np.uint8); o[..., :3] = skin; o[..., 3] = m; cn, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    big = cv2.copyMakeBorder(o, 40, 40, 40, 40, cv2.BORDER_CONSTANT, value=(0, 0, 0, 0)); cn = [k + 40 for k in cn]; cv2.drawContours(big, cn, -1, (22, 26, 48, 255), 25, cv2.LINE_AA); return big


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
    T = 1355                                                                         # the table's back edge

    def table(c):
        for a_, b_, col in ((T, 1475, (.45, .29, .20)), (1475, 1492, (.72, .55, .26)), (1492, 1530, (.33, .20, .15)), (1530, H, (.30, .20, .16))): c.rectangle(-10, a_, W + 20, b_ - a_); c.set_source_rgb(*col); c.fill()
        c.set_source_rgb(*INK)
        for y_, l in ((T, 7), (1475, 5), (1492, 4), (1530, 7)): c.set_line_width(l); c.move_to(0, y_); c.line_to(W, y_); c.stroke()
        c.set_source_rgb(.22, .14, .11); c.set_line_width(5)
        for x_ in range(90, W, 180): c.move_to(x_, 1534); c.line_to(x_, H); c.stroke()
    v = crop(vale()); q = size(v, 920); X, Y = (W - q.shape[1]) // 2 - 6, 1450 - 920; body = im.copy(); draw(body, table); shade(body, X + q.shape[1] / 2, 1440, q.shape[1] * .42, 14, .4); im = body
    put(im, q, X, Y); k = 920 / v.shape[0]; fi = size(finger(), int(108 * k * 1.55)); hand = q.copy(); hh, hw = hand.shape[:2]                                                    # the finger stands behind the upper hand
    b = hand.astype(int); sk = ((b[..., 2] > 205) & (b[..., 0] > 140) & (b[..., 2] - b[..., 0] > 25)).astype(np.uint8); sk[:int(hh * .78)] = 0; n, l, st, _ = cv2.connectedComponentsWithStats(sk); t = (l == 1 + np.argmax(st[1:, 4])).astype(np.uint8); t = cv2.dilate(cv2.morphologyEx(t, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)), np.ones((11, 11), np.uint8)); hand[..., 3] = np.minimum(hand[..., 3], cv2.GaussianBlur(t * 255, (0, 0), 1))
    ys, xs = np.where(t > 0); print("hand", X + xs.min(), Y + ys.min(), X + xs.max(), Y + ys.max()); fi = cv2.copyMakeBorder(fi, 120, 120, 160, 160, cv2.BORDER_CONSTANT, value=(0, 0, 0, 0)); M = cv2.getRotationMatrix2D((fi.shape[1] / 2, fi.shape[0] / 2), 52, 1); p_ = fi.astype(np.float32); p_[..., :3] *= p_[..., 3:] / 255; p_ = cv2.warpAffine(p_, M, (fi.shape[1], fi.shape[0]), flags=C); al = np.clip(p_[..., 3:], 0, 255); fi = np.dstack([np.clip(p_[..., :3] / np.maximum(al / 255, 1e-3), 0, 255), al]).astype(np.uint8); fi = crop(fi)
    tx, ty = X + xs.min() - 84, Y + ys.min() - 26; put(im, fi, tx, ty)

    def ticks(c):                                                                    # it has just jumped up
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        for w_, col in ((13, INK), (6, (1, .86, .30))):
            c.set_line_width(w_); c.set_source_rgb(*col)
            for a_ in (-165, -128, -91): t_ = np.radians(a_); c.move_to(tx + 26 + 46 * np.cos(t_), ty + 26 + 46 * np.sin(t_)); c.line_to(tx + 26 + 80 * np.cos(t_), ty + 26 + 80 * np.sin(t_)); c.stroke()
    draw(im, ticks); put(im, hand, X, Y)
    cv2.imwrite(out, im)


if __name__ == "__main__": main(*sys.argv[1:3])
