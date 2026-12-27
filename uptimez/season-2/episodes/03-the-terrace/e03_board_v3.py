"""E03 The Terrace, board v3 (stills): the film in the look of Tomas's four paintings. Each shot is
  P  his picture (or his picture changed by us)   L  built by us from library cuts   O  waits for a Gemini order (what is shown is our work frame)
  python3 e03_board_v3.py [shot ...]   -> frames_v3/<shot>.png        python3 e03_board_v3.py sheet"""
import os, subprocess, sys
from e03_paint import *
OUT = "/home/claude/ag/out/e03"; FR = os.path.join(OUT, "frames_v3"); os.makedirs(FR, exist_ok=True); W3, WS = (396.5, 402, 2.15), (347, 371, 3.6)


def sleeve(c, x0, y0, x1, y1, w0, w1, cuff=True, col=None, lw=4.4, cl=34):
    """e03_board_v2.sleeve, soft: a slight bow and no corner."""
    L = math.hypot(x1 - x0, y1 - y0); n = (-(y1 - y0) / L, (x1 - x0) / L); m = ((x0 + x1) / 2 + n[0] * L * .05, (y0 + y1) / 2 + n[1] * L * .05); limb(c, ((x1, y1), m, (x0, y0)), w1 * 2, w0 + w1, w0 * 2.1, col or CHAR, 3)
    if cuff: d = ((m[0] - x0), (m[1] - y0)); q = math.hypot(*d); d = (d[0] / q, d[1] / q); k = (-d[1], d[0]); f = lambda t, h: (x0 + d[0] * t + k[0] * h, y0 + d[1] * t + k[1] * h); shape(c, [f(0, w0), f(cl, w0 * 1.08), f(cl, -w0 * 1.08), f(0, -w0)], (.985, .98, .97), 3)


B.sleeve = sleeve


def scene(cam, sof=None, rub=None, cli=None, props=None, front=None, arms=None, under=None):
    s = Shot(cam); c = s.paint()
    if sof is not None: sofia(c, **sof)
    if rub is not None: ruby_back(c, rub.get("right") is None, rub.get("left", 0) is None)
    if cli is not None: client_back(c)
    c.restore()
    if under: under(s)
    s.table(); c = s.paint()
    if props: props(c)
    if cli is not None: client(c, **cli)
    if rub is not None: ruby(c, **rub)
    if arms: arms(c)
    if front: front(c)
    c.restore(); return s


def out(s, name): s.save(os.path.join(FR, name + ".png")); return s
def contract(c, x=490, y=1114, a=0, z=.95, open_=True): prop(c, E.shadow, x + 25, y + 20, 26 * z, 6); prop(c, E.contract, x, y, z, a, .40 if open_ else .52, .8, open_)
def aside(c): contract(c, 25, 1165, -5, .74)                                      # where his finger leaves it: her side, clear of the wine
def spilled(c): w = c; w.save(); w.translate(540, 960); w.scale(6.6, 6.6); w.translate(-431, -388); E.ell(w, 374, 393, 13, 3.6); w.set_source_rgb(*E.WINE); w.fill_preserve(); E.ink(w, .8); E.shadow(w, 408, 401, 12, 2.6); E.glass(w, 396, 402, 1.05, 0, 80); w.restore()
CARD_ARM = ((512, 792), (490, 888), .85); REST_R = ((506, 812), (478, 915), "mirror")


def his(c, g=True):
    """what the opening left at his place: the wine soaked into the cloth, his empty glass standing in it."""
    P = [(842, 1096), (880, 1066), (925, 1072), (955, 1058), (975, 1066), (962, 1086), (950, 1102), (925, 1112), (890, 1126), (864, 1112)]; n = len(P); m = lambda a, b: ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2); c.new_path(); c.move_to(*m(P[-1], P[0]))
    for i in range(n): p0 = c.get_current_point(); a = P[i]; b = m(P[i], P[(i + 1) % n]); c.curve_to((p0[0] + 2 * a[0]) / 3, (p0[1] + 2 * a[1]) / 3, (b[0] + 2 * a[0]) / 3, (b[1] + 2 * a[1]) / 3, *b)
    c.close_path(); c.set_source_rgb(.36, .10, .27); c.fill()


def his_glass(c): glass(c, 765, 1140, 0)


# ---- the three at the table
def three(name, card=False, open_=True):
    def p(c):
        glass(c, -300, 1118); his(c)
        contract(c, open_=open_) if open_ else contract(c, 400, 1110, -7, .95, False)
        if card: prop(c, E.card, 503, 992, 1.05, 8, .72, .7)
    return out(scene(W3, dict(face=302, look=(1.1, .3)), dict(right=CARD_ARM), dict(), p, arms=lambda c: (his_glass(c), palm_hand(c, (-35, 965), (140, 1078)), glass(c, 19, 1058))), name)


def f2a(): return three("2a", False, False)
def f2b(): return three("2b")


def say(s, line, x, y, r, others=()):
    X, Y = s.px(x, y); c = s.c; print(line, speech.draw(s.k, line, (X / 2, Y / 2, r), mouth=(X / 2, Y / 2 + .55 * r), chin=(X / 2, Y / 2 + .93 * r), below=True, others=[(a / 2, b / 2, q) for a, b, q in others], avoid=[speech_gate.RAIL]))


def f3a(text=True):
    s = three("3a", True)
    if text: say(s, "I have a friend.", 286, 440, 128 * 2.15 / 3.3 / 2); out(s, "3a")
    return s


def thumb(c, x, y, a, z=1.0):
    c.save(); c.translate(x, y); c.rotate(a); c.scale(z, z); c.new_path(); c.move_to(-34, -13); c.curve_to(-8, -17, 22, -16, 27, -4); c.curve_to(29, 8, 14, 13, -34, 14); c.set_source_rgb(*rgb(C_["A"], 700, 985)); c.fill_preserve(); ink(c, 5.5); c.restore()


def f3c():
    def p(c): glass(c, 19, 1058); glass(c, -300, 1118); aside(c); his(c)
    def fr(c):
        piece(c, "paw", PAW_W, (645, 978), -.62); piece(c, "paw", PAW_W, (925, 986), .62, 1, -1); lay(c, C_["client"]); prop(c, E.card, 785, 905, 1.0, 0, 1, .8)
        thumb(c, 712, 925, -.25); c.save(); c.translate(1570, 0); c.scale(-1, 1); thumb(c, 712, 925, -.25); c.restore(); his_glass(c)
    return out(scene(W3, dict(face=361, look=(1.3, .3), arm=False), dict(right=REST_R), dict(eyes=(-.1, 1), paws=False), p, front=fr), "3c")


# ---- Sofia and Ruby (camera S)
def spoon_hand(c, e, w, z=.72):
    return sofia_arm(c, e, w, "W3_spoon", (262, 1170), z, 0.0, 0.0, (100, 880, 300, 283), flip=1, sh=SP(208, 545))


def f4():
    return out(scene(WS, dict(face=346, look=(1.2, .4)), dict(left=None), None, None, arms=lambda c: (spoon_hand(c, (-350, 935), (-232, 862), .66), nap_hand(c, (0, 925), (170, 900), .80), glass(c, 19, 1072), glass(c, -300, 1118))), "4")


def f7b(text=True):
    def p(c): glass(c, -300, 1118); spilled(c); aside(c)
    def a(c):
        palm_hand(c, (-105, 950), (30, 1012), .84); prop(c, E.napkin_soaked, 172, 988, 1.0, .9, 1)
    s = scene(WS, dict(face=310, look=(1.0, .7)), None, None, None, under=lambda s: (lambda c: (ruby_back(c), c.restore()))(s.paint())); c = s.paint(); p(c); ruby(c, left="none", right=None, stain=1); a(c); sk = rgb(C_["A"], 300, 450)
    limb(c, ((158, 648), (92, 785), (130, 885)), 76, 66, 46, sk); piece(c, "hand", HAND_W, (130, 885), .55, 1.0); watch(c, (92, 785), (130, 885), .74)
    c.save(); c.new_path(); [c.line_to(*q) for q in ((100, 560), (210, 560), (204, 678), (100, 666))]; c.close_path(); c.clip(); lay(c, C_["ruby"][0]); c.restore(); c.restore()
    out(s, "7b")
    if text: say(s, "How thoughtful.", 286, 440, 128 * 3.6 / 3.3 / 2, [(*s.px(SX - 5, SY + 20), 190 * 3.6 / 3.3 / 2)]); out(s, "7b")
    return s


def f8b():
    def p(c): glass(c, -300, 1118); spilled(c); aside(c)
    def a(c):
        limb(c, (SHO, (-112, 962), (38, 868)), 66, 62, 56, C_["suit"], round0=True); join(c); B.wring(c, 142, 796, 2.35, a=-34)
    return out(scene(WS, dict(face=310, look=(1.2, .6)), dict(stain=1), None, p, arms=a), "8b")


def crop(src, name, x, y, w):
    """a push-in on a picture: (x, y) its centre, w its width in px."""
    a = cv2.imread(os.path.join(FR, src + ".png")); h = w * 16 / 9; M = np.float32([[1080 / w, 0, 540 - x * 1080 / w], [0, 1080 / w, 960 - y * 1080 / w]]); cv2.imwrite(os.path.join(FR, name + ".png"), cv2.warpAffine(a, M, (1080, 1920), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE))


def f8a(): f8b(); crop("8b", "8a", 480, 800, 720)
def f7c(): f7b(False); crop("7b", "7c", 620, 900, 600); f7b()
def f3b(): f2b_src = three("_3b", True); os.remove(os.path.join(FR, "_3b.png")); f2b_src = push3b()


def push3b():
    def p(c): glass(c, 19, 1058); his(c); contract(c, 555, 1100, -3); prop(c, E.card, 503, 992, 1.05, 8, .72, .7)
    s = scene((425, 401, 4.0), None, dict(right=REST_R), dict(), p, front=lambda c: ([(c.move_to(755 + 4 * i, 1062 + 22 * i), c.line_to(800 + 4 * i, 1060 + 22 * i), c.set_source_rgba(1, 1, 1, .75), c.set_line_width(5), c.set_line_cap(1), c.stroke()) for i in range(3)])); return out(s, "3b")


# ---- Ruby alone, from his picture
class BS:
    """e03_board_v2's shot interface (540 units, the set's world) over the painted people, for its approved inserts 5a and 6b."""
    def __init__(s, cam, near=True): s.s = Shot(cam); s.cam = cam; s.c = s.s.c; s.k = s.s.k; s.o = {}; s.marks = []; s.s.world()
    def px(s, x, y): cx, cy, z = s.cam; return 270 + (x - cx) * z, 480 + (y - cy) * z
    def people(s, sof=None, rub=None, cli=None, table=True, duck=False):
        s.c.restore(); c = s.s.paint(); close = s.cam[2] > 6; ruby_back(c, True, close); c.restore(); s.s.table(); c = s.s.paint(); r = rub or {}; ruby(c, r.get("face") if r.get("face") != "onair" else None, r.get("look", (0, 0)), int(bool(r.get("blot"))), left=None if close else "rest", right=None)
        c.restore(); s.s.world(); return s
    def work(s, *a): pass
    def frame(s): s.c.restore(); return s
    def done(s, n): return out(s.s, n)


def with_bs(fn):
    k = B.Shot; B.Shot = BS
    try: return fn()
    finally: B.Shot = k


def f5a(): return with_bs(B.f5a)
def f6b(): return with_bs(B.f6b)


def f5b(name="5b", cam=(396, 372, 4.3)):
    s = scene(cam, None, dict(face="live_hit", right=REST_R), None, None); c = s.world(); E.shadow(c, 362, 400, 14, 3); E.glass(c, 356, 399, 1.15, .14, 58); c.translate(-2, 2); B.splash(c); c.restore(); return out(s, name)


def f5c():
    f5b("_tv", (396, 368, 3.6)); p = os.path.join(FR, "_tv.png"); subprocess.run([sys.executable, os.path.join(HERE, "e03_office_tv_v3.py"), p, os.path.join(FR, "5c.png")], check=True); os.remove(p)


# ---- LIVE on / off with the cameraman of A
def man(c, live=True):
    c.save(); c.scale(.5, .5)
    if live:
        g = cairo.RadialGradient(418, 1246, 40, 418, 1246, 260); g.add_color_stop_rgba(0, 1, .15, .12, .5); g.add_color_stop_rgba(1, 1, .15, .12, 0); c.set_source(g); c.arc(418, 1246, 260, 0, 7); c.fill()
    lay(c, C_["man" if live else "man_off"])
    if live: lay(c, C_["lamp"])
    else:
        c.new_path(); r = 18; x0, y0, x1, y1 = 283, 1201, 554, 1292
        for x, y, a in ((x1 - r, y0 + r, -90), (x1 - r, y1 - r, 0), (x0 + r, y1 - r, 90), (x0 + r, y0 + r, 180)): c.arc(x, y, r, math.radians(a), math.radians(a + 90))
        c.close_path(); c.set_source_rgb(.22, .21, .25); c.fill_preserve(); ink(c, 6); c.new_path(); c.arc(316, 1247, 14, 0, 7); c.set_source_rgb(.36, .34, .38); c.fill()
        c.select_font_face("Lilita One", 0, 0); c.set_font_size(72); c.move_to(369, 1273); c.set_source_rgb(.42, .40, .45); c.show_text("LIVE"); c.rectangle(261, 1369, 203, 146); c.set_source_rgb(.10, .11, .16); c.fill()
    c.restore()


def f6a():
    def p(c): his(c); glass(c, -300, 1118); spilled(c); aside(c)
    s = scene(W3, dict(face=360, look=(.5, 1.2)), dict(face="offair", look=(-.75, .75), stain=1), None, p, arms=lambda c: nap_hand(c, (-10, 935), (140, 925), .74), under=lambda s: (B.bent_client(s.world()), s.c.restore()))
    c = s.world(); B.bent_client(c, True); c.restore(); man(s.c, False); return out(s, "6a")


def f7a():
    def p(c): glass(c, -300, 1118); spilled(c); aside(c)
    s = scene((352, 385, 3.0), dict(face=302, look=(1.2, 0), arm=False), None, None, None, under=lambda s: (lambda c: (ruby_back(c), c.restore()))(s.paint())); c = s.paint(); p(c); ruby(c, left="none", stain=1); sk = rgb(C_["A"], 300, 450)
    prop(c, E.napkin_soaked, 318, 770, .95, .9, 1); limb(c, ((158, 648), (112, 815), (222, 790)), 76, 68, 46, sk); piece(c, "hand", HAND_W, (222, 790), -.42, .98); watch(c, (112, 815), (222, 790), .72); c.save(); c.rectangle(90, 560, 112, 112); c.clip(); lay(c, C_["ruby"][0]); c.restore(); c.restore(); man(s.c, True); return out(s, "7a")


# ---- his pictures with the dress stained: 9a, 9b
def stained(src, name, M, poly, fill):
    """the stain goes only onto dress-coloured pixels, so his outlines and arms stay his. M: A units -> this picture."""
    a = cv2.imread(os.path.join(G, src + ".png")); a = fill(a)
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1080, 1920); c = cairo.Context(s); c.transform(cairo.Matrix(*M)); soak_path(c); c.set_source_rgb(.45, .04, .19); c.fill_preserve(); ink(c, 5); c.move_to(252, 700); c.curve_to(246, 716, 248, 730, 256, 742); c.set_source_rgba(1, .72, .82, .45); c.set_line_width(9); c.set_line_cap(1); c.stroke(); s.flush(); q = np.ndarray((1920, 1080, 4), np.uint8, s.get_data())
    hsv = cv2.cvtColor(a, cv2.COLOR_BGR2HSV); d = ((hsv[..., 0] > 18) & (hsv[..., 0] < 32) & (hsv[..., 1] > 40) & (hsv[..., 2] > 130)).astype(np.uint8); P = np.zeros_like(d); cv2.fillPoly(P, [np.int32(poly)], 1)
    d = cv2.morphologyEx(d & P, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)); al = cv2.GaussianBlur(d.astype(np.float32), (0, 0), 1.2)[..., None] * (q[..., 3:] / 255.); o = (a * (1 - al) + q[..., :3] * al).astype(np.uint8)
    b = cv2.cvtColor(o, cv2.COLOR_BGR2BGRA).copy(); s = cairo.ImageSurface.create_for_data(b, cairo.FORMAT_RGB24, 1080, 1920); c = cairo.Context(s); z = M[0]; prop_at = lambda x, y, k: (c.save(), c.translate(x, y), c.scale(6.6 * k, 6.6 * k), E.shadow(c, 11, 0, 11, 2.4), E.glass(c, 0, 0, 1.05, 0, 78), c.restore()); prop_at(12 if src == "A" else -4, 1062 if src == "A" else 1385, z); 
    if src == "A": E.ell(c, 324, 1462, 13, 11); c.set_source_rgb(.45, .04, .19); c.fill()          # the dress on his monitor, too
    s.flush(); cv2.imwrite(os.path.join(FR, name + ".png"), b[..., :3])


def fill_A(a): bg = cv2.resize(C_["bg"], (1080, 1920), interpolation=cv2.INTER_AREA); a = a.copy(); a[842:1046, 0:84] = bg[842:1046, 0:84]; return a
def fill_B(a): a = a.copy(); a[1142:1374, 0:92] = np.repeat(a[1142:1374, 100:101], 92, 1); a[1112:1142, 0:92] = np.repeat(a[1112:1142, 92:93], 92, 1); return a
MB = (1.2, 0, 0, 1.22, -98, -3 - 0)


PA = [(209, 590), (364, 590), (384, 684), (404, 690), (414, 745), (398, 868), (240, 868), (214, 780)]; PB = [(142, 745), (333, 745), (354, 868), (374, 870), (400, 985), (372, 1128), (188, 1128), (148, 950)]
def f9a(): setup(); stained("B", "9a1", MB, PB, fill_B); stained("C_fixed", "9a2", MB, PB, fill_B)
def f9b(): setup(); stained("A", "9b", (1, 0, 0, 1, 0, 0), PA, fill_A)


ALL = {k[1:]: v for k, v in list(globals().items()) if k[0] == "f" and k[1:2].isdigit()}
if __name__ == "__main__":
    for n in sys.argv[1:] or ALL: ALL[n](); print(n)
