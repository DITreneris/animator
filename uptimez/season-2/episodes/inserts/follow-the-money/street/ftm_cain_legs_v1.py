"""Cain's legs under the Vote for Cain poster, for Tomas's FTM_Bag take (1152x2048, locked camera).

The legs are one layer drawn once with cairo (navy trousers like his sleeve, dark-brown outline, black shoes),
laid under the poster's bottom edge and behind the poster's post: both are put back from the take's own frame.
Usage: python3 ftm_cain_legs_v1.py IN.mp4 OUT.mp4 [still.png]
"""
import sys, subprocess
import numpy as np, cv2, cairocffi as cairo

W, H = 1152, 2048
POSTER_Y = 1868                 # poster's bottom outline ends here; above it the take stays as it is
POST = (449, 497)               # the poster's post, x range, in front of the legs
SOLE_Y = 2014
LEGS = [190, 290]               # leg centres under his body: the hair over the poster is centred at x ~240
NAVY = (95, 60, 56)             # (old: his sleeve's navy, BGR)
# 27 Dec: his canon suit as in the walk-off (work/04_walk_picked.jpg): split, his left side red, his right side blue,
# brown shoes; he faces us behind the poster, so the blue leg is on our left, the red one on our right (RGB, x0.9 night)
BLUE, RED, BROWN = (19, 76, 158), (208, 50, 38), (86, 42, 28)
OUT = (0.17, 0.11, 0.09)


def ease(x):
    x = min(1.0, max(0.0, x)); return x * x * (3 - 2 * x)


def pose_at(n):
    """0 = standing, 1 = on tiptoe reaching for the bag (his hand grabs the handle on frame 64, pulls from 70)."""
    if n <= 57:
        return 0.0
    if n <= 64:
        return ease((n - 57) / 7)
    if n <= 70:
        return 1.0
    return 1.0 - ease((n - 70) / 10)


def shoe(c, hx, sole, d, lift=0.0, L=118):
    """Classic men's shoe seen from the front-side, heel at hx, toe pointing to d (-1 left, +1 right).
    lift: heel raised in px, the shoe turning about its toe."""
    c.save()
    tx = hx + d * L
    c.translate(tx, sole)
    c.rotate(d * lift / L)           # about the toe tip: the heel goes up
    c.translate(-tx, -sole)
    X = lambda u: hx + d * u
    c.move_to(X(0), sole)                                   # heel bottom
    c.line_to(X(0), sole - 30)                              # heel back
    c.curve_to(X(4), sole - 44, X(34), sole - 48, X(52), sole - 42)   # collar to instep
    c.curve_to(X(L * 0.68), sole - 34, X(L * 0.92), sole - 28, X(L), sole - 14)  # vamp to toe cap
    c.curve_to(X(L + 6), sole - 6, X(L), sole, X(L - 8), sole)
    c.close_path()
    c.set_source_rgb(BROWN[0] / 255, BROWN[1] / 255, BROWN[2] / 255); c.fill_preserve()
    c.set_source_rgb(*OUT); c.set_line_width(6); c.stroke()
    c.move_to(X(6), sole - 9); c.line_to(X(L - 6), sole - 9)            # welt / sole edge
    c.set_source_rgba(0.42, 0.36, 0.34, 1); c.set_line_width(3.5); c.stroke()
    c.move_to(X(4), sole - 2); c.line_to(X(26), sole - 2)               # heel block
    c.set_source_rgba(*OUT, 1); c.set_line_width(4); c.stroke()
    c.save(); c.translate(X(L * 0.78), sole - 27); c.rotate(d * 0.25); c.scale(1, 0.38)   # shine on the toe
    c.arc(0, 0, 13, 0, 6.2832); c.restore()
    c.set_source_rgba(1, 1, 1, 0.55); c.fill()
    c.restore()


def trouser(c, x_top, x_hem, top, hem, wt, wb, rgb=None):
    c.move_to(x_top - wt, top); c.line_to(x_top + wt, top)
    c.line_to(x_hem + wb, hem)
    c.curve_to(x_hem + wb - 8, hem + 12, x_hem - wb + 8, hem + 12, x_hem - wb, hem)
    c.close_path()
    col = rgb or (NAVY[2], NAVY[1], NAVY[0])
    c.set_source_rgb(col[0] / 255, col[1] / 255, col[2] / 255); c.fill_preserve()
    c.set_source_rgb(*OUT); c.set_line_width(6); c.stroke()
    # shade on the inner side and a crease
    c.move_to(x_top + wt - 9, top + 6); c.line_to(x_hem + wb - 9, hem - 4)
    c.set_source_rgba(0, 0, 0.05, 0.22); c.set_line_width(14); c.stroke()
    c.move_to(x_top - 4, top + 10); c.line_to(x_hem - 4, hem - 10)
    c.set_source_rgba(*OUT, 0.5); c.set_line_width(2.5); c.stroke()


def layer(p=0.0):
    """The legs at pose p (0 standing, 1 tiptoe reach to the right)."""
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(s)
    c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND)
    top = POSTER_Y - 24
    lift = 24 * p                               # left heel up
    rise = 7 * p                                # the whole body a little higher on the toes
    # shadow on the pavement (narrower while he is on his toes)
    c.save(); c.translate(250 + 12 * p, SOLE_Y + 4); c.scale(1.0 - 0.15 * p, 0.15)
    c.arc(0, 0, 175, 0, 6.2832); c.restore()
    c.set_source_rgba(0.06, 0.06, 0.12, 0.38); c.fill()
    # left leg: the standing one, straight; its shoe toes out to the left; heel lifts in the reach
    lh = 222                                    # left heel x
    shoe(c, lh, SOLE_Y, -1, lift, L=100)
    trouser(c, 186, 198 - 3 * p, top, SOLE_Y - 32 - lift * 0.83 - rise, 44, 40, BLUE)
    # right leg: slants out, the toe already turned toward the money; slides out 22 px in the reach
    rh = 266 + 30 * p
    shoe(c, rh, SOLE_Y, +1)
    trouser(c, 292 + 8 * p, 302 + 30 * p, top, SOLE_Y - 32 - rise, 44, 40, RED)
    s.flush()
    return np.ndarray((H, W, 4), np.uint8, s.get_data()).copy()   # BGRA premultiplied


def keep_mask():
    m = np.zeros((H, W), np.uint8)
    m[:POSTER_Y] = 255
    m[POSTER_Y:, POST[0]:POST[1]] = 255
    return m


KEEP = keep_mask()
_CACHE = {}


def apply(rgb, n=0):
    """rgb: HxWx3 uint8 frame n of the take; returns it with the legs."""
    p = round(pose_at(n), 3)
    if p not in _CACHE:
        _CACHE[p] = layer(p)
    L = _CACHE[p]
    bgr = L[..., 2::-1].astype(np.uint16)     # BGRA -> RGB order
    a = L[..., 3:4].astype(np.uint16)
    out = ((rgb.astype(np.uint16) * (255 - a)) // 255 + bgr).astype(np.uint8)
    out[KEEP > 0] = rgb[KEEP > 0]
    return out


if __name__ == "__main__":
    src, dst = sys.argv[1], sys.argv[2]
    rd = subprocess.Popen(["ffmpeg", "-v", "error", "-i", src, "-vf", f"scale={W}:{H}", "-f", "rawvideo",
                           "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    wr = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                           "-r", "24", "-i", "-", "-i", src, "-map", "0:v", "-map", "1:a?", "-c:v", "libx264",
                           "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", "-c:a", "copy", dst],
                          stdin=subprocess.PIPE)
    n = 0
    while True:
        buf = rd.stdout.read(W * H * 3)
        if len(buf) < W * H * 3:
            break
        f = apply(np.frombuffer(buf, np.uint8).reshape(H, W, 3), n)
        if n in (24, 66) and len(sys.argv) > 3:
            cv2.imwrite(sys.argv[3].replace(".png", f"_{n}.png"), cv2.cvtColor(f, cv2.COLOR_RGB2BGR))
        wr.stdin.write(f.tobytes()); n += 1
    wr.stdin.close(); wr.wait(); print(n, "frames")


# 27 Dec (Tomas: "0:20 kadre nera koju po plakatu"): the same standing legs, small, under the poster in the two wide
# street shots (work/06a_client_walk_picked.png, work/06b_client_at_poster_picked.png), 1080x1920 BGR frames.
# Measured on the render: the hair over the poster centred at x 241, the poster's bottom edge at y 1122, its post at
# x 108-122; scale from the hair's width (101 px here, 279 px in the close shot at 1080).
WIDE = dict(xc=241, y_top=1122, s=101 / 279 * 1080 / 1152, post=(106, 124))
_WIDE_CACHE = {}


def _wide_layer(shape):
    if shape in _WIDE_CACHE:
        return _WIDE_CACHE[shape]
    full = layer(0.0)                                   # 2048x1152 BGRA premultiplied
    x0, y0, x1, y1 = 40, POSTER_Y - 4, 460, H
    crop = full[y0:y1, x0:x1].astype(np.float32)
    s = WIDE["s"]
    sm = cv2.resize(crop, (int((x1 - x0) * s), int((y1 - y0) * s)), interpolation=cv2.INTER_AREA)
    ox = int(round(WIDE["xc"] - (240 - x0) * s)); oy = int(round(WIDE["y_top"] - (POSTER_Y - y0) * s))
    big = np.zeros(shape[:2] + (4,), np.float32)
    big[oy:oy + sm.shape[0], ox:ox + sm.shape[1]] = sm
    _WIDE_CACHE[shape] = big
    return big


def wide(bgr):
    """The small legs under the poster in a wide street frame; the poster, its post and the Client stay in front."""
    L = _wide_layer(bgr.shape)
    a = L[..., 3:4] / 255.0
    out = (bgr.astype(np.float32) * (1 - a) + L[..., :3]).astype(np.uint8)
    keep = np.zeros(bgr.shape[:2], bool)
    keep[:WIDE["y_top"] + 1] = True
    keep[:, WIDE["post"][0]:WIDE["post"][1]] = True
    b, g, r = [bgr[..., i].astype(int) for i in range(3)]
    keep |= (g > b + 4) | ((r + g + b) > 330)          # the Client (olive jacket, skin, light) is in front
    out[keep] = bgr[keep]
    return out
