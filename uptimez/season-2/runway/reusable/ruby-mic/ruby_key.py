"""The drawing the rig is cut from: frame 80 of the Gemini take (1280x720, green) on clear ground, 1920x1080.
python3 ruby_key.py <take.mp4> -> ruby_mic_listen.png"""
import cv2, numpy as np, sys, os
O = os.path.dirname(os.path.abspath(__file__)) + '/'
def read(p):
    v = cv2.VideoCapture(p); F = []
    while 1:
        ok, f = v.read()
        if not ok: return F
        F.append(f)
def tidy(f):
    """the chain and the crease she does not have in the canon."""
    o = f.copy(); q = f.astype(int); m = np.zeros(f.shape[:2], np.uint8); g = (q[..., 2] - q[..., 0] > 60) & (q[..., 1] > 95) & (np.abs(q - (143, 184, 238)).max(2) > 22) & (q[..., 2] > 130)
    m[362:420, 505:600] = g[362:420, 505:600]; m[455:498, 532:568] = g[455:498, 532:568]; m[m > 0] = 255; m = cv2.dilate(m, np.ones((5, 5), np.uint8)); m[cv2.dilate((f.max(2) < 120).astype(np.uint8), np.ones((7, 7), np.uint8)) > 0] = 0; a = cv2.GaussianBlur(m, (3, 3), 0)[..., None] / 255.; return (o * (1 - a) + np.median(f[425:450, 535:565].reshape(-1, 3), 0) * a).astype(np.uint8)
def key(f):
    f = cv2.resize(tidy(f), (1920, 1080), interpolation=cv2.INTER_LANCZOS4).astype(np.float32); b, g, r = cv2.split(f); d = g - np.maximum(r, b); a = cv2.GaussianBlur(1 - np.clip((d - 14) / 56, 0, 1), (3, 3), 0); g = np.minimum(g, np.maximum(r, b)); a = (a * 255).astype(np.uint8); n, l, z, _ = cv2.connectedComponentsWithStats((a > 60).astype(np.uint8)); a[(l != 1 + z[1:, 4].argmax()) & (l > 0)] = 0; return np.dstack([cv2.merge([b, g, r]).clip(0, 255).astype(np.uint8), a])
if __name__ == '__main__':
    cv2.imwrite(O + 'ruby_mic_listen.png', key(read(sys.argv[1])[80]))
