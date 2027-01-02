"""E08: E04's office with Don painted out, the green key, and put() for a drawing on a picture."""
import paths, cv2, numpy as np
W, H = 1080, 1920
def plate():
    a = cv2.resize(cv2.imread(paths.OFFICE + "47_take1.jpg"), (W, H), interpolation=cv2.INTER_AREA); p = a.copy()
    y0 = 1296                                                                                   # the desk's far edge
    col = cv2.GaussianBlur(a[:, 322:334].mean(1, keepdims=True).astype(np.uint8), (1, 3), 0); p[720:y0 + 8, 330:760] = col[720:y0 + 8]          # the window and wall behind him
    p[930:, 540:] = p[930:, :540][:, ::-1]                                                        # the right half is the left one, mirrored
    p[720:930, 700:1000] = np.where((np.abs(p[720:930, 700:1000].astype(int) - a[720:930, 700:1000]) > 0), p[720:930, 700:1000], a[720:930, 700:1000]); return p
def green(x):
    f = x.astype(np.float32); d = f[..., 1] - np.maximum(f[..., 0], f[..., 2]); a = 1 - np.clip((cv2.GaussianBlur(d, (0, 0), .8) - 14) / 70, 0, 1); f[..., 1] = np.minimum(f[..., 1], np.maximum(f[..., 0], f[..., 2]) + 6); return np.dstack([f, a * 255]).astype(np.uint8)
def put(p, q, x, y, k):
    M = np.float32([[k, 0, x], [0, k, y]]); a = q[..., 3:].astype(np.float32) / 255; c = cv2.warpAffine(np.dstack([q[..., :3] * a, a * 255]), M, (W, H), flags=cv2.INTER_AREA if k < 1 else cv2.INTER_CUBIC); return np.clip(p * (1 - c[..., 3:] / 255) + c[..., :3], 0, 255).astype(np.uint8)
