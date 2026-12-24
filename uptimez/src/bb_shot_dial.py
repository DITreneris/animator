"""THE BIG BANG (episode 17), P7 segment 2b: the dial inserts 3.1i (amber) and 5.5 (red) as takes (21 Dec, /grill-me:
"Machine inserts" picked; the build-up to the bang).

The board's two inserts were still keys (94 % and 96 % of frames unchanged). Here the same key moves, drawn by the same
prop (rv_props2.machine: its own dial, its own steam), only the needle's place, the steam's clock and the camera's
shudder change per frame:
- 3.1i (0.6 s): a small dip (anticipation), the needle swings up past orange (accent), settles back on orange with a
  tremble; one shudder of the casing as it lands; the steam a little faster.
- 5.5 (0.8 s): the needle snaps from orange into the red, slams the end stop and bounces, then buzzes against it; the
  casing shakes the whole time, harder at the slam; the steam fast.
The shake is the camera's (the whole picture, scaled 3 % so no edge shows), as the board's other shakes.

  python3 bb_shot_dial.py   ->  ../the-big-bang/runway/dials/bb_3_1i_v1.mp4, bb_5_5_v1.mp4 (540, no sound)
"""
import math
import os
import subprocess
import sys

import cairo
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "the-big-bang", "runway", "dials")
V = 2
FPS = 30
ZOOM = 1.03
# v2 (21 Dec, an outside audit -> Tomas "darom su drebejimu"): the needle from frame tables (degrees from 12 o'clock,
# clockwise), not one formula: 3.1i an elastic spring with two clear rebounds; 5.5 an overload with a rhythm (slam,
# bounce, slam again, nerves, a dead freeze, one more small slam, freeze). The casing's shake only ON the slams
# (2 frames each), the camera still otherwise; one stylised blur frame on the fastest move; the needle 6 % shorter
# (rv_props2.NEEDLE_R, set by the v6 board).
KEYS = {
    "3.1i": [(0, -80), (2, -90), (4, -15), (6, 70), (9, 24), (12, 39), (15, 33), (18, 35)],
    "5.5": [(0, 33), (2, 116), (3, 107), (4, 106), (6, 116), (7, 113), (12, 113), (17, 114), (18, 111), (19, 116),
            (24, 116)],
}
NERVES = {"5.5": (7, 12, 3.0)}                   # frames a..b: +-3 deg, every frame the other way
SLAMS = {"3.1i": [(6, 1.5)], "5.5": [(2, 3.2), (6, 2.6), (19, 1.6)]}   # frame, px: the casing jolts, 2 frames
BLUR = {"3.1i": 5, "5.5": 1}                     # the fastest frame: 5 samples across its move, averaged


def pchip(keys, x):
    """monotone cubic through the keys (no overshoot past a key: the peaks are the keys)"""
    xs = [k[0] for k in keys]; ys = [float(k[1]) for k in keys]
    if x <= xs[0]:
        return ys[0]
    if x >= xs[-1]:
        return ys[-1]
    n = len(xs)
    h = [xs[i + 1] - xs[i] for i in range(n - 1)]
    d = [(ys[i + 1] - ys[i]) / h[i] for i in range(n - 1)]
    m = [0.0] * n
    m[0], m[-1] = d[0], d[-1]
    for i in range(1, n - 1):
        if d[i - 1] * d[i] <= 0:
            m[i] = 0.0
        else:
            w1, w2 = 2 * h[i] + h[i - 1], h[i] + 2 * h[i - 1]
            m[i] = (w1 + w2) / (w1 / d[i - 1] + w2 / d[i])
    i = max(j for j in range(n - 1) if xs[j] <= x)
    t = (x - xs[i]) / h[i]
    h00, h10, h01, h11 = 2 * t ** 3 - 3 * t ** 2 + 1, t ** 3 - 2 * t ** 2 + t, -2 * t ** 3 + 3 * t ** 2, t ** 3 - t ** 2
    return h00 * ys[i] + h10 * h[i] * m[i] + h01 * ys[i + 1] + h11 * h[i] * m[i + 1]


def deg_at(sid, fr):
    a = pchip(KEYS[sid], fr)
    if sid in NERVES:
        f0, f1, amp = NERVES[sid]
        if f0 <= fr <= f1:
            a += amp * (1 if int(round(fr)) % 2 else -1)
    return a


def to_v(deg):
    return (deg + 117.0) / 234.0                  # rv_props2: a0 0.85 pi .. a1 2.15 pi; 12 o'clock = 1.5 pi


def shake(sid, i):
    for f, px in SLAMS.get(sid, []):
        if i == f:
            return px
        if i == f + 1:
            return -0.5 * px
    return 0.0


def ease(u):
    u = max(0.0, min(1.0, u))
    return u * u * (3 - 2 * u)


def spring(u, k=9.0, w=22.0):
    """0 -> 1 with an overshoot that rings down"""
    if u <= 0:
        return 0.0
    return 1.0 - math.exp(-k * u) * math.cos(w * u)


def take_31i(t):
    """needle (0..1 on the dial), steam speed, shake px"""
    v = 0.15 - 0.03 * ease(t / 0.07)                          # from the green it showed until now: the dip
    if t > 0.07:
        v = 0.12 + (0.64 - 0.12) * spring(t - 0.07, k=8.0, w=20.0)
    v += 0.006 * math.sin(t * 2 * math.pi * 13)               # the tremble
    sh = 3.0 * math.exp(-max(0.0, t - 0.12) * 12) * (t > 0.12)
    return v, 1.6, sh


def take_55(t):
    v = 0.64 + (0.985 - 0.64) * ease(t / 0.06)                # snaps into the red
    if t > 0.06:
        u = t - 0.06
        v = 0.985 - 0.05 * abs(math.sin(u * 26)) * math.exp(-u * 7)     # bounces off the end stop
    v += 0.012 * math.sin(t * 2 * math.pi * 17)               # buzzing against it
    sh = 1.6 + 3.2 * math.exp(-max(0.0, t - 0.06) * 9)
    return min(v, 0.995), 3.0, sh


TAKES = {"3.1i": take_31i, "5.5": take_55}


def main():
    sys.path.insert(0, HERE); os.chdir(HERE)
    import bb_talkboard3 as T
    T.CLIPS.pop("3.1i", None); T.CLIPS.pop("5.5", None)       # this builder makes those clips: the still keys here
    T.setup()
    import rv_props2 as _p2
    _p2.NEEDLE_R[0] = 0.75 if V >= 2 else 0.80
    import bb_talkboard as B
    import rv_props2 as p2
    keep = p2.machine
    NOW = {"v": None, "t": 0.0}

    def machine(k, x, base, s=1.0, needle="green", t=0.0, steam_on=True):
        if NOW["v"] is not None:
            p2.NEEDLE["_dial"] = NOW["v"]; needle = "_dial"; t = NOW["t"]
        return keep(k, x, base, s, needle, t, steam_on)
    p2.machine = machine
    os.makedirs(OUT, exist_ok=True)
    outs = []
    for sid, fn in TAKES.items():
        L = T.LENS.get(sid, 0.8)
        n = int(round(L * FPS))
        fr = os.path.join(OUT, "_frames_%s" % sid.replace(".", "_")); os.makedirs(fr, exist_ok=True)
        for f in os.listdir(fr):
            os.remove(os.path.join(fr, f))
        st = 0.0
        for i in range(n):
            t = i / FPS
            speed = fn(t)[1]
            st += speed / FPS
            sub = [i - 0.5 + k / 4.0 for k in range(5)] if V >= 2 and BLUR.get(sid) == i else [i]
            acc = None
            for fr_ in sub:
                if V >= 2:
                    NOW["v"], NOW["t"] = to_v(deg_at(sid, fr_)), st
                else:
                    NOW["v"], NOW["t"] = fn(t)[0], st
                img, heads, cam = B.key_image(sid)
                w_, h_ = img.get_width(), img.get_height()
                a_ = np.ndarray((h_, img.get_stride() // 4, 4), np.uint8, img.get_data())[:, :w_].astype(np.float32)
                acc = a_ if acc is None else acc + a_
            acc = (acc / len(sub)).astype(np.uint8)
            img = cairo.ImageSurface.create_for_data(bytearray(acc.tobytes()), cairo.FORMAT_ARGB32, 540, 960, 540 * 4)
            sh = shake(sid, i) if V >= 2 else fn(t)[2]
            s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 540, 960)
            c = cairo.Context(s)
            ang = i * 2.39996                                       # a different direction every frame
            dx, dy = sh * math.cos(ang), sh * math.sin(ang) * 0.6
            c.translate(270 + dx, 480 + dy); c.scale(ZOOM, ZOOM); c.translate(-270, -480)
            c.set_source_surface(img, 0, 0); c.paint()
            s.write_to_png(os.path.join(fr, "f%03d.png" % i))
        NOW["v"] = None
        mp = os.path.join(OUT, "bb_%s_v%d.mp4" % (sid.replace(".", "_"), V))
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", os.path.join(fr, "f%03d.png"),
                        "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", mp], check=True)
        print("wrote", mp, n, "frames")
        outs.append(mp)
    p2.machine = keep
    return outs


if __name__ == "__main__":
    main()
