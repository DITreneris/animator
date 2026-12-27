"""The guest (Tomas 27 Dec 15:41: "Vale from the side, then pull in close on Benny"): one take. Vale turns to him and gives him with an open palm, the light finds Benny, the camera goes in, the plate, his line.
    Vale: the open palm of 31b_A cell 4 with the turned head of 31b_B cell 2 (both Tomas's Gemini). python3 wom_03_guest_v1.py -> /tmp/op/g*.png"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.argv = ["x"]
import cv2, cairo, math, numpy as np, wom_03_board_v1 as B, wom_03_props_v1 as K
P, V, W, H = K.P, K.V, 1080, 1920; CB = (520, 832, 560)


def host():
    P.CAST["vale_turned"] = ("31b_vale_moves_B.jpg", 1); b, h, T = P.who("vale_welcome"); d = P.who("vale_turned")[0]; b = b.copy(); q = np.zeros(b.shape[:2], bool); q[:425, :705] = True; q[425:478, :640] = True; b[q] = d[q]; B.P_["vale_host"] = (b, h, T)


def spot(im, k=1., wide=False):
    """the room goes down by a third, a warm cone and an oval on the desk stay on Benny."""
    m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.int32([(540 if wide else 760, 0), (850, 0), (1060, 1470), (330 if wide else 560, 1470)])], 255); cv2.ellipse(m, (810, 1475), (255, 46), 0, 0, 360, 255, -1); m = cv2.GaussianBlur(m, (0, 0), 9)[..., None] / 255.; dark = im * (1 - .40 * k); lit = im * (1 + .05 * k) + np.float32([10, 26, 34]) * k * .7; return np.uint8(np.clip(dark * (1 - m) + lit * m, 0, 255))


def scene(k=1., dx=0, vale=True):
    """dx: he leans back out of the picture while the camera goes in; at the end only Benny is there."""
    img, base = B.room("0", 0.); K.cells(img, "benny_glad", B.XB, B.KB, base=base)
    if vale: K.cells(img, "vale_host", B.XV - dx, B.KV, None, base=base)
    P.lay(img, P.prop("mic"), 915, 1486, .36); img = B.phone_flat(img, 556); return spot(img, k) if k else img


def plate(im, u=1.):
    dy = 700 * (1 - u)
    def f(c):
        c.translate(0, dy); c.select_font_face("Lilita One"); V.rr(c, 270, 1172, 540, 84, 14); V.fs(c, (.86, .11, .14), 7); c.set_font_size(62); e = c.text_extents("SPECIAL GUEST"); c.move_to(540 - e.width / 2 - e.x_bearing, 1236); c.set_source_rgb(1, .95, .9); c.show_text("SPECIAL GUEST")
        for t, z, y, col in (("BENNY.", 140, 1376, (1, .97, .9)), ("FIRST CRISIS.", 84, 1462, (.93, .74, .36))): c.set_font_size(z); e = c.text_extents(t); c.move_to(540 - e.width / 2 - e.x_bearing, y); c.text_path(t); c.set_source_rgb(*K.INK); c.set_line_width(14); c.set_line_join(1); c.stroke_preserve(); c.set_source_rgb(*col); c.fill()
    return B.cv(im, f)


def push(im, u): return B.cut(im, tuple(int(round(a * (1 - u) + b * u)) for a, b in zip((0, 0, 1080), CB)))


def line(im, name, text, CB=CB):
    h, m, ch = B.FACE["benny_glad"]; z = 1080 / CB[2]; D = lambda q: tuple((a - o) * z / 2 for a, o in zip(B.pt("benny_glad", q, B.XB, B.KB), CB[:2])); c = D(ch); n, lo = (tuple((a - o) * z / 2 for a, o in zip(B.pt("benny_glad", ch, B.XB, B.KB, v), CB[:2])) for v in (True, "low")); c = (lo[0], lo[1] - 2); return B.bubble(im, name, text, (*D(h[:2]), h[2] * B.KB * z / 2), D(m), (c[0], c[1] + LOW), now=(n[0], n[1] + LOW))


LOW = 14; sm = lambda u: (lambda q: q * q * (3 - 2 * q))(min(1., max(0., u))); _s = {}
CW, UP = (380, 690, 700), .22                                                           # the camera on his greeting: room for the raised hand; UP: when his arm starts, after the camera
def take(t, go, ask=None, name=None, text=None):
    """t seconds from the cut. the light is on Benny from the first frame (his first picture in the studio), Vale says "Say hello, Benny." (ask: his bubble is on); go: the camera goes in, Benny's arm flies up and waves, 0.45 later the plate; name, text: his line over the plate."""
    k = 1.; u = sm((t - go) / .55); q = t - go - UP; hello = q >= 0
    if hello: import wom_03_hello_v1 as H; a = 36 * (1 - sm(q / .26)) - 4 + (9 * math.sin(2 * math.pi * 2.3 * (q - .26)) if q > .26 else 0.) - 3 * sm((q - .26) / .2); b, h, T = B.P_["benny_hello"]; w = H.wave(b, a); B.P_["benny_wave"] = (w, np.zeros_like(w), T)
    img, base = B.room("0", 0.); K.cells(img, "benny_wave" if hello else "benny_glad", B.XB - (H.PAD * B.KB if hello else 0), B.KB, base=base)
    if u < 1: K.cells(img, "vale_host", B.XV - int(560 * sm(u / .75)), B.KV, None, base=base)
    P.lay(img, P.prop("mic"), 915, 1486, .36); im = spot(B.phone_flat(img, 556), k, hello) if k else B.phone_flat(img, 556)
    im = B.say(im, "2d", ask, "vale", B.XV, B.KV, tag="vale_host") if ask else im; im = B.cut(im, tuple(int(round(a * (1 - u) + b * u)) for a, b in zip((0, 0, 1080), CW))); q = min(1., max(0., (t - go - .45) / .17)); q = 1 - (1 - q) ** 3
    im = line(im, name, text, CW) if text else im; return plate(im, q) if q > 0 else im


def close(name, text):
    """his answer, right on the question: the camera is already on him."""
    im = push(scene(0., 0, False), 1.); return line(im, name, text) if text else im
