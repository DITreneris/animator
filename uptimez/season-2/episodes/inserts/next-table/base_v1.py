"""Tomas's T1 picture (gemini/T1_take.jpg) made the film's base: the bag taken out (it is our approved prop, a layer that slides), the right table leg as long as the others.
python3 base_v1.py -> art/base.png; with(bag at x, state) is `with_bag`"""
import os, cv2, numpy as np
H_ = os.path.dirname(os.path.abspath(__file__)); INK = (38, 20, 28)


def base():
    a = cv2.imread(os.path.join(H_, "gemini", "T1_take.jpg")); b = a.copy(); y0, y1 = 1700, 1892
    u, v = np.median(a[1682:1697, 1230:1290].reshape(-1, 3), 0), np.median(a[1896:1906, 1230:1320].reshape(-1, 3), 0); g = np.linspace(0, 1, y1 - y0)[:, None, None]
    b[y0:y1, 1143:1449] = (u * (1 - g) + v * g).round().astype(np.uint8)                                                                          # the floor, from its colour above the bag to its colour below
    ov = b.copy(); cv2.line(ov, (1143, 1771), (1449, 1771), (62, 40, 66), 4, cv2.LINE_AA); cv2.line(ov, (1337, 1771), (1357, 1895), (62, 40, 66), 4, cv2.LINE_AA); b = cv2.addWeighted(ov, .55, b, .45, 0)
    b[:y0], b[y1:], b[:, :1143] = a[:y0], a[y1:], a[:, :1143]
    p = [(1337, 1692), (1356, 1828)]                                                                                                              # the chair's leg goes on down to the floor, as her chair's
    for w, c in ((35, INK), (23, (140, 116, 122))): cv2.line(b, p[0], p[1], c, w, cv2.LINE_AA)
    b[:1698, 1143:] = a[:1698, 1143:]
    b[1698:1826, 1143:1156] = a[1688:1698, 1143:1156].mean(0).astype(np.uint8)                                                                    # the chair's back leg behind his
    b[1690:1892, 1156:1201] = a[1690:1892, 1156:1201]; leg = a[1860:1916, 1150:1206].copy(); d = 54                                              # the table's right leg, longer
    b[1892:1892 + d, 1156:1201] = np.repeat(a[1870:1871, 1156:1201], d, 0); tip = a[1870:1917, 1156:1201]; m = np.zeros(tip.shape[:2], np.uint8); cv2.rectangle(m, (0, 0), (44, 22), 255, -1); cv2.circle(m, (22, 22), 22, 255, -1, cv2.LINE_AA)
    k = m[..., None] / 255.; y = 1870 + d; b[y:y + 47, 1156:1201] = (tip * k + b[y:y + 47, 1212:1257] * (1 - k)).astype(np.uint8); return b


if __name__ == "__main__":
    b = base(); cv2.imwrite(os.path.join(H_, "art", "base.png"), b); cv2.imwrite("/tmp/bz.png", np.hstack([cv2.imread(os.path.join(H_, "gemini", "T1_take.jpg"))[1500:2060, 800:1449], b[1500:2060, 800:1449]]))
