"""E17 2.1 "Watch me, Dad.": Don's mouth by his voice on the Runway take (Tomas 21 Dec: "Don lūpas sutvarkyti").
Seedance gave the take with his mouth shut. Per frame of the line: the rig's closed mouth line is found on the take's
pixels (an ink run 10-45 px wide, at most 7 high, under his eyes, inside his face), and bb_shot13.mouth opens it by the
take's loudness (bb_shot13.envelope of bb_voices/takes/2.1_don_B.wav), at the line's measured centre and width. A
frame where the line is not found (his head mid-turn) keeps the take's own shut mouth.
  python3 bb_mouth21.py strip            -> v4/bb_mouth21_strip.png (before / after, every frame of the line)
  python3 bb_mouth21.py clip             -> runway/tear21/bb_2_1_v3.mp4 (540, the board's clip)
  python3 bb_mouth21.py master IN OUT    -> the 1080 master with the same mouths drawn natively at 2x"""
import os
import sys
import glob
import subprocess
import numpy as np
import cv2
import cairo

import bb_shot13 as S13

HERE = os.path.dirname(os.path.abspath(__file__))
EP = os.path.join(HERE, "..", "the-big-bang")
SRC = os.path.join(EP, "runway", "tear21", "bb_2_1_v2.mp4")
OUT = os.path.join(EP, "runway", "tear21", "bb_2_1_v3.mp4")
WAV = os.path.join(HERE, "bb_voices", "takes", "2.1_don_B.wav")
FPS = 30
ON = 0.5                       # the line in the clip (bb_talkboard3 CLIP_LINES["2.1"]: on 0.5 s)
LEN = 1.03 + 0.2
BOX = (330, 330, 530, 490)     # Don's face on the take while he speaks (540 px)
W_OPEN, H_OPEN = 1.0, 10.0     # the mouth as wide as its line; open up to 10 px (KEY_MOUTHS' Don: 30 x 10)
SHOT_T0 = 5.826666666666666    # 2.1's start in the board (times.json, v6.12)


def frames(src, d):
    os.makedirs(d, exist_ok=True)
    for f in glob.glob(os.path.join(d, "*.png")):
        os.remove(f)
    subprocess.run(["ffmpeg", "-v", "error", "-i", src, os.path.join(d, "%04d.png")], check=True)
    return sorted(glob.glob(os.path.join(d, "*.png")))


def find_mouth(img):
    """img: RGB uint8 540x960. Returns (cx, cy, w) of the closed mouth line, or None."""
    x0, y0, x1, y1 = BOX
    r = img[y0:y1, x0:x1].astype(int)
    ink = (r.max(axis=2) < 85).astype(np.uint8)
    n, lab, st, cen = cv2.connectedComponentsWithStats(ink, 8)
    eyes = [cen[i] for i in range(1, n) if 16 <= st[i][2] <= 36 and 16 <= st[i][3] <= 36 and st[i][4] >= 80]
    best = None
    for i in range(1, n):
        x, y, w, h, a = st[i]
        if not (10 <= w <= 45 and h <= 7 and w >= 3 * h):
            continue
        cx, cy = x + w / 2.0, y + h / 2.0
        if eyes and not any(0 < cy - ey < 55 and abs(cx - ex) < 50 for ex, ey in eyes):
            continue                                       # a mouth sits under an eye
        sk = r[max(0, y - 6):y, x:x + w]                    # skin right above it (no ink, warm)
        if sk.size == 0 or (sk[..., 0] < 170).mean() > 0.5:
            continue
        if best is None or w > best[2]:
            best = (x0 + cx, y0 + cy, float(w))
    if best is None and len(eyes) == 1:                     # head turned: the line runs into his outline; find the run
        ex, ey = eyes[0]                                    # of ink with skin right above and below it, under the eye
        skin = (r[..., 0] > 190) & (r[..., 1] > 150) & (r[..., 2] > 120) & (r[..., 0] - r[..., 2] > 40)
        H = r.shape[0]
        top = None
        for yy in range(int(ey + 22), min(H - 4, int(ey + 48))):
            xs = [xx for xx in range(max(0, int(ex - 48)), int(ex))
                  if ink[yy, xx] and (skin[yy - 4, xx] or skin[yy - 5, xx]) and (skin[yy + 4, xx] or skin[yy + 5, xx])]
            if len(xs) >= 8 and (top is None or len(xs) > top[2]):
                w_ = max(len(xs), 20)                       # the profile mouth: 20 px, its right end on the line's end
                top = (max(xs) + 1 - w_ / 2.0, yy, w_)
        if top:
            best = (x0 + top[0], y0 + top[1], float(top[2]))
    return best


def plan(paths):
    """frame index in the clip -> (cx, cy, w, open) for the frames of the line"""
    n = int(round(LEN * FPS)); i0 = int(round(ON * FPS))
    env = S13.envelope(WAV, n, 0.0)
    out = {}
    for j in range(n):
        k = i0 + j
        if k >= len(paths) or env[j] <= 0:
            continue
        img = cv2.cvtColor(cv2.imread(paths[k]), cv2.COLOR_BGR2RGB)
        m = find_mouth(img)
        if m:
            out[k] = (m[0], m[1], m[2], float(env[j]))
    return out


def draw(c, cx, cy, w, o):
    S13.MOUTH["_d"] = ((cx, cy - 1.0), w * W_OPEN, H_OPEN)
    S13.mouth(c, "_d", o)


def apply(path_in, path_out, m, scale=1):
    im = cairo.ImageSurface.create_from_png(path_in)
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, im.get_width(), im.get_height())
    c = cairo.Context(s); c.set_source_surface(im, 0, 0); c.paint()
    c.scale(scale, scale)
    draw(c, *m)
    s.write_to_png(path_out)


def strip():
    paths = frames(SRC, "/tmp/bb_mouth21/src")
    pl = plan(paths)
    ks = sorted(set(range(int(ON * FPS), int((ON + LEN) * FPS))) & set(range(len(paths))))
    x0, y0, x1, y1 = BOX
    W = 100
    sheet = np.full((2 * W + 20, len(ks) * W, 3), 255, np.uint8)
    for i, k in enumerate(ks):
        a = cv2.imread(paths[k])
        sheet[:W, i * W:(i + 1) * W] = cv2.resize(a[y0:y1, x0 + 30:x1 - 30], (W, W))
        if k in pl:
            apply(paths[k], "/tmp/bb_mouth21/one.png", pl[k])
            b = cv2.imread("/tmp/bb_mouth21/one.png")
        else:
            b = a
        sheet[W + 20:, i * W:(i + 1) * W] = cv2.resize(b[y0:y1, x0 + 30:x1 - 30], (W, W))
    out = os.path.join(EP, "v4", "bb_mouth21_strip.png")
    cv2.imwrite(out, sheet)
    print("wrote", out, "mouths on", len(pl), "of", len(ks), "frames")


def clip():
    paths = frames(SRC, "/tmp/bb_mouth21/src")
    pl = plan(paths)
    d = "/tmp/bb_mouth21/out"; os.makedirs(d, exist_ok=True)
    for f in glob.glob(os.path.join(d, "*.png")):
        os.remove(f)
    for k, p in enumerate(paths):
        q = os.path.join(d, "%04d.png" % (k + 1))
        if k in pl:
            apply(p, q, pl[k])
        else:
            os.link(p, q) if not os.path.exists(q) else None
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", str(FPS), "-i", os.path.join(d, "%04d.png"), "-i", SRC,
                    "-map", "0:v", "-map", "1:a?", "-c:v", "libx264", "-crf", "14", "-preset", "veryfast",
                    "-pix_fmt", "yuv420p", "-c:a", "copy", OUT], check=True)
    print("wrote", OUT, "mouths on", len(pl), "frames")


def master(src, dst):
    """the 1080 master: the same mouths, drawn at 2x on its own frames (board frame = shot start + clip frame)"""
    paths = frames(SRC, "/tmp/bb_mouth21/src")
    pl = plan(paths)
    b0 = int(round(SHOT_T0 * FPS))
    d = "/tmp/bb_mouth21/m"; os.makedirs(d, exist_ok=True)
    for f in glob.glob(os.path.join(d, "*.png")):
        os.remove(f)
    ks = sorted(pl)
    first, last = b0 + ks[0], b0 + ks[-1]
    subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-vf", "select='between(n\\,%d\\,%d)'" % (first, last),
                    "-vsync", "0", os.path.join(d, "%04d.png")], check=True)
    for k in ks:
        p = os.path.join(d, "%04d.png" % (b0 + k - first + 1))
        apply(p, p, pl[k], scale=2)
    # put them back over the master's frames, the rest untouched (one re-encode of the video, the AAC copied)
    expr = "%s" % (first)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-framerate", str(FPS), "-start_number", "1",
                    "-i", os.path.join(d, "%04d.png"),
                    "-filter_complex", "[1:v]setpts=PTS+%d/(%d*TB)[o];[0:v][o]overlay=eof_action=pass:enable='between(n,%d,%d)',format=yuv420p,"
                    "setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709" % (first, FPS, first, last),
                    "-map", "0:a", "-c:v", "libx264", "-crf", "12", "-preset", "slow",
                    "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
                    "-c:a", "copy", "-movflags", "+faststart", dst], check=True)
    print("wrote", dst, "frames", first, "-", last)


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "strip":
        strip()
    elif cmd == "clip":
        clip()
    elif cmd == "master":
        master(sys.argv[2], sys.argv[3])
