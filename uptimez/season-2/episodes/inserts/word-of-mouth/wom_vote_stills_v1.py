"""VOTE FOR HER: the main stills, only from what is already drawn (Dad, Pam, the guards, Mom, Don, the robot: canon sheets; Vale: bodies_v2; Zoe: her walker sheet; Sofia and the fan: her own clip's code). 1080x1920.
  UPTIMEZ_CANON=<uptimez> python3 wom_vote_stills_v1.py <parts folder: hall.png, diva_wind.png, diva_still.png, diva_side.png> <out folder> <sofia clip>"""
import os, sys, cv2, numpy as np, cairo
H = os.path.dirname(os.path.abspath(__file__)); S2 = os.path.abspath(os.path.join(H, "../../..")); A, OUT, CLIP = sys.argv[1:4]; C = os.environ["UPTIMEZ_CANON"] + "/the-blueprint/rough_work/pic_hands/"
sys.path[:0] = [S2 + "/split", S2 + "/location-pack/vale", S2 + "/ruby-tv/03-dad", S2 + "/dj-jay/sofia-bug-in-my-sobriety/film"]; sys.argv = ["x"]
import s2_tv, money_tower as MT, vale_people_v1 as VP
W, HH = 1080, 1920; _c = {}
def cell(path, i, n, inset=4, tol=13, rows=None, eat=3):
    """one figure off a sheet of n x rows cells: the flat ground out from the edges, the picture enlarged clean (LANCZOS, then its flats smoothed)."""
    if (path, i, eat) in _c: return _c[path, i, eat].copy()
    s = cv2.imread(path); assert s is not None, path
    h, w = s.shape[0] / (rows or n), s.shape[1] / n; r, k = divmod(i, n); c = s[int(r * h) + inset:int((r + 1) * h) - inset, int(k * w) + inset:int((k + 1) * w) - inset]; q = max(1., 1250 / c.shape[0]); c = cv2.resize(c, None, fx=q, fy=q, interpolation=cv2.INTER_LANCZOS4); c = cv2.bilateralFilter(c, 9, 30, 5)
    b = np.median(np.concatenate([c[:20].reshape(-1, 3), c[:300, :20].reshape(-1, 3)]), 0); x = c.astype(np.float32); d = np.abs(x - b).max(2); t = (x @ b) / (b @ b); sh = (np.abs(x - t[..., None] * b).max(2) < 8) & (t > .80) & (t < 1.06); g = ((d < tol) | sh).astype(np.uint8)
    nl, lab, st, _ = cv2.connectedComponentsWithStats(g, connectivity=4); e = set(np.unique(np.r_[lab[0], lab[:, 0], lab[:, -1]])) - {0}; bg = np.isin(lab, [j for j in e]) & (g > 0)
    for j in range(1, nl):
        if j not in e and st[j, 4] > 900 and (d[lab == j] < tol).mean() > .8: bg |= lab == j
    if "pam_" in path or "guard_" in path:                                                   # the ground's own lilac left in small closed gaps (earring chain, ear cord)
        l = ((x[..., 0] - x[..., 2] > 7) & (np.abs(x - t[..., None] * b).max(2) < 12) & (t > .66)).astype(np.uint8); n2, l2, s2, _ = cv2.connectedComponentsWithStats(l, connectivity=4)
        for j in range(1, n2):
            if s2[j, 4] > 250 and s2[j, 1] > .3 * c.shape[0]: bg |= cv2.dilate((l2 == j).astype(np.uint8), np.ones((5, 5), np.uint8)) > 0
    m = (~bg).astype(np.uint8); nl, lab, st, _ = cv2.connectedComponentsWithStats(m); m = (lab == 1 + np.argmax(st[1:, 4])).astype(np.uint8); a = cv2.GaussianBlur(cv2.erode(m, np.ones((eat, eat), np.uint8)).astype(np.float32), (0, 0), 1.3); _c[path, i, eat] = np.dstack([c, np.uint8(a * 255)]); return _c[path, i, eat].copy()
def put(o, p, x, y, k, flip=False, crop=None):
    """x: the picture's middle, y: its lower edge, on the frame."""
    if flip: p = p[:, ::-1]
    p = p.astype(np.float32); h, w = p.shape[:2]; M = np.float32([[k, 0, x - w * k / 2], [0, k, y - h * k]]); a = p[..., 3:] / 255; q = np.dstack([p[..., :3] * a, a]); q = cv2.warpAffine(q, M, (W, HH), flags=cv2.INTER_AREA if k < 1 else cv2.INTER_CUBIC); al = q[..., 3:].clip(0, 1); o[:] = np.uint8((o * (1 - al) + q[..., :3]).clip(0, 255)); return al[..., 0]
F = lambda s, i: cell(C + "father_gemini/library_v1/father_library_%s.png" % dict(A="A_business", B="B_gestures", D="D_basic")[s], i, 4)
T = lambda i: cell(C + "father_gemini/library_v2/father_library_T_turn.png", i, 4, eat=13); G = lambda i: cell(C + "big_men_gemini/library_v1/guard_library_D_basic.png", i, 4)
PAM = lambda s, i: cell(C + "pam_gemini/library_v1/pam_library_%s.png" % s, i, 4); MOM = lambda i: cell(C + "mom_gemini/library_v1/mom_library_F_moods.png", i, 4, 2, rows=2)
DON = lambda i: cell(C + "don_gemini/library_v1/don_library_D_basic.png", i, 4); BOT = lambda i: cell(C + "robot_gemini/library_v1/robot_library_D_basic.png", i, 4)
VALE = lambda i: cell(S2 + "/characters/new_faces_library/bodies_v2/vale_01-08.jpg", i, 4, 8, rows=2)
def zoe(i):                                                                                     # 0-3 whole, 4-7 heads (plain, smile, cross, shocked)
    s = cv2.imread(S2 + "/characters/npc_walkers/waitress/sheet_32a_picked.jpg"); k = s.shape[1] / 2576; X = 584 + 0 * i; j = i % 4; cx = (593, 1064, 1533, 1998)[j] * k
    y0, y1, hw = ((60, 990, 215) if i < 4 else (1010, 1420, 225)); c = s[int(y0 * k):int(y1 * k), int(cx - hw * k):int(cx + hw * k)]; p = "/tmp/_zoe%d.png" % i; cv2.imwrite(p, c); return cell(p, 0, 1, 0)
def on(o, f):
    b = np.dstack([o, np.full(o.shape[:2], 255, np.uint8)]).copy(); s = cairo.ImageSurface.create_for_data(b, cairo.FORMAT_ARGB32, o.shape[1], o.shape[0], o.shape[1] * 4); c = cairo.Context(s); f(c); s.flush(); o[:] = b[..., :3]
def diva(n): return cv2.imread(A + "/diva_%s.png" % n, -1)
def unmul(p): a = p[..., 3:].astype(np.float32) / 255; return np.dstack([np.uint8((p[..., :3] / np.maximum(a, 1e-3)).clip(0, 255)), p[..., 3]])

import props as PR                                                                              # her clip's own fan
sys.path.insert(0, S2 + "/episodes/inserts/follow-the-money")
def CAFE(lit="UPTIMEZ"):
    """DOWNTIME; Tomas's UPTIMEZ letters stand on the building's roof outside, only those in lit are switched on."""
    o = cv2.resize(cv2.imread(S2 + "/location-pack/art/06_Cafe_base.png")[:, :, :3], (W, HH), interpolation=cv2.INTER_CUBIC); im = [cv2.imread(S2 + "/split/s2_letters/%s.png" % l, -1) for l in "UPTIMEZ"]; im = [p[np.ix_(p[..., 3].max(1) > 60, p[..., 3].max(0) > 60)] for p in im]
    t = 78; ws = [p.shape[1] * t / p.shape[0] for p in im]; gap = -3; tot = sum(ws) + gap * 6; x = 404 - tot / 2; a = -34 / 383; base = lambda x: 499 + (x - 212) * a                 # the roof's edge as painted
    def post(c):
        c.set_line_width(7); c.set_source_rgb(.13, .09, .10); u = x
        for w in ws: c.move_to(u + w / 2, base(u + w / 2) - 14); c.line_to(u + w / 2, base(u + w / 2) + 4); c.stroke(); u += w + gap
    on(o, post); glow = np.zeros((HH, W), np.float32); L = []
    for l, p, w in zip("UPTIMEZ", im, ws):
        k = t / p.shape[0]; q = p.copy()
        if l not in lit: f = q[..., :3].astype(np.float32); g = f.mean(2, keepdims=True); q[..., :3] = np.uint8((g * .30 + f * .10 + np.array([26, 16, 16])).clip(0, 255))
        lay = np.zeros((HH, W, 3), np.uint8); m = put(lay, q, x + w / 2, base(x + w / 2) - 8, k); L.append(q); glow += m * (l in lit); x += w + gap
    g = cv2.GaussianBlur(glow, (0, 0), 26)[..., None]; o = np.uint8((o + g * (np.array([70, 150, 235]) * .55 if len(lit) > 1 else np.array([35, 215, 60]) * 1.5)).clip(0, 255)); x = 404 - tot / 2
    for q, w in zip(L, ws): put(o, q, x + w / 2, base(x + w / 2) - 8, t / q.shape[0]); x += w + gap
    return o
def dad(n): return unmul_if(cv2.imread(C + "father_gemini/coffee_v1/%s.png" % n, -1))
def unmul_if(p): return p
NECK = 455
DT = lambda i: cell(C + "don_gemini/library_v2/don_library_T_turn.png", i, 4)
def fanvale(way="R"):
    """bodies_v2 cell 6: the megaphone out, her clip's fan into the same fist; turned over, so the wind goes to the right."""
    if way == "L": return fanvale()[:, ::-1]                                                  # the sheet's own way round
    if way in _c: return _c[way]
    v = VALE(5); g = VALE(0); h, w = v.shape[:2]
    if 1:                                                                                       # the megaphone hid his cheek: cell 1's whole head (mouth shut) on the same collar
        top = lambda p, y: np.nonzero(p[y, :, 3] > 128)[0]; ha, hb = [np.nonzero((q[:, :, 3] > 128) & (q[..., :3].max(2) < 60) & (np.arange(h)[:, None] < 170)) for q in (v, g)]; dx = int(round((ha[1].min() + ha[1].max()) / 2 - (hb[1].min() + hb[1].max()) / 2)); dy = int(ha[0].min() - hb[0].min()); print("head", dx, dy)
        gg = cv2.warpAffine(g, np.float32([[1, 0, dx], [0, 1, dy]]), (w, h)); c0 = NECK; v[:c0] = gg[:c0]; v[c0:530, 430:] = gg[c0:530, 430:]
    f = np.zeros((h, w + 260, 4), np.uint8); f[:, 260:] = v; f = f[:, ::-1].copy(); w = f.shape[1]; X = lambda x: w - 260 - x                 # x in the sheet's cell
    keep = f.copy(); er = np.zeros((h, w), np.uint8); er[NECK:640, X(345):] = 255; er[640:, :] = 0; hand = np.zeros((h, w), np.uint8); b = keep[..., :3].astype(int); sk = ((b[..., 2] > 200) & (b[..., 2] - b[..., 0] > 38) & (b[..., 1] > 140)); z = np.zeros_like(sk); z[470:625, X(362):X(225)] = 1; sk = cv2.morphologyEx((sk & z).astype(np.uint8), cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8)); n, lb, st, _ = cv2.connectedComponentsWithStats(sk); hand = cv2.dilate((lb == 1 + np.argmax(st[1:, 4])).astype(np.uint8), cv2.getStructuringElement(2, (15, 15)))
    er[(hand > 0)] = 0; er[560:] = 0; f[er > 0, 3] = 0
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h); c = cairo.Context(s); c.set_line_join(1); PR.fan(c, *((X(20), 345, 150, 205, X(330)) if way == "R" else (X(150), 300, 196, 205, X(190))), (X(332), X(262), 430, 655), turn=.3 if way == "R" else .9, lw=9); s.flush(); q = np.ndarray((h, w, 4), np.uint8, s.get_data()).astype(np.float32); a = q[..., 3:] / 255
    fa = f[..., 3:].astype(np.float32) / 255; o = f[..., :3] * fa * (1 - a) + q[..., :3]; al = fa * (1 - a) + a; o = o / np.maximum(al, 1e-3); hm = cv2.GaussianBlur(hand.astype(np.float32), (0, 0), 1.2)[..., None]; o = o * (1 - hm) + keep[..., :3] * hm; al = np.maximum(al, hm * keep[..., 3:] / 255.); _c[way] = np.dstack([np.uint8(o.clip(0, 255)), np.uint8(al * 255)]); return _c[way]
def clean(p): q = p.copy(); a = cv2.erode(np.uint8(q[..., 3] > 200) * 255, np.ones((7, 7))); q[..., 3] = cv2.GaussianBlur(a, (0, 0), 1.2); return q
def photo(rings=False):
    """Zoe's picture, 16:9: her face over half of it, Sofia small behind her."""
    w, h = 1280, 720; b = cv2.resize(CAFE()[330:330 + 608], (w, h), interpolation=cv2.INTER_CUBIC); b = cv2.GaussianBlur(b, (0, 0), 3); o = np.zeros((HH, W, 3), np.uint8); big = np.zeros((HH, 1280, 3), np.uint8); big[:h] = b
    def pt(p, x, y, k):
        p = p.astype(np.float32); hh, ww = p.shape[:2]; M = np.float32([[k, 0, x - ww * k / 2], [0, k, y]]); a = p[..., 3:] / 255; q = cv2.warpAffine(np.dstack([p[..., :3] * a, a]), M, (1280, HH), flags=cv2.INTER_AREA); big[:] = np.uint8(big * (1 - q[..., 3:]) + q[..., :3])
    pt(unmul(diva("wind")), 1085, 121, .47); pt(clean(zoe(5)), 440, 4, .715); o = big[:h].copy()
    if rings:
        def f(c):
            for x, y, r, k in ((425, 334, 300, 1), (1024, 425, 112, 1)): c.arc(x, y, r, 0, 7); c.set_source_rgb(.10, .05, .12); c.set_line_width(30); c.stroke_preserve(); c.set_source_rgb(.99, .82, .22); c.set_line_width(17); c.stroke()
        on(o, f)
    return o
def money(o, x, y, n=22, k=1.):
    def f(c): c.translate(x, y); c.scale(k, k); MT.tower(c, 0, 0, n)
    on(o, f)
def say(o, text, head, mouth, chin=None, place="below"):
    import ftm_bubbles_v1 as FB
    L = FB.Line(text, head, mouth, place, chin=chin); o = L.draw(o); print(text, "faults:", L.faults); return o
def sofia_tv():
    import wom_tv_wide as TW
    v = cv2.VideoCapture(CLIP); v.set(1, 204); _, f = v.read(); v.set(1, 2); _, g = v.read(); f = cv2.resize(f, (1080, 1920)); return cv2.resize(cv2.copyMakeBorder(f[380:1330], 0, 0, 304, 304, cv2.BORDER_REPLICATE), (1280, 720), interpolation=cv2.INTER_AREA)
def tall(p, n=700):                                                                             # his coat goes on below the sheet's edge
    e = np.repeat(p[-30:-29], n, 0); return np.vstack([p[:-29], e])
def skin(p, box, dil=19, close=25):
    x0, y0, x1, y1 = box; b = p[..., :3].astype(int); sk = ((b[..., 2] > 195) & (b[..., 2] - b[..., 0] > 38) & (b[..., 1] > 130)) | ((b[..., 2] - b[..., 1] > 90) & (b[..., 1] > 40) & (b[..., 2] > 170)); z = np.zeros(sk.shape, bool); z[y0:y1, x0:x1] = True; sk = cv2.morphologyEx((sk & z).astype(np.uint8), cv2.MORPH_CLOSE, np.ones((close, close), np.uint8)); n, lb, st, _ = cv2.connectedComponentsWithStats(sk)
    return cv2.GaussianBlur(cv2.dilate((lb == 1 + np.argmax(st[1:, 4])).astype(np.uint8), cv2.getStructuringElement(2, (dil, dil))).astype(np.float32), (0, 0), 1.3)
def pay(tv):
    """Vale's studio: Dad on his feet, his palm on a pile of notes on the table."""
    o = VP.scene("podcast", [("vale", 270, .74)], tv=tv); E = 1446; base = o.copy(); d = F("B", 7); h0 = d.shape[0]; k = .585; x = 795; y = 1362; put(o, tall(d), x, y + (671) * k, k); o[E:] = base[E:]; hx = x + (740 - d.shape[1] / 2) * k; money(o, hx - 8, 1500, 10, 1.2)
    m = skin(d, (470, 690, 1010, 1250)); h = d.copy(); h[..., 3] = np.uint8(h[..., 3] * m); put(o, h, x, y, k); return o
def hall(pic, z=1., cx=540, cy=900):
    o = s2_tv.on_plate(cv2.imread(A + "/hall.png"), pic); M = np.float32([[z, 0, 540 - cx * z], [0, z, 960 - cy * z]]); return cv2.warpAffine(o, M, (W, HH), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
TALK = {1: (("Make her a star.", (795, 850, 185), (795, 945), None, "side"),), 2: (("Just a coffee. Like normal people.", (585, 860, 195), (585, 912), (585, 960), "below"),),
        4: (("Vote for her.", (545, 1190, 210), (545, 1290), (545, 1345), "below"),), 5: (), 8: (("The other one.", (795, 850, 185), (795, 945), None, "side"),)}
def s1(): return pay(sofia_tv())
def s8(): return pay(photo())
def s2():
    o = CAFE(); put(o, unmul(diva("wind")), 690, 1840, .80); put(o, fanvale(), 330, 2030, .80); return o
def s3():
    o = CAFE(); o = cv2.GaussianBlur(o, (0, 0), 14); p = photo(); k = 1000 / 1280; q = cv2.resize(p, (1000, 562), interpolation=cv2.INTER_AREA); q = cv2.copyMakeBorder(q, 22, 70, 22, 22, cv2.BORDER_CONSTANT, value=(250, 250, 250)); a = np.dstack([q, np.full(q.shape[:2], 255, np.uint8)]); M = cv2.getRotationMatrix2D((522, 327), 3, 1.0); M[:, 2] += (18, 560); b = cv2.warpAffine(a.astype(np.float32), M, (W, HH)); al = b[..., 3:] / 255; return np.uint8(o * (1 - al) + b[..., :3] * al)
def s4():
    o = hall(photo(True)); put(o, unmul(cv2.imread(A + "/f_pam_doubt.png", -1)), 215, 1920, .80); put(o, dad("hold_full"), 690, 2400, .72); return o
def s5():
    o = hall(photo(True), 1.42, 540, 560); put(o, tall(T(15)), 905, 1690 + 671 * .9, .9); put(o, tall(cell(C + "pam_gemini/library_v2/pam_library_T_turn.png", 15, 4, eat=13)), 230, 2130 + 671 * .8, .8); return o
def pam_phone(screen=None):
    """E_office cell 16: the calculator becomes a phone with the vote on it, her two hands go back on top."""
    p = PAM("E_office", 15); src = p.copy(); Q = np.float32([[782, 612], [1040, 668], [912, 1036], [650, 988]]); w, h = 420, 640; b = np.full((h, w, 3), (52, 46, 44), np.uint8); f = cv2.resize(photo(True), (w - 36, int((w - 36) * 9 / 16)), interpolation=cv2.INTER_AREA)
    b[26:h - 26, 18:w - 18] = (70, 32, 58); y = 150; b[y:y + f.shape[0], 18:w - 18] = f; b = b if screen is None else cv2.copyMakeBorder(cv2.resize(screen, (w - 36, h - 36), interpolation=cv2.INTER_AREA), 18, 18, 18, 18, cv2.BORDER_CONSTANT, value=(52, 46, 44)); M = cv2.getPerspectiveTransform(np.float32([[0, 0], [w, 0], [w, h], [0, h]]), Q); H1, W1 = p.shape[:2]; q = cv2.warpPerspective(b, M, (W1, H1), flags=cv2.INTER_AREA); m = np.zeros((H1, W1), np.uint8); cv2.fillConvexPoly(m, np.int32(Q), 255); m = cv2.GaussianBlur(cv2.dilate(cv2.erode(m, np.ones((21, 21), np.uint8)), cv2.getStructuringElement(2, (21, 21))), (0, 0), 1)
    l = cv2.dilate(m, cv2.getStructuringElement(2, (15, 15))); o = p[..., :3].astype(np.float32); A1 = l[..., None] / 255.; o = o * (1 - A1) + np.array([22, 20, 26]) * A1; A2 = m[..., None] / 255.; o = o * (1 - A2) + q * A2; al = np.maximum(p[..., 3], l)
    for box in ((440, 740, 790, 960), (845, 830, 1080, 1030)): hm = skin(src, box, 15, 15)[..., None]; o = o * (1 - hm) + src[..., :3] * hm
    return np.dstack([np.uint8(o.clip(0, 255)), al])
def s6():
    o = hall(photo(True), 1.9, 540, 1240); put(o, tall(pam_phone()), 540, 1800 + 671 * 1.0, 1.0); return o
def s7():
    o = CAFE("Z"); put(o, unmul(diva("side")), 335, 1990, .82); put(o, zoe(1), 885, 2150, 1.12); put(o, fanvale(), 560, 2010, .80); return o
def reink(p, w=11, s=6.):
    """a small cell enlarged for the 1080: its stepped silhouette made smooth and inked again, inside unchanged."""
    a = cv2.copyMakeBorder(np.uint8(p[..., 3] > 128) * 255, 40, 40, 40, 40, cv2.BORDER_REPLICATE); g = cv2.GaussianBlur(a.astype(np.float32), (0, 0), s) / 255; st = lambda x: np.clip(x * 9 + .5, 0, 1); d = cv2.distanceTransform(np.uint8(g > .5), cv2.DIST_L2, 5); o = st((g - .56) * 1.2); ring = 1 - np.clip((cv2.GaussianBlur(d, (0, 0), 1.5) - w) / 1.6, 0, 1)
    o, ring = [v[40:-40, 40:-40, None] for v in (o, ring)]; c = p[..., :3].astype(np.float32) * (1 - ring) + np.float32([20, 22, 36]) * ring; return np.dstack([np.uint8(c.clip(0, 255)), np.uint8(o * 255)])
def crisp(p):
    """a small sheet cell enlarged: its soft edges pulled tight, the black suit's folds a little lighter."""
    c = p[..., :3].astype(np.float32); c = c + .55 * (c - cv2.GaussianBlur(c, (0, 0), 2.5)); g = c.mean(2, keepdims=True); f = np.clip((g - 34) / 26, 0, 1) * np.clip((120 - g) / 60, 0, 1); c = c + 26 * f; return np.dstack([np.uint8(c.clip(0, 255)), p[..., 3]])
MOOD = dict(tense=dict(pam="pam_doubt", mom=5, bot="ro_blank", client="cl_puzzled", ruby="R11"), calm=dict(pam="pam_quiet", mom=7, bot="ro_eager", client="cl_relief", ruby="R24"))     # the guards have one face for both
def watch(mood, z=1.):
    """everyone watches the vote, each in his own room; z: how far each part has pushed in on its own eyes. All eyes on us (we are the television)."""
    m = MOOD[mood]; o = np.full((HH, W, 3), (24, 18, 26), np.uint8); g = 7; y1, y2 = 730, 1236; face = lambda n: unmul(cv2.imread(A + "/f_%s.png" % n, -1))
    def part(im, box, eye, z=z):                                                                   # im: drawn on the frame, the part's top left at 0, 0
        x0, y0, x1, yy = box; w, h = x1 - x0, yy - y0; cx, cy = eye; M = np.float32([[z, 0, cx - cx * z], [0, z, cy - cy * z]]); o[y0:yy, x0:x1] = cv2.warpAffine(im, M, (W, HH), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)[:h, :w]
    h = hall(photo(), 1.9, 660, 1240)[470:470 + HH]; h = cv2.copyMakeBorder(h, 0, HH - h.shape[0], 0, 0, cv2.BORDER_REPLICATE)
    put(h, MOM(m["mom"]), 190 + 18 * (mood == "calm"), 1130, .80); put(h, face(m["bot"]), 905, 815, .70); put(h, face(m["pam"]), 545, 815, .72); part(h, (0, 0, W, y1 - g), (540, 430), 1 + (z - 1) * .45)
    c = cv2.imread(A + "/ceo0.png"); k = 540 / 440; c = cv2.warpAffine(c, np.float32([[k, 0, -336 * k], [0, k, -790 * k]]), (W, HH), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); put(c, face(m["client"]), 272, 585, .55); part(c, (0, y1 + g, 540 - g, y2 - g), (268, 215))
    r = cv2.imread(S2 + "/characters/ruby_library/ruby_%s.png" % m["ruby"])[..., :3]; k = 533 / 880; r = cv2.warpAffine(r, np.float32([[k, 0, 0], [0, k, -20 * k]]), (W, HH), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE); part(r, (540 + g, y1 + g, W, y2 - g), (285, 215))
    b = cv2.imread(A + "/club.png"); b = cv2.warpAffine(b, np.float32([[1.25, 0, -180], [0, 1.25, -966]]), (W, HH), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); gd = crisp(cell(C + "big_men_gemini/library_v1/guard_library_D_basic.png", 1, 4, eat=5)); put(b, tall(gd), 290, 640 + 671 * .66, .66); put(b, tall(gd), 790, 640 + 671 * .66, .66, True); part(b, (0, y2 + g, W, HH), (540, 130)); return o
def s9(): return watch("tense")
def s10(): return watch("tense", 1.22)
def s11(): return watch("calm")
def s12():
    """Dad alone, last: he looks at the television for the first time, the cup stops at his mouth."""
    o = hall(photo()); put(o, dad("sip"), 640, 2745, .97); return o
def fame(n):
    """the fan hands the fame over: three people on fixed marks, one frame, four beats. Sofia right, Vale between, Zoe left."""
    lit, way = (("UPTIMEZ", "R"), ("UPTIMEZ", "F"), ("MEZ", "L"), ("Z", "L"))[n - 1]; o = CAFE(lit); put(o, unmul(diva("g%d" % n)), 862, 1960, .78); put(o, zoe(0), 200, 2090, 1.04); v = fanvale(way)
    put(o, tall(v), 520 + {"R": 1, "F": 1, "L": -1}[way] * 130 * .72, 1905 + 671 * .72, .72); return o
def s21(): return fame(1)
def s22(): return fame(2)
def s23(): return fame(3)
def s24(): return fame(4)
def talk(n, o):
    for t in TALK.get(n, ()) if os.environ.get("BUBBLES") else (): o = say(o, *t)                # places not settled: 1 and 8 touch Vale, 2 a face, 4 has no place yet
    return o
if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for n in os.environ.get("ONLY", "1,2,3,4,5,6,7,8").split(","): cv2.imwrite("%s/s%s.png" % (OUT, n), talk(int(n), globals()["s" + n]())); print(n)
