"""New Year 2027 v6 (28 Dec, after the second frame audit): he is bigger and nearer the middle, the whole body fights, the chair tips.   python3 ny_still_v6.py A <out.png> [green]: the work frame for one generated picture
Kept from v5: the 0:00 frame. Don's head is the plug: the bar on one cheek, the end wall of the frame on the other.
A the whole frame of the bar in the picture, B its left end off the picture, he is bigger.   python3 ny_still_v5.py A|B <out.png> [pam]"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); AV = sys.argv[1:]; sys.argv = ["x", "1", ""]
import ny_stills_v3 as S, cairo, kit, math, cv2
V = AV[0]; R0 = S.DS.HEAD_R
#            left inner, right inner, his size, squeezed width in head radii, camera
X0, X1, s, WR, CAM = 28, 446, 1.46, 1.66, (309, 318, 1.98)
TY, TH = 178, 184; R = R0 * s; XR = X1; XL = X1 - WR * R; HX = (XL + XR) / 2; HY = 283; PW = 18                      # PW: the steel plate at the bar's end


def track(c):
    w = X1 - X0
    S.rr(c, X0 - 13, TY - 4, w + 26, TH + 26, 26); c.set_source_rgba(0, 0, 0, .18); c.fill()
    S.rr(c, X0 - 13, TY - 13, w + 26, TH + 26, 26); c.set_source_rgb(.93, .90, .82); c.fill_preserve(); S.ink(c)
    S.rr(c, X0, TY, w, TH, 12); c.set_source_rgb(*S.TRACK); c.fill_preserve(); S.ink(c)
    for q in range(5):
        bx = max(X0, 0) + 26 + q * (X1 - max(X0, 0) - 52) / 4
        for y in (TY - 6.5, TY + TH + 6.5): c.new_path(); c.arc(bx, y, 2.6, 0, 7); c.set_source_rgb(.55, .52, .48); c.fill()


def bar(c, x1):
    """the yellow bar itself presses his cheek: its end gives way round it, no separate plate"""
    y, h = TY + 6, TH - 12; x0 = X0 + 6; u = HY + 22; z = y + h; e = x1 + 5; d = x1 - 9
    def shape():
        c.new_path(); c.arc(x0 + 9, y + 9, 9, math.pi, 1.5 * math.pi); c.line_to(e - 8, y); c.curve_to(e, y, e, y + 4, e, y + 12); c.curve_to(e, u - 44, d, u - 30, d, u); c.curve_to(d, u + 30, e, u + 44, e, z - 10); c.curve_to(e, z - 3, e - 2, z, e - 8, z); c.arc(x0 + 9, z - 9, 9, .5 * math.pi, math.pi); c.close_path()
    c.save(); shape(); c.set_source_rgb(*S.GOLD); c.fill_preserve(); c.clip()
    c.set_source_rgb(*S.GOLD_L); c.rectangle(x0, y + 9, x1 - x0 - 8, 14); c.fill(); c.set_source_rgb(*S.GOLD_D); c.rectangle(x0, z - 21, 600, 21); c.fill()
    c.set_source_rgba(1, 1, 1, .16); c.new_path(); c.move_to(78, z); c.line_to(110, z); c.line_to(168, y); c.line_to(136, y); c.fill(); c.restore(); shape(); S.ink(c)


def plug(c):
    """the squeezed head: flat on both sides, the cheeks pushed out over the bar's edge and over the frame"""
    m, r, y = HX, R, HY
    def out():
        c.new_path(); c.move_to(m, y - r * 1.24); c.curve_to(m - r * .46, y - r * 1.24, XL, y - r * 1.10, XL, y - r * .62); c.line_to(XL, y + r * .16)
        c.curve_to(XL - r * .30, y + r * .20, XL - r * .32, y + r * .78, XL + r * .02, y + r * .84); c.curve_to(XL + r * .10, y + r * 1.10, m - r * .30, y + r * 1.25, m, y + r * 1.25)
        c.curve_to(m + r * .30, y + r * 1.25, XR - r * .10, y + r * 1.10, XR - r * .02, y + r * .84); c.line_to(XR, y + r * .5)
        c.line_to(XR, y - r * .62); c.curve_to(XR, y - r * 1.10, m + r * .46, y - r * 1.24, m, y - r * 1.24); c.close_path()
    out(); c.set_source_rgb(*S.DS.SKIN); c.fill_preserve(); S.ink(c, 3.6)
    c.save(); out(); c.clip()
    for x in (XL - r * .10, XR - r * .06): c.save(); c.translate(x, y + r * .50); c.scale(.62, 1); c.new_path(); c.arc(0, 0, r * .27, 0, 7); c.restore(); c.set_source_rgba(.90, .42, .36, .42); c.fill()
    c.save(); c.translate(m - r * .20, y - r * .94); c.rotate(-.35); c.scale(1, .45); c.new_path(); c.arc(0, 0, r * .24, 0, 7); c.restore(); c.set_source_rgba(1, 1, 1, .5); c.fill(); c.restore(); out(); S.ink(c, 3.6)
    for q in (-.66, -.40, -.14):                                              # skin folded by the squeeze, both sides
        for x, d in ((XL + 2, 1), (XR - 2, -1)): c.new_path(); c.move_to(x, y + r * q); c.curve_to(x + d * r * .08, y + r * q - 3, x + d * r * .15, y + r * q, x + d * r * .17, y + r * q + 6); c.set_line_cap(1); S.ink(c, 2.4)
    c.new_path(); c.move_to(m - r * .1, y - r * 1.22); c.curve_to(m - r * .12, y - r * 1.52, m + r * .24, y - r * 1.64, m + r * .40, y - r * 1.42); c.curve_to(m + r * .48, y - r * 1.26, m + r * .26, y - r * 1.22, m + r * .24, y - r * 1.36); c.set_line_cap(1); S.ink(c, 5)
    S.face(c, 61, m, y, s, True, dx=0, dy=r * .05, z=.96)


def wall(c):
    """the right end of the frame, in front of his head: he is inside, it holds him"""
    c.save(); c.rectangle(XR - 2, TY + 16, 40, HY - 10 + R * 1.0 - TY - 16); c.clip()
    S.rr(c, X0 - 13, TY - 13, X1 - X0 + 26, TH + 26, 26); c.set_source_rgb(.93, .90, .82); c.fill_preserve(); S.ink(c); c.restore()
    c.new_path(); c.move_to(XR, TY + 12); c.line_to(XR, HY - 10 + R * 1.0); S.ink(c)


ARMS = (2.50, -3.02)


def frame(green=False):
    c0 = S.room(CAM)
    if green: c = cairo.Context(c0); c.set_source_rgb(0, 1, 0); c.paint()
    c = cairo.Context(c0); c.scale(2, 2); k = kit.Ctx(c, 0); LEAN = .10; feet = HY - 10 + (664 - 296.7) / 1.3 * s - 3 * s; fx = HX - math.sin(LEAN) * (feet - HY); fl = feet + 70 * s
    if not green: S.text(c, "2027 LOADING", (X0 + X1) / 2, 156, 50, (.122, .165, .267), track_=.015, word=.10)
    track(c); bar(c, XL)
    if not green: S.text(c, "99.9%", (X0 + XL) / 2 - 6, TY + TH / 2 + 28, 78, S.INK, (1, .97, .88), 11, track_=.01); S.soft(c, fx, fl + 2, 78, .20)
    S.chair(k, fx + 6, fl - 2, s, "neutral", .20)
    L, lc, lk = S.layer(); lc.save(); lc.translate(HX, HY); lc.rotate(LEAN); lc.translate(-HX, -HY)
    at = {}
    def body(k_, x_, f_, s_): at["q"] = (x_, f_, s_); S.GA.don(k_, x_, f_, s_, "none", None, S.FACES, (0, 0))
    S.LEG.front(lk, HX, feet, s, "don", "pass", body)
    lc.save(); lc.set_operator(cairo.OPERATOR_CLEAR); lc.rectangle(HX - R * 2.4, HY - R * 3, R * 4.8, -10 + R * 4.03); lc.fill(); lc.restore()
    lc.restore(); plug(lc); wall(lc); lc.save(); lc.translate(HX, HY); lc.rotate(LEAN); lc.translate(-HX, -HY); S.GA.lay(lk, "don", "rest", *at["q"], ARMS); lc.restore()
    c.save(); c.identity_matrix(); c.set_source_surface(L, 0, 0); c.paint(); c.restore()
    c0.flush(); a = S.arr(c0)[..., :3].copy()
    if green: m = (a[..., 0] < 45) & (a[..., 2] < 45) & (a[..., 1] > 110); a[m] = (0, 255, 0)
    cv2.imwrite(AV[1], a)


if __name__ == "__main__": print(V, "fill %.0f%%" % (100 * (XL - X0) / (X1 - X0)), "head", round(XL), round(XR)); frame(len(AV) > 2)
