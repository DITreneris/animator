"""Comfort Zone - the TV room, frame 0 still v4 (30 Nov). Tomas (all a) after the plot check: frame 0 is the evening AFTER the
shoot, so it shows what the story leaves behind - the robot in the middle of the sofa with the medal, the cat, the plaid, his
slippers and the cup; Hoody beside the sofa in socks, still proud (the finger up, the remote in his other hand), watching his
video. The TV's poster is the photo Eva takes at the END (the hook empty). tv_v3.py untouched.
  python3 tv_v4.py -> cz_tv_frame0_v4_sheet.png"""
import os, sys, cairo
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import tv_v3 as T3
V3, TV, W6 = T3.V3, T3.TV, T3.W6
from animatic_v3 import F, A, W, H, hx, ell, fs, rr, GL, HS, AS, SOFA, SEAT_Y, FEET, hoody_at, cat2, plaid, cup
CV = V3.CV
CAM0 = (1.6, -45, 360)
HXS, RXS = 118, 318

_P = {}
def poster():
    if 'p' not in _P: _P['p'] = V3.scene(310, False, bar=False, camo=V3.CAM0, plain=True)   # her photo: after the rain, the hook empty
    return _P['p']

def room(c, aim=0.0):
    z, wx, wy = CAM0; c.save(); c.scale(z, z); c.translate(-wx, -wy)
    W6.void(c); W6.island(c, 1.15, 0.0)
    c.push_group(); W6.lamp(c, 1.15); c.pop_group_to_source(); c.paint_with_alpha(.55)
    V3.sofa_back_only(c)
    x0, x1 = SOFA; rr(c, x0 + 18, GL - 130, x1 - x0 - 36, 92, 30); fs(c, hx('93b081'), 8)
    gy = SEAT_Y + 40
    A.myai(c, RXS, gy, AS, eye='happy', arms=('hold', 'hold'), look=(18, -12))
    c.save(); c.rectangle(RXS - 120, GL - 140, 240, 120); c.clip(); rr(c, x0 + 18, GL - 130, x1 - x0 - 36, 92, 30); c.set_source_rgb(*hx('93b081')); c.fill(); c.restore()
    for xx in (x0 - 16, x1 - 50): rr(c, xx, GL - 190, 66, 156, 30); fs(c, hx('6c8a5c'), 8)
    plaid(c, RXS, SEAT_Y + 12, 192, 92, 0.)
    for q in (-1, 1): FEET['mode'] = 'slippers'; CV.shoe(c, RXS + q * 34, SEAT_Y + 66, AS * 1.15, q, 1.1)
    cat2(c, RXS + 14, SEAT_Y - 2, .62, 'snuggle', tilt=.1)
    W6.medal_on(c, RXS - 6, gy - 66, AS * .9)                            # high on its chest, clear of the cat
    h = A.hand_at(RXS, gy, AS, 1, 'hold'); cup(c, h[0] + 6, h[1] - 6)
    rem = (HXS + 84 * HS + 30 * aim, GL - 205 - 100 * aim)              # Hoody: beside the sofa, in socks
    CV.FREE[1] = (rem, 1, 'fist', -1)
    F.shadow(c, HXS, 60, GL)
    hoody_at(c, HXS, 'hero', ('pointup', 'free'), feet='socks', gaze=22)
    c.save(); c.translate(rem[0] + 10, rem[1] - 36); c.rotate(-.5 - .6 * aim); rr(c, -15, -48, 30, 86, 9); fs(c, hx('22252c'), 5)
    for i in range(3): ell(c, 0, -30 + i * 18, 5, 5); c.set_source_rgb(*(hx('e53935') if i == 0 else (.7, .74, .8))); c.fill()
    c.restore(); c.restore()
    T3.screen(c, *T3.TVR, poster())
    g = cairo.RadialGradient(540, 900, 520, 540, 900, 1250); g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, .05, .5)
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()

def frame0():
    S = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(S); room(c); F.topbar(c, 'ITS MEDAL'); return S

if __name__ == '__main__':
    from PIL import Image
    S = frame0(); S.write_to_png(os.path.join(HERE, 'cz_tv_frame0_v4.png'))
    im = Image.open(os.path.join(HERE, 'cz_tv_frame0_v4.png'))
    out = Image.new('RGB', (540 + 20 + 270, 960), (25, 25, 25)); out.paste(im.resize((540, 960)), (0, 0)); out.paste(im.resize((270, 480)), (560, 0))
    out.save(os.path.join(HERE, 'cz_tv_frame0_v4_sheet.png')); print('ok')
