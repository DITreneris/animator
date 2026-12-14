"""Secret Santa v14 release mode (1080 x 1920): every 540 x 960 surface the drawing code asks for is made at
1080 x 1920 with a device scale of 2 (on_film_v1._HiSurfaces' route), so lines and type are drawn at 1080, not an
enlarged 540 picture. The code that reads pixels as a 540 grid (the hidden-hand count, the THUNK burst's extent) gets
the logical grid (every second pixel); the bubble gate already reads the device scale."""
import cairo
import numpy as np

ORIG = {}


class _Hi:
    def __init__(self, orig):
        self._orig = orig

    def __call__(self, fmt, w, h):
        if (w, h) == (540, 960):
            s = self._orig(fmt, 1080, 1920)
            s.set_device_scale(2, 2)
            return s
        return self._orig(fmt, w, h)

    def __getattr__(self, n):
        return getattr(self._orig, n)


def logical(surface):
    """the surface's pixels on its logical grid (h, w, 4), a copy"""
    surface.flush()
    w, h = surface.get_width(), surface.get_height()
    stride = surface.get_stride() // 4
    a = np.ndarray((h, stride, 4), np.uint8, surface.get_data())[:, :w]
    ds = int(round(surface.get_device_scale()[0]))
    return (a[::ds, ::ds] if ds > 1 else a).copy()


def on():
    import speech_gate as g
    import ss14_hands as SH
    ORIG["surface"] = cairo.ImageSurface
    cairo.ImageSurface = _Hi(ORIG["surface"])
    # speech_gate reads the full buffer and divides by the device scale itself (measured_tip): left as it is

    def count_visible(surface, W, H):
        a = logical(surface)
        res = {}
        for kk, col in SH.RECOLOR[0].items():
            b = int(round(col[2] * 255))
            m = (a[:, :, 2] == 255) & (a[:, :, 1] == 0) & (np.abs(a[:, :, 0].astype(int) - b) <= 1)
            res[kk] = int(m.sum())
        return res
    SH.count_visible = count_visible
