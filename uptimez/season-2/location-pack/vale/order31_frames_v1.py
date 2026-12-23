"""The work frames for Gemini order 31: one character four times (2 x 2, 2048 px) behind the same table edge, so Gemini only changes arms and mouths."""
import os, sys, cv2, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); import vale_set_v2 as V
V.cast  # noqa
P = V.cast(); import wom_board_v1 as B
L = os.path.join(V.S2, "characters", "new_faces_library", "bodies_v2"); OUT = os.path.join(V.S2, "gemini-orders", "s2-vale"); C, T = 1024, 850


def put(img, im, x0, y0, y1=None):
    h, w = im.shape[:2]; h = min(h, (y1 or C) - y0); p = im[:h]; a = p[..., 3:] / 255.0; img[y0:y0 + h, x0:x0 + w] = (img[y0:y0 + h, x0:x0 + w] * (1 - a) + p[..., :3] * a).astype(np.uint8)


def cell(fig, cut, height, hands=None, crown=False):
    c = np.full((C, C, 3), (206, 211, 214), np.uint8); k = height / (fig.shape[0] * cut); f = lambda i: cv2.resize(i, None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC)
    im = f(fig); y0 = T - height; a = im[: int(height * 0.35), :, 3]; xs = np.nonzero(a.max(0) > 128)[0]; x0 = C // 2 - (xs.min() + xs.max()) // 2
    if crown:                                                                                                       # his sheet cuts the hair flat: a rounded top
        r = np.nonzero(im[34, :, 3] > 128)[0]; cx, rx = x0 + (r.min() + r.max()) // 2, (r.max() - r.min()) // 2; cv2.ellipse(c, (cx, y0 + 36), (rx, 58), 0, 180, 360, (22, 16, 20), -1, cv2.LINE_AA)
    put(c, im, x0, y0, T); cv2.rectangle(c, (0, T), (C, C), (33, 52, 92), -1); cv2.rectangle(c, (0, T), (C, T + 64), (48, 74, 128), -1); cv2.rectangle(c, (0, T - 3), (C, T + 3), (22, 24, 34), -1); cv2.rectangle(c, (0, T + 62), (C, T + 67), (22, 24, 34), -1)
    if hands is not None:
        h = f(hands); u = T - y0 - 60; put(c, h[u:], x0, y0 + u)
    cv2.rectangle(c, (0, 0), (C - 1, C - 1), (40, 36, 40), 6); return c


v = P["vale"]
S = {"31_vale_table": cell(v["im"], v["cut"]["living"], 720, v["hands"], True), "31_flora_table": cell(B.cell(os.path.join(L, "flora_01-08.jpg"), 2, 4, 7), 0.66, 650), "31_otto_table": cell(B.cell(os.path.join(L, "otto_01-08.jpg"), 2, 4, 0), 0.72, 690)}
for n, c in S.items():
    cv2.imwrite(os.path.join(OUT, n + ".png"), np.vstack([np.hstack([c, c])] * 2))
cv2.imwrite("/tmp/f.png", np.hstack([cv2.resize(c, (640, 640), interpolation=cv2.INTER_AREA) for c in S.values()]))
r = cv2.imread(os.path.join(H, "work_plates", "L5.png")); cv2.imwrite(os.path.join(OUT, "31_props_style.png"), r)
