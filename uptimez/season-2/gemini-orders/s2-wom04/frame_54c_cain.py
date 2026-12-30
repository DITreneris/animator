"""54c: the start picture for Cain's clip: library pose politician/bow/04 whole, larger and cleaned, at a desk of a darker green on flat green (both are keyed out)."""
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, "../../episodes/inserts/word-of-mouth"))
import cv2, numpy as np
import wom_03_props_v1 as K
G, D, LN = (70, 205, 60), (52, 160, 46), (30, 92, 26); DESK = 1500
m, ln = K.cain(4, 4.); rgb = m[..., :3].copy()
for _ in range(3): rgb = cv2.bilateralFilter(rgb, 11, 34, 9)
b = cv2.GaussianBlur(rgb, (0, 0), 3.2); rgb = np.uint8(np.clip(rgb * 2.1 - b * 1.1, 0, 255)); k = .86; s = lambda i: cv2.resize(i, None, fx=k, fy=k, interpolation=cv2.INTER_AREA)
a = cv2.GaussianBlur(np.float32(m[..., 3]), (0, 0), 7); u = np.uint8(a > 127); c, _ = cv2.findContours(u, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
cv2.drawContours(rgb, c, -1, (18, 10, 30), 11, cv2.LINE_AA); u = u * 255; rgb, a, ln = s(rgb), cv2.GaussianBlur(s(u), (3, 3), 0)[..., None] / 255., ln * k - 9; o = np.zeros((1920, 1080, 3), np.uint8); o[:] = G; o[DESK:] = D; o[DESK - 5:DESK + 5] = LN
h, w = rgb.shape[:2]; y, x = int(DESK - ln), (1080 - w) // 2; r = o[y:y + h, x:x + w]; r[:] = np.uint8(r * (1 - a) + rgb * a)
cv2.imwrite(sys.argv[1], o)
