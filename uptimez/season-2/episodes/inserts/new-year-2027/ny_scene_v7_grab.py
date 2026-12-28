"""Still 2: Pam (left, below the bar) grabs Don by the vest; same camera as ny_scene_v7.   python3 ny_scene_v7_grab.py <kick> <out.png> [x feet s turn]"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); A = sys.argv[1:]; sys.argv = ["x", "5", "/dev/null"]
import ny_scene_v7 as N, cairo, cv2, numpy as np, kit, pam_mf as pm
S, V, GA = N.S, N.V, N.S.GA; PX, PF, PS, TU = map(float, A[2:6]) if len(A) > 5 else (200, 850, 1.3, S.TURN)
def pam(k, x, f, s, look):
    g = pm.brand.GREEN; pm.brand.GREEN = pm.PURPLE
    try:
        with GA.armless(): GA.pam_rig(k, x, f, s, "stare", look)
    finally: pm.brand.GREEN = g
    c = k.c; c.save(); c.translate(x + 21 * s, f - 149 * s); c.arc(0, 0, 12.4 * s, 0, 7); c.restore(); c.set_source_rgb(*pm.PURPLE); c.fill(); GA.lay(k, "pam", "rest/none", x, f, s)
def scene(n):
    img = np.ascontiguousarray(np.dstack([N.scene(n), np.full((1920, 1080), 255, np.uint8)])); base = cairo.ImageSurface.create_for_data(img, cairo.FORMAT_RGB24, 1080, 1920); c = cairo.Context(base); c.scale(2, 2); k = kit.Ctx(c, 0)
    S.SP.R.contact(k, PX, PF, 58); pam(k, PX, PF, PS, (1, -.7)); fx, fy = PX + S.FIST[0] * PS / 1.3, PF + S.FIST[1] * PS / 1.3
    navy = tuple(float(v) / 255 for v in img[960, 690, 2::-1])                              # his hem, stretched into her fist
    c.new_path(); c.move_to(328, 428); c.curve_to(324, 460, fx + 4, fy - 34, fx - 12, fy - 16); c.line_to(fx - 14, fy + 12); c.curve_to(fx + 10, fy + 22, 334, 520, 353, 517.5); c.set_source_rgb(*navy); c.fill_preserve(); S.ink(c, 3.4)
    c.save(); c.move_to(329.5, 424); c.line_to(363, 424); c.line_to(353, 515); c.line_to(323, 511); c.line_to(323, 470); c.close_path(); c.set_source_rgb(*navy); c.fill(); c.restore()
    for a, b, u, v in ((fx + 16, fy - 12, 344, 462), (fx + 18, fy - 2, 352, 486), (fx + 18, fy + 7, 350, 504)): c.new_path(); c.move_to(a, b); c.curve_to((a + u) / 2, b - 4, u - 8, v + 8, u, v); c.set_line_cap(1); S.ink(c, 2.2)
    GA.lay(k, "pam", "none/grip", PX, PF, PS, (0, TU)); print("fist", PX + S.FIST[0] * PS / 1.3, PF + S.FIST[1] * PS / 1.3)
    base.flush(); return img[..., :3].copy()
if __name__ == "__main__": cv2.imwrite(A[1], scene(A[0]))
