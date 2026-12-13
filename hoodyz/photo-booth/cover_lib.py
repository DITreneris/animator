"""Cover helpers (13 Dec): the film's own shot renderers drawn as VECTORS through a cover camera (not a cropped frame).
rec(fn): runs a shot function with its 1080x1920 surfaces made cairo RecordingSurfaces and the series bar and the
caption off, returns the recording. shoot(c, rec, cx, cy, z): paints it with the camera centred on (cx, cy), zoom z."""
import os, sys, importlib.util, cairo as _cairo
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
spec = importlib.util.spec_from_file_location('ext_cov', os.path.join(HERE, 'exterior.py')); X = importlib.util.module_from_spec(spec); spec.loader.exec_module(X)
F = X.F
W, H = 1080, 1920

class _Proxy:
    rec = False
    def __getattr__(self, n): return getattr(_cairo, n)
    def ImageSurface(self, fmt, w, h):
        if self.rec and (w, h) == (W, H): return _cairo.RecordingSurface(_cairo.CONTENT_COLOR_ALPHA, _cairo.Rectangle(0, 0, W, H))
        return _cairo.ImageSurface(fmt, w, h)
P = _Proxy()
for m in (X, F): m.cairo = P

def rec(fn, *a, **k):
    bars = [(m, m.topbar) for m in list(sys.modules.values()) + [F] if m is not None and callable(getattr(m, 'topbar', None))]
    cap = F.CAPTION_ON[0]
    for m, _ in bars: m.topbar = lambda *a_, **k_: None
    F.CAPTION_ON[0] = False; P.rec = True
    try: return fn(*a, **k)
    finally:
        P.rec = False; F.CAPTION_ON[0] = cap
        for m, o in bars: m.topbar = o

def shoot(c, r, cx, cy, z):
    c.save(); c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-cx, -cy); c.set_source_surface(r, 0, 0); c.paint(); c.restore()
