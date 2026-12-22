"""THE BIG BANG (episode 17): Father's mouth moved up a few pixels to the cigar, in the Runway takes (Tomas 19 Dec: "gali
lūpas patvarkyti ramybės būsenoje per kelis pikselius?").

Our keys drew the cigar on his cheek above the mouth line, and both takes carry it. Where his mouth is the resting line
(not the "o" of a puff), that line is found in each frame (the darkest wide row under the cigar, left of it), painted
over with the skin beside it, and drawn again DY px higher, so it meets the cigar's lower half. Frames where no resting
line is found (the puff) are left as they are.

  python3 bb_lips.py   ->  ../the-big-bang/runway/takes/<take>_lips.mp4 (+ a before/after crop sheet)
"""
import os
import sys
import subprocess
import numpy as np
import cv2

HERE = os.path.dirname(os.path.abspath(__file__))
TAKES = os.path.join(HERE, "..", "the-big-bang", "runway", "takes")
TARGET_Y = 623          # where the line should sit (720x1280): the cigar's lower half at its mouth end
X0, X1 = 110, 172       # the window the line lies in (it runs to the cigar's end)
SEARCH = (618, 646)


def fix(img, log):
    """the resting line = the dark connected shape under the cigar, wide and flat, starting left of the cigar's end;
    painted out by inpainting (no box of flat skin) and drawn again DY px higher."""
    y0, y1 = SEARCH
    a = img[y0:y1, X0:X1].astype(np.int16)
    dark = (a.max(2) < 95).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(dark, 8)
    best = None
    for i in range(1, n):
        x, y, w, h, area = st[i]
        if w >= 0.5 * (X1 - X0) and h <= 9 and x < 20 and (best is None or area > st[best][4]):
            best = i
    if best is None:                                          # no resting line (the puff's "o", a hand over it)
        log.append(None); return img
    x, y, w, h, _ = st[best]
    m = (lab == best)
    dy = (y0 + y + h // 2) - TARGET_Y
    if dy <= 1:
        log.append(0); return img
    out = img.copy()
    big = np.zeros(img.shape[:2], np.uint8)
    big[y0:y1, X0:X1] = cv2.dilate(m.astype(np.uint8), np.ones((5, 5), np.uint8))
    out = cv2.inpaint(out, big, 4, cv2.INPAINT_TELEA)        # the old line painted out with the skin around it
    soft = cv2.dilate(m.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool)
    ys, xs = np.nonzero(soft)
    ok = (ys + y0 - dy) >= 0
    out[ys[ok] + y0 - dy, xs[ok] + X0] = img[ys[ok] + y0, xs[ok] + X0]   # and drawn again dy higher, edges included
    log.append(dy)
    return out


def run(name):
    src = os.path.join(TAKES, name + ".mp4")
    cap = cv2.VideoCapture(src)
    fps = cap.get(cv2.CAP_PROP_FPS)
    frames, log = [], []
    while True:
        ok, f = cap.read()
        if not ok:
            break
        frames.append((f, fix(f, log)))
    h, w = frames[0][0].shape[:2]
    out = os.path.join(TAKES, name + "_lips.mp4")
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "%dx%d" % (w, h),
                          "-r", str(fps), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "14",
                          "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    for _, f in frames:
        p.stdin.write(f.tobytes())
    p.stdin.close(); p.wait()
    moved = [d for d in log if d]
    print("%s: %d frames, moved in %d (dy %s), puff/none %d" % (name, len(log), len(moved),
          "%d-%d" % (min(moved), max(moved)) if moved else "-", log.count(None)))
    idx = [int(i * (len(frames) - 1) / 5) for i in range(6)]
    sheet = np.vstack([np.hstack([cv2.resize(frames[i][0][560:650, 70:200], (390, 270), interpolation=cv2.INTER_NEAREST),
                                  cv2.resize(frames[i][1][560:650, 70:200], (390, 270), interpolation=cv2.INTER_NEAREST)])
                       for i in idx])
    cv2.imwrite(os.path.join(TAKES, "..", "..", "opening", name + "_lips_check.png"), sheet)


if __name__ == "__main__":
    for n in sys.argv[1:] or ["rw_light_v1_seedance_4s", "rw_v3_seedance_8s"]:
        run(n)
