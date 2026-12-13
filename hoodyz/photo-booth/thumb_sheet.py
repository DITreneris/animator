"""Photo Booth: the smiley thumb's prop sheet (series rule: a prop sheet before it goes into more shots).
Four panels: the thumb big (canon row `thumb` + smiley), its black silhouette, the same in frame 0 at full size (crop),
and frame 0's crop seen at feed size (270 px wide frame).  python3 thumb_sheet.py -> stills/thumb_sheet.png"""
import os, math, cairo, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('f0', os.path.join(HERE, 'frame0.py')); F = importlib.util.module_from_spec(spec); spec.loader.exec_module(F)

PW, PH = 420, 520
def panel_big(silhouette=False):
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, PW, PH); c = cairo.Context(s); c.set_source_rgb(1, 1, 1); c.paint()
    F.thumb_hand(c, PW / 2 + 20, PH / 2 + 110, (0, -1), w=230)        # the forearm coming up from below
    if silhouette:
        import numpy as np
        a = np.frombuffer(s.get_data(), np.uint8).reshape(PH, s.get_stride() // 4, 4)
        ink = a[..., :3].min(2) < 245; a[..., :3] = np.where(ink[..., None], 0, 255)
        s.mark_dirty()
    return s

def crop_from_frame0(scale):
    full = F.booth(0); x0, y0, w, h = 210, 1150, 260, 320                # the thumb's place in frame 0
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, PW, PH); c = cairo.Context(s); c.set_source_rgb(1, 1, 1); c.paint()
    if scale == 1:
        k = min(PW / w, PH / h); c.translate((PW - w * k) / 2, (PH - h * k) / 2); c.scale(k, k); c.set_source_surface(full, -x0, -y0); c.paint()
    else:                                                                # feed size: shrink the whole frame to 270 px, then show that crop 1:1 x4
        small = cairo.ImageSurface(cairo.FORMAT_RGB24, 270, 480); sc = cairo.Context(small); sc.scale(270 / F.W, 480 / F.H); sc.set_source_surface(full); sc.paint()
        k = 4; c.translate((PW - w * 270 / F.W * k) / 2, (PH - h * 480 / F.H * k) / 2); c.scale(k, k)
        p = cairo.SurfacePattern(small); p.set_filter(cairo.FILTER_NEAREST); m = cairo.Matrix(); m.translate(x0 * 270 / F.W, y0 * 480 / F.H); p.set_matrix(m)
        c.set_source(p); c.rectangle(0, 0, w * 270 / F.W, h * 480 / F.H); c.fill()
    return s

panels = [(panel_big(), 'the thumb (canon "thumb" + smiley)'), (panel_big(True), 'silhouette'),
          (crop_from_frame0(1), 'in frame 0, full size'), (crop_from_frame0(270), 'in frame 0 at 270 px (x4 pixels)')]
out = cairo.ImageSurface(cairo.FORMAT_RGB24, 4 * PW + 50, PH + 70); c = cairo.Context(out); c.set_source_rgb(.93, .94, .96); c.paint()
for i, (p, label) in enumerate(panels):
    c.set_source_surface(p, 10 + i * (PW + 10), 10); c.paint()
    c.select_font_face('DejaVu Sans'); c.set_font_size(20); c.set_source_rgb(0, 0, 0); c.move_to(14 + i * (PW + 10), PH + 45); c.show_text(label)
os.makedirs(os.path.join(HERE, 'stills'), exist_ok=True); out.write_to_png(os.path.join(HERE, 'stills', 'thumb_sheet.png')); print('ok')
