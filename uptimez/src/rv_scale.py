"""E16 master (21 Dec): one switch for the render's pixel density. S[0] = 1 draws every frame at 540 x 960 exactly as
before; S[0] = 2 draws the same frame natively at 1080 x 1920 (cairo device scale: the drawing code stays in 540 units;
only the pixel-space steps read the real size through these helpers)."""
import cairo

S = [1]
W, H = 540, 960


def surf(fmt=cairo.FORMAT_ARGB32):
    s = cairo.ImageSurface(fmt, W * S[0], H * S[0])
    if S[0] != 1:
        s.set_device_scale(S[0], S[0])
    return s


def px(v):
    """a length in 540-frame pixels -> real pixels"""
    return v * S[0]
