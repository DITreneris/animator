#!/usr/bin/env python3
"""The Heart That Operates Itself: a puppet built from three stills, not a morph of sixteen.

  build/A_1080.png  master: open hand, crank up, rope        (the plate everything sits on)
  build/B_1080.png  the same picture with the hand closed
  build/C_1080.png  the same picture without rope and crank
  build/D_1080.png  the same picture with the hand half closed
(src/prep.py makes these from sources/.)

One wheel turn = one squeeze = 45 frames; five turns = 225 frames = 7.5 s at 30 fps.
Everything is a function of the frame clock, so frame 225 is frame 0.

    python3 src/rig.py --size 1080 --credit
"""
import argparse, os, subprocess
import cv2
import numpy as np

W, H, FPS, TURN, TURNS = 1080, 1920, 30, 45, 5
N = TURN * TURNS
HUB = (538.0, 1314.0)            # wheel axle
WRIST = (567.0, 868.0)           # where the rope leaves the brass lever
ARM = 64.0                       # hub -> crank pin, px
START = 66.0                     # crank angle at frame 0 (deg clockwise from 12 o'clock):
                                 # the first squeeze starts inside the first half second
LIQ_Y = 1320                     # liquid surface inside the sphere
TUBES = ((150, 204, 529, 440), (828, 890, 689, 540))   # x0, x1, liquid level, highest rise


def sstep(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


def pose(deg):
    """Clockwork steps, never a cross-fade: 0 open, 1 half, 2 closed. Three drawings, each
    held; a blend between two finger positions shows both at once."""
    d = deg % 360
    if d < 124 or d >= 268:
        return 0
    if d < 148 or d >= 236:
        return 1
    return 2


def squeeze(deg):
    """0..1, smooth: what the lever and the liquid follow."""
    d = deg % 360
    return float(sstep(124, 152, d) * (1 - sstep(232, 272, d)))


def load():
    A = cv2.imread("build/A_1080.png").astype(np.float32)
    B = cv2.imread("build/B_1080.png").astype(np.float32)
    C = cv2.imread("build/C_1080.png").astype(np.float32)
    D = cv2.imread("build/D_1080.png").astype(np.float32)        # half-closed hand, aligned and tone-matched
    bl = lambda x, s=2: cv2.GaussianBlur(x, (0, 0), s)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    r = np.hypot(xx - HUB[0], yy - HUB[1])

    # --- hand + heart: where A and B differ, grown and feathered
    d = np.maximum(np.abs(bl(A) - bl(B)).mean(2), np.abs(bl(A) - bl(D)).mean(2))
    m = (d > 14).astype(np.uint8)
    m[:230] = 0; m[900:] = 0; m[:, :230] = 0; m[:, 800:] = 0
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((41, 41), np.uint8))
    m = cv2.dilate(m, np.ones((31, 31), np.uint8))
    hand = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 9)[..., None]

    # --- rope + crank: where A and C differ
    d = np.abs(bl(A) - bl(C)).mean(2)
    rc = (d > 16).astype(np.uint8); rc[:840] = 0; rc[1400:] = 0; rc[:, :470] = 0; rc[:, 620:] = 0
    rc = cv2.dilate(rc, np.ones((13, 13), np.uint8))
    rcf = cv2.GaussianBlur(rc.astype(np.float32), (0, 0), 3)[..., None]
    plate = A * (1 - rcf) + C * rcf                      # the master with rope and crank taken out

    # --- crank sprite: the arm and its knot, cut from A around the hub
    cm = (d > 16).astype(np.uint8); cm[r > 104] = 0
    cm = cv2.morphologyEx(cm, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
    cm = cv2.GaussianBlur(cm.astype(np.float32), (0, 0), 1.2)
    S = 120
    x0, y0 = int(HUB[0]) - S, int(HUB[1]) - S
    crank = (A[y0:y0 + 2 * S, x0:x0 + 2 * S].copy(), cm[y0:y0 + 2 * S, x0:x0 + 2 * S].copy())
    # the arm in A leans a little right of vertical; measure it so 0 deg means straight up
    ys, xs = np.where((cm > 0.5) & (r > 45))
    lean = 13.6                                          # knot at (553, 1252) against the hub

    # --- wheel: a clean interior (each ring filled with its own median, dry and wet apart)
    Cb = bl(C, 1.5)
    pm = np.zeros((H, W), np.uint8); fill = plate.copy()
    for half in (0, 1):
        sel = (yy < LIQ_Y) if half == 0 else (yy >= LIQ_Y)
        for r0 in range(44, 204, 3):
            ring = (r >= r0) & (r < r0 + 3) & sel
            if not ring.any():
                continue
            ch = Cb[..., 2] if half == 0 else Cb[..., 1]
            med = np.median(ch[ring])
            hit = ring & (ch > med + (22 if half == 0 else 9))
            pm[hit] = 1
            keep = ring & ~hit
            fill[ring] = np.median(C[keep], axis=0) if keep.sum() > 20 else np.median(C[ring], axis=0)
    pm = cv2.dilate(cv2.morphologyEx(pm, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)), np.ones((15, 15), np.uint8))
    pm[(r > 46) & (r < 100)] = 1
    pm[(r > 204) | (r < 44)] = 0
    fill = cv2.GaussianBlur(fill, (0, 0), 4)
    pmf = cv2.GaussianBlur(pm.astype(np.float32), (0, 0), 4)[..., None]
    pmf[r < 43] = 0
    plate = plate * (1 - pmf) + fill * pmf
    hubcap = cv2.GaussianBlur(((r < 43)).astype(np.float32), (0, 0), 1.5)[..., None]

    R = 200
    x0, y0 = int(HUB[0]) - R, int(HUB[1]) - R
    disc = C[y0:y0 + 2 * R, x0:x0 + 2 * R]
    dy, dx = np.mgrid[0:2 * R, 0:2 * R].astype(np.float32) - R
    rr = np.hypot(dx, dy); aa = np.degrees(np.arctan2(dx, -dy))          # 0 = up, clockwise +
    P0 = 9.0                                                              # the upright dry paddle in C
    g = cv2.GaussianBlur(disc, (0, 0), 1.2)[..., 2]
    one = ((np.abs(aa - P0) < 14) & (rr > 46) & (rr < 190) & (g > 92)).astype(np.uint8)
    one = cv2.morphologyEx(one, cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(one, 8)
    one = (lab == 1 + int(np.argmax(st[1:, 4]))).astype(np.float32)
    one = cv2.GaussianBlur(one, (0, 0), 1.0)
    spoke = np.zeros((2 * R, 2 * R), np.float32)
    for k in range(8):
        t = np.radians(45.0 * k)
        cv2.line(spoke, (int(R + 40 * np.sin(t)), int(R - 40 * np.cos(t))), (int(R + 112 * np.sin(t)), int(R - 112 * np.cos(t))), 1.0, 6, cv2.LINE_AA)
    wheel = np.dstack([spoke * 38, spoke * 82, spoke * 132]).astype(np.float32); walpha = spoke.copy()
    for k in range(8):
        M = cv2.getRotationMatrix2D((R, R), -(45.0 * k - P0), 1.0)
        pc = cv2.warpAffine(disc, M, (2 * R, 2 * R), flags=cv2.INTER_CUBIC)
        pa = cv2.warpAffine(one, M, (2 * R, 2 * R), flags=cv2.INTER_LINEAR)
        wheel = wheel * (1 - pa[..., None]) + pc * pa[..., None]
        walpha = np.maximum(walpha, pa)
    # under the surface a paddle is seen through the liquid
    wet = sstep(LIQ_Y - 4, LIQ_Y + 10, yy)[int(HUB[1]) - R:int(HUB[1]) + R, int(HUB[0]) - R:int(HUB[0]) + R]
    return dict(A=A, B=B, C=C, D=D, plate=plate, hand=hand, crank=crank, lean=lean, wheel=(wheel, walpha),
                wet=wet, hubcap=hubcap, R=R, S=S)


def rope(img, p0, p1):
    """A taut twisted cord from the wrist lever to the crank pin."""
    p0 = np.array(p0, np.float32); p1 = np.array(p1, np.float32)
    v = p1 - p0; L = float(np.hypot(*v)); u = v / L; nrm = np.array([-u[1], u[0]], np.float32)
    lay = np.zeros(img.shape[:2], np.float32); col = np.zeros_like(img)
    cv2.line(lay, tuple(int(q) for q in p0), tuple(int(q) for q in p1), 1.0, 9, cv2.LINE_AA)
    cv2.line(col, tuple(int(q) for q in p0), tuple(int(q) for q in p1), (150, 196, 226), 9, cv2.LINE_AA)
    cv2.line(col, tuple(int(q) for q in (p0 + nrm * 2.2)), tuple(int(q) for q in (p1 + nrm * 2.2)),
             (96, 136, 172), 3, cv2.LINE_AA)                             # the shaded side
    for t in np.arange(4, L, 7.0):                                       # the twist
        c = p0 + u * t
        a = c - nrm * 4 - u * 2.5; b = c + nrm * 4 + u * 2.5
        cv2.line(col, (int(a[0]), int(a[1])), (int(b[0]), int(b[1])), (88, 122, 156), 1, cv2.LINE_AA)
    lay = cv2.GaussianBlur(lay, (0, 0), 0.8)[..., None]
    col = cv2.GaussianBlur(col, (0, 0), 0.7)
    sh = cv2.GaussianBlur(np.roll(lay[..., 0], (5, 4), (0, 1)), (0, 0), 3)[..., None]
    img *= (1 - 0.35 * sh)                                               # its shadow on the wood
    return img * (1 - lay) + col * lay


def frame(c, K):
    deg = START + 360.0 * c / TURN
    s = squeeze(deg)
    s_lag = squeeze(deg - 20)                                            # the liquid answers a moment later
    f = K["plate"].copy()

    # the liquid climbs the two tubes on each squeeze
    for (x0, x1, lvl, top) in TUBES:
        rise = int(round((lvl - top) * 0.62 * s_lag))
        if rise > 0:
            y0, y1 = lvl - rise - 12, lvl + 170
            strip = K["plate"][y0 + rise:y1 + rise, x0:x1]
            hh = y1 - y0
            wy = np.ones(hh, np.float32); wy[:12] = np.linspace(0, 1, 12); wy[-90:] = np.linspace(1, 0, 90)
            wx = np.ones(x1 - x0, np.float32); wx[:7] = np.linspace(0, 1, 7); wx[-7:] = np.linspace(1, 0, 7)
            a = (wy[:, None] * wx[None, :])[..., None]
            f[y0:y1, x0:x1] = f[y0:y1, x0:x1] * (1 - a) + strip * a

    # hand and heart
    p = pose(deg)
    if p:
        src = K["D"] if p == 1 else K["B"]
        f = f * (1 - K["hand"]) + src * K["hand"]

    # the paddle wheel turns with the crank
    R = K["R"]; x0, y0 = int(HUB[0]) - R, int(HUB[1]) - R
    wheel, wal = K["wheel"]
    M = cv2.getRotationMatrix2D((R, R), -deg, 1.0)
    wc = cv2.warpAffine(wheel, M, (2 * R, 2 * R), flags=cv2.INTER_CUBIC)
    wa = cv2.warpAffine(wal, M, (2 * R, 2 * R), flags=cv2.INTER_LINEAR)
    wetc = wc * np.array([0.42, 0.50, 0.70], np.float32) + np.array([4, 2, 20], np.float32)
    wc = wc * (1 - K["wet"][..., None]) + wetc * K["wet"][..., None]
    wa = (wa * (1 - 0.32 * K["wet"]))[..., None]
    reg = f[y0:y0 + 2 * R, x0:x0 + 2 * R]
    f[y0:y0 + 2 * R, x0:x0 + 2 * R] = reg * (1 - wa) + wc * wa
    # the surface the paddles churn: two travelling ripples, both whole numbers of cycles per turn
    ph = c / TURN
    xs = np.arange(int(HUB[0]) - 196, int(HUB[0]) + 197, 4)
    ysf = LIQ_Y + 3.0 * np.sin(2 * np.pi * (xs / 96.0 - ph)) + 1.8 * np.sin(2 * np.pi * (xs / 41.0 + 2 * ph))
    lay = np.zeros((H, W), np.float32)
    cv2.polylines(lay, [np.stack([xs, ysf], 1).astype(np.int32)], False, 1.0, 3, cv2.LINE_AA)
    lay = cv2.GaussianBlur(lay, (0, 0), 1.2)[..., None] * 0.55
    f = f * (1 - lay) + np.array([70, 62, 190], np.float32) * lay
    f = f * (1 - K["hubcap"]) + K["plate"] * K["hubcap"]

    # crank, then the rope to its pin
    S = K["S"]; x0, y0 = int(HUB[0]) - S, int(HUB[1]) - S
    cc, ca = K["crank"]
    M = cv2.getRotationMatrix2D((S, S), -(deg - K["lean"]), 1.0)
    rc_ = cv2.warpAffine(cc, M, (2 * S, 2 * S), flags=cv2.INTER_CUBIC)
    ra = cv2.warpAffine(ca, M, (2 * S, 2 * S), flags=cv2.INTER_LINEAR)[..., None]
    reg = f[y0:y0 + 2 * S, x0:x0 + 2 * S]
    f[y0:y0 + 2 * S, x0:x0 + 2 * S] = reg * (1 - ra) + rc_ * ra
    t = np.radians(deg)
    pin = (HUB[0] + ARM * np.sin(t), HUB[1] - ARM * np.cos(t))
    lever = (WRIST[0], WRIST[1] + 5.0 * s)                               # the lever dips as the hand closes
    f = rope(f, lever, pin)
    if K.get("credit") is not None:
        f = f + K["credit"]
    return np.clip(f, 0, 255).astype(np.uint8)


def credit_layer(text="PROMPTANATOMY.APP"):
    from PIL import Image, ImageDraw, ImageFont
    im = Image.new("RGB", (W, H), (0, 0, 0)); d = ImageDraw.Draw(im)
    f = ImageFont.truetype(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "fonts", "Cinzel.ttf"), 26)
    ws = [d.textlength(ch, font=f) for ch in text]; tr = 6
    x = (W - (sum(ws) + tr * (len(text) - 1))) / 2
    for ch, w in zip(text, ws):
        d.text((x, 52), ch, font=f, fill=(128, 94, 52)); x += w + tr
    return np.asarray(im)[..., ::-1].astype(np.float32)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--size", type=int, default=540)
    ap.add_argument("--out", default="build")
    ap.add_argument("--credit", action="store_true")
    ap.add_argument("--stills", action="store_true", help="only write the check stills")
    a = ap.parse_args()
    K = load()
    K["credit"] = credit_layer() if a.credit else None
    os.makedirs(a.out, exist_ok=True)
    if a.stills:
        for c in (0, 8, 12, 16, 22, 30):
            cv2.imwrite("%s/still_%03d.png" % (a.out, c), frame(c, K))
        raise SystemExit
    fd = os.path.join(a.out, "f"); os.makedirs(fd, exist_ok=True)
    hh = a.size * 16 // 9
    for c in range(N):
        im = frame(c, K)
        if a.size != W:
            im = cv2.resize(im, (a.size, hh), interpolation=cv2.INTER_AREA)
        cv2.imwrite("%s/f%03d.png" % (fd, c), im)
    mp4 = "%s/heart_%d_silent.mp4" % (a.out, a.size)
    subprocess.run("ffmpeg -y -loglevel error -framerate 30 -i %s/f%%03d.png -vf scale=out_color_matrix=bt709:out_range=tv "
                   "-c:v libx264 -pix_fmt yuv420p -crf 17 -preset slow -colorspace bt709 -color_primaries bt709 "
                   "-color_trc bt709 -color_range tv -movflags +faststart %s" % (fd, mp4), shell=True, check=True)
    print(mp4)
