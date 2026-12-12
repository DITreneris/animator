"""Comfort Zone V9 cover A, polish (Tomas 12 Dec: "Polish A", five points). cover_v9.py and its PNGs stay as they are.
  1 the medal reads first: lifted clear of the cat's ears, a glint; MEDAL 1.0 = the film's size, 1.2 = the review's +20 % (two files: his pick)
  2 Hoody's half-lidded stare is turned onto the medal   3 no inner joint lines on his sleeves
  4 he stands 30 px further left: his hair and arm clear the frame edge   5 no wavy marks on his shoulders, no drops over his face
  python3 cover_v9_A2.py -> cover_v9_A2.png (canon medal), cover_v9_A2_big.png (+20 %), cover_v9_A2_checks.png"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import cover_v9 as CO, motion_v9 as MV, stage_v9 as ST, scene_v9 as SC, cast_cz2 as CV
from scene_v9 import AS, hx, fs, ell, txt, F
from kit import WHITE, YEL
from PIL import Image, ImageDraw, ImageFont
LIFT = 8                                                                 # a small lift; the cat lies 18 px lower instead, so the ribbon still shows
def medal_fn(K):
    def medal(c, x, gy):
        k = SC.MEDAL_K * K; cy = gy - 280 * AS + 128 * AS - LIFT
        for q, col in ((-1, '33bfff'), (1, 'd63a32')):                   # the ribbon, from its neck to the disc
            c.move_to(x + q * 50 * AS, gy - 280 * AS + 86 * AS); c.line_to(x + q * 26 * AS, gy - 280 * AS + 86 * AS); c.line_to(x + q * 2, cy - 30 * k); c.line_to(x + q * 20 * k, cy - 22 * k); c.close_path(); fs(c, hx(col), 4)
        ell(c, x, cy, 44 * k, 44 * k); fs(c, F.GOLD, 6); ell(c, x, cy, 30 * k, 30 * k); c.set_source_rgb(*hx('ffe27a')); c.fill()
        txt(c, '1', x, cy + 2 * k, 44 * k, hx('a8780f'), lw=0)
        for a in range(4):                                               # a glint: the eye goes to it first
            t = a * math.pi / 2 + .5; gx, gy_ = x + 30 * k, cy - 34 * k
            c.move_to(gx, gy_); c.line_to(gx + 20 * math.cos(t), gy_ + 20 * math.sin(t)); c.set_source_rgb(1, 1, 1); c.set_line_width(5); c.stroke()
    return medal
def edit(st):
    CO.a(st); h = dict(st['hoody_']); h['x'] = SC.B_X - 30; h['gaze'] = -44; h['head'] = dict(f=0, blink=False); st['hoody_'] = h
    MV.OV['splash'] = [s_ for s_ in MV.OV.get('splash', []) if s_[1] > SC.MID - 60][:3]   # floor splashes only
    MV.OV['drip'] = []
def render(K):
    m0, a0, c0 = ST.medal_on_chest, CV.arm2, ST.CAT_LAP; ST.CAT_LAP = (c0[0], c0[1] + 18)
    ST.medal_on_chest = medal_fn(K); CV.arm2 = lambda c, sh, tgt, UP, FO, bend, ws, col, edge=None: a0(c, sh, tgt, UP, FO, bend, ws, col, edge=None)
    try: return CO.shot(470, (1.55, 240, 640), 'ITS MEDAL', [('COMFORT', 470, 1490, 140, YEL, -.04), ('ZONE', 640, 1610, 140, WHITE, -.04)], edit)
    finally: ST.medal_on_chest, CV.arm2, ST.CAT_LAP = m0, a0, c0
if __name__ == '__main__':
    font = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf', 24)
    old = Image.open(os.path.join(HERE, 'cover_v9_A.png')); ims = [('A (before)', old), ('A2: the medal at the film\'s size', render(1.0)), ('A2 big: the medal +20 %', render(1.2))]
    ims[1][1].save(os.path.join(HERE, 'cover_v9_A2.png')); ims[2][1].save(os.path.join(HERE, 'cover_v9_A2_big.png'))
    sheet = Image.new('RGB', (3 * 860, 1010), (22, 22, 22)); d = ImageDraw.Draw(sheet)
    for i, (t, im) in enumerate(ims):
        x = i * 860; d.text((x + 10, 8), t, fill=(255, 255, 0), font=font)
        sheet.paste(im.resize((506, 900)), (x + 10, 50)); sheet.paste(im.crop((0, 240, 1080, 1680)).resize((240, 320)), (x + 530, 50)); sheet.paste(im.resize((120, 213)), (x + 530, 400))
        sheet.paste(im.resize((120, 213)).resize((180, 320), Image.NEAREST), (x + 665, 400))
    sheet.save(os.path.join(HERE, 'cover_v9_A2_checks.png')); print('ok')
