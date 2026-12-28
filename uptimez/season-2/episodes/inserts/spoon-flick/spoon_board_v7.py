"""The spoon flick, the last scene again (Tomas 28 Dec 15:18, "how can I understand it if the film does not show it?"): one camera, no cut, everything seen: Father leaves the window, walks in, loads, flicks; the coffee leaves HIS spoon and lands on her.
  SOFIA_LIB3=<library_v3> python3 spoon_board_v7.py <out dir>"""
import os, sys; OUT = sys.argv[1]
import spoon_board_v6 as Z, cv2, numpy as np, math, cairo
from spoon_board_v6 import A, V, M, H, EN, INK, BROWN, S, drop, cup, O
CAM = (715, 364, 2.24); HX = [0, 0]          # HX: where his spoon's bowl is, on the set


def father(x=800, lips=None, swing=0.0, full=True, look=(-1.0, 0.0), step=0.0):
    """Father in the hall. swing: degrees his forearm turns about the elbow, + toward her, - back; full: coffee in the spoon; step: a walking bob"""
    def f(k):
        c = k.c; s = .60; q = dict(EN.DAD); feet = 500 - abs(step) * 3; EN.DAD.update(x=x, feet=feet, s=s); keep, EN.DC.RING_ON[0] = EN.DC.RING_ON[0], False; lid, EN.DC.FATHER_LID[0] = EN.DC.FATHER_LID[0], 10.3
        try:
            with M.GA.armless(): hx, hy = EN.DC.father(k, x, feet, s, look=look)["head"]
            if lips is not None: import iwry_mouths as IM; c.save(); c.translate(hx, hy + 16.4 * s / q["s"]); z = .37 * s / q["s"]; c.scale(z, z); IM.mouth(k, 0, 0, lips, EN.DC.SKIN_F, erase=(23, 11)); c.restore()
            EN.lay(k, (hx, hy), "hang", -.10 * step); c.save(); c.translate(2 * hx, 0); c.scale(-1, 1); G = M.GRIP; z = s / G["u"]; at = lambda p: (hx + (p[0] - G["head"][0]) * z, hy + 26 + (p[1] - G["head"][1]) * z); sh, el = (hx + 40 * s, hy + 57 * s), at((775, 720)); c.set_line_cap(1)
            for w, col in ((33, INK), (26, EN.DC.VELVET)): c.set_line_width(w * s); c.set_source_rgb(*col); c.move_to(*sh); c.line_to(*el); c.stroke()
            c.save(); c.translate(*el); c.rotate(math.radians(swing)); c.translate(-el[0], -el[1]); X, Y = at((672, 250)); steel = (.80, .81, .83)
            for w, col in ((4.6, INK), (2.4, steel)): c.set_line_width(w); c.set_source_rgb(*col); c.move_to(X, Y + 18); c.line_to(X, Y - 20); c.stroke()
            for r, sy, col in ((7.0, 1.4, steel), (5.0, 1.3, BROWN if full else (.66, .67, .70))): c.save(); c.translate(X, Y - 28); c.scale(1, sy); c.new_path(); c.arc(0, 0, r, 0, 7); c.restore(); c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(1.6 if r > 6 else .8); c.stroke()
            u, v = X - el[0], Y - 34 - el[1]; t = math.radians(swing); HX[:] = [2 * hx - (el[0] + u * math.cos(t) - v * math.sin(t)), el[1] + u * math.sin(t) + v * math.cos(t)]
            a = M.grip(); gx, gy = at(G["head"]); c.save(); c.translate(gx, gy); c.scale(z / 2, z / 2); c.set_source_surface(cairo.ImageSurface.create_for_data(a, cairo.FORMAT_ARGB32, a.shape[1], a.shape[0]), -G["head"][0] * 2, -G["head"][1] * 2); c.get_source().set_filter(cairo.FILTER_GOOD); c.paint(); c.restore(); EN.DC.ring(k, *at(G["ring"]), .5 * s); c.restore(); c.restore()
        finally: EN.DAD.update(q); EN.DC.RING_ON[0] = keep; EN.DC.FATHER_LID[0] = lid
    return f
CHEST = (652, 377)
def throw(u):
    """the coffee between his spoon and her blouse; u: 0 at the spoon, 1 on her"""
    def f(k):
        x0, y0 = HX
        for d, r, j in ((0, 5.4, 0), (.13, 4.2, -5), (.20, 3.0, 5), (.31, 4.6, 1), (.42, 2.6, -6), (.52, 3.4, 4), (.64, 2.2, -2)):
            t = u - d * .8
            if not 0 <= t <= 1: continue
            x, y = x0 + (CHEST[0] - x0) * t, y0 + (CHEST[1] - y0) * t - 22 * t * (1 - t) + j; drop(k, x, y, r, 180 + 25 * (1 - 2 * t) * -1)
    return f
def window(x, front):
    """he is still behind the glass, x: on his way out"""
    q = dict(M.GLASS_DAD); M.GLASS_DAD.update(x=x)
    try: return H(front, "JUDGE", CAM)
    finally: M.GLASS_DAD.clear(); M.GLASS_DAD.update(q)
OPEN = lambda front: V.room(CAM, front, None)
PROUD = S(25, "bliss", "heart")
TAIL = (M.S.to540((788, 292), CAM), *(int(v) for v in M.S.to540((728, 232), CAM)))
FR = [("ji patenkinta, Dad žiūri", lambda: window(716, [cup, PROUD])), ("Dad išeina iš lango", lambda: window(786, [cup, PROUD])), ("Dad įeina, šaukštelis pilnas kavos", lambda: OPEN([cup, PROUD, father(830, swing=-6, step=1)])),
      ("atsistoja šalia. Ji nemato", lambda: OPEN([cup, PROUD, father()])), ("užsimoja", lambda: OPEN([cup, PROUD, father(swing=-20)])), ("TĖKŠT: kava lekia nuo JO šaukštelio", lambda: OPEN([cup, PROUD, father(swing=36, full=False), throw(.66)])),
      ("pataiko jai į palaidinę", lambda: OPEN([cup, S(17, "hit", stain=.1), father(swing=42, full=False), throw(1.22)])), ("ji pažiūri į dėmę", lambda: OPEN([cup, S(25, "down", stain=.6), father(swing=16, full=False)])),
      ("ji žiūri į jį: tai TU", lambda: OPEN([cup, S(25, "murder", stain=1.0), father(full=False)])), ("Dad: tavo pačios žodžiai", lambda: M.side(OPEN([cup, S(25, "murder", stain=1.0), father(lips="A", full=False)]), "Too fake. Again.", *TAIL))]
if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True); L = len(FR)
    for i in range(1, L + 1): cv2.imwrite("%s/%d.png" % (OUT, i), FR[i - 1][1]())
    from PIL import Image, ImageDraw, ImageFont
    w, h, g, C = 480, 853, 48, 5; I = Image.new("RGB", (C * (w + 10) + 10, 2 * (h + g) + 10), "white"); D = ImageDraw.Draw(I); F = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 21)
    for i, (q, _) in enumerate(FR): x, y = 10 + i % C * (w + 10), 8 + i // C * (h + g); D.text((x, y), "%d. %s" % (i + 1, q), "black", F); I.paste(Image.open("%s/%d.png" % (OUT, i + 1)).resize((w, h), Image.LANCZOS), (x, y + g - 14))
    I.save(OUT + "/lenta.png")
