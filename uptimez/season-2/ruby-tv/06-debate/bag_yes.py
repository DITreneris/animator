"""Cain's bag on air: the club's bag (props/bag_sheet_v3.py), his campaign sticker YES. over the lion, so nobody can tell whose money it is.
python3 bag_yes.py -> art/bag_closed.png, art/bag_jammed.png (clear ground, 1200x900, the floor at y 800)"""
import os, sys
H_ = os.path.dirname(os.path.abspath(__file__)); sys.argv = ['x', '/tmp/bag']; sys.path.insert(0, H_ + '/../../props')
import bag_sheet_v3 as B, cairo, cv2, numpy as np
def sticker(c):
    """round the lion and a little more: white, a blue and a red half ring, one word."""
    c.save(); c.rotate(-.10)
    for r, col in ((27, B.INK), (25, (.97, .96, .93))): c.arc(0, 0, r, 0, 6.3); c.set_source_rgb(*col); c.fill()
    for a, col in ((1.571, (.14, .32, .68)), (-1.571, (.86, .15, .17))): c.new_path(); c.arc(0, 0, 21.5, a, a + 3.1416); c.set_source_rgb(*col); c.set_line_width(4); c.stroke()
    c.select_font_face('Lilita One'); c.set_font_size(17); e = c.text_extents('YES.'); c.move_to(-e.x_advance / 2, 6); c.set_source_rgb(*B.INK); c.show_text('YES.'); c.restore()
def draw(state):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1200, 900); c = cairo.Context(s); B.club_mark = lambda k, x, y, sc=1., micro=False: (k.c.save(), k.c.translate(x, y), sticker(k.c), k.c.restore()); B.bag(B.Ctx(c, 0), 600, 800, 4.6, state); s.flush()
    a = np.ndarray((900, 1200, 4), np.uint8, s.get_data()).copy(); q = a[..., 3:].astype(float) / 255; a[..., :3] = np.where(q > 0, a[..., :3] / np.maximum(q, .004), 0).clip(0, 255); return a
if __name__ == '__main__':
    os.makedirs(H_ + '/art', exist_ok=True)
    for st in ('closed', 'jammed'): cv2.imwrite(H_ + '/art/bag_%s.png' % st, draw(st))
