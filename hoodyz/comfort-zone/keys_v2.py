"""Comfort Zone - key poses v2 (29 Nov). After the cold test of v1 (both viewers 3 of 5 beats) and an outside audit (8.2/10),
Tomas picked all a:
  1 medal no. 1 stays but reads OLD (silver, small, "1"); the prize is gold no. 2; on landing the two touch and no. 2 glints;
  2 the climax: the medal flies past his outstretched hand and lands on the robot; the main hold is the wide contrast frame
    (8.8 s: warm island with the winner, him alone in the rain), the selfie is short and the phone reads as a phone;
  3 scale: each beat gets its own camera (the island, or him and the sign) so the cast is 20-45 % bigger; the sign was NOT moved,
    because moving it breaks the approved frame 0 - same goal, by camera;
  plus: the slippers and cup beat bigger and the robot catches the cup (no jump), debris instead of wind scribbles, a weaker
  lightning glow, he stands clear of the sign, a bigger cat, a "desperate" smile at the sign, and the flash -> photo -> frame 0 keys.
World props cropped by the frame edge (the sign, the chalk label) are allowed; people are never cut.
  python3 keys_v2.py | python3 keys_v2.py mute DIR"""
import os, sys, math, cairo, random
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import world_v3 as Wd
import keys_v1 as K1
K1.Wd = Wd                                                            # v1's helpers draw the v3 world (the prize is no. 2)
from world_v3 import F, CV, A, W, H, INK, hx, ell, fs, rr, txt, GL, HS, AS, HX, EX, AX, LAMP, SOFA, SIGN, CAM0
from keys_v1 import TL, KP, FEET, slipper, cup, cat, cloud, bolt, soot, hoody_at, finish, frame, scr, head_side, SEAT_Y, sofa_back_only

F.K.FACES['desperate'] = ('open', ('worried', 'worried'), 'grin')     # the smile held too wide: brows up in the middle

EX2 = 115                                                             # Eva steps closer to the sofa once the robot sits
CAMW = (.92, -25, -310)                                               # the one real wide (the reveal)
CAMI = (1.34, -10, 180)                                               # the island: ground at y 1400
CAMH = (1.25, 380, 140)                                               # him and the sign
CAMC = (1.2, -2, 83)                                                  # the contrast: the island and him coming back, in the rain

def world_bg(c, plaid_on_back=True, glow=1.0, medal_on_sign=True):
    Wd.void(c); Wd.arrow(c); Wd.sign(c, medal=medal_on_sign)
    Wd.island(c, glow); Wd.lamp(c, glow)
    if plaid_on_back: Wd.sofa(c)
    else: sofa_back_only(c)

def robot_standing(c, x, gy=GL, **kw):
    A.myai(c, x, gy, AS, **kw); Wd.medals(c, x, gy, AS, 1)

def robot_seated(c, x, n=1, glint=0.0, cat_on=True, cat_awake=False, cat_look=1, cupc=True, eye='happy', arms=('hold', 'hold'), talk=0.0, look=(10, -6)):
    gy = SEAT_Y + 40
    A.myai(c, x, gy, AS, eye=eye, arms=arms, look=look, talk=talk)
    x0, x1 = SOFA
    c.save(); c.rectangle(x - 120, GL - 140, 240, 120); c.clip(); rr(c, x0 + 18, GL - 130, x1 - x0 - 36, 92, 30); c.set_source_rgb(*hx('93b081')); c.fill(); c.restore()
    c.save(); c.translate(x - 96, SEAT_Y - 34); rr(c, 0, 0, 192, 92, 22); fs(c, hx('c23b33'), 7)
    c.save(); rr(c, 0, 0, 192, 92, 22); c.clip()
    for k in range(1, 7): c.rectangle(k * 30 - 4, 0, 8, 92)
    for k in range(1, 4): c.rectangle(0, k * 24 - 4, 192, 7)
    c.set_source_rgba(1, .92, .8, .55); c.fill(); c.restore(); c.restore()
    if cat_on: cat(c, x - 52, SEAT_Y - 16, .72, awake=cat_awake, look=cat_look)          # bigger and lighter against the plaid
    Wd.medals(c, x, gy - 16, AS, n, glint)                                              # over the plaid: seated, the medals rest on its lap
    if cupc: h = A.hand_at(x, gy, AS, 1, arms[1]); cup(c, h[0] + 6, h[1] - 6)

def debris(c, x, y, k=1.0, seed=7):
    """Wind as things it carries: leaves and paper scraps streaming past him, with short motion streaks."""
    r = random.Random(seed)
    for _ in range(14):
        px, py = x + r.uniform(-60, 320), y - r.uniform(60, 520); a = r.uniform(0, 6.28)
        c.move_to(px + 30, py - 4); c.line_to(px + 90, py - 10); c.set_source_rgba(.75, .88, 1, .45 * k); c.set_line_width(3); c.stroke()
        c.save(); c.translate(px, py); c.rotate(a)
        if r.random() < .5: ell(c, 0, 0, 14, 7); fs(c, hx('d9a441'), 3)
        else: c.rectangle(-10, -8, 20, 16); fs(c, hx('f4efe6'), 3)
        c.restore()

def phone_glow(c, x, y, k=1.0):
    """The selfie's flash: a small star at the phone, not a disc that hides it."""
    for a in range(8):
        t = a * math.pi / 4 + .2; c.move_to(x + 10 * math.cos(t), y + 10 * math.sin(t)); c.line_to(x + (26 + 14 * (a % 2)) * k * math.cos(t), y + (26 + 14 * (a % 2)) * k * math.sin(t))
        c.set_source_rgba(1, 1, .85, .95); c.set_line_width(4); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()

def eva_selfie(c, x, lean=.08, expr='laugh'):
    c.save(); c.translate(x, GL); c.rotate(lean); c.translate(-x, -GL)
    CV.eva2(c, x, GL, HS, expr, pose='selfie', gaze=-10, flash=0.0); c.restore()

# ---------------- the keys
def k01(b=True, bar=True):                                             # 0.0 s - frame 0
    S, c = frame(CAM0)
    world_bg(c); Wd.cat_asleep(c, SOFA[0] + 105, GL - 128)
    CV.eva2(c, EX, GL, HS, 'evacalm', pose='out2', gaze=-26); robot_standing(c, AX, eye='happy', look=(16, -10))
    cup(c, HX - 120, GL - 4)
    if b: K1.chalk_line(c)
    Wd.hoody0(c, 'point'); c.restore()
    if not bar: return S
    return finish(S, c)

def k02(b=True):                                                       # 1.6 s - the one real wide: the island, him outside, the sign
    S, c = frame(CAMW)
    world_bg(c); Wd.cat_asleep(c, SOFA[0] + 105, GL - 128)
    CV.eva2(c, EX, GL, HS, 'evacalm', pose='out2', gaze=-26); robot_standing(c, AX, eye='happy', look=(16, -10))
    cup(c, HX - 120, GL - 4)
    hoody_at(c, 690, 'hero', ('hip', 'pointfwd'), lean=.06); c.restore(); return finish(S, c)

def k03(b=True):                                                       # 2.0 s - slippers kicked back, the cup over his shoulder; the robot catches it
    cam = (1.45, 250, 330)
    S, c = frame(cam)
    world_bg(c); Wd.cat_asleep(c, SOFA[0] + 105, GL - 128)
    robot_standing(c, 430, eye='happy', arms=('offer', 'offer'), look=(14, -14))
    hl = A.hand_at(430, GL, AS, -1, 'offer'); hr = A.hand_at(430, GL, AS, 1, 'offer')
    c.save(); c.translate((hl[0] + hr[0]) / 2, (hl[1] + hr[1]) / 2 - 18); c.scale(1.5, 1.5); cup(c, 0, 0, rot=.2, steam=False); c.restore()
    for k in range(4): c.arc(560, GL - 330, 120 + k * 4, math.pi * 1.05, math.pi * 1.45); c.set_source_rgba(1, 1, 1, .35); c.set_line_width(3); c.stroke()   # the cup's arc
    c.save(); c.translate(560, GL - 120); c.scale(1.5, 1.5); slipper(c, 0, 0, rot=-.9); c.restore()
    c.save(); c.translate(510, GL - 40); c.scale(1.5, 1.5); slipper(c, 0, 0, rot=.5); c.restore()
    for k in range(3): c.move_to(610 - k * 26, GL - 150 + k * 46); c.line_to(660 - k * 26, GL - 128 + k * 46); c.set_source_rgba(1, 1, 1, .6); c.set_line_width(5); c.stroke()
    hoody_at(c, 720, 'smug', ('hi', 'hip'), feet='socks', lean=.1, step=(720 - 120 * HS, GL - 120 * HS))
    c.restore(); return finish(S, c)

def k04(b=True):                                                       # 3.0 s - the wind: he leans into it in his socks
    S, c = frame(CAMH)
    world_bg(c)
    debris(c, 760, GL)
    hoody_at(c, 720, 'shock', ('fanhi', 'fanlo'), feet='socks', lean=-.16, gaze=0)
    c.restore(); return finish(S, c)

def k05(b=True):                                                       # 4.0 s - the island: the robot under the plaid, the cup, the cat on its lap, the lamp warmer
    S, c = frame(CAMI)
    world_bg(c, plaid_on_back=False, glow=1.35)
    robot_seated(c, 290)
    slipper(c, 380, GL + 6); slipper(c, 416, GL + 10)
    CV.eva2(c, EX2, GL, HS, 'charmed', pose='out2', gaze=-26)
    c.restore(); return finish(S, c)

def k06(b=True):                                                       # 4.8 s - Eva turns her phone to the robot; "Comfy!"
    S, c = frame(CAMI)
    world_bg(c, plaid_on_back=False, glow=1.35)
    robot_seated(c, 290, talk=1.0, look=(-10, -10))
    slipper(c, 380, GL + 6); slipper(c, 416, GL + 10)
    CV.eva2(c, EX2, GL, HS, 'laugh', pose='out2', gaze=26)
    c.restore()
    tip = scr(CAMI, (290 + 92 * AS + TL.GAP, SEAT_Y + 40 - 288 * AS))
    return finish(S, c, ((['COMFY!'], 30, tip), dict(cy=760, cx=640, size=60, bend=.1)) if b else None)

def k07(b=True):                                                       # 5.5 s - at the sign in the rain; the medal glints; a desperate smile, the arm up
    S, c = frame(CAMH)
    world_bg(c, plaid_on_back=False, glow=1.35)
    mx, my = SIGN[0] + 66, SIGN[1] + 68 + 50 + 74 * .62
    for a in range(8):
        t = a * math.pi / 4; c.move_to(mx + 36 * math.cos(t), my + 36 * math.sin(t)); c.line_to(mx + 62 * math.cos(t), my + 62 * math.sin(t)); c.set_source_rgba(1, .95, .6, .95); c.set_line_width(5); c.stroke()
    hoody_at(c, 745, 'desperate', ('hip', 'pointfwd'), feet='socks', gaze=10); cloud(c, 745, GL - 600, rain=1)
    c.restore(); return finish(S, c)

def k08(b=True):                                                       # 5.9 s - the lightning hits the sign's top beside him; the medal leaps off its hook
    S, c = frame(CAMH)
    world_bg(c, plaid_on_back=False, glow=1.35, medal_on_sign=False)
    g = cairo.RadialGradient(SIGN[0] + 30, SIGN[1] - 60, 10, SIGN[0] + 30, SIGN[1] - 60, 260); g.add_color_stop_rgba(0, 1, 1, .85, .45); g.add_color_stop_rgba(1, 1, 1, .85, 0)
    ell(c, SIGN[0] + 30, SIGN[1] - 60, 260, 260); c.set_source(g); c.fill()
    hoody_at(c, 745, 'shock', ('fanhi', 'fanlo'), feet='socks', gaze=0); soot(c, 745, GL)
    cloud(c, 770, GL - 600, rain=1); bolt(c, 800, GL - 540, SIGN[0] + 40, SIGN[1] - 68)
    Wd.prize(c, SIGN[0] + 30, SIGN[1] - 40, k=.7)
    for k in range(3): c.arc(SIGN[0] + 60, SIGN[1] + 120, 60 + k * 14, math.pi * 1.2, math.pi * 1.6); c.set_source_rgba(1, 1, .8, .7); c.set_line_width(4); c.stroke()
    c.restore(); return finish(S, c)

def k09(b=True):                                                       # 6.3 s - the medal sails past his outstretched hand, towards the island
    cam = (1.0, 48, -170)
    S, c = frame(cam)
    world_bg(c, plaid_on_back=False, glow=1.35, medal_on_sign=False)
    robot_seated(c, 290, eye='open', look=(16, -18))
    CV.eva2(c, EX2, GL, HS, 'shock', pose='out2', gaze=26)
    hoody_at(c, 760, 'shock', ('reachL', 'hip') if 'reachL' in CV.__dict__ else ('fanhi', 'hip'), feet='socks', gaze=-30, lean=-.1); soot(c, 760, GL); cloud(c, 770, GL - 600, rain=1)
    pts = [(SIGN[0] + 40, SIGN[1] - 40), (720, SIGN[1] - 260), (560, SIGN[1] - 200)]
    c.move_to(*pts[0]); c.curve_to(SIGN[0] - 20, SIGN[1] - 260, 760, SIGN[1] - 300, *pts[2])
    c.set_source_rgba(1, .9, .5, .6); c.set_line_width(5); c.set_dash([14, 12]); c.stroke(); c.set_dash([])
    Wd.prize(c, pts[2][0], pts[2][1], k=.75)
    c.restore(); return finish(S, c)

def k10(b=True):                                                       # 6.8 s - it lands on the robot: two medals, no. 2 glints; IT WON pops
    S, c = frame(CAMI)
    world_bg(c, plaid_on_back=False, glow=1.45, medal_on_sign=False)
    robot_seated(c, 290, n=2, glint=1.0, eye='open', look=(0, 16))
    slipper(c, 380, GL + 6); slipper(c, 416, GL + 10)
    CV.eva2(c, EX2, GL, HS, 'shock', pose='out2', gaze=26)
    c.restore(); return finish(S, c, label='IT WON', k_pop=1.0)

def k11(b=True):                                                       # 7.2 s - the selfie (short): Eva leans in, the phone up, the robot waves
    S, c = frame(CAMI)
    world_bg(c, plaid_on_back=False, glow=1.45, medal_on_sign=False)
    robot_seated(c, 300, n=2, arms=('hold', 'wave'), cupc=False, look=(-10, -10))
    slipper(c, 390, GL + 6); slipper(c, 426, GL + 10)
    eva_selfie(c, EX2 + 10)
    hy = GL - 690 * HS; phone_glow(c, EX2 + 10 - 30, hy - 40)
    c.restore(); return finish(S, c, label='IT WON')

def k12(b=True):                                                       # 7.8 s - push-in on him at the sign; "...magic."
    cam = (1.7, 560, 230)
    S, c = frame(cam)
    world_bg(c, plaid_on_back=False, glow=1.45, medal_on_sign=False)
    hoody_at(c, 760, 'deadpan', ('rest', 'ease'), feet='socks', gaze=0); soot(c, 760, GL); cloud(c, 760, GL - 560, rain=1, seed=5)
    c.restore()
    return finish(S, c, ((['...magic.'], 30, scr(cam, head_side(760))), dict(cy=640, cx=250, size=54, bend=.05)) if b else None, label='IT WON')

def k13(b=True):                                                       # 8.8 s - THE contrast (held 0.7 s): the warm island with the winner; him back at the line, alone in the rain
    S, c = frame(CAMC)
    world_bg(c, plaid_on_back=False, glow=1.5, medal_on_sign=False)
    robot_seated(c, 290, n=2, cat_awake=True, cat_look=1, arms=('hold', 'wave'), cupc=False, look=(16, -6))
    slipper(c, 380, GL + 6); slipper(c, 416, GL + 10)
    CV.eva2(c, EX2, GL, HS, 'amused', pose='out2', gaze=20)
    hoody_at(c, 690, 'sheepish', ('rest', 'ease'), feet='socks', gaze=-20); cloud(c, 690, GL - 560, rain=1)
    c.restore(); return finish(S, c, label='IT WON')

def k14(b=True):                                                       # 9.8 s - Eva raises her phone at him; the hero face, the foot over the line again
    S, c = frame(CAMC)
    world_bg(c, plaid_on_back=False, glow=1.5, medal_on_sign=False)
    robot_seated(c, 290, n=2, cupc=False)
    slipper(c, 380, GL + 6); slipper(c, 416, GL + 10)
    CV.eva2(c, EX2 + 20, GL, HS, 'evacalm', pose='out2', gaze=26)
    c.push_group(); FEET['mode'] = 'socks'; Wd.hoody0(c, 'point'); FEET['mode'] = 'slippers'; c.pop_group_to_source(); c.paint()
    c.restore(); return finish(S, c, label='IT WON')

def k15(b=True):                                                       # 10.6 s - her photo: frame 0 as a tilted card straightening into the loop
    base = k01(b=True, bar=False); S = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(S)
    c.set_source_rgb(*hx('efe6d6')); c.paint()
    c.save(); c.translate(540, 990); c.rotate(-.04); c.scale(.88, .88); c.translate(-540, -960)
    c.rectangle(-22, -14, W + 60, H + 60); c.set_source_rgba(0, 0, 0, .18); c.fill()
    c.rectangle(-34, -34, W + 68, H + 68); c.set_source_rgb(1, 1, 1); c.fill()
    c.set_source_surface(base, 0, 0); c.paint(); c.restore()
    return finish(S, c)

KEYS = [(k01, 0.0), (k02, 1.6), (k03, 2.0), (k04, 3.0), (k05, 4.0), (k06, 4.8), (k07, 5.5), (k08, 5.9), (k09, 6.3), (k10, 6.8),
        (k11, 7.2), (k12, 7.8), (k13, 8.8), (k14, 9.8), (k15, 10.6)]

if __name__ == '__main__':
    from PIL import Image, ImageDraw
    mute = len(sys.argv) > 1 and sys.argv[1] == 'mute'; out = sys.argv[2] if mute else HERE
    tiles = []
    for i, (fn, t) in enumerate(KEYS):
        S = fn(not mute); im = Image.frombuffer('RGBA', (W, H), bytes(S.get_data()), 'raw', 'BGRA', 0, 1).convert('RGB')
        if not mute: im.save(os.path.join(HERE, f'cz_key_v2_{i + 1:02d}.png'))
        tiles.append((im, t))
    cols, tw, th = 5, 432, 768
    sheet = Image.new('RGB', (cols * tw, 3 * (th + 26)), (25, 25, 25)); d = ImageDraw.Draw(sheet)
    for i, (im, t) in enumerate(tiles):
        x, y = (i % cols) * tw, (i // cols) * (th + 26); sheet.paste(im.resize((tw, th)), (x, y + 26)); d.text((x + 6, y + 7), f'{i + 1}   {t:.1f} s', fill=(255, 255, 0))
    sheet.save(os.path.join(out, 'sheet.png' if mute else 'cz_keys_v2_sheet.png'))
    if mute:
        small = Image.new('RGB', (cols * 180, 3 * 340), (25, 25, 25))
        for i, (im, t) in enumerate(tiles): small.paste(im.resize((180, 320)), ((i % cols) * 180, (i // cols) * 340 + 20))
        small.save(os.path.join(out, 'phone.png'))
    print('ok')
