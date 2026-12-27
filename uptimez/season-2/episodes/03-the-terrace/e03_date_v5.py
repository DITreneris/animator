"""E03 v5, the date Sofia breaks up (concept D20 again): stills from Tomas's own paintings, all registered on T.png.  python3 e03_date_v5.py <dir>"""
import sys
import e03_film_v4 as V4
from e03_film_v4 import *
GP = G
def pic(p): return cv2.resize(cv2.imread(GP + p), (W, H), interpolation=cv2.INTER_AREA)
T_ = once(lambda: rd0(T3).copy())
P2 = lambda *p: tuple(p)
def D(x, y, col=0, row=0): return ((x - col * 778) / .72, (y - row * 576) / .72 + 330)          # sheet reading -> picture
def pol(pts, col=0, row=0, soft=2): return poly(tuple(D(x, y, col, row) for x, y in pts), soft)
@once
def empty_left():
    """the terrace with nobody on the left: sofia_leaves_clean without her, her chair pushed in"""
    a = pic("4_fight/sofia_leaves_clean.jpg"); b = a.copy(); col = np.median(a[:, 2:10].astype(np.float32), 1); yy = np.arange(H); good = ~((yy > 505) & (yy < 660)); col = np.stack([np.interp(yy, yy[good], col[good, k]) for k in range(3)], 1); fill = np.repeat(col[:, None].round().astype(np.uint8), W, 1)
    m = poly(((0, 300), (292, 300), (292, 742), (292, 905), (0, 905)), 1); keep = poly(((138, 880), (134, 775), (143, 748), (162, 738), (262, 733), (284, 744), (291, 775), (302, 880)), 1.5); b = mix(b, fill, np.clip(m - keep, 0, 1))
    def f(c):
        for x, y in ((60, 560), (60, 690), (190, 640)): c.rectangle(x, y, 42, 34); c.set_source_rgb(.95, .78, .45); c.fill()
        c.move_to(0, 578); c.curve_to(110, 566, 200, 556, 300, 566); c.set_source_rgb(.35, .27, .2); c.set_line_width(3); c.stroke()
        for x, y in ((40, 577), (125, 568), (215, 564)): c.arc(x, y, 7.5, 0, 7); c.set_source_rgb(1, .93, .62); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(3); c.stroke()
    q = draw(b, f); return mix(b, q, poly(((0, 520), (293, 520), (293, 735), (0, 735)), 1) * (1 - keep))
SOF = ((0, 430), (352, 430), (356, 640), (345, 700), (352, 905), (470, 905), (545, 960), (545, 1035), (430, 1035), (300, 1010), (300, 905), (0, 905))      # Sofia seated, arm on the table
GL = ((96, 838), (186, 838), (196, 1020), (86, 1020))
def table_clean(im, *boxes):
    """things lifted off the table: the cloth's own colours from the clear rows beside them"""
    for x0, y0, x1, y1 in boxes: m = np.zeros((H, W), np.uint8); m[y0:y1, x0:x1] = 255; im = cv2.inpaint(im, m, 9, cv2.INPAINT_TELEA)
    return im
def plate(c, x, y, s=1.):
    c.save(); c.translate(x, y); c.scale(s, s)
    def e(cx, cy, rx, ry, col, lw=4.5): c.save(); c.translate(cx, cy); c.scale(rx, ry); c.arc(0, 0, 1, 0, 7); c.restore(); c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(lw); c.stroke()
    e(0, 5, 88, 31, (.74, .74, .8)); e(0, 0, 88, 30, (.98, .97, .95)); e(0, -1, 62, 19, (.93, .92, .9), 2.5); c.move_to(-40, -6); c.curve_to(-42, -26, 0, -34, 26, -24); c.curve_to(50, -16, 46, 4, 18, 6); c.curve_to(-6, 10, -38, 10, -40, -6); c.close_path(); c.set_source_rgb(.55, .27, .16); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4.5); c.stroke()
    for k in (-16, 2, 20): c.move_to(k - 8, -20); c.line_to(k + 4, -4); c.set_source_rgb(.33, .14, .08); c.set_line_width(4.5); c.stroke()
    e(-50, 2, 9, 7, (.42, .65, .3), 3); e(-38, 11, 9, 7, (.42, .65, .3), 3); c.restore()
def candle(c, x, y):
    c.rectangle(x - 11, y - 62, 22, 62); c.set_source_rgb(.97, .95, .88); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4.5); c.stroke(); c.save(); c.translate(x, y + 2); c.scale(30, 10); c.arc(0, 0, 1, 0, 7); c.restore(); c.set_source_rgb(.93, .73, .25); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4.5); c.stroke()
    c.move_to(x, y - 104); c.curve_to(x + 17, y - 82, x + 12, y - 66, x, y - 66); c.curve_to(x - 12, y - 66, x - 17, y - 82, x, y - 104); c.close_path(); c.set_source_rgb(1, .78, .25); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
def flame(im, x, y): g = np.zeros((H, W, 3), np.uint8); cv2.circle(g, (int(x), int(y - 85)), 60, (70, 150, 230), -1); return cv2.addWeighted(im, 1, cv2.resize(cv2.GaussianBlur(cv2.resize(g, (270, 480)), (0, 0), 14), (W, H)), .45, 0)
from cairo import FONT_SLANT_NORMAL, FONT_WEIGHT_BOLD
@once
def folder_art():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1200, 760); c = cairo.Context(s)
    c.move_to(20, 90); c.line_to(20, 740); c.line_to(1180, 740); c.line_to(1180, 90); c.line_to(560, 90); c.line_to(500, 20); c.line_to(60, 20); c.close_path(); c.set_source_rgb(.80, .55, .24); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(18); c.stroke()
    c.rectangle(80, 140, 1040, 550); c.set_source_rgb(.99, .97, .9); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(12); c.stroke(); c.select_font_face("Lilita One", FONT_SLANT_NORMAL, FONT_WEIGHT_BOLD)
    for t, y, z, col in (("CEO:", 330, 210, INK), ("SIGN HERE", 520, 190, (.80, .10, .12))): c.set_font_size(z); w = c.text_extents(t); c.move_to(600 - w.width / 2 - w.x_bearing, y); c.set_source_rgb(*col); c.show_text(t)
    c.move_to(170, 630); c.line_to(1030, 630); c.set_source_rgb(*INK); c.set_line_width(12); c.stroke(); return np.ndarray((760, 1200, 4), np.uint8, s.get_data()).copy()
N2 = once(lambda: rd0(P + "n2b.png").copy())
EDGE = [(20, 968), (30, 940), (55, 915), (100, 893), (170, 873), (260, 858), (350, 848), (420, 844)]                             # the table's far rim on the left
def cloth(im, *pts, inner=True):
    """a polygon of bare cloth in the painting's own two blues"""
    t = N2(); return mix(im, np.full_like(im, np.median(t[900:915, 480:500].reshape(-1, 3), 0) if 0 else TWO()[0 if inner else 1]), poly(pts, 2))
@once
def TWO(): a = pic("4_fight/sofia_leaves_clean.jpg"); return np.uint8(np.median(a[940:960, 420:470].reshape(-1, 3), 0)), np.uint8(np.median(a[1030:1045, 520:600].reshape(-1, 3), 0))
def two_tone(im, m):
    z = im[880:1060, 200:860].reshape(-1, 3).astype(int); c = [np.uint8(np.median(z[np.abs(z - q.astype(int)).max(1) < 13], 0)) for q in TWO()]; o = np.zeros_like(im); o[:] = c[1]; o = mix(o, np.full_like(im, c[0]), ell(508, 935, 405, 74, 3)); return mix(im, o, m)
def bare(im):
    """no contract, no third glass"""
    im = no_contract(im); below = poly(tuple(EDGE[2:]) + ((420, 1100), (55, 1100)), 1); im = two_tone(im, poly(((104, 870), (186, 860), (190, 1022), (100, 1022)), 1) * below)
    def f(c): c.move_to(*EDGE[2]); [c.line_to(*v) for v in EDGE[3:6]]; c.set_source_rgb(*INK); c.set_line_width(6.5); c.stroke()
    return mix(im, draw(im, f), poly(((92, 840), (200, 840), (200, 915), (92, 915)), 1))
def no_contract(im): t = N2(); m = poly(((236, 994), (446, 994), (470, 1012), (470, 1085), (236, 1085)), 2); return two_tone(mix(im, t, m * (YY > 1040)), m * (YY <= 1040) * (XX < 470))
LEFT = ((0, 300), (338, 300), (352, 560), (352, 640), (330, 700), (345, 800), (332, 853), (260, 858), (170, 873), (100, 893), (55, 915), (30, 940), (20, 968), (0, 968))
def set_table(im, r=1, c_=1, cand=(455, 940)):
    im = draw(im, lambda c: [plate(c, 400, 1000) if r else 0, plate(c, 690, 1010) if c_ else 0, candle(c, *cand) if cand else 0]); return flame(im, *cand) if cand else im
def live(im, top=1125, z=1.): g = cv2.warpAffine(V4.lampglow(), np.float32([[1, 0, 418 - 420], [0, 1, top + 50 - 1342]]), (W, H)); im = cv2.addWeighted(im, 1, g, .35, 0); l, a = opcam(im, z, top, 418); return mix(im, l, a)
def f_date():
    a = pic("4_fight/flirt_sofia_boils.jpg"); im = mix(a, empty_left(), poly(LEFT, 1.5)); im = cloth(im, (672, 872), (806, 880), (800, 966), (668, 958)); im = bare(im); return im
FACE = (232, 640)
def f_enter():
    im = f_date(); s = pic("4_fight/cry_hug.jpg"); T = np.float32([[1, 0, -42], [0, 1, 0]]); s = cv2.warpAffine(s, T, (W, H), borderMode=cv2.BORDER_REPLICATE); k = .84; bl_ = pic("5_spoon/sofia_blush_client_cross.jpg"); A = np.float32([[k, 0, 167 - k * 232], [0, k, 511 - k * 641]]); w = cv2.warpAffine(bl_, A, (W, H), flags=cv2.INTER_AREA); s = mix(s, w, ell(167, 511, 76, 46, 10))
    im = mix(im, s, poly(((0, 300), (330, 300), (338, 560), (343, 640), (330, 700), (338, 800), (332, 853), (260, 858), (170, 873), (100, 893), (55, 915), (30, 940), (20, 968), (0, 968)), 1.5)); T3_ = cv2.getRotationMatrix2D((600, 380), 4, .178); T3_[:, 2] += (222 - 600, 902 - 380); fa = folder_art(); hand = im.copy(); im = mix(im, cv2.warpAffine(fa[..., :3], T3_, (W, H), flags=cv2.INTER_AREA), cv2.warpAffine(fa[..., 3], T3_, (W, H), flags=cv2.INTER_AREA) / 255.); hp_ = tuple((x / .72 - 42, y / .72 + 330) for x, y in ((250, 326), (281, 326), (281, 345), (277, 358), (277, 381), (258, 381), (247, 372), (246, 345))); return mix(im, s, poly(hp_, 1.2))
def folder(im, x, y, w, rot=0): return K.paper(im, folder_art(), x, y, w, rot, 8)
def f_sit():
    im = N2(); b = pic("5_spoon/sofia_blush_client_cross.jpg"); im = mix(im, b, ell(232, 640, 92, 60, 9)); im = mix(im, pic("3_card/card_brow.jpg"), poly(((512, 948), (800, 948), (800, 1056), (512, 1056)), 3) * (XX < 800)); im = mix(im, N2(), poly(((236, 992), (470, 992), (470, 1085), (236, 1085)), 3)); im = set_table(im, 1, 1, None); return folder(im, 655, 985, 300, -4)
def f_flirt():
    a = pic("3_card/card_forced_smile.jpg"); n = N2(); im = mix(a, n, poly(((655, 300), (1080, 300), (1080, 1100), (640, 1100), (628, 905), (662, 850), (650, 700)), 2)); im = no_contract(im) if 1 else im
    im = mix(im, a, poly(((512, 948), (800, 948), (800, 1056), (512, 1056)), 3)); im = set_table(im, 0, 1, None); return folder(im, 655, 985, 300, -4)
def f_leave():
    a = pic("4_fight/sofia_leaves_clean.jpg"); n = N2(); im = mix(a, n, ell(860, 612, 92, 88, 9)); im = no_contract(im); t = rd0(G + "6_napkin_back/napkin_picked.png"); h = cv2.cvtColor(t, cv2.COLOR_BGR2HSV).astype(int); m = (((h[..., 0] > 160) | (h[..., 0] < 3)) & (h[..., 1] > 120) & (h[..., 2] < 160)).astype(np.uint8); z = np.zeros_like(m); z[690:830, 480:610] = m[690:830, 480:610]; z = cv2.morphologyEx(z, cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8)); S = np.float32([[1, 0, -26], [0, 1, -8]]); q = cv2.cvtColor(im, cv2.COLOR_BGR2HSV).astype(int); dr = ((q[..., 0] >= 19) & (q[..., 0] <= 30) & (q[..., 1] > 50) & (q[..., 2] > 170)).astype(np.uint8); dr[:, :410] = 0; dr = cv2.morphologyEx(dr, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)); z = cv2.warpAffine(z, S, (W, H)) & dr; z = cv2.morphologyEx(z, cv2.MORPH_OPEN, np.ones((7, 7), np.uint8)); _, L_, S_, _ = cv2.connectedComponentsWithStats(z); z = (L_ == 1 + S_[1:, 4].argmax()).astype(np.uint8); t = cv2.warpAffine(t, S, (W, H)); S = np.float32([[1, 0, 0], [0, 1, 0]]); im = mix(im, cv2.warpAffine(t, S, (W, H)), cv2.GaussianBlur(cv2.warpAffine(z * 255, S, (W, H)), (0, 0), 1) / 255.); return im
def f_card():
    im = K.paper(K.table(), folder_art(), 330, 1105, 860, 8); im = K.paper(im, K.card_art(), 850, 1040, 520, -9); return im
def shot(im, w=900, cx=520, cy=960): return cam(im, w, cx, cy)
def frames():
    o = M.d1(0); o = draw(o, lambda c: [plate(c, 455, 1010, .92), candle(c, 455, 938)]); o = flame(o, 455, 938)
    return [("1", "0:00 pasimatymas, LIVE", o), ("2", "Ruby ir Klientas dviese", live(shot(set_table(f_date()), 900, 520, 1000))), ("3", "ateina Sofia su aplanku", live(shot(set_table(f_enter()), 900, 500, 1000))), ("4", "prisėda, aplankas ant lėkštės", shot(f_sit(), 860, 510, 930)), ("5", "meilinasi, Klientas žiūri į Ruby", shot(f_flirt(), 860, 510, 930)), ("6", "Ruby kortelė nustumia aplanką", f_card()), ("8", "Sofia išeina, vėl dviese", shot(f_leave(), 900, 520, 960))]
def lift(im, box, src=None):
    """a patch of bare cloth laid over a thing on the table (the cloth is flat: two blues and the light oval)"""
    x0, y0, x1, y1 = box; return table_clean(im, box)
OUT = sys.argv[1] if len(sys.argv) > 1 else "/tmp/e5"
if __name__ == "__main__":
    import os; os.makedirs(OUT, exist_ok=True); [cv2.imwrite(OUT + "/%s.png" % k, v) for k, _, v in frames()]
