"""*My Turn*, order 62: Vale alone on green at his table, both palms down, for the clip where one finger starts to tap. 1920x1080.
  python3 green_vale_v1.py <out.png>"""
import sys, cv2, numpy as np
from key_v2 import vale, put, size, NF
Z = 1.36                                    # drawn larger, then brought down, so the outlines stay clean
W, H = 1920, 1080
im = np.zeros((int(H * Z), int(W * Z), 3), np.uint8); im[:] = (0, 200, 0)
q = vale(); q[..., 3] = cv2.erode(q[..., 3], np.ones((5, 5), np.uint8)); k = .84
g = 1.74 * k / .70; hh = int(300 * g); X = int(W * Z / 2) - int(740 * k); top = 46; Y = top + hh - int((946 - 512) * k / .70); T = Y + int(1234 * k)
cv2.rectangle(im, (0, T), (im.shape[1], im.shape[0]), (51, 74, 115), -1); cv2.line(im, (0, T), (im.shape[1], T), (14, 20, 28), 10)
v = size(q, int(q.shape[0] * k)); v[:int((876 - 512) * k / .70), :, 3] = 0; put(im, v, X, Y)
f = cv2.imread(NF + "/vale/37.png", -1)[10:310, 27:294]; put(im, size(f, hh), X + int((551 - 22) * k / .70) - int(133 * g), top)
print("table", T / Z, "head", top / Z)
cv2.imwrite(sys.argv[1], cv2.resize(im, (W, H), interpolation=cv2.INTER_AREA))
