"""Work frame for the gag "The hand" (Tomas, 23 Dec 16:28): where every arm goes, on the ad's own table. Gemini redraws it; Runway goes from cain_table_start.png to that drawing.   RW=/tmp/rw python3 cain_hand_frame.py"""
import os, cv2, numpy as np
import wom_cain_ad_v3 as A
O = os.path.join(A.V.H, "..", "..", "..", "gemini-orders", "s2-wom04"); os.makedirs(O, exist_ok=True); INK = A.INK; SK, SK2, SUZ = (.93, .71, .54), (.60, .40, .28), (.73, .47, .30)


def arm(c, P, w0, w1, col, cuff=None):
    """a sleeve along P (three points), w0 at the shoulder, w1 at the wrist."""
    a, b, d = [np.array(p, float) for p in P]; t = np.linspace(0, 1, 40)[:, None]; q = (1 - t) ** 2 * a + 2 * t * (1 - t) * b + t ** 2 * d; g = np.gradient(q, axis=0); n = np.stack([-g[:, 1], g[:, 0]], 1) / np.linalg.norm(g, axis=1)[:, None]; w = (w0 + (w1 - w0) * t) / 2; e = np.vstack([q + n * w, (q - n * w)[::-1]]); c.move_to(*e[0]); [c.line_to(*p) for p in e[1:]]; c.close_path(); c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    if cuff:
        p, m = q[-1], n[-1]; c.move_to(*(p + m * w[-1])); c.line_to(*(p - m * w[-1])); c.set_source_rgb(*INK); c.set_line_width(20); c.stroke(); c.move_to(*(p + m * w[-1] * .9)); c.line_to(*(p - m * w[-1] * .9)); c.set_source_rgb(*cuff); c.set_line_width(13); c.stroke()


def hand(c, x, y, deg, col, s=1., thumb=1, open_=False):
    """a plain hand: palm, four fingers, a thumb; deg = where the fingers point."""
    c.save(); c.translate(x, y); c.rotate(np.radians(deg)); c.scale(s, s * thumb)
    def blob(fn):
        fn(); c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
    def finger(y0, L, a):
        c.save(); c.translate(24, y0); c.rotate(np.radians(a)); c.new_path(); c.arc(0, 0, 8.5, np.pi / 2, 3 * np.pi / 2); c.arc(L, 0, 8, -np.pi / 2, np.pi / 2); c.close_path(); c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke(); c.restore()
    for y0, L, a in ((-22, 38, -8 if open_ else 0), (-7, 46, -2), (8, 42, 4 if open_ else 0), (22, 32, 11 if open_ else 0)):
        finger(y0, L, a)
    def palm():
        c.new_path(); c.move_to(-34, -20); c.curve_to(-10, -34, 20, -34, 34, -26); c.line_to(34, 26); c.curve_to(16, 34, -12, 32, -34, 20); c.close_path()
    blob(palm); c.save(); c.translate(-2, -26); c.rotate(np.radians(-38)); c.new_path(); c.arc(0, 0, 10, np.pi / 2, 3 * np.pi / 2); c.arc(34, 0, 9, -np.pi / 2, np.pi / 2); c.close_path(); c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke(); c.restore(); c.restore()


def frame():
    im = A.P.copy(); cv2.fillPoly(im, [np.int32([(1286, 664), (1296, 606), (1330, 590), (1440, 606), (1452, 700), (1306, 700)])], (170, 206, 230)); cv2.fillPoly(im, [np.int32([(985, 628), (1012, 650), (1010, 684), (966, 684), (966, 628)])], (178, 214, 236))

    def fn(c):
        arm(c, ((800, 560), (880, 640), (972, 648)), 74, 50, (.13, .47, .39)); hand(c, 1004, 662, 12, SUZ, .92, open_=True)                      # Suzan: her arm lies on the table towards him, the palm up
        arm(c, ((1235, 1085), (1215, 985), (1232, 888)), 92, 74, (.45, .47, .50), (.93, .92, .90)); arm(c, ((1700, 1085), (1660, 960), (1590, 850)), 92, 74, (.80, .58, .20), (.96, .95, .93))
        arm(c, ((1262, 492), (1222, 610), (1252, 728)), 96, 66, (.17, .33, .66), (.96, .96, .95)); arm(c, ((1575, 510), (1650, 640), (1560, 730)), 96, 66, (.80, .19, .20), (.96, .96, .95))
        hand(c, 1246, 838, -76, SK2, .95); hand(c, 1258, 784, 98, SK, .95, -1); hand(c, 1566, 812, -118, SK2, .95, -1); hand(c, 1545, 772, 62, SK, .95)
    o = A.ink(im, fn); g = slice(576, 732), slice(882, 974); o[g] = (o[g] * .45 + A.P[g] * .55).astype(np.uint8); return o


if __name__ == "__main__":
    cv2.imwrite(os.path.join(O, "cain_table_start.png"), A.P); cv2.imwrite(os.path.join(O, "43_the_hand_16x9.png"), frame())
