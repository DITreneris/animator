"""The bagel kiosk staging plan v2 (22 Dec, after the outside review of v1; Tomas: "proceed"). v1 kept.
v2 against v1:
  the baker moved right, to 60 % of the width (screen x 325 of 540), Q1 to 170: a free zone between them for the
  hand-overs (the contract, the pen, the sticker, a bagel, a phone);
  config 2 tried with Q2 NEARER the lens (bigger, a foreground layer, at least 70 % of the head in frame); if it
  covers the BAGELS sign, config 2 stays in setup Q and A shows no Q2 at all (no cut shoulder);
  setup Q drawn from the same top-down marks with a pinhole camera: the work frame for Gemini order 17.
Stand-ins are grey shapes: sizes and zones only, not acting.
  python3 kiosk_staging_v2.py [out]"""
import math, os, sys
import cv2, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1] if len(sys.argv) > 1 else HERE
W, H = 540, 960
MARKS = {"BAKER": (0.36, 0.55), "Q1": (-0.54, -0.6), "Q2f": (-0.98, -1.6),
         "Q2": (-1.35, -0.85), "Q3": (-2.15, -1.1), "Q4": (-2.95, -1.35)}
CAMS = {"A": ((0.0, -6.0), (0.0, 0.0), 29.9), "Q": ((1.6, -1.6), (-0.8, -0.9), 36)}
# per camera: horizon y at 960 and a vertical stretch. The picked plate is not metric: 1 m across the counter is
# 169 px, 1 m of counter height 225 px, so A stretches heights by 1.33 (measured on the plate).
VIEW = {"A": (537, 1.33), "Q": (330, 1.0)}
CAM_H = 1.5                                 # camera height (m)
SIGN = (55, 185, 245, 252)                 # the BAGELS sign on the picked plate at 540
RAIL, TOP, CAPTION = (470, 380, 860), 96, 720


def proj(cam, x, y, z=0.0):
    (cx, cy), (lx, ly), fov = CAMS[cam]
    dx, dy = lx - cx, ly - cy; n = math.hypot(dx, dy); dx, dy = dx / n, dy / n
    px, py = x - cx, y - cy
    d = px * dx + py * dy; side = px * dy - py * dx
    f = (W / 2) / math.tan(math.radians(fov / 2))
    hz, sy = VIEW[cam]
    return W / 2 + side / d * f, hz + (CAM_H - z) / d * f * sy, d


def stand_in(im, cam, name, x, y, col=(110, 110, 110)):
    """a 1.75 m person on (x, y): body box and head. Q: all from the projection. A: x from the projection, sizes
    anchored to the picked plate in pixels (it is not metric: a customer at the counter has the head at y ~345,
    r 40; the baker behind it at y 395). Returns the head box."""
    if cam == "A":
        sx, _, d = proj(cam, x, y, 0.0); k = 6.0 / d
        if name == "B":
            hy, hr, bw, fy = 395, 40, 62, 560
        else:
            fy = 830 + (6.6 - d) * 60; hy, hr, bw = fy - 480 * k, 40 * k, 52 * k
        cv2.rectangle(im, (int(sx - bw), int(hy + hr)), (int(sx + bw), int(fy)), col, -1)
        cv2.ellipse(im, (int(sx), int(hy)), (int(hr), int(hr * 1.12)), 0, 0, 360, col, -1)
        cv2.putText(im, name, (int(sx) - 18, int(hy) + 6), cv2.FONT_HERSHEY_SIMPLEX, 0.55, (255, 255, 255), 2)
        return (sx - hr, hy - hr * 1.12, sx + hr, hy + hr * 1.12)
    sx, fy, d = proj(cam, x, y, 0.0)
    _, hy, _ = proj(cam, x, y, 1.62)
    f = (W / 2) / math.tan(math.radians(CAMS[cam][2] / 2))
    hr = 0.12 / d * f; bw = 0.21 / d * f
    cv2.rectangle(im, (int(sx - bw), int(hy + hr)), (int(sx + bw), int(fy)), col, -1)
    cv2.ellipse(im, (int(sx), int(hy)), (int(hr), int(hr * 1.12)), 0, 0, 360, col, -1)
    cv2.putText(im, name, (int(sx) - 18, int(hy) + 6), cv2.FONT_HERSHEY_SIMPLEX, 0.55, (255, 255, 255), 2)
    return (sx - hr, hy - hr * 1.12, sx + hr, hy + hr * 1.12)


def mock(im):
    m = im.copy()
    cv2.rectangle(m, (0, 0), (W, TOP), (30, 30, 30), -1); cv2.rectangle(m, (RAIL[0], RAIL[1]), (W, RAIL[2]), (30, 30, 30), -1)
    cv2.rectangle(m, (0, CAPTION), (W, H), (30, 30, 30), -1)
    return cv2.addWeighted(im, 0.62, m, 0.38, 0)


def overlap(a, b):
    w = max(0, min(a[2], b[2]) - max(a[0], b[0])); h = max(0, min(a[3], b[3]) - max(a[1], b[1]))
    return w * h


def frames_a():
    plate = cv2.resize(cv2.imread(os.path.join(HERE, "set_gemini", "bagel_kiosk_gemini_picked.jpg")), (W, H))
    out, report = [], {}
    for cfg, who in (("1", ["Q1"]), ("2 (Q2 near)", ["Q1", "Q2f"])):
        im = plate.copy(); ov = im.copy()
        bx = proj("A", *MARKS["BAKER"])[0]
        stand_in(ov, "A", "B", *MARKS["BAKER"], col=(90, 140, 210))
        cy = 548; ov[cy:] = plate[cy:]                                   # the counter (top at y 548) hides his legs
        heads = {}
        for n in sorted(who, key=lambda n: -proj("A", *MARKS[n])[2]):
            heads[n] = stand_in(ov, "A", n, *MARKS[n])
        im = mock(cv2.addWeighted(ov, 0.78, im, 0.22, 0))
        cv2.putText(im, "A  config " + cfg, (14, 130), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (20, 20, 20), 2)
        q1r = proj("A", *MARKS["Q1"])[0] + 52 * 6.0 / proj("A", *MARKS["Q1"])[2]
        bw = 62
        report[cfg] = {"baker_x": round(bx), "gap_Q1_to_baker_px": round(bx - bw - q1r)}
        if "Q2f" in heads:
            h = heads["Q2f"]; inside = max(0, min(h[2], W) - max(h[0], 0)) / (h[2] - h[0])
            report[cfg]["Q2_head_in_frame"] = "%d%%" % (100 * inside)
            report[cfg]["Q2_head_over_sign_px2"] = round(overlap(h, SIGN))
        out.append(im)
    return np.hstack(out), report


def frame_q(with_people=True):
    """setup Q: the work frame for Gemini (pavement, the kiosk front seen along the queue, a back wall)."""
    im = np.zeros((H, W, 3), np.uint8); im[:] = (78, 58, 40)                     # the dark street wall (BGR)

    def poly(pts, col):
        if pts is None or len(pts) < 3:
            return
        cv2.fillPoly(im, [np.int32(pts)], col, lineType=cv2.LINE_AA)
        cv2.polylines(im, [np.int32(pts)], True, (40, 30, 32), 3, cv2.LINE_AA)
    g = lambda x, y, z=0: (x, y, z)

    def clip(p3, near=0.25):
        """clip a 3D polygon to depth >= near, then project it."""
        dep = lambda p: proj("Q", *p)[2]
        out = []
        for i in range(len(p3)):
            a, b = p3[i], p3[(i + 1) % len(p3)]; da, db = dep(a), dep(b)
            if da >= near:
                out.append(a)
            if (da >= near) != (db >= near):
                t = (near - da) / (db - da); out.append(tuple(a[j] + t * (b[j] - a[j]) for j in range(3)))
        return [proj("Q", *p)[:2] for p in out] if len(out) >= 3 else None
    _poly = poly
    poly = lambda pts, col: _poly(clip(pts), col)

    def seg(a, b, col, w):
        p = clip([a, b, b])
        if p:
            cv2.line(im, tuple(np.int32(p[0])), tuple(np.int32(p[1])), col, w, cv2.LINE_AA)
    # the pavement (y < 0.0 and the strip west of the kiosk up to the wall at y 1.4)
    poly([g(-9, 1.4), g(3, 1.4), g(3, -3.0), g(-9, -3.0)], (160, 120, 100))
    for xx in np.arange(-9, 3.1, 1.0):
        seg(g(xx, 1.4), g(xx, -3.0), (130, 96, 82), 2)
    for yy in np.arange(-3, 1.5, 1.0):
        seg(g(-9, yy), g(3, yy), (130, 96, 82), 2)
    # the wall behind the queue, with a door (the street, not a shop: no signs)
    poly([g(-9, 1.4, 0), g(-1.6, 1.4, 0), g(-1.6, 1.4, 4), g(-9, 1.4, 4)], (96, 72, 52))
    poly([g(-5.2, 1.4, 0), g(-4.2, 1.4, 0), g(-4.2, 1.4, 2.2), g(-5.2, 1.4, 2.2)], (70, 90, 60))
    # the kiosk front (y = 0): planks, counter, window, awning, its left corner post
    poly([g(-1.6, 0, 0), g(1.6, 0, 0), g(1.6, 0, 1.0), g(-1.6, 0, 1.0)], (58, 52, 156))
    for xx in np.arange(-1.3, 1.6, 0.3):
        seg(g(xx, 0, 0.05), g(xx, 0, 0.95), (40, 30, 32), 2)
    poly([g(-1.6, -0.12, 1.0), g(1.6, -0.12, 1.0), g(1.6, -0.12, 1.07), g(-1.6, -0.12, 1.07)], (180, 222, 246))
    poly([g(-1.5, 0.1, 1.07), g(1.6, 0.1, 1.07), g(1.6, 0.1, 2.2), g(-1.5, 0.1, 2.2)], (110, 200, 250))
    poly([g(-1.6, 0, 0), g(-1.5, 0, 0), g(-1.5, 0, 2.3), g(-1.6, 0, 2.3)], (58, 52, 156))
    for i, xx in enumerate(np.arange(-1.7, 1.6, 0.4)):
        col = (60, 50, 160) if i % 2 == 0 else (200, 232, 248)
        poly([g(xx, -0.5, 2.3), g(xx + 0.4, -0.5, 2.3), g(xx + 0.4, 0.2, 2.7), g(xx, 0.2, 2.7)], col)
    if not with_people:
        return im
    ov = im.copy()
    heads = {n: stand_in(ov, "Q", n, *MARKS[n]) for n in sorted(("Q1", "Q2", "Q3", "Q4"), key=lambda n: -proj("Q", *MARKS[n])[2])}
    im = mock(cv2.addWeighted(ov, 0.8, im, 0.2, 0))
    cv2.putText(im, "Q  config 3-4", (14, 130), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (240, 240, 240), 2)
    rep = {n: {"x": round((h[0] + h[2]) / 2), "head_y": round((h[1] + h[3]) / 2), "head_r": round((h[2] - h[0]) / 2)} for n, h in heads.items()}
    return im, rep


if __name__ == "__main__":
    a, ra = frames_a(); q, rq = frame_q()
    cv2.imwrite(os.path.join(OUT, "kiosk_staging_v2_A.png"), a)
    cv2.imwrite(os.path.join(OUT, "kiosk_staging_v2_Q.png"), q)
    work = cv2.resize(frame_q(False), (1080, 1920), interpolation=cv2.INTER_CUBIC)
    cv2.imwrite(os.path.join(OUT, "17_queue_work.png"), work)
    print(ra); print(rq)
