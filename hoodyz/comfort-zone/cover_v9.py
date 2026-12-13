"""Comfort Zone V9 covers (12 Dec): three versions, each one emotion / conflict / object, drawn with the film's own rigs on its own set
(motion_v9's states with a cover camera; never a cropped frame). The rug's COMFORT ZONE label is switched off for the cover only: the
headline is the one thing to read. Rules: docs/rules-covers.md 0-2, lessons 45-48, 284.
  A  COMFORT ZONE          the robot, cosy, HIS medal and HIS bunny slippers; he glares, soaked          (emotion: resentment)
  B  LEAVE YOUR COMFORT ZONE!   his forced hero grin in the rain; the robot kicks its feet on his sofa   (emotion: a forced smile)
  C  HEY! MINE!            it holds up his medal, delighted; he points, outraged                          (emotion: outrage)
  python3 cover_v9.py -> cover_v9_A.png, cover_v9_B.png, cover_v9_C.png, cover_v9_checks.png"""
import os, sys, math, cairo
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import motion_v9 as MV, stage_v9 as ST, scene_v9 as SC, cast_cz2 as CV, phone_v9
from scene_v9 import W, H, F
from kit import txt, WHITE, YEL
from PIL import Image, ImageDraw, ImageFont

def shot(n, cam, bar, title, edit):
    MV.POP['k'] = 1.0; MV.POP['flash'] = False; CV.ARM_MIX.clear(); SC.EAR['flop'] = 0.
    st = MV.state(n)
    if n >= 466: phone_v9.mix_pose(phone_v9.swing(n)); phone_v9.hoody_(n)
    edit(st)
    label = SC.label; SC.label = lambda c: None                          # the rug's own words off, for the cover only
    try:
        S = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(S); z, wx, wy = cam
        c.save(); c.scale(z, z); c.translate(-wx, -wy); ST.frame(c, **st); c.restore()
    finally: SC.label = label
    g = cairo.RadialGradient(540, 960, 560, 540, 960, 1300); g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, .05, .5)
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill(); F.topbar(c, bar)
    for text, x, y, size, col, rot in title:
        c.save(); c.translate(x, y); c.rotate(rot); txt(c, text, 0, 0, size, col, lw=size * .11); c.restore()
    return Image.frombuffer('RGBA', (W, H), bytes(S.get_data()), 'raw', 'BGRA', 0, 1).convert('RGB')

def a(st):
    st['eva_'] = None; h = dict(st['hoody_']); h['expr'] = 'resent'; h['gaze'] = -26; st['hoody_'] = h
    st['robot'] = ('seat', dict(look=(0, 4), eye='happy', kick=(.85, .35), tilt=8, wave=True)); st['cat_'] = 'lap'
def b(st):
    st['eva_'] = None; st['robot'] = ('seat', dict(look=(10, -6), eye='happy', kick=(.3, .85), tilt=-6)); st['cat_'] = 'lap'
def c_(st):
    h = dict(st['hoody_']); h['expr'] = 'shock'; st['hoody_'] = h
    r = st['robot']; kw = dict(r[-1]); kw['eye'] = 'heart'; st['robot'] = r[:-1] + (kw,)
VERS = dict(                                                             # cameras: the sign is out of frame (nothing behind the bar), nobody is cut by an edge
    A=(470, (1.55, 240, 640), 'ITS MEDAL', [('COMFORT', 470, 1490, 140, YEL, -.04), ('ZONE', 640, 1610, 140, WHITE, -.04)], a),
    B=(503, (1.55, 240, 640), 'ITS MEDAL', [('LEAVE YOUR', 540, 1500, 104, WHITE, -.03), ('COMFORT ZONE!', 540, 1612, 114, YEL, -.03)], b),
    C=(402, (1.72, 398, 596), 'ITS MEDAL', [('HEY!', 270, 480, 150, WHITE, -.05), ('MINE!', 700, 455, 150, YEL, -.05)], c_))

if __name__ == '__main__':
    font = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf', 26)
    ims = {k: shot(*v) for k, v in VERS.items()}
    for k, im in ims.items(): im.save(os.path.join(HERE, 'cover_v9_%s.png' % k))
    sheet = Image.new('RGB', (3 * 900, 1010), (22, 22, 22)); d = ImageDraw.Draw(sheet)
    for i, (k, im) in enumerate(ims.items()):
        x = i * 900; d.text((x + 10, 8), 'cover %s: full, the grid crop (y 240-1680), the feed (120x213)' % k, fill=(255, 255, 0), font=font)
        sheet.paste(im.resize((506, 900)), (x + 10, 50)); sheet.paste(im.crop((0, 240, 1080, 1680)).resize((240, 320)), (x + 530, 50)); sheet.paste(im.resize((120, 213)), (x + 530, 400))
    sheet.save(os.path.join(HERE, 'cover_v9_checks.png')); print('covers ok')
