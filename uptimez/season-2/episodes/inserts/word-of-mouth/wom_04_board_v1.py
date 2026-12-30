"""Word of Mouth #4 "The Official Photo": the board with lines, v1 (Tomas 28 Dec 06:48 gave the last hand). Stills only.
    python3 wom_04_board_v1.py -> /tmp/ph4/*.png and /tmp/Official Photo lenta.png; the bubble gate runs on every line."""
import os, sys, math; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); sys.argv = ["x", os.environ.get("CLIP", "/tmp/g"), "x"]
import cv2, cairo, numpy as np
import wom_03_board_v1 as B, wom_03_props_v1 as K, wom_03_wig_v1 as WG
S2 = os.path.join(H, "..", "..", ".."); W4 = lambda *a: os.path.join(H, "wom04", *a); W, HH, E = 1080, 1920, 1439; INK = (20, 22, 30); OUT = "/tmp/ph4"; os.makedirs(OUT, exist_ok=True)
ST = [cv2.imread(W4("state%d.png" % k)) for k in range(3)]; B.eyes("vale", 9, 2, "vale_side")
SUIT = cv2.morphologyEx(np.uint8(cv2.absdiff(ST[0], ST[1]).max(2) > 25), cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
_q = cv2.cvtColor(ST[0], cv2.COLOR_BGR2HSV).astype(int); _q = np.uint8(((_q[..., 0] < 12) | (_q[..., 0] > 165)) & (_q[..., 1] > 120)); _q[:, 740:] = 0
def _clean():
    """no red or blue thread left at the painted suit's edge."""
    n = cv2.dilate(SUIT, np.ones((11, 11), np.uint8)) > 0
    for i in ST[1:]:
        h = cv2.cvtColor(i, cv2.COLOR_BGR2HSV).astype(int); red = ((h[..., 0] < 9) | (h[..., 0] > 168)) & (h[..., 1] > 95); blue = (h[..., 0] > 98) & (h[..., 0] < 122) & (h[..., 1] > 150); red[:, 866:] = False; m = n & (red | blue); i[m] = (np.minimum(i[m].min(1), 34)[:, None] + np.array([2, 0, 0])).clip(0, 255)
_clean(); RED = np.where((cv2.morphologyEx(_q, cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8)) > 0)[..., None], ST[1], ST[0])


def put(img, f, k, x, y, a=0., piv=(0, 0)):
    """BGRA f at scale k, its point piv lands on (x, y), turned a degrees."""
    M = cv2.getRotationMatrix2D((0, 0), a, k); p = M[:, :2] @ np.float64(piv); M[:, 2] = (x - p[0], y - p[1]); g = f.astype(np.float32); g[..., :3] *= g[..., 3:] / 255.
    if k < .7: r = cv2.GaussianBlur(g, (0, 0), .35 / k)
    else: r = g
    r = cv2.warpAffine(r, M, (img.shape[1], img.shape[0]), flags=cv2.INTER_CUBIC).clip(0, 255); q = r[..., 3:] / 255.; img[:] = (img * (1 - q) + r[..., :3]).clip(0, 255); return img


def nogrey(i, tol=14, seeds=None, close=0):
    h, w = i.shape[:2]; m = np.zeros((h + 2, w + 2), np.uint8)
    for s in seeds or ((8, 8), (w - 9, 8), (8, h - 9)): cv2.floodFill(i.copy(), m, s, 0, (tol,) * 3, (tol,) * 3, cv2.FLOODFILL_MASK_ONLY | cv2.FLOODFILL_FIXED_RANGE | (255 << 8))
    a = np.uint8(m[1:-1, 1:-1] == 0); n, l, st, _ = cv2.connectedComponentsWithStats(a); a = np.uint8(l == 1 + st[1:, 4].argmax()); return np.dstack([i, cv2.GaussianBlur(cv2.erode(a, np.ones((3, 3), np.uint8)) * 255, (3, 3), 0)])


# ---- the pieces
BACK = [(676, 1066), (694, 1068), (700, 1046), (730, 1026), (770, 1022), (800, 1021), (820, 1010), (850, 1006), (880, 1014), (898, 1036), (901, 1062), (890, 1084), (862, 1100), (848, 1099), (853, 1130), (856, 1146), (846, 1160), (852, 1190), (838, 1250), (824, 1260), (806, 1256), (806, 1270), (820, 1284), (872, 1304), (884, 1326), (910, 1398), (934, 1440), (1000, 1450), (1012, 1450), (1028, 1440), (1050, 1436), (1078, 1450), (1088, 1466), (1080, 1476), (1044, 1482), (1014, 1494), (1000, 1512), (900, 1513), (866, 1482), (864, 1545), (866, 1640), (560, 1640), (596, 1600), (594, 1500), (592, 1480), (616, 1368), (636, 1308), (660, 1292), (696, 1277), (722, 1246), (721, 1236), (700, 1200), (680, 1160), (668, 1120), (670, 1094)]
def back():
    m = np.zeros(ST[0].shape[:2], np.uint8); cv2.fillPoly(m, [np.int32(BACK)], 255); g = np.where(m > 0, cv2.GC_PR_FGD, cv2.GC_BGD).astype(np.uint8); m[cv2.dilate(m, np.ones((5, 5), np.uint8)) == 0] = 0
    return np.dstack([ST[0], cv2.GaussianBlur(m, (3, 3), 0)])[990:1520, 560:1110]
def hug(n):
    i = cv2.imread(W4("hug", "hug_%02d.png" % n))[:1133]; o = nogrey(i, 9, ((8, 8), (1070, 8), (8, 1100), (1070, 1100))); g = np.uint8(np.abs(i.astype(int) - i[8, 8].astype(int)).max(2) < 9); k, l, st, _ = cv2.connectedComponentsWithStats(g)
    m = np.isin(l, [q for q in range(1, k) if st[q, 4] > 120]); m = cv2.GaussianBlur(cv2.dilate(np.uint8(m), np.ones((3, 3), np.uint8)) * 255, (3, 3), 0); o[..., 3] = np.minimum(o[..., 3], 255 - m); return o
_h = cv2.imread(os.path.join(S2, "gemini-orders/s2-wom04/results/50c_1_picked.jpg")); _p = cv2.imread(os.path.join(S2, "gemini-orders/s2-wom04/results/50b_1_house_painter_only_cell4.jpg"))
def hand(n):
    """clean / black pressed / black / teal, and "pinch"."""
    s, (r, c) = (_p, (1, 1)) if n == "pinch" else (_h, divmod(n, 2)); z = s.shape[0] / 1932.; q = lambda v: int(v * z); i = s[q(8 + r * 966):q(954 + r * 966), q(8 + c * 966):q(954 + c * 966)]; i = cv2.resize(i, (946, 946), interpolation=cv2.INTER_AREA)
    return nogrey(i, 26, ((20, 20), (930, 20), (20, 930), (930, 930)))
_v = cv2.imread(os.path.join(S2, "characters/new_faces_library/bodies_v2/vale_01-08.jpg"))[6:718, 652:1284]
SHO = (232, 296); VX = 352
def vale_arm():
    """pose 2 of his library, his arm off (the joint on the shoulder is black on black), and the sleeve alone."""
    b = nogrey(_v, 16, ((160, 60), (620, 60), (60, 500), (620, 600), (120, 20))); b[:90, :90, 3] = 0; arm = b.copy(); arm[..., 3] = 0; arm[240:352, 100:246, 3] = b[240:352, 100:246, 3]; body = b.copy(); body[236:352, :214, 3] = 0; body[250:340, 210:216, :3] = (30, 22, 20); return body, arm


def inset(img, x, y, w, h, who):
    r = cv2.imread(W4("ruby_%s.png" % who), -1); c = np.full((h, w, 3), (52, 40, 176), np.uint8); cv2.rectangle(c, (0, 0), (w, h // 2), (64, 52, 196), -1); k = w / 640.; put(c, r, k, w / 2 + 4 * k, 40 * k, piv=(RX, 660)); img[y:y + h, x:x + w] = c; cv2.rectangle(img, (x, y), (x + w, y + h), (240, 244, 250), 10); cv2.rectangle(img, (x - 7, y - 7), (x + w + 7, y + h + 7), INK, 5); return k
_r = cv2.imread(W4("ruby_shut.png"), -1); RX = int(np.mean(np.where(_r[:, :, 3] > 60)[1][[0, -1]])); _x = np.where((_r[..., 3] > 60).any(0))[0]; RX = (int(_x[0]) + int(_x[-1])) // 2


def tall(k, who=None):
    """the photo as his TV shows it, close: 9:16; the election poster in it is under Ruby's window."""
    i = cv2.resize(ST[k][985:985 + int(1720 / 1.2), 250:1150], (1080, 1720), interpolation=cv2.INTER_CUBIC); o = np.zeros((HH, W, 3), np.uint8); o[150:1870] = i; o[:150] = (24, 18, 20); o[140:150] = (60, 52, 58); o[1870:] = (24, 18, 20); o[1870:1880] = (60, 52, 58)
    if who: inset(o, 9, 170, 374, 622, who)
    return o
def wide16(k, who=None):
    i = ST[k][965:965 + 815].copy()
    if who: inset(i, 96, 40, 360, 520, who)
    return cv2.resize(i, (1280, 720), interpolation=cv2.INTER_AREA)


def bub(img, name, text, head, mouth, chin, avoid=()): return B.bubble(img, name, text, tuple(v / 2 for v in head), tuple(v / 2 for v in mouth), tuple(v / 2 for v in chin), avoid)
def cain_at(img, i, x, k, hop=(0, 0), y=E):
    m, ln = K.cain(i, k); h0 = m.shape[0]; m = WG.hop(m, K.cain, i, k, *hop); p = m.shape[0] - h0; put(img, m, 1., x, y, piv=(154.5 * k, ln + p)); return lambda q: (x + (q[0] - 154.5) * k, y + (q[1] - 276) * k)


# ---- his studio, close to the TV: the photo, Vale beside it with his arm out, Cain at the desk
def easel(k, n, at, cain=4, up=False, film=None):
    """at = where the brush's tip is; he never looks at what he paints."""
    room = K.R.load(("podcast", 1)); o = room.copy(); wall = cv2.resize(room[790:1110, 240:850], (1920 * 610 // 320 // 1, 1920), interpolation=cv2.INTER_CUBIC)[:E, :1080]; o[:E] = wall
    Z = 1.42; X0, Y0 = 268 - 735 * Z, 250 - 1010 * Z; pic = ST[k] if not callable(k) else k(); t = cv2.warpAffine(pic, np.float32([[Z, 0, X0], [0, Z, Y0]]), (W, HH), flags=cv2.INTER_CUBIC); x1, y0, y1 = 905, 176, 1310
    cv2.rectangle(o, (-40, y0 - 34), (x1 + 34, y1 + 34), INK, -1); cv2.rectangle(o, (-40, y0 - 22), (x1 + 22, y1 + 22), (44, 36, 40), -1); o[y0:y1, :x1] = t[y0:y1, :x1]
    P = lambda q: (q[0] * Z + X0, q[1] * Z + Y0); at = P(at); body, arm = vale_arm(); kv = 1.52; vx, vy = VX, 398; S = (vx + SHO[0] * kv, vy + SHO[1] * kv); put(o, body, kv, vx, vy)
    h = hand(n); kh = .56; tipq = (290, 408) if n == "pinch" else (166, 536); wr = (640, 480); d = math.hypot(at[0] - S[0], at[1] - S[1]); v = np.float64([tipq[0] - 640, tipq[1] - 480]) * kh
    # the arm turns at the shoulder until the tip lies on its place; the sleeve is as long as the distance asks
    L = math.sqrt(max(1., d * d - v[1] ** 2)) + v[0]; a = math.degrees(math.atan2(S[1] - at[1], S[0] - at[0])) - math.degrees(math.atan2(-v[1], L - v[0])); u = np.float64([math.cos(math.radians(a)), math.sin(math.radians(a))]); wx, wy = S[0] - u[0] * L, S[1] - u[1] * L
    nrm = np.float64([-u[1], u[0]]); w0, w1 = 52, 62; q = [np.float64([wx, wy]) + u * 30 - nrm * w0, np.float64(S) - nrm * w1 + u * 14, np.float64(S) + nrm * w1 + u * 14, np.float64([wx, wy]) + u * 30 + nrm * w0]; q = np.int32([p * 16 for p in q])
    cv2.fillPoly(o, [q], (47, 42, 42), cv2.LINE_AA, 4); [cv2.line(o, tuple(q[i]), tuple(q[j]), (18, 24, 38), 10, cv2.LINE_AA, 4) for i, j in ((0, 1), (3, 2))]
    if film: film(o, at)
    hh = h.copy(); hh[:, 720:, 3] = 0; put(o, hh, kh, wx, wy, -a, piv=wr)
    C_ = None
    if cain and not up: cain_at(o, cain, 250, 2.5, y=E + 285)                               # he peeks over the desk
    o[E:] = room[E:]
    if cain and up: C_ = cain_at(o, cain, 262, 2.5)
    face = lambda x, y: (vx + x * kv, vy + y * kv); return o, ((*face(320, 170), 128 * kv), face(320, 246), face(322, 288)), C_


def skin(o, at):
    """the paint comes off as one film: the black suit with the scarf, hanging from his fingers."""
    d = cv2.morphologyEx(np.uint8(cv2.absdiff(ST[0], ST[2]).max(2) > 25), cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)); d[1650:] = 0; k, l, st, _ = cv2.connectedComponentsWithStats(d); d = np.uint8(l == 1 + st[1:, 4].argmax()); x0, y0, x1, y1 = 570, 1225, 1030, 1655; f = np.dstack([ST[2], cv2.GaussianBlur(d * 255, (3, 3), 0)])[y0:y1, x0:x1]; h, w = f.shape[:2]
    X, Y = np.meshgrid(np.arange(w, dtype=np.float32), np.arange(h, dtype=np.float32)); f = cv2.remap(f, X + 13 * np.sin(Y / 38.), Y + 9 * np.sin(X / 44.), cv2.INTER_CUBIC); e = np.pad(f, ((14, 14), (14, 14), (0, 0))); a = cv2.dilate(e[..., 3], np.ones((9, 9), np.uint8)); q = e[..., 3:] / 255.; e[..., :3] = e[..., :3] * q + np.float64([228, 236, 238]) * (1 - q); e[..., 3] = a
    put(o, e, 1.12, at[0] - 6, at[1] + 10, -42., piv=(745 - x0, 1246 - y0))


def board():
    O = []; add = lambda n, im, t: (O.append((n, im, t)), cv2.imwrite("%s/%s.png" % (OUT, n), im))
    RI = lambda x, y, w: ((x + w / 2, y + .50 * w, .30 * w), (x + w / 2 + RMO[0] * w, y + RMO[1] * w), (x + w / 2 + RMO[0] * w, y + (RMO[1] + .09) * w))
    add("1a", bub(tall(0, "open"), "1a", "This man took a bag of money. Who is he?", *RI(9, 170, 374)), "Nuotrauka Vale televizoriuje")
    img, base = B.room(wide16(0, "shut"), 10.); K.cells(img, "vale", 250, .84, None, base=base); k = 1.22; put(img, back(), k, 760, E + 6, piv=(735 - 560, 1506 - 990)); add("1b", B.crop(img, 110, 330, 890), "Ta pati poza. Ruby laukia")
    img, base = B.room(wide16(0, "shut"), 10.); K.cells(img, "vale_side", B.XV, B.KV, None, base=base); add("2", B.say(B.crop(img, *B.CAMV), "2", "Is that you?", "vale_side", B.XV, B.KV, B.CAMV, tag="vale"), "Pažiūri į nuotrauką, į Cain")
    img, base = B.room(wide16(0, "shut"), 10.); K.cells(img, "vale", 250, .84, None, base=base); D = cain_at(img, 3, 770, 2.05, (40, -9)); cam = (500, 760, 580); z = 1080 / cam[2]; m = lambda q: ((D(q)[0] - cam[0]) * z, (D(q)[1] - cam[1]) * z); add("3", bub(B.crop(img, *cam), "3", "My friend!", (*m((152, 118)), 60 * 2.05 * z), m((152, 153)), m((152, 172))), "Perukas pašoka: meluoja")
    half = lambda: RED
    o, f, _ = easel(half, 1, (716, 1370)); add("4a", bub(o, "4a", "Too red.", *f), "Tapo ir nežiūri")
    o, f, _ = easel(1, 2, (796, 1405)); add("4b", bub(o, "4b", "Too blue.", *f), "")
    o, f, C_ = easel(1, 2, (866, 1112), cain=4, up=True); add("5", bub(o, "5", "Not the hair!", (*C_((152, 118)), 60 * 2.5), C_((152, 153)), C_((152, 172))), "Teptukas sustoja prie plaukų")
    o, f, _ = easel(2, 3, (806, 1400), cain=2); add("6", bub(o, "6", "A scarf. Nobody wears a scarf.", *f), "Pats su tokiu pačiu")
    o = np.full((HH, W, 3), (52, 40, 176), np.uint8); cv2.rectangle(o, (0, 0), (W, 838), (40, 30, 140), -1); a = cv2.resize(ST[2][985:985 + 560, 545:545 + 446], (510, 640), interpolation=cv2.INTER_CUBIC); b = cv2.imread(W4("vale_on_air.png")); b = cv2.resize(b[:int(b.shape[1] * 640 / 510)], (510, 640), interpolation=cv2.INTER_AREA)
    for x, q in ((20, a), (550, b)): o[190:830, x:x + 510] = q; cv2.rectangle(o, (x, 190), (x + 510, 830), (240, 244, 250), 12); cv2.rectangle(o, (x - 8, 182), (x + 518, 838), INK, 5)
    KR = .87; r = cv2.imread(W4("ruby_open.png"), -1); put(o, r, KR, 540, 822, piv=(RX, 640)); add("7", bub(o, "7", "We found him!", (540, 822 + KR * 330, 180), (540 + RMO[0] * 640 * KR, 822 + KR * (RM[1] - 640)), (540 + RMO[0] * 640 * KR, 822 + KR * (RM[1] - 640) + 50)), "Eteris: tai Vale")
    TV7 = np.zeros((720, 1280, 3), np.uint8); TV7[:] = (40, 30, 140); TV7[97:624, 210:630] = cv2.resize(a, (420, 527), interpolation=cv2.INTER_AREA); TV7[97:624, 650:1070] = cv2.resize(b, (420, 527), interpolation=cv2.INTER_AREA)
    for n, hn, t in (("8a", 12, "My friend!"), ("8b", 16, None)):
        img, base = B.room(TV7, 10.); kh = .98; put(img, hug(hn), kh, 540, E + 4, piv=(540, 1131)); img[E:] = base[E:]; q = lambda x, y: (540 + (x - 540) * kh, E + 4 + (y - 1131) * kh); cam = (60, 440, 960); z = 1080 / cam[2]; c = lambda p: ((p[0] - cam[0]) * z, (p[1] - cam[1]) * z); im = B.crop(img, *cam)
        if t: im = bub(im, n, t, (*c(q(690, 560)), 130 * z), c(q(692, 640)), c(q(690, 742)))
        add(n, im, "Perukas ramus: pats tuo tiki" if t else "Suspaudžia. Vale nejuda")
    img, base = B.room(None, 10., False); bg = cv2.GaussianBlur(img, (0, 0), 14); p = np.full((1180, 900, 3), (244, 248, 250), np.uint8); q_ = np.zeros((930, 820, 3), np.uint8); q_[:, :410] = (150, 78, 40); q_[:, 410:] = (52, 44, 200); put(q_, hug(32), .94, 400, 930, piv=(585, 1131)); p[40:970, 40:860] = q_; cv2.rectangle(p, (40, 40), (860, 970), INK, 7)
    def cap(c): c.select_font_face("Lilita One"); c.set_font_size(82); e = c.text_extents("THE OFFICIAL PHOTO"); c.move_to(450 - e.width / 2 - e.x_bearing, 1106); c.set_source_rgb(.11, .08, .10); c.show_text("THE OFFICIAL PHOTO")
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, 900, 1180); c = cairo.Context(s); bf = np.ndarray((1180, 900, 4), np.uint8, s.get_data()); bf[..., :3] = p; s.mark_dirty(); cap(c); s.flush(); p = np.dstack([bf[..., :3], np.full((1180, 900), 255, np.uint8)]); fl = cv2.addWeighted(bg, .45, np.full_like(bg, 255), .55, 0); put(fl, p, 1., 540, 960, 3., piv=(450, 590)); add("9", fl, "Blykstė")
    o, f, _ = easel(0, "pinch", (872, 1300), cain=None, film=skin); add("10", o, "Nuplėšia dažus, vėl 1 kadras")
    return O


import wom_02_ruby  # noqa: her mouth's place in the picture
RM = (0., 0.); s_ = .945; RM = (654 + 1.25 * 0 - 545 + s_ * 463, -1305 + 1900 + s_ * 527); RMO = ((RM[0] - RX) / 640., (RM[1] - 660 + 40) / 640.)
if __name__ == "__main__":
    O = board(); print(B.FAULT); w, h = 432, 768; from PIL import Image, ImageDraw, ImageFont; import subprocess
    fp = subprocess.run(["fc-match", "-f", "%{file}", "DejaVu Sans:bold"], capture_output=True, text=True).stdout; F = ImageFont.truetype(fp, 25); G = ImageFont.truetype(fp, 20); n = 5; R_ = -(-len(O) // n); S = Image.new("RGB", (n * (w + 16) + 16, R_ * (h + 86) + 10), "white"); d = ImageDraw.Draw(S)
    for i, (k, im, t) in enumerate(O): x, y = 16 + i % n * (w + 16), 10 + i // n * (h + 86); d.text((x, y), k, "black", font=F); d.text((x + 54, y + 4), t, (70, 70, 70), font=G); S.paste(Image.fromarray(cv2.resize(im, (w, h), interpolation=cv2.INTER_AREA)[..., ::-1]), (x, y + 38))
    S.save("/tmp/Official Photo lenta.png")
