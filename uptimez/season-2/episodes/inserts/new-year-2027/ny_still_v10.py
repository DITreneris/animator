"""09:25: (a) Pam never changes her grip: the hem she took stays in her fist, the vest rides up over his side; (b) she really puts him back: under him, both hands on his hips, pushes his head up into the slot.   python3 ny_still_v10.py <dir>"""
import os, sys, math
D = sys.argv[1]; sys.argv = ["x"]
import ny_film_v9 as F, cairo, cv2, numpy as np, kit
S, V, GA, P, Y, W = F.S, F.V, F.GA, F.P, F.Y, F.W; mix = F.mix; NAVY = F.NAVY
def rig_up(hx, hy, px, py, th, loll, arm, lk, face=57):
    """rig of the film with the left half of the vest pulled up off him: shirt and belt show there"""
    keep = GA.lay
    def lay(k, who, pose, *a):
        if who == "don" and pose == "rest":
            c = k.c; c.new_path(); c.move_to(hx - 47, hy + 62); c.line_to(hx - 18, hy + 66); c.line_to(hx - 23, hy + 224); c.line_to(hx - 50, hy + 224); c.curve_to(hx - 54, hy + 170, hx - 50, hy + 110, hx - 47, hy + 62); c.close_path()
            c.set_source_rgb(.975, .98, .96); c.fill_preserve(); S.ink(c, 3)
            c.new_path(); c.move_to(hx - 18, hy + 72); c.line_to(hx - 21, hy + 221); c.set_line_width(22); c.set_source_rgb(.975, .98, .96); c.stroke()
            c.new_path(); c.rectangle(hx - 51, hy + 222, 33, 20); c.set_source_rgb(.30, .19, .10); c.fill_preserve(); S.ink(c, 2.4)
            c.save(); c.set_operator(cairo.OPERATOR_CLEAR); c.new_path(); c.move_to(hx - 52.5, hy + 100); c.line_to(hx - 90, hy + 100); c.line_to(hx - 90, hy + 246); c.line_to(hx - 52.5, hy + 246); c.close_path(); c.fill(); c.restore()
        return keep(k, who, pose, *a)
    GA.lay = lay
    try: return F.rig(hx, hy, px, py, th, loll, arm, lk, face)
    finally: GA.lay = keep
def flap(c, fx, fy, th):
    """the hem she took, still in her fist; the front edge of the vest (grey) runs from his neck into it"""
    ca, sa = math.cos(th - .23), math.sin(th - .23); R = lambda x, y: (fx + (x - 306) * ca - (y - 510) * sa, fy + (x - 306) * sa + (y - 510) * ca); f = lambda x, y: (fx + x, fy + y)
    def top(): c.move_to(*f(-12, 13)); c.line_to(*f(-13, -14)); c.curve_to(*f(-2, -26), *f(16, -22), *f(26, -14)); c.curve_to(*f(42, -2), *R(356, 514), *R(369, 530))
    def low(): c.curve_to(*R(352, 566), *R(330, 556), *f(12, 24)); c.line_to(*f(-12, 13))
    c.new_path(); top(); c.line_to(*R(362, 562)); low(); c.close_path(); c.set_source_rgb(*NAVY); c.fill_preserve(); S.ink(c, 3.4)
    c.new_path(); c.move_to(*f(22, -11)); c.curve_to(*f(38, 0), *R(352, 518), *R(364, 533)); c.set_line_width(6); c.set_line_cap(0); c.set_source_rgb(.62, .65, .72); c.stroke()
    for a, b, u, v in ((18, -2, 356, 545), (17, 6, 348, 555)): c.new_path(); c.move_to(*f(a, b)); c.curve_to(*f(a + 14, b + 6), *R(u - 14, v - 14), *R(u, v)); c.set_line_cap(1); S.ink(c, 2.2)
def base(): img = F.BASE.copy(); s = cairo.ImageSurface.create_for_data(img, cairo.FORMAT_RGB24, 1080, 1920); c = cairo.Context(s); c.scale(2, 2); return img, s, c, kit.Ctx(c, 0)
xm = (V.X0 + V.X1) / 2
def lay(L, c): c.save(); c.identity_matrix(); c.set_source_surface(L, 0, 0); c.paint(); c.restore()
def hold():
    img, s, c, k = base(); S.text(c, "HAPPY NEW YEAR", xm, 148, 50, (.122, .165, .267), track_=.02, word=.18); V.track(c); F.bar(c, 440); S.text(c, "2027", xm, V.TY + V.TH / 2 + 43, 124, S.INK, (1, .97, .88), 13, track_=.02)
    S.SP.R.contact(k, P.PX, P.PF, 58); P.pam(k, P.PX, P.PF, P.PS, (0, .05)); lay(rig_up(394, 448, 306, 510, .23, .17, (-.24, -.24), 0), c); flap(c, 306, 510, .23); GA.lay(k, "pam", "none/grip", P.PX, P.PF, P.PS, (0, S.TURN)); S.confetti(c, 46, ((0, 100, 480, 385), (60, 330, 505, 720))); s.flush(); return img[..., :3]
def put(px=214, d=1.62):
    img, s, c, k = base(); S.text(c, "2027 LOADING", xm, 147, 42, (.122, .165, .267), w=11, track_=.05, word=.12); V.track(c)
    fx, fy = F.fist(d, px - P.PX, 0); keep = Y.pose
    S.SP.R.contact(k, px, P.PF, 58); P.pam(k, px, P.PF, P.PS, (1, -.9))
    Y.pose = lambda p: np.float32([[fx - 6 - 34, fy - 98], [fx + 2, fy - 36], [484, 500], [500, 561]]); Y.legs(c, 0, 0); Y.pose = keep
    F.paint(c, F.upper(0, 0), 440, 300); GA.lay(k, "pam", "none/grip", px, P.PF, P.PS, (0, S.TURN + d)); s.flush(); print(fx, fy); return img[..., :3]
cv2.imwrite(D + "/hold.png", hold()); cv2.imwrite(D + "/put.png", put())
if len(os.environ.get("GREEN", "")):
    F.BASE[:] = (0, 255, 0, 255); t = S.text; S.text = lambda *a, **k: None; o = S.SP.R.contact; S.SP.R.contact = lambda *a, **k: None
    cv2.imwrite(D + "/put_green.png", put())
