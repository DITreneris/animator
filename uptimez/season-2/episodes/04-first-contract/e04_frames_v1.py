"""E04 first two camera frames on the kiosk set (G2b; Tomas 22 Dec: "two camera frames first").
  IC  beat 2.1: the passer-by's phone in the foreground (over his shoulder), the sign and Benny in one frame;
      the sign's bagel and the phone's query bagel are ONE function (shared.bagel), so they match exactly.
  F0  beat 1.1, frame 0: Don's shoes at Q1, one wrapped in the contract, paper heaped, the second shoe being reached.
Plate A = the picked Gemini kiosk. Benny = Gemini body cell (bodies_v2). The passer-by's hand and Don's legs are
code STAND-INS for staging only: season-2 hands come from the Gemini library (no passer-by cell exists yet).
  python3 e04_frames_v1.py <out dir>"""
import os, sys, math
import cv2, numpy as np, cairo
HERE = os.path.dirname(os.path.abspath(__file__))
S2 = os.path.normpath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(S2, "location-code"))
sys.path.insert(0, os.path.normpath(os.path.join(S2, "..", "src")))
from s02_locations.shared import bagel
from s02_locations.ink import INK, line, path, oval, rect, local
import of_ui as U
sys.path.insert(0, os.path.join(S2, "split"))
import s2_contract as K

OUT = sys.argv[1] if len(sys.argv) > 1 else "/tmp/e04f"
W, H = 1080, 1920
PLATE = os.path.join(HERE, "set", "set_gemini", "bagel_kiosk_gemini_picked.jpg")
BODIES = os.path.join(S2, "characters", "new_faces_library", "bodies_v2", "benny_01-08.jpg")


def surf(w=W, h=H):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h)
    return s, cairo.Context(s)


def over(base, s):
    """Composite a premultiplied cairo ARGB surface over a BGR uint8 image."""
    a = np.ndarray((s.get_height(), s.get_width(), 4), np.uint8, s.get_data()).copy()
    al = a[..., 3:4].astype(np.uint16)
    return (a[..., :3].astype(np.uint16) + base.astype(np.uint16) * (255 - al) // 255).clip(0, 255).astype(np.uint8)


def cell(path_, n, cols=4, rows=2):
    """Cut one Gemini body cell on its plain ground: flood from the corners, keep the biggest blob."""
    im = cv2.imread(path_)
    ch, cw = im.shape[0] // rows, im.shape[1] // cols
    r, c = divmod(n, cols)
    cimg = im[r * ch + 6:(r + 1) * ch - 6, c * cw + 6:(c + 1) * cw - 6].copy()
    h, w = cimg.shape[:2]
    mask = np.zeros((h + 2, w + 2), np.uint8)
    for p in ((0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1), (w // 2, 0)):
        cv2.floodFill(cimg.copy(), mask, p, 0, (14, 14, 14), (14, 14, 14), cv2.FLOODFILL_FIXED_RANGE | cv2.FLOODFILL_MASK_ONLY | (255 << 8))
    fg = (mask[1:-1, 1:-1] == 0).astype(np.uint8)
    n_, lab, st, _ = cv2.connectedComponentsWithStats(fg)
    big = 1 + np.argmax(st[1:, cv2.CC_STAT_AREA])
    fg = (lab == big).astype(np.uint8) * 255
    fg = cv2.GaussianBlur(fg, (3, 3), 0)
    x, y, ww, hh = cv2.boundingRect((fg > 128).astype(np.uint8))
    return cimg[y:y + hh, x:x + ww], fg[y:y + hh, x:x + ww]


def paste(base, img, alpha, cx, top, scale, clip_below=None):
    img = cv2.resize(img, None, fx=scale, fy=scale, interpolation=cv2.INTER_AREA)
    alpha = cv2.resize(alpha, None, fx=scale, fy=scale, interpolation=cv2.INTER_AREA)
    h, w = img.shape[:2]
    x0, y0 = int(cx - w / 2), int(top)
    if clip_below is not None:
        alpha[max(0, clip_below - y0):] = 0
    xs, ys = max(0, x0), max(0, y0)
    xe, ye = min(base.shape[1], x0 + w), min(base.shape[0], y0 + h)
    a = alpha[ys - y0:ye - y0, xs - x0:xe - x0, None].astype(np.float32) / 255
    roi = base[ys:ye, xs:xe].astype(np.float32)
    base[ys:ye, xs:xe] = (img[ys - y0:ye - y0, xs - x0:xe - x0] * a + roi * (1 - a)).astype(np.uint8)


def sign(c):
    """The kiosk sign redrawn: one picture + one word (D81), the bagel now big (concept change 2)."""
    with local(c, 0, 0):
        path(c, [(96, 360), (566, 352), (572, 520), (100, 528)], "f6ecdc", INK, 5)
        bagel(c, 190, 440, 70)
        c.select_font_face("Inter", 0, 1); c.set_font_size(68)
        c.set_source_rgb(*[v / 255 for v in (172, 57, 57)]); c.move_to(276, 466); c.show_text("BAGELS")


def find_screen(c, h):
    """The phone: the query IS the sign's bagel (same function, big), then the story word 0 RESULTS."""
    U._base(c, h); U.status(c)
    U.txt(c, "FIND", 50, 23, 7.2, U.TXT, True, 0.5)
    c.set_source_rgb(*U.LINE); c.rectangle(0, 28, 100, 0.5); c.fill()
    U.card(c, 8, 35, 84, 50, 8)
    bagel(c, 50, 60, 19)
    U.txt(c, "0", 50, 135, 42, U.RED, True, 0.5)
    U.txt(c, "RESULTS", 50, 157, 15, U.TXT, True, 0.5)


SKIN, COAT = "e0a98b", "3d4a5c"


def frame_ic():
    base = cv2.resize(cv2.imread(PLATE), (W, H))
    s, c = surf(); sign(c); base = over(base, s)
    img, al = cell(BODIES, 0)                     # cell 1: hopeful, at the counter
    paste(base, img, al, 690, 735, 0.92, clip_below=1132)
    s, c = surf()
    # the passer-by from behind, left foreground (code stand-in: hair, ear, coat)
    path(c, [(-20, 1920), (-20, 1380), (40, 1300), (170, 1270), (300, 1300), (380, 1420), (400, 1920)], COAT, INK, 5)
    path(c, [(110, 1290), (170, 1240), (240, 1290)], "e9e1d2", INK, 4)
    oval(c, 262, 1150, 24, 38, SKIN, INK, 4)
    oval(c, 165, 1135, 100, 124, "5a3b2a", INK, 5)
    line(c, [(110, 1055), (190, 1040), (245, 1075)], "73503a", 5, .8)
    # his right arm: a tapered sleeve from the shoulder, the cuff, the wrist into the heel of the hand under the phone
    path(c, [(290, 1920), (300, 1500), (345, 1230), (360, 1150), (455, 1150), (445, 1260), (430, 1520), (460, 1920)], COAT, INK, 5)
    path(c, [(352, 1168), (365, 1135), (452, 1135), (458, 1170)], "e9e1d2", INK, 4)                       # shirt cuff
    with local(c, 395, 840, angle=-0.05):
        path(c, [(-38, 300), (-30, 230), (60, 225), (78, 300)], SKIN, INK, 4)                             # wrist
        path(c, [(-75, 215), (-80, 170), (90, 170), (95, 230), (60, 262), (-40, 262)], SKIN, INK, 4)       # heel of the hand, behind the phone's foot
        U.rr(c, -135, -235, 270, 470, 40); c.set_source_rgb(.10, .11, .14); c.fill_preserve()
        c.set_source_rgb(41 / 255, 28 / 255, 23 / 255); c.set_line_width(5); c.stroke()
        U.full(c, -121, -221, 242, 442, find_screen)
        path(c, [(-150, 205), (-176, 150), (-168, 60), (-148, 40), (-126, 58), (-126, 150), (-112, 200)], SKIN, INK, 4)   # thumb up our edge
        line(c, [(-154, 70), (-140, 66)], "c48a70", 3)
        for k in range(4):
            path(c, [(132, 20 + k * 50), (160, 24 + k * 50), (166, 52 + k * 50), (140, 62 + k * 50), (128, 50 + k * 50)], SKIN, INK, 3.5)  # four fingertips round the far edge
    base = over(base, s)
    return base


def shoe(c, x, y, toe):
    """A dark oxford seen from the front and a little above; toe = -1 points down-left, +1 down-right."""
    with local(c, x, y):
        c.scale(toe, 1)
        path(c, [(-60, -40), (-20, -70, 50, -62, 70, -30), (95, 5, 90, 45, 40, 52), (-20, 58, -95, 45, -80, 0)], "1d1a1a", INK, 5)
        path(c, [(-35, -42), (5, -62), (40, -40), (20, -18), (-25, -20)], "332d2c", INK, 3)
        line(c, [(-55, 20), (10, 35)], "6a605a", 5, .6)


CONTRACT = [  # one sheet: off the counter, down between his legs, round both ankles, pooled in front
    K.Piece([(560, 240), (600, 420), (535, 620), (575, 820), (530, 960), (545, 1035)], 150, "back", (0.0, 0.0), seed=1),
    K.Piece([(545, 1035), (620, 1088), (720, 1096), (790, 1066)], 105, "front", (0.0, 0.25), seed=2),
    K.Piece([(790, 1066), (720, 1028), (600, 1018), (500, 1032)], 95, "back", (0.25, 2.9), text=False, seed=3),
    K.Piece([(500, 1032), (430, 1090), (350, 1096), (296, 1070)], 105, "front", (6.0, 6.28), seed=4),
    K.Piece([(296, 1070), (250, 1170), (300, 1290), (520, 1318), (720, 1300), (860, 1325)],
            115, "front", (6.28, 6.28), shadow=True, seed=5),
]


def frame_0():
    """CU at Q1, A low: the plate's lower left at 2.06x (14 % tighter than the first pass); feet stand at y ~1300."""
    p = cv2.resize(cv2.imread(PLATE), (W, H))
    x0, y0, cw = 100, 1021, 525
    crop = p[y0:y0 + int(cw * 16 / 9), x0:x0 + cw]
    base = cv2.resize(crop, (W, H), interpolation=cv2.INTER_CUBIC)
    s, c = surf()
    K.draw(c, CONTRACT, "back")
    for lx in (420, 660):                                        # Don's trousers (stand-in), knees off the top
        path(c, [(lx - 62, -10), (lx + 62, -10), (lx + 68, 1155), (lx - 68, 1155)], "2b2f3a", INK, 6)
        line(c, [(lx, 40), (lx + 2, 1130)], "3a3f4d", 5)
    shoe(c, 400, 1200, -1)
    shoe(c, 680, 1200, 1)
    K.draw(c, CONTRACT, "front")
    K.seal(c, 800, 1312, 30)
    base = over(base, s)
    return base


def mock(im):
    """The app's dead zones at 540 (top bar, rail, captions), drawn faint."""
    o = im.copy()
    cv2.rectangle(o, (0, 0), (539, 95), (0, 0, 0), -1)
    cv2.rectangle(o, (471, 380), (539, 860), (0, 0, 0), -1)
    cv2.rectangle(o, (0, 721), (539, 959), (0, 0, 0), -1)
    return cv2.addWeighted(o, 0.35, im, 0.65, 0)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    tiles = []
    for name, fn in (("ic", frame_ic), ("f0", frame_0)):
        im = fn()
        cv2.imwrite(os.path.join(OUT, f"e04_{name}_v1_1080.png"), im)
        s540 = cv2.resize(im, (540, 960), interpolation=cv2.INTER_AREA)
        s270 = cv2.resize(im, (270, 480), interpolation=cv2.INTER_AREA)
        t270 = np.full((960, 270, 3), 255, np.uint8); t270[:480] = s270
        tiles += [mock(s540), t270]
    cv2.imwrite(os.path.join(OUT, "e04_frames_v1_sheet.png"), np.hstack(tiles))
    print("ok")
