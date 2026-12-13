"""The thumb, v2 vs v3: colour (no smiley), silhouette, frame 0 at 270 px and at 135 px (1:1), and frame 0 with the hand
alone in black (the silhouette test in the frame).  python3 thumb_sheet_v3.py -> stills/thumb_v3_sheet.png"""
import os, sys, cairo, importlib.util, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
spec = importlib.util.spec_from_file_location('f0', os.path.join(HERE, 'frame0.py')); F = importlib.util.module_from_spec(spec); spec.loader.exec_module(F)
PW, PH = 300, 400
def sil(s):
    a = np.frombuffer(s.get_data(), np.uint8).reshape(s.get_height(), s.get_stride() // 4, 4)
    ink = a[..., :3].min(2) < 245; a[..., :3] = np.where(ink[..., None], 0, 255); s.mark_dirty(); return s
def big(kind, silhouette):
    F.THUMB[0] = kind; F.SMILEY[0] = False
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, PW, PH); c = cairo.Context(s); c.set_source_rgb(1, 1, 1); c.paint()
    F.thumb_hand(c, PW / 2, PH / 2 + 70, (0, -1), w=165)
    return sil(s) if silhouette else s
def feed(kind, width):
    F.THUMB[0] = kind; F.SMILEY[0] = True
    full = F.booth(0); h = int(width * 16 / 9); small = cairo.ImageSurface(cairo.FORMAT_RGB24, width, h); c = cairo.Context(small)
    c.scale(width / F.W, h / F.H); c.set_source_surface(full); c.paint()
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, PW, PH); c = cairo.Context(s); c.set_source_rgb(1, 1, 1); c.paint()
    c.set_source_surface(small, (PW - width) / 2, (PH - h) / 2); c.paint(); return s
cols = [lambda k: (big(k, False), 'colour'), lambda k: (big(k, True), 'silhouette'), lambda k: (feed(k, 270), '270 px'), lambda k: (feed(k, 135), '135 px')]
out = cairo.ImageSurface(cairo.FORMAT_RGB24, 4 * PW + 50, 2 * (PH + 50) + 10); c = cairo.Context(out); c.set_source_rgb(.93, .94, .96); c.paint()
for r, k in enumerate(('v2', 'v3')):
    for i, fn in enumerate(cols):
        p, t = fn(k); y = 10 + r * (PH + 50); c.set_source_surface(p, 10 + i * (PW + 10), y); c.paint()
        c.select_font_face('DejaVu Sans'); c.set_font_size(19); c.set_source_rgb(0, 0, 0); c.move_to(14 + i * (PW + 10), y + PH + 32); c.show_text(k + ': ' + t)
out.write_to_png(os.path.join(HERE, 'stills', 'thumb_v3_sheet.png'))
F.THUMB[0] = 'v3'; F.SMILEY[0] = True; s = F.booth(0); s.write_to_png(os.path.join(HERE, 'stills', 'k0_thumb_v3.png'))
print('elbow inner %.0f' % F.ANGLES[0])
