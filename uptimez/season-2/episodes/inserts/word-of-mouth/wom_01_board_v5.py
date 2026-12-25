"""Word of Mouth #1 "Dr. Otto": the board with Tomas's Gemini pictures (order 39, 25 Dec) in place of the sketches. Script v4 of the end.
Shots 2a-4b, 7a, 7b are v3's and v4's; new: 1b, 1c, 4c, 5a-5c, 6a-6d. One surgery camera all through, the TV is there from frame 0 (off); the falling ceiling switches it on.
    RW=/tmp/rw E02_CUT=... python3 wom_01_board_v5.py -> board/wom01/v5_*.png, board/wom01/board_v5.png"""
import os, sys
import cv2, numpy as np
import wom_01_board_v4 as D
A, F, B1, DENT, OUT, W, HH = D.A, D.F, D.B1, D.DENT, D.OUT, D.W, D.HH; S2 = F.S2
BACK = os.path.join(S2, "gemini-orders", "s2-wom01", "back"); MOUTH = os.path.join(S2, "runway", "reusable", "otto-mouth", "client_toss.webm"); g = lambda n: cv2.resize(cv2.imread(os.path.join(BACK, n + ".jpg")), (W, HH), interpolation=cv2.INTER_AREA); old = lambda n: cv2.imread(os.path.join(OUT, n + ".png"))


def cell(sheet, k):
    """one Otto of a 2 x 2 sheet, cut from its grey ground."""
    s = cv2.imread(os.path.join(BACK, sheet + ".jpg")); n = s.shape[0] // 2; r, c = divmod(k, 2); i = s[r * n + 14:(r + 1) * n - 14, c * n + 14:(c + 1) * n - 14]; bg = np.median(i[:40].reshape(-1, 3), 0); near = (np.abs(i.astype(int) - bg).max(2) < 13).astype(np.uint8); m, l, st, _ = cv2.connectedComponentsWithStats(near, connectivity=4); a = np.ones(near.shape, np.uint8)
    for j in range(1, m):
        if st[j, 4] > 2500: a[l == j] = 0
    a = cv2.morphologyEx(a, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)); m, l, st, _ = cv2.connectedComponentsWithStats(a); a = (l == 1 + np.argmax(st[1:, 4])).astype(np.float32); a = cv2.GaussianBlur(cv2.erode(a, np.ones((3, 3), np.uint8)), (3, 3), 0); return np.dstack([i, (a * 255).astype(np.uint8)])


def behind(room, fig):
    """fig is drawn on the room, then the sheet and all below it come back in front of him."""
    h = cv2.cvtColor(room, cv2.COLOR_BGR2HSV); q = ((h[..., 0] > 98) & (h[..., 0] < 116) & (h[..., 1] > 120)).astype(np.uint8); q[:860] = 0; q = cv2.morphologyEx(q, cv2.MORPH_OPEN, np.ones((9, 9), np.uint8)); q = np.maximum.accumulate(q, 0); near = cv2.dilate(q, np.ones((27, 7), np.uint8)); q[(near > 0) & (h[..., 2] < 110)] = 1; q = cv2.morphologyEx(q, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8)); q[1050:] = 1; return np.where(q[..., None] > 0, room, fig)


def dust(im, spots, soft=24):
    lay = np.zeros((HH, W), np.uint8); [cv2.circle(lay, (int(x), int(y)), int(r), int(255 * a), -1) for x, y, r, a in spots]; al = (cv2.GaussianBlur(lay, (0, 0), soft).astype(np.float32) / 255)[..., None]; return (im * (1 - al) + np.float32((224, 236, 241)) * al).astype(np.uint8)


OFF = np.full((608, 1080, 3), (46, 38, 34), np.uint8); cv2.fillPoly(OFF, [np.int32([(560, 0), (760, 0), (470, 608), (270, 608)])], (56, 47, 42)); DON = cv2.imread(os.path.join(DENT, "tv", "tv_ruby_don.png"))


def screen(im, show):
    """the Gemini picture's empty screen gets the show (the glass is x 160-922, y 272-700 at 1080)."""
    im = im.copy(); im[272:701, 160:923] = cv2.resize(show, (763, 429), interpolation=cv2.INTER_AREA); return im


def ruby_head(n):
    """her head from the library frame: no holes (the cut leaves some at random), nothing of the studio under the chin."""
    r = B1.cell_ruby(n); r = r[:int(r.shape[0] * .345)].copy(); h, w = r.shape[:2]; a = (r[..., 3] > 127).astype(np.uint8); y, x = np.mgrid[0:h, 0:w]; chin = ((x - .425 * w) / (.262 * w)) ** 2 + ((y - .512 * h) / (.452 * h)) ** 2 < 1
    a[(((y > .885 * h) & (x > .232 * w)) | ((y > .80 * h) & (x > .50 * w) & (x < .674 * w)) | ((y > .87 * h) & (x > .485 * w))) & ~chin] = 0; q = np.pad(a, 1); f = np.zeros((h + 4, w + 4), np.uint8); cv2.floodFill(q, f, (0, 0), 2); a = (q[1:-1, 1:-1] != 2).astype(np.uint8); a = cv2.morphologyEx(a, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)); al = cv2.GaussianBlur(a.astype(np.float32), (3, 3), 0); al[-40:] *= np.linspace(1, 0, 40)[:, None]; r[..., 3] = (al * 255).astype(np.uint8); return r


def s1(k):
    """k 0 dark, 1 blinded, 2 the half grin."""
    base = cv2.imread(os.path.join(DENT, "gemini", "27c_surgery_patient.jpg")); empty = cv2.imread(os.path.join(DENT, "gemini", "27d2_surgery_empty.jpg")); B1.clear_old_tv(base); B1.clear_old_tv(empty); m = np.zeros(base.shape[:2], np.uint8); cv2.circle(m, (316, 1486), 84, 255, -1); base[m > 0] = empty[m > 0]
    room = F.V.s2_tv.on_plate(A.zoom(base, 0, 640, 560), OFF, hang=True); o = [cell("39a_otto_2b_drill_teal", 0), cell("39a_otto_2", 0), cell("39a_otto_2", 1)][k]; im = behind(room, A.put(room, o, 1.5, 485, 250, (810, 640))) if k else behind(room, A.otto(room, 1, 2.1, (800, 640)))
    r = ruby_head('R24' if k else 'R11'); r = np.pad(r, ((120, 120), (120, 120), (0, 0))); h, w = r.shape[:2]; r = cv2.warpAffine(r, cv2.getRotationMatrix2D((w / 2, h / 2), 16, 1), (w, h)); im = A.put(im, r, .92, w / 2, h / 2, (320, 990))
    if not k: return np.clip(im.astype(np.float32) * np.float32((.62, .42, .33)) + np.float32((36, 18, 12)), 0, 255).astype(np.uint8)
    yy, xx = np.mgrid[0:HH, 0:W].astype(np.float32); q = np.clip(1 - np.hypot(xx - 400, yy - 1080) / 1300, 0, 1)[..., None] ** 2 * (1 if k == 1 else .5); im = np.clip(im + q * np.float32((70, 80, 90)), 0, 255).astype(np.uint8); return A.sparkle.draw(im, 395, 1130, 150 if k == 1 else 80, .45)


def wide():
    """5a: the office of v3 with the sore Client in his chair instead of the bored one: 39c fits the close shot to the pixel, so the close shot's place in the wide one is its place too."""
    w, cu = old("11_5a"), old("_off_cu"); so, th = g("39c_4_one_eye"), None; best = (0,)
    t = cv2.cvtColor(cu, cv2.COLOR_BGR2GRAY)[560:1500, 150:930]; G = cv2.cvtColor(w, cv2.COLOR_BGR2GRAY)
    for s in np.arange(.30, .75, .005):
        q = cv2.resize(t, None, fx=s, fy=s, interpolation=cv2.INTER_AREA); r = cv2.matchTemplate(G, q, cv2.TM_CCOEFF_NORMED); _, v, _, p = cv2.minMaxLoc(r)
        if v > best[0]: best = (v, s, p)
    v, s, p = best; print("5a: place of the close shot, match %.3f scale %.3f" % (v, s)); M = np.float32([[s, 0, p[0] - 150 * s], [0, s, p[1] - 560 * s]])
    d = (cv2.absdiff(so, cu).max(2) > 40).astype(np.uint8); d[1560:] = 0; d[:480] = 0; d = cv2.morphologyEx(d, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)); d = cv2.morphologyEx(d, cv2.MORPH_CLOSE, np.ones((61, 61), np.uint8)); d = cv2.dilate(d, np.ones((9, 9), np.uint8)).astype(np.float32); a = np.clip(cv2.warpAffine(d, M, (W, HH), flags=cv2.INTER_AREA), 0, 1)[..., None]; return (w * (1 - a) + cv2.warpAffine(so, M, (W, HH), flags=cv2.INTER_AREA) * a).astype(np.uint8)


def pov(n, text=None):
    c = cv2.VideoCapture(MOUTH); c.set(cv2.CAP_PROP_POS_FRAMES, 0)
    for _ in range(n + 1): ok, f = c.read()
    return D.word(f, text, 120, 520, 210, -.08, (.95, .93, .88)) if text else f


CREAM = np.float32((224, 236, 241)); rng = np.random.default_rng(4)
def fall():
    room = screen(g("39d_chair_B"), OFF); im = behind(room, A.put(room, cell("39a_otto_2b_drill_teal", 3), 1.4, 485, 250, (850, 610))); im = dust(im, [(420 + rng.uniform(-110, 110), y, rng.uniform(50, 100), .55) for y in range(-20, 740, 28)]); im = dust(im, [(360, 780, 60, .7), (470, 800, 50, .6), (640, 930, 60, .5)])
    return F.bits(im, [(420, 300, 3.4, .4, 0), (590, 480, 2.4, 1.9, 0), (300, 520, 1.9, 2.6, 0), (480, 640, 1.6, .9, 0), (240, 180, 1.5, 3.2, 0), (560, 150, 1.8, 1.1, 0), (350, 770, 2.0, .2, 0)])


def lumps(im, phone=False):
    im = dust(im, [(330, 800, 42, .8), (400, 785, 34, .75), (470, 815, 26, .55), (600, 925, 70, .45)], 14); return F.bits(im, [(352, 772, 2.0, .2, 0), (900, 925, 2.4, 2.2, 0) if phone else (650, 912, 2.4, 2.2, 0), (760, 1040, 1.4, 1.0, 0) if phone else (820, 960, 1.5, 1.0, 0), (560, 1420, 2.0, 1.4, 0), (720, 1540, 1.3, 2.8, 0), (150, 1560, 1.5, .5, 0)])


def sue():
    im = lumps(screen(g("39d_chair_B"), OFF)); x, y, w = 130, 560, 640; k = W / w; q = lambda a, b: ((a - x) * k, (b - y) * k); im = A.zoom(im, x, y, w); return A.say(im, "Friday. Or I sue.", (*q(440, 905), 330), q(518, 935), q(560, 1010))


def sell():
    return A.say(lumps(screen(g("39d_phone_B"), DON), True), "Sell him.", (440, 905, 200), (518, 935), (560, 1010))


if __name__ == "__main__":
    z = lambda n: A.zoom(g(n), 0, 130, 900)
    S = [("1a dark", s1(0)), ("1b blinded", s1(1)), ("1c impressed", s1(2)), ("2a", old("03_2a")), ("2b the idea", old("04_2b")), ("3a", old("05_3a")), ("3b", old("06_3b")), ("3c the price", old("07_3c")), ("4a", old("08_4a")), ("4b bliss", old("09_4b")),
         ("4c CRACK", A.star(z("39b_client_crack_A"), 800, 330)), ("4d his tooth", z("39b_client_crack_B")), ("5a the show", wide()), ("5b", g("39c_1_scream")), ("5c", A.say(g("39c_5_hope"), "I need that.", (540, 760, 300), (548, 905), (548, 985))),
         ("6a grin", pov(28)), ("6a the toss", pov(44)), ("6a DRRRRR", pov(70, "DRRRRR")), ("6b the ceiling", fall()), ("6c", sue()), ("6d", sell()), ("7a upstairs", old("v4_7a_upstairs")), ("7b = 1a", old("v4_7b"))]; T = []
    for n, im in S:
        cv2.imwrite(os.path.join(OUT, "v5_%s.png" % n.replace(" ", "_").replace("=", "")), im); t = cv2.resize(im, (315, 560), interpolation=cv2.INTER_AREA); t = np.vstack([np.full((36, 315, 3), 255, np.uint8), t]); cv2.putText(t, n, (6, 26), 0, .7, (0, 0, 0), 2, cv2.LINE_AA); T.append(np.pad(t, ((4, 4), (4, 4), (0, 0)), constant_values=255))
    while len(T) % 8: T.append(np.full_like(T[0], 255))
    cv2.imwrite(os.path.join(OUT, "board_v5.png"), np.vstack([np.hstack(T[k:k + 8]) for k in range(0, len(T), 8)]))
