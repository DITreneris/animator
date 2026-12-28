"""New Year 2027 v5, step 1: the one 0:00 frame. Don's head is the plug: the bar on one cheek, the end wall of the frame on the other.
A the whole frame of the bar in the picture, B its left end off the picture, he is bigger.   python3 ny_still_v5.py A|B <out.png> [pam]"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); AV = sys.argv[1:]; sys.argv = ["x", "1", ""]
import ny_stills_v3 as S, cairo, kit, math, cv2
V = AV[0]; R0 = S.DS.HEAD_R
#            left inner, right inner, his size, squeezed width in head radii, camera
X0, X1, s, WR, CAM = dict(A=(28, 466, 1.36, 1.66, (309, 318, 1.98)), B=(-60, 470, 1.50, 1.66, (309, 318, 1.98)))[V]
TY, TH = 198, 176; R = R0 * s; XR = X1; XL = X1 - WR * R; HX = (XL + XR) / 2; HY = 300; PW = 17                      # PW: the steel plate at the bar's end


def track(c):
    w = X1 - X0
    S.rr(c, X0 - 13, TY - 4, w + 26, TH + 26, 26); c.set_source_rgba(0, 0, 0, .18); c.fill()
    S.rr(c, X0 - 13, TY - 13, w + 26, TH + 26, 26); c.set_source_rgb(.93, .90, .82); c.fill_preserve(); S.ink(c)
    S.rr(c, X0, TY, w, TH, 12); c.set_source_rgb(*S.TRACK); c.fill_preserve(); S.ink(c)
    for q in range(5):
        bx = max(X0, 0) + 26 + q * (X1 - max(X0, 0) - 52) / 4
        for y in (TY - 6.5, TY + TH + 6.5): c.new_path(); c.arc(bx, y, 2.6, 0, 7); c.set_source_rgb(.55, .52, .48); c.fill()


def bar(c, x1):
    y, h = TY + 6, TH - 12; x0 = X0 + 6; c.save(); S.rr(c, x0, y, x1 - x0, h, 9); c.set_source_rgb(*S.GOLD); c.fill_preserve(); c.clip()
    c.set_source_rgb(*S.GOLD_L); c.rectangle(x0, y + 9, x1 - x0 - 12, 14); c.fill(); c.set_source_rgb(*S.GOLD_D); c.rectangle(x0, y + h - 21, 600, 21); c.fill(); c.set_source_rgba(1, 1, 1, .20)
    for q in range(-1, 9): c.new_path(); c.move_to(q * 78, y + h); c.line_to(q * 78 + 32, y + h); c.line_to(q * 78 + 90, y); c.line_to(q * 78 + 58, y); c.fill()
    for e, f in ((.0, 1), (h, -1)):                                          # the bar buckles where it cannot go on
        for i in (0, 1): c.new_path(); c.move_to(x1 - PW - 14 - 13 * i, y + e); c.curve_to(x1 - PW - 6 - 13 * i, y + e + f * 12, x1 - PW - 20 - 13 * i, y + e + f * 20, x1 - PW - 12 - 13 * i, y + e + f * (34 - 8 * i)); c.set_line_cap(1); c.set_source_rgb(*S.GOLD_D); c.set_line_width(3.4); c.stroke()
    c.restore(); S.rr(c, x0, y, x1 - x0, h, 9); S.ink(c)
    S.rr(c, x1 - PW, TY + 3, PW, TH - 6, 4); c.set_source_rgb(.62, .64, .67); c.fill_preserve(); S.ink(c); c.rectangle(x1 - PW + 3.5, TY + 8, 3.5, TH - 16); c.set_source_rgba(1, 1, 1, .45); c.fill()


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
    c.save(); c.rectangle(XR - 2, TY + 16, 40, 290 + R * 1.0 - TY - 16); c.clip()
    S.rr(c, X0 - 13, TY - 13, X1 - X0 + 26, TH + 26, 26); c.set_source_rgb(.93, .90, .82); c.fill_preserve(); S.ink(c); c.restore()
    c.new_path(); c.move_to(XR, TY + 12); c.line_to(XR, 290 + R * 1.0); S.ink(c)

    r, y = R, HY
    c.save(); c.translate(XR - 5, y - r * .30); c.scale(r / 60, r / 60)                      # the cup crushed flat on the wall, its boom bent up over the frame
    c.new_path(); c.move_to(0, -16); c.curve_to(2, -50, 4, -70, 14, -104); c.set_line_cap(1); c.set_source_rgb(*S.INK); c.set_line_width(8.4); c.stroke_preserve(); c.set_source_rgb(.44, .44, .49); c.set_line_width(4.6); c.stroke()
    c.save(); c.translate(15, -108); c.scale(1.35, 1); c.new_path(); c.arc(0, 0, 7.6, 0, 7); c.restore(); c.set_source_rgb(.13, .12, .14); c.fill()
    S.rr(c, -7, -22, 13, 44, 3); c.set_source_rgb(.55, .55, .56); c.fill_preserve(); S.ink(c, 3); c.restore()


def frame(pam=False):
    base = S.room(CAM); c = cairo.Context(base); c.scale(2, 2); k = kit.Ctx(c, 0); feet = 290 + (664 - 296.7) / 1.3 * s - 3 * s; fl = feet + 71 * s; tx = (max(X0, 0) + X1) / 2
    S.text(c, "2027 LOADING", tx, 172, 53, (.122, .165, .267), track_=.015, word=.10); track(c); bar(c, XL); S.text(c, "99.9%", (max(X0, 0) + XL - PW) / 2 + 2, TY + TH / 2 + 32, 90, S.INK, (1, .97, .88), 12, track_=.01)
    S.soft(c, HX, fl + 2, 78 * s / 1.5, .20); S.chair(k, HX, fl, s)
    L, lc, lk = S.layer(); S.LEG.front(lk, HX, feet, s, "don", "down", lambda k_, x_, f_, s_: S.GA.don(k_, x_, f_, s_, "rest", None, S.FACES, (.06, -.06)))
    lc.save(); lc.set_operator(cairo.OPERATOR_CLEAR); lc.rectangle(HX - R * 2, 0, R * 4, 290 + R * 1.03); lc.fill(); lc.restore(); plug(lc); wall(lc)
    c.save(); c.identity_matrix(); c.set_source_surface(L, 0, 0); c.paint(); c.restore()
    S.shake(c, HX - 62 * s, feet - 34 * s, -1, 1.1); S.shake(c, HX + 58 * s, feet - 34 * s, 1, 1.1)
    if pam: import ny_film_v1 as F; F.pam(k, 172, 850, 1.3, (1, -.6), None); S.GA.lay(k, "pam", "rest/rest", 172, 850, 1.3)
    base.flush(); cv2.imwrite(AV[1], S.arr(base)[..., :3])


if __name__ == "__main__": print(V, "fill %.0f%%" % (100 * (XL - X0) / (X1 - X0)), "head", round(XL), round(XR)); frame(len(AV) > 2)
