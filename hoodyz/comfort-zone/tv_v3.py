"""Comfort Zone - the TV room, stills v3 (30 Nov). Tomas (all a): ONE medal (gold "1"); the bar's label switch HIS MEDAL ->
ITS MEDAL; the rewind goes INTO the TV: frame 0 holds longer, he turns the (bigger) remote on the TV, the TV's picture rewinds
(◀◀, his video running backwards inside the screen) while the camera pushes into the screen, and lands on his pose at the line.
The end stays: out of the TV. Two stills for his OK (no animation):
  A frame 0 - the room after the shoot; the robot wears the gold medal it won (variant A2: without it, for comparison)
  B the rewind - the push-in half way, the TV's picture rewinding
  python3 tv_v3.py -> cz_tv_v3_stills.png"""
import os, sys, math, random, cairo
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import animatic_v7 as V7
V3, V5, TV = V7.V3, V7.V5, V7.TV
import world_v4 as W4, world_v6 as W6
from animatic_v3 import F, A, W, H, INK, hx, ell, fs, rr, txt, GL, HS, AS, SOFA, SEAT_Y, FEET, hoody_at, cat2, plaid, ss, seg, lerp
CV = V3.CV
W4.prize = W6.prize                                                     # the story's sign now holds the gold "1"
TVR = V7.TVR
GOLD, CHALK = (1, .85, .45), (1, .97, .88)

_P = {}
def poster():
    if 'p' not in _P: _P['p'] = V3.scene(0, False, bar=False, plain=True)
    return _P['p']

def screen(c, x0, y0, w, h, img, caption=True, rew=0.0, n=0, sy=390):
    """The TV: a turned screen on a floor stand. rew > 0: the picture rewinds (tracking lines, a big REW)."""
    k = .07
    def quad(dx):
        c.move_to(x0 - dx, y0 + h * k - dx); c.line_to(x0 + w + dx, y0 - dx); c.line_to(x0 + w + dx, y0 + h + dx); c.line_to(x0 - dx, y0 + h - h * k + dx); c.close_path()
    g = cairo.RadialGradient(x0 + w / 2, y0 + h / 2, 40, x0 + w / 2, y0 + h / 2, w * .9); g.add_color_stop_rgba(0, .55, .75, 1, .28); g.add_color_stop_rgba(1, .55, .75, 1, 0)
    c.rectangle(-W, -H, 3 * W, 3 * H); c.set_source(g); c.fill()
    quad(26); c.set_source_rgb(*hx('15171c')); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    c.save(); quad(0); c.clip()
    sx, sw = 0, 820; sh = sw * h / w
    r = random.Random(n * 5 + 1); yy = 0
    while yy < h:                                                       # the picture (in slices: sideways while it rewinds)
        bh = r.uniform(18, 70); dx = r.uniform(-24, 24) * rew
        c.save(); c.rectangle(x0, y0 + yy, w, bh); c.clip(); c.translate(x0 + dx, y0); c.scale(w / sw, h / sh); c.translate(-sx, -sy); c.set_source_surface(img, 0, 0); c.paint(); c.restore(); yy += bh
    if caption:
        g2 = cairo.LinearGradient(0, y0 + h * .45, 0, y0 + h); g2.add_color_stop_rgba(0, 0, 0, .05, 0); g2.add_color_stop_rgba(1, 0, 0, .05, .75)
        c.rectangle(x0, y0, w, h); c.set_source(g2); c.fill()
    if rew:
        c.rectangle(x0, y0, w, h); c.set_source_rgba(.2, .3, .6, .2 * rew); c.fill()
        for _ in range(7):
            ly = y0 + r.uniform(0, h); c.rectangle(x0, ly, w, r.uniform(3, 9)); c.set_source_rgba(1, 1, 1, .5 * rew); c.fill()
    c.restore()
    cx_ = x0 + w / 2
    if caption:
        txt(c, 'LEAVE YOUR', cx_, y0 + h - 104, 52, GOLD, lw=6); txt(c, 'COMFORT ZONE!', cx_, y0 + h - 44, 56, CHALK, lw=6)
    if rew: V7.V6.rew_mark(c, x0 + 40, y0 + 52, 34, label=True)
    px_ = x0 + w * .9
    c.rectangle(px_ - 14, y0 + h + 20, 28, 1540 - (y0 + h + 20)); c.set_source_rgb(*hx('15171c')); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    ell(c, px_, 1545, 90, 22); fs(c, hx('15171c'), 6)

def room(c, medal=True, aim=0.0, img=None, caption=True, rew=0.0, n=0, sy=390):
    """The room (TV camera). aim 0..1: he turns the remote at the TV (arm out, the remote big and seen)."""
    z, wx, wy = TV.CAM0; c.save(); c.scale(z, z); c.translate(-wx, -wy)
    W6.void(c); W6.island(c, 1.15, 0.0)
    c.push_group(); W6.lamp(c, 1.15); c.pop_group_to_source(); c.paint_with_alpha(.55)
    V3.sofa_back_only(c)
    x0, x1 = SOFA; rr(c, x0 + 18, GL - 130, x1 - x0 - 36, 92, 30); fs(c, hx('93b081'), 8)
    A.myai(c, TV.RXS, SEAT_Y + 40, AS, eye='happy', look=(18, -12))
    c.save(); c.rectangle(TV.RXS - 120, GL - 140, 240, 120); c.clip(); rr(c, x0 + 18, GL - 130, x1 - x0 - 36, 92, 30); c.set_source_rgb(*hx('93b081')); c.fill(); c.restore()
    for xx in (x0 - 16, x1 - 50): rr(c, xx, GL - 190, 66, 156, 30); fs(c, hx('6c8a5c'), 8)
    if medal: W6.medal_on(c, TV.RXS + 14, SEAT_Y + 40 - 16, AS)                  # its medal, in front of the sofa's arm
    x = TV.HXS; s = HS; seat = GL - 118
    c.save(); c.rectangle(-2000, -2000, 6000, seat + 2000 + 30); c.clip()
    rem = (lerp(x + 96 * s, x + 150 * s, aim), lerp(seat - 54, seat - 150, aim))     # the remote: from his lap, out at the TV
    CV.FREE[1] = (rem, 1, 'fist', -1)
    hoody_at(c, x, 'hero', ('pointup' if aim < .5 else 'rest', 'free'), feet='slippers', gaze=lerp(22, 34, aim))
    c.restore()
    plaid(c, x + 4, SEAT_Y + 40, 210, 150, .02)
    for q in (-1, 1): FEET['mode'] = 'slippers'; CV.shoe(c, x + q * 40, GL + 4, HS * 1.15, q, 1.1)
    cat2(c, x - 16, SEAT_Y + 4, -.62, 'snuggle', tilt=.1)
    c.save(); c.translate(rem[0] + 10, rem[1] - 36); c.rotate(lerp(-.5, -1.1, aim)); rr(c, -15, -48, 30, 86, 9); fs(c, hx('22252c'), 5)   # the remote, bigger
    for i in range(3): ell(c, 0, -30 + i * 18, 5, 5); c.set_source_rgb(*(hx('e53935') if i == 0 else (.7, .74, .8))); c.fill()
    c.restore()
    c.restore()
    screen(c, *TVR, img if img is not None else poster(), caption=caption, rew=rew, n=n, sy=sy)
    g = cairo.RadialGradient(540, 900, 520, 540, 900, 1250); g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, .05, .5)
    c.rectangle(-W, -H, 3 * W, 3 * H); c.set_source(g); c.fill()

def still_frame0(medal=True):
    S = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(S); room(c, medal); F.topbar(c, 'ITS MEDAL'); return S

def still_rewind():
    """Half way into the TV: the camera pushes toward the screen, the picture rewinds (him in the rain, running backwards)."""
    S = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(S)
    x0, y0, w, h = TVR; cx_, cy_ = x0 + w / 2, y0 + h / 2; z = 1.55
    c.save(); c.translate(W / 2 - cx_ * z + 60, H * .36 - cy_ * z); c.scale(z, z)
    room(c, True, aim=1.0, img=V5.draw(355, False), caption=False, rew=1.0, n=7, sy=700); c.restore()
    F.topbar(c, 'ITS MEDAL'); return S

if __name__ == '__main__':
    from PIL import Image
    ims = [still_frame0(True), still_frame0(False), still_rewind()]
    tiles = [Image.frombuffer('RGBA', (W, H), bytes(S.get_data()), 'raw', 'BGRA', 0, 1).convert('RGB').resize((432, 768)) for S in ims]
    small = tiles[0].resize((216, 384))
    out = Image.new('RGB', (432 * 3 + 20 * 3 + 216, 768), (25, 25, 25))
    for i, t in enumerate(tiles): out.paste(t, (i * 452, 0))
    out.paste(small, (3 * 452, 0)); out.save(os.path.join(HERE, 'cz_tv_v3_stills.png')); print('ok')
