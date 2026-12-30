"""The Client in his chair, alone on green, 16:9: the first frame for a Gemini clip (Tomas 30 Dec: the code sway throws him out of the film).
48 take 1 (Gemini) without Don; what Don's fist and nose hid (the near knee, the chair, the post, the armrest's end) is drawn on.
  python3 e04_client_green_v1.py <out.png>"""
import sys, os, cv2, cairo, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); GREEN = (64, 177, 0)
im = cv2.imread(os.path.join(HERE, "set/set_gemini/office/48_take1.jpg")); H, W = im.shape[:2]; S = W / 1080.
src = im.copy(); px = lambda x, y, r=5: np.median(src[int((y - r) * S):int((y + r) * S), int((x - r) * S):int((x + r) * S)].reshape(-1, 3), 0)
def draw(im, fn):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s); c.scale(S, S); c.set_line_cap(1); c.set_line_join(1); fn(c); s.flush(); a = np.ndarray((H, W, 4), np.uint8, s.get_data()).astype(np.float32); return (im * (1 - a[..., 3:] / 255) + a[..., :3]).clip(0, 255).astype(np.uint8)
rgb = lambda c, v: c.set_source_rgb(*[float(q) / 255 for q in v[::-1]]); INK = px(700, 1364, 2) if False else np.float32([20, 20, 38])
def poly(c, p): c.move_to(*p[0]); [c.line_to(*q) for q in p[1:]]; c.close_path()
def line(c, p, w=8): c.move_to(*p[0]); [c.line_to(*q) for q in p[1:]]; rgb(c, INK); c.set_line_width(w); c.stroke()
row = cv2.GaussianBlur(np.median(im[:, int(850 * S):int(875 * S)], 1).astype(np.float32)[:, None], (1, 1), 0); y0 = int(840 * S); row[y0:] = np.median(im[int(700 * S):y0, int(850 * S):int(875 * S)].reshape(-1, 3), 0); wall = row[y0, 0]
def paint(c):
    rgb(c, wall); poly(c, [(809, 838), (809, 1020), (799, 1040), (797, 1106), (832, 1108), (860, 1164), (860, 1190), (726, 1190), (726, 1366), (1082, 1366), (1082, 838)]); c.fill()
    rgb(c, px(700, 1240)); poly(c, [(668, 1230), (722, 1230), (725, 1366), (668, 1366)]); c.fill(); line(c, [(722, 1240), (725, 1300), (725, 1366)])
    g = px(775, 1220); rgb(c, g); poly(c, [(758, 1186), (797, 1186), (795, 1366), (755, 1366)]); c.fill(); line(c, [(757, 1184), (752, 1366)]); line(c, [(798, 1184), (794, 1366)])
    rgb(c, px(810, 1130, 3)); poly(c, [(776, 1114), (828, 1114), (842, 1151), (757, 1151)]); c.fill(); rgb(c, px(800, 1165, 3)); poly(c, [(757, 1153), (842, 1153), (853, 1166), (853, 1181), (753, 1181)]); c.fill(); line(c, [(757, 1152), (841, 1152)], 3); line(c, [(776, 1111), (829, 1112), (854, 1166), (854, 1183), (750, 1183)])
    navy = px(600, 1178, 4); rgb(c, navy); poly(c, [(521, 1366), (529, 1242), (504, 1232), (502, 1206), (535, 1186), (558, 1186), (640, 1200), (669, 1230), (669, 1366)]); c.fill(); rgb(c, px(512, 1330, 3)); poly(c, [(500, 1366), (516, 1238), (531, 1238), (521, 1366)]); c.fill()
    line(c, [(664, 1196), (670, 1230), (671, 1290), (671, 1366)]); line(c, [(495, 1366), (504, 1300), (514, 1244), (524, 1212)])
pen = np.zeros((H, W), np.uint8); cv2.fillPoly(pen, [np.int32(np.float32([(470, 1150), (503, 1157), (528, 1180), (552, 1209), (571, 1232), (579, 1237), (594, 1262), (590, 1263), (560, 1246), (528, 1225), (502, 1201), (478, 1183)]) * S)], 255, cv2.LINE_AA); k = pen[..., None] / 255.
out = draw(im, paint); out = (out * (1 - k) + src * k).astype(np.uint8); out = draw(out, lambda c: (line(c, [(526, 1178), (552, 1206), (570, 1230), (579, 1236), (595, 1264)], 5), line(c, [(503, 1203), (529, 1226), (560, 1247), (595, 1264)], 5))); b = int(1357 * S)
d = (np.abs(out.astype(int) - row).max(2) > 15).astype(np.uint8); d[:int(300 * S)] = 0; d[b:] = 0; d[:, int(866 * S):] = 0; f = cv2.morphologyEx(d, cv2.MORPH_CLOSE, np.ones((41, 1), np.uint8)); l, r = int(150 * S), int(740 * S); f[:, :l] = d[:, :l]; f[:, r:] = d[:, r:]
n, lab, st, _ = cv2.connectedComponentsWithStats(cv2.morphologyEx(f, cv2.MORPH_OPEN, np.ones((9, 9), np.uint8))); m = (lab == 1 + np.argmax(st[1:, 4])).astype(np.uint8)
t = int(798 * S); m[:t, :int(170 * S)] = 0; m[:t, int(734 * S):] = 0; inv = 1 - m; n, lab, st, _ = cv2.connectedComponentsWithStats(inv); [m.__setitem__(lab == i, 1) for i in range(1, n) if st[i, 4] < 300000]
hole = (np.abs(out.astype(int) - wall).max(2) < 26).astype(np.uint8); hole[:int(1264 * S)] = 0; hole = cv2.morphologyEx(hole, cv2.MORPH_OPEN, np.ones((7, 7), np.uint8)); n, lab, st, _ = cv2.connectedComponentsWithStats(hole); [m.__setitem__(cv2.dilate((lab == i).astype(np.uint8), np.ones((5, 5), np.uint8)) > 0, 0) for i in range(1, n) if st[i, 4] > 900]
a = np.clip((cv2.GaussianBlur(m.astype(np.float32), (0, 0), 1.6) - .5) * 2.2 + .42, 0, 1)[..., None]; g = (out * a + np.float32(GREEN) * (1 - a)).astype(np.uint8)
z = 1040 / (b - 352 * S); X = 430 * S; M = np.float32([[z, 0, 960 - X * z], [0, z, 1080 - b * z]]); q = cv2.warpAffine(cv2.GaussianBlur(g, (0, 0), .4), M, (1920, 1080), flags=cv2.INTER_AREA, borderValue=GREEN); cv2.imwrite(sys.argv[1], q)
