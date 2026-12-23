"""Word of Mouth #0 "Get me this client" (working title): the still board, six frames. python3 wom_00_board_v1.py -> board/wom_00_board_v1.png"""
import os, sys, cairo, cv2, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); S2 = os.path.dirname(os.path.dirname(os.path.dirname(H))); VD = os.path.join(S2, "location-pack", "vale"); sys.path[:0] = [VD, H]
import vale_people_v1 as P, vale_set_v2 as V, vale_sting_phone_v1 as PH, wom_board_v1 as B
from vale_people_v1 import surf, over
TV = cv2.imread(os.path.join(S2, "location-pack", "dentist", "tv", "tv_ruby_don.png")); CH = os.path.join(S2, "characters"); W, HH = 1080, 1920


def crop(im, x, y, w):
    h = int(w * 16 / 9); return cv2.resize(im[y:y + h, x:x + w], (W, HH), interpolation=cv2.INTER_CUBIC)


def plaster(img):
    b, s, c = surf()
    def bit(x, y, k, a):
        c.save(); c.translate(x, y); c.rotate(a); c.scale(k, k); c.move_to(-20, 4); [c.line_to(*p) for p in ((-9, -14), (10, -12), (21, 2), (8, 13), (-10, 12))]; c.close_path(); c.restore(); V.fs(c, (0.80, 0.77, 0.72), 4)
    for q in ((372, 1118, .8, .2), (408, 1098, .55, 1.1), (470, 1040, .7, .6), (520, 985, .5, 2.0), (556, 1048, .4, .3), (500, 1120, .35, 1.7)):
        bit(*q)
    for x, y in ((446, 1000), (536, 940), (585, 1010), (478, 1076)):
        c.arc(x, y, 4, 0, 7); c.set_source_rgb(.80, .77, .72); c.fill()
    s.flush(); return over(img, b)


def phone(mouth, shut=False):
    b = PH.patch(PH.body, PH.src[mouth], PH.MOUTH); b = PH.patch(b, PH.src["shut"], PH.EYES) if shut else b; P.who.cache_clear(); old = P.who
    P.who = lambda n: (b, PH.hand, PH.T) if n == "vale_phone" else old(n)
    im = P.scene("living", [("vale_phone", 300, .78)], TV, 1); P.who = old; return im


r17, r24 = (cv2.imread(os.path.join(CH, "ruby_library", "ruby_%s.png" % n)) for n in ("R17", "R24")); a = plaster(P.scene("living", [("vale_dust", 292, .78)], TV, 1))
F = [(a, "1 · 0:01  A piece of ceiling lands on him. Two fingers."), (crop(P.scene("living", [("vale", 292, .78)], TV, 1), 146, 60, 790), "2 · TV, Don: Want to be found?"), (crop(phone("open"), 0, 700, 640), "3 · Vale: Ruby. Get me this client."),
     (crop(r17, 40, 0, 1000), "4 · Ruby: The bald one?"), (crop(phone("mid", True), 0, 700, 640), "5 · Vale: The one who pays him."), (crop(r24, 40, 0, 1000), "6 · Ruby: Dinner it is.   (cut to E03)")]
if __name__ == "__main__":
    os.makedirs(os.path.join(H, "board"), exist_ok=True); T = []
    for im, cap in F:
        t = np.full((1040, 552, 3), 255, np.uint8); t[:960, 6:546] = cv2.resize(im, (540, 960), interpolation=cv2.INTER_AREA); s = cairo.ImageSurface(cairo.FORMAT_RGB24, 552, 80); c = cairo.Context(s); c.set_source_rgb(1, 1, 1); c.paint(); c.set_source_rgb(.1, .1, .12); c.select_font_face("DejaVu Sans", 0, 1); c.set_font_size(18 if len(cap) < 48 else 16.5); c.move_to(12, 44); c.show_text(cap); s.flush()
        t[960:] = np.ndarray((80, s.get_stride() // 4, 4), np.uint8, s.get_data())[:, :552, :3]; T.append(t)
    cv2.imwrite(os.path.join(H, "board", "wom_00_board_v1.png"), np.vstack([np.hstack(T[:3]), np.hstack(T[3:])]))
