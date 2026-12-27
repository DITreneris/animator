"""Toothgate, the first five stills (next/2-toothgate-v2.md, shots 1, 4, 7, 8, 11; Tomas 26 Dec 08:22: opening A, Otto's tag A, the throw A).
    E02_CUT=<E02 cut> python3 wom_02_stills_v1.py [1 4 ...] -> board/toothgate/still_NN.png, stills_v1.png, stills_v1_zones.png"""
import os, sys, glob, cv2, cairo, numpy as np
ARGS = [int(a) for a in sys.argv[1:] if a.isdigit()]                                    # before the imports: an old module rewrites sys.argv
import wom_02_props_v1 as Q
H, S2, BACK, W, HH = Q.H, Q.S2, Q.BACK, 1080, 1920; OUT = os.path.join(H, "board", "toothgate"); sys.path[:0] = [os.path.join(S2, "split"), os.path.join(S2, "runway", "reusable", "ruby-mic"), os.path.join(S2, "ruby-tv"), os.path.join(S2, "..", "src")]
import studio_downtime_s2 as SD
import tv_kit as TV
from ruby_mic import Rig
import wom_toothgate_board_v1 as OLD
KS = os.path.join(S2, "episodes", "04-first-contract", "set", "set_gemini"); SD.V3[0] = True


def studio(cx, cy, w, lamp=0.):
    """the studio drawn sharp at any size: (cx, cy) in 1080 px in the middle of the frame, w = the 1080 px shown."""
    z = 2 * W / w; s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, HH); c = cairo.Context(s); c.translate(W / 2, HH / 2); c.scale(z, z); c.translate(-cx / 2, -cy / 2); SD.studio(SD.kit.Ctx(c, 0), "C"); s.flush(); return np.ndarray((HH, W, 4), np.uint8, s.get_data())[..., :3].copy()


def head(im): im = im.copy(); im[:240] = TV.HEAD; return TV.live(im)


def s1():
    """the suspect: the microphone has just arrived."""
    im = studio(868, 1290, 330); im = Q.bagel(im, 575, 905, 245, tag=True); R = Rig(); im = R.frame(5., im, target=(440, 900), k=1.05, talk=.1, hold=20., mic_angle=-24, clear=(-150, 60)); print("mic", R.short, round(R.elbow)); return head(im)


def s4():
    """Benny shows his customers what they should not see."""
    p = cv2.imread(os.path.join(KS, "benny_self", "35_benny_self_fixed.png")); scr = np.float32([(560, 853), (786, 829), (838, 1314), (608, 1344)]); live = s1(); live = live[240:1700, 24:884]; h, w = live.shape[:2]
    G = Q.ink(np.zeros((h, w, 3), np.uint8), lambda c: None); G[:] = live; M = cv2.getPerspectiveTransform(np.float32([(0, 0), (w, 0), (w, h), (0, h)]), scr); q = cv2.warpPerspective(G, M, (p.shape[1], p.shape[0]), flags=cv2.INTER_AREA); m = cv2.warpPerspective(np.ones((h, w), np.float32), M, (p.shape[1], p.shape[0]))[..., None]; p = (p * (1 - m) + q * m).astype(np.uint8)
    f = cv2.imread(os.path.join(S2, "characters", "new_faces_library", "benny", "11.png"), -1); z = p[960:1300, 885:1150]; m = ((z.max(2).astype(int) - z.min(2) < 42) & (z.min(2) > 120)).astype(np.uint8); m[290:] = 0; z[:] = cv2.inpaint(z, cv2.dilate(m, np.ones((7, 7), np.uint8)), 5, cv2.INPAINT_TELEA)      # the old cut's grey rim
    p = Q.lay(p, f, *FACE); sg = p[:, 60:800].copy(); y = np.arange(480, 720); p[480:720, 380:800] = cv2.GaussianBlur(np.repeat(p[480:720, 806:812].mean(1, keepdims=True), 420, 1).astype(np.uint8), (0, 0), 3); x0, y0, n = 480, 520, 790; return cv2.resize(p[y0:y0 + int(n * 16 / 9), x0:x0 + n], (W, HH), interpolation=cv2.INTER_CUBIC)


FACE = (1016, 1130, 1.05, 0)


def s7():
    """above the victim, below the one he misses."""
    a = cv2.imread(os.path.join(BACK, "39c_5_hope.jpg")); a = a[425:425 + int(1449 * 660 / 1080)]; a = cv2.resize(a, (W, 660), interpolation=cv2.INTER_AREA); b = studio(868, 1290, 400); b = Q.bagel(b, 575, 925, 178); R = Rig(); b = R.frame(5., b, target=(470, 930), k=1.05, talk=.1, hold=20., mic_angle=-24, clear=(-140, 60)); im = np.zeros((HH, W, 3), np.uint8); im[240:900] = a; im[900:] = b[715:715 + 1020]
    im = Q.ink(im, lambda c: (c.rectangle(0, 893, W, 14), c.set_source_rgb(.93, .76, .40), c.fill())); return TV.cap(head(im), "client", "My bagel.", 40)


def R05():
    """her picture with the collar, the neck and the waist put back (the cut took them for the wall), and her eyes on the suspect."""
    r = OLD.ruby("R05").copy(); src = cv2.imread(os.path.join(S2, "characters", "ruby_library", "ruby_R05.png")); a = r[..., 3]; h, w = a.shape
    if r.shape[:2] != src.shape[:2]:
        m = cv2.matchTemplate(src, r[200:600, w // 3:w // 3 + 260, :3], cv2.TM_SQDIFF_NORMED); _, _, (x, y), _ = cv2.minMaxLoc(m); x -= w // 3; y -= 200; print("R05 at", x, y); src = src[max(y, 0):max(y, 0) + h, max(x, 0):max(x, 0) + w]
    f = np.zeros((h, w), np.uint8); cv2.fillPoly(f, [np.int32([(246, 618), (300, 610), (345, 604), (480, 604), (520, 612), (578, 618), (520, 832), (432, 972), (430, 1142), (394, 1142), (394, 972), (305, 832)])], 1); g = f > 0; r[..., :3][g] = src[:h, :w][g]; r[..., 3][g] = 255
    z = r[535:606, 220:580]; e = np.zeros(z.shape[:2], np.uint8)                              # slivers of the old wall under the chin
    for q in ((96, 92, 160), (110, 183, 220), (175, 205, 228), (140, 155, 215)): e |= (np.abs(z[..., :3].astype(int) - q).max(2) < 26).astype(np.uint8)
    e[:, 125:255] = 0; z[..., 3][cv2.dilate(e, np.ones((3, 3), np.uint8)) > 0] = 0
    Y, X = np.mgrid[0:h, 0:w].astype(np.float32); d = np.zeros((h, w), np.float32)
    for ex, ey in EYES: d += np.exp(-((X - ex) / 34) ** 2 - ((Y - ey) / 30) ** 2)
    r[..., :3] = cv2.remap(r[..., :3], X - 15 * d, Y - 5 * d, cv2.INTER_CUBIC); return r


EYES = ((322, 356), (494, 356))


def s8():
    """the lamp turned by itself; it sweats."""
    im = studio(775, 1180, 610); g = np.zeros((HH, W), np.float32); cv2.fillPoly(g, [np.int32([(905, 640), (960, 745), (800, 1235), (560, 1130)])], 1.); g = cv2.GaussianBlur(g, (0, 0), 14)[..., None] * .42; im = (im * (1 - g) + np.float32((205, 246, 255)) * g).astype(np.uint8); im = Q.bagel(im, 706, 1110, 112, sweat=1)
    r = R05(); im = OLD.put(im, r, .85, r.shape[1] / 2, 0, (262, 500)); return TV.cap(head(im), "ruby", "Is that sweat?")


def s11():
    """it comes home; the last two run."""
    im = OLD.EXT.copy(); b = OLD.benny(9); k = 400 / (b.shape[0] * .74); y = 1118; l = OLD.put(im, b, k, b.shape[1] / 2, b.shape[0] * .74, (560, y)); l[y:] = im[y:]; im = l; im = cv2.resize(im[300:1900, 90:990], (W, HH), interpolation=cv2.INTER_CUBIC)
    for who, x in (("green_coat_woman/walk_R_02", 745), ("gym_guy/walk_R_03", 950)): im = OLD.crowd(im, who, x, 1448, 570)
    im = Q.ink(im, lambda c: [(c.move_to(20 + 26 * i, 1340 + 34 * i), c.line_to(130 - 10 * i, 1340 + 34 * i), c.set_source_rgba(1, .97, .9, .8), c.set_line_width(9), c.stroke()) for i in range(3)]); return Q.bagel(im, 265, 1378, 72, deg=70)


S = {1: (s1, "1  0:00 the microphone waits"), 4: (s4, "4  \"That's my bagel!\""), 7: (s7, "7  \"Your tooth?\" \"My bagel.\""), 8: (s8, "8  \"Is that sweat?\""), 11: (s11, "11  it comes home, they run")}
if __name__ == "__main__":
    for n in ARGS or S: cv2.imwrite(os.path.join(OUT, "still_%02d.png" % n), S[n][0]()); print(n)
    for z in (0, 1):
        T = []
        for n in S:
            im = cv2.imread(os.path.join(OUT, "still_%02d.png" % n))
            if z:
                o = im.copy(); [cv2.rectangle(o, a, b, (60, 60, 230), -1) for a, b in (((0, 0), (1080, 192)), ((940, 760), (1080, 1720)), ((0, 1440), (1080, 1920)))]; im = cv2.addWeighted(im, .6, o, .4, 0)
            q = cv2.resize(im, (432, 768), interpolation=cv2.INTER_AREA); q = np.vstack([q, np.full((46, 432, 3), 255, np.uint8)]); cv2.putText(q, S[n][1], (4, 800), 0, .74, (20, 20, 20), 2, cv2.LINE_AA); T.append(np.pad(q, ((6, 0), (6, 6), (0, 0)), constant_values=255))
        cv2.imwrite(os.path.join(OUT, "stills_v1%s.png" % ("_zones" if z else "")), np.hstack(T))
