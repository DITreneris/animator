"""Pam puts Don back for real (09:31): his scared head and body and her open palm under his shoe, cut from boost_gemini/Boost_01; his arms and legs are ours, his hands never leave the frame."""
import os, math, cv2, numpy as np, cairo
HERE = os.path.dirname(os.path.abspath(__file__)); B = cv2.imread(os.path.join(HERE, "boost_gemini", "Boost_01.png")).astype(np.float32)
def key(poly):
    m = np.zeros((1920, 1080), np.uint8); cv2.fillPoly(m, [np.int32([[x * 16, y * 16] for x, y in poly])], 255, cv2.LINE_AA, 4)
    g = B[..., 1] - np.maximum(B[..., 0], B[..., 2]); al = (m / 255.) * (1 - np.clip((g - 30) / 110, 0, 1)); f = B.copy(); f[..., 1] = np.minimum(f[..., 1], np.maximum(f[..., 0], f[..., 2]) + 12); return np.dstack([f * al[..., None], 255 * al])
C = lambda x, y: (610 + x / 2.6, 705 + y / 2.6); A = lambda x, y: (480 + x / 4, 1080 + y / 4)
_b = key([C(*p) for p in [(332, 200), (330, 132), (452, 132), (452, 186), (500, 212), (526, 262), (534, 556), (556, 556), (572, 640), (590, 1158), (180, 1158), (184, 632), (238, 602), (204, 545), (186, 505), (186, 455), (212, 438), (208, 262), (240, 208)]])
K = 1.645; Y, X = np.mgrid[0:1080, 0:1080].astype(np.float32)                       # film pixels, a window that starts at y 300
def body(dy, tilt=0.):
    y = Y + 300 - 2 * dy; x = X + np.clip(y - 700, 0, 400) * .115 - tilt * (y - 700) * .5
    return cv2.remap(_b, ((x - 698) / K + 692.7).astype(np.float32), ((y - 711) / K + 949).astype(np.float32), cv2.INTER_CUBIC, borderValue=(0, 0, 0, 0)).clip(0, 255).astype(np.uint8)
_a = key([A(*p) for p in [(92, 280), (128, 186), (208, 152), (292, 196), (314, 300), (338, 622), (480, 632), (535, 638), (622, 584), (786, 578), (802, 596), (870, 586), (922, 640), (916, 724), (862, 786), (700, 820), (560, 806), (480, 822), (440, 842), (250, 862), (176, 826), (136, 750)]]).clip(0, 255).astype(np.uint8)
_a = np.ascontiguousarray(_a[1080:1320, 480:740]); ARM = cairo.ImageSurface.create_for_data(_a, cairo.FORMAT_ARGB32, 260, 240)
_n = _a.copy(); _t = _n[..., 3] > 200; _w = np.zeros(_n.shape[:2], np.uint8)                       # the same palm with no shoe on it
cv2.fillPoly(_w, [np.int32([[x / 4 * 16, y / 4 * 16] for x, y in [(535, 640), (625, 575), (790, 570), (815, 670), (690, 720), (545, 705)]])], 255, cv2.LINE_AA, 4); _n[_w > 0] = 0
_n = np.ascontiguousarray(_n); EMPTY = cairo.ImageSurface.create_for_data(_n, cairo.FORMAT_ARGB32, 260, 240); _q = cairo.Context(EMPTY); _q.scale(.25, .25); _q.set_operator(cairo.OPERATOR_DEST_OVER)
def _top(): _q.new_path(); _q.move_to(482, 640); _q.curve_to(560, 636, 610, 672, 690, 672); _q.curve_to(750, 672, 790, 650, 830, 640)
_q.set_operator(cairo.OPERATOR_OVER); _top(); _q.line_to(850, 720); _q.line_to(520, 730); _q.close_path(); _q.set_source_rgb(*[float(v) / 255 for v in B[1080 + 185, 480 + 150, ::-1]]); _q.fill(); _top(); _q.set_source_rgb(.165, .11, .094); _q.set_line_width(17); _q.set_line_cap(1); _q.stroke(); EMPTY.flush()
S0 = (259., 577.); SOLE = (324 - S0[0], 622 - S0[1]); TOP = (327 - S0[0], 613 - S0[1])
def palm(c, sx, sy, a, shoe=True):
    c.save(); c.translate(sx, sy); c.rotate(a); c.translate(-S0[0], -S0[1]); c.scale(.5, .5); c.set_source_surface(ARM if shoe else EMPTY, 480, 1080); c.paint(); c.restore()
def at(sx, sy, a, p=TOP): ca, sa = math.cos(a), math.sin(a); return sx + p[0] * ca - p[1] * sa, sy + p[0] * sa + p[1] * ca
def ik(p, q, l1, l2, side):
    dx, dy = q[0] - p[0], q[1] - p[1]; d = min(math.hypot(dx, dy), (l1 + l2) * .999); h = math.acos(max(-1, min(1, (l1 * l1 + d * d - l2 * l2) / (2 * l1 * d)))); b = math.atan2(dy, dx) + side * h; return p[0] + l1 * math.cos(b), p[1] + l1 * math.sin(b)
