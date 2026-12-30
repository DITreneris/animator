"""Mr. Vale's finger to his lips as a movement, and Ruby's glass phases. Nothing is redrawn: his forearm and hand are cut off Tomas's own "hush" picture and turned about the elbow over the clean torso of "look" and the clean face of "remote"; Ruby's phases are the whole cells of ruby_16_poses."""
import cv2, numpy as np, poses_v1 as P
from functools import lru_cache
ELB = (332, 640)
ARM = [(300, 604), (398, 520), (446, 477), (449, 484), (468, 439), (479, 398), (489, 388), (499, 350), (504, 318), (510, 305), (518, 301), (526, 305), (531, 318), (529, 345), (523, 378), (548, 384), (560, 397), (571, 395), (584, 407), (578, 424), (558, 456), (547, 478), (533, 488), (500, 512), (497, 536), (396, 642), (358, 680), (330, 692), (300, 684), (284, 662), (281, 636)]
def poly(sh, pts, grow=0, soft=.8):
    m = np.zeros(sh[:2], np.uint8); cv2.fillPoly(m, [np.int32(pts)], 255, cv2.LINE_AA)
    if grow: m = cv2.dilate(m, P.EL(grow))
    return cv2.GaussianBlur(m, (0, 0), soft).astype(np.float32) / 255
mix = lambda a, b, m: (a * (1 - m[..., None]) + b * m[..., None]).round().astype(np.uint8)
def shift(n, dx, dy):
    a, m = P.vale(n); A = np.float32([[1, 0, dx], [0, 1, dy]]); s = (a.shape[1], a.shape[0]); return cv2.warpAffine(a, A, s, borderMode=cv2.BORDER_REPLICATE), cv2.warpAffine(m, A, s)
@lru_cache(None)
def base():
    """hush without the arm: her face from remote, his chest from look, the upper sleeve his own"""
    a, m = [x.copy() for x in P.vale("hush")]; h, w = a.shape[:2]; r, _ = shift("remote", -7, 0); r = r[:h, :w] if r.shape[1] >= w else cv2.copyMakeBorder(r, 0, 0, 0, w - r.shape[1], cv2.BORDER_REPLICATE)
    k, _ = shift("look", 0, -10); k = cv2.copyMakeBorder(k, 0, max(0, h - k.shape[0]), 0, max(0, w - k.shape[1]), cv2.BORDER_REPLICATE)[:h, :w]; q = poly(a.shape, [(440, 290), (590, 290), (590, 376), (440, 376)], 0, 3); a = mix(a, r, q)                       # mouth and chin
    a = mix(a, r, poly(a.shape, [(425, 368), (590, 368), (590, 425), (425, 425)])); a = mix(a, k, poly(a.shape, [(398, 425), (640, 425), (640, 560), (560, 600), (398, 600)]))
    suit = np.median(a[600:660, 320:380].reshape(-1, 3), 0); suit = np.median(P.vale("look")[0][440:480, 330:380].reshape(-1, 3), 0)
    f = poly(a.shape, [(296, 612), (310, 580), (384, 486), (398, 486), (398, 640), (384, 640), (330, 676), (300, 660)], 0, 1.2); a = mix(a, np.full_like(a, suit.astype(np.uint8)), f)
    return a, m
@lru_cache(None)
def arm():
    """his arm; the scarf's teal at its edge is not his"""
    a, m = P.vale("hush"); i = a.astype(int); teal = cv2.dilate(((i[..., 0] - i[..., 2] > 45) & (i[..., 1] - i[..., 2] > 45)).astype(np.uint8), P.EL(3)); return a, cv2.GaussianBlur(poly(a.shape, ARM, 5) * (1 - teal), (0, 0), .7)
@lru_cache(None)
def vale_raise(deg):
    """deg: how far the forearm is still below the lips (0 = the painted pose)"""
    b, bm = base(); a, q = arm(); A = cv2.getRotationMatrix2D(ELB, -deg, 1.); s = (a.shape[1], a.shape[0]); a = cv2.warpAffine(a, A, s, flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); q = cv2.warpAffine(q, A, s); return mix(b, a, q), np.maximum(bm, q)
Y = [(45, 509), (543, 1007), (1040, 1504), (1538, 2002)]
@lru_cache(None)
def ruby16(i):
    """cell i (0-15) at the size of the big cells, her middle button on theirs"""
    a = cv2.imread(P.G + "ruby_16_poses.jpg"); y0, y1 = Y[i // 4]; x0, x1 = Y[i % 4]; c = a[y0:y1, x0:x1]; big = P.cell("d0"); H, W = big.shape[:2]; k = H / c.shape[0]; c = cv2.resize(c, (int(c.shape[1] * k), H), interpolation=cv2.INTER_CUBIC); c = cv2.addWeighted(c, 1.5, cv2.GaussianBlur(c, (0, 0), 1.6), -.5, 0)
    def btn(p):
        z = p[int(H * .87):int(H * .96), int(W * .4):int(W * .65)].astype(int); m = (z[..., 2] - z[..., 0] > 110) & (z[..., 2] > 190); ys, xs = np.nonzero(m); return np.array([np.median(xs), np.median(ys)])
    d = btn(big) - btn(c); m = cv2.GaussianBlur(cv2.erode(P.cut(c), P.EL(5)), (0, 0), .8); A = np.float32([[1, 0, d[0]], [0, 1, d[1]]]); return cv2.warpAffine(c, A, (W, H), borderMode=cv2.BORDER_REPLICATE), cv2.warpAffine(m, A, (W, H), borderMode=cv2.BORDER_REPLICATE)
if __name__ == "__main__":
    G = np.uint8((90, 160, 90)); on = lambda t, s: cv2.resize(mix(np.full_like(t[0], G), t[0], t[1]), None, fx=s, fy=s, interpolation=cv2.INTER_AREA)
    v = [on(base(), .55)] + [on(vale_raise(d), .55) for d in (42, 28, 14, 0)]; r = [on(t, .5) for t in (P.ruby("chest", "calm"), ruby16(5), ruby16(10), ruby16(2), ruby16(6), ruby16(12), ruby16(4))]
    t = np.hstack(v); u = np.hstack(r); w = max(t.shape[1], u.shape[1]); f = lambda x: cv2.copyMakeBorder(x, 0, 0, 0, w - x.shape[1], cv2.BORDER_CONSTANT); cv2.imwrite("/tmp/cv/bt.jpg", np.vstack([f(t), f(u)]))
