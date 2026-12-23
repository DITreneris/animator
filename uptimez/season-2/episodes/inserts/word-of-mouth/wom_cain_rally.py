"""The rally without a country (D104): Tomas's drawing 43_e, its national flags and scribbled signs painted over as the campaign's own blue-red cards.   python3 wom_cain_rally.py -> gemini_cain/43_e_rally_clean.jpg"""
import os, cv2, numpy as np
import wom_cain_ad_v2 as V
H = V.H; INK = V.INK; im = cv2.imread(os.path.join(H, "gemini_cain", "43_e_rally.jpg")); BL, RD = (.17, .33, .60), (.78, .20, .20)
for x0, y0, x1, y1 in ((690, 70, 862, 225), (958, 130, 1045, 232), (1590, 105, 1702, 215), (1698, 45, 1905, 200), (290, 20, 612, 200)):      # stars out of the bunting's blue ring
    r = im[y0:y1, x0:x1]; h = cv2.cvtColor(r, cv2.COLOR_BGR2HSV); b = ((h[..., 0] > 98) & (h[..., 0] < 125) & (h[..., 1] > 95)).astype(np.uint8); c = cv2.morphologyEx(b, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (23, 23))); g = r.max(2) > 95; m = cv2.dilate(((c > 0) & (b == 0) & g).astype(np.uint8), np.ones((3, 3), np.uint8)); q = cv2.inpaint(r, m * 255, 7, cv2.INPAINT_TELEA); q[m > 0] = np.median(r[b > 0], 0); im[y0:y1, x0:x1] = q


CARD = tuple(np.median(im[1012:1024, 1770:1870].reshape(-1, 3), 0)[::-1] / 255.)


def fn(c):
    def poly(P, fill, lw=4):
        c.move_to(*P[0]); [c.line_to(*p) for p in P[1:]]; c.close_path(); c.set_source_rgb(*fill)
        if lw:
            c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(lw); c.stroke()
        else:
            c.fill()

    def card(P, size=0, ang=0., at=None, lw=4, cut=None):
        """left half blue, right half red, as his suit."""
        (a, b, d, e) = P[:4] if cut is None else cut; tm = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2); bm = ((d[0] + e[0]) / 2, (d[1] + e[1]) / 2)
        c.save(); c.move_to(*P[0]); [c.line_to(*p) for p in P[1:]]; c.close_path(); c.clip(); poly([a, tm, bm, e], BL, 0); poly([tm, b, d, bm], RD, 0); c.restore(); c.move_to(*P[0]); [c.line_to(*p) for p in P[1:]]; c.close_path(); c.set_source_rgb(*INK); c.set_line_width(lw); c.stroke()
        if size:
            c.save(); c.translate(*at); c.rotate(ang); V.text(c, "YES.", 0, size * .36, size); c.restore()
    card([(752, 362), (822, 377), (813, 429), (748, 421)], lw=3)
    card([(993, 412), (1063, 419), (1060, 469), (991, 461)], 34, .08, (1027, 440), 3)
    card([(1512, 460), (1629, 444), (1636, 528), (1521, 542)], 52, -.12, (1575, 493))
    card([(1736, 312), (1750, 312), (1786, 502), (1742, 556), (1702, 502)], cut=[(1702, 300), (1786, 300), (1786, 560), (1702, 560)]); V.ell(c, 1743, 294, 21, 17, INK + (1,)); V.ell(c, 1743, 294, 17, 13, (.80, .60, .22, 1))
    card([(975, 821), (1083, 804), (1085, 838), (1064, 868), (1050, 893), (993, 899)], cut=[(975, 804), (1083, 804), (1083, 897), (975, 897)])
    card([(877, 116), (962, 126), (962, 396), (920, 357), (878, 392)], cut=[(877, 100), (962, 100), (962, 400), (877, 400)])
    poly([(1711, 868), (1882, 879), (1876, 930), (1862, 940), (1846, 1006), (1750, 998), (1731, 935)], CARD, 0); c.save(); c.translate(1801, 936); c.rotate(.07); V.text(c, "YES.", 0, 27, 74, (.78, .20, .20)); c.restore()


im = V.ink(im, fn); cv2.imwrite(os.path.join(H, "gemini_cain", "43_e_rally_clean.jpg"), im, [1, 93]); cv2.imwrite("/tmp/rw/ral.png", im[60:1240, 700:1960])
