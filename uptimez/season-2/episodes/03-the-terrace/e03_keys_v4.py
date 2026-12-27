"""E03 v4, the four new actions as stills, no new takes (grill 27 Dec: rig on Tomas's paintings; the card knocks the contract back; all three smile; the Client smiles at the lens).
Heads, hands and bodies are his paintings and the Ruby library; code moves only eyes, lids, brows, mouths and flat props."""
import e03_film_v3 as N
from e03_film_v3 import *
import cairo
R = HERE + "/../../characters/ruby_library/"
def eye(c, x, y, rx, ry, gx=0, gy=0, ir=0, pu=9, lw=4.5, col=(.44, .26, .14)):
    c.save(); c.translate(x, y); c.scale(rx, ry); c.arc(0, 0, 1, 0, 7); c.restore(); c.set_source_rgb(.99, .99, .99); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(lw); c.stroke()
    if ir: c.arc(x + gx, y + gy, ir, 0, 7); c.set_source_rgb(*col); c.fill()
    c.arc(x + gx, y + gy, pu, 0, 7); c.set_source_rgb(*INK); c.fill(); c.arc(x + gx + pu * .4, y + gy - pu * .45, pu * .34, 0, 7); c.set_source_rgb(1, 1, 1); c.fill()
def grin(c, x, y, w, h, up=0., lw=7, lip=None, teeth=6):
    """a toothy smile held for the camera: (x, y) the middle of the upper lip line"""
    def path(): c.move_to(x - w, y - up); c.curve_to(x - w * .5, y + h * .16, x + w * .5, y + h * .16, x + w, y - up); c.curve_to(x + w * .72, y + h * 1.16, x - w * .72, y + h * 1.16, x - w, y - up); c.close_path()
    path(); c.set_source_rgb(.99, .99, .98); c.fill(); path(); c.clip(); c.set_line_width(max(1.5, lw * .28)); c.set_source_rgb(.55, .5, .5)
    for k in range(1, teeth): q = x - w + 2 * w * k / teeth; c.move_to(q, y - h); c.line_to(q, y + h * 1.4)
    c.move_to(x - w, y + h * .5); c.curve_to(x - w * .4, y + h * .62, x + w * .4, y + h * .62, x + w, y + h * .5); c.stroke(); c.reset_clip(); path(); c.set_source_rgb(*(lip or INK)); c.set_line_width(lw * (1.7 if lip else 1)); c.set_line_join(1); c.stroke()
def patch(im, shapes, col): return mix(im, np.full_like(im, np.uint8(col)), sum(poly(s, 3) if len(s[0]) == 2 else ell(*s[0]) for s in shapes).clip(0, 1))
# ---- 1. the Client: fright -> the lens -> the smile
def client(kind):
    if kind == "fright": return cam(F.big(50), 1050, 555, 940)
    im = F.big(50 if kind == "lens" else 110).copy()
    if kind == "lens":                                                                                # the same fright, only the eyes have jumped to us
        ex = ((380 + 122) * 1.5, (380 + 210) * 1.5); ey = (290 + 132) * 1.5; im = draw(im, lambda c: [eye(c, x, ey, 39, 45, 0, 2, 18, 9) for x in ex]); return cam(im, 1050, 555, 940)
    sk = im[int((290 + 95) * 1.5), int((380 + 175) * 1.5)]; X = lambda v: (380 + v / 2) * 1.5; Y = lambda v: (290 + v / 2) * 1.5
    im = patch(im, [((X(208), Y(196)), (X(328), Y(196)), (X(328), Y(312)), (X(208), Y(308))), ((X(380), Y(212)), (X(500), Y(212)), (X(500), Y(322)), (X(380), Y(318)))], sk)
    def f(c): eye(c, X(266), Y(262), 37, 41, 0, 1, 17, 8.5); eye(c, X(440), Y(268), 37, 41, 0, 1, 17, 8.5); grin(c, X(355), Y(432), 104, 74, 8, 8, None, 7)
    return cam(draw(im, f), 1050, 555, 940)
# ---- 3. Ruby alone, as big as the frame allows
@once
def close_base():
    """the terrace and her stained dress (5b_3) under the library's head (R01), found by features"""
    a, b = cv2.imread(R + "ruby_R01.png"), rd0(P + "5b_3.png"); s = cv2.SIFT_create(6000, contrastThreshold=.012); k1, d1 = s.detectAndCompute(b, None); k2, d2 = s.detectAndCompute(a, None); g = [m for m, n in cv2.BFMatcher().knnMatch(d1, d2, k=2) if m.distance < .8 * n.distance]
    M_, inl = cv2.estimateAffinePartial2D(np.float32([k1[m.queryIdx].pt for m in g]), np.float32([k2[m.trainIdx].pt for m in g]), ransacReprojThreshold=9); print("5b -> R01", M_.round(3).tolist(), int(inl.sum()), len(g)); return M_
@once
def head():
    """(smile, dead, off, mask): both library heads in one skin, R01's mask; the chin under the studio mic is 5b_3's own"""
    a, o = cv2.imread(R + "ruby_R01.png"), cv2.imread(R + "ruby_R11.png"); m = HF.hairmask(a).astype(np.uint8); m[:30] = 0; m[1060:] = 0; m[:, 760:] = 0; cv2.ellipse(m, (475, 370), (225, 278), 0, 0, 360, 1, -1); m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8)); _, L, S, _ = cv2.connectedComponentsWithStats(m); m = (L == 1 + S[1:, 4].argmax()).astype(np.uint8); m = cv2.dilate(m, np.ones((9, 9), np.uint8)); 
    t = np.float32(body()[300:330, 440:520].reshape(-1, 3).mean(0))
    def feat(h, box):                                                                                 # everything in the box that is not skin: eyes, lashes, brows, nose, lips
        q = cv2.cvtColor(h, cv2.COLOR_BGR2HSV).astype(int); sk = (q[..., 0] >= 5) & (q[..., 0] <= 18) & (q[..., 1] > 45) & (q[..., 1] < 135) & (q[..., 2] > 178); k = (~sk).astype(np.uint8); k = cv2.morphologyEx(k, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)); z = np.zeros_like(k); x0, y0, x1, y1 = box; z[y0:y1, x0:x1] = 1; return cv2.GaussianBlur(cv2.dilate(k & z, np.ones((5, 5), np.uint8)) * 255, (0, 0), 1) / 255.
    def tint(h): q = cv2.cvtColor(h, cv2.COLOR_BGR2HSV).astype(int); w = ((q[..., 0] >= 5) & (q[..., 0] <= 18) & (q[..., 1] > 45) & (q[..., 1] < 150) & (q[..., 2] > 170)).astype(np.uint8); w[:, 720:] = 0; w = cv2.GaussianBlur(w * 255, (0, 0), 1)[..., None] / 255.; r = t / np.float32(h[300:330, 440:520].reshape(-1, 3).mean(0)); return (h * (1 - w) + (h * r).clip(0, 255) * w).astype(np.uint8)
    f = np.zeros((H, W), np.uint8); cv2.ellipse(f, (475, 372), (206, 258), 0, 0, 360, 255, -1); f[:250] = 0; ta, to = tint(a), tint(o); base = mix(ta, to, ell(475, 668, 74, 52, 5)); face = mix(base, to, cv2.GaussianBlur(f, (0, 0), 1) / 255.); blank = mix(base, np.full_like(a, np.uint8(t)), cv2.GaussianBlur(f, (0, 0), 1) / 255.); bro = np.zeros((H, W), np.uint8)
    E_, N_, M_ = (290, 262, 660, 440), (430, 440, 540, 486), (330, 486, 625, 606); g = lambda e, l: mix(mix(mix(blank, e, feat(e, E_)), e, feat(e, N_)), l, feat(l, M_))
    if 1: return base, g(o, a), g(o, o), cv2.GaussianBlur(m * 255, (0, 0), 1) / 255.
    return g(a, a), g(o, a), g(o, o), cv2.GaussianBlur(m * 255, (0, 0), 1) / 255.
@once
def body(): return cv2.warpAffine(rd0(P + "5b_3.png"), close_base(), (1080, 1920), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
def lampcam(on, z=2.15, dx=0, y=1235):
    """the operator's camera from behind, big in front of us: (picture, mask); its lamp is the shot's clock"""
    a = rd0(P + ("6a_off.png" if on is False else "6a_on.png")).copy()
    if on is not False and on is not True: x0, y0, x1, y1 = SCR; h_ = int(W * (y1 - y0) / (x1 - x0)); a[y0:y1, x0:x1] = cv2.resize(on[150:150 + h_], (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA)
    T = np.float32([[z, 0, 540 + dx - 418 * z], [0, z, y - 1201 * z]]); m = np.zeros((H, W), np.uint8)
    for q in ([(284, 1206), (290, 1199), (546, 1199), (553, 1206), (553, 1292), (546, 1299), (290, 1299), (284, 1292)], [(330, 1296), (508, 1296), (520, 1332), (556, 1340), (575, 1352), (575, 1590), (232, 1590), (232, 1352), (250, 1338), (318, 1332)]): cv2.fillPoly(m, [np.int32(q)], 255)
    return cv2.warpAffine(a, T, (W, H), flags=cv2.INTER_CUBIC), cv2.GaussianBlur(cv2.warpAffine(m, T, (W, H)), (0, 0), 1) / 255.
def ruby(kind):
    """on | dead (the smile stays, the eyes go) | off | idea (a brow, one corner of the mouth) : the frame"""
    s, de, o, m = head(); f = {"on": s, "dead": de, "off": o, "idea": o}[kind]
    if kind == "idea": f = bend(f, (ell(590, 300, 104, 18, 13), 0, 0, 0, 0, -20), (ell(365, 302, 90, 16, 12), 0, 0, 0, 0, 5), (ell(540, 560, 26, 26, 40), 0, 0, 0, 7, -13))
    on = kind == "on"; im = mix(body(), f, m); im = cam(im, 960, 500, 905); l, k = lampcam(im if on else False); im = mix(im, l, k)
    if on: g = np.zeros((H, W, 3), np.uint8); cv2.ellipse(g, (540, 1335), (420, 260), 0, 0, 360, (40, 40, 235), -1); g = cv2.GaussianBlur(cv2.resize(g, (270, 480)), (0, 0), 26); im = cv2.addWeighted(im, 1, cv2.resize(g, (W, H)), .33, 0)
    else: im = cv2.addWeighted(im, .9, np.full_like(im, (62, 40, 40)), .1, 0)
    return im
# ---- 2. the card knocks the contract back to Sofia
CP = ((523, 952), (800, 946), (806, 1050), (523, 1056))
@once
def noct(): return mix(puddle(rd0(T3), TC), M.bare3.__wrapped__(), poly(CP, 3)) if hasattr(M.bare3, "__wrapped__") else mix(puddle(rd0(T3), TC), M.bare3(), poly(CP, 3))
def contract(im, dx, dy, rot, lines=0):
    a, b = puddle(rd0(T3), TC), noct(); m = (cv2.absdiff(a, b).max(2) > 16).astype(np.uint8); q = np.zeros_like(m); cv2.fillPoly(q, [np.int32(CP)], 1); m &= q; m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((21, 21), np.uint8)); _, L, S, _ = cv2.connectedComponentsWithStats(m); m = (L == 1 + S[1:, 4].argmax()).astype(np.uint8) * 255
    T = cv2.getRotationMatrix2D((656, 1001), rot, 1); T[:, 2] += (dx, dy); im = mix(im, cv2.warpAffine(a, T, (W, H), flags=cv2.INTER_CUBIC), cv2.GaussianBlur(cv2.warpAffine(m, T, (W, H)), (0, 0), .8) / 255.)
    def f(c):
        c.set_source_rgba(.95, .95, 1, .85); c.set_line_width(5); c.set_line_cap(1)
        for k, (l, y) in enumerate(((lines, 975), (lines * .7, 1003), (lines * .85, 1030))): c.move_to(656 + dx + 140, y + dy); c.line_to(656 + dx + 140 + l, y + dy - l * .1); c.stroke()
    return draw(im, f) if lines else im
def paper(im, art, cx, cy, w, rot, sh=16):
    """a flat thing on the table, seen from the chair: turned, then squashed"""
    h, v = art.shape[:2]; s = w / v; T = cv2.getRotationMatrix2D((v / 2, h / 2), rot, s); T[:, 2] += (cx - v / 2, -h / 2); T[1] *= .70; T[1, 2] += cy; a = cv2.warpAffine(art[..., :3], T, (W, H), flags=cv2.INTER_AREA if s < 1 else cv2.INTER_CUBIC); m = cv2.warpAffine(art[..., 3], T, (W, H)); q = cv2.GaussianBlur(np.roll(m, sh, 0), (0, 0), 3); im = mix(im, (im * .62).astype(np.uint8), q / 255.); return mix(im, a, m / 255.)
@once
def contract_art():
    """the contract of T.png, drawn big: the brown folder, two cream pages, the red seal"""
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1200, 620); c = cairo.Context(s); B = (.63, .42, .17)
    def r(x, y, w, h, col, lw=9): c.rectangle(x, y, w, h); c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(lw); c.stroke()
    r(12, 12, 1176, 596, B, 12); r(50, 46, 520, 528, (.97, .93, .82)); r(630, 46, 520, 528, (.97, .93, .82)); c.set_source_rgb(*INK); c.set_line_width(9); c.move_to(600, 12); c.line_to(600, 608); c.stroke(); c.set_source_rgb(.34, .27, .2); c.rectangle(130, 96, 360, 22); c.fill(); c.set_line_width(7); c.set_source_rgb(.55, .47, .38)
    for x, ys, w in ((100, (170, 220, 270, 320, 370, 420), 420), (680, (110, 160, 210, 260, 310, 360), 420)):
        for k, y in enumerate(ys): c.move_to(x, y); c.line_to(x + w * (1, .86, .95, .7, .9, .5)[k], y); c.stroke()
    c.set_source_rgb(*INK); c.set_line_width(8); c.move_to(690, 500); c.line_to(930, 500); c.stroke(); c.arc(1050, 480, 52, 0, 7); c.set_source_rgb(.83, .12, .14); c.fill_preserve(); c.set_source_rgb(*INK); c.stroke(); return np.ndarray((620, 1200, 4), np.uint8, s.get_data()).copy()
@once
def card_art():
    """Vale's card from Tomas's painting (take_picked): the scarf as painted, the two grey lines, on a clean white card"""
    a = cardcu(); z = a.shape[1] / 1080; q = a[int(822 * z):int(908 * z), int(783 * z):int(868 * z)]; h = cv2.cvtColor(q, cv2.COLOR_BGR2HSV).astype(int); m = ((h[..., 0] > 70) & (h[..., 0] < 105) & (h[..., 1] > 90)).astype(np.uint8); m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((13, 13), np.uint8)); _, L, S, _ = cv2.connectedComponentsWithStats(m); m = (L == 1 + S[1:, 4].argmax()).astype(np.uint8); m = cv2.dilate(m, np.ones((5, 5), np.uint8)); ys, xs = np.where(m); q, m = q[ys.min():ys.max() + 1, xs.min():xs.max() + 1], m[ys.min():ys.max() + 1, xs.min():xs.max() + 1]; k = 330 / q.shape[0]; q = cv2.resize(q, None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC); m = cv2.GaussianBlur(cv2.resize(m * 255, (q.shape[1], q.shape[0])), (0, 0), 3)
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 820, 480); c = cairo.Context(s); c.rectangle(10, 10, 800, 460); c.set_source_rgb(.99, .99, .98); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(14); c.stroke(); c.set_source_rgb(.62, .63, .68); c.set_line_width(20); c.set_line_cap(1)
    for y, w in ((190, 300), (280, 230)): c.move_to(450, y); c.line_to(450 + w, y); c.stroke()
    o = np.ndarray((480, 820, 4), np.uint8, s.get_data()).copy(); y, x = 75, 60; r = o[y:y + q.shape[0], x:x + q.shape[1], :3]; w = m[..., None] / 255.; r[:] = (r * (1 - w) + q * w).astype(np.uint8); return o
@once
def table(): im = cam(puddle(rd0(P + "n2b.png"), TC) if 0 else M.bare3(), 372, 655, 948); return cv2.GaussianBlur(im, (0, 0), 1.6)
def insert(kx, kr, cx, cr, burst=0, trail=0):
    """contract (x, turn), card (x, turn) on the table"""
    im = paper(table(), contract_art(), kx, 1105, 830, kr); im = paper(im, card_art(), cx, 1050, 520, cr) if cx < 1500 else im
    def f(c):
        c.set_line_cap(1); c.set_source_rgb(1, 1, 1)
        for k in range(trail): c.set_line_width(12 - 2 * k); y = 960 + 95 * k; c.move_to(cx + 330, y); c.line_to(cx + 330 + 260 - 50 * k, y - 16); c.stroke()
        if burst:
            x, y = burst, 1040; c.set_line_width(14); c.set_source_rgb(1, .87, .35)
            for q in range(9): an = 1.9 + q * .42; c.move_to(x + 90 * np.cos(an), y + 70 * np.sin(an)); c.line_to(x + 190 * np.cos(an), y + 150 * np.sin(an)); c.stroke()
    return draw(im, f)
def card(kind):
    if kind == "wide": im = contract(noct(), -286, 40, -3); return cam(draw(im, lambda c: [eye(c, x, 607, 27, 27, 1, 13, 0, 11, 4) for x in (215, 289)]), 900, 545, 880)
    return {"before": lambda: insert(540, 0, 9999, 0), "hit": lambda: insert(400, 7, 860, -9, 640, 3), "after": lambda: insert(-190, 16, 560, 3)}[kind]()
# ---- 4. three people, three stains, three smiles
@once
def trio_base():
    im = noct(); nap = rd0(G + "6_napkin_back/napkin_picked.png"); im = mix(im, nap, poly(((492, 712), (594, 712), (602, 800), (584, 834), (516, 834), (498, 780)), 5)); im = contract(im, -286, 40, -3)
    t = cv2.resize(HF.fixed(64), (W, H), interpolation=cv2.INTER_LANCZOS4); T = np.float32([[1 / 1.42105, 0, 400 - 540 / 1.42105], [0, 1 / 1.42105, 850 - 960 / 1.42105]]); t = cv2.warpAffine(t, T, (W, H), flags=cv2.INTER_AREA); q = [(400 + (x * 1.5 - 540) / 1.42105, 850 + (y * 1.5 + 300 - 960) / 1.42105) for x, y in ((150, 316), (182, 322), (238, 324), (256, 314), (272, 350), (283, 398), (274, 436), (262, 450), (212, 452), (160, 461), (132, 468), (140, 420), (146, 360))]; return mix(im, t, poly(tuple(q), 3))
def trio(kind):
    im = trio_base(); fc = im[660, 160]; cl = im[560, 860]
    im = patch(im, [((190, 648), (312, 648), (304, 702), (200, 702))], fc)
    if kind == "smile": im = patch(im, [((800, 584), (926, 584), (926, 628), (800, 628))], cl)
    im = draw(im, lambda c: [(c.save(), c.translate(x, y), c.rotate(r), c.scale(a, b), c.arc(0, 0, 1, 0, 7), c.restore(), c.set_source_rgb(*WINE), c.fill()) for x, y, r, a, b in ((948, 902, .3, 15, 8), (930, 914, -.4, 9, 5), (836, 902, .2, 13, 7), (852, 916, .9, 8, 4.5))])
    def f(c):
        if kind == "smile": eye(c, 215, 607, 27, 27, 0, 0, 0, 11.5, 4); eye(c, 289, 607, 27, 27, 0, 0, 0, 11.5, 4); grin(c, 252, 664, 42, 28, 3, 4, (.86, .08, .12), 6); grin(c, 861, 666, 48, 32, 4, 4.5, None, 6); eye(c, 827, 606, 21, 23, 0, 1, 10.5, 5.5, 3.6); eye(c, 895, 608, 21, 23, 0, 1, 10.5, 5.5, 3.6)
        else: eye(c, 215, 607, 31, 33, 0, 11, 0, 10, 4); eye(c, 289, 607, 31, 33, 0, 11, 0, 10, 4); c.save(); c.translate(252, 676); c.scale(27, 21); c.arc(0, 0, 1, 0, 7); c.restore(); c.set_source_rgb(.23, .03, .07); c.fill_preserve(); c.set_source_rgb(.86, .08, .12); c.set_line_width(7); c.stroke()
    im = draw(im, f); on = rd0(P + "6a_on.png"); t = rd0(T3); m = np.zeros((H, W), np.uint8); m[1190:, :] = ((cv2.absdiff(on, t).max(2) > 12)[1190:]) * 255; m[:, 672:] = 0; m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((25, 25), np.uint8)); m[1190:1345] = 0; cv2.rectangle(m, (286, 1201), (551, 1297), 255, -1); cv2.fillPoly(m, [np.int32([(330, 1296), (508, 1296), (520, 1332), (556, 1346), (232, 1346), (318, 1332)])], 255); on = on.copy(); x0, y0, x1, y1 = SCR; h_ = int(W * (y1 - y0) / (x1 - x0)); on[y0:y1, x0:x1] = cv2.resize(im[400:400 + h_], (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA); im = mix(im, on, cv2.GaussianBlur(m, (0, 0), 1) / 255.); return glow(cam(im, 920, 510, 905), 3)
if __name__ == "__main__":
    O = "/tmp/inv/"; L = []
    for n, f, ks in (("1", client, ("fright", "lens", "smile")), ("2", card, ("before", "hit", "after", "wide")), ("3", ruby, ("on", "dead", "off", "idea")), ("4", trio, ("horror", "smile"))):
        for k in ks: cv2.imwrite(O + "k%s_%s.png" % (n, k), f(k)); L.append("k%s_%s.png" % (n, k))
    r = [cv2.resize(cv2.imread(O + n), (400, 711), interpolation=cv2.INTER_AREA) for n in L]; from PIL import Image, ImageDraw, ImageFont
    FN = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"; w, h = 330, 587; rows = [("1. Klientas (0:01): išgąstis – pamato kamerą – šypsosi JAI", L[0:3]), ("2. Kortelė išstumia sutartį (0:06): sutartis – smūgis – lieka kortelė – sutartis vėl pas Sofíą", L[3:7]), ("3. LIVE užgęsta (0:15): eteris – šypsena sustingsta – nukrenta – kyla mintis (tada LIVE vėl užsidega)", L[7:11]), ("4. Finalas (0:22): Sofíos siaubas – visi trys aplieti, visi trys šypsosi", L[11:13])]
    sh = Image.new("RGB", (4 * (w + 14) + 14, len(rows) * (h + 58) + 14), (24, 22, 30)); dr = ImageDraw.Draw(sh); fo = ImageFont.truetype(FN, 21)
    for k, (t_, fs) in enumerate(rows):
        y = 14 + k * (h + 58); dr.text((16, y + 8), t_, font=fo, fill=(255, 226, 150))
        for q, n in enumerate(fs): sh.paste(Image.open(O + n).convert("RGB").resize((w, h), Image.LANCZOS), (14 + q * (w + 14), y + 42))
    sh.save("/home/claude/ag/out/e03/E03_nauji_kadrai.png"); cv2.imwrite(O + "k.jpg", np.vstack([np.hstack(r[:7]), np.hstack(r[7:] + [r[0] * 0] * (14 - len(r)))]), [1, 90])
