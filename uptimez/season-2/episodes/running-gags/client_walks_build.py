"""Cut the Client's Runway walk cycles off magenta into a reusable package.

Source takes (Runway Seedance 2.6, 720p, 4 s, walk in place, 25 Dec 2026):
  W1 side right   task 4b494244-8409-4af4-b852-205e8a90b130
  W2 back diag    task b63e54b3-c48d-433a-ab76-188fbce1a4b4
  W3 front diag   task 26a892c2-ff5e-4d0d-bcf2-b4d5d8637425
Keys: gemini-orders/client-walks/W1_side_right.jpg etc.

The mp4s are not committed. Put them in a folder and run:
  python3 client_walks_build.py /path/to/takes   (w1.mp4 w2.mp4 w3.mp4)
Writes client_walks/<name>/fNNN.webp (BGRA, cropped, q92: the source is
lossy video, a lossless copy only stores its noise; 70 MB as PNG, ~6 MB here) and meta.json.
"""
import json, os, sys
import cv2
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "client_walks")

# loop = [a, c): frame c matches frame a (measured mean diff 1.2-1.7/255)
CLIPS = {
    "side":       dict(src="w1.mp4", loop=(20, 52), view="side, walking right"),
    "back_diag":  dict(src="w2.mp4", loop=(15, 78), view="from behind, diagonal away, up-left (head turned left)"),
    "front_diag": dict(src="w3.mp4", loop=(12, 60), view="from the front, diagonal toward camera"),
    # Mike Cain with the same bag (25 Dec, task 2371ec19-830e-4767-bfaa-3e20e4a18770, key
    # gemini-orders/cain-walk/C1_cain_walk_key.jpg): same package, same code
    "cain_back_diag": dict(src="cain.mp4", loop=(22, 54), view="Cain from behind, diagonal away to the right"),
}
FPS = 24
KEY = np.array([255, 0, 255], np.float32)  # BGR magenta


def read(path):
    cap = cv2.VideoCapture(path)
    out = []
    while True:
        ok, f = cap.read()
        if not ok:
            break
        out.append(f)
    return out


def key(f):
    """BGR -> BGRA. Alpha from how far a pixel is from magenta; despill the edge."""
    x = f.astype(np.float32)
    b, g, r = x[..., 0], x[..., 1], x[..., 2]
    # magenta-ness: red and blue high, green low
    m = np.minimum(r, b) - g
    a = np.clip((150.0 - m) / (150.0 - 90.0), 0, 1)       # m>=150 bg, m<=90 fg
    a8 = (a * 255).astype(np.uint8)
    # keep only the figure: largest component of the solid part, then its edge
    solid = (a8 > 128).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(solid, 8)
    if n > 1:
        big = 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA]))
        keep = cv2.dilate((lab == big).astype(np.uint8), np.ones((5, 5), np.uint8))
        a8 = (a8 * keep).astype(np.uint8)
    # despill near the edge only: pull red/blue down to the green+offset level
    edge = cv2.dilate((a8 < 250).astype(np.uint8), np.ones((5, 5), np.uint8)) & (a8 > 0)
    spill = np.clip(np.minimum(r, b) - g - 20, 0, None)
    e = edge.astype(bool)
    x[..., 0][e] -= spill[e]
    x[..., 2][e] -= spill[e]
    out = np.dstack([np.clip(x, 0, 255).astype(np.uint8), a8])
    return out


def feet_speed(alphas):
    """Treadmill speed from the planted foot. The lowest shoe slides backward
    in a straight run while it is planted, then the other shoe takes over (a
    jump). Fit a line to each run of 6+ frames; the body must travel the
    opposite way at the median slope for the feet to stick. px per frame at 24 fps."""
    pts = []
    for a in alphas:
        ys, xs = np.where(a > 128)
        yb = ys.max()
        sel = ys > yb - 20
        pts.append((xs[sel][np.argmax(ys[sel])], yb))
    pts = np.array(pts, np.float32)
    runs, cur = [], [0]
    for i in range(1, len(pts)):
        if abs(pts[i, 0] - pts[i - 1, 0]) > 60:
            runs.append(cur); cur = [i]
        else:
            cur.append(i)
    runs.append(cur)
    sx, sy = [], []
    for r in runs:
        if len(r) >= 6:
            t = np.array(r, np.float32)
            sx.append(np.polyfit(t, pts[r, 0], 1)[0])
            sy.append(np.polyfit(t, pts[r, 1], 1)[0])
    if not sx:
        return 0.0, 0.0
    return float(-np.median(sx)), float(-np.median(sy))


def build(src_dir, only=None):
    os.makedirs(OUT, exist_ok=True)
    mp = os.path.join(OUT, "meta.json")
    meta = json.load(open(mp)) if (only and os.path.exists(mp)) else {"fps": FPS, "clips": {}}
    for name, c in CLIPS.items():
        if only and name not in only:
            continue
        frames = read(os.path.join(src_dir, c["src"]))
        a0, a1 = c["loop"]
        cut = [key(f) for f in frames[a0:a1]]
        al = [k[..., 3] for k in cut]
        union = np.max(np.stack(al), 0)
        ys, xs = np.where(union > 0)
        pad = 8
        x0, x1 = max(0, xs.min() - pad), min(union.shape[1], xs.max() + pad + 1)
        y0, y1 = max(0, ys.min() - pad), min(union.shape[0], ys.max() + pad + 1)
        d = os.path.join(OUT, name)
        os.makedirs(d, exist_ok=True)
        for fn in os.listdir(d):
            if fn.endswith((".png", ".webp")):
                os.remove(os.path.join(d, fn))
        for i, k in enumerate(cut):
            cv2.imwrite(os.path.join(d, "f%03d.webp" % i), k[y0:y1, x0:x1],
                        [cv2.IMWRITE_WEBP_QUALITY, 92])
        # anchor: the ground point between the feet, median over the loop
        bottoms = [np.where(a > 128)[0].max() for a in al]
        mids = []
        for a in al:
            ys_, xs_ = np.where(a > 128)
            sel = ys_ > ys_.max() - 30
            mids.append(xs_[sel].mean())
        anchor = (float(np.median(mids)) - x0, float(np.median(bottoms)) - y0)
        sp = feet_speed(al)
        meta["clips"][name] = dict(
            view=c["view"], frames=len(cut), source_loop=[a0, a1],
            size=[int(x1 - x0), int(y1 - y0)], anchor=[round(float(anchor[0]), 1), round(float(anchor[1]), 1)],
            speed_px_per_frame=[round(sp[0], 2), round(sp[1], 2)],
            figure_height=int(float(np.median(bottoms) - np.median([np.where(a > 128)[0].min() for a in al]))),
        )
        print(name, meta["clips"][name])
    with open(os.path.join(OUT, "meta.json"), "w") as f:
        json.dump(meta, f, indent=1)


if __name__ == "__main__":
    build(sys.argv[1] if len(sys.argv) > 1 else ".", sys.argv[2:] or None)
