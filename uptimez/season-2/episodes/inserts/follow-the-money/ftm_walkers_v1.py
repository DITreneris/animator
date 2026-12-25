"""Follow the Money v2, the walkers (Tomas 25 Dec grill: "slide + step bob"): the three walking shots were frozen
mid-stride. Each walker is cut from his still (the largest region that differs from his plate, threshold 40, closed
and feathered), the plate fills where he stood, and he is moved along his walking direction with a small bounce per
step, on the same step gaps as the footsteps in ftm_street_sfx_v1. No new art.
  hall: the Client exits right behind the robot (moves right from his still, so nothing passes in front of the robot);
  street: the Client to the poster, Cain to the kiosk (both right, the still is the middle of the move)."""
import os, cv2, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
P = lambda f: os.path.join(HERE, f)
FPS = 30
# still, plate, dx at start and end (px at 1080), step gap (s, as the footsteps), bounce (px)
WALK = {
    # the hall: OPEN (25 Dec). The robot stands in front of his leg: a plain cut leaves a notch that travels with him,
    # a hull drags the robot along. Two tries failed; he stays as the approved still until Tomas picks an option.
    "hall/hall_1_client_leaves_picked.png": dict(plate="hall/hall_0_mom_record_picked.png", dx=(0, 0), gap=0.42, bob=0,
                                                region=(600, 1000, 1080, 1920)),
    "work/06a_client_walk_picked.png": dict(plate="work/02_plate.png", dx=(-45, 45), gap=0.45, bob=7, region=None),
    "work/04_walk_picked.jpg": dict(plate="work/02_plate.png", dx=(-45, 45), gap=0.5, bob=8, region=None),
}


def _mask(still, plate, region):
    d = (cv2.absdiff(still, plate).max(2) > 40).astype(np.uint8)
    if region:
        x0, y0, x1, y1 = region
        r = np.zeros_like(d); r[y0:y1, x0:x1] = 1; d *= r
    n, lab, st, _ = cv2.connectedComponentsWithStats(d)
    k = 1 + int(np.argmax(st[1:, 4]))
    m = (lab == k).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8))
    cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)   # the whole silhouette: a jacket the colour
    full = np.zeros_like(m); cv2.drawContours(full, cs, -1, 1, -1)             # of the wall must not go see-through
    return full


def frames(L, still_f, n):
    """L: the loader (1080x1920). n frames of the walking shot."""
    w = WALK[still_f]
    still, plate = L(still_f), L(w["plate"])
    m = _mask(still, plate, w["region"])
    hole = cv2.dilate(m, np.ones((9, 9), np.uint8)).astype(np.float32)
    hole = cv2.GaussianBlur(hole, (0, 0), 2)[..., None]
    base = (still * (1 - hole) + plate * hole).astype(np.uint8)          # the walker gone, the plate behind him
    if w.get("hull"):                                   # the hall: the robot's arm was in front of his leg; the notch it
        cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)   # leaves would travel with him, so
        h = np.zeros_like(m); cv2.drawContours(h, [cv2.convexHull(max(cs, key=cv2.contourArea))], -1, 1, -1)
        notch = (h - m).clip(0, 1).astype(np.uint8)                            # it is filled from his own pixels
        still = cv2.inpaint(still, notch, 9, cv2.INPAINT_TELEA)
        m = h
    alpha = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 1.2)[..., None]
    out = []
    for i in range(n):
        t = i / FPS; u = i / max(1, n - 1)
        dx = w["dx"][0] + (w["dx"][1] - w["dx"][0]) * u
        dy = -w["bob"] * abs(np.sin(np.pi * t / w["gap"]))              # up between footfalls, down on each step
        M = np.float32([[1, 0, dx], [0, 1, dy]])
        wk = cv2.warpAffine(still, M, (1080, 1920), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        al = cv2.warpAffine(alpha, M, (1080, 1920), flags=cv2.INTER_LINEAR)[..., None]
        if w.get("pump"):                               # opt-in (25 Dec): his free hand still pumps a handshake
            pm = w["pump"]; hx, hy = pm["at"][0] + dx, pm["at"][1] + dy
            if not hasattr(frames, "_g"):
                yy, xx = np.mgrid[0:1920, 0:1080].astype(np.float32); frames._g = (xx, yy)
            xx, yy = frames._g
            wgt = np.exp(-((xx - hx) ** 2 + (yy - hy) ** 2) / (2 * pm["sigma"] ** 2)).astype(np.float32)
            d = np.float32(pm["amp"] * np.sin(2 * np.pi * pm["n"] * u))
            mapy = (yy - d * wgt).astype(np.float32)
            wk = cv2.remap(wk, xx, mapy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
            al = cv2.remap(al[..., 0], xx, mapy, cv2.INTER_LINEAR)[..., None]
        out.append((base * (1 - al) + wk * al).astype(np.uint8))
    return out
