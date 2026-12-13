"""Comfort Zone - structure C stills (30 Nov). Tomas (all a): the opener is simple - his pose at the line with the slogan as the
video's title (LEAVE YOUR / COMFORT ZONE!, ~1 s, with his voice), no room, no rewind; the story runs in order; the ROOM is the end:
Eva's photo, the camera pulls back - it is on a (portrait) TV, the robot on the sofa has the medal, the cat, the plaid, his
slippers; Hoody stands beside it, proud, presses the remote: the video starts again, the camera pushes into the TV = frame 0.
Two stills for his OK (no animation). tv_v4.py untouched.
  python3 tv_v5.py -> cz_c_stills.png"""
import os, sys, cairo
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import tv_v4 as T4
T3, V3, W6 = T4.T3, T4.V3, T4.W6
from animatic_v3 import F, W, H, INK, hx, ell, fs, rr, txt
GOLD, CHALK = (1, .85, .45), (1, .97, .88)
import world_v4 as W4, world_v5 as W5
W4.label = W5.label                                                    # the label lives on the rug in every shot (not chalked at the line)
PTV = (676, 388, 282, 501)                                             # the portrait TV's screen in the room (9:16)

def title(c, a=1.0):
    """The slogan as the video's title, low in the frame, inside the safe zone (bottom of line 2 at y 1586)."""
    c.push_group()
    g = cairo.LinearGradient(0, 1300, 0, 1700); g.add_color_stop_rgba(0, 0, 0, .05, 0); g.add_color_stop_rgba(1, 0, 0, .05, .7)
    c.rectangle(0, 1300, W, 620); c.set_source(g); c.fill()
    txt(c, 'LEAVE YOUR', 510, 1432, 96, GOLD, lw=10); txt(c, 'COMFORT ZONE!', 510, 1540, 104, CHALK, lw=10)
    c.pop_group_to_source(); c.paint_with_alpha(a)

def frame0(bar=True):
    S = V3.scene(0, False, bar=False); c = cairo.Context(S); title(c)
    if bar: F.topbar(c, 'HIS MEDAL')
    return S

def photo():
    """Eva's photo at the end (after the rain, the hook empty), with the title: the video's end card."""
    S = V3.scene(310, False, bar=False, camo=V3.CAM0); c = cairo.Context(S); title(c); return S

def ptv(c, img):
    x0, y0, w, h = PTV
    g = cairo.RadialGradient(x0 + w / 2, y0 + h / 2, 40, x0 + w / 2, y0 + h / 2, h * .9); g.add_color_stop_rgba(0, .55, .75, 1, .26); g.add_color_stop_rgba(1, .55, .75, 1, 0)
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    px_ = x0 + w / 2
    c.rectangle(px_ - 14, y0 + h, 28, 1560 - (y0 + h)); c.set_source_rgb(*hx('15171c')); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    ell(c, px_, 1562, 96, 22); fs(c, hx('15171c'), 6)
    rr(c, x0 - 20, y0 - 20, w + 40, h + 40, 22); fs(c, hx('15171c'), 8)
    c.save(); c.rectangle(x0, y0, w, h); c.clip(); c.translate(x0, y0); c.scale(w / W, h / H); c.set_source_surface(img, 0, 0); c.paint(); c.restore()

def room_end():
    S = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(S)
    keep, cam = T3.screen, T4.CAM0
    T3.screen = lambda c_, *a, **k: ptv(c_, photo()); T4.CAM0 = (1.5, -40, 330)
    try: T4.room(c)
    finally: T3.screen, T4.CAM0 = keep, cam
    F.topbar(c, 'ITS MEDAL'); return S

if __name__ == '__main__':
    from PIL import Image
    def im(S): return Image.frombuffer('RGBA', (W, H), bytes(S.get_data()), 'raw', 'BGRA', 0, 1).convert('RGB')
    a, b = im(frame0()), im(room_end())
    out = Image.new('RGB', (540 * 2 + 20 * 3 + 270 * 2, 960), (25, 25, 25))
    out.paste(a.resize((540, 960)), (0, 0)); out.paste(b.resize((540, 960)), (560, 0)); out.paste(a.resize((270, 480)), (1120, 0)); out.paste(b.resize((270, 480)), (1410, 0))
    out.save(os.path.join(HERE, 'cz_c_stills.png')); print('ok')
