"""The approved money bag (props/bag_sheet_v3.py, with the lion), see-through: python3 bag_lion.py -> art/bag_closed.png, art/bag_jammed.png (1200x900, it stands on y 800)"""
import os, sys
H_ = os.path.dirname(os.path.abspath(__file__)); sys.argv = ["x", "/tmp/bag"]; sys.path.insert(0, os.path.join(H_, "..", "..", "..", "props"))
import bag_sheet_v3 as B, cairo, cv2, numpy as np
os.makedirs(os.path.join(H_, "art"), exist_ok=True)
for st in ("closed", "jammed"):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1200, 900); B.bag(B.Ctx(cairo.Context(s), 0), 600, 800, 4.6, st); s.flush()
    a = np.ndarray((900, 1200, 4), np.uint8, s.get_data()).copy(); q = a[..., 3:].astype(float) / 255; a[..., :3] = np.where(q > 0, a[..., :3] / np.maximum(q, .004), 0).clip(0, 255); cv2.imwrite(os.path.join(H_, "art", "bag_%s.png" % st), a)
