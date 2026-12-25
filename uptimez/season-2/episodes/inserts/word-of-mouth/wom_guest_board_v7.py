"""Be My Guest: what the studio's screen shows (Tomas, 25 Dec 06:21: he does not like it; top ideas).
    RW=/tmp/rw E02_CUT=... python3 wom_guest_board_v7.py -> /tmp/Be_My_Guest_ekranas.png"""
import sys; sys.argv = sys.argv[:1]
import cv2, cairo, numpy as np, wom_guest_board_v6 as B
from PIL import Image, ImageDraw
G, S, B1, C0, X, O = B.G, B.S, B.B1, B.C0, B.X, B.O; REF = B1.card("Today's guest:", "DON"); SH, SW = REF.shape[:2]; INK, CREAM, RED, TEAL = (.12, .07, .06), (.98, .95, .87), (.85, .14, .16), (.07, .42, .44)


def txt(c, t, x, y, s, col, left=False): c.select_font_face("Lilita One"); c.set_font_size(s); e = c.text_extents(t); c.move_to(x - (0 if left else e.width / 2 + e.x_bearing), y); c.set_source_rgb(*col); c.show_text(t)
def draw(im, fn):
    a = np.dstack([im, np.full(im.shape[:2], 255, np.uint8)]).copy(); s = cairo.ImageSurface.create_for_data(a, cairo.FORMAT_RGB24, SW, SH, SW * 4); c = cairo.Context(s); c.scale(SW / 1000., SW / 1000.); fn(c, SH * 1000. / SW); s.flush(); return a[..., :3].copy()


def feed(pose, code, z, cy):
    """the studio camera on Don: his own drawing, cut close. z: the width of the cut in his cell; cy: its middle."""
    G.don(pose, code); im = G.DYN["d"][0]; m = B1.cell(pose, *B1.MARK[pose][3:5]) if pose in B1.MARK else (520, 610); w = z; h = z * SH / SW; x, y = m[0] - w / 2, m[1] + cy - h / 2; M = np.float32([[SW / w, 0, -x * SW / w], [0, SW / w, -y * SW / w]]); q = cv2.warpAffine(im, M, (SW, SH), flags=cv2.INTER_CUBIC); a = q[..., 3:] / 255.; return (q[..., :3] * a + np.array([96, 62, 70]) * (1 - a)).astype(np.uint8)


def live(im, n="1 VIEWER"):
    def fn(c, H): B1.V.rr(c, 30, H - 112, 200, 82, 14); c.set_source_rgb(*RED); c.fill(); txt(c, "LIVE", 130, H - 52, 58, (1, 1, 1)); B1.V.rr(c, 250, H - 112, 330 if len(n) < 10 else 372, 82, 14); c.set_source_rgb(*INK); c.fill(); txt(c, n, 415 if len(n) < 10 else 436, H - 52, 54, (1, .86, .30))
    return draw(im, fn)


def sponsor():
    def fn(c, H): c.set_source_rgb(*CREAM); c.paint(); txt(c, "YOUR AD HERE", 500, H * .42, 128, TEAL); B1.V.rr(c, 250, H * .56, 500, 150, 22); c.set_source_rgb(*INK); c.fill(); txt(c, "$100 A WORD", 500, H * .56 + 100, 74, (1, .86, .30))
    return draw(np.zeros((SH, SW, 3), np.uint8), fn)


def found():
    def fn(c, H): c.set_source_rgb(1, 1, 1); c.paint(); txt(c, "FIND", 500, H * .30, 120, TEAL); B1.V.rr(c, 110, H * .40, 780, 116, 58); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke(); txt(c, "Don from UptimeZ", 500, H * .40 + 78, 60, INK); txt(c, "0 RESULTS", 500, H * .86, 104, RED)
    return draw(np.zeros((SH, SW, 3), np.uint8), fn)


if __name__ == "__main__":
    print(REF.shape); A1, A2 = feed("point", "", 330, -6), feed("point", "A", 330, -6); L = [("A. Dono burna iš arti", "„Word of Mouth“ tiesiogine prasme", A1, A2), ("B. Gyvas vaizdas ir „1 VIEWER“", "Vienintelis žiūrovas yra tėvas", live(feed("point", "", 760, -110)), live(feed("point", "A", 760, -110))), ("C. „0 RESULTS“", "Dono pačio FIND jo neranda", found(), found()), ("D. „YOUR AD HERE“", "Vale parduoda net savo sieną", sponsor(), sponsor())]
    w, h = 470, 836; g = Image.new("RGB", (4 * (w + 22) + 22, 2 * (h + 16) + 108), "white"); d = ImageDraw.Draw(g); f = O.N6.A.f
    for i, (a, b, s1, s2) in enumerate(L):
        G.don("calm", lean=-10); p = B.low("t%d" % i, B.hall(O.vale(*B.W1), s1, True), "Today's guest: Don from UptimeZ.", X.NEAR, 290, 1076, (290, 1300)); G.vale("vale"); G.don("point", "A"); q = C0.crop(G.meter(S.scene(X.PEOPLE(), s2), 300), 40, 470, 920); x = 22 + i * (w + 22)
        for k, z in enumerate((p, q)): g.paste(Image.fromarray(cv2.resize(z, (w, h), interpolation=cv2.INTER_AREA)[..., ::-1]), (x, 16 + k * (h + 16)))
        d.text((x, 2 * (h + 16) + 14), a, font=f(24), fill=(20, 20, 20)); d.text((x, 2 * (h + 16) + 52), b, font=f(20, False), fill=(90, 90, 90))
    g.save("/tmp/Be_My_Guest_ekranas.png")
