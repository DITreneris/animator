"""THE BIG BANG (episode 17), v6.11: the exit, back in sequence D (Tomas 21 Dec), made to match the film
(grill 21 Dec: "Fix exit, then test"; the black strip: "Our cartoon smoke over it").

On the source clip runway/act89/bb_act89_D.mp4, only in its exit (8.9-11.4 s):
- the Client's dark brown 'gloves' (an old Runway take) become his skin with his E14 oil, as every other shot of him
  (Tomas 21 Dec, A): each dark-brown blob that sits against his white shirt or his jeans is recoloured by its own
  shading (the ink lines kept), and gets bb_arms_rw's soft oil smudges; Father's cuffs, which sit against his red
  coat, are left alone;
- the take's black wedge and dark smoke edge at the right (the tilted reframe, from 9.34 s) are covered by the film's
  own cartoon smoke: puffs drawn as one cloud in the wipe's slate grey with its brown rim, rolling in from the right
  and growing into the take's own smoke wipe at 11.0 s.
Writes bb_act89_D_x.mp4 (sound copied); the board's d_cut reads it in v6.
"""
import math
import os
import subprocess
import sys

import cairo
import cv2
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(HERE, "..", "the-big-bang", "runway", "act89")
SRC = os.path.join(D, "bb_act89_D.mp4")
OUT = os.path.join(D, "bb_act89_D_x.mp4")
EXIT = (8.9, 11.4)
GLOVES = [False]     # 21 Dec: the colour recolour failed (a glove went flat without fingers, the far hand missed, the
                     # cigar caught in the wide shot): off until Tomas picks how (not sent, hands stop rule)
SMOKE = (9.30, 11.05)
SKIN = np.array([138, 174, 228], np.float32)          # BGR, client_ob.SKIN
OIL = np.array([0.11, 0.15, 0.21], np.float32) * 255


def gloves(f, t):
    """his two hands in this take: the dark-brown blobs of a hand's size at hand height (the wide shot until the
    reframe at 9.34 s, then the closer one); hair, the mat and the floor are other sizes or heights"""
    hsv = cv2.cvtColor(f, cv2.COLOR_BGR2HSV)
    h, s, v = hsv[..., 0].astype(int), hsv[..., 1].astype(int), hsv[..., 2].astype(int)
    m = ((h >= 2) & (h <= 16) & (s > 90) & (v > 26) & (v < 95)).astype(np.uint8)
    n, lab, st, cen = cv2.connectedComponentsWithStats(m, 8)
    keep = np.zeros_like(m)
    wide = t < 9.34
    amin, amax = (80, 1400) if wide else (1200, 6000)
    ymin, ymax = (520, 690) if wide else (500, 720)
    for i in range(1, n):
        x, y, w, hh, a = st[i]
        if amin <= a <= amax and ymin <= cen[i][1] <= ymax and x > 60:
            keep[lab == i] = 1
    return keep


def recolor(f, keep):
    if not keep.any():
        return f
    g = f.astype(np.float32)
    lum = g.mean(2)
    k = keep.astype(bool) & (lum > 24)                 # the ink lines stay ink
    if not k.any():
        return f
    ls = cv2.GaussianBlur(lum, (0, 0), 3.0)                   # the shading, not the take's grain
    ref = np.percentile(ls[k], 85) + 1e-6
    shade = np.clip(0.88 + 0.12 * (ls / ref), 0.80, 1.0)
    out = g.copy()
    out[k] = SKIN[None, :] * shade[k][:, None]
    # the oil: a few soft smudges per blob, at fixed fractions of its box (they ride with it)
    lay = np.zeros(keep.shape, np.float32)
    n, lab, st, _ = cv2.connectedComponentsWithStats(keep, 8)
    for i in range(1, n):
        x, y, w, hh, a = st[i]
        for j, (u, vv, rr) in enumerate([(0.35, 0.35, 0.16), (0.62, 0.62, 0.13)]):
            cv2.ellipse(lay, (int(x + u * w), int(y + vv * hh)), (max(2, int(rr * w)), max(2, int(rr * w * 0.75))),
                        20 * j, 0, 360, 0.5, -1)
    lay = cv2.GaussianBlur(lay, (0, 0), 1.2) * k
    out = out * (1 - lay[..., None]) + OIL[None, None, :] * lay[..., None]
    return np.clip(out, 0, 255).astype(np.uint8)


def puffs(t):
    """the cloud's blobs at source time t: a column at the right edge, rolling in and swelling into the wipe"""
    u = (t - SMOKE[0]) / (SMOKE[1] - SMOKE[0])
    if u <= 0:
        return []
    rng = np.random.RandomState(4)
    out = []
    for i in range(14):
        y = -40 + i * 82 + rng.uniform(-30, 30)
        x0 = 600 + rng.uniform(-18, 30)
        reach = 48 + 12 * u + 260 * max(0.0, (u - 0.82) / 0.18) ** 1.5   # v6.12: narrower (cold: "a wall")
        x = x0 - reach + 10 * math.sin(t * 2.2 + i)
        r = 34 + 10 * u + rng.uniform(-10, 12) + 4 * math.sin(t * 3 + i * 1.7)
        out.append((x, y + 6 * math.sin(t * 1.5 + i) - 40 * (t - SMOKE[0]), r))   # rising, as smoke does
        out.append((x + 40 + rng.uniform(-10, 12), y + 40 + rng.uniform(-12, 12), r * rng.uniform(0.7, 1.0)))
    return out


def draw_smoke(f, t):
    bl = puffs(t)
    if not bl:
        return f
    h, w = f.shape[:2]
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h)
    c = cairo.Context(s)
    rim, body, lite = (0.30, 0.24, 0.20), (0.36, 0.38, 0.42), (0.47, 0.49, 0.53)   # v6.12: lighter, softer
    for x, y, r in bl:
        c.set_source_rgb(*rim); c.arc(x, y, r + 3.0, 0, 2 * math.pi); c.fill()
    for x, y, r in bl:
        c.set_source_rgb(*body); c.arc(x, y, r, 0, 2 * math.pi); c.fill()
    for x, y, r in bl:
        c.set_source_rgb(*lite); c.arc(x - r * 0.18, y - r * 0.2, r * 0.55, 0, 2 * math.pi); c.fill()
    a = np.ndarray((h, s.get_stride() // 4, 4), np.uint8, s.get_data())[:, :w]
    al = a[..., 3:4].astype(np.float32) / 255
    al = al * 0.88                                                       # a little of the room through it
    return np.clip(f * (1 - al) + a[..., :3] * al / np.maximum(a[..., 3:4] / 255.0, 1e-3), 0, 255).astype(np.uint8)


def main():
    cap = cv2.VideoCapture(SRC)
    fps = cap.get(cv2.CAP_PROP_FPS) or 30
    w, h = int(cap.get(3)), int(cap.get(4))
    p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "%dx%d" % (w, h),
                          "-r", str(fps), "-i", "-", "-i", SRC, "-map", "0:v", "-map", "1:a?", "-c:v", "libx264",
                          "-preset", "veryfast", "-crf", "14", "-pix_fmt", "yuv420p", "-c:a", "copy", OUT],
                         stdin=subprocess.PIPE)
    i = 0
    while True:
        ok, f = cap.read()
        if not ok:
            break
        t = i / fps
        if EXIT[0] <= t < EXIT[1]:
            if GLOVES[0] and t < 10.8:                         # into the wipe his hands are gone in the smoke
                f = recolor(f, gloves(f, t))
            if t >= SMOKE[0]:
                f = draw_smoke(f, t)
        p.stdin.write(f.tobytes()); i += 1
    p.stdin.close(); p.wait()
    print("wrote", OUT, i, "frames")


if __name__ == "__main__":
    if sys.argv[1:] == ["stills"]:
        cap = cv2.VideoCapture(SRC); outs = []
        for t in (9.0, 9.4, 9.6, 9.9, 10.15, 10.4, 10.65, 10.9):
            cap.set(0, t * 1000); ok, f = cap.read()
            g = recolor(f, gloves(f, t)) if t < 10.8 else f.copy()
            if t >= SMOKE[0]:
                g = draw_smoke(g, t)
            outs.append(np.vstack([cv2.resize(f, (216, 384)), cv2.resize(g, (216, 384))]))
        cv2.imwrite(os.path.join(HERE, "..", "the-big-bang", "v4", "bb_exit_fix_stills.png"), np.hstack(outs))
    else:
        main()
