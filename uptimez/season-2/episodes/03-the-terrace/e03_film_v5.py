"""E03 v5, 30 s, 450 drawings: a date on air for two; Sofia comes with work, flirts, loses to Ruby's card, spills, is stained, gets the signature and goes.  python3 e03_film_v5.py <dir> [shots] | list"""
from e03_dolls_v5 import *
import e03_heart_v4 as HV
CU = [("1", 9), ("2", 14), ("lens", 18), ("dive", 9), ("date", 15), ("enter", 20), ("sit", 14), ("flirt", 18), ("4", 24), ("ins", 14), ("5", 10), ("6", 24), ("8", 11), ("8b", 13), ("drop", 6), ("9", 8), ("10", 27), ("off", 45), ("12", 21), ("13", 25), ("14", 9), ("trio", 30), ("sign", 20), ("leave", 20), ("16", 26)]
a_ = 0; C_ = []
for n_, k_ in CU: C_.append((n_, a_, k_)); a_ += k_
assert a_ == 450, a_
M.CUTS[:] = C_
ID = np.float32([[1, 0, 0], [0, 1, 0]]); RAW = np.float32([[1.42105, 0, 540 - 400 * 1.42105], [0, 1.42105, 960 - 850 * 1.42105]])                                      # T space -> a take's space
def C2(w, cx, cy): z = W / w; return np.float32([[z, 0, 540 - cx * z], [0, z, 960 - cy * z]])
def mul(a, b): A3 = lambda m: np.vstack([m, [0, 0, 1]]); return np.float32((A3(a) @ A3(b))[:2])
@once
def sprite(kind, x, y, w, rot):
    """a flat thing on the cloth, drawn once in T space at 2x: (picture, alpha)"""
    k = 2; s = np.zeros((H, W, 3), np.uint8); art = folder_signed() if kind == "signed" else folder_art(); h_, v_ = art.shape[:2]; q = w * k / v_; T = cv2.getRotationMatrix2D((v_ / 2, h_ / 2), rot, q); T[:, 2] += (W / 2 - v_ / 2, -h_ / 2); T[1] *= .70; T[1, 2] += H / 2; return cv2.warpAffine(art[..., :3], T, (W, H), flags=cv2.INTER_AREA), cv2.warpAffine(art[..., 3], T, (W, H), flags=cv2.INTER_AREA), np.float32([[1. / k, 0, x - W / 2 / k], [0, 1. / k, y - H / 2 / k]])
Q_S = 310 / 1200.; TIP = (828., 972.); SY = 936
def TF(x, y=SY, rot=-2): T = cv2.getRotationMatrix2D((600, 380), rot, Q_S); T[:, 2] += (x - 600, -380); T[1] *= .70; T[1, 2] += y; return T
def FX(t): return keys(t, (0, 470), (2, 700), (4, 930), (6, 930), (13, 716), (15, 540), (17, 340), (19, 240))
def path_(t1):
    """what the still pen leaves on a folder that is being pulled away"""
    P_ = []
    for t in np.arange(6, min(t1, 13) + .01, .1): I_ = cv2.invertAffineTransform(TF(FX(t))); w = 7 * math.sin(t * 6.4) + 3 * math.sin(t * 13) - 4; P_.append(tuple(I_ @ np.array([TIP[0] + 1.5 * math.sin(t * 9), TIP[1] + w * .8, 1.])))
    return P_
def scrawl(c, P_):
    if len(P_) < 2: return
    c.new_path(); c.move_to(*P_[0]); [c.line_to(*p) for p in P_[1:]]; c.set_source_rgb(.10, .14, .55); c.set_line_width(19); c.set_line_cap(1); c.set_line_join(1); c.stroke()
def folder_upto(t): a = folder_art().copy(); s = cairo.ImageSurface.create_for_data(a, cairo.FORMAT_ARGB32, 1200, 760); scrawl(cairo.Context(s), path_(t)); s.flush(); return a
@once
def folder_signed(): return folder_upto(13)
def lay(im, A, x, y, w, rot, kind="plain", keep=None):
    p, a, B = sprite(kind, x, y, w, rot); T = mul(A, B); q = cv2.warpAffine(p, T, (W, H), flags=cv2.INTER_AREA); m = cv2.warpAffine(a, T, (W, H), flags=cv2.INTER_AREA) / 255.; m = m * (1 - keep) if keep is not None else m; sh = np.roll(m, 6, 0) * .28; return mix((im * (1 - sh[..., None])).astype(np.uint8), q, m)
def cand(im, A, x, y, d=0, s=1.):
    X, Y = A @ np.float32([x, y, 1]); z = A[0, 0] * s; f = 1 + .10 * (1, -.6, .3, -1, .7)[d // 2 % 5]
    def g(c): c.save(); c.translate(X, Y); c.scale(z, z); candle(c, 0, 0); c.restore()
    im = draw(im, g); o = np.zeros((H, W, 3), np.uint8); cv2.circle(o, (int(X), int(Y - 85 * z)), int(55 * z * f), (70, 150, 230), -1); return cv2.addWeighted(im, 1, cv2.resize(cv2.GaussianBlur(cv2.resize(o, (270, 480)), (0, 0), 14), (W, H)), .40 * f, 0)
def dish(im, A, x, y, s=.85):
    X, Y = A @ np.float32([x, y, 1]); return draw(im, lambda c: plate(c, X, Y, s * A[0, 0]))
ASIDE = (346, 1037, 218, -3)                                                                          # where the folder lies once Ruby's card has beaten it
def armkeep(A):                                                                                       # Sofia's cuff and hand lie over the folder's far corner
    q = np.float32([[418, 960], [540, 960], [560, 1050], [455, 1022], [428, 1002]]) @ A[:, :2].T + A[:, 2]; return np.clip(poly(tuple(map(tuple, q)), 2), 0, 1)
def tabled(im, A, d, arm=True): im = lay(im, A, *ASIDE, keep=armkeep(A) if arm else None); return cand(im, A, 216, 985, d, .85)
# ---- the date, before anyone: plates and a candle in the opening, too, and so in the loop
wide_old = M.wide
def dressA(im, d): im = draw(im, lambda c: plate(c, 455, 1010, .92)); return cand(im, ID, 455, 938, d)
def d1(d): return cam(dressA(wide_old(rd0(G + "1_pour/A.png"), d), d), W, 540, 960)
M.d1 = d1; M.wide = lambda im, d: dressA(wide_old(im, d), d)
def d16(d): return M.d16(d)
def d2(d): return V4.lamp_up(cand(cam(F.big(F.L2[d]), 1050, 555, 940), ID, 384, 1196, d, 1.0))
lens_ = V4.d_lens; up_ = V4.lamp_up
def d_lens(d): V4.lamp_up = lambda im, p=0: up_(cand(im, ID, 384, 1196, d, 1.0), p); r = lens_(d); V4.lamp_up = up_; return r
sky_ = M.sky
@once
def roofs():
    """the roof twice: the date (two at the table, her chair empty), and the later table with her folder on it"""
    c1, c2, a = sky_(); K4 = 4; x0, y0 = 500, 700; big = cv2.resize(a[y0:y0 + 300, x0:x0 + 460], None, fx=K4, fy=K4, interpolation=cv2.INTER_CUBIC); md = lambda x, y, r=3: tuple(np.median(a[y - r:y + r, x - r:x + r].reshape(-1, 3), 0)[::-1] / 255.)
    def go(f): b = big.copy(); s = np.dstack([b, np.full(b.shape[:2], 255, np.uint8)]).copy(); u = cairo.ImageSurface.create_for_data(s, cairo.FORMAT_ARGB32, b.shape[1], b.shape[0]); c = cairo.Context(u); c.scale(K4, K4); c.translate(-x0, -y0); f(c); u.flush(); o = a.copy(); o[y0:y0 + 300, x0:x0 + 460] = cv2.resize(s[..., :3], (460, 300), interpolation=cv2.INTER_AREA); return o
    deck, wall, blue, sk = md(500, 910), md(640, 690), md(612, 945), md(700, 1000)
    def path(c, P_): c.move_to(*P_[0]); [c.line_to(*p) for p in P_[1:]]
    def paper_(c, x, y, w): c.save(); c.translate(x, y); c.scale(w / 1200., w / 1200. * .72); c.translate(-600, -380); f = folder_art().copy(); c.set_source_surface(cairo.ImageSurface.create_for_data(f, cairo.FORMAT_ARGB32, 1200, 760)); c.paint(); c.restore()
    def table(c): path(c, [(728, 940), (838, 940), (838, 974), (728, 974)]); c.close_path(); c.set_source_rgb(*blue); c.fill()
    def date(c):
        G_ = [(526, 760), (524, 738), (545, 724), (585, 726), (600, 742), (607, 742), (668, 742), (663, 762), (660, 800), (660, 840), (670, 876), (682, 879), (694, 896), (636, 902), (560, 918), (553, 921), (548, 890), (532, 884), (522, 800), (522, 740)]
        c.save(); path(c, G_); c.close_path(); c.clip(); g_ = cairo.LinearGradient(0, 790, 0, 905); g_.add_color_stop_rgb(0, *md(660, 846, 2)); g_.add_color_stop_rgb(1, *md(508, 900, 2)); c.set_source(g_); c.paint(); c.set_source_rgba(.45, .22, .12, .75); c.set_line_width(1.3)
        for k in range(-6, 16): c.move_to(500, 800 + 21 * k); c.rel_line_to(260, -125); c.stroke()
        path(c, [(597, 690), (740, 690), (740, 826), (597, 752)]); c.close_path(); c.set_source_rgb(*wall); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(2.2); c.stroke(); path(c, [(500, 782), (597, 727), (606, 728), (606, 744), (500, 800)]); c.close_path(); c.set_source_rgb(*md(520, 775, 1)); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(2); c.stroke()
        path(c, [(500, 690), (596, 690), (596, 731), (500, 780)]); c.close_path(); c.set_source_rgb(*md(470, 690, 2)); c.fill()
        for x in (529, 551, 573, 588): c.rectangle(x - 3, 690, 6, 44 + (596 - x) * .51); c.set_source_rgb(.33, .27, .30); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(1.6); c.stroke()
        c.move_to(576, 930); c.line_to(572, 872); c.curve_to(572, 860, 580, 856, 590, 855); c.line_to(626, 853); c.curve_to(638, 853, 642, 858, 643, 868); c.line_to(645, 920); c.close_path(); c.set_source_rgb(.47, .43, .62); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(2.6); c.stroke(); c.restore()
        path(c, [(556, 922), (600, 909), (640, 901), (690, 897), (706, 897), (716, 925), (744, 932), (738, 962), (690, 962), (640, 948), (588, 934), (586, 914)]); c.close_path(); c.set_source_rgb(*blue); c.fill(); c.move_to(552, 921); c.curve_to(590, 906, 640, 898, 692, 895); c.set_source_rgb(*INK); c.set_line_width(2.6); c.stroke(); table(c); plate(c, 668, 948, .30); plate(c, 790, 954, .30)
    def later(c): table(c); paper_(c, 660, 963, 92)
    return (c1, c2, go(date)), (c1, c2, go(later))
def dive5(d): M.sky = lambda: roofs()[0]; r = M.dive(d * 19 / 8.6); M.sky = sky_; return r
def drop5(d): M.sky = lambda: roofs()[1]; r = M.ddrop(d * 8 / 5.5); M.sky = sky_; return r
# ---- two shots, one camera: the date; Sofia comes
CAMD = (900, 512, 1003)
@once
def terrace():
    """the terrace with nobody in it, one clean picture: his painted sky, wall and rail as they run, his windows, his string of lights"""
    a = pic("4_fight/sofia_leaves_clean.jpg"); g = pic("4_fight/flirt_sofia_boils.jpg"); c1 = np.median(g[:, 1064:1070].astype(np.float32), 1); yy = np.arange(H); clean = ~((yy > 535) & (yy < 625)); c1 = np.stack([np.interp(yy, yy[clean], c1[clean, k]) for k in range(3)], 1); im = np.repeat(c1[:, None].round().astype(np.uint8), W, 1); im[960:] = a[960:]
    def f(c):
        for x, y in ((22, 560), (22, 692), (196, 560), (300, 640), (318, 560), (648, 560), (648, 692), (900, 640), (1010, 560), (1010, 692)): c.rectangle(x, y, 44, 35); c.set_source_rgb(.95, .78, .45); c.fill()
        for x0 in range(-90, 1080, 260): c.move_to(x0, 560); c.curve_to(x0 + 80, 582, x0 + 180, 582, x0 + 260, 560); c.set_source_rgb(.35, .27, .2); c.set_line_width(3); c.stroke()
        for x0 in range(-90, 1080, 260):
            for u in (.12, .5, .88): x, y = x0 + 260 * u, 560 + 66 * u * (1 - u) + 4; c.arc(x, y, 7.5, 0, 7); c.set_source_rgb(1, .93, .62); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(3); c.stroke()
    return draw(im, f)
def flat(im):
    """the cloth in its two blues and nothing else: every near-blue pixel of the top is one of the two"""
    t = two_tone(im, np.ones((H, W), np.float32)); z = im.astype(int); m = np.zeros((H, W), bool)
    for q in TWO(): m |= np.abs(z - q.astype(int)).max(2) < 17
    m &= (YY > 850) & (poly(tuple(EDGE) + ((1080, 850), (0, 850)), .5) > .5) if 0 else (YY > 852) & (YY < 1072); lim = t.astype(int); return mix(im, t, cv2.GaussianBlur(np.uint8(m & (skirt() < .5)) * 255, (0, 0), .7) / 255.)
@once
def skirt(): return np.float32(YY > 1082 - 235 * ((XX - 512) / 640.) ** 2 * 0 - 0) * 1.
@once
def dateset():
    """(his painting with a clean cloth, the terrace behind the couple)"""
    im = flat(f_date()); rim = ((55, 915), (100, 893), (170, 873), (260, 858), (306, 852)); im = mix(im, np.full_like(im, two_tone(im, np.ones((H, W), np.float32))[930, 300]), poly(rim + ((306, 890), (60, 935)), .8))
    def f(c): c.move_to(*rim[0]); [c.line_to(*v) for v in rim[1:]]; c.set_source_rgb(*INK); c.set_line_width(6.5); c.set_line_join(1); c.stroke()
    im = draw(im, f); im = mix(im, np.full_like(im, two_tone(im, np.ones((H, W), np.float32))[930, 300]), poly(((303, 857), (322, 855), (318, 884), (322, 896), (303, 896)), .6)); im = draw(im, lambda c: [c.move_to(240, 735.5), c.line_to(276, 736.5), c.set_source_rgb(*INK), c.set_line_width(7), c.stroke()]); bg = terrace(); ch = ((136, 885), (133, 775), (142, 747), (162, 737), (262, 732), (285, 743), (293, 775), (304, 885)); return im, mix(bg, im, poly(ch, 1.2))
@once
def chair():
    """her chair from the painting where she stands by it: (picture, alpha), its back whole where her hand lay"""
    a = pic("4_fight/cry_hug.jpg"); a = cv2.warpAffine(a, np.float32([[1, 0, -42], [0, 1, 0]]), (W, H), borderMode=cv2.BORDER_REPLICATE); t = lambda *p: tuple((x / .72 - 42, y / .72 + 330) for x, y in p); m = poly(t((13, 470), (13, 350), (19, 334), (34, 326), (100, 324), (118, 330), (127, 345), (129, 470)), 1); col = tuple(np.median(a[830:850, 60:90].reshape(-1, 3), 0)[::-1] / 255.)
    def f(c): c.move_to(*t((14, 380))[0]); c.line_to(*t((14, 350))[0]); c.curve_to(*t((16, 332))[0], *t((26, 328))[0], *t((40, 327))[0]); c.line_to(*t((98, 326))[0]); c.curve_to(*t((116, 328))[0], *t((123, 336))[0], *t((125, 352))[0]); c.line_to(*t((126, 380))[0]); c.line_to(*t((14, 380))[0]); c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(6.5); c.stroke(); c.rectangle(t((18, 370))[0][0], t((18, 370))[0][1], 142, 26); c.set_source_rgb(*col); c.fill()
    return draw(a, f), m
def room(im_couple, d, startle=0., who=None, plates=True, glass_dy=0., bg=None):
    full, back0 = dateset(); a, al = im_couple; w = np.float32(ss(np.clip((835 - YY) / 210, 0, 1)) if False else np.clip((835 - YY) / 210, 0, 1) ** 1.0); w = w * w * (3 - 2 * w)
    p, q = (bend(a, (w, 690, 850, startle, 0, 0)), bend(al, (w, 690, 850, startle, 0, 0)).clip(0, 1)) if abs(startle) > .02 else (a, al); return p, q
def table_front(im, full):
    """the table and what stands on it, in front of whoever stands behind it"""
    rim = ((0, 960), (20, 966), (30, 940), (55, 915), (100, 893), (170, 873), (260, 858), (350, 847), (420, 844), (560, 846)); return mix(im, full, poly(rim + ((560, 1920), (0, 1920)), 1.2))
def hands_front(im, full): return mix(im, full, poly(((430, 838), (668, 838), (668, 920), (430, 950)), 2) * 1.)
def datepic(d, lean, sof=None, jump=0., a=None):
    full, bg = dateset(); a, al = (couple()[0] if a is None else a), couple()[1]; p, q = room((a, al), d, lean); im = bg.copy(); im = mix(im, p, q)
    if sof is not None:
        sa, sl, dx, dy, rot, fold = sof; T = cv2.getRotationMatrix2D((160, 900), rot, 1); T[:, 2] += (dx, dy); im = mix(im, cv2.warpAffine(sa, T, (W, H), flags=cv2.INTER_CUBIC), cv2.warpAffine(sl, T, (W, H)).clip(0, 1))
    # she walks in front of her chair, all of her: nothing of her goes through it
    im = table_front(im, full); im = mix(im, full, poly(((455, 846), (560, 846), (700, 852), (860, 880), (985, 925), (1010, 985), (1010, 1100), (455, 1100)), 1.2) * (YY > 846)); im = hands_front(im, full)
    im = draw(im, lambda c: [plate(c, 400, 1000 - jump), plate(c, 690, 1010 - jump)]); im = cand(im, ID, 455, 940 - jump, d)
    if sof is not None and sof[5]: im = held_folder(im, sof)
    return im
def held_folder(im, sof):
    """under her fingers: the folder first, then her own hand over its edge"""
    sa, sl, dx, dy, rot, fold = sof; art = folder_signed() if fold == "signed" else folder_art(); T3_ = cv2.getRotationMatrix2D((600, 380), 4, .178); T3_[:, 2] += (222 - 600 + dx, 902 - 380 + dy); im = mix(im, cv2.warpAffine(art[..., :3], T3_, (W, H), flags=cv2.INTER_AREA), cv2.warpAffine(art[..., 3], T3_, (W, H), flags=cv2.INTER_AREA) / 255.)
    hp_ = tuple((x / .72 - 42 + dx, y / .72 + 330 + dy) for x, y in ((250, 326), (283, 326), (283, 345), (279, 358), (277, 383), (256, 383), (245, 372), (244, 345))); return mix(im, cv2.warpAffine(sa, np.float32([[1, 0, dx], [0, 1, dy]]), (W, H)), poly(hp_, 1.2) * cv2.warpAffine(sl, np.float32([[1, 0, dx], [0, 1, dy]]), (W, H)).clip(0, 1))
def lamp5(im): return live(im, 1112, 1.135)
def d_date(d): lean = keys(d, (0, -2.6), (3, 1.2), (5, .4), (9, .4), (11, -1.4), (13, -1.)); return lamp5(cam(lids(datepic(d, lean), d, lean, (7,)), *CAMD))
def lids(im, d, lean, at):
    """both of them blink"""
    k = bl(d, *at); a = couple()[0]
    if k <= 0: return im
    A = cv2.getRotationMatrix2D((690, 850), -lean, 1); pt = lambda x, y: tuple(A @ np.array([x, y, 1.])); im = lid(im, [(*pt(526, 542), 21, 15), (*pt(596, 545), 21, 15)], k, px(a, 560, 575)); return lid(im, [(*pt(690, 525), 21, 16), (*pt(755, 514), 21, 16)], k, px(a, 720, 560))
def d_enter(d):
    """in from the left in three steps; the folder lands; the table jumps, the two start apart; she smiles at him"""
    sa, sl = standing(); dx = keys(d, (0, -330), (2, -250), (4, -160), (6, -60), (7, 8), (9, 0)); dy = (0, -12, -2, -13, -2, -12, 6, 0)[min(d, 7)]; j = settle(d - 7, 11, 1.7, .5) if d >= 7 else 0; lean = -1. if d < 7 else 2.6 * (1 - math.exp(-.9 * (d - 6))) + settle(d - 7, 1.6, 1.5, .4); im = datepic(d, lean, (sa, sl, dx, dy, keys(d, (0, 4), (6, 3), (8, 0)), "plain"), max(0, j)); k = bl(d, 13)
    if k > 0: pass
    return lamp5(cam(im, *CAMD))
# ---- she sits; the folder goes onto his plate; she flirts
BL_ = once(lambda: pic("5_spoon/sofia_blush_client_cross.jpg"))
@once
def sitset(): im = N2(); im = mix(im, BL_(), ell(232, 640, 92, 60, 9)); im = mix(im, pic("3_card/card_brow.jpg"), poly(((512, 948), (800, 948), (800, 1056), (512, 1056)), 3)); return no_contract(im)
SIT = (860, 510, 930); EYB = [(202, 607, 26, 19), (268, 607, 26, 19)]; EYK = [(823, 607, 22, 17), (893, 607, 22, 17)]; EYU = [(481, 545, 27, 15), (559, 545, 27, 15)]
def d_sit(d):
    im = sitset(); im = dish(im, ID, 690, 1012 + (4 if d == 4 else 0), 1.); up = (150, 118, 70, 24)[d] if d < 4 else max(0, settle(d - 4, 14, 1.9, .55)); im = lay(im, ID, 688, 985 - up, 300, keys(d, (0, 13), (3, 4), (4, -6), (6, -4))); im = cand(im, ID, 216, 985, d, .85); im = lid(im, EYK, bl(d, 10), px(im, 858, 640)); return cam(im, *SIT)
@once
def flirtdoll():
    a = pic("3_card/card_forced_smile.jpg"); t = lambda *p: dd(p, 0, 1); P_ = t((8, 640), (232, 640), (256, 742), (252, 800), (238, 860), (242, 962), (300, 1015), (300, 1040), (225, 1000), (76, 985), (76, 850), (8, 930)); p, al = figure(a, [P_], [P_], r=13); f = f_flirt.__wrapped__() if hasattr(f_flirt, "__wrapped__") else None; n = N2(); im = mix(a, n, poly(((655, 300), (1080, 300), (1080, 1100), (640, 1100), (628, 905), (662, 850), (650, 700)), 2)); im = mix(im, a, poly(((512, 948), (800, 948), (800, 1056), (512, 1056)), 3)); im = no_contract(im)
    g = cv2.dilate((al > .02).astype(np.uint8), EL(9)); g[905:] = 0; g[:, 352:] = 0; col = np.median(pic("4_fight/sofia_leaves_clean.jpg")[:, 2:10].astype(np.float32), 1); yy = np.arange(H); good = ~((yy > 505) & (yy < 660)); col = np.stack([np.interp(yy, yy[good], col[good, k]) for k in range(3)], 1); bg = mix(im, np.repeat(col[:, None].round().astype(np.uint8), W, 1), cv2.GaussianBlur(g * 255, (0, 0), 1) / 255.); return im, p, al, bg
def d_flirt(d):
    """she leans in, in two pushes, past Ruby; he looks only at Ruby; Ruby's eyes go to her"""
    im0, p, al, bg = flirtdoll(); r = keys(d, (0, 0), (3, 4.4), (5, 3.4), (9, 3.4), (12, 7.6), (14, 6.6)); w = np.clip((902 - YY) / 190, 0, 1); w = np.float32(w * w * (3 - 2 * w)); q, m = bend(p, (w, 215, 900, r, 0, 0)), bend(al, (w, 215, 900, r, 0, 0)).clip(0, 1); im = mix(bg, q, m * (YY < 905)); im = mix(im, im0, np.float32(YY >= 905)); im = dish(im, ID, 690, 1012, 1.); im = lay(im, ID, 688, 985, 300, -4); im = cand(im, ID, 216, 985, d, .85)
    A = cv2.getRotationMatrix2D((215, 900), -r, 1); pt = lambda x, y: tuple(A @ np.array([x, y, 1.])); im = lid(im, [(*pt(208, 606), 26, 17), (*pt(280, 604), 26, 17)], bl(d, 6, 8, 15), px(p, 244, 588)); im = lid(im, EYK, bl(d, 10), px(im, 858, 640)); return cam(im, *SIT)
# ---- the card: "I have a friend.", over the folder; then the insert with the folder
d4_ = V4.d4
@once
def T4f(p):
    im = no_contract(rd0(p)); im = V.puddle(im, V.TC); im = mix(im, BL_(), ell(232, 640, 92, 60, 9)); im = mix(im, pic("3_card/card_brow.jpg"), poly(((512, 962), (800, 962), (800, 1056), (512, 1056)), 3)); im = dish(im, ID, 690, 1016, 1.); return lay(im, ID, 672, 1000, 272, -3, keep=np.clip(poly(((595, 850), (735, 850), (735, 938), (595, 950)), 2), 0, 1))
def d4(d):
    w0 = V.wet; V.wet = T4f; V4.V.wet = T4f; s0 = M.seat; M.seat = lambda im, a, b: cand(s0(im, a, b), ID, 216, 985, d, .85)
    try: return d4_(d)
    finally: V.wet = w0; V4.V.wet = w0; M.seat = s0
K.contract_art = folder_art
tb_ = K.table
K.table = once(lambda: dish(tb_(), np.float32([[1, 0, 0], [0, 1, 0]]), 905, 1220, 1.9) if 0 else tb_())
def d6(d): return tabled(V4.F.d6(min(27, int(d * 1.13))), mul(C2(*F.CAM3), RAW), d, False)
def d8b(d): return tabled(F.d8b(d), mul(C2(*F.CAM3), RAW), d, False)
def d12(d):
    A = S4; dl = HV.doll12
    r = d12_(d); return tabled(r, A, d)
d12_ = HV.d12; d13_ = V.d13; d14_ = V.d14
def cam13(d): k = ss((d - 14) / 3.); return 1026 - 206 * k, 548 - 128 * k, 912 - 62 * k
def d13(d): return tabled(d13_(d), mul(C2(*cam13(d)), RAW), d)
def d14(d): return tabled(d14_(d), mul(C2(1026, 548, 912), RAW), d)
b3_ = HV.base3
HV.base3 = once(lambda: lay(no_contract_t(b3_()), ID, *ASIDE, keep=armkeep(ID)))
def no_contract_t(im):
    im = two_tone(im, poly(((222, 1016), (520, 1016), (520, 1060), (222, 1060)), 1)); im = no_contract(im)
    for x0, y0, x1, y1, sx, sy in ((462, 1000, 512, 1022, -60, 0), (462, 1054, 512, 1092, 62, 2)): im[y0:y1, x0:x1] = im[y0 + sy:y1 + sy, x0 + sx:x1 + sx].copy()
    return im
ov_ = HV.over_cam; DT = [0]
HV.over_cam = lambda im: ov_(cand(im, ID, 216, 985, DT[0], .85))
def d_trio(d): DT[0] = d; return HV.d_trio(d)
# ---- he signs without looking
def hand_pen():
    b = penhand(); P_ = np.int32([(196, 380), (240, 335), (305, 318), (350, 330), (372, 352), (430, 335), (462, 330), (400, 230), (372, 185), (385, 160), (410, 165), (440, 185), (470, 190), (512, 280), (520, 330), (545, 365), (600, 400), (612, 440), (608, 492), (640, 540), (660, 600), (645, 606), (590, 560), (560, 520), (520, 555), (480, 580), (430, 592), (360, 580), (300, 540), (235, 540), (190, 515), (182, 450)]); m = np.zeros(b.shape[:2], np.uint8); cv2.fillPoly(m, [P_], 255); return b, cv2.GaussianBlur(m, (0, 0), 1.6), (655, 602)
@once
def signset():
    """the finale's table for him alone: no contract, no glass before his hand, his left hand gone (the pen hand takes its place)"""
    im = b3_(); im = two_tone(im, poly(((222, 1016), (520, 1016), (520, 1060), (222, 1060)), 1)); im = no_contract(im); im[1000:1092, 440:530] = im[1000 - 1:1092 - 1, 530:620][:, ::-1] if 0 else im[1000:1092, 440:530]
    for x0, y0, x1, y1, sx, sy in ((462, 1000, 512, 1022, -60, 0), (462, 1054, 512, 1092, 62, 2)): im[y0:y1, x0:x1] = im[y0 + sy:y1 + sy, x0 + sx:x1 + sx].copy()
    im = two_tone(im, poly(((738, 884), (762, 868), (806, 874), (867, 893), (867, 950), (864, 1004), (862, 1036), (790, 1036), (768, 964), (738, 940)), 1))
    def f(c): c.move_to(800, 862); c.line_to(900, 892); c.set_source_rgb(*INK); c.set_line_width(6.5); c.stroke()
    return mix(im, draw(im, f), poly(((800, 840), (884, 840), (884, 905), (800, 905)), .8))
SG = (640, 742, 818)
@once
def pullhand():
    """her own hand with the cuff, off his painting, levelled: (picture, alpha, thumb's alpha); the thumb's crook at (460, 957)"""
    a = b3_(); m = poly(((405, 976), (421, 947), (441, 957), (456, 945), (484, 942), (494, 948), (490, 962), (512, 964), (527, 978), (518, 990), (490, 1000), (462, 999), (436, 986), (425, 992)), .8); n = cv2.dilate(m, EL(3)); m = m * (cv2.erode(np.uint8(np.minimum(*[np.abs(a.astype(int) - q.astype(int)).max(2) for q in TWO()]) > 26), EL(2))); m = cv2.GaussianBlur(np.float32(m), (0, 0), .7); t = m * poly(((458, 966), (464, 948), (484, 942), (495, 948), (491, 960), (476, 966), (466, 970)), .8); R = cv2.getRotationMatrix2D((460, 957), 24, 1); f = lambda x: cv2.warpAffine(x, R, (W, H), flags=cv2.INTER_CUBIC); return f(a), f(m).clip(0, 1), f(t).clip(0, 1)
@once
def signset2(): im = signset(); return two_tone(im, poly(((360, 880), (418, 938), (470, 938), (540, 962), (540, 1006), (300, 1006), (300, 880)), 1))
def d_sign(d):
    """her folder is in front of him again; the pen is already in his hand and he looks only at Ruby; she pulls the folder from under it, and that is his signature"""
    rest = signset2(); im = rest.copy(); T = TF(FX(d)); ex, ey = T @ np.array([12, 400, 1.]); pa, pm, pt_ = pullhand(); S_ = np.float32([[1, 0, ex - 460], [0, 1, ey - 957]]); wp = lambda x: cv2.warpAffine(x, S_, (W, H)); cx_, cy_ = ex - 46, ey + 20
    def sl(c): c.move_to(cx_ + 4, cy_ - 22); c.curve_to(cx_ - 120, cy_ - 30, 460, 952, 330, 948); c.line_to(330, 1000); c.curve_to(460, 1004, cx_ - 120, cy_ + 26, cx_ + 2, cy_ + 22); c.close_path(); c.set_source_rgb(.235, .235, .285); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
    im = mix(draw(im, sl), wp(pa), wp(pm))
    art = folder_upto(d) if d > 6 else folder_art(); m = cv2.warpAffine(art[..., 3], T, (W, H), flags=cv2.INTER_AREA) / 255.; own = poly(((856, 896), (900, 862), (1080, 830), (1080, 952), (872, 960)), 1) * cv2.GaussianBlur(np.uint8((np.minimum(cv2.absdiff(rest, np.full_like(rest, TWO()[0])).max(2), cv2.absdiff(rest, np.full_like(rest, TWO()[1])).max(2)) > 22) * 255), (0, 0), .7) / 255.; ruby = poly(((620, 860), (712, 860), (716, 938), (650, 938)), 1) * 0; body = np.float32(YY < 864 + (XX - 806) * .295) * (XX > 700); m = m * (1 - np.clip(own + body, 0, 1)); im = mix((im * (1 - (np.roll(m, 6, 0) * .28)[..., None])).astype(np.uint8), cv2.warpAffine(art[..., :3], T, (W, H), flags=cv2.INTER_AREA), m); im = mix(im, wp(pa), wp(pt_))
    b, hm, (tx, ty) = hand_pen(); k = .215; w = (7 * math.sin(d * 6.4) - 4) * .8 if 6 <= d <= 13 else 0; up = 26 if d < 3 else 14 * (d == 3) + 5 * (d == 4) + 9 * (d == 14) + 15 * (d >= 15); hx, hy = TIP[0], TIP[1] - up + w; A = np.float32([[k, 0, hx - tx * k], [0, k, hy - ty * k]])
    def f(c): c.move_to(690, 866); c.line_to(752, 872); c.curve_to(764, 884, hx - 84, hy - 72, hx - 80, hy - 58); c.line_to(hx - 84, hy - 8); c.curve_to(hx - 110, hy - 10, 712, 926, 688, 900); c.close_path(); c.set_source_rgb(*SLV); c.fill(); c.move_to(752, 872); c.curve_to(764, 884, hx - 84, hy - 72, hx - 80, hy - 58); c.line_to(hx - 84, hy - 8); c.curve_to(hx - 110, hy - 10, 712, 926, 690, 902); c.set_source_rgb(*INK); c.set_line_width(6.5); c.set_line_join(1); c.stroke()
    im = draw(im, f); im = mix(im, cv2.warpAffine(b, A, (W, H), flags=cv2.INTER_AREA), cv2.warpAffine(hm, A, (W, H), flags=cv2.INTER_AREA) / 255.); im = lid(im, EYK, bl(d, 9), px(im, 858, 640)); return cam(im, *SG)
SLV = tuple(np.median(b3_()[845:860, 690:720].reshape(-1, 3), 0)[::-1] / 255.)
# ---- Sofia goes with her signature, stained and pleased; the two are alone again
@once
def stained():
    """the couple as on the date, but the wine stays on her dress"""
    a = couple()[0].copy(); t = rd0(G + "6_napkin_back/napkin_picked.png"); h = cv2.cvtColor(t, cv2.COLOR_BGR2HSV).astype(int); m = (((h[..., 0] > 160) | (h[..., 0] < 3)) & (h[..., 1] > 120) & (h[..., 2] < 160)).astype(np.uint8); z = np.zeros_like(m); z[690:830, 480:588] = m[690:830, 480:588]; z = cv2.morphologyEx(z, cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8)); S = np.float32([[1, 0, -12], [0, 1, -18]]); q = cv2.cvtColor(a, cv2.COLOR_BGR2HSV).astype(int); dr = ((q[..., 0] >= 19) & (q[..., 0] <= 30) & (q[..., 1] > 50) & (q[..., 2] > 170)).astype(np.uint8); dr[:, :450] = 0; dr[:, 612:] = 0; dr = cv2.morphologyEx(dr, cv2.MORPH_CLOSE, np.ones((13, 13), np.uint8)); z = cv2.warpAffine(z, S, (W, H)) & dr; return mix(a, cv2.warpAffine(t, S, (W, H)), cv2.GaussianBlur(z * 255, (0, 0), .9) / 255.)
@once
def pleased():
    a, al = standing(); a = a.copy(); g = pic("3_card/card_forced_smile.jpg"); k = .84; w = cv2.warpAffine(g, np.float32([[k, 0, 167 - k * 236], [0, k, 511 - k * 641]]), (W, H), flags=cv2.INTER_AREA); a = mix(a, w, ell(163, 511, 66, 46, 8)); t = cv2.resize(HF.fixed(70), (W, H)); z = 1.42105; t = cv2.warpAffine(t, np.float32([[1 / z, 0, 400 - 540 / z], [0, 1 / z, 850 - 960 / z]]), (W, H), flags=cv2.INTER_AREA); h = cv2.cvtColor(t, cv2.COLOR_BGR2HSV).astype(int); m = (((h[..., 0] > 160) | (h[..., 0] < 3)) & (h[..., 1] > 120) & (h[..., 2] < 150)).astype(np.uint8); b = np.zeros_like(m); b[765:860, 180:290] = m[765:860, 180:290]; S = np.float32([[.8, 0, 188 - .8 * 236], [0, .8, 700 - .8 * 810]]); return mix(a, cv2.warpAffine(t, S, (W, H)), cv2.GaussianBlur(cv2.warpAffine(b * 255, S, (W, H)), (0, 0), .8) / 255.), al
def d_leave(d):
    """she goes with her signature, stained and delighted; the two close up again, as if nothing had happened"""
    a, al = pleased(); dx = keys(d, (0, 0), (3, 0), (5, -45), (7, -130), (9, -220), (11, -320), (13, -440)); dy = (-11, 0)[d % 2] if 3 < d < 14 else 0; lean = keys(d, (0, 1.6), (8, 1.6), (13, 0), (15, -2.4), (17, -1.6)); return lamp5(cam(lids(datepic(d, lean, (a, al, dx, dy, 0, "signed") if d < 13 else None, 0, stained()), d, lean, (10,)), *CAMD))
DRAW.update({"1": d1, "2": d2, "lens": d_lens, "dive": dive5, "date": d_date, "enter": d_enter, "sit": d_sit, "flirt": d_flirt, "4": d4, "6": d6, "8b": d8b, "drop": drop5, "12": d12, "13": d13, "14": d14, "trio": d_trio, "sign": d_sign, "leave": d_leave, "16": d16})
if __name__ == "__main__": [DRAW.pop(n) for n in list(DRAW) if n not in {c[0] for c in CU}]; F.main()
