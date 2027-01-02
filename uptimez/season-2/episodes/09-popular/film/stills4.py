"""E09 step 4, stills: 1a the selfie, 6 the morning by the ash. python3 stills4.py"""
import where as WH
import sys; sys.path.insert(0, WH.E); import don_sheet as D, key as Q, cv2, cairo, numpy as np, tv_asset
W, H = 1080, 1920
class Cam:
    def __init__(s, z, cx, cy, sx=540, sy=960): s.z, s.x, s.y = z, sx - cx * z, sy - cy * z
    def put(s, p, q, x, y, k): a = q[..., 3:].astype(np.float32) / 255; kk = k * s.z; c = cv2.warpAffine(np.dstack([q[..., :3] * a, a * 255]), np.float32([[kk, 0, x * s.z + s.x], [0, kk, y * s.z + s.y]]), (W, H), flags=cv2.INTER_LINEAR if kk > .7 else cv2.INTER_AREA); return np.uint8(np.clip(p * (1 - c[..., 3:] / 255) + c[..., :3], 0, 255))
    def room(s, r): return cv2.warpAffine(r, np.float32([[s.z, 0, s.x], [0, s.z, s.y]]), (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
FLOOR = 1760
def shadow(p, c, cx, y, w, h, a=.28):
    m = np.zeros((H, W), np.float32); cv2.ellipse(m, (int(cx * c.z + c.x), int(y * c.z + c.y)), (int(w * c.z), int(h * c.z)), 0, 0, 360, 1, -1); m = cv2.GaussianBlur(m, (0, 0), 7)[..., None] * a; return np.uint8(p * (1 - m) + np.float32((34, 26, 30)) * m)
def selfie():
    c = Cam(1.17, 455, 990, 500, 385); o = c.room(Q.hall()); kd = .76; b = Q.border(Q.clean(Q.smiling())); X = 232
    o = c.put(o, Q.cairo_base(W, H, X, FLOOR), 0, 0, 1); o = c.put(o, b, X - 368 * kd, FLOOR - 1030 * kd - 30 * kd, kd); q = D.cut(1); k = 790 / 1078.; o = shadow(o, c, 592, FLOOR, 165, 16); return c.put(o, q, 592 - 258 * k, FLOOR + 8 - 1078 * k, k)
def heap(cx, y, w, h):
    """a small heap of ash, two burnt bits of cardboard in it"""
    S = 2; z = np.zeros((H * S, W * S, 4), np.uint8); x = cairo.Context(cairo.ImageSurface.create_for_data(z, cairo.FORMAT_ARGB32, W * S, H * S)); x.scale(S, S); x.set_line_join(1); x.set_line_cap(1); R = np.random.RandomState(4)
    def shape(pts, col, lw=4):
        x.move_to(*pts[0]); [x.line_to(*p) for p in pts[1:]]; x.close_path(); x.set_source_rgb(*col); x.fill_preserve(); x.set_source_rgb(.09, .07, .07); x.set_line_width(lw); x.stroke()
    shape([(cx - w * .62, y - 4), (cx - w * .80, y - h * .85), (cx - w * .66, y - h * .70), (cx - w * .55, y - h * 1.0), (cx - w * .30, y - 4)], (.36, .25, .16)); shape([(cx + w * .30, y - 4), (cx + w * .46, y - h * .95), (cx + w * .56, y - h * .72), (cx + w * .70, y - h * .80), (cx + w * .74, y - 4)], (.44, .32, .20))
    x.move_to(cx - w, y + 6); x.curve_to(cx - w * .95, y - h * .35, cx - w * .62, y - h * .42, cx - w * .50, y - h * .62); x.curve_to(cx - w * .30, y - h * 1.05, cx - w * .02, y - h * 1.12, cx + w * .16, y - h * .84); x.curve_to(cx + w * .34, y - h * .80, cx + w * .50, y - h * .62, cx + w * .60, y - h * .40); x.curve_to(cx + w * .82, y - h * .34, cx + w * .98, y - h * .18, cx + w, y + 6); x.curve_to(cx + w * .6, y + 16, cx - w * .6, y + 16, cx - w, y + 6); x.close_path(); path = x.copy_path(); x.set_source_rgb(.70, .69, .70); x.fill_preserve(); x.save(); x.clip()
    x.set_source_rgb(.55, .54, .56); x.move_to(cx - w, y + 20); x.curve_to(cx - w * .3, y + 2, cx + w * .35, y - h * .1, cx + w * .5, y - h * .8); x.line_to(cx + w * 1.1, y - h * .8); x.line_to(cx + w * 1.1, y + 20); x.close_path(); x.fill()
    for _ in range(26): px, py = cx + R.uniform(-.85, .85) * w, y - R.uniform(0, .8) * h; x.set_source_rgb(.28, .26, .28); x.save(); x.translate(px, py); x.rotate(R.uniform(0, 3)); x.scale(1, .5); x.arc(0, 0, R.uniform(2, 5), 0, 7); x.restore(); x.fill()
    x.restore(); x.append_path(path); x.set_source_rgb(.15, .07, .05); x.set_line_width(4); x.stroke()
    for _ in range(12): px = cx + R.normal(0, w * .8); x.set_source_rgb(.42, .40, .42); x.save(); x.translate(px, y + R.uniform(18, 30)); x.scale(1, .5); x.arc(0, 0, R.uniform(2, 4.5), 0, 7); x.restore(); x.fill()
    return cv2.resize(z, (W, H), interpolation=cv2.INTER_AREA)
def ash(n=3):
    c = Cam(1.62, 520, 1500, 540, 1010); o = c.room(Q.hall()); q = D.cut(n); k = 790 / 1078.; x0 = 300; yb = FLOOR + 6; hh = {3: 820, 4: 882}[n]; o = shadow(o, c, x0 + 380 * k, FLOOR, 200, 15); o = shadow(o, c, 318, FLOOR + 6, 120, 9)
    h = heap(325, FLOOR - 2, 128, 62); h = np.dstack([np.uint8(np.clip(h[..., :3] / np.maximum(h[..., 3:] / 255., 1e-3), 0, 255)), h[..., 3:]]); 
    o = c.put(o, h, 0, 0, 1)
    o = c.put(o, q, x0, yb - hh * k, k)
    return o
if __name__ == "__main__":
    a, b, d = selfie(), ash(3), ash(4); cv2.imwrite((WH.E + "E09_4a_asmenuke.png"), a); cv2.imwrite((WH.E + "E09_4b_pelenai.png"), b); cv2.imwrite((WH.E + "E09_4c_kas_tai_padare.png"), d); cv2.imwrite("/tmp/t.jpg", np.hstack([a, b, d])[::1, ::1])
