"""Comfort Zone V9 - Eva's pose sheet (grill 12 Dec, Tomas: one hand on the phone; at shot 13 she leans over the sofa's back to the robot).
The rig is cast_cz2.eva2, untouched: its own arms, hands and phone grip; new poses come in through its opt-in hook EVA_PH.
Canon rows: phone = the rig's phone grip (palm behind, thumb over the near edge); the free hand = fist on the hip, or flat on the sofa's back.
No arm across her own body; the phone out from the face (never at the ear or cheek).
  python3 eva_v9.py -> cz9_eva_sheet.png (colour in the scene + black silhouettes at 270 px), eva_test/h_*.png, r_*.png (neutral names)"""
import os, sys, math, cairo
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import stage_v9 as ST, scene_v9 as SC
from scene_v9 import W, H, BACK, GL, HS, SOFA, RX, B_X, A_X
CV = ST.CV; EX = ST.EVA_X; HIP = GL - 285                                 # the line she bends at: behind the sofa's back (its top is GL - 310)
BACK_TOP = GL - 310

unlean = lambda pt, a: ST.unlean(pt, a) if False else _unlean(pt, a)
def _unlean(pt, a):
    dx, dy = pt[0] - EX, pt[1] - HIP; ca, sa = math.cos(-a), math.sin(-a)
    return (EX - (dx * ca - dy * sa), HIP + dx * sa + dy * ca)

def reg(name, phone, rot, free):
    CV.EVA_PH[name] = lambda x, hy, sh_y, waist_y, s: (phone(x, hy, sh_y, waist_y, s), rot, free(x, hy, sh_y, waist_y, s) if free else None) if free else (phone(x, hy, sh_y, waist_y, s), rot)
HIPFIST = lambda x, hy, sh_y, waist_y, s: ((x + 60 * s + 10 * s, waist_y + 8 * s), -1, 'fist', -1)   # the rig's own fist on the hip ('film', 'out1')
def on_back(sx, a): return lambda x, hy, sh_y, waist_y, s: (unlean((sx, BACK_TOP - 18), a), -1, 'mitt', -1)   # flat on the top of the sofa's back
def at(pt, a): return lambda x, hy, sh_y, waist_y, s: unlean(pt, a)

#        name   lean   expr        phone (rig pose, or screen point + tilt of its far end below level)   free hand            gaze
VAR = {
 'h1': dict(a=0, pose='out1', expr='evacalm', gaze=26),                                                       # the rig's: phone level at arm's length, fist on the hip
 'h2': dict(a=0, pose='film', expr='evacalm', gaze=26),                                                       # the rig's: phone upright in front of her
 'h3': dict(a=0, phone=(EX + 150, 1090), tilt=0., free=HIPFIST, expr='evacalm', gaze=26),                     # phone level at chest height, the elbow low
 'r1': dict(a=.28, phone=(336, 1040), tilt=1.0, free=HIPFIST, expr='charmed', gaze=10),                        # leans far, the phone down over the robot; the free fist on her hip (a hand on the sofa's back sat on her own waist: it read as a hand on the belly)
 'r2': dict(a=.17, phone=(296, 1034), tilt=.8, free=HIPFIST, expr='charmed', gaze=10),                         # leans a little, the arm down to it
 'r4': dict(a=.12, phone=(352, 968), tilt=.35, free=HIPFIST, expr='charmed', gaze=10),                        # test 1: r1-r3 read "a hat on the robot" / "her own phone" 2/2. The arm long and up, the phone in open space ABOVE the robot, aimed down
 'r5': dict(a=.22, phone=(372, 958), tilt=1.25, free=HIPFIST, expr='charmed', gaze=10),                        # the same, leaning further
 's1': dict(a=.22, phone=(338, 945), tilt=1.3, free=HIPFIST, expr='laugh', gaze=14, head=.16),                  # Tomas 12 Dec: a selfie WITH the robot. She leans her head to it, the arm long and up, the phone upright over them both
 's2': dict(a=.14, phone=(322, 950), tilt=1.3, free=HIPFIST, expr='laugh', gaze=14, head=.16),                 # the same, leaning less
 'r3': dict(a=0, phone=(268, 1052), tilt=.7, free=HIPFIST, expr='charmed', gaze=8),                           # stands straight, only the arm and the head (option B, for comparison)
}
for k, v in VAR.items():
    if 'phone' in v:
        a = v['a']; free = on_back(v['back'], a) if 'back' in v else v.get('free')
        reg(k, at(v['phone'], a), math.pi / 2 - v['tilt'] - a, free); v['pose'] = k   # the tilt is on screen: the lean is taken off the rig's angle

def eva(c, k):
    v = VAR[k]; a = v['a']
    def fig(): c.save(); c.translate(EX, BACK); c.scale(-1, 1); c.translate(-EX, -BACK); CV.eva2(c, EX, BACK, HS, v['expr'], pose=v['pose'], gaze=-v['gaze'], head_tilt=-v.get('head', 0)); c.restore()
    if not a: return fig()
    c.save(); c.rectangle(-400, HIP, W + 800, H); c.clip(); fig(); c.restore()                                  # her hips and legs stand as they are
    c.save(); c.translate(EX, HIP); c.rotate(a); c.translate(-EX, -HIP); c.rectangle(-400, -400, W + 800, HIP + 400); c.clip(); fig(); c.restore()   # she bends at the hips, behind the sofa's back

def others(c, k, grey=False):
    SC.sofa(c)
    if k[0] in 'rs': ST.robot_seated(c, medal=True, plaid=True, cat_on=True, look=(-10, -16) if k[0] == 's' else (14, -4))
    else: SC.plaid(c, *SC.A['plaid']); ST.hoody(c, A_X)

def colour(k):
    S = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(S)
    SC.void(c); SC.glow(c); SC.rug(c); SC.label(c); SC.zone_line(c); SC.lamp(c); eva(c, k); others(c, k); SC.cup(c, *SC.A['cup']); return S

def sil(k):
    A_ = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); eva(cairo.Context(A_), k)
    B_ = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); others(cairo.Context(B_), k)
    T = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); t = cairo.Context(T); t.set_source_rgb(1, 1, 1); t.paint()
    t.set_source_rgb(0, 0, 0); t.mask_surface(A_, 0, 0); t.set_source_rgb(.72, .72, .72); t.mask_surface(B_, 0, 0); return T

if __name__ == '__main__' and sys.argv[1:] == ['selfie']:
    from PIL import Image, ImageDraw, ImageFont
    import g3_v9 as G, cam_v9 as CAM
    def pil(S): return Image.frombuffer('RGBA', (W, H), bytes(S.get_data()), 'raw', 'BGRA', 0, 1).convert('RGB')
    font = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf', 22); os.makedirs(os.path.join(HERE, 'eva_test3'), exist_ok=True)
    box = (0, 820, 640, 1560); out = Image.new('RGB', (2 * 640 + 2 * 540 + 280, 34 + 960), (22, 22, 22)); d = ImageDraw.Draw(out)
    for i, k in enumerate(('s1', 's2')):
        d.text((i * 640 + 8, 6), dict(s1='S1 leans to it, arm long and up', s2='S2 leans less')[k], fill=(255, 255, 0), font=font)
        out.paste(pil(colour(k)).crop(box).resize((640, 740)), (i * 640, 34)); s_ = pil(sil(k)).crop(box).resize((180, 208)); out.paste(s_, (i * 640, 34 + 746))
        pil(sil(k)).crop(box).resize((270, 312)).save(os.path.join(HERE, 'eva_test3', 'fig_%s.png' % 'ab'[i]))
    pick = sys.argv[2] if len(sys.argv) > 2 else 's1'
    st = dict(CAM.K['19']); st['eva_'] = lambda c: eva(c, pick); st['robot'] = ('seat', dict(look=(-10, -16)))
    wide = CAM.shot(st, CAM.CAMS['WIDE'], 'ITS MEDAL'); med = CAM.shot(st, (1.7, 0, 640), 'ITS MEDAL')
    d.text((1288, 6), 'shot 13, wide (%s)' % pick, fill=(255, 255, 0), font=font); out.paste(wide.resize((540, 960)), (1280, 34))
    d.text((1828, 6), 'the same on the SOFA camera', fill=(255, 255, 0), font=font); out.paste(med.resize((540, 960)), (1820, 34))
    d.text((2368, 6), '270 px', fill=(255, 255, 0), font=font); out.paste(wide.resize((270, 480)), (2364, 34))
    out.save(os.path.join(HERE, 'cz9_eva_selfie.png')); print('ok'); sys.exit(0)

if __name__ == '__main__' and sys.argv[1:] == ['r2']:
    from PIL import Image
    def pil(S): return Image.frombuffer('RGBA', (W, H), bytes(S.get_data()), 'raw', 'BGRA', 0, 1).convert('RGB')
    box = (0, 820, 640, 1560); out = Image.new('RGB', (2 * 640, 740 + 320), (22, 22, 22)); os.makedirs(os.path.join(HERE, 'eva_test2'), exist_ok=True)
    for i, k in enumerate(('r4', 'r5')):
        out.paste(pil(colour(k)).crop(box), (i * 640, 0)); s_ = pil(sil(k)).crop(box).resize((270, 312)); out.paste(s_, (i * 640, 744)); s_.save(os.path.join(HERE, 'eva_test2', 'fig_%s.png' % 'ab'[i]))
    out.save(os.path.join(HERE, 'cz9_eva_r2.png')); print('ok'); sys.exit(0)

if __name__ == '__main__':
    from PIL import Image, ImageDraw, ImageFont
    def pil(S): return Image.frombuffer('RGBA', (W, H), bytes(S.get_data()), 'raw', 'BGRA', 0, 1).convert('RGB')
    font = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf', 22); os.makedirs(os.path.join(HERE, 'eva_test'), exist_ok=True)
    boxes = dict(h=(0, 820, 800, 1560), r=(0, 820, 640, 1560))
    out = Image.new('RGB', (3 * 800, 2 * (740 + 34 + 340)), (22, 22, 22)); d = ImageDraw.Draw(out)
    notes = dict(h1='H1 rig "out1": level, arm long, fist on hip', h2='H2 rig "film": phone upright', h3='H3 level at chest, elbow low', r1='R1 leans far over the back, phone down at the robot', r2='R2 leans a little', r3='R3 stands straight, arm only')
    for row, g in enumerate('hr'):
        strip = Image.new('RGB', (3 * 270, 270 * boxes[g][3] // 800 if g == 'h' else 320), 'white')
        for i in range(3):
            k = g + str(i + 1); box = boxes[g]; y0 = row * (740 + 34 + 340)
            d.text((i * 800 + 8, y0 + 6), notes[k], fill=(255, 255, 0), font=font); out.paste(pil(colour(k)).crop(box), (i * 800, y0 + 34))
            s_ = pil(sil(k)).crop(box); w_ = 270; h_ = int(w_ * s_.height / s_.width); s_ = s_.resize((w_, h_))
            out.paste(s_, (i * 800, y0 + 34 + 740 + 6)); s_.save(os.path.join(HERE, 'eva_test', '%s_%s.png' % ('p' if g == 'h' else 'q', 'abc'[i])))
    out.save(os.path.join(HERE, 'cz9_eva_sheet.png')); print('ok')
