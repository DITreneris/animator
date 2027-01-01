"""*My Turn*: four stills from what the libraries hold, no generation (Tomas, 31 Dec 2026).
  UPTIMEZ_CANON=<uptimez> python3 stills_v1.py <out dir> [finger office cain car]"""
import os, sys, math
H_ = os.path.dirname(os.path.abspath(__file__)); S2 = os.path.normpath(os.path.join(H_, "..", "..", "..")); CAN = os.environ.get("UPTIMEZ_CANON", "/home/claude/uptimez")
OUT = sys.argv[1]; WANT = sys.argv[2:] or ["finger", "office", "cain", "car"]; W, H = 1080, 1920
import cv2, numpy as np, cairo


def flood(im, tol=14, seeds=None):
    """a figure on a flat ground -> BGRA; the ground is poured in from the edges and stops at the ink"""
    h, w = im.shape[:2]; m = np.zeros((h + 2, w + 2), np.uint8); b = cv2.GaussianBlur(im, (0, 0), .8)
    for p in seeds or [(2, 2), (w - 3, 2), (2, h - 3), (w - 3, h - 3), (w // 2, 2)]:
        cv2.floodFill(b, m, p, 0, (tol,) * 3, (tol,) * 3, 4 | (255 << 8) | cv2.FLOODFILL_MASK_ONLY | cv2.FLOODFILL_FIXED_RANGE)
    a = 255 - m[1:-1, 1:-1]; n, l, s, _ = cv2.connectedComponentsWithStats((a > 0).astype(np.uint8)); a = ((l == 1 + np.argmax(s[1:, 4])) * 255).astype(np.uint8)
    return np.dstack([im, cv2.GaussianBlur(cv2.erode(a, np.ones((3, 3), np.uint8)), (0, 0), .8)])


def green(im):
    f = im.astype(np.float32); ex = f[..., 1] - np.maximum(f[..., 0], f[..., 2]); al = np.clip(1 - (ex - 20) / 150, 0, 1); f[..., 1] = np.minimum(f[..., 1], np.maximum(f[..., 0], f[..., 2]) + 12 * (al > .98)); return np.dstack([f, al * 255]).astype(np.uint8)


def crop(q):
    y, x = np.where(q[..., 3] > 40); return q[y.min():y.max() + 1, x.min():x.max() + 1]


def size(q, h):
    k = h / q.shape[0]; p = q.astype(np.float32); p[..., :3] *= p[..., 3:] / 255; p = cv2.resize(p, None, fx=k, fy=k, interpolation=cv2.INTER_AREA if k < 1 else cv2.INTER_CUBIC); a = np.clip(p[..., 3:], 0, 255); return np.dstack([np.clip(p[..., :3] / np.maximum(a / 255, 1e-3), 0, 255), a]).astype(np.uint8)


def put(im, q, x, y):
    h, w = q.shape[:2]; x, y = int(x), int(y); a0, a1, b0, b1 = max(0, x), min(im.shape[1], x + w), max(0, y), min(im.shape[0], y + h)
    if a1 > a0 and b1 > b0: s = q[b0 - y:b1 - y, a0 - x:a1 - x].astype(np.float32); a = s[..., 3:] / 255; im[b0:b1, a0:a1] = (im[b0:b1, a0:a1] * (1 - a) + s[..., :3] * a).astype(np.uint8)
    return im


def shade(im, x, y, rx, ry=16, k=.35):
    m = np.zeros(im.shape[:2], np.float32); cv2.ellipse(m, (int(x), int(y)), (int(rx), int(ry)), 0, 0, 360, 1, -1); im[:] = (im * (1 - cv2.GaussianBlur(m, (0, 0), 7)[..., None] * k)).astype(np.uint8)


def draw(im, fn):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, im.shape[1], im.shape[0]); fn(cairo.Context(s)); a = np.ndarray((im.shape[0], im.shape[1], 4), np.uint8, s.get_data()).astype(np.float32); im[:] = (im * (1 - a[..., 3:] / 255) + a[..., :3]).clip(0, 255).astype(np.uint8); return im


INK = (.10, .05, .05)


def finger():
    sys.path.insert(0, CAN + "/src"); import ruby_vale as r
    f = r.frame("d8")[756:1696, 92:621]; return cv2.bilateralFilter(cv2.resize(f, (W, H), interpolation=cv2.INTER_CUBIC), 7, 18, 5)


def halo(q):
    """the sprites' light rim becomes ink"""
    a = (q[..., 3] > 120).astype(np.uint8); rim = (a > 0) & (cv2.erode(a, np.ones((5, 5), np.uint8)) == 0); q = q.copy(); q[rim, :3] = np.minimum(q[rim, :3], (28, 20, 26)); return q


def plug(c, x, y, k):
    """the TV's plug standing in her fingers, the cable runs down"""
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for w, col in ((15, INK), (9, (.20, .20, .24))): c.set_line_width(w * k); c.set_source_rgb(*col); c.move_to(x, y); c.curve_to(x - 6 * k, y + 130 * k, x - 95 * k, y + 180 * k, x - 70 * k, y + 420 * k); c.stroke()


def plug_head(c, x, y, k):
    for dx in (-13, 13): c.rectangle(x + (dx - 4) * k, y - 112 * k, 8 * k, 40 * k); c.set_source_rgb(.80, .82, .86); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4 * k); c.stroke()
    c.move_to(x - 32 * k, y - 74 * k); c.line_to(x + 32 * k, y - 74 * k); c.line_to(x + 28 * k, y - 22 * k); c.line_to(x + 10 * k, y + 8 * k); c.line_to(x - 10 * k, y + 8 * k); c.line_to(x - 28 * k, y - 22 * k); c.close_path(); c.set_source_rgb(.20, .20, .24); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5 * k); c.stroke()


def vale_hand():
    """his left hand on the table, sleeve and hand alone (drawing b1), x4"""
    sys.path.insert(0, CAN + "/src"); import ruby_vale as r
    f = r.frame("b1")[1420:1590, 195:615]; k = 4; b = cv2.resize(f, None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC); b = cv2.bilateralFilter(b, 9, 22, 7); a = b.astype(int)
    skin = (a[..., 2] > 180) & (a[..., 0] > 135) & (a[..., 2] - a[..., 0] < 75); cloth = (a.max(2) < 75) & (np.abs(a[..., 2] - a[..., 0]) < 40); P = np.array([(5, 142), (55, 65), (105, 42), (185, 50), (195, 42), (345, 5), (400, 5), (402, 75), (385, 95), (225, 124), (208, 114), (150, 127), (85, 152), (20, 148)]) * k
    m = np.zeros(b.shape[:2], np.uint8); cv2.fillPoly(m, [P], 1); g = np.where(m > 0, cv2.GC_PR_FGD, cv2.GC_BGD).astype(np.uint8); g[(m > 0) & (skin | cloth)] = cv2.GC_FGD; cv2.grabCut(b, g, None, np.zeros((1, 65)), np.zeros((1, 65)), 3, cv2.GC_INIT_WITH_MASK); o = ((g == 1) | (g == 3)).astype(np.uint8); o = cv2.morphologyEx(cv2.morphologyEx(o, cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8)), cv2.MORPH_OPEN, np.ones((9, 9), np.uint8))
    n, l, s, _ = cv2.connectedComponentsWithStats(o); o = (l == 1 + np.argmax(s[1:, 4])).astype(np.uint8); return crop(np.dstack([b, cv2.GaussianBlur(o * 255, (0, 0), 1.6)]))


def order():
    """the work frame for the one Gemini order: 16:9, four cells on green, his hand in each, his other hand over it in the lower two"""
    im = np.zeros((1080, 1920, 3), np.uint8); im[:] = (0, 255, 0); q = size(vale_hand(), 285); o = cv2.flip(q, 1)
    for i in range(4):
        x, y = 960 * (i % 2), 540 * (i // 2); t = im[y:y + 540, x:x + 960]; put(t, q, 230, 210)
        if i > 1: put(t, o, -330, 90)
    im[:, 957:963] = 255; im[537:543] = 255; return im


def office():
    argv = sys.argv; sys.argv = ["x", S2 + "/runway/p5_key_gemini_v1.png", "/tmp"]; sys.path[:0] = [S2 + "/split", S2 + "/characters", S2 + "/../src"]
    import split_s2_v1 as SP, gemini_arms_s2 as GA, sofia_s2 as SO, bp_set as bs, pt_room as R; sys.argv = argv
    dark = np.full((608, 1080, 3), (30, 24, 20), np.uint8); SP.ruby_16x9 = lambda: dark
    L = SP.LAYOUTS["D"]; cx, cy, z = L["cam"]; X = lambda u: 540 + (u - cx) * z * 2; Y = lambda v: 960 + (v - cy) * z * 2
    im = SP.render(L["cam"], L["tv"], [lambda k: GA.armless_only(k, "pam", 254, 478, .74)])
    lx, ly = int(X(L["tv"][0] + L["tv"][2] - 10)), int(Y(L["tv"][1] + L["tv"][2] * 9 / 16 + 3)); im[ly - 16:ly + 9, lx - 14:lx + 15] = im[ly - 16:ly + 9, lx - 60:lx - 31]      # unplugged: no power light
    cell = cv2.imread(CAN + "/the-blueprint/rough_work/pic_hands/pam_gemini/library_v1/pam_library_F_hobbies.png"); n = cell.shape[0] / 4; cell = cell[int(3 * n) + 3:int(4 * n) - 3, 3:int(n) - 3]; px, pf, ps, cc = GA.fit("pam", cell)      # her painted arms and ukulele on her own rig
    up = 4; q = flood(cv2.resize(cell, None, fx=up, fy=up, interpolation=cv2.INTER_CUBIC), 26); h, w = q.shape[:2]; bx = np.s_[int(.645 * h):int(.815 * h), int(.575 * w):int(.662 * w)]; t = q[bx][..., :3].astype(int); bad = (t.max(2) > 100) & ~((t[..., 0] > t[..., 1] + 40) & (t[..., 2] > t[..., 1] + 10)); bad = cv2.dilate(bad.astype(np.uint8), np.ones((15, 15), np.uint8)) > 0; t[bad & ~((t[..., 2] > 200) & (t[..., 0] > 120) & (t[..., 1] > 180) & (t[..., 0] < 190))] = np.median(q[..., :3][(q[..., 3] > 200) & (q[..., 0] > q[..., 1] + 60) & (q[..., 2] > q[..., 1] + 20) & (q[..., 0] > 120)], 0); q[bx][..., :3] = t; q[:int(.40 * h), :, 3] = 0; q[int(.875 * h):, :, 3] = 0
    r = .74 * z * 2 / (ps * up); q = size(q, h * r); put(im, q, X(254) - px * up * r, Y(478) - pf * up * r); print("pam fit", round(cc, 3), "x", round(r * up, 2))
    m = size(crop(flood(cv2.imread(CAN + "/the-blueprint/rough_work/pic_hands/mom_gemini/library_v1/mom_library_D6_clap.jpg")[20:2280, 20:1700], 9)), 800); shade(im, X(172), Y(478), 150); put(im, m, X(172) - m.shape[1] / 2, Y(478) - 800)
    sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(sf); c.save(); c.scale(2, 2); R.view(c, cx, cy, z); k = SP.Ctx(c, 0); s, sx, sf_ = .74, 84, 510; hx, hy = sx + (248.6 - 540) / 4 * s, sf_ + (1182.7 - 2050) / 4 * s
    SO.sofia(k, sx, sf_, s, None, "sideeye", (.8, -.2), (0, 0), 7, False, painted="W3_spoon"); c.restore(); a = np.ndarray((H, W, 4), np.uint8, sf.get_data()).copy(); print("wrist", X(hx), Y(hy))
    shade(im, X(sx), Y(sf_), 110); f = a.astype(np.float32); im[:] = (im * (1 - f[..., 3:] / 255) + f[..., :3]).clip(0, 255).astype(np.uint8)
    draw(im, lambda c: (plug(c, 80, 1312, 1.2), plug_head(c, 56, 1196, 1.6)))
    return im


def cain():
    im = cv2.resize(cv2.imread(S2 + "/episodes/inserts/follow-the-money/work/02_plate.png"), (W, H), interpolation=cv2.INTER_CUBIC); feet = 1500
    P = lambda who, n: halo(crop(cv2.imread(S2 + "/characters/npc_walkers/crowd/%s/walk_R_%02d.png" % (who, n), -1)))
    def person(who, n, x, f, h): q = size(P(who, n), h); shade(im, x + q.shape[1] / 2, f, q.shape[1] * .4); put(im, q, x, f - h)
    person("gym_guy", 3, 830, feet - 60, 860); person("hipster", 1, 330, feet - 150, 760)
    g = cv2.imread(S2 + "/ruby-tv/02-suzan/film/gemini/45e_empty_hands.jpg")[960:2500, 280:1220]; c = size(crop(flood(g, 26)), 1060); x = 440; shade(im, x + 250, feet, 210); put(im, c, x, feet - 1060)
    person("blonde_trench", 1, 140, feet + 40, 900)
    return im


def ruby_cut(r):
    """a library pose out of the studio: what the sides reach without crossing the ink goes, then the largest piece stays"""
    b = r.astype(int); ink = cv2.morphologyEx((b.max(2) < 96).astype(np.uint8), cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8)); ink = cv2.morphologyEx(ink, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)); h, w = ink.shape
    n, l, s, _ = cv2.connectedComponentsWithStats(1 - ink, connectivity=4); out = set(l[:, 1]) | set(l[:, w - 2]) | set(l[1]); out.discard(0); f = (~np.isin(l, list(out))).astype(np.uint8)
    n, l, s, _ = cv2.connectedComponentsWithStats(f); a = (l == 1 + np.argmax(s[1:, 4])).astype(np.uint8); a = cv2.morphologyEx(a, cv2.MORPH_OPEN, np.ones((9, 9), np.uint8)); a[980:][(b[980:, :, 2] > 150) & (b[980:, :, 1] < 60) & (b[980:, :, 0] < 75) & (np.arange(w) < 420)] = 0; n, l, s, _ = cv2.connectedComponentsWithStats(a); a = ((l == 1 + np.argmax(s[1:, 4])) * 255).astype(np.uint8); return crop(np.dstack([r, cv2.GaussianBlur(a, (0, 0), .8)]))


def car():
    bg = cv2.imread(S2 + "/location-pack/art/06_Cafe_base.png"); k = 1.42; y0, x0 = 150, 130; w, h = int(W / k), int(H / k); bg = cv2.resize(bg[y0:y0 + h, x0:x0 + w], (W, H), interpolation=cv2.INTER_CUBIC); im = bg.copy()
    b = bg.astype(int); blue = ((b[..., 0] > b[..., 2] + 12) & (b[..., 0] > b[..., 1] + 4)).astype(np.uint8); m = cv2.morphologyEx(blue, cv2.MORPH_CLOSE, np.ones((25, 25), np.uint8)); m[290:1040] = 1
    sys.path.insert(0, CAN + "/src"); import rap
    q = size(crop(rap.car(0)), 640); lay = im.copy(); put(lay, q, -10, 1030 - 640); a = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 1)[..., None]; im = (im * (1 - a) + lay * a).astype(np.uint8)
    def tag(c):                                                                      # the sticker on the door
        c.save(); c.translate(395, 880); c.rotate(-.06); c.rectangle(-112, -36, 224, 72); c.set_source_rgb(1, .86, .16); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke(); c.select_font_face("Lilita One"); c.set_font_size(56); e = c.text_extents("RENTED"); c.move_to(-e.width / 2 - e.x_bearing, 20); c.show_text("RENTED"); c.restore()
    draw(im, tag)
    sys.path.insert(0, S2 + "/../src"); import bb_smoke4 as SM
    draw(im, lambda c: (c.translate(150, 0), c.scale(-1, 1), SM.draw(c, 6, SM.puffs(0, 800, 6, sc=.95), INK, 4)))
    q = size(ruby_cut(cv2.imread(S2 + "/characters/ruby_library/ruby_R14.png")), 1330); put(im, q, 1080 - q.shape[1] - 40, 975)
    return im


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for n in WANT: cv2.imwrite("%s/%s.png" % (OUT, n), globals()[n]()); print(n, flush=True)
