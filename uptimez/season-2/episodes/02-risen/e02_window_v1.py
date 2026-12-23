"""E02 Risen 6a, the window gag (Tomas 23 Dec: Mom's seeing goes through the window): the season's watcher shot, from inside the
office. In front the Client, lost in the TV; behind the glass, over the sill, a curler rises, then Mom's eyes; they stop, then drop to the bag.
Mom from the Gemini library (mom_s2), the window from bp_set (raised blinds), the Client from the locked office frame.
  at(u): the shot at u seconds (2.0 s long)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); _a = sys.argv; sys.argv = [_a[0], "/tmp/e2/sk"]
import e02_bag_shot_v1 as BS
sys.argv = _a
import cv2, numpy as np
E = BS.E; MS = E.MS; Z = 4.6; PX = 2 * Z; SILL = 1290; CAM = (753, 314 - SILL / PX + 960 / PX, Z); WALL = (150, 172, 186)
_C = {}


def mom(state, w=1010):
    if ("m", state) not in _C:
        pose, br, ey = {"up": ("heart", 49, 49), "drop": ("heart", 53, 58)}[state]; a = MS.build(pose, br, ey, 54); ys, xs = np.nonzero(a[..., 3] > 100); y0 = ys.min(); a = a[y0:y0 + 760]; ys, xs = np.nonzero(a[:420, :, 3] > 100)
        cx = (xs.min() + xs.max()) // 2; a = a[:, max(0, cx - 520):cx + 520]; _C["m", state] = cv2.resize(a, None, fx=w / a.shape[1], fy=w / a.shape[1], interpolation=cv2.INTER_AREA)
    return _C["m", state]


def client():
    """the Client and his chair's top, cut from the locked office's K5 frame"""
    if "c" not in _C:
        im = E.K_(E.office(face="warm"), "K5")[..., :3]; x0, x1, y0, y1 = 20, 1000, 240, 1090; a = im[y0:y1, x0:x1].copy(); g = np.zeros((a.shape[0] + 2, a.shape[1] + 2), np.uint8)
        dark = cv2.morphologyEx((a.max(2) < 75).astype(np.uint8), cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)); n, l, st, _ = cv2.connectedComponentsWithStats(dark); d = (l == 1 + np.argmax(st[1:, 4])).astype(np.uint8)
        c = max(cv2.findContours(d, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0], key=cv2.contourArea); m = np.zeros(a.shape[:2], np.uint8); cv2.drawContours(m, [cv2.convexHull(c)], -1, 255, -1); q = np.nonzero(d[210:330].sum(0) > 90)[0]; m[:, :q.min()] = 0; m[:, q.max() + 1:] = 0      # the chair's sides
        m = cv2.GaussianBlur(cv2.erode(m, np.ones((3, 3), np.uint8)), (3, 3), 0)
        _C["c"] = cv2.resize(np.dstack([a, m]), None, fx=.66, fy=.66, interpolation=cv2.INTER_AREA)
    return _C["c"]


def lay(o, a, x, y, clip=1920):
    h, w = a.shape[:2]; y1 = min(y + h, clip); x0, x1 = max(x, 0), min(x + w, 1080)
    if y1 <= y: return
    r = a[:y1 - y, x0 - x:x1 - x]; k = r[..., 3:] / 255.; o[y:y1, x0:x1] = (o[y:y1, x0:x1] * (1 - k) + r[..., :3] * k)


def shot(rise, state="up"):
    """rise: how many px of her stand over the sill"""
    if "p" not in _C: _C["p"] = BS.plates(CAM); _C["h"] = cv2.warpAffine(E.hall(E.CU.CAMS["H-PCU"])[..., :3], np.float32([[1, 0, 0], [0, 1, 40]]), (1080, 1920), borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    v, t = _C["p"]; h = _C["h"].copy(); lay(h, mom(state), -60, int(SILL - rise)); o = np.clip(v + h * t, 0, 255); o[SILL + 6:] = WALL
    for y0, y1, c in ((SILL - 4, SILL + 3, 24), (SILL + 40, SILL + 47, 24)): o[y0:y1] = (c + 6, c + 4, c)                                             # the sill, office side
    o[SILL + 3:SILL + 40] = (96, 128, 150); a = client(); lay(o, a, 400, 1920 - a.shape[0] + 74); return o.astype(np.uint8)


def at(u):
    e = lambda x: 1 - (1 - min(1, max(0, x))) ** 3
    return shot(20 + 185 * e((u - .15) / .35) + 335 * e((u - .80) / .22), "drop" if u >= 1.35 else "up")


if __name__ == "__main__":
    cv2.imwrite("/tmp/e2/win.png", np.hstack([cv2.resize(at(u), (540, 960), interpolation=cv2.INTER_AREA) for u in (.1, .6, 1.2, 1.7)]))
