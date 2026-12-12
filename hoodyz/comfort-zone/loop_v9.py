"""Comfort Zone V9 - G5, the loop test (Tomas 12 Dec: the ending is Eva's photo that becomes frame 0).
The end: shot 14 (her flash on him) -> the photo card: frame 0's picture on a white-bordered card, tilted, over the dimmed last shot ->
the card straightens and grows until it IS frame 0. The title bar is a HUD layer on top; it turns back to HIS MEDAL with the flash.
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

def picture(state):
    """The scene in the wide camera with its vignette, without the title bar: what the card shows and what frame 0 is made of."""
    S = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(S); ST.frame(c, **state)
    g = cairo.RadialGradient(540, 960, 560, 540, 960, 1300); g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, .05, .5)
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill(); return S

def frame0():
    S = picture(FIRST); F.topbar(cairo.Context(S), 'HIS MEDAL'); return S

def card(t):
    """t 0..1: the photo card over the dimmed last shot. 0: small and tilted, 1: the whole frame (= frame 0)."""
    e = t * t * (3 - 2 * t); k = .56 + .44 * e; rot = -.10 * (1 - e); border = 26 * (1 - e)
    S = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(S)
    if e < 1:
        last = dict(LAST); last['eva_'] = LAST['eva_'][:3]                 # the flash has fired; the last shot stays, dimmed, under the card
        c.set_source_surface(picture(last), 0, 0); c.paint(); c.set_source_rgba(.02, .03, .09, .55 + .45 * e); c.paint()
    P = picture(FIRST)
    c.save(); c.translate(W / 2, H / 2 - 120 * (1 - e)); c.rotate(rot); c.scale(k, k); c.translate(-W / 2, -H / 2)
    if border > 0:
        strip = 130 * (1 - e) / k                                        # the card's wide bottom edge, where his caption is written
        c.rectangle(-border / k, -border / k, W + 2 * border / k, H + border / k + strip); c.set_source_rgb(.98, .97, .94); c.fill()
        a = max(0., 1 - 4 * e)                                           # (G5, Tomas 12 Dec) the caption says whose picture this is: his post. It fades before the card leaves the text zone
        if a > 0:
            c.push_group(); SC.txt(c, 'LEAVE YOUR COMFORT ZONE!', W / 2, H + strip * .5, 47 / k, SC.hx('14224a'), lw=0); c.pop_group_to_source(); c.paint_with_alpha(a)
    c.set_source_surface(P, 0, 0); c.rectangle(0, 0, W, H); c.fill(); c.restore()
    F.topbar(c, 'HIS MEDAL' if t >= 1 else 'ITS MEDAL'); return S                # (G5) the bar turns back only when the card has landed: the photo is the cause

def arr(S): return np.frombuffer(S.get_data(), np.uint8).reshape(H, W, 4)[:, :, :3].astype(np.int16)
def pil(S): return Image.frombuffer('RGBA', (W, H), bytes(S.get_data()), 'raw', 'BGRA', 0, 1).convert('RGB')

def resets():
    """What differs between the last shot and frame 0: every row is reset by the photo."""
    d0 = dict(hoody_=None, eva_=('evacalm', 'him'), robot=None, cat_='right', medal='hook', plaid='back', slippers='hoody', weather=None)
    a = dict(d0, **FIRST); b = dict(d0, **LAST); rows = []
    for k in d0:
        if k == 'hoody_':
            ha, hb = dict(x=None, expr='hero', feet='slippers', wet=False, arms=None), dict(x=None, expr='hero', feet='slippers', wet=False, arms=None)
            ha.update(a[k]); hb.update(b[k])
            for kk in ('x', 'feet', 'wet', 'expr', 'arms'):
                if ha[kk] != hb[kk]: rows.append(('Hoody ' + kk, hb[kk], ha[kk]))
        elif k == 'eva_':
            if a[k][:2] != b[k][:2]: rows.append(('Eva', b[k][:2], a[k][:2]))
        elif k == 'robot': rows.append(('robot', b[k][0] if b[k] else None, (a[k][0], a[k][1]) if a[k] else None)) if (a[k] and a[k][0]) != (b[k] and b[k][0]) else None
        elif a[k] != b[k]: rows.append((k.strip('_'), b[k], a[k]))
    rows.append(('title bar', 'ITS MEDAL', 'HIS MEDAL')); return rows

if __name__ == '__main__':
    f0 = frame0(); end = card(1.0); diff = int(np.abs(arr(f0) - arr(end)).max())
    rows = resets()
    print('seam: card(1) vs frame 0, max difference %d of 255 -> %s' % (diff, 'exact' if diff == 0 else 'NOT EXACT'))
    print('Eva: the same pose and place in the last shot and in frame 0 -> %s' % ('yes' if dict(eva_=('evacalm', 'him'), **FIRST)['eva_'][1] == LAST['eva_'][1] else 'NO'))
    print('reset by the photo (last shot -> frame 0):')
    for n, b, a in rows: print('  %-12s %s -> %s' % (n, b, a))
    font = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf', 20); tw = 432; th = 768
    tiles = [('shot 13: selfie, ITS MEDAL', CAM.shot(CAM.K['19'], CAM.CAMS['WIDE'], 'ITS MEDAL')), ('shot 14: flash on him', CAM.shot(LAST, CAM.CAMS['WIDE'], 'ITS MEDAL')),
             ('the photo card, t 0', pil(card(0))), ('t 0.25', pil(card(.25))), ('t 0.6', pil(card(.6))), ('t 1 = the last frame', pil(end)), ('frame 0 (drawn directly)', pil(f0))]
    out = Image.new('RGB', (len(tiles) * tw, th + 34), (22, 22, 22)); d = ImageDraw.Draw(out)
    os.makedirs(os.path.join(HERE, 'loop_test'), exist_ok=True); strip = Image.new('RGB', (6 * 324, 576), 'black')
    for i, (t, im) in enumerate(tiles):
        out.paste(im.resize((tw, th)), (i * tw, 34)); d.text((i * tw + 6, 8), t, fill=(255, 255, 0), font=font)
        if i < 6: strip.paste(im.resize((324, 576)), (i * 324, 0))
    out.save(os.path.join(HERE, 'cz9_g5_loop.png')); strip.save(os.path.join(HERE, 'loop_test', 'strip.png')); sys.exit(0 if diff == 0 else 1)
