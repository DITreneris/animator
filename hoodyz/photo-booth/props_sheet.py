"""Photo Booth: the new props' sheet (series rule: a new prop gets its sheet before it goes into a shot): the thing, its
black silhouette, in the shot at full size, and in the shot at 270 px (x3 pixels).  python3 props_sheet.py"""
import os, sys, math, cairo, importlib.util, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('ex', os.path.join(HERE, 'exterior.py')); X = importlib.util.module_from_spec(spec); spec.loader.exec_module(X)
W, H = X.W, X.H
CW, CH = 300, 380
def panel(draw):
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, CW, CH); c = cairo.Context(s); c.set_source_rgb(1, 1, 1); c.paint(); draw(c); return s
def sil(s):
    s2 = cairo.ImageSurface(cairo.FORMAT_RGB24, CW, CH); c = cairo.Context(s2); c.set_source_surface(s); c.paint()
    a = np.frombuffer(s2.get_data(), np.uint8).reshape(CH, s2.get_stride() // 4, 4)
    ink = a[..., :3].min(2) < 245; a[..., :3] = np.where(ink[..., None], 0, 255); s2.mark_dirty(); return s2
def crop(full, box, feed=False):
    x0, y0, x1, y1 = box; s = cairo.ImageSurface(cairo.FORMAT_RGB24, CW, CH); c = cairo.Context(s); c.set_source_rgb(1, 1, 1); c.paint()
    if feed:                                                     # the whole frame at 270 px wide, the crop shown x3, pixels kept
        sm = cairo.ImageSurface(cairo.FORMAT_RGB24, 270, 480); k = cairo.Context(sm); k.scale(270 / W, 480 / H); k.set_source_surface(full); k.paint()
        f = 270 / W; z = min(3, CW / ((x1 - x0) * f), CH / ((y1 - y0) * f)); c.scale(z, z); p = cairo.SurfacePattern(sm); p.set_filter(cairo.FILTER_NEAREST)
        m = cairo.Matrix(); m.translate(x0 * f, y0 * f); p.set_matrix(m); c.set_source(p); c.rectangle(0, 0, (x1 - x0) * f, (y1 - y0) * f); c.fill()
    else:
        z = min(CW / (x1 - x0), CH / (y1 - y0)); c.scale(z, z); c.set_source_surface(full, -x0, -y0); c.paint()
    return s
def fit(draw, box):                                              # draw a world-space prop scaled into the panel
    x0, y0, x1, y1 = box
    def f(c):
        z = min((CW - 30) / (x1 - x0), (CH - 30) / (y1 - y0)); c.translate(CW / 2, CH / 2); c.scale(z, z); c.translate(-(x0 + x1) / 2, -(y0 + y1) / 2); draw(c)
    return f
s4, s9 = X.shot4(), X.shot9()
rows = [
    ('booth (outside)', fit(lambda c: X.booth(c), (20, 590, 620, 1610)), s4, (20, 590, 620, 1610)),
    ('hook + magnifier', fit(lambda c: X.hook_and_magnifier(c), (300, 1120, 450, 1420)), s4, (280, 1100, 470, 1420)),
    ('strip (photo 2 and 3: drafts)', fit(lambda c: X.strip(c, 0, 0, 200), (-10, -10, 210, 820)), s4, (400, 1070, 540, 1420)),
    ('coin (in his pinch)', fit(lambda c: X.coin(c, 0, 0, 17), (-30, -30, 30, 30)), s9, (780, 1000, 980, 1200)),
]
out = cairo.ImageSurface(cairo.FORMAT_RGB24, 4 * (CW + 10) + 10, len(rows) * (CH + 46) + 10); c = cairo.Context(out); c.set_source_rgb(.93, .94, .96); c.paint()
for r, (name, draw, shot, box) in enumerate(rows):
    thing = panel(draw); y = 10 + r * (CH + 46)
    for i, (p, t) in enumerate(((thing, name), (sil(thing), 'silhouette'), (crop(shot, box), 'in the shot'), (crop(shot, box, True), 'in the shot at 270 px'))):
        c.set_source_surface(p, 10 + i * (CW + 10), y); c.paint()
        c.select_font_face('DejaVu Sans'); c.set_font_size(17); c.set_source_rgb(0, 0, 0); c.move_to(14 + i * (CW + 10), y + CH + 28); c.show_text(t)
out.write_to_png(os.path.join(HERE, 'stills', 'props_sheet.png')); print('ok')
