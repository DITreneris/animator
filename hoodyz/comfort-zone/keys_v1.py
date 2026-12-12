"""Comfort Zone - key poses v1 (29 Nov), from the shot list v2 in the concept doc (11.3 s, 340 frames).
World and frame 0 from world_v2 (unchanged look); this file adds the props and poses the story needs: slippers (his feet in
frame 0 are slippers now), the cup, the robot seated under the plaid with the cat on its lap, Eva leaning in for the selfie,
wind, the rain cloud, the lightning, soot, the medal's flight, the push-in.
  python3 keys_v1.py          -> cz_key_v1_NN.png and cz_keys_v1_sheet.png (with bubbles)
  python3 keys_v1.py mute DIR -> the same keys without bubbles, neutral names, for the cold test"""
import os, sys, math, cairo, random
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import world_v2 as Wd
from world_v2 import F, F5, CV, A, big_medal, W, H, INK, hx, ell, fs, rr, txt, GL, HS, AS, HX, EX, AX, LAMP, SOFA, SIGN, CAM0
import keyposes as KP
from keyposes import TL

# ---------------- feet: slippers, socks or shoes (the rig's shoe() is swapped while a pose is drawn)
FEET = {'mode': 'slippers'}
_shoe = CV.shoe
def shoe(c, x, y, s, q, k=1.2, toe=0.0):
    m = FEET['mode']
    if m == 'shoes': return _shoe(c, x, y, s, q, k, toe)
    c.save(); c.translate(x, y); c.rotate(toe); c.scale(q * s * k, s * k)
    if m == 'slippers':                                                  # a plush slipper: fat, rounded, a fluffy cuff
        c.move_to(-30, 8); c.curve_to(-32, -16, -4, -24, 14, -16); c.curve_to(34, -10, 46, -2, 44, 10); c.line_to(-30, 10); c.close_path(); fs(c, hx('d98c5f'), 5)
        for i in range(5): ell(c, -18 + i * 9, -16 + abs(i - 2) * 2, 8, 6); c.set_source_rgb(*hx('f6e3cf')); c.fill()
    else:                                                                # a sock: grey wool, wet
        c.move_to(-24, 6); c.curve_to(-26, -14, -4, -16, 10, -10); c.curve_to(26, -6, 36, 0, 36, 8); c.line_to(-24, 8); c.close_path(); fs(c, hx('c9ccd6'), 5)
        c.move_to(-8, -12); c.line_to(-8, 6); c.set_source_rgb(*hx('9aa0b0')); c.set_line_width(4); c.stroke()
    c.restore()
CV.shoe = shoe

def slipper(c, x, y, rot=0., s=HS):
    FEET['mode'] = 'slippers'; shoe(c, x, y, s, 1, 1.1, rot)

def cup(c, x, y, rot=0., steam=True):
    c.save(); c.translate(x, y); c.rotate(rot)
    rr(c, -16, -22, 32, 32, 8); fs(c, hx('f4efe6'), 6); c.arc(18, -6, 9, -1.2, 1.2); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
    if steam:
        for k in (-1, 1): c.move_to(k * 6, -30); c.curve_to(k * 6 - 6, -42, k * 6 + 6, -50, k * 6, -62); c.set_source_rgba(1, 1, 1, .7); c.set_line_width(4); c.stroke()
    c.restore()

def cat(c, x, y, s=.62, awake=False, look=1):
    """The cat as a loaf; awake: head up, eyes open, looking `look` (+1 right, -1 left)."""
    c.save(); c.translate(x, y); c.scale(s, s)
    TAB, TAB_D = hx('e8a04a'), hx('b56f22')
    c.move_to(-88, -30); c.curve_to(-130, -20, -120, 6, -60, 2); c.set_source_rgb(*INK); c.set_line_width(24); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke_preserve(); c.set_source_rgb(*TAB); c.set_line_width(13); c.stroke()
    ell(c, 0, -34, 92, 40); fs(c, TAB, 8)
    for i in range(4): c.arc(-46 + i * 30, -52, 20, math.pi * 1.2, math.pi * 1.8); c.set_source_rgb(*TAB_D); c.set_line_width(7); c.stroke()
    hy_ = -44 - (34 if awake else 0)
    ell(c, 74, hy_, 44, 38); fs(c, TAB, 8)
    for q in (-1, 1): c.move_to(74 + q * 34, hy_ - 22); c.line_to(74 + q * 26, hy_ - 60); c.line_to(74 + q * 6, hy_ - 34); c.close_path(); fs(c, TAB, 7)
    for q in (-1, 1):
        if awake: ell(c, 74 + q * 16 + look * 4, hy_ + 2, 7, 9); c.set_source_rgb(*INK); c.fill()
        else: c.arc(74 + q * 16, hy_ + 2, 9, .2, math.pi - .2); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    c.restore()

# ---------------- the robot seated on the sofa under the plaid
SEAT_Y = GL - 118
def robot_seated(c, x, cat_on=True, cat_awake=False, cat_look=1, cupc=True, eye='happy', arms=('hold', 'hold'), medals=1, talk=0.0, look=(10, -6)):
    gy = SEAT_Y + 40
    A.myai(c, x, gy, AS, eye=eye, arms=arms, look=look, talk=talk)
    big_medal(c, x, gy, AS, k=1.5)
    if medals > 1:
        c.save(); c.translate(26, 14); big_medal(c, x, gy, AS, k=1.5); c.restore()
    x0, x1 = SOFA
    rr(c, x0 + 18, GL - 130, x1 - x0 - 36, 92, 30); c.save(); c.rectangle(x - 120, GL - 140, 240, 120); c.clip(); c.set_source_rgb(*hx('93b081')); c.fill(); c.restore()
    c.save(); c.translate(x - 96, SEAT_Y - 34); rr(c, 0, 0, 192, 92, 22); fs(c, hx('c23b33'), 7)              # the plaid over its lap
    c.save(); rr(c, 0, 0, 192, 92, 22); c.clip()
    for k in range(1, 7): c.rectangle(k * 30 - 4, 0, 8, 92)
    for k in range(1, 4): c.rectangle(0, k * 24 - 4, 192, 7)
    c.set_source_rgba(1, .92, .8, .55); c.fill(); c.restore(); c.restore()
    if cat_on: cat(c, x + 6, SEAT_Y - 22, .6, awake=cat_awake, look=cat_look)
    if cupc:
        h = A.hand_at(x, gy, AS, 1, arms[1]); cup(c, h[0] + 6, h[1] - 6)

def sofa_back_only(c):
    """The sofa as world_v2 draws it, with the plaid gone (it is on the robot's lap)."""
    x0, x1 = SOFA; w = x1 - x0; top = GL - 250
    rr(c, x0, top, w, 190, 46); fs(c, hx('7f9b6e'), 8); rr(c, x0 + 18, GL - 130, w - 36, 92, 30); fs(c, hx('93b081'), 8)
    for xx in (x0 - 16, x1 - 50): rr(c, xx, GL - 190, 66, 156, 30); fs(c, hx('6c8a5c'), 8)
    for xx in (x0 + 20, x1 - 36): c.rectangle(xx, GL - 36, 16, 34); c.set_source_rgb(*INK); c.fill()

# ---------------- weather
def wind(c, x, y, k=1.0):
    for i, (dx, dy, L) in enumerate(((60, -380, 120), (110, -300, 150), (40, -220, 110), (130, -140, 140))):
        c.move_to(x + dx + 140, y + dy); c.curve_to(x + dx + 80, y + dy - 14, x + dx + 30, y + dy + 10, x + dx + 140 - L, y + dy - 6)
        c.set_source_rgba(.75, .88, 1, .7 * k); c.set_line_width(5); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()

def cloud(c, x, y, rain=1.0, seed=3):
    for bx, by, r in ((-70, 10, 46), (-20, -14, 60), (40, -6, 54), (86, 14, 40), (0, 24, 50)): ell(c, x + bx, y + by, r, r * .8); c.set_source_rgb(*hx('2a3354')); c.fill()
    for bx, by, r in ((-70, 10, 46), (-20, -14, 60), (40, -6, 54), (86, 14, 40)): ell(c, x + bx, y + by - 8, r * .8, r * .5); c.set_source_rgb(*hx('3b4670')); c.fill()
    r_ = random.Random(seed)
    for _ in range(int(26 * rain)):
        rx, ry = x + r_.uniform(-110, 110), y + 50 + r_.uniform(0, 330)
        c.move_to(rx, ry); c.line_to(rx - 6, ry + 26); c.set_source_rgba(.7, .85, 1, .8); c.set_line_width(4); c.stroke()

def bolt(c, x0, y0, x1, y1, seed=2):
    r_ = random.Random(seed); pts = [(x0, y0)]
    for k in range(1, 7): t = k / 7; pts.append((x0 + (x1 - x0) * t + r_.uniform(-34, 34), y0 + (y1 - y0) * t))
    pts.append((x1, y1))
    for w_, col in ((26, (1, 1, .7, .35)), (12, (1, 1, .85, 1)), (5, (1, 1, 1, 1))):
        c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.set_source_rgba(*col); c.set_line_width(w_); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()

def soot(c, x, gy):
    """Soot on his face and hoodie, his hair frizzed, a curl of smoke (drawn over the rig)."""
    hy = gy - 300 * HS - 326 * HS
    for dx, dy, r in ((-40, 10, 26), (34, 30, 22), (0, 60, 18), (-60, 150, 30), (50, 190, 26)):
        ell(c, x + dx * HS, hy + dy * HS, r * HS, r * HS * .7); c.set_source_rgba(.08, .06, .08, .45); c.fill()
    for a in range(-6, 7):
        t = a * .26; c.move_to(x + 120 * HS * math.sin(t), hy - 120 * HS * math.cos(t) - 20 * HS); c.line_to(x + 175 * HS * math.sin(t), hy - 175 * HS * math.cos(t) - 20 * HS)
        c.set_source_rgb(*hx('3a2418')); c.set_line_width(9 * HS); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    for k in range(3):
        c.move_to(x + (20 + k * 30) * HS, hy - 140 * HS); c.curve_to(x + (0 + k * 30) * HS, hy - 200 * HS, x + (50 + k * 30) * HS, hy - 230 * HS, x + (26 + k * 30) * HS, hy - 290 * HS)
        c.set_source_rgba(.75, .75, .8, .6); c.set_line_width(8 * HS); c.stroke()

# ---------------- Hoody's poses for the keys
def hoody_at(c, x, expr, arms, feet='slippers', lean=0., step=None, crouch=0.0, gaze=14, rock=None):
    FEET['mode'] = feet
    F.shadow(c, x - 10, 60, GL)
    c.save(); c.translate(x, GL); c.rotate(lean); c.translate(-x, -GL)
    out = CV.hoody2(c, x, GL, HS, expr, 'light', gaze=gaze, arms=arms, step=step, crouch=crouch, rock=rock)
    c.restore(); FEET['mode'] = 'slippers'; return out

def world_bg(c, plaid_on_back=True, glow=1.0, medal_on_sign=True):
    Wd.void(c); Wd.arrow(c); Wd.sign(c, medal=medal_on_sign)
    Wd.island(c, glow); Wd.lamp(c, glow)
    if plaid_on_back: Wd.sofa(c)
    else: sofa_back_only(c)

def finish(S, c, bubble=None, label=None, k_pop=0.0):
    if bubble: TL.bubble(c, *bubble[0], **bubble[1])
    g = cairo.RadialGradient(540, 900, 520, 540, 900, 1250); g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, .05, .5)
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    if label and k_pop: KP.capsule_pop(c, label, 1 + .35 * k_pop)
    elif label: F.topbar(c, label)
    else: F.topbar(c, ' '); c.rectangle(748, 236, 178, 96); c.rectangle(926, 248, 13, 72); c.set_source_rgb(1, 1, 1); c.fill()
    return S

def frame(cam):
    S = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(S); z, wx, wy = cam
    c.save(); c.scale(z, z); c.translate(-wx, -wy); return S, c
def scr(cam, p): z, wx, wy = cam; return ((p[0] - wx) * z, (p[1] - wy) * z)

CAMW = (.92, -25, -310)                                                 # the wide: ground line at y 1435, the cast big, the sign's text inside x 960
CAMS = CAMW
CAMH = (1.25, 380, 140)                                                 # on Hoody and the sign (the island's edge at the left)
CAMI = (1.05, -90, -110)                                                 # on the island (Hoody small at the right edge)

def chalk_line(c, k=1.0):
    """His motto completes the floor's diagram label: LEAVE YOUR chalked above COMFORT ZONE, same hand, same angle (world space),
    while he says it (0-1.6 s). Not a bubble: in frame 0 no tail can reach his face without crossing him."""
    c.save(); c.translate(660, GL + 92); c.rotate(-.06); txt(c, 'LEAVE YOUR', 0, 0, 36, (1, .85, .45), lw=0); c.restore()
    c.save(); c.translate(812, GL + 128); c.rotate(-.06); txt(c, '!', 0, 0, 36, (1, .85, .45), lw=0); c.restore()

def caption(c, lines, y=1390):
    """The motivational poster's caption: his motto as big white type in the empty void below him (not a bubble: nowhere
    in frame 0 can a tail reach his face without crossing him)."""
    for i, ln in enumerate(lines):
        yy = y + i * 78
        txt(c, ln, 540 + 4, yy + 5, 70, (0, 0, .05), lw=0); txt(c, ln, 540, yy, 70, (1, .97, .88), lw=0)
def head_side(x, gy=GL, q=-1): return (x + q * (150 * HS + TL.GAP), gy - 300 * HS - 326 * HS + 40 * HS)

# ---------------- the keys
def k01(bubbles=True):                                                  # 0.0 s: frame 0 (slippers on his feet)
    S, c = frame(CAM0)
    world_bg(c); Wd.cat_asleep(c, SOFA[0] + 105, GL - 128)
    CV.eva2(c, EX, GL, HS, 'evacalm', pose='out2', gaze=-26); A.myai(c, AX, GL, AS, eye='happy', look=(16, -10)); big_medal(c, AX, GL, AS, k=1.5)
    cup(c, HX - 120, GL - 4, steam=True)
    if bubbles: chalk_line(c)
    Wd.hoody0(c, 'point')
    c.restore()
    return finish(S, c)

def k02(bubbles=True):                                                  # 1.6 s: wide - he is out, the island revealed, Eva films
    S, c = frame(CAMW)
    world_bg(c); Wd.cat_asleep(c, SOFA[0] + 105, GL - 128)
    CV.eva2(c, EX, GL, HS, 'evacalm', pose='out2', gaze=-26); A.myai(c, AX, GL, AS, eye='happy', look=(16, -10)); big_medal(c, AX, GL, AS, k=1.5)
    cup(c, HX - 120, GL - 4)
    hoody_at(c, 690, 'hero', ('hip', 'pointfwd'), lean=.06)
    c.restore(); return finish(S, c)

def k03(bubbles=True):                                                  # 2.0 s: kicks the slippers back, the cup over his shoulder; the robot catches it
    S, c = frame((1.25, 240, 140))
    world_bg(c); Wd.cat_asleep(c, SOFA[0] + 105, GL - 128)
    CV.eva2(c, EX, GL, HS, 'evacalm', pose='out2', gaze=-26)
    A.myai(c, AX + 20, GL, AS, eye='open', arms=('up', 'up'), look=(10, -20)); big_medal(c, AX + 20, GL, AS, k=1.5)
    h = A.hand_at(AX + 20, GL, AS, 1, 'up'); cup(c, h[0] - 10, h[1] - 40, rot=.6, steam=False)
    slipper(c, 520, GL - 150, rot=-.9); slipper(c, 470, GL - 70, rot=.5)
    for k in range(3): c.move_to(560 - k * 30, GL - 150 + k * 40); c.line_to(600 - k * 30, GL - 130 + k * 40); c.set_source_rgba(1, 1, 1, .6); c.set_line_width(4); c.stroke()
    hoody_at(c, 720, 'smug', ('hi', 'hip'), feet='socks', lean=.1, step=(720 - 120 * HS, GL - 120 * HS))
    c.restore(); return finish(S, c)

def k04(bubbles=True):                                                  # 3.0 s: wind; he leans into it in his socks
    S, c = frame(CAMH)
    world_bg(c); Wd.cat_asleep(c, SOFA[0] + 105, GL - 128)
    CV.eva2(c, EX, GL, HS, 'evacalm', pose='out2', gaze=-26)
    A.myai(c, 300, GL, AS, eye='happy', arms=('hold', 'hold'), look=(-6, 10)); big_medal(c, 300, GL, AS, k=1.5)
    h = A.hand_at(300, GL, AS, 1, 'hold'); cup(c, h[0] + 6, h[1] - 6)
    slipper(c, 230, GL + 4); slipper(c, 268, GL + 8)
    hoody_at(c, 740, 'shock', ('fanhi', 'fanlo'), feet='socks', lean=-.16, gaze=0)
    wind(c, 800, GL)
    c.restore(); return finish(S, c)

def k05(bubbles=True):                                                  # 4.0 s: the robot sits under the plaid with the cup; the cat on its lap; the lamp warmer
    S, c = frame(CAMI)
    world_bg(c, plaid_on_back=False, glow=1.35)
    robot_seated(c, 290, cat_on=True)
    slipper(c, 380, GL + 6); slipper(c, 416, GL + 10)
    CV.eva2(c, EX, GL, HS, 'evacalm', pose='out2', gaze=-26)
    c.restore(); return finish(S, c)

def k06(bubbles=True):                                                  # 4.8 s: Eva turns her phone to the robot; "Comfy!"; a cloud over him
    S, c = frame(CAMW)
    world_bg(c, plaid_on_back=False, glow=1.35)
    robot_seated(c, 290, cat_on=True, talk=1.0)
    slipper(c, 380, GL + 6); slipper(c, 416, GL + 10)
    CV.eva2(c, EX + 10, GL, HS, 'laugh', pose='out2', gaze=26)
    hoody_at(c, 840, 'calm', ('rest', 'ease'), feet='socks', gaze=-10); cloud(c, 840, GL - 560, rain=.6)
    c.restore()
    return finish(S, c, ((['COMFY!'], 30, scr(CAMW, (290 - 92 * AS - TL.GAP, SEAT_Y + 40 - 288 * AS))), dict(cy=880, cx=430, size=56, bend=-.1)) if bubbles else None)

def k07(bubbles=True):                                                  # 5.5 s: at the sign; the medal glints; he reaches for it
    S, c = frame(CAMH)
    world_bg(c, plaid_on_back=False, glow=1.35)
    robot_seated(c, 290, cat_on=True)
    CV.eva2(c, EX + 10, GL, HS, 'laugh', pose='out2', gaze=26)
    mx, my = SIGN[0] + 66, SIGN[1] + 68 + 50
    for a in range(8): t = a * math.pi / 4; c.move_to(mx + 46 * math.cos(t), my + 46 * math.sin(t)); c.line_to(mx + 74 * math.cos(t), my + 74 * math.sin(t)); c.set_source_rgba(1, .95, .6, .9); c.set_line_width(5); c.stroke()
    hoody_at(c, 745, 'hopeful', ('hip', 'pointfwd'), feet='socks', gaze=10); cloud(c, 745, GL - 600, rain=1)
    c.restore(); return finish(S, c)

def k08(bubbles=True):                                                  # 5.9 s: the lightning strikes the sign's top beside him; the medal flies off
    S, c = frame(CAMH)
    world_bg(c, plaid_on_back=False, glow=1.35, medal_on_sign=False)
    robot_seated(c, 290, cat_on=True, cat_awake=True)
    CV.eva2(c, EX + 10, GL, HS, 'shock', pose='out2', gaze=26)
    hoody_at(c, 745, 'shock', ('fanhi', 'fanlo'), feet='socks', gaze=0); soot(c, 745, GL)
    cloud(c, 760, GL - 600, rain=1); bolt(c, 790, GL - 540, SIGN[0] + 40, SIGN[1] - 68)
    F5.pole_medal(c, SIGN[0] - 40, SIGN[1] - 120, k=.62)
    for k in range(4): c.move_to(SIGN[0] - 10 + k * 8, SIGN[1] - 90 - k * 10); c.line_to(SIGN[0] + 20 + k * 14, SIGN[1] - 70 - k * 4); c.set_source_rgba(1, 1, .8, .8); c.set_line_width(4); c.stroke()
    g = cairo.RadialGradient(850, GL - 420, 20, 850, GL - 420, 420); g.add_color_stop_rgba(0, 1, 1, .85, .55); g.add_color_stop_rgba(1, 1, 1, .85, 0)
    ell(c, 850, GL - 420, 420, 420); c.set_source(g); c.fill()
    c.restore()
    return finish(S, c)

def k09(bubbles=True):                                                  # 7.0 s: THE iconic frame - Eva leans in for the selfie; two medals; IT WON
    S, c = frame(CAMW)
    world_bg(c, plaid_on_back=False, glow=1.45, medal_on_sign=False)
    robot_seated(c, 330, cat_on=True, medals=2, arms=('hold', 'wave'), cupc=False, look=(-8, -10))
    slipper(c, 420, GL + 6); slipper(c, 456, GL + 10)
    c.save(); c.translate(EX + 40, GL); c.rotate(.1); c.translate(-(EX + 40), -GL)
    CV.eva2(c, EX + 40, GL, HS, 'laugh', pose='selfie', gaze=-10, flash=.9); c.restore()
    hoody_at(c, 760, 'deadpan', ('rest', 'ease'), feet='socks', gaze=-20); soot(c, 760, GL); cloud(c, 760, GL - 560, rain=1)
    c.restore()
    return finish(S, c, label='IT WON')

def k10(bubbles=True):                                                  # 7.8 s: push-in on him; "...magic."
    cam = (1.7, 640, 230)
    S, c = frame(cam)
    world_bg(c, plaid_on_back=False, glow=1.45, medal_on_sign=False)
    hoody_at(c, 840, 'deadpan', ('rest', 'ease'), feet='socks', gaze=0); soot(c, 840, GL); cloud(c, 840, GL - 560, rain=1, seed=5)
    c.restore()
    return finish(S, c, ((['...magic.'], 30, scr(cam, head_side(840))), dict(cy=660, cx=330, size=50, bend=.05)) if bubbles else None, label='IT WON')

def k11(bubbles=True):                                                  # 8.8 s: back at the line, wet; no room; the cat glances at him
    S, c = frame(CAMW)
    world_bg(c, plaid_on_back=False, glow=1.45, medal_on_sign=False)
    robot_seated(c, 290, cat_on=True, cat_awake=True, cat_look=1, medals=2, arms=('hold', 'wave'), cupc=False, look=(16, -6))
    slipper(c, 380, GL + 6); slipper(c, 416, GL + 10)
    CV.eva2(c, EX + 30, GL, HS, 'amused', pose='out2', gaze=20)
    hoody_at(c, 700, 'sheepish', ('rest', 'ease'), feet='socks', gaze=-20); cloud(c, 700, GL - 560, rain=.5)
    c.restore(); return finish(S, c, label='IT WON')

def k12(bubbles=True):                                                  # 9.8 s: Eva raises the phone at him; the hero face again, the foot up
    S, c = frame(CAMW)
    world_bg(c, plaid_on_back=False, glow=1.45, medal_on_sign=False)
    robot_seated(c, 290, cat_on=True, medals=2, cupc=False)
    slipper(c, 380, GL + 6); slipper(c, 416, GL + 10)
    CV.eva2(c, EX + 30, GL, HS, 'evacalm', pose='out2', gaze=26)
    c.push_group(); FEET['mode'] = 'socks'; Wd.hoody0(c, 'point'); FEET['mode'] = 'slippers'; c.pop_group_to_source(); c.paint()
    c.restore(); return finish(S, c, label='IT WON')

KEYS = [(k01, 0.0), (k02, 1.6), (k03, 2.0), (k04, 3.0), (k05, 4.0), (k06, 4.8), (k07, 5.5), (k08, 5.9), (k09, 7.0), (k10, 7.8), (k11, 8.8), (k12, 9.8)]

if __name__ == '__main__':
    from PIL import Image, ImageDraw
    mute = len(sys.argv) > 1 and sys.argv[1] == 'mute'
    out = sys.argv[2] if mute else HERE
    tiles = []
    for i, (fn, t) in enumerate(KEYS):
        S = fn(bubbles=not mute)
        im = Image.frombuffer('RGBA', (W, H), bytes(S.get_data()), 'raw', 'BGRA', 0, 1).convert('RGB')
        if not mute: im.save(os.path.join(HERE, f'cz_key_v1_{i + 1:02d}.png'))
        tiles.append((im, t))
    tw = 360; th = 640
    sheet = Image.new('RGB', (6 * tw, 2 * (th + 24)), (25, 25, 25)); d = ImageDraw.Draw(sheet)
    for i, (im, t) in enumerate(tiles):
        x, y = (i % 6) * tw, (i // 6) * (th + 24); sheet.paste(im.resize((tw, th)), (x, y + 24)); d.text((x + 4, y + 6), f'{i + 1}   {t:.1f} s', fill=(255, 255, 0))
    sheet.save(os.path.join(out, 'sheet.png' if mute else 'cz_keys_v1_sheet.png'))
    if mute:
        small = Image.new('RGB', (6 * 180, 2 * 340), (25, 25, 25))
        for i, (im, t) in enumerate(tiles): small.paste(im.resize((180, 320)), ((i % 6) * 180, (i // 6) * 340 + 20))
        small.save(os.path.join(out, 'phone.png'))
    print('ok')
