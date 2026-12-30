"""Drawings between two of Tomas's drawings: both are bent half way to each other along the movement (optical flow), the nearer one wins; no new painting."""
import cv2, numpy as np
from functools import lru_cache
import sheets_v1 as S
@lru_cache(None)
def flows(a, b, get=None):
    get = get or S.frame
    f = lambda n: cv2.cvtColor(cv2.resize(get(n)[700:1620], None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA), 6); d = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); d.setFinestScale(1); d.setVariationalRefinementAlpha(60); d.setVariationalRefinementIterations(10); A, B = f(a), f(b); up = lambda q: cv2.resize(cv2.GaussianBlur(q, (0, 0), 5), (1080, 920)) * 2; m = cv2.dilate(np.uint8(cv2.GaussianBlur(cv2.absdiff(get(a)[700:1620], get(b)[700:1620]).max(2), (0, 0), 2) > 14), np.ones((25, 25), np.uint8)); m[:, 1050:] = 0; m[815:] = np.minimum(m[815:], 0); m = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 7)[..., None]
    return up(d.calc(A, B, None)) * m, up(d.calc(B, A, None)) * m
def tween(a, b, t, get=None):
    fa, fb = flows(a, b, get); get = get or S.frame; y, x = np.mgrid[0:920, 0:1080].astype(np.float32); im = get(a).copy(); P, Q = get(a)[700:1620], get(b)[700:1620]
    p = cv2.remap(P, x - t * fa[..., 0], y - t * fa[..., 1], cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); q = cv2.remap(Q, x - (1 - t) * fb[..., 0], y - (1 - t) * fb[..., 1], cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); im[700:1620] = p if t < .5 else q; return im
if __name__ == "__main__":
    r = []
    for a, b in (("b3", "b4"), ("b6", "b7"), ("b7", "b8"), ("d3", "d4"), ("d5", "d6"), ("d6", "d7")): r.append(np.vstack([cv2.resize(tween(a, b, t)[740:1620], (430, 350), interpolation=3) for t in (.33, .67)]))
    cv2.imwrite("/tmp/cv/bt.jpg", np.hstack(r))
