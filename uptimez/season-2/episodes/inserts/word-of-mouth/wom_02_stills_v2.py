"""Toothgate v3, four test stills (Tomas 26 Dec 08:30: no interview with a bagel; Benny, frightened, explains himself, says sorry to the Client, "I pay UptimeZ, I am full of customers", and people walk by on their phones).
    E02_CUT=<E02 cut> python3 wom_02_stills_v2.py -> board/toothgate/v2_*.png, stills_v2.png"""
import os, sys, cv2, numpy as np
import wom_02_stills_v1 as V
Q, OLD, TV, Rig, W, HH, OUT, S2, BACK = V.Q, V.OLD, V.TV, V.Rig, V.W, V.HH, V.OUT, V.S2, V.BACK
KIOSK = OLD.KIOSK


def sticker(im, x, y, k):
    """the FIND sticker of E04, as in wom_don_podcast_benny_v6."""
    def f(c):
        c.translate(x, y); c.rotate(-.13); c.scale(k, k); c.new_sub_path(); [c.arc(a, 0, 52, p, p + np.pi) for a, p in ((70, -np.pi / 2), (-70, np.pi / 2))]; c.close_path(); c.set_source_rgb(.16, .62, .60); c.fill_preserve(); c.set_source_rgb(*Q.INK); c.set_line_width(8); c.stroke(); c.select_font_face("Lilita One"); c.set_font_size(66); e = c.text_extents("FIND"); c.move_to(-e.width / 2 - e.x_bearing, 23); c.set_source_rgb(1, 1, 1); c.show_text("FIND")
    return Q.ink(im, f)


def behind(back, pose, x, top, k, edge):
    """Benny behind his counter: what is under `edge` is the counter again."""
    b = OLD.benny(pose); im = OLD.put(back, b, k, b.shape[1] / 2, 0, (x, top)); im[edge:] = back[edge:]; return im


def counter(im, y):
    def f(c):
        for y0, h, col in ((y, 80, (.98, .84, .60)), (y + 80, 900, (.66, .16, .17))): c.rectangle(-12, y0, 1104, h); c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(*Q.INK); c.set_line_width(10); c.stroke()
        for x in range(90, 1080, 180): c.move_to(x, y + 84); c.line_to(x, 1930); c.set_line_width(7); c.stroke()
    return Q.ink(im, f)


def room(x0, y0, w):
    return cv2.resize(KIOSK[y0:y0 + int(w * 16 / 9), x0:x0 + w], (W, HH), interpolation=cv2.INTER_CUBIC)


def a():
    im = counter(cv2.GaussianBlur(V.OLD.zoom(KIOSK, 150, 420, 760), (0, 0), 3), 1230); im = behind(im, 15, 660, 400, 1.62, 1230); im = Q.bagel(im, 800, 1130, 118, tag=True); R = Rig(); im = R.frame(5., im, target=(560, 800), k=1.05, talk=.1, hold=20., mic_angle=-24, clear=(-150, 60)); print("a: short", R.short); return TV.cap(V.head(im), "ruby", "Whose tooth is this?", 40)


def b():
    u = cv2.imread(os.path.join(BACK, "39c_3_teeth.jpg")); u = cv2.resize(u[425:425 + int(1449 * 660 / 1080)], (W, 660), interpolation=cv2.INTER_AREA); l = counter(cv2.GaussianBlur(V.OLD.zoom(KIOSK, 150, 420, 760), (0, 0), 3), 1290); l = behind(l, 5, 540, 740, 1.55, 1290); im = np.vstack([l[:240], u, l[760:760 + 1020]])
    im = Q.ink(im, lambda c: (c.rectangle(0, 893, W, 14), c.set_source_rgb(.93, .76, .40), c.fill())); return TV.cap(V.head(im), "benny", "Sir, I am SO sorry!", 40)


SIGN = np.int32([(57, 11), (692, 0), (699, 231), (64, 240)])


def c():
    im = counter(cv2.GaussianBlur(V.OLD.zoom(KIOSK, 150, 420, 760), (0, 0), 3), 1230); im = behind(im, 2, 640, 420, 1.62, 1230); g = cv2.imread(os.path.join(V.KS, "benny_self", "35_benny_self_fixed.png"))[470:725, 70:785]; m = np.zeros(g.shape[:2], np.uint8); cv2.fillPoly(m, [SIGN], 255, cv2.LINE_AA); im = Q.lay(im, np.dstack([g, m]), 235, 640, .60); im = sticker(im, 390, 560, .72); return TV.cap(V.head(im), "benny", "But I pay UptimeZ!", 40)


def d():
    e = OLD.EXT.copy(); p = OLD.benny(9); k = 400 / (p.shape[0] * .74); y = 1118; l = OLD.put(e, p, k, p.shape[1] / 2, p.shape[0] * .74, (560, y)); l[y:] = e[y:]; l = sticker(l, 440, 610, .42); im = cv2.resize(l[150:1920 - 0][:1770], (1080, 1770)); im = np.vstack([np.zeros((150, W, 3), np.uint8), im]); im = np.roll(im, -230, 0); im[-230:] = im[-460:-230][::-1]
    for who, x in (("hipster/walk_L_02", 110), ("red_coat_woman/walk_R_01", 330), ("gym_guy/walk_L_03", 560), ("pink_sweater_girl/walk_R_02", 780), ("cap_guy/walk_L_01", 985)): im = OLD.crowd(im, who, x, 1335, 560)
    return TV.cap(V.head(im), "benny", "I'm FULL of customers!", 40)


S = [("a", a, "1  \"Whose tooth is this?\""), ("b", b, "2  \"Sir, I am SO sorry!\""), ("c", c, "3  \"But I pay UptimeZ!\""), ("d", d, "4  \"I'm FULL of customers!\"")]
if __name__ == "__main__":
    T = []
    for n, f, t in S:
        im = f(); cv2.imwrite(os.path.join(OUT, "v2_%s.png" % n), im); q = np.vstack([cv2.resize(im, (486, 864), interpolation=cv2.INTER_AREA), np.full((50, 486, 3), 255, np.uint8)]); cv2.putText(q, t, (6, 900), 0, .8, (20, 20, 20), 2, cv2.LINE_AA); T.append(np.pad(q, ((8, 0), (8, 8), (0, 0)), constant_values=255))
    cv2.imwrite(os.path.join(OUT, "stills_v2.png"), np.hstack(T))
