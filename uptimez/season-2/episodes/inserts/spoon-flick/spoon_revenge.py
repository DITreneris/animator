"""The revenge (Tomas 28 Dec 16:18: "the best gag would be if Sofía threw coffee back at the old man, and he said something"): she uses the trick she has rehearsed all film.
  python3 spoon_revenge.py <work dir> <board.png>"""
import sys, os; OUT, PNG = (sys.argv + ["/tmp/sp/rv", None])[1:3] if __name__ == "__main__" else ("/tmp/sp/rv", None); sys.argv = ["x", OUT, OUT + "/_.mp4"]; os.makedirs(OUT, exist_ok=True)
import spoon_film_v3 as F, numpy as np, cv2, cairo, math; from spoon_film_v3 import M, V, SA, O, DC_, DP, cup, cup_front, drop, CAM, NEAR, X0, Y
B, INK = (.33, .20, .10), V.INK; TWO = (706, 354, 2.26); U = 1.5 / 5.9
SA.FACES["idea"] = dict(eye=(44, .22, -.80, .55, 14), brow=((-50, -54, 2), (-78, -72, 9)), mouth=("smirk", 40, 1))          # she remembers her cup
SA.FACES["aim"] = dict(eye=(44, .30, -1.0, .12, 13), brow=((-40, -66, -2),) * 2, mouth=("smirk", 46, 1))                     # drawn turned over: she looks at him
SA.FACES["aim2"] = dict(eye=(42, .46, -.80, .3, 14), brow=((-46, -56, 4), (-66, -76, 10)), mouth=("line", 26, 0))
def turned(key):
    """she turns to him: her own picture turned over"""
    q = ("turn",) + key
    if q not in O._C: O._C[q] = np.ascontiguousarray(cv2.warpAffine(O._C[key], np.float32([[-1, 0, 1380], [0, 1, 0]]), (1400, 1920)))
    return q
def rig(pose):
    """Father with the empty cup at his lips, in the clip's own frame"""
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 720, 1280); c = cairo.Context(s); c.scale(1 / 1.5, 1 / 1.5); c.translate(624, 1650); c.scale(-5.9, 5.9); DP.cup_dad(0, 0, .60, pose, look=(.9, .1))(M.P.kit.Ctx(c, 0)); s.flush(); a = np.ndarray((1280, 720, 4), np.uint8, s.get_data()).copy(); a[a[..., 3] < 150] = 0; return a
def wet(a, u=1.0, nose=None, over=None):
    """coffee in his face: over the brow, nose and cheeks, his eyes and mouth stay; u: how far it has run; nose: the drop that hangs there, 0..1"""
    a = np.ascontiguousarray(a.copy()); clean = a.copy(); s = cairo.ImageSurface.create_for_data(a, cairo.FORMAT_ARGB32, 720, 1280); c = cairo.Context(s); c.set_line_cap(1); c.set_line_join(1)
    def blot(cx, cy, R, sy=.9):
        P = [(cx + r * math.cos(t), cy + r * math.sin(t) * sy) for t, r in ((2 * math.pi * i / len(R), r) for i, r in enumerate(R))]; mid = lambda p, q: ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2); c.move_to(*mid(P[-1], P[0]))
        for i in range(len(P)): (x0, y0), (x1, y1), (x2, y2) = c.get_current_point(), P[i], mid(P[i], P[(i + 1) % len(P)]); c.curve_to(x0 + (x1 - x0) * .8, y0 + (y1 - y0) * .8, x2 + (x1 - x2) * .8, y2 + (y1 - y2) * .8, x2, y2)
        c.set_source_rgb(*B); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4.5); c.stroke()
    def run(*rows):
        for x, y, l, w in rows: l *= u; [(c.set_source_rgb(*col), c.set_line_width(w_), c.move_to(x, y - q), c.line_to(x, y + l), c.stroke()) for col, w_, q in ((INK, w + 7, 0), (B, w, 14))]
    blot(368, 382, (84, 52, 66, 44, 70, 50, 58, 44, 72, 50, 78, 46, 70, 54, 84, 50)); run((336, 430, 58, 10), (356, 436, 34, 8), (420, 425, 14, 8))          # his near cheek, eye and brow, not a mask over the whole face
    for x, y, r in ((330, 296, 7), (470, 330, 8), (496, 408, 6), (454, 440, 6), (405, 300, 6), (366, 258, 6)): c.new_path(); c.arc(x, y, r, 0, 7); c.set_source_rgb(*B); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(3.5); c.stroke()
    s.flush(); m = np.zeros((1280, 720), np.uint8)
    for x in (360, 440): cv2.ellipse(m, (x, 405), (33, 19), 0, 0, 360, 255, -1, cv2.LINE_AA)
    cv2.rectangle(m, (374, 448), (462, 478), 255, -1); m = m if over is None else np.maximum(m, over); g = cv2.GaussianBlur(m, (0, 0), 1.2)[..., None] / 255.; a[:] = (a * (1 - g) + clean * g).astype(np.uint8)
    if nose is not None: x, y, r = 338, 490 + 34 * nose, 8 + 3 * nose; c = cairo.Context(s); c.move_to(x, y - 2.2 * r); c.curve_to(x + r * .3, y - r, x + r, y - r * .4, x + r, y + r * .2); c.curve_to(x + r, y + r * 1.5, x - r, y + r * 1.5, x - r, y + r * .2); c.curve_to(x - r, y - r * .4, x - r * .3, y - r, x, y - 2.2 * r); c.set_source_rgb(*B); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke(); s.flush()
    return a
def sips():
    a, h = rig("sip"), rig("hold"); d = (np.abs(a.astype(int) - h).max(2) > 12).astype(np.uint8) * 255; d[:415] = 0; d[720:] = 0; return wet(a, 1, over=cv2.morphologyEx(d, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)))
def dad(a, X=X0, lean=0.0):
    def f(k): c = k.c; c.save(); c.translate(X - 16, 500); c.rotate(math.radians(lean)); c.translate(-(X - 16), -500); c.translate(X - 720 / 5.9, 500 - 1650 / 5.9); c.scale(U, U); c.set_source_surface(cairo.ImageSurface.create_for_data(np.ascontiguousarray(a), cairo.FORMAT_ARGB32, 720, 1280)); c.get_source().set_filter(cairo.FILTER_GOOD); c.paint(); c.restore()
    return f
def shot(cam, a, key, spoon=True, over=False, air=0.0, extra=(), dip=False, lean=0.0):
    her = lambda k: O.lay(k, key, air); him = dad(a, lean=lean); return V.room(cam, [cup] + ([F.spoon_in, cup_front] if spoon else []) + ([him, her] if over else [her, him]) + ([cup_front] if dip else []) + list(extra), None)
def says_dad(im, t, cam): return M.side(im, t, M.S.to540((760, 291), cam), *(int(v) for v in M.S.to540((712, 228), cam)))
S = lambda pose, face, hand=None, left=None, mouth=None: SA.act(pose, face, hand, None, 1.0, 0.0, mouth, left); D = lambda n, l=None: DC_.lipped(n, l)
SHOTS = [("0:15.9", "jis atsiprašė. Ji prisimena savo puodelį", lambda: shot(CAM, D(128), S(25, "idea", left="down"))),
         ("0:16.4", "šaukštelis dar puodelyje", lambda: shot(CAM, D(128), S(32, "idea"), spoon=False, dip=True)),
         ("0:16.9", "atsisuka į jį, užsimoja", lambda: shot(TWO, D(128), turned(S(5, "aim")), spoon=False, over=True)),
         ("0:17.1", "TĖKŠT", lambda: shot(TWO, wet(D(128), .2), turned(S(4, "aim")), spoon=False, over=True, lean=3, extra=[lambda k: [drop(k, *q) for q in ((752, 322, 5, 200), (744, 306, 3.4, 230), (772, 300, 3, 280), (786, 312, 3.2, 330), (738, 338, 3, 190), (790, 338, 2.6, 10))]])),
         ("0:17.6", "vaidina tą patį, ką repetavo", lambda: V.says(shot(CAM, wet(D(128), .7, .2), S(25, "plead", "heart", mouth=("frown_open", 26, 23)), spoon=False), CAM, "I'm so sorry!", 0)),
         ("0:19.0", "jo veidas nejuda. Gurkšteli iš tuščio", lambda: shot(CAM, sips(), S(25, "leak", "heart"), spoon=False)),
         ("0:19.6", "jos žodžiais iš pradžios", lambda: says_dad(shot(CAM, wet(D(128, "E"), 1, .7), S(25, "flat", "heart"), spoon=False), "Too fake. Again.", CAM)),
         ("0:20.9", "ji vėl semia: pirmas filmo kadras", lambda: F.picture(("her", NEAR, "open", 32, ())))]
if __name__ == "__main__":
    import PIL.Image as I, PIL.ImageDraw as ID, PIL.ImageFont as IF; W, H = 540, 960; sh = I.new("RGB", (4 * (W + 16) + 16, 2 * (H + 74) + 16), (250, 250, 248)); d = ID.Draw(sh); f = IF.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 21)
    for i, (t, n, fn) in enumerate(SHOTS): im = fn(); cv2.imwrite(OUT + "/r%d.png" % (i + 1), im); x, y = 16 + i % 4 * (W + 16), 16 + i // 4 * (H + 74); d.text((x, y + 4), "%d  %s" % (i + 1, t), fill=(190, 40, 40), font=f); d.text((x, y + 30), n, fill=(30, 30, 30), font=f); sh.paste(I.fromarray(im[..., ::-1]).resize((W, H), I.LANCZOS), (x, y + 60))
    sh.save(PNG)
