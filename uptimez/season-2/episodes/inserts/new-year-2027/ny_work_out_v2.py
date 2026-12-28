"""Still 3 after the 08:55 audit (his weight: the body swings under the fist, head and legs give way): Don pulled out, hanging from Pam's fist; same camera.   python3 ny_work_out.py <green.png> <scene.png> [picture.png: his generated one instead of the rig]"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); A = sys.argv[1:]; sys.argv = ["x", "5", "/dev/null"]
import ny_scene_v7_grab as P, cairo, cv2, numpy as np, kit
S, V, GA = P.S, P.V, P.GA; s, R = V.s, V.R; HX, HY, TILT = 394, 448, .23; LOLL = .17; ARM = (-.24, -.24); HW = 57, 74.5; FX, FY = 306, 510
def head(c, m, y, r):
    """round again, the side the bar pressed still a little flat"""
    def out():
        c.new_path(); c.move_to(m, y - r * 1.20); c.curve_to(m - r * .55, y - r * 1.20, m - r * .92, y - r * .90, m - r * .93, y - r * .40); c.line_to(m - r * .95, y + r * .25)
        c.curve_to(m - r * .95, y + r * .85, m - r * .50, y + r * 1.20, m, y + r * 1.20); c.curve_to(m + r * .55, y + r * 1.20, m + r * .97, y + r * .80, m + r * .97, y + r * .10); c.curve_to(m + r * .97, y - r * .75, m + r * .60, y - r * 1.20, m, y - r * 1.20); c.close_path()
    out(); c.set_source_rgb(*S.DS.SKIN); c.fill_preserve(); c.save(); c.clip()
    for x in (m - r * .84, m + r * .84): c.save(); c.translate(x, y + r * .42); c.scale(.62, 1); c.new_path(); c.arc(0, 0, r * .27, 0, 7); c.restore(); c.set_source_rgba(.90, .42, .36, .42); c.fill()
    c.save(); c.translate(m - r * .28, y - r * .88); c.rotate(-.35); c.scale(1, .45); c.new_path(); c.arc(0, 0, r * .24, 0, 7); c.restore(); c.set_source_rgba(1, 1, 1, .5); c.fill(); c.restore(); out(); S.ink(c, 3.6)
    c.new_path(); c.move_to(m - r * .1, y - r * 1.18); c.curve_to(m - r * .12, y - r * 1.48, m + r * .24, y - r * 1.60, m + r * .40, y - r * 1.38); c.curve_to(m + r * .48, y - r * 1.22, m + r * .26, y - r * 1.18, m + r * .24, y - r * 1.32); c.set_line_cap(1); S.ink(c, 5)
    S.face(c, 57, m, y, s, True, dx=0, dy=r * .05, z=1.0)
def leg(c, hx, hy, kx, ky, ax, ay, w, turn):
    """limp: thigh, bent knee, shin, shoe"""
    for lw, col in ((w + 4.4, S.INK), (w, (.776, .702, .522))):
        c.new_path(); c.move_to(hx, hy); c.line_to(kx, ky); c.line_to(ax, ay); c.set_line_width(lw); c.set_line_join(1); c.set_line_cap(0); c.set_source_rgb(*col); c.stroke()
    c.save(); c.translate(ax, ay); c.rotate(turn); c.new_path(); c.move_to(-w / 2 - 1, -3); c.line_to(w / 2 + 1, -3); c.line_to(w / 2 + 5, 14); c.line_to(-w / 2 - 5, 14); c.close_path(); c.set_source_rgb(.29, .19, .14); c.fill_preserve(); S.ink(c, 2.4); c.restore()
def don():
    L, c, k = S.layer(); feet = HY - 10 + (664 - 296.7) / 1.3 * s - 3 * s; c.save(); c.translate(FX, FY); c.rotate(TILT); c.translate(-FX, -FY); at = {}
    def body(k_, x_, f_, s_): at["q"] = (x_, f_, s_); GA.don(k_, x_, f_, s_, "none", None, S.FACES, (0, 0))
    S.LEG.front(k, HX, feet, s, "don", "pass", body); hem = HY + 243
    c.save(); c.set_operator(cairo.OPERATOR_CLEAR); c.rectangle(HX - 160, HY - 200, 320, 200 - 10 + R * 1.03); c.fill(); c.rectangle(HX - 160, hem, 320, 300); c.fill(); c.restore()
    c.save(); c.set_operator(cairo.OPERATOR_DEST_OVER)
    c.push_group(); c.set_operator(cairo.OPERATOR_OVER); leg(c, HX + 22, hem - 14, HX + 56, hem + 22, HX + 26, hem + 58, 36, .42); leg(c, HX - 20, hem - 14, HX - 14, hem + 34, HX + 2, hem + 65, 36, -.30); c.pop_group_to_source(); c.set_operator(cairo.OPERATOR_DEST_OVER); c.paint(); c.restore()
    c.new_path(); c.move_to(HX - HW[0], hem - 1); c.line_to(HX + HW[1], hem - 1); c.set_line_cap(0); S.ink(c, 4)                          # the hem of his vest
    c.save(); c.translate(HX, HY + R * 1.05); c.rotate(LOLL); c.translate(-HX, -HY - R * 1.05); head(c, HX, HY + 5, R); c.restore(); GA.lay(k, "don", "rest", *at["q"], ARM); c.restore(); L.flush(); return L
def scene(L):
    base = S.room(V.CAM); c = cairo.Context(base); c.scale(2, 2); k = kit.Ctx(c, 0)
    S.text(c, "HAPPY NEW YEAR", (V.X0 + V.X1) / 2, 148, 50, (.122, .165, .267), track_=.02, word=.18); V.track(c)
    x0, y, w, h = V.X0 + 6, V.TY + 6, V.X1 - V.X0 - 12, V.TH - 12; c.save(); S.rr(c, x0, y, w, h, 9); c.set_source_rgb(*S.GOLD); c.fill_preserve(); c.clip(); c.set_source_rgb(*S.GOLD_L); c.rectangle(x0, y + 9, w, 14); c.fill(); c.set_source_rgb(*S.GOLD_D); c.rectangle(x0, y + h - 21, w, 21); c.fill(); c.restore(); S.rr(c, x0, y, w, h, 9); S.ink(c)
    S.text(c, "2027", (V.X0 + V.X1) / 2, V.TY + V.TH / 2 + 43, 124, S.INK, (1, .97, .88), 13, track_=.02)
    S.soft(c, 390, 806 + P.N.CH, 104, .17); S.chair(k, 492, 782 + P.N.CH, V.s, "neutral", -1.50)
    S.SP.R.contact(k, P.PX, P.PF, 58); P.pam(k, P.PX, P.PF, P.PS, (0, .05))
    c.save(); c.identity_matrix(); c.set_source_surface(L, 0, 0); c.paint(); c.restore()
    navy = (.137, .20, .33)                                                                  # the shoulder of his vest, all his weight in it: tight from her fist to his neck and armpit
    def top(): c.move_to(FX - 12, FY + 13); c.line_to(FX - 13, FY - 14); c.curve_to(FX - 4, FY - 25, FX + 14, FY - 21, FX + 24, FY - 14); c.curve_to(FX + 40, FY - 2, 352, 512, 366, 527)
    def low(): c.line_to(353, 598); c.line_to(337, 598); c.curve_to(338, 570, FX + 24, FY + 30, FX - 12, FY + 13)
    c.new_path(); top(); c.line_to(370, 530); low(); c.close_path(); c.set_source_rgb(*navy); c.fill()
    c.new_path(); top(); S.ink(c, 3.4); c.new_path(); c.move_to(337, 600); c.curve_to(338, 570, FX + 24, FY + 30, FX - 12, FY + 13); S.ink(c, 3.4)
    for a, b, u, v, w in ((14, -13, 360, 540, -3), (17, -6, 358, 556, 0), (18, 1, 354, 574, 4), (16, 8, 346, 586, 8)): c.new_path(); c.move_to(FX + a, FY + b); c.curve_to(FX + a + 16, FY + b + 6 + w, u - 12, v - 18, u, v); c.set_line_cap(1); S.ink(c, 2.2)          # the folds run into her fingers
    GA.lay(k, "pam", "none/grip", P.PX, P.PF, P.PS, (0, P.TU))
    S.confetti(c, 46, ((0, 100, 480, 385), (60, 330, 505, 720)))
    for x, y, q, z, i in ((150, 452, .5, 1.1, 0), (96, 628, -.4, 1.5, 1), (424, 640, .9, 1.4, 2), (236, 700, .2, 1.6, 0), (286, 420, .8, 1.1, 1), (60, 800, .3, 1.7, 2), (246, 842, -.2, 1.2, 4), (505, 760, .7, 1.7, 1)): S.flake(c, x, y, q, ((.84, .16, .15), (.98, .75, .16), (.169, .714, .459), (1, .98, .92), (.40, .27, .58))[i], z)          # some in front of them, some on the floor
    base.flush(); return S.arr(base)[..., :3].copy()
if __name__ == "__main__":
    L = don(); a = S.arr(L); al = a[..., 3:].astype(np.float32) / 255; cv2.imwrite(A[0], (a[..., :3] + np.float32([0, 255, 0]) * (1 - al)).clip(0, 255).astype(np.uint8)); cv2.imwrite(A[1], scene(L))
