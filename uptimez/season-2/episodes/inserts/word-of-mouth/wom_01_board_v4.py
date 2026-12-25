"""Word of Mouth #1 "Dr. Otto": v4 of the end (Tomas 23 Dec, 14:23): the tooth cannot be mended, the ceiling falls, "Friday. Or I sue." a second time, and the same drilling reaches Vale one floor up.
Only the new or changed shots (6b-7b) and two of "The Interview" (I1, I2); shots 1a-6a stay as v3 drew them.      E02_DIR=... python3 wom_01_board_v4.py -> board/wom01/v4_*.png, board/wom01/board_v4.png"""
import os, sys
import cv2, cairo, numpy as np
import wom_01_board_v3 as A
F, B1, P, DENT, OUT, W, HH = A.F, A.B1, A.P, A.DENT, A.OUT, A.W, A.HH
CR = {n: cv2.imread(os.path.join(DENT, "props", "crack_%d.png" % n), -1) for n in (1, 2, 3)}; rng = np.random.default_rng(3)


def surgery(tv=False, n=1):
    base = cv2.imread(os.path.join(DENT, "gemini", "27c_surgery_patient.jpg")); empty = cv2.imread(os.path.join(DENT, "gemini", "27d2_surgery_empty.jpg")); B1.clear_old_tv(base); B1.clear_old_tv(empty); m = np.zeros(base.shape[:2], np.uint8); cv2.circle(m, (316, 1486), 84, 255, -1); base[m > 0] = empty[m > 0]; im = crack(A.zoom(base, 0, 640, 560), n, (330, -60), 1.7)      # one crack only: E05 starts from it; behind the TV
    return F.V.s2_tv.on_plate(im, cv2.imread(os.path.join(DENT, "tv", "tv_ruby_don.png")), hang=True) if tv else im


def patient(im, at=(345, 1060), i=13):
    c = A.client(i, "23c_client_T_turn.png"); n = int(c.shape[0] * .74); a = c[:n].copy(); a[-30:, :, 3] = (a[-30:, :, 3] * np.linspace(1, 0, 30)[:, None]).astype(np.uint8); a = cv2.warpAffine(a, cv2.getRotationMatrix2D((a.shape[1] / 2, a.shape[0] / 2), 14, .92), (a.shape[1], a.shape[0])); return A.put(im, a, 520 / a.shape[0], a.shape[1] / 2, a.shape[0] / 2, at)


def crack(im, n, at, z):
    c = CR[n]; return A.put(im, c, z, c.shape[1] / 2, 0, at)


def dust(im, spots):
    lay = np.zeros((HH, W), np.uint8); [cv2.circle(lay, (int(x), int(y)), int(r), int(255 * a), -1) for x, y, r, a in spots]; al = (cv2.GaussianBlur(lay, (0, 0), 9).astype(np.float32) / 255)[..., None]; return (im * (1 - al) + np.float32((224, 236, 241)) * al).astype(np.uint8)


def with_otto(im, face):
    sh = im.copy(); im = A.otto(im, face, 2.1, (800, 640)); hsv = cv2.cvtColor(sh, cv2.COLOR_BGR2HSV); q = ((hsv[..., 0] > 98) & (hsv[..., 0] < 116) & (hsv[..., 1] > 120)).astype(np.uint8); q = cv2.morphologyEx(q, cv2.MORPH_CLOSE, np.ones((25, 25), np.uint8)); q = cv2.dilate(q, np.ones((9, 9), np.uint8)); q[:800] = 0; q[1050:] = 1; return np.where(q[..., None] > 0, sh, im)


def word(im, text, x, y, size, rot, col):
    def fn(c):
        c.translate(x, y); c.rotate(rot); c.select_font_face("Lilita One"); c.set_font_size(size); c.move_to(0, 0); c.text_path(text); c.set_line_join(1); c.set_source_rgb(.13, .09, .09); c.set_line_width(size * .16); c.stroke_preserve(); c.set_source_rgb(*col); c.fill()
    return A.ink(im, fn)


def drill():
    """he drills: the tooth gives nothing, the ceiling does."""
    im = with_otto(surgery(), OT_FALL); im = patient(im); im = dust(im, [(470 + rng.uniform(-90, 90), y, rng.uniform(26, 60), .55) for y in range(330, 800, 45)])
    im = F.bits(im, [(420, 420, 3.2, .4, 0), (560, 610, 2.3, 1.9, 0), (330, 690, 1.7, 2.6, 0), (500, 790, 1.4, .9, 0), (610, 330, 1.5, 3.2, 0), (250, 520, 1.2, 1.1, 0)]); return word(im, "DRRRRR", 90, 1500, 190, -.08, (.95, .93, .88))


def after(text, tv, below=(345, 1040, 200)):
    im = surgery(tv); im = im if tv else with_otto(im, OT_AFTER); im = patient(im); im = dust(im, [(300, 850, 50, .75), (390, 838, 42, .7), (240, 885, 30, .6), (640, 935, 60, .5), (760, 960, 45, .5)])
    im = F.bits(im, [(330, 822, 2.3, .3, 0), (640, 905, 2.6, 2.2, 0), (790, 935, 1.6, 1.0, 0), (560, 1420, 2.0, 1.4, 0), (700, 1520, 1.3, 2.8, 0), (170, 1500, 1.5, .5, 0)]); return A.say(im, text, below, (380, 1150), (380, 1235))


def vale(hit):
    """one floor up: the table hums, the tooth trembles; then the lump, the flash, one eye shut."""
    b = F.flat[0].copy()
    if hit:
        m = np.zeros((1024, 1024), np.float32); m[300:372, 516:636] = 1; m = cv2.GaussianBlur(m, (9, 9), 0)[..., None]; b[..., :3] = (b[..., :3] * (1 - m) + F.BLINK[..., :3] * m).astype(np.uint8)
    im = F.sit(b, F.flat[1], F.flat[2], ck=0)
    if not hit:
        g = im.copy(); g = A.put(g, A.TOOTH, .52, A.TOOTH.shape[1] / 2, A.TOOTH.shape[0], (704, F.E + 34)); im = cv2.addWeighted(g, .4, im, .6, 0)
    im = A.put(im, A.TOOTH, .52, A.TOOTH.shape[1] / 2, A.TOOTH.shape[0], (690, F.E + 40))
    if hit:
        im = F.bits(im, [(F.PX, F.PY, F.BIG, 3., 0)])
    im = F.crop(im, 60, 640, 760); return A.sparkle.draw(im, 860, 800, 190, .45) if hit else word(im, "drrr", 330, 1500, 120, -.05, (.95, .93, .88))


def talk(which):
    """The Interview, from the podcast frame that exists (location-pack/vale, P1_otto)."""
    im = P.scene("podcast", [("vale" if which == 1 else "vale_blink", 285, .84), ("otto", 790, .84)], P.V.V1.card(), props=[("mic", 588, 1486, .60), ("mic", 1000, 1486, .60)])[..., :3].copy()
    if which == 1:
        return A.say(im, "When I drill, the ceiling falls.", (790, 1030, 280), (790, 1125), (790, 1200))
    im = dust(im, [(287 + rng.uniform(-34, 34), y, rng.uniform(14, 34), .5) for y in range(40, 800, 60)]); im = F.bits(im, [(270, 818, 2.2, .3, 0), (330, 560, 1.3, 1.9, 0), (240, 330, .9, 2.6, 0)]); return A.say(im, "At three.", (790, 1030, 280), (790, 1125), (790, 1200))


if __name__ == "__main__":
    pick = os.path.join(OUT, "_otto_faces.png")
    if not os.path.exists(pick):
        cv2.imwrite(pick, np.vstack([np.hstack([cv2.putText(cv2.resize(A.OT(r * 12 + k + 1)[..., :3], (150, 170)), str(r * 12 + k + 1), (4, 26), 0, .8, (0, 0, 255), 2) for k in range(12)]) for r in range(4)]))
    OT_FALL, OT_AFTER = [int(v) for v in os.environ.get("OF", "17,21").split(",")]
    S = [("6b the ceiling", drill()), ("6c", after("Friday. Or I sue.", 0)), ("6d", after("Sell him.", 1)), ("7a upstairs", vale(0)), ("7b", vale(1)), ("Interview 1", talk(1)), ("Interview 2", talk(2))]; T = []
    for n, im in S:
        cv2.imwrite(os.path.join(OUT, "v4_%s.png" % n.replace(" ", "_")), im); t = cv2.resize(im, (405, 720), interpolation=cv2.INTER_AREA); t = np.vstack([np.full((44, 405, 3), 255, np.uint8), t]); cv2.putText(t, n, (8, 30), 0, .85, (0, 0, 0), 2, cv2.LINE_AA); T.append(np.pad(t, ((4, 4), (4, 4), (0, 0)), constant_values=255))
    cv2.imwrite(os.path.join(OUT, "board_v4.png"), np.hstack(T))
