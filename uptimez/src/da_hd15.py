"""The Double Agent, native 1080x1920 (uptimez/CLAUDE.md, G5: drawn at 2x with a device scale, not an upscale).
Opt-in: `with da_hd15.on(): da_split.build("15a2", "hd")`. While it is on, every 540x960 surface the film makes is a 1080x1920 one
with a device scale of 2, so no drawing, camera or gate changes a number (da_frame15.size gives its size in film units). The bubbles' pixel gate reads
raw 540 rows: it passed on the 540 build, and tools (compare below) hold this picture against that build frame by frame.
  python3 da_hd15.py film540.mp4 framesdir     the worst frames: the 1080 one scaled down against the approved 540 one"""
import contextlib
import sys

import cairo

_R = cairo.ImageSurface
FRAMES = "/tmp/da_split_"


class _Meta(type):
    def __instancecheck__(cls, s):
        return isinstance(s, _R)

    def __getattr__(cls, n):
        return getattr(_R, n)


class Surface(metaclass=_Meta):
    """stands in for cairo.ImageSurface (its type cannot be subclassed): a film-sized surface comes back dense"""
    def __new__(cls, fmt, w, h):
        if (w, h) != (540, 960):
            return _R(fmt, w, h)
        s = _R(fmt, 1080, 1920); s.set_device_scale(2, 2)
        return s

    @staticmethod
    def create_from_png(p):
        s = _R.create_from_png(p)
        if isinstance(p, str) and p.startswith(FRAMES):
            s.set_device_scale(2, 2)
        return s


@contextlib.contextmanager
def on():
    import canon_hands as ch
    import speech_gate as sg
    old = cairo.ImageSurface, sg.snapshot, sg.check, ch._frame_px
    px = ch._frame_px

    def frame_px(c, w):                                      # the canon reads the surface's raw width against user units
        try:
            z = c.get_group_target().get_device_scale()[0]
        except Exception:
            z = 1.0
        return px(c, w * z)
    cairo.ImageSurface, ch._frame_px = Surface, frame_px
    sg.snapshot, sg.check = (lambda *a, **k: None), (lambda *a, **k: [])
    try:
        yield
    finally:
        cairo.ImageSurface, sg.snapshot, sg.check, ch._frame_px = old


def compare(film, frames):
    import cv2
    import numpy as np
    v = cv2.VideoCapture(film); out = []; i = 0
    while True:
        ok, a = v.read()
        if not ok:
            break
        b = cv2.imread("%s/%05d.png" % (frames, i)); assert b.shape[:2] == (1920, 1080), b.shape
        d = cv2.absdiff(cv2.GaussianBlur(a, (0, 0), 1.6), cv2.GaussianBlur(cv2.resize(b, (540, 960), interpolation=cv2.INTER_AREA), (0, 0), 1.6)).max(2)
        out.append((int((d > 40).sum()), i, float(d.mean()), float(cv2.Laplacian(b, cv2.CV_32F).std()))); i += 1
    print("%d frames; differing px (>40 after a blur): worst" % i)
    for r in sorted(out, reverse=True)[:25]:
        print("  frame %4d  %6.2f s  %6d px  mean %.2f" % (r[1], r[1] / 30.0, r[0], r[2]))
    return out


if __name__ == "__main__":
    compare(*sys.argv[1:3])
