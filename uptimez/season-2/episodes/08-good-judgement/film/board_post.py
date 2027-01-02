"""E08: a cairo context on a picture, and the post's type."""
import stage as T, cv2, cairo, numpy as np, math
W, H = T.TW, T.TH
def ctx(p): b = np.dstack([p, np.full(p.shape[:2], 255, np.uint8)]).copy(); return b, cairo.Context(cairo.ImageSurface.create_for_data(b, cairo.FORMAT_RGB24, p.shape[1], p.shape[0]))
def text(c, t, x, y, s, col, font="Lilita One", mid=True):
    c.select_font_face(font); c.set_font_size(s); e = c.text_extents(t); c.move_to(x - (e.width / 2 + e.x_bearing if mid else 0), y); c.set_source_rgb(*col); c.show_text(t); c.new_path()
