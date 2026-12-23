"""Covers for the four throne bloopers (after E17), one set: the burnt wall plain behind a gold title, the throne or its piece as the object, Tomas's UPTIMEZ letters small.
Drawn with the films' own rigs, never a film frame (rules-covers 1.6, 1.8, 1.9).   python3 cover_blp.py <canon> <T1> <T2> <T3> <out dir> [names]"""
import sys, os
CAN, TK, OUT, WHICH = sys.argv[1], sys.argv[2:5], sys.argv[5], sys.argv[6:] or ["window", "tv", "carousel", "armrest"]
sys.argv = [sys.argv[0], CAN, *TK, "x.png"]
import blp_3r as R                                                                          # Father with the money, the Client with the remote, the pieces
sys.argv = ["x", CAN, "x", "none"]
import blp_carousel as K
from blp_3 import L, W, B, kit, cairo, cv2, np, dh_cast, client_ps, torn, bit, BITS
sys.path.insert(0, "../season-2/ruby-tv"); import importlib
sys.argv = ["x", CAN, OUT, OUT]; HC = importlib.import_module("cover_hero_v1"); WORD = cv2.imread("../bloopers/letters/word_h.png", -1)


def stage(floor=800, soot=5):
    """the burnt hall as a stage: plain and lit behind the title, soot low at the sides."""
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, 1080, 1920); c = cairo.Context(s); c.scale(2, 2); k = kit.Ctx(c, 0)
    g = cairo.RadialGradient(270, 380, 60, 270, 430, 640); g.add_color_stop_rgb(0, .955, .885, .765); g.add_color_stop_rgb(1, .80, .70, .56); c.set_source(g); c.paint(); r = np.random.default_rng(soot)
    for x, y, R0 in ((20, 470, 95), (522, 420, 80), (505, 640, 110), (40, 690, 70)):                 # the blast's marks
        for m, a in ((1.25, .10), (1, .20), (.62, .34)):
            n = 26; c.new_path()
            for i in range(n): t = i * 2 * np.pi / n; q = R0 * m * (1 if i % 2 else .45 + .25 * r.random()); (c.line_to if i else c.move_to)(x + q * np.cos(t), y + q * np.sin(t))
            c.close_path(); c.set_source_rgba(.17, .16, .18, a); c.fill()
    c.set_source_rgb(.70, .56, .40); c.rectangle(0, floor, 540, 960 - floor); c.fill(); c.set_source_rgb(.17, .11, .08); c.set_line_width(2.6); c.move_to(0, floor); c.line_to(540, floor); c.stroke(); return s, c, k


def at(c, x, y, z, ox=0, oy=0): c.save(); c.translate(x, y); c.scale(z, z); c.translate(-ox, -oy)
def done(s, t1, t2, size=168, brand=246):
    s.flush(); im = np.ndarray((1920, 1080, 4), np.uint8, s.get_data())[..., :3].copy(); im = HC.title(im, t1, size=size, y=440); im = HC.title(im, t2, size=size, y=440 + int(size * .88))
    w = 270; q = cv2.resize(WORD, (w, int(WORD.shape[0] * w / WORD.shape[1])), interpolation=cv2.INTER_AREA).astype(np.float32); x, y = 540 - w // 2, brand; a = q[..., 3:] / 255; R_ = im[y:y + q.shape[0], x:x + w]; R_[:] = (R_ * (1 - a) + q[..., :3] * a).astype(np.uint8); return im


def window():
    """Father in front, not amused; behind him Pam rides the throne, the robot pushes."""
    s, c, k = stage(780); B.ride(k, 304, 826, 1.02, 1, (-1, 0))
    dh_cast.LOOK_GAIN[0] = 6.5; dh_cast.FATHER_LID[0] = 6.5; R._F(k, 142, 1256, 1.86, face="hard", look=(.9, -.4)); return done(s, "VERY", "BUSY.")


def tv():
    """Father shouts from the TV; Pam on the throne has coffee and the robot smiles."""
    s, c, k = stage(790); x, y, w, h = 292, 322, 232, 214
    c.set_source_rgb(.10, .10, .12); c.rectangle(x - 10, y - 10, w + 20, h + 20); c.fill(); c.set_source_rgb(.80, .76, .68); c.rectangle(x, y, w, h); c.fill()
    c.save(); c.rectangle(x, y, w, h); c.clip(); dh_cast.MOUTH_CODE[0] = "A"; dh_cast.LOOK_GAIN[0] = 6.5; R._F(k, x + w / 2, 862, 1.52, face="hard", look=(-.8, .6)); dh_cast.MOUTH_CODE[0] = None; c.restore()
    keep = B.PAM, B.PAM_H[0]; B.PAM, B.PAM_H[0] = B.MUG, B.pam_cut(3, 1).shape[0]; B.ride(k, 174, 836, 1.12, 1, (-.4, 0)); B.PAM, B.PAM_H[0] = keep; return done(s, "CAN'T", "HEAR YOU.")


def fringe(im, px=3):
    """the cut-out's pale rim taken off (its key is 2x, so 3 px = 1.5)."""
    a = cv2.GaussianBlur(cv2.erode((im[..., 3] > 127).astype(np.uint8), cv2.getStructuringElement(2, (2 * px + 1,) * 2)).astype(np.float32), (0, 0), 1.0); u = im.astype(np.float32); u[..., :3] *= (a / np.maximum(u[..., 3] / 255, 1e-3)).clip(0, 1)[..., None]
    u[..., 3] = np.minimum(u[..., 3], a * 255); return np.ascontiguousarray(u.clip(0, 255).astype(np.uint8))


def carousel():
    """Pam and the robot turn Father round on his own throne."""
    s, c, k = stage(785); f = 1.12 / .60; X, F = 262, 822
    for side in (0, np.pi):                                                                  # it goes round: two arrows on the floor
        a0, a1 = side + .22, side + 1.12; E = lambda r, a: (X + r * np.cos(a), F + 6 + .27 * r * np.sin(a))
        pts = [E(218, a) for a in np.linspace(a0, a1, 24)] + [E(238, a1), E(198, a1 + .26), E(160, a1)] + [E(180, a) for a in np.linspace(a1, a0, 24)]
        c.new_path(); [c.line_to(*p) for p in pts]; c.close_path(); c.set_line_join(1); c.set_source_rgb(1, .80, .22); c.fill_preserve(); c.set_source_rgb(.17, .11, .08); c.set_line_width(3); c.stroke()
    K.pam_push(k, X + 108 * f, F + 6, f); keep, K.DAD = K.DAD, fringe(K.DAD);
    B.throne(k, X, F, 1.12)
    for x in (201, 322): c.arc(x, 552, 7, 0, 7); c.set_source_rgb(.115, .10, .10); c.fill()              # the back's two studs sat by his jaw like earrings
    z = 192 * f * 1.02 / K.DAD.shape[0]; K.paste(k, K.DAD, X, F - 6 * f, z, K.DAD.shape[1] / 2, K.DAD.shape[0]); K.DAD = keep
    B.robot(k, X - 98 * f, F + 14, .50 * f, ((-22, -6), (66, 112)), .10, (1, 0)); return done(s, "SPIN", "THE BOSS.")


def dad(c, k):
    """Father counting (Tomas's cell) with the rig's head over it once more: at this size the cell's own chin line showed under the rig's."""
    R.father(k, *R.P.FA, look=(.25, 1)); hx, cy, z = R.P.FA[0], R.CHINY, R.GZ; p = lambda u, v: (hx + (u - R.HX) * z, cy + (v - R.CHIN) * z)
    c.new_path(); [c.line_to(*p(*q)) for q in ((205, 240), (315, 240), (300, 290), (262, 296), (222, 290))]; c.close_path(); c.set_source_rgb(.86, .68, .58); c.fill()
    c.save(); c.new_path(); [c.line_to(*p(*q)) for q in ((90, -60), (90, 214), (124, 220), (166, 250), (205, 266), (258, 272), (311, 266), (350, 250), (394, 220), (430, 214), (430, -60))]; c.close_path(); c.clip(); R._F(k, *R.P.FA, face="hard", look=(.25, 1)); c.restore()


def armrest():
    """Pam with the armrest still in her fist, Father counts on."""
    s, c, k = stage(790); S = 1.12; TX, F = 322, 820
    B.shadow(k, TX, F, 78 * S / .6); L.throne(k, TX, F, S, arms=(-1,)); torn(k, TX + 90 * S, F - 112 * S, -1, S * 1.15)
    at(c, 92, 560, 1.72, 134, 560); dad(c, k); c.restore()
    c.save(); c.translate(0, 0); kit.cut(k, [(-12, 752), (206, 752), (206, 1000), (-12, 1000)], (.47, .28, .16), lw=2.6); kit.cut(k, [(-12, 704), (222, 704), (222, 754), (-12, 754)], (.60, .37, .21), lw=2.6); c.restore()      # his desk, as in the film
    L.pam(k, 268, 1142, 2.95, held=lambda kk: (L.armrest(kk, 2.3, .30), torn(kk, 2.3, 17 * 2.3, 1, 2.6)))
    for i, x, y, a in ((0, 452, 560, .4), (1, 506, 620, 2), (4, 462, 640, 1.1), (9, 520, 540, .5), (14, 484, 500, .8), (18, 512, 860, 2.4)): bit(c, BITS[i], x, y, a, 1.7)
    return done(s, "GOOD", "HANDS.")


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True); HC.OUT = OUT; print("L.S", L.S, L.FEET)
    for n in WHICH: im = globals()[n](); cv2.imwrite(f"{OUT}/cover_blp_{n}_v1.png", im)
    A = [cv2.imread(f"{OUT}/cover_blp_{n}_v1.png") for n in ("window", "tv", "carousel", "armrest")]; s = np.full((1290, 4 * 460 + 20, 3), 245, np.uint8)      # checks: with the app's zones, the feed size, the grid crop
    for i, a in enumerate(A):
        x = 20 + i * 460; o = a.copy(); o[:240] = (200, 0, 200); o[1680:] = (0, 0, 220); s[20:804, x:x + 441] = cv2.resize(cv2.addWeighted(o, .3, a, .7, 0), (441, 784), interpolation=3)
        s[840:1053, x:x + 120] = cv2.resize(a, (120, 213), interpolation=3); s[840:1240, x + 140:x + 440] = cv2.resize(a[240:1680], (300, 400), interpolation=3)
        cv2.putText(s, "120x213", (x, 1080), 0, .6, (0, 0, 0), 2); cv2.putText(s, "grid 3:4", (x + 140, 1268), 0, .6, (0, 0, 0), 2)
    cv2.imwrite(f"{OUT}/cover_blp_checks_v1.png", s)
