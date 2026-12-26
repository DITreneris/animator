"""The surgery of "Dr. Otto" (25 Dec, after the audit): one plate for every shot. Ruby, the chair and the sheet are Tomas's Gemini picture 40a; the room behind is 27c nearer, its small TV raised off Otto's head;
Otto comes from his own sheets (39a), whole, between the wall and the sheet.      python3 wom_01_surgery_v1.py -> board/wom01/surgery_*.png"""
import os
import cv2, numpy as np
import wom_01_surgery_key_v1 as K
E, A, B1, W, HH = K.E, K.A, K.B1 if hasattr(K, "B1") else K.E.B1, 1080, 1920; UP = 215


def tv(im, src, on=None):
    """the set's own small TV, cut from the crop and hung UP px higher on a shorter pole."""
    m = np.zeros((HH, W), np.uint8); cv2.fillPoly(m, [np.int32([(603, 596), (616, 580), (994, 477), (1071, 716), (1064, 740), (700, 782)])], 255); y0 = 440; lay = np.zeros((HH, W, 4), np.uint8); lay[..., :3] = src; lay[..., 3] = cv2.GaussianBlur(m, (3, 3), 0)
    q = np.float32([(629, 609), (968, 526), (1033, 723), (706, 762)])
    if on is not None:
        P = cv2.getPerspectiveTransform(np.float32([(0, 0), (1080, 0), (1080, 608), (0, 608)]), q); g = cv2.warpPerspective(on, P, (W, HH), flags=cv2.INTER_AREA); a = cv2.GaussianBlur(cv2.warpPerspective(np.full(on.shape[:2], 255, np.uint8), P, (W, HH)), (3, 3), 0)[..., None] / 255.; lay[..., :3] = (lay[..., :3] * (1 - a) + g * a).astype(np.uint8)
    lay = np.roll(lay, -UP, 0); a = lay[..., 3:] / 255.; return (im * (1 - a) + lay[..., :3] * a).astype(np.uint8)


def empty(on=None):
    """the room with nobody at the wall; the TV raised, its glass dark or showing `on`."""
    r = K.room(); b = r.copy(); src = r[:, 556:564].mean(1, keepdims=True); m = np.zeros((HH, W), np.uint8); cv2.fillPoly(m, [np.int32([(560, 560), (786, 505), (786, 296), (842, 296), (842, 508), (1010, 466), (1080, 700), (1080, 752), (600, 806)])], 255); m = cv2.GaussianBlur(m, (5, 5), 0)[..., None] / 255.
    b = (b * (1 - m) + np.repeat(src, W, 1) * m).astype(np.uint8); return tv(b, r, E.OFF if on is None else on)


PATIENT = {"40a_ruby": [(0, 960), (300, 960), (372, 1040), (410, 1120), (424, 1178), (462, 1181), (508, 1190), (532, 1198), (620, 1400), (780, 1470), (780, 1600), (0, 1700)]}


def sheet_edge(r, x0=512):
    """the sheet's top line, column by column, smoothed: everything under it is in front of Otto, with one clean ink line."""
    h = cv2.cvtColor(r, cv2.COLOR_BGR2HSV); q = ((h[..., 0] > 98) & (h[..., 0] < 116) & (h[..., 1] > 120)).astype(np.uint8); q[:1120] = 0; q = cv2.morphologyEx(q, cv2.MORPH_OPEN, np.ones((15, 15), np.uint8)); y = np.argmax(q, 0).astype(np.float32); xs = np.arange(x0, W); y = y[x0:]; ok = y > 0; y = np.interp(xs, xs[ok], y[ok]); p = np.pad(y, 12, mode="edge"); y = np.convolve(p, np.ones(25) / 25, "valid"); m = np.zeros((HH, W), np.uint8); cv2.fillPoly(m, [np.int32(np.r_[np.c_[xs, y], [[W, HH], [x0, HH]]])], 255); return m, np.int32(np.c_[xs, y - 2])


def scene(pic, otto=None, on=None, at=(775, 800), z=.95, lean=8):
    """wall, Otto, patient and sheet, in this order."""
    g = cv2.resize(cv2.imread(os.path.join(E.BACK, pic + ".jpg")), (W, HH), interpolation=cv2.INTER_AREA); r = K.room(); im = empty(on); im[1150:1202, 440:540] = np.median(im[1080:1140, 440:540].reshape(-1, 3), 0)
    if otto: o = K.turned(E.cell(*otto), -lean); im = A.put(im, o, z, o.shape[1] / 2 - 12, o.shape[0] / 2 - 232, at)
    m, line = sheet_edge(r); m[1500:] = 255; m[1200:, 430:513] = 255; a = cv2.GaussianBlur(m, (3, 3), 0)[..., None] / 255.; im = (im * (1 - a) + r * a).astype(np.uint8); cv2.polylines(im, [line], False, (32, 34, 40), 7, cv2.LINE_AA); m = np.zeros((HH, W), np.uint8); cv2.fillPoly(m, [np.int32(PATIENT[pic])], 255); d = (cv2.absdiff(g, r).max(2) > 18).astype(np.uint8); d[m == 0] = 0; d = cv2.morphologyEx(cv2.morphologyEx(d, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)), cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8)); d = cv2.dilate(d, np.ones((3, 3), np.uint8)); a = cv2.GaussianBlur(d * 255, (3, 3), 0)[..., None] / 255.; return (im * (1 - a) + g * a).astype(np.uint8)


def client(otto=None, on=None, at=(790, 800), z=.95):
    """the Client's picture 40b is whole, nobody at the wall: only the TV's glass and Otto go in, the sheet in front of him."""
    g = cv2.resize(cv2.imread(os.path.join(E.BACK, "40b_client_B.jpg")), (W, HH), interpolation=cv2.INTER_AREA); im = tv(g, K.room(), E.OFF if on is None else on)
    if otto:
        o = E.cell(*otto); f = A.put(im, o, z, o.shape[1] / 2 - 12, 251, at); m, line = sheet_edge(g); m[1500:] = 255; a = cv2.GaussianBlur(m, (3, 3), 0)[..., None] / 255.; im = (f * (1 - a) + im * a).astype(np.uint8); cv2.polylines(im, [line], False, (32, 34, 40), 7, cv2.LINE_AA)
    return im


CLOSE = (0, 735, 560)
def close(im): return A.zoom(im, *CLOSE)


if __name__ == "__main__":
    D = ("39a_otto_2b_drill_teal", 3); T = [("ruby_blinded", scene("40a_ruby", ("39a_otto_2", 0))), ("ruby_impressed", scene("40a_ruby", ("39a_otto_2", 1), lean=0)), ("client_drill", client(D)), ("client_tv", client(None, E.DON)), ("client_close", close(client()))]
    for n, t in T: cv2.imwrite(os.path.join(E.OUT, "surgery_%s.png" % n), t)
    big = cv2.imread(os.path.join(E.BACK, "40b_client_B.jpg")); cv2.imwrite(os.path.join(E.S2, "gemini-orders", "s2-wom01", "40c_close.png"), A.zoom(big, *CLOSE))
    cv2.imwrite("/tmp/z.png", np.hstack([cv2.resize(t, (600, 1067), interpolation=cv2.INTER_AREA) for n, t in T[2:]]))
