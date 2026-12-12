"""Comfort Zone V9 - G5, the loop test (Tomas 12 Dec: the ending is Eva's photo that becomes frame 0).
v2 (Tomas 12 Dec): the film opens AND closes on one card, the payoff photo under his caption (see PHOTO below).
The gate: the card at t = 1 and frame 0 are drawn by the same picture function and must match exactly (max difference 0 of 255);
every state that differs between the last shot and frame 0 is listed, so the reset is one named cause (the photo), not a drift.
  python3 loop_v9.py -> cz9_g5_loop.png, loop_test/strip.png (neutral name, for cold viewers); exits 1 if the seam is not exact"""
import os, sys, math, cairo
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import stage_v9 as ST, scene_v9 as SC, cam_v9 as CAM
from scene_v9 import W, H, F
import numpy as np
from PIL import Image, ImageDraw, ImageFont

FIRST, LAST = CAM.K['1'], CAM.K['20']
# (Tomas 12 Dec, "visi a" after the timing audit + 2 cold viewers: the card showed the START and read as a rewind, 5 readers of 5.)
# The film now opens AND closes on the same card: the payoff photo (the robot with his medal, the cat, Eva laughing, Hoody soaked with a
# forced smile) under his own caption. At frame 0 it lies on a dark backdrop; it flies off and the story starts (how it came to this).
# At the end the last shot darkens and the same card lands back on the backdrop: the seam is the card at rest, identical on both sides.
PHOTO = dict(LAST); PHOTO['eva_'] = ('laugh', 'him', 26)                # the moment of her second photo, without the flash's glare
CARD_K, CARD_C, TILT, EDGE, STRIP = .8, (540, 900), -.035, 22, 110     # the card's scale and centre (screen px), tilt, white edge, caption strip
CROP = (0, 380, 1080, 1700)                                             # the photo is framed on the action (the wide's empty sky and floor are cut): people 1.33x bigger on the card
OPEN_REST, OPEN_GONE = 16, 24                                          # opening: the card rests to frame 16, gone by 24 (the story starts)
END_IN, END_REST = 510, 525                                            # ending: the card falls in from 510, at rest from 525 to the seam
BACKDROP = SC.hx('070b1c')
CAPTION = 'LEAVE YOUR COMFORT ZONE!'

def picture(state):
    """The scene in the wide camera with its vignette, without the title bar."""
    S = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(S); ST.frame(c, **state)
    g = cairo.RadialGradient(540, 960, 560, 540, 960, 1300); g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, .05, .5)
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill(); return S

_PH = {}
def card_on(c, dy=0., rot=TILT):
    """The photo card: white edge, the payoff picture, his caption on the wide bottom edge."""
    if 'p' not in _PH: _PH['p'] = picture(PHOTO)
    k = CARD_K; cx, cy = CARD_C[0], CARD_C[1] + dy; PW, PH = CROP[2] - CROP[0], CROP[3] - CROP[1]
    c.save(); c.translate(cx, cy); c.rotate(rot); c.scale(k, k); c.translate(-PW / 2, -PH / 2)
    e = EDGE / k; c.rectangle(-e, -e, PW + 2 * e, PH + e + STRIP / k)
    c.set_source_rgba(0, 0, 0, .35); c.save(); c.translate(10 / k, 14 / k); c.fill_preserve(); c.restore(); c.new_path()
    c.rectangle(-e, -e, PW + 2 * e, PH + e + STRIP / k); c.set_source_rgb(.98, .97, .94); c.fill()
    c.set_source_surface(_PH['p'], -CROP[0], -CROP[1]); c.rectangle(0, 0, PW, PH); c.fill()
    SC.txt(c, CAPTION, PW / 2, PH + STRIP / k * .5, 50 / k, SC.hx('14224a'), lw=0)
    c.restore()

def caption_box():
    """The caption's box on screen at rest (for the safe-zone check): half width ~ the measured text, at the strip's middle."""
    import math
    k = CARD_K; PH = CROP[3] - CROP[1]; y = CARD_C[1] + (PH / 2 + STRIP / k * .5) * k; x = CARD_C[0] - (PH / 2 + STRIP / k * .5) * k * math.sin(TILT)
    return (x - 330, y - 30, x + 330, y + 30)

def seam():
    S = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(S); c.set_source_rgb(*BACKDROP); c.paint(); card_on(c); F.topbar(c, 'ITS MEDAL'); return S

def opening(n):
    """Frames 0..OPEN_GONE: the card rests, then flies up and off; the start of the story comes up from the dark under it."""
    if n < OPEN_REST: return seam()
    u = min(1., (n - OPEN_REST) / float(OPEN_GONE - OPEN_REST)); e = u * u
    S = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(S)
    c.set_source_surface(picture(FIRST), 0, 0); c.paint(); c.set_source_rgba(*BACKDROP, 1 - u); c.paint()
    if u < 1: card_on(c, dy=-1500 * e, rot=TILT - .3 * e)
    F.topbar(c, 'ITS MEDAL' if n < (OPEN_REST + OPEN_GONE) // 2 else 'HIS MEDAL'); return S

def ending(n):
    """Frames END_IN..539: the last shot goes dark and the card falls in onto it; from END_REST it is the seam, pixel for pixel."""
    if n >= END_REST: return seam()
    u = (n - END_IN) / float(END_REST - END_IN); e = 1 - (1 - u) ** 3
    last = dict(LAST); last['eva_'] = LAST['eva_'][:3]
    S = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(S)
    c.set_source_surface(picture(last), 0, 0); c.paint(); c.set_source_rgba(*BACKDROP, e); c.paint()
    card_on(c, dy=-1500 * (1 - e), rot=TILT + .25 * (1 - e)); F.topbar(c, 'ITS MEDAL'); return S

def frame0(): return opening(0)
def arr(S): return np.frombuffer(S.get_data(), np.uint8).reshape(H, W, 4)[:, :, :3].astype(np.int16)
def pil(S): return Image.frombuffer('RGBA', (W, H), bytes(S.get_data()), 'raw', 'BGRA', 0, 1).convert('RGB')

if __name__ == '__main__':
    f0 = opening(0); end = ending(539); diff = int(np.abs(arr(f0) - arr(end)).max())
    cb = caption_box(); safe = cb[0] >= 60 and cb[2] <= 960 and cb[1] >= 210 and cb[3] <= 1600
    print('seam: the last frame vs frame 0, max difference %d of 255 -> %s' % (diff, 'exact' if diff == 0 else 'NOT EXACT'))
    print('caption box %d-%d x %d-%d -> %s' % (cb[0], cb[2], cb[1], cb[3], 'in the safe zone' if safe else 'OUTSIDE the safe zone'))
    print('the card is on screen %.1f s across the seam (%d frames at the end + %d at the start)' % (((540 - END_IN) + OPEN_GONE) / 30., 540 - END_IN, OPEN_GONE))
    font = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf', 20); tw = 360; th = 640
    tiles = [('shot 14: flash on him (475-510)', CAM.shot(LAST, CAM.CAMS['WIDE'], 'ITS MEDAL')), ('513: dark, the card falls in', pil(ending(513))),
             ('519', pil(ending(519))), ('525-539: at rest = the seam', pil(ending(530))), ('frame 0 (the same)', pil(f0)),
             ('18: it flies off', pil(opening(18))), ('21', pil(opening(21))), ('24: the story starts', CAM.shot(FIRST, CAM.CAMS['WIDE'], 'HIS MEDAL'))]
    out = Image.new('RGB', (len(tiles) * tw, th + 34), (22, 22, 22)); d = ImageDraw.Draw(out)
    os.makedirs(os.path.join(HERE, 'loop_test'), exist_ok=True); strip = Image.new('RGB', (len(tiles) * 270, 480), 'black')
    for i, (t, im) in enumerate(tiles):
        out.paste(im.resize((tw, th)), (i * tw, 34)); d.text((i * tw + 6, 8), t, fill=(255, 255, 0), font=font); strip.paste(im.resize((270, 480)), (i * 270, 0))
    out.save(os.path.join(HERE, 'cz9_g5_loop.png')); strip.save(os.path.join(HERE, 'loop_test', 'strip.png'))
    sys.exit(0 if diff == 0 and safe else 1)
