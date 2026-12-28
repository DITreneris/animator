"""0:00 with a normal, round head (09:52): the blows flatten it, not the first frame.   python3 ny_still_round.py <out.png>"""
import sys, math
OUT = sys.argv[1]; sys.argv = ["x"]
import ny_film_v12 as F, cairo, cv2, numpy as np, kit
S, V = F.S, F.V; k_ = F.frame.__globals__
def round_upper():
    """his own drawing: the head's outline round instead of pressed flat, the face, curl, arms and body as they are"""
    u = F.UP_.copy(); W = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1080, 1920); c = cairo.Context(W); c.scale(2, 2); m, y, r = 388, 284, 60
    def out(): c.new_path(); c.move_to(m, y - 72); c.curve_to(m - 36, y - 72, m - r, y - 40, m - r, y); c.curve_to(m - r, y + 42, m - 34, y + 71, m, y + 71); c.curve_to(m + 34, y + 71, m + r, y + 42, m + r, y); c.curve_to(m + r, y - 40, m + 36, y - 72, m, y - 72); c.close_path()
    skin = [float(v) / 255 for v in u[2 * 225, 2 * 405, 2::-1]]; out(); c.set_source_rgb(*skin); c.fill_preserve(); c.save(); c.clip()
    for x in (m - r + 9, m + r - 9): c.save(); c.translate(x, y + 24); c.scale(.62, 1); c.new_path(); c.arc(0, 0, 16, 0, 7); c.restore(); c.set_source_rgba(.95, .47, .40, .45); c.fill()
    c.save(); c.translate(m - 22, y - 50); c.rotate(-.42); c.scale(1, .45); c.new_path(); c.arc(0, 0, 14, 0, 7); c.restore(); c.set_source_rgba(1, 1, 1, .55); c.fill(); c.restore(); out(); S.ink(c, 3.6); W.flush(); head = S.arr(W).copy()
    face = u[2 * 240:2 * 336, 2 * 358:2 * 434].copy(); d = 255 - np.minimum(255, np.abs(face[..., :3].astype(int) - np.array(skin[::-1]) * 255).max(axis=2) * 6); a = (255 - d) / 255.; Y, X = np.mgrid[0:a.shape[0], 0:a.shape[1]]; a *= np.clip(np.minimum(np.minimum(X, a.shape[1] - 1 - X), np.minimum(Y, a.shape[0] - 1 - Y)) / 6., 0, 1)
    dst = head[2 * 240:2 * 336, 2 * 350:2 * 350 + face.shape[1]]; dst[..., :3] = dst[..., :3] * (1 - a[..., None]) + face[..., :3] * a[..., None]
    poly = np.int32([[2 * x, 2 * yy] for x, yy in [(330, 262), (346, 214), (386, 206), (386, 190), (428, 190), (428, 208), (449, 226), (449, 334), (425, 350), (395, 357), (362, 351), (341, 334), (332, 312)]]); mk = np.zeros((1920, 1080), np.uint8); cv2.fillPoly(mk, [poly], 1)
    curl = u[2 * 186:2 * 214, 2 * 384:2 * 430].copy(); body = u.copy(); body[mk > 0] = 0; w2 = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1080, 1920); q = cairo.Context(w2); q.scale(2, 2)
    for p, col in (([(338, 352), (350, 336), (430, 336), (455, 338), (458, 372), (338, 372)], F.NAVY), ([(377, 336), (415, 336), (413, 372), (373, 372)], (.965, .97, .95))): q.new_path(); [q.line_to(*z) for z in p]; q.close_path(); q.set_source_rgb(*col); q.fill()
    w2.flush(); pa = S.arr(w2).copy(); ba = body[..., 3:] / 255.; body = (body + pa * (1 - ba)).clip(0, 255).astype(np.uint8); al = head[..., 3:] / 255.; o = (head + body * (1 - al)).clip(0, 255).astype(np.uint8); cc = o[2 * 190:2 * 218, 2 * 376:2 * 376 + curl.shape[1]]; ink = (np.arange(56)[:, None] < 46) & (curl[..., :3].max(axis=2) < 48) & (curl[..., 3] > 120); cc[ink] = curl[ink]; return o
if __name__ == "__main__":
    F.UP_ = round_upper(); keep = F.bar_x; F.bar_x = lambda t: (344, 0); a = F.frame(0); F.bar_x = keep; import os; F.AV = ["x", "1080"]; F.bar_x = lambda t: (344, 0); b = F.frame(0); cv2.imwrite(OUT, b); print(b.shape)
