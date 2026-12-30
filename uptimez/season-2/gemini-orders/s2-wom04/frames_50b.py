"""50b work frame: Mr. Vale's own arm (bodies_v2/vale_01-08.jpg, pose 2) four times on grey. Run from uptimez/season-2."""
import cv2, numpy as np
G = (207, 212, 214)
a = cv2.imread('characters/new_faces_library/bodies_v2/vale_01-08.jpg')
a = a[250:350, 648:858]
bg = np.median(a[:8, 120:].reshape(-1, 3), 0)
m = (np.abs(a.astype(int) - bg).sum(2) > 42).astype(np.uint8)
m[:, :5] = 0  # the sheet's cell line
n, lab, st, _ = cv2.connectedComponentsWithStats(m)
m = (lab == 1 + st[1:, 4].argmax()).astype(np.uint8)
c, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
m = cv2.drawContours(np.zeros_like(m), c, -1, 1, -1)
K = 3.4
A = cv2.resize(a, None, fx=K, fy=K, interpolation=cv2.INTER_CUBIC)
M = cv2.GaussianBlur(cv2.resize(m * 255, (A.shape[1], A.shape[0]), interpolation=cv2.INTER_CUBIC), (0, 0), 1.6)[..., None] / 255.
q = np.full((1024, 1024, 3), G, np.uint8)
h, w = A.shape[:2]; x, y = 1024 - w, 512 - h // 2
q[y:y+h, x:] = (q[y:y+h, x:] * (1 - M) + A * M).astype(np.uint8)
cv2.rectangle(q, (0, 0), (1023, 1023), (30, 22, 20), 4)
cv2.imwrite('gemini-orders/s2-wom04/50b_brush.png', np.vstack([np.hstack([q, q])] * 2))
