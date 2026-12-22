"""The banknote prop sheet (20 Dec): now vs v2, the three paper states, bill2 alone through shot 11, in the shot at full size and 270 px."""
import os, sys, cairo
HERE = os.path.dirname(os.path.abspath(__file__)); V5 = os.path.dirname(HERE)
sys.path.insert(0, V5); sys.path.insert(0, os.path.join(V5, 'stage9'))
import props as P, g4, swing_t7 as T
from PIL import Image, ImageDraw, ImageFont
F = lambda n: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', n)
def surf(w, h, bg=(1, 1, 1)):
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, w, h); c = cairo.Context(s); c.set_source_rgb(*bg); c.paint(); return s, c
def toim(s): s.write_to_png('/tmp/p.png'); return Image.open('/tmp/p.png').convert('RGB')
sheet = Image.new('RGB', (2160, 2900), 'white'); d = ImageDraw.Draw(sheet)
d.text((20, 10), 'BANKNOTE PROP SHEET (20 Dec): NOW vs NEW v2, not in the film until "tinka"', fill=(200, 0, 0), font=F(34))
s, c = surf(1080, 420); P.BILL_V2[0] = False; P.bill(c, 280, 210, 1.8, 0); P.BILL_V2[0] = True; P.bill(c, 800, 210, 1.8, 0); P.BILL_V2[0] = False
im = toim(s); sheet.paste(im, (0, 70)); sheet.paste(im.convert('L').point(lambda v: 0 if v < 245 else 255).convert('RGB'), (1080, 70))
d.text((20, 70), 'NOW: star, 2.2:1', fill=(120, 0, 0), font=F(24)); d.text((540, 70), 'NEW: $, 2.35:1, crease, corner', fill=(120, 0, 0), font=F(24)); d.text((1100, 70), 'silhouettes', fill=(120, 0, 0), font=F(24))
s, c = surf(2160, 380)
for i, (b, a) in enumerate((('flat', 0), ('c', 1.0), ('s', 1.0))): P.bill_bent(c, 360 + 720 * i, 210, 1.9, 0, b, a)
sheet.paste(toim(s), (0, 510))
for i, lab in enumerate(('A flat (the money shot)', 'B C-curve: both ends to the camera', 'C S-curve: opposite corners')): d.text((40 + 720 * i, 510), lab, fill=(120, 0, 0), font=F(26))
fr = list(range(12, 65, 4)); s, c = surf(2160, 360, (.93, .95, .98))
for i, f in enumerate(fr):
    p = T.bill2(f); P.bill_bent(c, 80 + i * 150, 180, .22 + .12 * p[2], p[3], p[4], p[5])
sheet.paste(toim(s), (0, 920)); d = ImageDraw.Draw(sheet)
for i, f in enumerate(fr): d.text((50 + i * 150, 1250), 'F%d' % f, fill=(120, 0, 0), font=F(22))
d.text((20, 920), 'bill2 alone through shot 11 (scale and bend per frame; F55-60 the tease, F61-64 the gust)', fill=(120, 0, 0), font=F(24))
P.BILL_V2[0] = True; y0 = 1300
for i, f in enumerate((44, 52, 58, 62)):
    M, z = T.shot11(f); s_, _ = g4.render(('11', 'x', M, z, 'ITS MONEY', {}, [], False)); im = toim(s_)
    sheet.paste(im.resize((540, 960)), (540 * i, y0 + 40)); d.text((540 * i + 8, y0), 'shot 11 F%d (new note)' % f, fill=(200, 0, 0), font=F(28))
    sheet.paste(im.resize((270, 480)), (270 * i, y0 + 1020))
d.text((1100, y0 + 1020), '270 px (the feed)', fill=(200, 0, 0), font=F(28))
P.BILL_V2[0] = False
sheet.crop((0, 0, 2160, y0 + 1520)).save(os.path.join(HERE, 'bill_v2_sheet.png')); print('ok')
