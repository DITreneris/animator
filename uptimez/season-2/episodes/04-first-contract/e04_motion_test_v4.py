"""E04 twist motion test v4 (Tomas 21 Dec: "sutvarkom, commit and push" on the v3 cold test, which passed: 5/5,
"he saw it" 3/3 through the cut him -> what he sees -> him). v4 fixes the three faults all three viewers shared:
  a his eyeline showed her face from the front, though his office is behind her ("the camera pushing in, not his
    eyes"): the eyeline is now the floor only, a little from above: the splash, the cup, her hem and the spoon.
  b the drop hung high and landed far from the bin: a low, short arc; the splash right beside the shredder.
  c he was tiny in the wide: the hall camera a step closer.
E04 twist motion test v3 (Tomas 21 Dec: "proceed" on the v2 cold test).
v2: 4/5, "he saw it" yes from 1 of 3; his eye direction read differently by each viewer (ON and BACK, the same
drawing, read as two directions): at these sizes the eyes don't carry direction. All three asked, unprompted, for
the shot of what he sees. v3 changes the cut, not the pupils (the rules: the same misread after fixes = change the
gesture, not its position):
  1 the hall, wide (camera a touch closer: he is bigger behind the glass); she flicks; the coffee is a stream now
    (a teardrop stretched along its flight, drops behind it), not a ball.
  2 Father's close-up through the glass: ON. The glass is shown (its frame at the edge, a reflection band).
  3 NEW, his eyeline: the hall seen through his window (the window frame and the blinds' bar in the foreground):
    the splash on the floor, the cup, her smiling.
  4 Father's close-up: BACK, held. His face does not move (D66).
Silent, 30 fps. Writes <out>/e04_motion_v4.mp4, a 270 px copy and 4 / 8 fps sheets.
  python3 e04_motion_test_v3.py <out dir>"""
import math, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1]
sys.path.insert(0, HERE)
import e04_motion_test_v2 as M
P, EY = M.P, M.EY
import cv2, numpy as np
from kit import ellipse, cut

FPS = 30
P.CAM1 = (618, 334, 1.75)                          # shot 1: a touch closer, he is bigger behind the glass
CAM_POV = (540, 462, 4.50)                         # v4: the floor; her face above the frame                         # shot 3: the splash, the shredder and cup, her
BROWN = (0.33, 0.20, 0.10)
ARC = 55
M.DROP_TO = (512, 452)
ON_N, POV_N, BACK_N = 22, 32, 40


def stream_at(u):
    """the coffee as a stream: a teardrop along its flight, two drops behind; at u >= 1 the splash."""
    def pos(t):
        x0, y0 = M.DROP_FROM; x1, y1 = M.DROP_TO
        return x0 + (x1 - x0) * t, y0 + (y1 - y0) * t - ARC * math.sin(math.pi * t)

    def draw(k):
        if u >= 1.0:
            x1, y1 = M.DROP_TO
            ellipse(k, x1, y1, 17, 5.2, BROWN, 9002, shadow=False, lw=1.6)
            for dx, dy, r in ((-22, -3, 3.0), (20, -5, 2.6), (-9, -9, 2.2)):
                ellipse(k, x1 + dx, y1 + dy, r, r * 0.8, BROWN, 9010 + dx, shadow=False, lw=1.0)
            return
        hx, hy = pos(u)
        tx, ty = pos(max(0.0, u - 0.10))
        g = math.atan2(hy - ty, hx - tx)
        nx, ny = -math.sin(g), math.cos(g)
        r = 5.5
        pts = [(tx, ty), (hx + nx * r, hy + ny * r)]
        for i in range(9):                                       # the round head
            a = g + math.pi / 2 - math.pi * i / 8
            pts.append((hx + math.cos(a) * r, hy + math.sin(a) * r))
        pts.append((hx - nx * r, hy - ny * r))
        cut(k, pts, BROWN, shadow=False, lw=1.5)
        for i, d in enumerate((0.16, 0.22)):
            px, py = pos(max(0.0, u - d))
            ellipse(k, px, py, 2.6 - i * 0.6, 2.6 - i * 0.6, BROWN, 9030 + i, shadow=False, lw=1.0)
    return draw


M.drop_at = stream_at


def glass_over(im, side="left"):
    """the window between him and us: the frame at one edge, a soft reflection band across."""
    h, w = im.shape[:2]
    over = im.copy()
    pts = np.array([[int(w * 0.10), 0], [int(w * 0.32), 0], [int(w * 0.02), h], [-int(w * 0.20), h]], np.int32)
    cv2.fillPoly(over, [pts], (255, 255, 255))
    pts2 = pts + [int(w * 0.30), 0]
    cv2.fillPoly(over, [pts2], (255, 255, 255))
    im = cv2.addWeighted(over, 0.10, im, 0.90, 0)
    x0 = 0 if side == "left" else w - 46
    cv2.rectangle(im, (x0, 0), (x0 + 46, h), (52, 56, 60), -1)              # the frame (BGR, dark grey)
    lx = x0 + (40 if side == "left" else 6)
    cv2.line(im, (lx, 0), (lx, h), (120, 126, 130), 3)                      # its inner edge catching light
    return im


def pov():
    """his eyeline: the hall through his window; the blinds' bottom bar and the frame in the foreground."""
    keep = P.CAM1
    P.CAM1 = CAM_POV
    try:
        im = M.hall(P.BEATS["1c"], 1.0)
    finally:
        P.CAM1 = keep
    h, w = im.shape[:2]
    im = glass_over(im, "right")
    cv2.rectangle(im, (0, 0), (w, 70), (64, 70, 74), -1)                    # the blinds' bottom bar
    for i in range(3):
        cv2.line(im, (0, 22 + i * 16), (w, 22 + i * 16), (110, 116, 120), 2)
    return im


def main():
    os.makedirs(OUT, exist_ok=True)
    frames = M.shot1()
    on = glass_over(M.father_close_v2(M.LOOKS["ON"], 6.5, 0.0))
    back = glass_over(M.father_close_v2(M.LOOKS["BACK"], 6.5, 0.3))
    frames += [on] * ON_N
    frames += [pov()] * POV_N
    frames += [back] * BACK_N
    raw = os.path.join(OUT, "e04_motion_v4.mp4")
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1080x1920",
                          "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
                          "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
                          raw], stdin=subprocess.PIPE)
    for f in frames:
        p.stdin.write(np.ascontiguousarray(f).tobytes())
    p.stdin.close(); p.wait()
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", raw, "-vf", "scale=270:480", "-c:v", "libx264", "-preset",
                    "veryfast", "-crf", "20", os.path.join(OUT, "e04_motion_v4_270.mp4")], check=True)
    for fps, w, name in ((4, 360, "sheet_4fps.png"), (8, 270, "sheet_8fps.png")):
        step = FPS // fps
        tiles = []
        for n, i in enumerate(range(0, len(frames), step)):
            im = cv2.resize(frames[i], (w, int(w * 16 / 9)), interpolation=cv2.INTER_AREA)
            im = cv2.copyMakeBorder(im, 26, 4, 4, 4, cv2.BORDER_CONSTANT, value=(255, 255, 255))
            cv2.putText(im, "%d  %.2fs" % (n + 1, i / float(FPS)), (6, 19), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 0), 1,
                        cv2.LINE_AA)
            tiles.append(im)
        while len(tiles) % 6:
            tiles.append(np.full_like(tiles[0], 255))
        cv2.imwrite(os.path.join(OUT, name), np.vstack([np.hstack(tiles[i:i + 6]) for i in range(0, len(tiles), 6)]))
    print("frames", len(frames), "= %.2f s" % (len(frames) / float(FPS)))


if __name__ == "__main__":
    main()
