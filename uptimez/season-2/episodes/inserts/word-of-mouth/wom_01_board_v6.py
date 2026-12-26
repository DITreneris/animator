"""Word of Mouth #1 "Dr. Otto": the board after the outside audit of v5 (7.3) and Tomas's "proceed" (25 Dec 10:55): the surgery drawn anew (wom_01_surgery_v1), one thing per shot at the end, his four new pictures.
    RW=/tmp/rw E02_CUT=... python3 wom_01_board_v6.py -> board/wom01/v6_*.png, board/wom01/board_v6.png   (after v5, whose old shots it reads)"""
import os
import cv2, numpy as np
import wom_01_surgery_v1 as S
K, E, A, W, HH = S.K, S.E, S.A, 1080, 1920; F = E.F; old, g = E.old, E.g; TEETH = (287, 1252)


def ruby_calm(im):
    """1a: the same woman, her mouth still shut: eyes, nose and mouth of library face R11 on the picture's head."""
    r = K.turned(E.ruby_head("R11"), 38); lay = A.put(im, r, .54, r.shape[1] / 2, r.shape[0] / 2, (262, 1150)); m = np.zeros((HH, W), np.uint8); cv2.ellipse(m, (262, 1204), (112, 100), -38, 0, 360, 255, -1); a = cv2.GaussianBlur(m, (0, 0), 5)[..., None] / 255.; return (im * (1 - a) + lay * a).astype(np.uint8)


cam = lambda im: A.zoom(im, 8, 205, 962)          # a little nearer: less floor and ceiling


def dark(im):
    """the room goes down, the two faces less."""
    yy, xx = np.mgrid[0:HH, 0:W].astype(np.float32); f = np.maximum(np.exp(-((xx - 240) ** 2 + (yy - 1160) ** 2) / 2 / 190 ** 2), np.exp(-((xx - 775) ** 2 + (yy - 830) ** 2) / 2 / 210 ** 2))[..., None]; k = np.float32((.60, .44, .36)) * (1 - f) + np.float32((.76, .64, .58)) * f; return np.clip(im * k + np.float32((26, 12, 6)), 0, 255).astype(np.uint8)


def light(im, k, size):
    """her teeth light the room and Otto's face from below."""
    yy, xx = np.mgrid[0:HH, 0:W].astype(np.float32); d = np.hypot(xx - TEETH[0], yy - TEETH[1]); q = np.clip(1 - d / 1250, 0, 1)[..., None] ** 1.6 * k; im = np.clip(im * (1 - .16 * k) + q * np.float32((95, 118, 128)), 0, 255).astype(np.uint8); return cam(A.sparkle.draw(im, TEETH[0] + 34, TEETH[1] - 22, size, .45))


def crack():
    im = A.zoom(g("39b_client_crack_A"), 0, 130, 900); s = np.zeros((HH, W, 3), np.uint8); s = A.star(s + np.uint8((1, 2, 3)), 540, 960); a = (np.abs(s.astype(int) - (1, 2, 3)).max(2) > 2).astype(np.uint8) * 255; im = A.put(im, np.dstack([s, a]), .74, 540, 960, (262, 440)); rng = np.random.default_rng(2)
    def fn(c):
        for _ in range(22):
            x, y = 305 + rng.normal(0, 85), 640 + rng.normal(0, 60); r = rng.uniform(5, 13); c.arc(x, y, r, 0, 7); c.set_source_rgb(.90, .66, .28); c.fill_preserve(); c.set_source_rgb(.13, .09, .09); c.set_line_width(3.5); c.stroke()
    return A.ink(im, fn)


def show():
    """5a: the TV 80 px up, the Client under it 28 % bigger."""
    w = old("v5_5a_the_show"); M = np.float32([[1.28, 0, -.28 * 530], [0, 1.28, -.28 * 1900]]); lo = cv2.warpAffine(w, M, (W, HH), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); im = np.roll(w, -80, 0); im[888:] = lo[888:]; return im


def bits(im, L): return F.bits(im, L)


def fall():
    im = S.client(("39a_otto_2b_drill_teal", 3)); rng = np.random.default_rng(4); im = E.dust(im, [(250 + rng.uniform(-120, 120), y, rng.uniform(50, 100), .55) for y in range(-20, 1000, 28)])
    return bits(im, [(250, 360, 3.6, .4, 0), (420, 560, 2.5, 1.9, 0), (120, 640, 2.1, 2.6, 0), (330, 820, 1.7, .9, 0), (90, 250, 1.6, 3.2, 0), (430, 180, 1.9, 1.1, 0), (205, 985, 2.4, .2, 0), (741, 735, 1.15, .5, 0)])      # the last one sticks to his mirror; he never notices


def near(phone):
    """6c, 6e: the crisp face of 40c A; the arm, the phone and the watch of B (a dark dial, as his), or no arm at all."""
    a = g("40c_phone_A"); b = g("40c_phone_B") if phone else cv2.resize(cv2.imread(os.path.join(E.S2, "gemini-orders", "s2-wom01", "40c_close.png")), (W, HH)); m = np.zeros((HH, W), np.uint8)
    if phone: x, y = 832, 667; q = np.zeros((HH, W), np.uint8); cv2.ellipse(q, (x, y), (21, 9), 4, 0, 360, 255, -1); q = cv2.GaussianBlur(q, (3, 3), 0)[..., None] / 255.; b = (b * (1 - q) + np.float32((52, 40, 34)) * q).astype(np.uint8)
    cv2.fillPoly(m, [np.int32([(545, 590), (1080, 590), (1080, 884), (985, 884), (850, 906), (729, 906), (724, 850), (700, 790), (660, 754), (622, 742), (596, 706), (566, 664), (548, 632)])], 255); m = cv2.GaussianBlur(m, (3, 3), 0)[..., None] / 255.; im = (a * (1 - m) + b * m).astype(np.uint8)
    im = E.dust(im, [(250, 520, 75, .6), (400, 480, 55, .5), (930, 1000, 70, .35)], 16); return bits(im, [(318, 478, 3.2, .25, 0), (905, 1010, 2.2, 2.2, 0), (640, 1560, 3.0, 1.4, 0), (880, 1700, 2.0, 2.8, 0)])


def tv():
    im = F.V.s2_tv.on_plate(A.zoom(S.empty(), 176, 520, 140, 6), E.DON, hang=True); z = 1.24; im = cv2.warpAffine(im, np.float32([[z, 0, 540 - 541 * z], [0, z, 830 - 486 * z]]), (W, HH), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    im = E.dust(im, [(230, 330, 110, .5), (360, 120, 120, .5), (300, 1290, 90, .4), (820, 1380, 70, .3)]); return bits(im, [(235, 330, 3.0, .4, 0), (850, 1290, 2.4, 1.9, 0), (330, 1420, 3.2, 2.6, 0), (640, 1330, 1.5, .9, 0)])


if __name__ == "__main__":
    A.TOOTH = cv2.resize(A.TOOTH, None, fx=1.2, fy=1.2, interpolation=cv2.INTER_CUBIC); call = F.crop(A.ART["onair_E"], 40, 0, 1000).copy(); call = A.say(A.sparkle.draw(call, 545, 585, 44, .5), "Everyone's asking about my teeth.", (464, 454, 260), (480, 620), (476, 690)); up = lambda n: A.zoom(old(n), 108, 118, 972)
    plain = S.scene("40a_ruby", ("39a_otto_2b_drill_teal", 2), at=(690, 800), lean=0)
    L = [("1a dark", cam(dark(ruby_calm(plain)))), ("1b blinded", light(S.scene("40a_ruby", ("39a_otto_2", 0)), 1, 105)), ("1c impressed", light(S.scene("40a_ruby", ("39a_otto_2", 1), lean=0), .45, 62)), ("2a", call), ("2b the idea", old("04_2b")),
         ("3a", A.say(A.s3(0), "How much?", (815, 850, 260), (800, 960), (800, 1030))), ("3b", A.say(A.s3(0), "Less than an empty chair.", (270, 850, 260), (300, 975), (330, 1060))), ("3c the price", A.s3(1)), ("4a", old("08_4a")), ("4b bliss", old("09_4b")), ("4c CRACK", crack()), ("4d his tooth", A.zoom(g("39b_client_crack_B"), 60, 300, 700)),
         ("5a the show", show()), ("5b", old("v5_5b")), ("5c", old("v5_5c")), ("6a grin", E.pov(28)), ("6a the toss", E.pov(44)), ("6a DRRRRR", old("v5_6a_DRRRRR")), ("6b the ceiling", cam(fall())), ("6c", A.say(near(0), "Friday. Or I sue.", (430, 800, 300), (560, 915), (600, 1090))),
         ("6d TV comes on", tv()), ("6e", A.say(near(1), "Sell him.", (430, 800, 300), (560, 915), (600, 1090))), ("7a upstairs", up("v4_7a_upstairs")), ("7b = 1a", A.sparkle.draw(up("v4_7b"), 836, 758, 230, .45))]; T = []
    for n, im in L:
        cv2.imwrite(os.path.join(E.OUT, "v6_%s.png" % n.replace(" ", "_").replace("=", "")), im); t = cv2.resize(im, (315, 560), interpolation=cv2.INTER_AREA); t = np.vstack([np.full((36, 315, 3), 255, np.uint8), t]); cv2.putText(t, n, (6, 26), 0, .7, (0, 0, 0), 2, cv2.LINE_AA); T.append(np.pad(t, ((4, 4), (4, 4), (0, 0)), constant_values=255))
    cv2.imwrite(os.path.join(E.OUT, "board_v6.png"), np.vstack([np.hstack(T[k:k + 8]) for k in range(0, 24, 8)]))
