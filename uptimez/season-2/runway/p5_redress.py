"""P5 (Runway take v1, Pam's extinguisher) re-dressed into Ruby's studio (DOWNTIME C, Tomas 20 Dec: "mums reikia
derintis prie šito" - the take is the master, the studio goes behind it). Per frame: the take's flat cream wall and
floor (one tone, ~BGR 218,235,245, shadows a little darker) is found by a flood fill from the frame's top and side
edges, bounded by the ink outlines, and replaced by the studio plate (studio_downtime_s2, no furniture) at the take's
scale; the take's people, chairs, table, mugs and foam stay its own pixels. Our own contact shadows go under the legs.
  python3 p5_redress.py <take.mp4> <out.mp4> [still.png]"""
import os, sys, subprocess
import cv2, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "split")); sys.path.insert(0, os.path.join(HERE, "..", "..", "src"))
import cairo
import studio_downtime_s2 as SD

TW, TH = 720, 1280
BG = np.array([218, 235, 245], np.float32)
TOL = 34                                                   # colour distance that is still wall (the soft shadows too)
FLOOR_TAKE = 800                                           # the take's chairs stand from about here down


def plate():
    SD.TV_PIC[0] = SD.uptimez_hq()                         # the news screen shows UptimeZ HQ (Tomas 20 Dec)
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, TW, TH)
    c = cairo.Context(s); c.scale(TW / SD.W, TH / SD.H)
    SD.studio(SD.kit.Ctx(c, 0), "C", furniture=False)
    c.identity_matrix(); rug_take(c)
    s.flush()
    a = np.ndarray((TH, TW, 4), np.uint8, s.get_data())[..., :3].copy()
    return a


RUG_TAKE = (360, 1045, 345, 92)                           # the rug under the take's chairs and table (take px)


def rug_take(c):
    """the v3 rug (cream, burgundy and gold rims) where the take's furniture stands: its own soft shadows land on it"""
    import math
    x, y, rx, ry = RUG_TAKE
    def oval(dy, sx, sy):
        c.save(); c.translate(x, y + dy); c.scale(sx, sy); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
    oval(9, rx, ry); c.set_source_rgb(*SD.RUG_EDGE); c.fill()
    oval(0, rx, ry); c.set_source_rgb(245 / 255, 235 / 255, 218 / 255); c.fill_preserve()
    c.set_source_rgb(*SD.INK); c.set_line_width(3); c.stroke()
    for (ix, iy), col, lw in (((rx - 14, ry - 6), SD.BURGUNDY, 3.6), ((rx - 22, ry - 10), SD.RUBY["gold"], 2.4)):
        oval(0, ix, iy); c.set_source_rgb(*col); c.set_line_width(lw); c.stroke()


def bg_mask(fr):
    d = np.linalg.norm(fr.astype(np.float32) - BG, axis=2)
    cand = (d < TOL).astype(np.uint8)
    n, lab = cv2.connectedComponents(cand, connectivity=4)
    edge = set(np.unique(np.concatenate([lab[0], lab[:, 0], lab[:, -1], lab[-1]]))) - {0}
    m = np.isin(lab, list(edge)).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8))
    return m


def redress(fr, pl):
    m = bg_mask(fr).astype(np.float32)
    m = cv2.GaussianBlur(m, (3, 3), 0)[..., None]
    return (pl * m + fr * (1 - m)).astype(np.uint8)


if __name__ == "__main__":
    src, dst = sys.argv[1], sys.argv[2]
    pl = plate().astype(np.float32)
    cap = cv2.VideoCapture(src)
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{TW}x{TH}", "-r", "24",
                          "-i", "-", "-vf", "scale=1080:1920:flags=lanczos,fps=30,setsar=1", "-c:v", "libx264", "-preset",
                          "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", "-an", dst], stdin=subprocess.PIPE)
    n = 0
    while True:
        ok, fr = cap.read()
        if not ok:
            break
        out = redress(fr, pl)
        if n == 0 and len(sys.argv) > 3:
            cv2.imwrite(sys.argv[3], out)
        p.stdin.write(out.tobytes()); n += 1
    p.stdin.close(); p.wait()
    print("frames", n)
