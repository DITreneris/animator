"""Word of Mouth #4 "The Official Photo": the board v2, after the audit of plan v4 (Tomas 29 Dec 08:48 "a a"). Stills only.
    CLIP=/tmp/g python3 wom_04_board_v2.py -> /tmp/ph5/*.png and "/tmp/Official Photo lenta.png"; the bubble gate runs on every line."""
import os; import wom_04_board_v1 as V
import cv2, cairo, numpy as np
B, K, WG, put, W, HH, E, ST, INK = V.B, V.K, V.WG, V.put, V.W, V.HH, V.E, V.ST, V.INK; OUT = "/tmp/ph5"; os.makedirs(OUT, exist_ok=True)
CAN = os.environ.get("CANON", "/tmp/uz/the-blueprint/rough_work/pic_hands"); WIG = cv2.imread(CAN + "/cain_gemini/debate_v1/wig_front.png", -1); WP = (720, 562)   # the middle of its hairline
cv2.circle(ST[2], (788, 1303), 13, (62, 208, 250), -1, cv2.LINE_AA)                   # the one dot too many: from 7 on it is in the photo
P4 = lambda q, dx=0, dy=0: np.int32([[(x + dx) * 4, (y + dy + 250) * 4] for x, y in q])
SK = [(612, 304), (604, 262), (600, 215), (612, 165), (645, 125), (688, 104), (738, 97), (788, 104), (832, 128), (862, 168), (872, 215), (868, 262), (858, 304)]
FC = [(637, 330), (638, 268), (656, 246), (700, 232), (760, 230), (812, 238), (831, 262), (832, 330)]
from scipy.interpolate import splprep, splev


def clock(o, t, x=24, y=212):
    c0 = np.dstack([o, np.full(o.shape[:2], 255, np.uint8)]).copy(); s = cairo.ImageSurface.create_for_data(c0, cairo.FORMAT_ARGB32, o.shape[1], o.shape[0]); c = cairo.Context(s); c.rectangle(x, y - 24, 232, 156); c.set_source_rgb(.10, .07, .09); c.fill_preserve(); c.set_source_rgb(1, 1, 1); c.set_line_width(6); c.stroke()
    c.select_font_face("Lilita One"); c.set_font_size(88); e = c.text_extents(t); c.move_to(x + 116 - e.width / 2 - e.x_bearing, y + 80 - e.height / 2 - e.y_bearing); c.set_source_rgb(1, .27, .22); c.show_text(t); c.set_font_size(38); e = c.text_extents("BACK IN"); c.move_to(x + 116 - e.width / 2 - e.x_bearing, y + 20); c.set_source_rgb(1, 1, 1); c.show_text("BACK IN"); s.flush(); o[:] = c0[..., :3]; return o


EARS = ((586, 640), (832, 886))
def head_turn(n):
    """phase 32 -> phase n, his head: a turn and a shift, from both ears. Good for 09-13, 26, 29-32; in the squeeze (14-25) he leans on Vale: by hand."""
    a, b = (cv2.imread(V.W4("hug", "hug_%02d.png" % k)) for k in (32, n)); P = []
    for x0, x1 in EARS: r = cv2.matchTemplate(b[470:700, x0 - 120:x1 + 60], a[538:626, x0:x1], cv2.TM_CCOEFF_NORMED); _, v, _, p = cv2.minMaxLoc(r); assert v > .7, (n, v); P.append(((x0 + x1) / 2., 582., (x0 + x1) / 2. + p[0] - 120, 582. + p[1] - 68))
    A = np.arctan2(P[1][3] - P[0][3], P[1][2] - P[0][2]); c, s = np.cos(A), np.sin(A); m = np.mean(P, 0); return np.float64([[c, -s, m[2] - c * m[0] + s * m[1]], [s, c, m[3] - s * m[0] - c * m[1]]])


def bald(n):
    """hug phase n with Cain's own hair off (the skull of The Debate, at his size here)."""
    f = V.hug(n)
    if n == 32: return _bald(f)
    T = head_turn(n); h, w = f.shape[:2]; I = cv2.WARP_INVERSE_MAP; g = _bald(cv2.warpAffine(f, T, (w, h), flags=cv2.INTER_CUBIC | I)); z = np.zeros((h, w), np.uint8); z[:590, 577:988] = 255; z[565:590, 577:612] = 0; z[565:590, 858:988] = 0; z = cv2.warpAffine(z, T, (w, h)) / 255.; g = cv2.warpAffine(g, T, (w, h), flags=cv2.INTER_CUBIC)
    return np.uint8((f * (1 - z[..., None]) + g * z[..., None]).clip(0, 255))


def _bald(f):
    dx = dy = 0; h, w = f.shape[:2]; X = np.array(SK, float).T; c = np.array(splev(np.linspace(0, 1, 300), splprep(X, s=0)[0])).T; c = P4(c, dx, dy)
    big = lambda: np.zeros((h * 4, w * 4), np.uint8); dn = lambda m: cv2.resize(m, (w, h), interpolation=cv2.INTER_AREA)
    z = f[..., :3].astype(int); hair = np.uint8((z.min(2) > 120) & (z.max(2) - z.min(2) < 60) & (z[..., 0] >= z[..., 2])); y0 = 250 + dy; hair[y0 + 305:] = 0; hair[:, :560 + dx] = 0; hair[:, 985 + dx:] = 0
    hair = cv2.dilate(cv2.morphologyEx(hair, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)), cv2.getStructuringElement(2, (17, 17))); hair[:, :585 + dx] = np.maximum(hair[:, :585 + dx], 0)
    d = np.zeros((h * 4, w * 4, 4), np.uint8); t = np.median(z[y0 + 222:y0 + 236, 690 + dx:790 + dx].reshape(-1, 3), 0); sk = tuple(int(q) for q in t) + (255,); dk = tuple(int(q * r) for q, r in zip(t, (.74, .74, .90))) + (255,)
    cv2.fillPoly(d, [c], sk, cv2.LINE_AA); e = d.copy(); cv2.fillPoly(e, [P4([(846, 320), (842, 240), (836, 190), (820, 150), (790, 90), (900, 80), (900, 320)], dx, dy)], dk, cv2.LINE_AA); d = np.where(d[..., 3:] > 0, e, d)
    cv2.line(d, *[tuple(int(q) for q in p) for p in P4([(676, 146), (724, 132)], dx, dy)], (222, 236, 255, 255), 58, cv2.LINE_AA); cv2.polylines(d, [c], False, (24, 20, 34, 255), 30, cv2.LINE_AA); d = cv2.resize(d, (w, h), interpolation=cv2.INTER_AREA)
    fc = cv2.fillPoly(big(), [P4(FC, dx, dy)], 255); fc = cv2.GaussianBlur(dn(fc), (0, 0), 1.6) / 255.; ear = np.zeros((h, w), np.uint8); ear[y0 + 289:, :634 + dx] = 1; ear[y0 + 289:, 834 + dx:] = 1
    o = f.astype(float); keep = np.clip(fc * (1 - 0) + ear, 0, 1); below = np.zeros((h, w)); below[y0 + 288:] = 1; keep = np.where(below > 0, 1., fc)[..., None]
    zone = np.zeros((h, w), bool); zone[:y0 + 288, 575 + dx:990 + dx] = True; u = d.astype(float); r = u * (1 - keep) + o * keep; r[..., 3] = np.maximum(u[..., 3], o[..., 3] * keep[..., 0]); o[zone] = r[zone]
    for q0, q1 in ((572, 602), (875, 900)):                                               # crumbs of the hair's outline over the ear's top
        e_ = o[y0 + 270:y0 + 296, q0:q1]; y_ = np.arange(26)[:, None]; e_[..., 3] = np.where(y_ < 21, 0, e_[..., 3])
    t4 = np.zeros((h * 4, w * 4, 4), np.uint8)                                            # the sideburn between the ear and the cheek is skin; the ear and its own line stay as painted
    for a_ in ([(610, 286), (617, 296), (625, 312), (636, 312), (636, 286)], [(864, 286), (857, 296), (846, 312), (835, 312), (835, 286)]): cv2.fillPoly(t4, [P4(a_, dx, dy)], sk, cv2.LINE_AA)
    for l_ in ([(608, 280), (612, 290), (619, 301), (627, 314)], [(866, 280), (862, 290), (854, 301), (845, 314)]): cv2.polylines(t4, [P4(l_, dx, dy)], False, (24, 20, 34, 255), 25, cv2.LINE_AA)   # the skull's edge runs on into the cheek's own line
    t4 = cv2.resize(t4, (w, h), interpolation=cv2.INTER_AREA); q = t4[..., 3:] / 255.; o[..., :3] = o[..., :3] * (1 - q) + t4[..., :3]; return np.uint8(o.clip(0, 255))


def wig(o, x, y, k, a=0.): return put(o, WIG, k, x, y, a, piv=WP)


BAGC = cv2.imread(V.W4("bag_cut.png"), -1); HD = (140, 8); KB = 1.12                # the bag of the photo itself; the top of its handle; its scale beside him
def pair(n, hop=0., ang=0., held=True, legs=False, look=False):
    """Cain bald, his wig on Vale, the bag in Vale's hand: the handle goes under his own painted fingers."""
    f = bald(n); h, w = f.shape[:2]; o = np.zeros((1920, w, 4), np.uint8); o[:h] = f
    if legs:
        i = cv2.imread(V.W4("hug", "hug_%02d.png" % n)); g = V.nogrey(i, 9, ((8, 8), (1070, 8), (8, 1900), (1070, 1900))); g[:, :, 3][np.uint8(np.abs(i.astype(int) - i[8, 8].astype(int)).max(2) < 9) > 0] = 0; o[h:] = g[h:]; q = o[1190:1555, 600:900].astype(float); L = q[..., :3].mean(2); m = (q[..., 3] > 200) & (L > 30) & (q[..., 0] > q[..., 2] + 6)
        s = np.where(np.arange(600, 900)[None, :, None] < 728, np.float64([172, 92, 52]), np.float64([50, 46, 214])); u = s * (np.clip(L / 50., .55, 1.05))[..., None]; q[..., :3][m] = u[m]; o[1190:1555, 600:900] = q
    c3 = o[..., :3].astype(np.float32); a3 = o[..., 3:].astype(np.float32) / 255
    def lay(p, x, y):
        nonlocal c3, a3; hh, ww = p.shape[:2]; q = p[..., 3:] / 255.; c3[y:y + hh, x:x + ww] = c3[y:y + hh, x:x + ww] * (1 - q) + p[..., :3] * q; a3[y:y + hh, x:x + ww] = np.maximum(a3[y:y + hh, x:x + ww], q)
    if look:
        hd = cv2.imread(os.path.join(V.S2, "characters/new_faces_library/vale/03.png"), -1); ys, xs = np.where(hd[..., 3] > 60); hd = hd[ys.min():ys.max() + 1, xs.min():xs.max() + 1]; kk = 296 / hd.shape[1]; hd = cv2.resize(hd, None, fx=kk, fy=kk, interpolation=cv2.INTER_AREA); lay(hd, 368 - hd.shape[1] // 2, 664 - hd.shape[0])
    if held:
        z = o[960:1080, 180:250].copy(); s = z[..., :3].astype(int); m = np.uint8((s[..., 2] > 170) & (s[..., 2] - s[..., 0] > 40)); m = cv2.dilate(cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8)), np.ones((9, 9), np.uint8)); z[..., 3] = np.minimum(z[..., 3], cv2.GaussianBlur(m * 255, (3, 3), 0)); p = cv2.resize(BAGC, None, fx=KB, fy=KB, interpolation=cv2.INTER_CUBIC); lay(p, int(214 - HD[0] * KB), int(1036 - HD[1] * KB)); lay(z, 180, 960)
    o = np.uint8(np.dstack([c3, a3 * 255]).clip(0, 255)); dst = np.zeros((1920, w, 3), np.float32); wk = np.zeros((1920, w, 4), np.uint8); M = cv2.getRotationMatrix2D(WP, ang, .62); M[:, 2] += np.float64([366, 250 + 168 - hop]) - np.float64(WP); g = cv2.warpAffine(WIG, M, (w, 1920), flags=cv2.INTER_AREA); q = g[..., 3:] / 255.; a = np.maximum(o[..., 3:] / 255., q); c = o[..., :3] * (1 - q) + g[..., :3] * q
    return np.uint8(np.dstack([c, a * 255]).clip(0, 255))


def desk_bag(img, x, y, k): return put(img, BAGC, k, x, y, piv=(140, 262))


def tv_big(k, who=None, t=None, box=(40, 120, 1040, 1120), src=(100, 980, .86)):
    """the photo on his TV, large: the bag is in it."""
    x0, y0, x1, y1 = box; room = K.R.load(("podcast", 1)); o = room.copy(); o[:E] = cv2.resize(room[790:1110, 240:850], (1920 * 610 // 320, 1920), interpolation=cv2.INTER_CUBIC)[:E, :1080]; cv2.rectangle(o, (x0 - 34, y0 - 34), (x1 + 34, y1 + 34), INK, -1); cv2.rectangle(o, (x0 - 22, y0 - 22), (x1 + 22, y1 + 22), (44, 36, 40), -1)
    z = src[2]; o[y0:y1, x0:x1] = cv2.resize(ST[k][src[1]:src[1] + int((y1 - y0) / z), src[0]:src[0] + int((x1 - x0) / z)], (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA)
    if who: V.inset(o, x0 + 24, y0 + 24, 330, 560, who)
    if t: clock(o, t, x0 + 30, y0 + 30)
    return o


def ruby(o, text, name):
    KR = .87; r = cv2.imread(V.W4("ruby_open.png"), -1); put(o, r, KR, 540, 822, piv=(V.RX, 640)); m = V.RMO[0] * 640 * KR; y = 822 + KR * (V.RM[1] - 640); return V.bub(o, name, text, (540, 822 + KR * 330, 180), (540 + m, y), (540 + m, y + 50))


def room_(tv):
    """his room in the break: the ON AIR box is dark (not drawn), and the neon is out of the close frame."""
    base = K.R.load(("podcast", 1)); return B.P.s2_tv.on_plate(base.copy(), tv, hang=False, std=B.V.POD_TV), base


def strokes(a, b, y):
    """picture a under the paint of picture b, down to about y: the ragged end of brush strokes."""
    X = np.arange(a.shape[1], dtype=float); e = y + 26 * np.sin(X / 7.) + 16 * np.sin(X / 3.1) + 20 * np.sin(X / 23.); m = np.clip(e[None] - np.arange(a.shape[0])[:, None], 0, 1)[..., None]; return np.uint8(a * (1 - m) + b * m)


def break_(t, text):
    b = np.dstack([t, np.full(t.shape[:2], 255, np.uint8)]).copy(); s = cairo.ImageSurface.create_for_data(b, cairo.FORMAT_ARGB32, 1280, 720); c = cairo.Context(s); c.rectangle(0, 470, 1280, 250); c.set_source_rgb(.10, .07, .09); c.fill(); c.select_font_face("Lilita One"); c.set_font_size(170); e = c.text_extents(text); c.move_to(640 - e.width / 2 - e.x_bearing, 575 - e.height / 2 - e.y_bearing); c.set_source_rgb(1, .27, .22); c.show_text(text); s.flush(); t[:] = b[..., :3]


def dotted():
    return ST[2]


_hand = V.hand
def hand(n):
    """"dot": the brush with the yellow of the last dot on it."""
    if n != "dot": return _hand(n)
    h = _hand(3).copy(); q = cv2.cvtColor(h[..., :3], cv2.COLOR_BGR2HSV); m = (q[..., 0] > 78) & (q[..., 0] < 102) & (q[..., 1] > 90); q[..., 0][m] = 24; q[..., 2][m] = np.maximum(q[..., 2][m], 235); h[..., :3] = cv2.cvtColor(q, cv2.COLOR_HSV2BGR); return h


V.hand = hand


def board():
    O = []; add = lambda n, im, t: (O.append((n, im, t)), cv2.imwrite("%s/%s.png" % (OUT, n), im)); bub = V.bub
    o = tv_big(0, "open"); x, y, w = 64, 144, 330; f = ((x + w / 2, y + .5 * w, .3 * w), (x + w / 2 + V.RMO[0] * w, y + V.RMO[1] * w), (x + w / 2 + V.RMO[0] * w, y + (V.RMO[1] + .09) * w)); base = o.copy(); put(o, V.back(), 1.5, 330, E + 170, piv=(735 - 560, 1506 - 990)); o[E:] = base[E:]; desk_bag(o, 720, E + 50, 1.05); add("1", bub(o, "1", "The man with the money?", *f), "Toliau: „After the break.“")
    t2 = cv2.resize(ST[0][985:985 + 562, 449:1449], (1280, 720), interpolation=cv2.INTER_AREA); break_(t2, "BACK IN 0:10"); img, base = room_(t2); K.cells(img, "vale_side", B.XV, B.KV, None, base=base); cam2 = (40, 345, 800); desk_bag(img, 700, E + 40, .8); add("2", B.say(B.crop(img, *cam2), "2", "Is that you?", "vale_side", B.XV, B.KV, cam2, tag="vale"), "Vale žiūri į Cain")
    img, base = room_(V.wide16(0)); D = V.cain_at(img, 3, 540, 2.05, (22, -7)); desk_bag(img, 770, E + 44, .62); cam = (215, 610, 690); z = 1080 / cam[2]; m = lambda q: ((D(q)[0] - cam[0]) * z, (D(q)[1] - cam[1]) * z); add("3", bub(B.crop(img, *cam), "3", "My friend!", (*m((152, 118)), 60 * 2.05 * z), m((152, 153)), m((152, 172))), "Meluoja: perukas pašoka")
    def ez(n, t, k, h, at, text=None, tag=None, sit=None, av=(), **q):
        o, f, c = V.easel(k, h, at, **(dict(cain=None) if sit else q))
        if sit: V.cain_at(o, sit, 236, 2.4)
        desk_bag(o, 650, E + 52, .8); clock(o, t)
        if tag == "cain": f = ((*c((152, 118)), 150), c((152, 153)), c((152, 172)))
        return (bub(o, n, text, *f, avoid=av) if text else o), f
    add("4", ez("4", "0:08", lambda: strokes(ST[0], V.RED, 1345), 1, (680, 1352), "Too red.", sit=4)[0], "Pirmas potėpis"); add("5", ez("5", "0:07", lambda: strokes(V.RED, ST[1], 1335), 1, (806, 1350), "Too blue.", sit=4)[0], "Antras, greitesnis")
    o, f, _ = V.easel(1, 2, (866, 1112), cain=None); clock(o, "0:06"); C = V.cain_at(o, 4, 290, 2.85); desk_bag(o, 730, E + 52, .8); add("6", bub(o, "6", "Not the hair!", (*C((152, 118)), 170), C((152, 153)), C((152, 172))), "Trečias nutrūksta"); add("7", ez("7", "0:04", dotted, "dot", (800, 1300), "Something forgettable.", sit=2, av=((0, 380, 236, 720),))[0], "Nupiešia savo šaliką ir dar vieną tašką")
    img, base = room_(V.wide16(2)); K.cells(img, "vale_side", B.XV, B.KV, None, base=base); add("8", B.say(B.crop(img, *B.CAMV), "8", "Nice wig.", "vale_side", B.XV, B.KV, B.CAMV, tag="vale"), "Žiūri į jo plaukus")
    img, base = room_(V.wide16(2)); D = V.cain_at(img, 4, 540, 2.05, (58, -16)); desk_bag(img, 770, E + 44, .62); cam = (205, 590, 710); z = 1080 / cam[2]; add("9", bub(B.crop(img, *cam), "9", "It's REAL!", (*m((152, 118)), 60 * 2.05 * z), m((152, 153)), m((152, 172))), "Meluoja: perukas nuskrenda")
    hop0 = WG.hop; V.VX = 290; WG.hop = lambda m_, b_, i, k, h, a=0.: bare(m_, b_, i, k); o, f = ez("10", "0:00", 2, 0, (706, 1372), sit=3); V.VX = 352; WG.hop = hop0; wig(o, 290 + 318 * 1.52, 398 + 100 * 1.52, .64); add("10", o, "Nutūpia ant Vale. Tyla: jie vienodi")
    o = np.full((HH, W, 3), (52, 40, 176), np.uint8); cv2.rectangle(o, (0, 0), (W, 838), (40, 30, 140), -1); a = cv2.resize(ST[2][985:985 + 700, 545:545 + 700], (640, 640), interpolation=cv2.INTER_AREA); o[190:830, 220:860] = a; cv2.rectangle(o, (220, 190), (860, 830), (240, 244, 250), 12); cv2.rectangle(o, (212, 182), (868, 838), INK, 5); add("11", ruby(o, "Mr. Vale?!", "11"), "Prieš tai: „His name is...“")
    img, base = room_(cv2.resize(o[190:830, 0:1080], (1280, 720))); kh = .98; put(img, pair(12, 40, 8), kh, 540, E + 4, piv=(540, 1131)); q = lambda x, y: (540 + (x - 540) * kh, E + 4 + (y - 1131) * kh); front(img, base, q); cam = (60, 440, 960); z = 1080 / cam[2]; c = lambda p: ((p[0] - cam[0]) * z, (p[1] - cam[1]) * z); add("12", bub(B.crop(img, *cam), "12", "My friend!", (*c(q(690, 560)), 130 * z), c(q(692, 640)), c(q(690, 742))), "Įkiša krepšį. Perukas šoka ant Vale")
    img, base = B.room(None, 10., False); bg = cv2.GaussianBlur(img, (0, 0), 14); q_ = np.zeros((1010, 820, 3), np.uint8); q_[:, :410] = (150, 78, 40); q_[:, 410:] = (52, 44, 200); put(q_, pair(32, legs=True), .80, 400, 980, piv=(570, 1500)); p = np.full((1260, 900, 3), (244, 248, 250), np.uint8); p[40:1050, 40:860] = q_; cv2.rectangle(p, (40, 40), (860, 1050), INK, 7); s = cairo.ImageSurface(cairo.FORMAT_RGB24, 900, 1260); c = cairo.Context(s); bf = np.ndarray((1260, 900, 4), np.uint8, s.get_data()); bf[..., :3] = p; s.mark_dirty(); c.select_font_face("Lilita One"); c.set_font_size(82); e = c.text_extents("THE OFFICIAL PHOTO"); c.move_to(450 - e.width / 2 - e.x_bearing, 1186); c.set_source_rgb(.11, .08, .10); c.show_text("THE OFFICIAL PHOTO"); s.flush(); p = np.dstack([bf[..., :3], np.full((1260, 900), 255, np.uint8)]); fl = cv2.addWeighted(bg, .45, np.full_like(bg, 255), .55, 0); put(fl, p, 1., 540, 900, 3., piv=(450, 630)); add("13", fl, "Blykstė. Krepšys Vale rankoje")
    img, base = room_(cv2.resize(ST[2][985:985 + 506, 445:445 + 900], (1280, 720))); put(img, pair(32, look=True), kh, 540, E + 4, piv=(540, 1131)); front(img, base, q); cam = (10, 540, 660); z = 1080 / cam[2]; c = lambda p: ((p[0] - cam[0]) * z, (p[1] - cam[1]) * z); add("14", bub(B.crop(img, *cam), "14", "Too green.", (*c(q(368, 540)), 125 * z), c(q(368, 620)), c(q(368, 650))), "Žiūri į krepšį savo rankoje")
    V.VX = 290; o, f, _ = V.easel(0, "pinch", (760, 1262), cain=None, film=V.skin); V.VX = 352; wig(o, 290 + 318 * 1.52, 398 + 100 * 1.52, .64); add("15", o, "Nuplėšia dažus → 1 kadras")
    return O


def bare(m, base, i, k):
    z, b, w = WG.parts(base, i); H, W_ = m.shape[:2]; r = lambda q: cv2.resize(q, (W_, H), interpolation=cv2.INTER_AREA); return np.where(r(z)[..., None] > 127, r(b), m)


def front(img, base, q):
    """the desk in front of them; the bag hangs from his hand on our side of it."""
    kh = .98 * KB; X, Y = q(214 - HD[0] * KB, 1036 - HD[1] * KB); img[E:] = base[E:]; lay = cv2.warpAffine(BAGC, np.float32([[kh, 0, X], [0, kh, Y]]), (W, HH), flags=cv2.INTER_AREA); lay[:E] = 0; a = lay[..., 3:] / 255.; img[:] = (img * (1 - a) + lay[..., :3] * a)


if __name__ == "__main__":
    O = board(); print("bubble gate:", B.FAULT); from PIL import Image, ImageDraw, ImageFont; import subprocess
    fp = subprocess.run(["fc-match", "-f", "%{file}", "DejaVu Sans:bold"], capture_output=True, text=True).stdout; F = ImageFont.truetype(fp, 25); G = ImageFont.truetype(fp, 17); w, h, n = 432, 768, 5; S = Image.new("RGB", (n * (w + 16) + 16, -(-len(O) // n) * (h + 86) + 10), "white"); d = ImageDraw.Draw(S)
    for i, (k, im, t) in enumerate(O): x, y = 16 + i % n * (w + 16), 10 + i // n * (h + 86); d.text((x, y), k, "black", font=F); S.paste(Image.fromarray(cv2.resize(im, (w, h), interpolation=cv2.INTER_AREA)[..., ::-1]), (x, y + 38))
    S.save("/tmp/Official Photo lenta.png")
