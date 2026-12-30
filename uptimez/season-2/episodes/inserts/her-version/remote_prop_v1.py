"""Season 2's approved remote (E01, Runway P4: a black stick with one green button; the drawing is blp_3r.remote on main), lying on Vale's table. Never another remote."""
import cv2, numpy as np, math
try: import cairo
except ImportError: import cairocffi as cairo
def stick(c, press=False, w=16, y0=-74, y1=30, r=5):
    """the shape and colours of blp_3r.remote, unchanged"""
    c.new_sub_path(); c.arc(-w + r, y0 + r, r, 3.14, 4.71); c.arc(w - r, y0 + r, r, 4.71, 0); c.arc(w - r, y1 - r, r, 0, 1.57); c.arc(-w + r, y1 - r, r, 1.57, 3.14); c.close_path()
    c.set_source_rgb(.10, .11, .13); c.fill_preserve(); c.set_source_rgb(.05, .04, .04); c.set_line_width(2.4); c.stroke(); c.rectangle(-w + 4.5, y0 + 8, 2.4, 70); c.set_source_rgb(.30, .31, .35); c.fill()
    c.arc(0, -27, 8.6, 0, 7); c.set_source_rgb(*((.45, 1, .55) if press else (.20, .72, .33))); c.fill_preserve(); c.set_source_rgb(.05, .04, .04); c.set_line_width(1.8); c.stroke()
    for yy in (-62, -49): [(c.arc(xx, yy, 2.6, 0, 7), c.set_source_rgb(.55, .56, .60), c.fill()) for xx in (-6, 6)]
def lay(im, x=590, y=1556, k=1.6, deg=-84):
    """flat on the table, seen a little from above: x, y its middle"""
    H, W = im.shape[:2]; s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s); M = lambda dy: (c.save(), c.translate(x, y + dy), c.scale(k, k * .72), c.rotate(math.radians(deg)), c.translate(0, 22)); M(9); c.set_line_width(2.4); c.rectangle(-16, -74, 32, 104); c.set_source_rgb(.05, .04, .04); c.fill_preserve(); c.stroke(); c.restore(); M(0); stick(c); c.restore(); s.flush()
    a = np.ndarray((H, W, 4), np.uint8, s.get_data()).astype(np.float32); sh = cv2.GaussianBlur(np.roll(a[..., 3], 8, 0), (0, 0), 6)[..., None] / 255 * .35; o = im * (1 - sh); return (o * (1 - a[..., 3:] / 255) + a[..., :3]).clip(0, 255).astype(np.uint8)
