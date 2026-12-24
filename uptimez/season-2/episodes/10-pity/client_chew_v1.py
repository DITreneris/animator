"""E10 cold open: the Client chews (22 Dec, Tomas "daryk"). Plate = client_eat/01 (Gemini 20b); the chew is a
smooth warp on the frame clock (cheek puff, jaw drop, small nod), so the loop closes exactly and nothing boils.
  python3 client_chew_v1.py <outdir>   -> chew_01..16.png + strip + travel report"""
import os, sys, math, cv2, numpy as np
S2 = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PLATE = os.path.join(S2, "kiosk-pay-library/client_eat/01.png")
N = 16                       # 12 fps -> 1.33 s, two chews per cycle
CHEEK = (640, 695, 85)       # centre x, y, sigma (1080 px): his puffed left cheek (viewer's right)
CHIN = (460, 790, 110, 50)   # centre x, y, sigma x, sigma y
HEAD = (540, 560, 230)       # nod field
K_CHEEK, A_JAW, B_NOD = 0.22, 20.0, 6.0
FACE = (535, 600, 250, 300)   # ellipse: the warp lives inside the head only (bagel, hand, collar stay)

def fields(t):
    h, w = 1920, 1080
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    ph = 2 * math.pi * 2 * t / N                      # two chews per cycle
    jaw = 0.5 - 0.5 * math.cos(ph)                    # 0 shut .. 1 open
    puff = 1 - jaw                                     # cheek fullest with the mouth shut
    cx, cy, cs = CHEEK
    wc = np.exp(-((x - cx) ** 2 + (y - cy) ** 2) / (2 * cs * cs))
    k = K_CHEEK * puff
    sx = x - wc * k * (x - cx); sy = y - wc * k * (y - cy)
    jx, jy, jsx, jsy = CHIN
    wj = np.exp(-((x - jx) ** 2) / (2 * jsx * jsx) - ((y - jy) ** 2) / (2 * jsy * jsy))
    sy = sy - wj * A_JAW * jaw
    hx, hy, hs = HEAD
    wh = np.exp(-((x - hx) ** 2 + (y - hy) ** 2) / (2 * hs * hs))
    sy = sy - wh * B_NOD * jaw                         # head dips as the jaw opens
    fx, fy, ax, ay = FACE
    r = np.sqrt(((x - fx) / ax) ** 2 + ((y - fy) / ay) ** 2)
    m = np.clip((1.15 - r) / 0.25, 0, 1)                # 1 inside the head, 0 past its edge
    m[:, :340] *= np.clip((x[:, :340] - 300) / 40, 0, 1)  # never the bagel hand
    return x + (sx - x) * m, y + (sy - y) * m

def frame(plate, t):
    sx, sy = fields(t)
    return cv2.remap(plate, sx, sy, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    os.makedirs(out, exist_ok=True)
    P = cv2.imread(PLATE)
    F = [frame(P, t) for t in range(N)]
    for i, f in enumerate(F):
        cv2.imwrite(os.path.join(out, "chew_%02d.png" % (i + 1)), f)
    g = lambda a: cv2.cvtColor(cv2.resize(a, (266, 473), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY).astype(float)
    print("steps", [round(np.abs(g(F[i]) - g(F[i + 1])).mean(), 2) for i in range(N - 1)],
          "join", round(np.abs(g(F[-1]) - g(F[0])).mean(), 2))
    # travel at 270 wide: chin point and cheek edge
    for name, (px, py) in {"chin": (450, 830), "cheek edge": (715, 700), "brow": (450, 500)}.items():
        ys = []
        for t in range(N):
            sx, sy = fields(t)
            # inverse: find where the plate point lands (approx: displacement at that point)
            ys.append((px - sx[py, px], py - sy[py, px]))
        d = max(math.hypot(a - c, b - e) for a, b in ys for c, e in ys)
        print("%-10s travel %.1f px at 1080 = %.1f px at 270" % (name, d, d / 4))
    crop = lambda f: cv2.resize(f[420:900, 250:800], (275, 240))
    cv2.imwrite(os.path.join(out, "chew_strip.png"), np.vstack([np.hstack([crop(F[i]) for i in range(8)]),
                                                                  np.hstack([crop(F[i]) for i in range(8, 16)])]))
    still = [(200, 780), (240, 950), (600, 900), (450, 880)]     # bagel, hand, collar, crumbs side
    for px, py in still:
        mv = max(math.hypot(px - fields(t)[0][py, px], py - fields(t)[1][py, px]) for t in range(N))
        print("still point", (px, py), "moves %.2f px" % mv)
