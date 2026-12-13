"""The thumb, v2 vs v4: colour, silhouette, frame 0 at 270 and 135 px, and the acceptance test: the whole hand black in
frame 0 at 135 px. Prints the hand's size at 270 px (w x h, without the cuff).  python3 thumb_sheet_v4.py"""
import os, sys, cairo, importlib.util, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
spec = importlib.util.spec_from_file_location('f0', os.path.join(HERE, 'frame0.py')); F = importlib.util.module_from_spec(spec); spec.loader.exec_module(F)
PW, PH = 250, 400
def sil(s):
    a = np.frombuffer(s.get_data(), np.uint8).reshape(s.get_height(), s.get_stride() // 4, 4)
    ink = a[..., :3].min(2) < 245; a[..., :3] = np.where(ink[..., None], 0, 255); s.mark_dirty(); return s
def big(kind, silhouette):
    F.THUMB[0] = kind; F.SMILEY[0] = False; F.HANDFILL[0] = None
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, PW, PH); c = cairo.Context(s); c.set_source_rgb(1, 1, 1); c.paint()
    F.thumb_hand(c, PW / 2, PH / 2 + 60, (0, -1), w=125)
    return sil(s) if silhouette else s
def frame(kind, black=False):
    F.THUMB[0] = kind; F.SMILEY[0] = True; F.HANDFILL[0] = F.INK if black else None
    return F.booth(0)
def feed(full, width):
    h = int(width * 16 / 9); small = cairo.ImageSurface(cairo.FORMAT_RGB24, width, h); c = cairo.Context(small)
    c.scale(width / F.W, h / F.H); c.set_source_surface(full); c.paint()
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, PW, PH); c = cairo.Context(s); c.set_source_rgb(1, 1, 1); c.paint()
    c.set_source_surface(small, (PW - width) / 2, (PH - h) / 2); c.paint(); return s
def hand_size(kind):
    full = frame(kind); a = np.frombuffer(full.get_data(), np.uint8).reshape(F.H, full.get_stride() // 4, 4)[:, :F.W, :3].astype(int)
    skin = (abs(a[..., 2] - 255) < 8) & (abs(a[..., 1] - 222) < 10) & (abs(a[..., 0] - 194) < 12)
    skin[:1200] = False                                                  # below the face
    ys, xs = np.nonzero(skin); k = 270 / F.W
    return round((xs.max() - xs.min()) * k), round((ys.max() - ys.min()) * k)
cols = [lambda k: (big(k, False), 'colour'), lambda k: (big(k, True), 'silhouette'), lambda k: (feed(frame(k), 270), '270 px'),
        lambda k: (feed(frame(k), 135), '135 px'), lambda k: (feed(frame(k, True), 135), '135 px, hand black')]
out = cairo.ImageSurface(cairo.FORMAT_RGB24, 5 * PW + 60, 2 * (PH + 50) + 10); c = cairo.Context(out); c.set_source_rgb(.93, .94, .96); c.paint()
for r, k in enumerate(('v2', 'v4')):
    for i, fn in enumerate(cols):
        p, t = fn(k); y = 10 + r * (PH + 50); c.set_source_surface(p, 10 + i * (PW + 10), y); c.paint()
        c.select_font_face('DejaVu Sans'); c.set_font_size(18); c.set_source_rgb(0, 0, 0); c.move_to(14 + i * (PW + 10), y + PH + 32); c.show_text(k + ': ' + t)
out.write_to_png(os.path.join(HERE, 'stills', 'thumb_v4_sheet.png'))
for k in ('v2', 'v4'): print(k, 'hand at 270 px (w x h, skin only):', hand_size(k))
F.THUMB[0] = 'v4'; F.SMILEY[0] = True; F.HANDFILL[0] = None; F.booth(0).write_to_png(os.path.join(HERE, 'stills', 'k0_thumb_v4.png'))
print('elbow inner %.0f' % F.ANGLES[0])
