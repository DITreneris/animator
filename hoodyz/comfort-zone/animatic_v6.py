"""Comfort Zone - animatic v6 (29 Nov), 505 frames (16.8 s). v5 / tv_v2 untouched (imported). Tomas's picks (all a):
the decision is the TV: frame 0 is him on the sofa (slippers, plaid, the cat on his lap, the robot beside him with medal no. 1)
proudly watching HIMSELF on TV - the guru finger, the hero face, LEAVE YOUR / COMFORT ZONE! - the same young Hoody as in the
story; he clicks the remote and the picture REWINDS (VHS lines, the story flashing past backwards) to the day of the shoot: v5's
story as it is (the line, Eva's phone, the robot, the rain, the medal, "...magic."), until her photo. Her shutter's flash, and the
photo is the TV picture: the camera pulls back out of the TV to frame 0 - he is motivated by his own staged pose, every loop.
  python3 animatic_v6.py strips | mute DIR"""
import os, sys, math, random, cairo
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import animatic_v5 as V5
import tv_v2 as TV
V3 = V5.V3
from animatic_v3 import F, A, W, H, INK, hx, ell, fs, rr, txt, GL, HS, AS, SOFA, SEAT_Y, FEET, hoody_at, arms, cat2, plaid, ss, seg, lerp
TL, KP = V3.TL, V3.KP
CV = V3.CV; Wd = TV.Wd

NA, NB = 24, 15                       # the TV shot (0.8 s), the rewind (0.5 s)
STORY0 = NA + NB                      # v5's frames 0..434 (to her shutter) follow
NC = 435
FL0 = STORY0 + NC                     # the flash: v5's 435..438
ZM0 = FL0 + 4                         # the pull-back out of the TV: 27 frames (0.9 s)
NF = ZM0 + 27                         # 505
TVR = (570, 400, 420, 280)            # the TV's screen on frame 0

_POSTER = {}
def poster():
    if 'p' not in _POSTER: _POSTER['p'] = TV.poster_img()
    return _POSTER['p']

def tvscene(c, k=0):
    """Frame 0's room, drawn into c (any transform). k: the TV shot's frame - 0..9 the hold, 10-13 the click, from 13 the TV rewinds."""
    z, wx, wy = TV.CAM0; c.save(); c.scale(z, z); c.translate(-wx, -wy)
    Wd.void(c); Wd.island(c, 1.15, 0.0)
    c.push_group(); Wd.lamp(c, 1.15); c.pop_group_to_source(); c.paint_with_alpha(.55)      # the lamp dimmed: one pole (the TV's) reads
    V3.sofa_back_only(c)
    x0, x1 = SOFA; rr(c, x0 + 18, GL - 130, x1 - x0 - 36, 92, 30); fs(c, hx('93b081'), 8)
    A.myai(c, TV.RXS, SEAT_Y + 40, AS, eye='happy', look=(18, -12)); Wd.medals(c, TV.RXS, SEAT_Y + 40 - 16, AS, 1)
    c.save(); c.rectangle(TV.RXS - 120, GL - 140, 240, 120); c.clip(); rr(c, x0 + 18, GL - 130, x1 - x0 - 36, 92, 30); c.set_source_rgb(*hx('93b081')); c.fill(); c.restore()
    for xx in (x0 - 16, x1 - 50): rr(c, xx, GL - 190, 66, 156, 30); fs(c, hx('6c8a5c'), 8)
    x = TV.HXS; s = HS; seat = GL - 118
    click = math.sin(math.pi * seg(k, 10, 14))                                       # the thumb's press: the remote dips
    c.save(); c.rectangle(-2000, -2000, 6000, seat + 2000 + 30); c.clip()
    rem = (x + 96 * s, seat - 54 + 8 * click)
    CV.FREE[1] = (rem, 1, 'fist', -1)
    hoody_at(c, x, 'hero', ('pointup', 'free'), feet='slippers', gaze=22)
    c.restore()
    plaid(c, x + 4, SEAT_Y + 40, 210, 150, .02)
    for q in (-1, 1): FEET['mode'] = 'slippers'; CV.shoe(c, x + q * 40, GL + 4, HS * 1.15, q, 1.1)
    cat2(c, x - 16, SEAT_Y + 4, -.62, 'snuggle', tilt=.1)
    c.save(); c.translate(rem[0] + 8, rem[1] - 30); c.rotate(-.5); rr(c, -9, -30, 18, 54, 6); fs(c, hx('22252c'), 4)    # the remote, over his fist
    ell(c, 0, -18, 4, 4); c.set_source_rgb(*hx('e53935')); c.fill(); c.restore()
    c.restore()
    TV.tv(c, *TVR, poster())
    if k >= 13:                                                                     # the TV's own REW mark
        rew_mark(c, TVR[0] + 40, TVR[1] + 46, 28)
    g = cairo.RadialGradient(540, 900, 520, 540, 900, 1250); g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, .05, .5)
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()

def rew_mark(c, x, y, h, label=False):
    """The rewind sign: two left triangles (no font glyph needed), optionally REW."""
    for i in range(2):
        cx = x + i * h * .95
        c.move_to(cx, y); c.line_to(cx + h, y - h * .62); c.line_to(cx + h, y + h * .62); c.close_path(); fs(c, (1, 1, 1), max(3, h * .12))
    if label: txt(c, 'REW', x + h * 2.2 + 70, y + 2, h * 1.2, (1, 1, 1), lw=max(3, h * .12))

def bar(c, n_old):
    V3.topbar(c, n_old)

def frame_tv(n):
    S = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(S)
    tvscene(c, n); bar(c, 0)
    if n >= 18: vhs_lines(c, n, seg(n, 18, NA))
    return S

def vhs_lines(c, n, k):
    r = random.Random(n * 7 + 3)
    for _ in range(int(3 + 9 * k)):
        y = r.uniform(380, 1700); h = r.uniform(4, 18)
        c.rectangle(0, y, W, h); c.set_source_rgba(1, 1, 1, .25 + .45 * k * r.random()); c.fill()

def frame_rew(n, bubbles=True):
    """The rewind: the story flashes past backwards with tracking lines, REW in the corner, landing on the shoot's first frame."""
    i = n - NA; k = i / float(NB - 1)
    src = int(round(lerp(430, 0, ss(k) ** .8)))                                  # from her photo back to the line
    S0 = V5.draw(src, bubbles)
    S = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(S)
    r = random.Random(n * 13 + 1); y = 0
    while y < H:                                                                  # tracking: horizontal slices pushed sideways
        h = r.uniform(30, 160); dx = r.uniform(-60, 60) * (1 - k * .7)
        c.save(); c.rectangle(0, y, W, h); c.clip(); c.set_source_surface(S0, dx, 0); c.paint(); c.restore(); y += h
    c.rectangle(0, 0, W, H); c.set_source_rgba(.25, .35, .6, .18 * (1 - k)); c.fill()
    vhs_lines(c, n, 1 - k * .6)
    rew_mark(c, 110, 450, 40, label=True)
    return S

def frame_zoom(n):
    """The photo is the TV picture: from inside the TV screen the camera pulls back to frame 0 (its last frame IS frame 0)."""
    k = ss(seg(n, ZM0, NF - 1))
    x0, y0, w, h = TVR; cx, cy = x0 + w / 2, y0 + h / 2
    z = lerp(W / float(w) * 1.08, 1., k)                                           # first the screen fills the frame
    tx, ty = lerp(W / 2 - cx * z, 0, k), lerp(H / 2 - cy * z, 0, k)
    if k >= 1: tx, ty, z = 0, 0, 1
    S = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(S)
    c.save(); c.translate(tx, ty); c.scale(z, z); tvscene(c, 0); c.restore()
    bar(c, 0)
    a = 1 - seg(n, ZM0, ZM0 + 6)
    if a > 0: c.rectangle(0, 0, W, H); c.set_source_rgba(1, 1, 1, a); c.fill()     # out of her shutter's white
    return S

def draw(n, bubbles=True):
    if n == NF - 1 or n == 0: return frame_tv(0)
    if n < NA: return frame_tv(n)
    if n < STORY0: return frame_rew(n, bubbles)
    if n < FL0: return V5.draw(n - STORY0, bubbles)
    if n < ZM0: return V5.draw(435 + (n - FL0), bubbles)                          # her shutter's flash
    return frame_zoom(n)

CUTS = [NA, STORY0] + [STORY0 + a for a, *_ in V5.SHOTS[1:]] + [FL0, ZM0]

if __name__ == '__main__':
    from PIL import Image, ImageDraw
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'strips'
    def img(S, w): return Image.frombuffer('RGBA', (W, H), bytes(S.get_data()), 'raw', 'BGRA', 0, 1).convert('RGB').resize((w, int(w * H / W)))
    def grid(frames, path, cols, tw, mute=False):
        th = int(tw * H / W); out = Image.new('RGB', (cols * tw, ((len(frames) + cols - 1) // cols) * (th + 22)), (25, 25, 25)); d = ImageDraw.Draw(out)
        for i, f in enumerate(frames):
            x, y = (i % cols) * tw, (i // cols) * (th + 22); out.paste(img(draw(f, not mute), tw), (x, y + 22)); d.text((x + 4, y + 5), '%d  %.2fs' % (i + 1, f / 30), fill=(255, 255, 0))
        out.save(path)
    fr = list(range(0, NF, 8))
    if cmd == 'strips':
        grid(list(range(0, 44, 3)) + list(range(FL0 - 6, NF, 3)), os.path.join(HERE, 'cz_an_v6_ends.png'), 10, 196)
    elif cmd == 'mute':
        out = sys.argv[2]; grid(fr[:32], os.path.join(out, 'sheet_1.png'), 11, 180, True); grid(fr[32:], os.path.join(out, 'sheet_2.png'), 11, 180, True)
    print('ok')
