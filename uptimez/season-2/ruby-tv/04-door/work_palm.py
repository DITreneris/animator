"""Gemini order 2: the guard's palm on the lens. python3 work_palm.py <uptimez repo> <work dir>"""
import cv2, sys, cairo, numpy as np
INK = (.15, .11, .09); N = 2048; K = 9.6
a = cv2.imread(sys.argv[1] + '/the-blueprint/rough_work/pic_hands/father_gemini/library_v1/father_library_B_gestures.png')[130:313, 1060:1254]
a = cv2.resize(a, None, fx=6, fy=6, interpolation=cv2.INTER_CUBIC); SK = tuple(int(v) for v in np.median(a[700:800, 560:760].reshape(-1, 3), 0))
cv2.fillPoly(a, [np.array([(733, 470), (775, 462), (888, 500), (890, 560), (868, 622), (730, 585)])], SK, cv2.LINE_AA); cv2.polylines(a, [np.array([(808, 325), (796, 440), (784, 522)])], False, (8, 12, 22), 20, cv2.LINE_AA)      # Father's ring off; the gap between the two fingers goes on
q = a.astype(int); m = ((q[..., 2] > 190) & (q[..., 1] > 140) & (q[..., 0] > 100) & (q[..., 2] - q[..., 0] > 45)).astype(np.uint8); m[:, :145] = 0; m[:105, :300] = 0; m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((25, 25), np.uint8)); n, l, st, _ = cv2.connectedComponentsWithStats(m); m = (l == 1 + st[1:, 4].argmax()).astype(np.uint8); m = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (35, 35))); h = np.dstack([a, cv2.GaussianBlur(m * 255, (5, 5), 0)])
o = np.full((N, N, 3), (255, 0, 255), np.uint8); sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, N, N); c = cairo.Context(sf); c.set_line_join(1)
for P, col in (([(690, 1610), (1370, 1610), (1540, 2100), (560, 2100)], (.085, .085, .10)), ([(712, 1500), (1352, 1500), (1386, 1640), (674, 1640)], (.98, .97, .94)), ([(800, 1380), (1260, 1380), (1275, 1510), (785, 1510)], tuple(v / 255 for v in SK[::-1]))): c.new_path(); [c.line_to(*p) for p in P]; c.close_path(); c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(26); c.stroke()
z = np.ndarray((N, N, 4), np.uint8, sf.get_data()); al = z[..., 3:] / 255.; o = (o * (1 - al) + z[..., :3]).astype(np.uint8); k = K / 6; z = cv2.warpAffine(h, np.float32([[k, 0, 1024 - 590 * k], [0, k, 100 - 105 * k]]), (N, N), flags=cv2.INTER_CUBIC); al = z[..., 3:] / 255.; o = (o * (1 - al) + z[..., :3] * al).astype(np.uint8)
cv2.imwrite(sys.argv[2] + '/guard_palm_work.png', o)
