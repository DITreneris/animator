"""Dr. Otto, 6d-6e again (Tomas 25 Dec 12:09, "A"): the TV comes on with OTTO'S OWN AD, the real Otto under it, dusty, the same smile; then the Client, eyes on him: "Don. He buys ads. Sell him."
    RW=/tmp/rw E02_CUT=... python3 wom_01_end_v7.py -> board/wom01/v7_*.png"""
import os
import cv2, numpy as np
import wom_01_board_v6 as B
S, E, A, F, W, HH = B.S, B.E, B.A, B.F, 1080, 1920


def ad(): return cv2.resize(B.show()[250:872, 0:1080], (1080, 608), interpolation=cv2.INTER_AREA)


def dusty(o):
    """plaster on his hair, band and shoulders: a pale film that follows the drawing, heavier on top."""
    c = o[..., :3].astype(np.float32); h = o.shape[0]; yy = np.arange(h, dtype=np.float32)[:, None]; n = cv2.GaussianBlur(np.random.default_rng(5).random(o.shape[:2]).astype(np.float32), (0, 0), 9); n = np.clip((n - .5) * 9 + .55, 0, 1)
    ink = np.clip((cv2.GaussianBlur(cv2.erode(c.max(2), np.ones((3, 3))), (0, 0), 1) - 34) / 26, 0, 1) * (cv2.erode(o[..., 3], np.ones((9, 9))) > 200); k = np.minimum(.8, (np.clip(1 - yy / (h * .22), 0, 1) * 1.15 + np.clip(1 - np.abs(yy - h * .60) / (h * .12), 0, 1) * .7) * n * ink); q = o.copy(); q[..., :3] = (c * (1 - k[..., None]) + np.float32((222, 230, 232)) * k[..., None]).astype(np.uint8); return q


def tv_otto(on=1):
    im = F.V.s2_tv.on_plate(A.zoom(S.empty(), 176, 520, 140, 6), ad() if on else E.OFF, hang=True); z = 1.24; im = cv2.warpAffine(im, np.float32([[z, 0, 540 - 541 * z], [0, z, 600 - 486 * z]]), (W, HH), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    o = dusty(E.cell("39a_otto_2b_drill_teal", 2)); im = A.put(im, o, 1.72, o.shape[1] / 2 - 12, 0, (540, 985)); return F.bits(im, [(625, 1146, 3.4, .3, 0), (472, 1287, 1.9, .5, 0), (365, 1790, 2.4, 2.0, 0)])      # the chip is still on his mirror (6b)


EYES = [(376, 834), (503, 741)]
def look(im, dx, dy):
    """both pupils moved inside the whites."""
    im = im.copy()
    for x, y in EYES:
        w = im[y - 40:y + 41, x - 40:x + 41]; d = (w.max(2) < 120).astype(np.uint8); n, l, st, ce = cv2.connectedComponentsWithStats(d); i = l[40, 40]
        if not i: r = min(range(1, n), key=lambda j: np.hypot(*(ce[j] - 40))); i = r
        cx, cy = ce[i] + (x - 40, y - 40); rad = max(st[i][2], st[i][3]) / 2; print("pupil", cx, cy, rad)
        cv2.circle(im, (int(cx), int(cy)), int(rad + 4), (253, 254, 254), -1, cv2.LINE_AA); cv2.circle(im, (int(cx + dx), int(cy + dy)), int(round(rad)), (12, 14, 22), -1, cv2.LINE_AA)
    return im


def client(text, dx=0, dy=0):
    im = B.near(1); im = look(im, dx, dy) if dx or dy else im; return A.say(im, text, (430, 800, 300), (560, 915), (600, 1090))


if __name__ == "__main__":
    L = [("6d_otto_ad", tv_otto()), ("6e_don_he_buys_ads", client("Don. He buys ads.", 17, -13)), ("6e_sell_him", client("Sell him."))]
    for n, i in L: cv2.imwrite(os.path.join(E.OUT, "v7_%s.png" % n), i)
    cv2.imwrite("/tmp/Dr_Otto_6d_6e_v7.png", np.hstack([cv2.copyMakeBorder(cv2.resize(i, (720, 1280), interpolation=cv2.INTER_AREA), 8, 8, 8, 8, cv2.BORDER_CONSTANT, value=(255, 255, 255)) for _, i in L]))
