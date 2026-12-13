"""The thumb, canon row vs attempt v2, the audit's way: colour (no smiley), black silhouette, and frame 0 at 270 px with the
silhouette test (the hand alone, black, in the frame).  python3 thumb_sheet_v2.py -> stills/thumb_v2_sheet.png"""
import os, sys, cairo, importlib.util, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
spec = importlib.util.spec_from_file_location('f0', os.path.join(HERE, 'frame0.py')); F = importlib.util.module_from_spec(spec); spec.loader.exec_module(F)
PW, PH = 330, 420
def big(kind, sil):
    F.THUMB[0] = kind; F.SMILEY[0] = False
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, PW, PH); c = cairo.Context(s); c.set_source_rgb(1, 1, 1); c.paint()
    F.thumb_hand(c, PW / 2, PH / 2 + 80, (0, -1), w=190)
    if sil:
        a = np.frombuffer(s.get_data(), np.uint8).reshape(PH, s.get_stride() // 4, 4)
        ink = a[..., :3].min(2) < 245; a[..., :3] = np.where(ink[..., None], 0, 255); s.mark_dirty()
    return s
def feed(kind):
    F.THUMB[0] = kind; F.SMILEY[0] = True
    full = F.booth(0); small = cairo.ImageSurface(cairo.FORMAT_RGB24, 270, 480); c = cairo.Context(small)
    c.scale(270 / F.W, 480 / F.H); c.set_source_surface(full); c.paint()
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, PW, PH); c = cairo.Context(s); c.set_source_rgb(1, 1, 1); c.paint()
    c.translate((PW - 270) / 2, (PH - 480) / 2 + 30); c.set_source_surface(small); c.paint()   # the frame at feed size, 1:1
    return s
rows = [('canon thumb', 'canon'), ('v2', 'v2')]
out = cairo.ImageSurface(cairo.FORMAT_RGB24, 3 * PW + 40, 2 * (PH + 50) + 10); c = cairo.Context(out); c.set_source_rgb(.93, .94, .96); c.paint()
for r, (lab, k) in enumerate(rows):
    for i, (p, t) in enumerate(((big(k, False), 'colour, no smiley'), (big(k, True), 'silhouette'), (feed(k), 'frame 0 at 270 px'))):
        y = 10 + r * (PH + 50); c.set_source_surface(p, 10 + i * (PW + 10), y); c.paint()
        c.select_font_face('DejaVu Sans'); c.set_font_size(19); c.set_source_rgb(0, 0, 0); c.move_to(14 + i * (PW + 10), y + PH + 32); c.show_text(lab + ': ' + t)
out.write_to_png(os.path.join(HERE, 'stills', 'thumb_v2_sheet.png')); print('ok')
