"""BAGELS as letters for the queue's word (E04 4.1): Inter Bold in the sign's red, the sign's own shapes were too small to
cut clean.   python3 bagels_v1.py   -> bagels/<letter>.png (RGBA, one height)"""
import os, cairo, cv2, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); os.makedirs(os.path.join(H, "bagels"), exist_ok=True)
S = 400
for ch in "BAGELS":
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 500, 400); c = cairo.Context(s); c.select_font_face("Inter", 0, 1); c.set_font_size(S)
    e = c.text_extents(ch); c.move_to(50 - e.x_bearing, 345); c.set_source_rgb(0.667, 0.180, 0.220); c.show_text(ch); s.flush()
    a = np.ndarray((400, 500, 4), np.uint8, s.get_data()).copy(); al = a[..., 3]; x = np.nonzero(al.max(0))[0]
    o = np.zeros((400, 500, 4), np.uint8); o[..., :3] = (56, 46, 170); o[..., 3] = al
    cv2.imwrite(os.path.join(H, "bagels", ch + ".png"), o[45:355, x[0]:x[-1] + 1])
