"""Rooms 2 and 3 without a new Gemini order: the painted orange and blue chair backs (gemini/30d_chairs_source.jpg, painted in the
wrong room) on the legs of the bare room's own white chair (30c). Writes 30d_living_2.png (one guest) and 30d_living_3.png (two)."""
import os, cv2, numpy as np
G = os.path.join(os.path.dirname(os.path.abspath(__file__)), "gemini"); K = 1449 / 1080
room = cv2.imread(os.path.join(G, "30c_living_1.jpg")); src = cv2.imread(os.path.join(G, "30d_chairs_source.jpg")); r = lambda v: int(round(v * K))


def back(x0, x1, blue, scale):
    p = src[r(1212):r(1354), r(x0):r(x1)].astype(int); b, g, rr = p[..., 0], p[..., 1], p[..., 2]
    m = ((b > 95) & (b >= rr) if blue else (rr > 130) & (rr > b + 60)).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((9, 9), np.uint8)))   # legs out
    m = (lab == 1 + np.argmax(st[1:, 4])).astype(np.uint8); cn, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    m = cv2.fillPoly(np.zeros_like(m), [cv2.convexHull(np.vstack(cn))], 1); o = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15)))
    p = p.astype(np.uint8); p[(o > 0) & (m == 0)] = (24, 20, 30); ys, xs = np.nonzero(o); s = np.s_[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    f = lambda i: cv2.resize(i, None, fx=scale, fy=scale, interpolation=cv2.INTER_CUBIC)
    return f(p[s]), np.clip(f(cv2.GaussianBlur(o[s].astype(np.float32), (3, 3), 0)), 0, 1)


def chair(img, cx, part, top=1127, foot=1458):
    p, a = part; h, w = a.shape; x, y = r(cx) - w // 2, r(top); legs = [(162, 188), (397, 424)]
    pos = [r(cx) - int(w * 0.40), r(cx) + int(w * 0.40)]; sh = np.zeros(img.shape[:2], np.float32); dx, dy = r(-22), r(36)
    sh[y + dy:y + dy + h, x + dx:x + dx + w] = a
    for c in pos:
        sh[y + h:r(foot), c + dx - r(9):c + dx + r(9)] = 1
    sh[r(foot):] = 0; img[:] = (img * (1 - 0.17 * cv2.GaussianBlur(sh, (5, 5), 0)[..., None])).astype(np.uint8)
    for (l0, l1), c in zip(legs, pos):
        t = room[r(1306):r(foot), r(l0):r(l1)]; hh, ww = t.shape[:2]; img[r(foot) - hh:r(foot), c - ww // 2:c - ww // 2 + ww] = t
        img[y + h - 12:r(foot) - hh, c - ww // 2:c - ww // 2 + ww] = t[:1]
    q = img[y:y + h, x:x + w]; q[:] = (q * (1 - a[..., None]) + p * a[..., None]).astype(np.uint8)


if __name__ == "__main__":
    two = room.copy(); chair(two, 735, back(420, 662, False, 1.32)); cv2.imwrite(os.path.join(G, "30d_living_2.png"), two)
    three = room.copy(); chair(three, 580, back(420, 662, False, 1.12), 1134); chair(three, 845, back(766, 1008, True, 1.12), 1134); cv2.imwrite(os.path.join(G, "30d_living_3.png"), three)
