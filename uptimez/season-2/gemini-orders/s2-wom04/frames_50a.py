"""Work frame for Gemini order 50a (The Official Photo): Vale and Cain side by side, waist up, the same pair in all four cells. Run from uptimez/season-2."""
import cv2, numpy as np
def cut(i, tol=16):
    m = np.zeros((i.shape[0] + 2, i.shape[1] + 2), np.uint8); f = i.copy()
    for p in ((4, 60), (i.shape[1] - 5, 60), (4, i.shape[0] // 2), (i.shape[1] - 5, i.shape[0] // 2)): cv2.floodFill(f, m, p, 0, (tol,) * 3, (tol,) * 3, 4 | cv2.FLOODFILL_FIXED_RANGE | (255 << 8))
    a = cv2.GaussianBlur(cv2.erode(255 - m[1:-1, 1:-1], np.ones((3, 3), np.uint8)), (3, 3), 0); return np.dstack([i, a])
s = cv2.imread("characters/new_faces_library/bodies_v2/vale_01-08.jpg"); v = s[4:718, 6:636].copy(); v[:95, :95] = v[110, 20]; v = cut(v); v[:, :60, 3] = 0; v[:4, :, 3] = 0; v[:, -4:, 3] = 0; c = cv2.imread("characters/politician/turn_03.png", -1)
def put(o, f, k, x, y):
    f = f.astype(np.float32); f[..., :3] *= f[..., 3:] / 255.; M = np.float32([[k, 0, x], [0, k, y]]); g = cv2.warpAffine(f, M, (1024, 1024), flags=cv2.INTER_CUBIC).clip(0, 255); o[:] = o * (1 - g[..., 3:] / 255.) + g[..., :3]
def cell():
    o = np.full((1024, 1024, 3), (208, 212, 214), np.float32); put(o, v, KV, *PV); put(o, c, KC, *PC); return np.uint8(o.clip(0, 255))
KV, PV, KC, PC = 1.18, (-40, 175), 2.02, (76, 20)
if __name__ == "__main__":
    q = cell(); cv2.ellipse(q, (334, 214), (72, 41), 0, 180, 360, (30, 22, 20), 9, cv2.LINE_AA); cv2.rectangle(q, (0, 0), (1023, 1023), (30, 26, 36), 6); o = np.vstack([np.hstack([q, q])] * 2); cv2.imwrite("gemini-orders/s2-wom04/50a_hug.png", o); cv2.imwrite("/tmp/q.png", q)
