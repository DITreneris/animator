import sys, math
sys.path.insert(0, '/home/claude/animator/uptimez/src')
import os; os.chdir('/home/claude/animator/uptimez/src')
import cairo, numpy as np
from PIL import Image
from scipy import ndimage
from kit import Ctx
import canon_hands, hands_ps as hp, hands_v6 as h6
canon_hands.setup()
MAG = (1.0, 0.0, 1.0)
HANDMODE = ["skin"]
_d, _w = hp.draw, h6.wrap_palm
def draw(k, g, hx, hy, w, skin, d, arm):
    if HANDMODE[0] == "flag":
        keep = hp.GLOVE[0]; hp.GLOVE[0] = None
        try: return _d(k, g, hx, hy, w, MAG, d, arm)
        finally: hp.GLOVE[0] = keep
    return _d(k, g, hx, hy, w, skin, d, arm)
def wrap(c, x, y, w, ang, skin, arm=1, part="all", handle=None):
    return _w(c, x, y, w, ang, MAG if HANDMODE[0] == "flag" else skin, arm, part, handle)
hp.draw = draw; h6.wrap_palm = wrap
PROPMODE = ["normal"]
GREEN = (0.0, 1.0, 0.0)
def surf(fn, bg=GREEN, grade=False):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 540, 960); c = cairo.Context(s)
    c.set_source_rgb(*bg); c.paint(); k = Ctx(c, 0); fn(k); s.flush()
    if grade:                                                   # the dream's look: grey, the key red kept
        import on2_motion as m, noir2_cast as n
        m.eng.accent_pass(s, n.ACCENTS2); s.flush()
    return np.ndarray((960, s.get_stride() // 4, 4), np.uint8, s.get_data())[:, :540, :3][:, :, ::-1].astype(float) / 255
def colour(fn, path, grade=False, bg=(1, 1, 1)):
    HANDMODE[0] = "skin"; a = surf(fn, bg, grade); Image.fromarray((a * 255).astype('uint8')).save(path); return a
def silhouette(fn):
    """the figure mid-grey, the acting arm and hand (drawn in magenta in the flag pass) solid black, a white gap
    where they cross the figure: what the gesture's shape alone says"""
    HANDMODE[0] = "skin"; a = surf(fn)
    HANDMODE[0] = "flag"; b = surf(fn); HANDMODE[0] = "skin"
    fig = ~((a[:, :, 0] < 0.05) & (a[:, :, 1] > 0.95) & (a[:, :, 2] < 0.05))
    act = (b[:, :, 0] > 0.9) & (b[:, :, 1] < 0.15) & (b[:, :, 2] > 0.9)
    act = ndimage.binary_closing(act, iterations=2)
    out = np.ones((960, 540))
    out[fig] = 0.62
    out[fig & (a.max(2) < 0.2)] = 0.25                          # the ink lines: her face and outline, for where the hand is
    edge = ndimage.binary_dilation(act, iterations=3) & ~act & fig
    out[edge] = 1.0
    out[act] = 0.0
    return out
def sheet(tiles, path, labels):
    W = 270; H = 480
    im = Image.new('L', (W * len(tiles) + 10 * (len(tiles) - 1), H + 30), 255)
    from PIL import ImageDraw
    dr = ImageDraw.Draw(im)
    for i, t in enumerate(tiles):
        im.paste(Image.fromarray((t * 255).astype('uint8')).resize((W, H)), (i * (W + 10), 30))
        dr.text((i * (W + 10) + 8, 8), labels[i], fill=0)
    im.save(path)
