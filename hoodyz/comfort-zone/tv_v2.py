"""Comfort Zone - the TV prologue, frame 0 still v2 (29 Nov; v1 in tv_v1.py). v2 after the audit, Tomas ok (all a): REWIND reveals the
truth - he watches himself on TV, proud (the guru finger, the hero face), presses the remote and the film rewinds to the shoot;
the whole COMFORT ZONE label and the line in frame (world_v5), the robot further left, only him on the TV. v1 notes: Tomas (all a): the decision is shown - he sits on the sofa
(slippers, plaid, the cat on his lap, the cup), the robot beside him; the TV shows his OWN poster (the hero pose at the sign)
with the motto LEAVE YOUR / COMFORT ZONE!; his eyes light up. At the film's end Eva's photo flies into this TV and the camera
pulls back to this frame: he is motivated by his own staged pose, every loop. No animation yet: the still for his OK.
The TV is a foreground prop at the island's front right, its screen turned three-quarters to the sofa (and to us).
  python3 tv_v1.py -> cz_tv_frame0_v2.png (+ a 270 px feed-size copy beside it)"""
import os, sys, math, cairo
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import animatic_v3 as V3
from animatic_v3 import F, A, W, H, INK, hx, ell, fs, rr, txt, GL, HS, AS, SOFA, SEAT_Y, cup, slipper, FEET, hoody_at, arms, cat2, plaid
import world_v5 as Wd
CV = V3.CV

CAM0 = (1.6, 40, 360)                                                   # frame 0: the sofa, both whole, the line and its label whole; the TV over them at the right
HXS, RXS = 330, 160                                                     # him and the robot (moved left: its own silhouette)
GOLD, CHALK = (1, .85, .45), (1, .97, .88)

def poster_img():
    """His poster: v3's old frame 0 (the hero pose at the sign), no words - the TV adds its own caption."""
    return V3.scene(0, False, bar=False, plain=True)

def tv(c, x0, y0, w, h, img, glow=1.0):
    """The TV, a foreground prop: the screen a little turned (its near, right edge taller), on a low stand off the frame's bottom."""
    k = .07                                                             # the turn: the left edge 7 % shorter
    def quad(dx):
        c.move_to(x0 - dx, y0 + h * k - dx); c.line_to(x0 + w + dx, y0 - dx); c.line_to(x0 + w + dx, y0 + h + dx); c.line_to(x0 - dx, y0 + h - h * k + dx); c.close_path()
    g = cairo.RadialGradient(x0 + w / 2, y0 + h / 2, 40, x0 + w / 2, y0 + h / 2, w * .9)                 # its cold light on the room
    g.add_color_stop_rgba(0, .55, .75, 1, .28 * glow); g.add_color_stop_rgba(1, .55, .75, 1, 0)
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    quad(26); c.set_source_rgb(*hx('15171c')); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    c.save(); quad(0); c.clip()
    # the picture: a landscape crop of the poster around him and the sign, shaped to the turned screen
    sx, sy, sw = 0, 390, 820; sh = sw * h / w                      # only him, his face in the upper third (the caption under it; the sign cut off)
    c.save(); c.translate(x0, y0); c.transform(cairo.Matrix(1, -k * h / w, 0, 1 - k * .0, 0, h * k * 0))
    c.scale(w / sw, h / sh); c.translate(-sx, -sy); c.set_source_surface(img, 0, 0); c.paint(); c.restore()
    gs = cairo.LinearGradient(x0 + w * .55, 0, x0 + w, 0); gs.add_color_stop_rgba(0, 0, 0, .05, 0); gs.add_color_stop_rgba(1, 0, 0, .05, .6)   # the sign's corner dimmed
    c.rectangle(x0, y0, w, h); c.set_source(gs); c.fill()
    g2 = cairo.LinearGradient(0, y0 + h * .45, 0, y0 + h); g2.add_color_stop_rgba(0, 0, 0, .05, 0); g2.add_color_stop_rgba(1, 0, 0, .05, .75)
    c.rectangle(x0, y0, w, h); c.set_source(g2); c.fill()
    c.restore()
    cx_ = x0 + w / 2
    txt(c, "LEAVE YOUR", cx_, y0 + h - 94, 46, GOLD, lw=6)                 # the TV's caption: his motto, the biggest thing on it
    txt(c, "COMFORT ZONE!", cx_, y0 + h - 42, 48, CHALK, lw=6)
    px_ = x0 + w * .9                                                  # the floor stand: a pole to a base on the rug, in front of everything
    c.rectangle(px_ - 14, y0 + h + 20, 28, 1540 - (y0 + h + 20)); c.set_source_rgb(*hx('15171c')); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    ell(c, px_, 1545, 90, 22); fs(c, hx('15171c'), 6)

def seated_hoody(c, x, expr='hero', gaze=22):
    """Hoody on the sofa: the rig standing with its hips at the seat, the legs under the plaid drape, slippers on the rug."""
    s = HS; seat = GL - 118; gy = seat + 300 * s - 6
    c.save(); c.rectangle(-2000, -2000, 6000, seat + 2000 + 30); c.clip()            # only the body above the seat; the plaid covers the rest
    hoody_at(c, x, expr, arms(x, 'pointup', 'rest'), feet='slippers', gaze=gaze)        # the guru's finger (his far-from-TV hand, clear of the set): proud of himself on TV
    c.restore()
    return gy

def frame0(path=None):
    S = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(S)
    z, wx, wy = CAM0; c.save(); c.scale(z, z); c.translate(-wx, -wy)
    Wd.void(c); Wd.island(c, 1.15, 0.0); Wd.lamp(c, 1.15)
    V3.sofa_back_only(c)
    x0, x1 = SOFA; rr(c, x0 + 18, GL - 130, x1 - x0 - 36, 92, 30); fs(c, hx('93b081'), 8)       # the seat
    # the robot, seated at the left end, looking at the TV; its medal no. 1
    A.myai(c, RXS, SEAT_Y + 40, AS, eye='happy', look=(18, -12)); Wd.medals(c, RXS, SEAT_Y + 40 - 16, AS, 1)
    c.save(); c.rectangle(RXS - 120, GL - 140, 240, 120); c.clip(); rr(c, x0 + 18, GL - 130, x1 - x0 - 36, 92, 30); c.set_source_rgb(*hx('93b081')); c.fill(); c.restore()
    for xx in (x0 - 16, x1 - 50): rr(c, xx, GL - 190, 66, 156, 30); fs(c, hx('6c8a5c'), 8)          # the sofa's arms
    seated_hoody(c, HXS)
    plaid(c, HXS + 4, SEAT_Y + 40, 210, 150, .02)                                              # the plaid over his lap and knees
    for q in (-1, 1): FEET['mode'] = 'slippers'; CV.shoe(c, HXS + q * 40, GL + 4, HS * 1.15, q, 1.1)   # his slippers on the rug
    cat2(c, HXS - 16, SEAT_Y + 4, -.62, 'snuggle', tilt=.1)                                    # the cat on his lap
    c.restore()
    tv(c, 570, 400, 420, 280, poster_img())                           # clear of his raised hand and his hair
    g = cairo.RadialGradient(540, 900, 520, 540, 900, 1250); g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, .05, .5)
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    V3.topbar(c, 0)
    if path: S.write_to_png(path)
    return S

if __name__ == '__main__':
    from PIL import Image
    p = os.path.join(HERE, 'cz_tv_frame0_v2.png'); frame0(p)
    im = Image.open(p); small = im.resize((270, 480)); big = im.resize((540, 960))
    out = Image.new('RGB', (540 + 20 + 270, 960), (25, 25, 25)); out.paste(big, (0, 0)); out.paste(small, (560, 0)); out.save(os.path.join(HERE, 'cz_tv_frame0_v2_sheet.png'))
    print('ok')
