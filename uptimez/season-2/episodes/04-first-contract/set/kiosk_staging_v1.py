"""The bagel kiosk staging plan v1 (G2b; Tomas 22 Dec: the baker and up to 4 people in the queue: 1 with the baker,
2 with the baker, 3 among themselves, 4 standing and quarrelling). Reusable for the whole season (R2 gossip too).
  sheet 1: top-down plan: marks, the queue line, camera setups A, Q, INS, the line of action;
  sheet 2: setup A on the picked plate, configs 1 and 2, grey stand-ins (sizes and dead zones, no acting).
Screen positions are computed from the top-down marks (no constants per shot), so the two sheets can't disagree.
  python3 kiosk_staging_v1.py [out]"""
import math, os, sys
import cairo, cv2, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1] if len(sys.argv) > 1 else HERE
# top-down, metres: x east, y north. The counter front is y = 0, the kiosk 3.2 m wide, x -1.6..1.6.
MARKS = {"BAKER": (0.0, 0.55), "Q1": (-0.6, -0.6), "Q2c": (-1.3, -0.85), "Q2": (-1.35, -0.85), "Q3": (-2.15, -1.1), "Q4": (-2.95, -1.35)}
FACE = {"BAKER": "W", "Q1": "E", "Q2c": "E", "Q2": "E", "Q3": "E", "Q4": "E"}       # where each looks at rest (the queue faces the kiosk)
CAMS = {  # name: (position, look-at, horizontal field of view in degrees)
    "A":   ((0.0, -6.0), (0.0, 0.0), 30),     # the counter, the picked plate
    "Q":   ((1.6, -3.6), (-1.4, -0.7), 44),   # the queue: from the pavement past the kiosk's left... looking back along it
}


def screen_x(cam, p, w=540):
    (cx, cy), (lx, ly), fov = CAMS[cam]
    dx, dy = lx - cx, ly - cy; n = math.hypot(dx, dy); dx, dy = dx / n, dy / n
    rx, ry = dy, -dx                                    # the camera's right
    px, py = p[0] - cx, p[1] - cy
    depth = px * dx + py * dy; side = px * rx + py * ry
    return w / 2 + side / depth * (w / 2) / math.tan(math.radians(fov / 2)), depth


def plan(path):
    W, H = 1080, 1080; s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(s)
    c.set_source_rgb(0.97, 0.95, 0.90); c.paint()
    S, ox, oy = 110, 640, 330                             # px per metre, origin

    def P(x, y): return ox + x * S, oy - y * S
    def txt(t, x, y, size=22, col=(0.13, 0.12, 0.16), bold=True):
        c.select_font_face("DejaVu Sans", 0, 1 if bold else 0); c.set_font_size(size); c.set_source_rgb(*col)
        c.move_to(x, y); c.show_text(t)
    c.set_source_rgb(0.55, 0.57, 0.66); c.rectangle(0, oy + 0.2 * S, W, H); c.fill()          # pavement
    for i in range(0, W, 90):
        c.set_source_rgba(1, 1, 1, 0.25); c.move_to(i, oy + 0.2 * S); c.line_to(i - 120, H); c.stroke()
    x0, y0 = P(-1.6, 1.4); x1, y1 = P(1.6, 0)
    c.set_source_rgb(0.62, 0.20, 0.23); c.rectangle(x0, y0, x1 - x0, y1 - y0); c.fill()        # the kiosk
    c.set_source_rgb(0.99, 0.84, 0.50); c.rectangle(x0 + 10, y0 + 10, x1 - x0 - 20, y1 - y0 - 10); c.fill()
    c.set_source_rgb(0.95, 0.88, 0.75); c.rectangle(x0, y1 - 16, x1 - x0, 22); c.fill()        # the counter
    txt("KIOSK", x0 + 16, y0 + 36, 20)
    txt("counter", x0 + 16, y1 - 22, 16, bold=False)
    # the queue line and the line of action
    c.set_source_rgba(0.62, 0.20, 0.23, 0.8); c.set_line_width(4); c.set_dash([10, 8])
    c.move_to(*P(*MARKS["Q4"])); c.line_to(*P(*MARKS["Q1"])); c.line_to(*P(*MARKS["BAKER"])); c.stroke(); c.set_dash([])
    for name, (x, y) in MARKS.items():
        if name == "Q2c":
            px, py = P(x, y); c.set_source_rgba(0.25, 0.35, 0.55, 0.45); c.arc(px, py, 18, 0, 2 * math.pi); c.fill(); txt("Q2 (cfg 2)", px - 40, py - 28, 15, bold=False); continue
        px, py = P(x, y); col = (0.85, 0.55, 0.24) if name == "BAKER" else (0.25, 0.35, 0.55)
        c.set_source_rgb(*col); c.arc(px, py, 24, 0, 2 * math.pi); c.fill()
        a = math.pi if FACE[name] == "W" else 0
        c.set_source_rgb(0.13, 0.12, 0.16); c.set_line_width(5); c.move_to(px, py)
        c.line_to(px + math.cos(a) * 40, py - math.sin(a) * 40); c.stroke()
        txt(name, px - 22, py + 50, 18)
    for name, ((cx, cy), (lx, ly), fov) in CAMS.items():
        px, py = P(cx, cy); ang = math.atan2(-(ly - cy), lx - cx)
        c.set_source_rgba(0.13, 0.12, 0.16, 0.10)
        c.move_to(px, py); c.arc(px, py, 900, ang - math.radians(fov / 2), ang + math.radians(fov / 2)); c.close_path(); c.fill()
        c.set_source_rgb(0.13, 0.12, 0.16); c.rectangle(px - 22, py - 16, 44, 32); c.fill()
        txt(name, px - 10 if len(name) == 1 else px - 22, py + 9, 22, (1, 1, 1))
    txt("Top-down. The queue stands along the pavement WEST of the counter and faces the kiosk.", 30, 40, 20)
    txt("Line of action = the queue line: cameras stay on its south side (A, Q), never behind the counter.", 30, 70, 20, bold=False)
    txt("Screen order in A and in Q: Q4 Q3 Q2 Q1 | BAKER  (the queue left, the baker right; looks go right)", 30, 100, 20, bold=False)
    s.write_to_png(path); return path


def frame_a(path):
    """setup A on the picked plate: config 1 (Q1 at the counter) and config 2 (Q1 + Q2), grey stand-ins."""
    plate = cv2.resize(cv2.imread(os.path.join(HERE, "set_gemini", "bagel_kiosk_gemini_picked.jpg")), (540, 960))
    tiles = []
    for cfg, who in ((1, ["Q1"]), (2, ["Q1", "Q2c"])):
        im = plate.copy()
        ov = im.copy()
        bx, _ = screen_x("A", MARKS["BAKER"])
        cv2.ellipse(ov, (int(bx), 395), (40, 46), 0, 0, 360, (90, 140, 210), -1)               # the baker, behind the counter
        cv2.rectangle(ov, (int(bx) - 62, 440), (int(bx) + 62, 575), (90, 140, 210), -1)
        for n in sorted(who, key=lambda n: -screen_x("A", MARKS[n])[1]):
            x, d = screen_x("A", MARKS[n]); k = 6.0 / d                                     # nearer = bigger
            fy = int(830 + (6.6 - d) * 60)
            hx, hy, hr = int(x), int(fy - 480 * k), int(40 * k)
            cv2.rectangle(ov, (hx - int(52 * k), hy + hr), (hx + int(52 * k), fy), (110, 110, 110), -1)
            cv2.ellipse(ov, (hx, hy), (hr, int(hr * 1.1)), 0, 0, 360, (110, 110, 110), -1)
            cv2.putText(ov, n, (hx - 22, hy + 8), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        im = cv2.addWeighted(ov, 0.75, im, 0.25, 0)
        mock = im.copy()
        cv2.rectangle(mock, (0, 0), (540, 96), (30, 30, 30), -1); cv2.rectangle(mock, (470, 380), (540, 860), (30, 30, 30), -1)
        cv2.rectangle(mock, (0, 720), (540, 960), (30, 30, 30), -1)
        im = cv2.addWeighted(im, 0.6, mock, 0.4, 0)
        cv2.putText(im, "A  config %d" % cfg, (14, 130), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (20, 20, 20), 2)
        tiles.append(im)
    cv2.imwrite(path, np.hstack(tiles)); return path


if __name__ == "__main__":
    print(plan(os.path.join(OUT, "kiosk_staging_plan_v1.png")))
    print(frame_a(os.path.join(OUT, "kiosk_staging_A_v1.png")))
    for cam in CAMS:
        print(cam, {n: round(screen_x(cam, p)[0]) for n, p in MARKS.items()})
