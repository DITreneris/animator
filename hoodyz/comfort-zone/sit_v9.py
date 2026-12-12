"""Comfort Zone V9 - the pose sheet for ROBOT_SIT (G3 audit, P0: the robot was a standing rig lowered into the sofa, its legs hidden).
A real seated pose: the rig's own head, body and arms (drawn down to the pelvis only), the pelvis resting on the cushion's top,
and legs drawn in front of the cushion with the rig's own limb primitive and widths. Three variants, colour + black silhouette + 270 px.
  python3 sit_v9.py -> cz9_sit_sheet.png, sit_test/sit_silhouettes.png"""
import os, sys, math, cairo
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import stage_v9 as ST, scene_v9 as SC
from scene_v9 import W, H, INK, hx, ell, fs, GL, SEAT_Y, SOFA, AS, RX
AI = ST.AI
SINK = 10                                                                # the pelvis sinks this far into the cushion
GY = SEAT_Y + SINK + 60 * AS                                             # the rig's ground line when its body bottom (local y 220) rests on the seat

def leg(c, pts, w=34 * AS):
    AI.limb(c, pts, w + 14, INK); AI.limb(c, pts, w, AI.WHITE)

def robot_sit(c, variant='A', x=RX, slippers=True, **kw):
    kw.setdefault('arms', ('hold', 'hold')); kw.setdefault('eye', 'happy')
    hipy = SEAT_Y + SINK - 6; feet = []
    c.save(); c.translate(x, SEAT_Y + 6); c.scale(1, .22); c.arc(0, 0, 96, 0, 2 * math.pi); c.restore(); c.set_source_rgba(.16, .26, .12, .45); c.fill()   # the cushion dips under its weight
    if variant == 'B':                                                   # toddler: the legs stick straight out at us - short stubs, the soles towards the camera
        c.save(); c.rectangle(0, 0, W, hipy + 8); c.clip(); AI.myai(c, x, GY, AS, **kw); c.restore()
        for q in (-1, 1):
            leg(c, [(x + q * 34 * AS, hipy - 4), (x + q * 40 * AS, hipy + 20)])
            fx, fy = x + q * 42 * AS, hipy + 34
            if slippers: ell(c, fx, fy, 30 * AS, 36 * AS); fs(c, hx('d98c5f'), 5); ell(c, fx, fy + 4, 20 * AS, 25 * AS); c.set_source_rgb(*hx('b06a44')); c.fill(); ell(c, fx, fy - 30 * AS, 26 * AS, 10 * AS); fs(c, hx('f6e3cf'), 4)
            else: ell(c, fx, fy, 22 * AS, 22 * AS); fs(c, AI.WHITE, 6)
        return
    c.save(); c.rectangle(0, 0, W, hipy + 8); c.clip(); AI.myai(c, x, GY, AS, **kw); c.restore()
    for q in (-1, 1):
        hip = (x + q * 34 * AS, hipy)
        if variant == 'A':                                               # dangling: the thighs come forward over the cushion's edge (foreshortened), the shins hang straight down
            knee = (x + q * 40 * AS, hipy + 30); foot = (knee[0], knee[1] + 58 * AS)
        else:                                                            # C relaxed: knees apart, the shins angle back in, feet close
            knee = (x + q * 58 * AS, hipy + 28); foot = (x + q * 30 * AS, knee[1] + 56 * AS)
        leg(c, [hip, knee, foot]); feet.append((foot, q))
        c.arc(knee[0], knee[1], 15 * AS, math.pi * 1.1, math.pi * 1.9); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()          # the knee
    for (fx, fy), q in feet:
        if slippers:
            ST.FEET['mode'] = 'slippers'; ST.shoe(c, fx + q * 6, fy + 4, AS, q, 1.1); ST.FEET['mode'] = 'shoes'
        else: ell(c, fx, fy + 6, 22 * AS, 12 * AS); fs(c, AI.WHITE, 6)

# ---- A2 (Tomas, 12 Dec: A as the base) lives in stage_v9 (robot_seated); this sheet draws it from there
def robot_a2(c, x=RX, stage='end', **kw):
    end = stage == 'end'; return ST.robot_seated(c, medal=end, plaid=end, cat_on=end, slip=True, x=x, **kw)

def tile(variant, dressed=False):
    S = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(S)
    SC.void(c); SC.glow(c); SC.rug(c); SC.label(c); SC.zone_line(c); SC.lamp(c); SC.sofa(c); SC.cup(c, *SC.A['cup'])
    robot_sit(c, variant, look=(14, -4))
    if dressed:
        ST.medal_on_chest(c, RX - 4, GY)                                  # high on the chest; the cat lies lower, on the knees, its head to the side: the medal stays whole
        SC.plaid(c, RX, SEAT_Y + 36, 228, 70, 0.); ST.cat(c, RX + 30, SEAT_Y + 30, SC.CS, 'snuggle')   # the plaid ends above the slippers: they must show
    return S

def sil(variant):
    S = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(S); robot_sit(c, variant, look=(14, -4))
    T = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); t = cairo.Context(T); t.set_source_rgb(1, 1, 1); t.paint()
    t.rectangle(SOFA[0] + 22, SEAT_Y, SOFA[1] - SOFA[0] - 44, 114); t.set_source_rgb(.75, .75, .75); t.fill()                  # the cushion, grey
    t.set_source_rgb(0, 0, 0); t.mask_surface(S, 0, 0); return T

def scene_a2(stage, full=False):
    S = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(S)
    SC.void(c)
    if full: SC.cloud(c, SC.B_X, 430, rain=1); SC.sign(c)
    if full: SC.arrow(c)
    SC.glow(c); SC.rug(c); SC.label(c); SC.zone_line(c); SC.lamp(c)
    if full: ST.eva(c, 'laugh', 'out2')
    SC.sofa(c); SC.cup(c, *SC.A['cup'])
    if stage == 'bare': SC.plaid(c, *SC.A['plaid'])
    robot_a2(c, stage=stage, look=(14, -4))
    if full: ST.hoody(c, SC.B_X, 'deadpan', ('rest', 'ease'), 'socks', gaze=-20); ST.F.topbar(c, 'ITS MEDAL')
    return S

def sil_a2():
    S = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(S); robot_a2(c, stage='bare', look=(14, -4))
    T = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); t = cairo.Context(T); t.set_source_rgb(1, 1, 1); t.paint()
    t.rectangle(SOFA[0] + 22, SEAT_Y, SOFA[1] - SOFA[0] - 44, 114); t.set_source_rgb(.75, .75, .75); t.fill()
    t.set_source_rgb(0, 0, 0); t.mask_surface(S, 0, 0); return T

if __name__ == '__main__' and len(sys.argv) > 1 and sys.argv[1] == 'a2':
    from PIL import Image, ImageDraw, ImageFont
    def pil(S): return Image.frombuffer('RGBA', (W, H), bytes(S.get_data()), 'raw', 'BGRA', 0, 1).convert('RGB')
    box = (150, 950, 640, 1560); med = (120, 900, 720, 1620)
    font = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf', 22)
    wide = pil(scene_a2('end', True)); m = wide.crop(med).resize((900, 1080))
    out = Image.new('RGB', (490 * 2 + 900 + 540 + 290, 1120), (22, 22, 22)); d = ImageDraw.Draw(out)
    for i, (t, im) in enumerate((('A2 seated, before the plaid', pil(scene_a2('bare')).crop(box)), ('black silhouette', pil(sil_a2()).crop(box)))):
        d.text((i * 490 + 8, 6), t, fill=(255, 255, 0), font=font); out.paste(im, (i * 490, 34))
    d.text((988, 6), 'medium shot: plaid, medal, cat, slippers', fill=(255, 255, 0), font=font); out.paste(m, (980, 34))
    d.text((1888, 6), 'wide', fill=(255, 255, 0), font=font); out.paste(wide.resize((540, 960)), (1880, 34))
    d.text((2428, 6), '270 px', fill=(255, 255, 0), font=font); out.paste(wide.resize((270, 480)), (2430, 34))
    out.save(os.path.join(HERE, 'cz9_sit_a2.png')); pil(sil_a2()).crop(box).save(os.path.join(HERE, 'sit_test', 'a2.png')); print('a2 ok'); sys.exit(0)

if __name__ == '__main__':
    from PIL import Image, ImageDraw, ImageFont
    def pil(S): return Image.frombuffer('RGBA', (W, H), bytes(S.get_data()), 'raw', 'BGRA', 0, 1).convert('RGB')
    box = (150, 950, 640, 1560); bw, bh = box[2] - box[0], box[3] - box[1]
    font = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf', 22)
    out = Image.new('RGB', (3 * bw, 3 * bh + 3 * 34 + 500), (22, 22, 22)); d = ImageDraw.Draw(out)
    os.makedirs(os.path.join(HERE, 'sit_test'), exist_ok=True); sl = Image.new('RGB', (3 * 270, 336), 'white')
    for i, v in enumerate('ABC'):
        d.text((i * bw + 8, 6), '%s  %s' % (v, dict(A='dangling: shins hang over the edge', B='toddler: legs straight out, soles to us', C='relaxed: knees apart, feet in')[v]), fill=(255, 255, 0), font=font)
        out.paste(pil(tile(v)).crop(box), (i * bw, 34))
        out.paste(pil(sil(v)).crop(box), (i * bw, 34 + bh + 34))
        out.paste(pil(tile(v, True)).crop(box), (i * bw, 2 * (34 + bh) + 34))
        out.paste(pil(tile(v, True)).resize((270, 480)), (i * bw, 3 * (34 + bh) + 10))
        sl.paste(pil(sil(v)).crop(box).resize((270, 336)), (i * 270, 0))
    d.text((8, bh + 40), 'black silhouettes', fill=(255, 255, 0), font=font); d.text((8, 2 * (bh + 34) + 6), 'with the plaid, the medal and the cat', fill=(255, 255, 0), font=font)
    out.save(os.path.join(HERE, 'cz9_sit_sheet.png')); sl.save(os.path.join(HERE, 'sit_test', 'sit_silhouettes.png')); print('ok')
