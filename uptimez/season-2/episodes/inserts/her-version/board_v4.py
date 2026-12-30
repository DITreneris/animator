"""Her Version, board v4 (stills): the spoon is out (Tomas 27 Dec), the first lie is the wine itself: "She attacked me!" / "She said oops."
TV close, truth wide; Ruby does not smile at home before "Good aim."; she drinks, lifts the glass to the TV, "Again."   python3 board_v4.py <out dir>"""
import sys
import board_v2 as B
from board_v2 import *
from e03_date_v5 import folder
SK, CR_, IK = (.965, .714, .545), (.957, .894, .784), (.13, .08, .06)
def draw(im, fn):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, im.shape[1], im.shape[0]); c = cairo.Context(s); c.set_line_join(1); c.set_line_cap(1); fn(c); s.flush(); a = np.ndarray((im.shape[0], im.shape[1], 4), np.uint8, s.get_data()).astype(np.float32); return (im * (1 - a[..., 3:] / 255) + a[..., :3]).clip(0, 255).astype(np.uint8)
def path(c, P, col=None, w=0, close=True, ink=IK):
    c.move_to(*P[0]); [c.line_to(*p) for p in P[1:]]; close and c.close_path()
    if col: c.set_source_rgb(*col); (c.fill_preserve if w else c.fill)()
    if w: c.set_source_rgb(*ink); c.set_line_width(w); c.stroke()
FIST = ((584, 716), (584, 560), (606, 552), (660, 585), (715, 625), (715, 800), (640, 800), (612, 742))
def glass(c, x, y, a, wine):
    """her glass of R15s; x, y = the middle of the stem"""
    c.save(); c.translate(x, y); c.rotate(a); G = (.80, .62, .28)
    c.rectangle(-6, -80, 12, 165); c.set_source_rgb(*G); c.fill_preserve(); c.set_source_rgb(*IK); c.set_line_width(5); c.stroke()
    c.save(); c.translate(0, 88); c.scale(1, .24); c.arc(0, 0, 58, 0, 7); c.restore(); c.set_source_rgb(*G); c.fill_preserve(); c.set_source_rgb(*IK); c.set_line_width(6); c.stroke()
    def bowl(): c.move_to(-60, -232); c.curve_to(-84, -140, -62, -84, 0, -78); c.curve_to(62, -84, 84, -140, 60, -232); c.close_path()
    bowl(); c.set_source_rgba(.96, .86, .76, .55); c.fill(); c.save(); bowl(); c.clip(); c.rotate(-a); c.rectangle(-300, wine, 600, 600); c.set_source_rgb(.46, .02, .11); c.fill(); c.restore()
    bowl(); c.set_source_rgb(*IK); c.set_line_width(11); c.stroke_preserve(); c.set_source_rgb(*G); c.set_line_width(5); c.stroke(); c.move_to(-46, -205); c.curve_to(-58, -160, -52, -120, -36, -104); c.set_source_rgba(1, 1, 1, .55); c.set_line_width(9); c.stroke(); c.restore()
@once
def arm14(kind):
    """R14, the painted sip: the red mug out, her wine glass in the same fist"""
    a = cv2.imread(LIB + "ruby_library/ruby_R14.png"); fist = np.zeros(a.shape[:2], np.uint8); cv2.fillPoly(fist, [np.int32(FIST)], 1); o = a.copy()
    sk = tuple(v / 255 for v in a[800, 470][::-1]); face = tuple(v / 255 for v in a[480, 420][::-1])
    def clean_(c):
        path(c, ((520, 560), (662, 552), (662, 735), (596, 735), (560, 700)), (.90, .82, .72))                          # studio behind the hand: cut away with the rest
        path(c, ((398, 640), (420, 690), (440, 735), (556, 742), (583, 668), (560, 600), (400, 540)), sk); path(c, ((583, 660), (612, 664)), None, 11, False)
        c.move_to(396, 520); c.line_to(396, 644); c.curve_to(470, 690, 590, 640, 652, 545); c.line_to(560, 505); c.close_path(); c.set_source_rgb(*face); c.fill(); c.move_to(392, 642); c.curve_to(470, 692, 590, 642, 656, 540); c.set_source_rgb(*IK); c.set_line_width(12); c.stroke()
        c.move_to(405, 728); c.curve_to(450, 768, 510, 764, 545, 728); c.set_source_rgb(.80, .55, .16); c.set_line_width(9); c.stroke()
    o = draw(o, clean_)
    if kind == "bare": return a if False else np.where(fist[..., None] > 0, a, o)
    if kind == "sip": o = draw(o, lambda c: glass(c, 628, 668, -.86, -140)); 
    else: o = draw(o, lambda c: glass(c, 640, 655, .10, -165))
    o[fist > 0] = a[fist > 0]; return o
_src = B.src; B.src = lambda n: arm14(n) if n in ("sip", "toast") else _src(n)
_ruby = B.ruby
@once
def ruby3(n):
    """the glass stands over her face's outline: the cut is made without it, then the glass is added"""
    if n != "toast": return _ruby(n)
    keep = B.src; B.src = lambda _: arm14("bare")
    try: m = _ruby("bare")[1]
    finally: B.src = keep
    a, b = arm14("toast")[:1300], arm14("bare")[:1300]; g = cv2.morphologyEx((np.abs(a.astype(int) - b).max(2) > 5).astype(np.uint8), cv2.MORPH_CLOSE, EL(25)); return a, np.maximum(m, cv2.GaussianBlur(np.float32(g), (0, 0), .8))
B.ruby = ruby3
# ---------------------------------------------------------------- the TV, closer
B.OLD["cry"] = (((362, 1100, 572, 1178),), B.OLD["cry"][1])
B.OLD["throw"] = (((222, 1088, 462, 1172),), (802, 992, 190, 4))
def zoom(name, d, w, x, y): a = clean(name, d); im = cam(a, w, x, y); im[:240] = a[:240]; return TV.K.live(im, True)
# ---------------------------------------------------------------- the truth without the spoon
def nospoon(im):
    J = tuple(v / 255 for v in im[965, 520][::-1]); S_ = tuple(v / 255 for v in im[1110, 340][::-1]); q = lambda x, y: (250 + x / 2, 800 + y / 2)
    def f(c):
        c.save(); c.translate(*q(392, 290)); c.rotate(.42); c.scale(1, 1.22); c.arc(0, 0, 39, 0, 7); c.restore(); c.set_source_rgb(*J); c.fill(); path(c, [q(*p) for p in ((318, 330), (380, 360), (330, 462), (268, 470), (262, 440))], J)
        path(c, [q(*p) for p in ((222, 575), (262, 470), (322, 455), (316, 520), (292, 572))], S_); path(c, [q(*p) for p in ((258, 472), (285, 455), (325, 452))], None, 6, False); path(c, [q(*p) for p in ((316, 500), (300, 560))], None, 5, False)
        path(c, [q(*p) for p in ((338, 168), (352, 250), (374, 340), (398, 408))], None, 6, False); path(c, [q(*p) for p in ((362, 372), (330, 450))], None, 6, False)
    return draw(im, f)
def oops(d=4):
    b = M.bubble; M.bubble = lambda im, *a, **k: b(nospoon(im), *a, **k)
    try: return F8.DRAW["8b"](d)
    finally: M.bubble = b
def studio3(n, text):
    a = _src(n); a = cv2.warpAffine(a, np.float32([[1, 0, 60], [0, 1, 215]]), (W, H), borderMode=cv2.BORDER_REPLICATE); a[:240] = clean("cry", 53)[:240]; return rtvcap.cap(TV.K.live(a, True), "", text)
B.XV, B.XR = 280, 628; B.FR, B.FV = (B.XR + 7, B.EDGE - 785 * B.KR), (B.XV, 1060)
HOME = (840, 452, 1030); R_, V_ = (620, 610, 1070), (620, 320, 1080)
def rem(img): B.cairo = cairo; B.remote(img)
def L(who, t, **k): k.setdefault("c", HOME); k.setdefault("extra", rem); return B.line(who, t, **k)
def back3():
    keep = B.clean; h = keep("hit", 4)
    B.clean = lambda n, d: np.roll(h, 640 - 545, 0)
    try: return B.back()
    finally: B.clean = keep
def show(fr, text, d=8, n="R24"):
    """Ruby tells it from the corner, low on the table so that she covers no face; her words beside her"""
    im = fr.copy(); x, y = 40, 1064; im[y - 10:y + 382, x - 10:x + 382] = (28, 14, 176); im[y:y + 372, x:x + 372] = host(n, d); w = rtvcap_w(text); dx = int(434 + w / 2 - 540); return np.roll(rtvcap.cap(np.roll(im, -dx, 1).copy(), "", text), dx, 1)
def rtvcap_w(text):
    import zonegate; b = zonegate.capbox("", text); return b[2] - b[0]
def attacked():
    """after the splash: Sofía shouts, Ruby dabs the wine off her own yellow dress; the take's old paper is wiped to the table's tone"""
    a = TV.DRAW["shout"](4); m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.int32([(118, 1411), (185, 1348), (448, 1474), (381, 1527)])], 1); m = cv2.dilate(m, EL(25)); t = np.median(a[:, 470:500], 1); f = a.copy(); f[:, :520] = cv2.GaussianBlur(t.astype(np.float32), (1, 41), 0)[:, None].astype(np.uint8); m = cv2.GaussianBlur(np.float32(m), (0, 0), 2)
    return show(mix(a, f, m), "She attacked me!")
BOARD = [("0:00 TV", lambda: clean("hit", 4)), ("0:01 NAMIE: Ruby ir Vale", lambda: L("ruby", "", rub="sip", c=(780, 455, 1060))), ("0:02 žiūri jos laidą", back3), ("0:03 TV", attacked),
 ("0:05 NAMIE", lambda: L("vale", "Did she?", vale="vale_open", rub="R11", w=(150, 52))), ("0:06 NAMIE", lambda: L("ruby", "She said oops.", rub="R12", talk_=8, w=(200, 78))),
 ("0:08 KAIP BUVO", lambda: e3("8", 2)), ("0:09 KAIP BUVO", oops), ("0:10 TV", lambda: show(zoom("cry", 25, 800, 645, 850), "I stayed calm.")), ("0:12 NAMIE", lambda: L("ruby", "I got her back.", rub="R11", talk_=8, w=(200, 78))),
 ("0:13 KAIP BUVO", lambda: cam(e3("13", 16), 800, 470, 800)), ("0:14 KAIP BUVO", lambda: cam(e3("14", 10), 760, 440, 760)), ("0:15 TV arti", lambda: show(zoom("cry", 53, 700, 725, 830), "He saved me.")), ("0:17 NAMIE", lambda: L("ruby", "He was signing papers.", rub="R12", talk_=8, w=(226, 78))),
 ("0:19 KAIP BUVO plačiau", lambda: e3("sign", 12)), ("0:21 NAMIE: TV nutildytas", lambda: L("vale", "Do you love him?", vale="vale_open", rub="R11", w=(200, 78), tv=.45)), ("0:23 po tylos", lambda: L("ruby", "The camera does.", rub="R13", talk_=8, c=R_, w=(212, 78), tv=.45)),
 ("0:25", lambda: L("vale", "And her?", vale="vale_open", rub="R11", c=V_, w=(150, 52), tv=.45)), ("0:27 pirma šypsena", lambda: L("ruby", "Good aim.", rub="R15s", c=R_, w=(160, 52), tv=.45)), ("0:28 gurkšnis, garsas vėl yra", lambda: L("ruby", "", vale="vale_press", rub="sip")),
 ("0:29 TV", forgive), ("0:31 taurė į TV", lambda: L("ruby", "Again.", vale="vale_press", rub="toast", talk_=8, w=(120, 52))), ("0:32 = 0:00 iš naujo", lambda: clean("hit", 4))]
if __name__ == "__main__":
    from PIL import Image, ImageDraw, ImageFont
    w, h, g, t = 480, 853, 22, 52; sh = Image.new("RGB", (8 * (w + g) + g, 3 * (h + t + g) + g), (28, 28, 34)); dr = ImageDraw.Draw(sh); ft = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 27)
    for i, (n, f) in enumerate(BOARD):
        im = f(); cv2.imwrite(OUTD + "/%02d.png" % i, im); x, y = g + i % 8 * (w + g), g + i // 8 * (h + t + g); dr.text((x + 2, y + 6), n, font=ft, fill=(255, 122, 122) if " TV" in n[:8] else (255, 214, 120) if "KAIP" in n else (235, 235, 235)); sh.paste(Image.fromarray(cv2.resize(im, (w, h), interpolation=cv2.INTER_AREA)[..., ::-1]), (x, y + t))
    sh.save(OUTD + "/Her_Version_kadrai_v4.png")
