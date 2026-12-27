"""Work frame for Gemini order 49c: Cain four times behind his white table (Crisis Management, shots 9-11). Body: characters/politician/turn_03.png; hands: Benny's from benny_bow/keys_A.jpg (a guide for Gemini, never film).
python3 frames_49c.py -> 49c_cain_table.png"""
import os, cv2, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); S = os.path.join(H, "..", ".."); N = 1024; T = 850
k = cv2.imread(S + "/characters/new_faces_library/benny_bow/keys_A.jpg"); hand = []
for sx, sy, x0 in ((290, 850, 225), (735, 850, 615)):
    c = k[790:925, x0:x0 + 190].copy(); hsv = cv2.cvtColor(c, cv2.COLOR_BGR2HSV); v = c.astype(int); skin = ((v[..., 2] > 215) & (v[..., 0] > 110) & (v[..., 0] < 200) & (v[..., 2] - v[..., 0] > 40)).astype(np.uint8)
    n, l, st, ce = cv2.connectedComponentsWithStats(skin); m = np.uint8(np.isin(l, [i for i in range(1, n) if st[i, 4] > 250 and ce[i, 1] > 50])); m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8)); m = cv2.dilate(m, cv2.getStructuringElement(2, (15, 15))); hand.append(np.dstack([c, cv2.GaussianBlur(m * 255, (3, 3), 0)]))
f = cv2.imread(S + "/characters/politician/turn_03.png", -1)[55:737, 202:440]; K = 2.2; f = cv2.resize(f, None, fx=K, fy=K, interpolation=cv2.INTER_CUBIC); INK = (28, 28, 43)


def put(im, a, x, y):
    h, w = a.shape[:2]; h = min(h, im.shape[0] - y); q = im[y:y + h, x:x + w]; m = a[:h, :, 3:] / 255.; q[:] = q * (1 - m) + a[:h, :, :3] * m


cell = np.full((N, N, 3), (208, 212, 214), np.uint8); top = T - 700; put(cell, f[:700], 512 - f.shape[1] // 2, top)
cv2.rectangle(cell, (0, T), (N, N), (226, 236, 241), -1); cv2.line(cell, (0, T), (N, T), INK, 7); cv2.line(cell, (0, T + 66), (N, T + 66), INK, 5); cell[T + 69:] = (206, 214, 220)
for s, col, h in ((-1, (182, 92, 48), hand[0]), (1, (48, 48, 214), hand[1])):                     # the forearm comes to us over the table's edge: sleeve, white cuff, hand
    X = lambda *q: np.int32([(512 + s * x, T + y) for x, y in q]); P = X((150, -180), (190, -160), (222, -118), (246, -50), (240, 2), (158, 2), (150, -90)); cv2.fillPoly(cell, [P], col, cv2.LINE_AA); cv2.polylines(cell, [P], True, INK, 6, cv2.LINE_AA)
    c = X((248, -16), (150, 12)); cv2.rectangle(cell, c[0].tolist(), c[1].tolist(), (250, 250, 250), -1); cv2.rectangle(cell, c[0].tolist(), c[1].tolist(), INK, 5); put(cell, h, 512 + s * 199 - 95 + s * -8, T - 34)
im = np.vstack([np.hstack([cell, cell])] * 2); cv2.line(im, (N, 0), (N, 2 * N), INK, 6); cv2.line(im, (0, N), (2 * N, N), INK, 6); cv2.imwrite(H + "/49c_cain_table.png", im); cv2.imwrite("/tmp/cell.png", cell)
