"""Word of Mouth #3 "Crisis Management": the board with lines, v1 (Tomas, 27 Dec 14:41: "proceed": Vale's TV shows why Benny has a crisis).
    TOOTH=<Toothgate_1080.mp4> python3 wom_03_board_v1.py -> /tmp/crisis_lenta.png, single shots /tmp/cb/*.png. The bubble gate runs on every line; exit 1 on a fault."""
import re, os, sys, math, cairo, cv2, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H, os.path.join(H, "..", "..", "..", "..", "src")]
import wom_03_props_v1 as K, speech, speech_gate
from wom_03_props_v1 import P, R, V, C, W, HH, INK, PL, PLD, cv, path, shape, lump, crop
_o = open(os.path.join(H, "..", "..", "..", "ruby-tv", "01-otto", "film", "otto_props.py")).read(); _o = _o[_o.index("def dust("):]; exec(_o[:_o.index("\n\n\n")])      # only its dust: the module itself reads sys.argv when imported (lesson 317)
LF = K.LF
speech.series_look(); T0, KV, KB, XV, XB, E = 850, .84, .80, 285, 800, 1439; FAULT = []
P.CAST["benny_down"] = (P.CAST["benny_glad"][0], 2)
FACE = {"vale": ((512, 300, 160), (512, 424), (514, 455)), "vale_host": ((535, 300, 155), (540, 426), (540, 457)), "benny_glad": ((495, 445, 158), (495, 507), (495, 540)), "benny_dazed": ((494, 428, 158), (494, 518), (494, 548)), "benny_half": ((494, 590, 158), (494, 684), (494, 716))}


def eyes(who, dx, dy, name):
    """only the pupils move, on his own drawing."""
    b, h, T = P.who(who); b = b.copy(); o = b[..., :3].copy()
    for ex, ey in ((456, 326), (567, 323)):
        z = o[ey - 22:ey + 28, ex - 24:ex + 24]; m = np.uint8(z.max(2) < 60); n, l, st, ce = cv2.connectedComponentsWithStats(m); q = min(range(1, n), key=lambda i: np.hypot(*(ce[i] - [24, 24]))); p = np.uint8(l == q); z[cv2.dilate(p, np.ones((3, 3), np.uint8)) > 0] = (252, 252, 252); M = np.float32([[1, 0, dx], [0, 1, dy]]); z[cv2.warpAffine(p, M, (48, 50)) > 0] = (12, 12, 14)
    b[..., :3] = o; P_[name] = (b, h, T)


P_ = {}; _w = P.who; P.who = lambda n: P_[n] if n in P_ else _w(n)


def tooth(f, close=False):
    v = cv2.VideoCapture(os.environ.get("TOOTH", "/tmp/Toothgate_1080.mp4")); v.set(1, f); i = v.read()[1]; i = i[520:1127] if not close else i[600:1005, 180:900]; return cv2.resize(i, (1280, 720), interpolation=cv2.INTER_AREA)


def film(f): v = cv2.VideoCapture(os.environ.get("TOOTH", "/tmp/Toothgate_1080.mp4")); v.set(1, f); return v.read()[1]


DARK = np.full((360, 640, 3), (34, 26, 24), np.uint8)
def room(tv=None, deg=0., air=True):
    base = R.load(("podcast", 1)); img = P.s2_tv.on_plate(base.copy(), DARK if tv is None else K.number(tv) if isinstance(tv, str) else tv, hang=False, std=V.POD_TV); return K.sign(img, deg, air), base


def phone_flat(img, x, lit=False, y=1462):
    """a phone lying on the desk, as in his own pictures (phone_down/16)."""
    def f(c):
        if lit: V.glow(c, x, y - 6, 90, (.75, .9, 1.), .8)
        shape(c, [(x - 62, y - 12), (x + 58, y - 14), (x + 70, y + 10), (x - 74, y + 12)], (.85, .95, 1.) if lit else (.13, .13, .16), 6); shape(c, [(x - 74, y + 12), (x + 70, y + 10), (x + 70, y + 20), (x - 74, y + 22)], (.08, .08, .10), 5)
    return cv(img, f)


def pt(who, q, x, k, live=False):
    q = (LF.low if live == "low" else LF.point)(who, q) if live else q; return x + (q[0] - 512) * k, E - (P.who(who)[2] - q[1]) * k
def say(img, name, text, who, x, k, cam=None, face=None, tag="vale", avoid=(), others=()):
    """the line under the speaker's chin (rules-bubbles, row `below`), checked by the gate."""
    f = FACE[face or tag]; h, m, ch = f; z = 1080 / cam[2] if cam else 1; ox, oy = cam[:2] if cam else (0, 0); D = lambda q: tuple((a - o) * z / 2 for a, o in zip(pt(who, q, x, k), (ox, oy)))
    now, lo = (tuple((a - o) * z / 2 for a, o in zip(pt(who, ch, x, k, v), (ox, oy))) for v in (True, "low")); return bubble(img, name, text, (*D(h[:2]), h[2] * k * z / 2), D(m), (lo[0], lo[1] - 2) if LF.NOW[0] is not None else D(ch), avoid, now=now)


RAIL = (468, 380, 540, 860)
PIN = {}
def bubble(img, name, text, head, mouth, chin, avoid=(), others=(), now=None):
    avoid = tuple(avoid) + (RAIL,)
    a0 = np.dstack([img, np.full((HH, W), 255, np.uint8)]).copy(); s = cairo.ImageSurface.create_for_data(a0, cairo.FORMAT_ARGB32, W, HH); s.set_device_scale(2, 2); before = speech_gate.snapshot(s); c = cairo.Context(s); key = (name, text, round(chin[0]), round(chin[1]))
    if now is not None and key not in PIN: e = cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32, W // 2, HH // 2)); PIN[key] = speech.draw(e, text, head, mouth=mouth, chin=chin, below=True, others=others, avoid=avoid)[0]
    box, tip = speech.draw(c, text, head, mouth=mouth, chin=chin if now is None else now, below=True, others=others, avoid=avoid, pin=PIN.get(key) if now is not None else None); s.flush()
    if box is None: FAULT.append((name, "no place")); return img
    m = speech_gate.check(s, box, tip, [head], aim=tip, before=before, avoid=avoid); FAULT.extend((name, q) for q in m); return a0[..., :3].copy()


def two(tv, deg, vale, benny, wave=None, mic=1, phone=None, lit=None, air=True):
    img, base = room(tv, deg, air); K.cells(img, vale, XV, KV, wave, base=base)
    if benny: K.cells(img, benny, XB, KB, base=base)
    if mic == 1: P.lay(img, P.prop("mic"), 915, 1486, .36)
    if mic == 2: img = K.flat_mic(img, 905, 1500, .52)
    if phone: img = phone_flat(img, 556)
    if lit: img = phone_flat(img, 672, True)
    return img


def down(img, base):
    """his forehead on the desk: the big state 3, cut by hand because the cap is as grey as the ground."""
    g = cv2.resize(cv2.imread(P.CAST["benny_down"][0]), (2 * C, 2 * C), interpolation=cv2.INTER_AREA)[C:, :C].copy(); T = P.who("benny_glad")[2]; m = np.zeros((C + 2, C + 2), np.uint8)
    for q in ((8, 300), (1012, 300), (8, 800), (1012, 800)): cv2.floodFill(g.copy(), m, q, 0, (7,) * 3, (7,) * 3, cv2.FLOODFILL_MASK_ONLY | cv2.FLOODFILL_FIXED_RANGE | (255 << 8))
    a = np.uint8(m[1:-1, 1:-1] == 0); a[T - 4:] = 0; a[:, :9] = 0; a[:, -9:] = 0; n, l, st, _ = cv2.connectedComponentsWithStats(a); a = np.uint8(l == 1 + st[1:, 4].argmax()); b = np.dstack([g, cv2.GaussianBlur(cv2.erode(a, P.EL(3)) * 255, (3, 3), 0)])
    P_["down"] = (b, P.who("benny_glad")[1], T); return K.cells(img, "down", XB, KB, base=base)


def puff(img, L_, seed=1):
    """thrown dust as in Ruby TV 1 (otto_props.dust): flat fans to both sides, and shards."""
    g = np.random.default_rng(seed)
    def f(c):
        for x, y, r in L_:
            for sd in (-1, 1): dust(c, x + sd * r * .35, y, r / 190., sd, 1.)
            for _ in range(5): lump(c, x + g.uniform(-1.4, 1.4) * r, y - g.uniform(.3, 1.3) * r, g.uniform(.06, .13), g.uniform(0, 6))
    return cv(img, f)


def plop(img): return cv(img, lambda c: [(lump(c, x, y, k, a)) for x, y, k, a in ((330, 330, .16, .4), (800, 320, .13, 2), (300, 420, .09, 1), (850, 430, .10, 3))])


def hit(img, x, y, r=170):
    return cv(img, lambda c: [(c.new_path(), c.move_to(x + r * math.cos(a), y + r * .55 * math.sin(a)), c.line_to(x + (r + 60) * math.cos(a), y + (r + 60) * .55 * math.sin(a)), c.set_source_rgb(1, .86, .30), c.set_line_width(12), c.stroke()) for a in (-2.9, -2.5, -.64, -.24)])


def shadow(img):
    def f(c): g = cairo.LinearGradient(0, 300, 0, 1500); g.add_color_stop_rgba(0, .03, .02, .06, .72); g.add_color_stop_rgba(1, .03, .02, .06, .22); c.rectangle(0, 0, W, HH); c.set_source(g); c.fill()
    return cv(img, f)
def fallen(vale="vale", up=0, eyes_=None): return K.shot7b(vale, up)
CAM1, CAMV, CAMB = (30, 620, 540), (10, 690, 610), (520, 800, 560)
def cut(im, cam): return crop(im, *cam)


def call(state, who="vale_phone"):
    img, base = room(None, 0., False); K.cells(img, who, 300, KV, state, base=base); return cut(img, CAM1)


def flat(i, fly=False):
    img = K.shot9(i) if not fly else K.shot9(i, ((60, -140, .3), (330, -250, -.5), (690, -180, .6)), 4.)
    return img


def shut():
    b, h, T = P.who("vale_phone"); b = b.copy(); q = P.who("vale")[0]; b[392:470, 440:600, :3] = q[392:470, 440:600, :3]; P_["vale_phone_shut"] = (b, h, T)


from wom_03_times import AT                                                             # where each picture ends


def board():
    shut()
    eyes("vale", 9, 2, "vale_side"); eyes("vale", 7, 6, "vale_cap"); eyes("vale_phone_shut", 0, -9, "vale_phone_up"); O = []
    add = lambda n, im, t, s: (O.append((n, im, t, AT[n])), cv2.imwrite("/tmp/cb/%s.png" % n, im))
    v = lambda im, n, t, who="vale", cam=None, x=XV, tag="vale", k=KV: say(cut(im, cam) if cam else im, n, t, who, x, k, cam, tag=tag)
    add("1", call("thread", "vale_phone_shut"), "pirmas kadras", 0.3); add("1a", say(call("thread"), "1a", "Benny.", "vale_phone", 300, KV, CAM1), "plaukai juodi, byra dulkės", 1.03)
    import wom_03_open_v1 as OP, wom_03_guest_v1 as GU; GU.host()
    add("2a", OP.bite(5), "kąsnis, CRACK", 3.3); add("1b", say(call("thread"), "1b", "You have a crisis.", "vale_phone", 300, KV, CAM1), "", 2.5); add("2b", say(call("thread"), "2b", "Be on my show tonight.", "vale_phone", 300, KV, CAM1), "kvietimas", 4.85)
    add("2b1", cut(two("0", 0., "vale_dust", "benny_glad", phone=1, air=False), (12, 690, 640)), "vakaras: nusipurto dulkes", 0); add("2b2", v(two("0", 0., "vale_mid", "benny_glad", phone=1), "2b2", "Good evening."), "vakaras: laida", 0); add("2c", v(two("0", 0., "vale_mid", "benny_glad", phone=1), "2c", "Three tips for any business in crisis."), "laidos tema", 0)
    P_.setdefault("benny_hello", __import__("wom_03_hello_v1").figure()); add("2d", GU.take(.6, 9, "Say hello, Benny."), "Vale pristato, šviesa ant Benny", 0); add("2f1", GU.take(3., 0, None, "2f1", "Hello everybody!"), "Benny sveikinasi", 0); add("2g", v(two("0", 0., "vale_mid", "benny_glad", phone=1), "2g", "How did you help your client?"), "klausimas", 0); add("2f3", GU.close("2f3", "I gave him another bagel!"), "Benny atsako", 0)
    add("3a", v(two("1", 0., "vale_mid", "benny_glad", phone=1), "3a", "And what do we say, Benny?"), "telefonas padėtas", 6.6)
    add("3b", say(cut(two("1", 0., "vale", "benny_half", phone=1), CAMB), "3b", "I'm SO sorry!", "benny_half", XB, KB, CAMB, tag="benny_half"), "lenkiasi", 7.9)
    img, base = room("1", 10.); K.cells(img, "vale", XV, KV, None, base=base); img = down(img, base); img = phone_flat(img, 556); P.lay(img, P.prop("mic"), 915, 1486, .36); add("3c", hit(puff(img, ((800, 1440, 120),)), 800, 1400), "BUM! neonas nukrypsta", 8.4)
    add("5a", two("1", 10., "vale", "benny_dazed", phone=1), "mato lubas", 10.8)
    add("5b", cut(cv(hit(two("1", 10., "vale", "benny_dazed", phone=1, mic=2), 880, 1470, 120), lambda c: [lump(c, x, y, k, a) for x, y, k, a in ((800, 1392, .10, .4), (980, 1372, .12, 2), (950, 1330, .07, 1), (770, 1440, .07, 3))]), (590, 870, 440)), "BUM! mikrofonas suplotas", 11.3); add("5c", v(two("2", 10., "vale_mid", "benny_dazed", phone=1, mic=2), "5c", "It's only a ceiling, Benny."), "Vale nieko nemato", 12.8)
    add("6a", v(two("3", 10., "vale_mid", "benny_half", phone=1, mic=2), "6a", "And remember..."), "Benny vėl lenkiasi", 0)
    img, base = room("3", 10.); K.cells(img, "vale", XV, KV, None, base=base); img = down(img, base); img = phone_flat(img, 556); img = K.flat_mic(img, 905, 1500, .52); add("6b", hit(puff(img, ((800, 1440, 120),)), 800, 1400), "antras BUM!", 0)
    img = shadow(two("3", 10., "vale_mid", "benny_half", phone=1, mic=2)); add("6", v(K.cv(img, wall_crack), "6", "The crisis of today..."), "tamsu, lubos skyla", 0)
    add("7a", K.shot7a(), "lubos krinta", 15.1); add("7b", puff(K.shot7b("vale", 0, None), ((60, 1680, 120), (1020, 1660, 120))), "BAM! Vale nepaliestas", 15.9); add("7b2", K.shot7b("vale", 0, "clump"), "tyla ir PLOP!", 16.2)
    add("7c", v(K.shot7b("vale_mid"), "7c", "...is the joke of tomorrow."), "Vale nejuda", 17.8)
    add("8a", K.insert(), "po lubomis skambina Cain, krenta šimtinė", 19.75); add("8b", cut(K.shot7b("vale_phone_up", 0, "wave_call"), (20, 640, 600)), "pirmą kartą pažiūri į viršų", 20.2); add("8c", cut(K.shot7b("vale_phone_shut", 0, "wave_call"), MV), "ta pati vieta ir dydis kaip Cain", 20.5)
    CX, KC = 600, 2.25; D = lambda x, y: ((CX + (x - 154.5) * KC) / 2, (1438 + (y - 276) * KC) / 2); fc = (*D(152, 118), 118 / 2); cain = lambda im, n, t: bubble(im, n, t, fc, D(152, 153), D(152, 172))
    z = 1080. / MC[2]; m_ = lambda q: ((q[0] * 2 - MC[0]) * z / 2, (q[1] * 2 - MC[1]) * z / 2); add("9a", bubble(cut(flat(1), MC), "9a", "A friend of mine...", (*m_(fc[:2]), fc[2] * z), m_(D(152, 153)), m_(D(152, 172))), "banga tampa Cain plaukais", 21.8); add("9b", cain(flat(4), "9b", "...took a bag."), "kamera atsitraukia: krepšys", 22.9); VC = (20, 640, 600); s7 = K.shot7b("vale_phone", 0, "wave_call"); q = lambda n, t, VC=VC: say(cut(s7, VC), n, t, "vale_phone", XV, KV, VC)
    add("10a", q("10a", "Is he sorry?"), "", 23.9); add("10b", cain(flat(2), "10b", "No!"), "ta pati šypsena", 24.6); add("10c", q("10c", "Did anyone see him?", (32, 680, 550)), "", 26.0); add("10d", cain(flat(1), "10d", "Yes!"), "ta pati šypsena", 26.8)
    add("11a", q("11a", "Now he's sorry.", (45, 716, 500)), "", 28.2); add("11b", flat(12), "Cain lenkiasi", 28.4); add("11c", hit(flat(16, True), 600, 1400, 250), "BUM! portretas susiūbuoja", 28.8)
    img, base = room(None, 10., False); K.cells(img, "vale_phone_shut", 300, KV, "slide", base=base); img = K.slab(img, [(-60, 1492), (1060, 1470), (1130, 1530), (-130, 1552)], False, 58, 1., .6, .3, holes=[K.ring(330, 1512, 190, 13, 7)])[0]; add("12a", cut(img, CAM1), "nuslysta ir lubos, ir banga", 29.2); add("12b", call("thread", "vale_phone_shut"), "naujos dulkės = pirmas kadras", 29.5)
    return O


MV, MC = (0, 498, 800), (315, 600, 765)              # the match cut: in these two cameras Vale's wave and Cain's lie on each other (same width, same top); then the camera on Cain goes back to the whole room and finds the portrait and the bag


def wall_crack(c, u=0.):
    """the ceiling itself sags into the picture, split, with crumbs coming out of it (as a crack on the wall it read as lightning)."""
    lo = [(-20, 96), (110, 118), (230, 104), (340, 142), (470, 150), (560, 176), (650, 158), (770, 150), (880, 116), (990, 124), (1100, 92)]; dim = lambda q, k: [v * k for v in q]
    path(c, [(-20, -20), (1100, -20)] + [(x, y + 44) for x, y in lo[::-1]]); c.set_source_rgb(*dim(PLD, .55)); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(9); c.stroke()
    path(c, [(-20, -20), (1100, -20)] + lo[::-1]); c.set_source_rgb(*dim(PL, .78)); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    for q in (((560, 176), (530, 110), (590, 60), (560, -10)), ((530, 110), (420, 70), (330, 84), (230, 30)), ((590, 60), (720, 84), (840, 30))): c.new_path(); c.move_to(*q[0]); [c.line_to(*z) for z in q[1:]]; c.set_line_join(1); c.set_source_rgb(*INK); c.set_line_width(11); c.stroke()
    [lump(c, x, y - 60 + (y * 1.7 + 1100 * u) % 1500 if u else y, k, a + 4 * u) for x, y, k, a in ((590, 300, .15, .4), (740, 350, .11, 2), (330, 250, .10, 1), (930, 270, .13, 3), (520, 440, .08, 2))]


def capline(im):
    """the voice comes out from under the cap: the box over it in the empty wall, the tail on the cap."""
    a0 = np.dstack([im, np.full((HH, W), 255, np.uint8)]).copy(); s = cairo.ImageSurface.create_for_data(a0, cairo.FORMAT_ARGB32, W, HH); s.set_device_scale(2, 2); before = speech_gate.snapshot(s); k = speech.Ctx(cairo.Context(s), 0); rows, size, font, bw, bh = speech._metrics(k, "Still sorry!", False, 220)
    tip = (402, 628); box = (464 - bw, tip[1] - 15 - bh, 464, tip[1] - 15); speech._paint(k, box, tip, rows, size, font); s.flush(); FAULT.extend(("7d", q) for q in speech_gate.check(s, box, tip, [(142, 490, 67)], above=tip, before=before)); return a0[..., :3].copy()


if __name__ == "__main__":
    from PIL import Image, ImageDraw, ImageFont
    os.makedirs("/tmp/cb", exist_ok=True); O = board(); F = lambda z, b="-Bold": ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf" % b, z); N = 7; TW, TH = 324, 576; rows = -(-len(O) // N); S = Image.new("RGB", (N * (TW + 14) + 14, rows * (TH + 66) + 14), "white"); d = ImageDraw.Draw(S)
    for i, (n, im, t, s) in enumerate(O):
        x, y = 14 + i % N * (TW + 14), 14 + i // N * (TH + 66); S.paste(Image.fromarray(cv2.resize(im, (TW, TH), interpolation=cv2.INTER_AREA)[..., ::-1]), (x, y + 24)); d.text((x, y), n, fill=(190, 20, 40), font=F(18)); d.text((x + TW - 78, y + 1), "iki %s s" % str(s).replace(".", ","), fill=(120, 120, 120), font=F(14, "")); d.text((x, y + TH + 27), t, fill=(30, 26, 28), font=F(15, ""))
    S.save("/tmp/crisis_lenta.png"); import json; json.dump([(n, s) for n, _, _, s in O], open("/tmp/cb/times.json", "w")); print(len(O), "shots", S.size); [print("FAULT", *f) for f in FAULT]; sys.exit(bool(FAULT))
