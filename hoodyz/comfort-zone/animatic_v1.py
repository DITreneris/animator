"""Comfort Zone - animatic v1 (29 Nov), 340 frames (11.3 s). One state per frame, interpolated between keyframes, drawn by one
scene() - so the keys sheet (keys v3) is just this animatic sampled at the key times. Tomas's picks after the 2nd cold test (all a):
  1 the slippers: he steps OUT of them and leaves them on the line; the robot walks over, steps into them and wears them to the sofa
    (the cup toss is gone; the robot picks the cup up from the rug);
  2 the weather in order: the cloud comes first, the wind blows out of it, then the rain (thicker, shorter drops), then lightning;
  3 the medals: gold no. 2 bigger; the label reads IT WON x2;
  4 the end: at 9.3 s he sighs (eyes shut), at 9.8 s the hero face and the foot over the line again; the contrast frame shows the
    whole sign (or none of it).
Loop: her flash, then a tilted photo of frame 0 straightening into frame 0 (photographic loop; seam 0/255 on the last frame).
  python3 animatic_v1.py strips   -> cz_an_v1_4fps_1.png, _2.png, cz_an_v1_8fps.png (the jump-cut-prone 1.6-3.4 s and 5.7-7.0 s)
  python3 animatic_v1.py keys     -> cz_keys_v3_sheet.png"""
import os, sys, math, cairo, random
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import keys_v2 as K2, keys_v1 as K1, world_v3 as Wd
from world_v3 import F, CV, A, W, H, INK, hx, ell, fs, rr, txt, GL, HS, AS, HX, EX, AX, SOFA, SIGN, CAM0
from keys_v1 import TL, KP, FEET, slipper, cup, cat, bolt, soot, hoody_at, scr, SEAT_Y, sofa_back_only

NF = 340
def ss(t): t = max(0., min(1., t)); return t * t * (3 - 2 * t)
def seg(n, a, b): return max(0., min(1., (n - a) / float(b - a)))
def lerp(a, b, t): return a + (b - a) * t
def lerp3(p, q, t): return tuple(lerp(a, b, t) for a, b in zip(p, q))

CAMW, CAMH = K2.CAMW, K2.CAMH
CAMI = (1.72, 0, 410)                                                 # the island, close: he (at x 760) is wholly out of this frame, never cut
CAMR = (1.45, 330, 330)                                               # the robot at the line, stepping into the slippers
CAMF = (1.0, 48, -170)                                                # the medal's flight
CAMP = (1.7, 560, 230)                                                # the push-in on him
CAMC = (.95, 0, -255)                                                 # the contrast: the whole sign, the island, him
EX2 = K2.EX2
SL = ((612, GL + 6), (650, GL + 12))                                  # the slippers he leaves on the line (rug side)
PRIZE_ON = (SIGN[0] + 66, SIGN[1] + 68 + 50)

# ---------------- the camera: hold, then ease to the next (cuts are eases of 6 frames)
CAMS = [(0, CAM0), (30, CAM0), (51, CAMW), (56, CAMW), (62, CAMR), (88, CAMR), (94, CAMH), (104, CAMH), (110, CAMI), (152, CAMI),
        (158, CAMH), (186, CAMH), (190, CAMF), (202, CAMF), (206, CAMI), (226, CAMI), (230, CAMP), (247, CAMP), (253, CAMC), (339, CAMC)]
def cam(n):
    for (a, ca), (b, cb) in zip(CAMS, CAMS[1:]):
        if a <= n <= b: return lerp3(ca, cb, ss(seg(n, a, b)))
    return CAMS[-1][1]

# ---------------- the robot
def robot(c, n):
    seated = n >= 116
    if not seated:
        if n < 52: x, gy, kw = AX, GL, dict(eye='happy', look=(16, -10))
        elif n < 66: k = seg(n, 52, 66); x, gy, kw = lerp(AX, 600, k), GL, dict(eye='happy', walk=n * .6, look=(14, -8))
        elif n < 84: x, gy, kw = 600, GL, dict(eye='happy', look=(0, 18), arms=('down', 'down'))                       # looks down: steps in
        elif n < 92: x, gy, kw = 600, GL, dict(eye='happy', arms=('hold', 'hold'), look=(-8, 10))                       # picks up the cup
        else: k = seg(n, 102, 116); x, gy, kw = lerp(600, 290, k), GL, dict(eye='happy', walk=n * .6 if n >= 102 else None, arms=('hold', 'hold'))
        F.shadow(c, x, 44, gy); A.myai(c, x, gy, AS, **{k_: v for k_, v in kw.items() if v is not None}); Wd.medals(c, x, gy, AS, 1)
        if n >= 72:                                                    # wearing his slippers
            for q in (-1, 1): FEET['mode'] = 'slippers'; CV.shoe(c, x + q * 26 * AS, gy - 4, AS * 1.15, q, 1.1)
        if n >= 84: h = A.hand_at(x, gy, AS, 1, 'hold'); cup(c, h[0] + 6, h[1] - 6)
        return
    n2 = 2 if n >= 200 else 1
    glint = 1 - seg(n, 204, 216) if 200 <= n < 216 else 0
    talk = abs(math.sin((n - 140) * 1.1)) if 140 <= n < 156 else 0.
    arms = ('hold', 'wave') if 214 <= n < 300 and (n // 10) % 2 == 0 else ('hold', 'hold')
    eye = 'open' if 186 <= n < 206 else 'happy'
    look = (0, 16) if 200 <= n < 214 else ((16, -18) if 186 <= n < 200 else ((-10, -10) if 140 <= n < 160 else (16, -6)))
    cat_awake = 186 <= n < 214 or 258 <= n < 272
    K2.robot_seated(c, 290, n=n2, glint=glint, cat_on=n >= 122, cat_awake=cat_awake, cat_look=1, cupc=n < 214, eye=eye, arms=arms, talk=talk, look=look)
    for q in (-1, 1): FEET['mode'] = 'slippers'; CV.shoe(c, 290 + q * 34, SEAT_Y + 66, AS * 1.15, q, 1.1)        # his slippers under the plaid
    if 116 <= n < 122:                                                 # the cat jumps up
        k = seg(n, 116, 122); cat(c, lerp(SOFA[0] + 105, 238, k), lerp(GL - 128, SEAT_Y - 16, k) - 60 * math.sin(math.pi * k), .72)

# ---------------- Eva
def eva(c, n):
    if n < 104: x, ex, pose, gz = EX, 'evacalm', 'out2', -26
    elif n < 130: x, ex, pose, gz = lerp(EX, EX2, ss(seg(n, 104, 120))), 'charmed', 'out2', -26
    elif n < 186: x, ex, pose, gz = EX2, 'laugh' if n >= 138 else 'charmed', 'out2', 26 if n >= 136 else -26
    elif n < 214: x, ex, pose, gz = EX2, 'shock', 'out2', 26
    elif n < 236: K2.eva_selfie(c, EX2 + 10); hy = GL - 690 * HS
    elif n < 286: x, ex, pose, gz = EX2, 'amused', 'out2', 20
    else: x, ex, pose, gz = EX2 + 20 * ss(seg(n, 286, 296)), 'evacalm', 'out2', 26
    if 214 <= n < 236:
        if 218 <= n < 224: K2.phone_glow(c, EX2 + 10 - 30, GL - 690 * HS - 40, 1 - seg(n, 218, 224) * .5)
        return
    CV.eva2(c, x, GL, HS, ex, pose=pose, gaze=gz)

# ---------------- Hoody
def hoody(c, n):
    if n < 24 or n >= 296:                                             # frame 0's pose (slippers on, the foot over the line)
        c.push_group(); FEET['mode'] = 'slippers' if n < 24 else 'socks'; Wd.hoody0(c, 'point'); FEET['mode'] = 'slippers'; c.pop_group_to_source(); c.paint(); return
    if n < 88: x = lerp(690, 760, ss(seg(n, 30, 70))); hoody_at(c, x, 'hero', ('hip', 'pointfwd'), feet='socks', lean=.06, gaze=12); return
    if n < 150:
        arms = ('hip', 'pointfwd') if n < 96 else (('fanhi', 'fanlo') if n < 108 else ('rest', 'ease'))   # arms in once the camera is on the island (none reaches into that frame)
        hoody_at(c, 760, 'shock' if n >= 96 else 'hopeful', arms, feet='socks', lean=-.16 * ss(seg(n, 94, 100)), gaze=0); return
    if n < 172: hoody_at(c, lerp(760, 745, seg(n, 150, 160)), 'desperate', ('hip', 'pointfwd'), feet='socks', gaze=10); return
    if n < 186: hoody_at(c, 745, 'shock', ('fanhi', 'fanlo'), feet='socks', gaze=0); soot(c, 745, GL); return
    if n < 226: hoody_at(c, 760, 'shock', ('fanhi', 'hip') if n < 204 else ('rest', 'ease'), feet='socks', gaze=-30, lean=-.1 if n < 204 else 0); soot(c, 760, GL); return
    if n < 250: hoody_at(c, 760, 'deadpan', ('rest', 'ease'), feet='socks', gaze=0); soot(c, 760, GL); return
    x = lerp(760, 690, ss(seg(n, 250, 262)))
    expr = 'sheepish' if n < 280 else 'dismissive'                     # 9.3 s: the sigh
    hoody_at(c, x, expr, ('rest', 'ease'), feet='socks', gaze=-20 if n < 280 else 0)
    if n < 262: soot(c, x, GL)

# ---------------- weather: the cloud first, the wind out of it, then rain, then lightning
def weather(c, n, front=False):
    hx_ = 760 if n < 160 else (745 if n < 186 else (760 if n < 250 else lerp(760, 690, ss(seg(n, 250, 262)))))
    if n < 84 or n >= 296: return
    a = ss(seg(n, 84, 92)) * (1 - ss(seg(n, 286, 296)))
    cx, cy = hx_, GL - 600
    c.push_group()
    for bx, by, r in ((-70, 10, 46), (-20, -14, 60), (40, -6, 54), (86, 14, 40), (0, 24, 50)): ell(c, cx + bx, cy + by, r, r * .8); c.set_source_rgb(*hx('2a3354')); c.fill()
    for bx, by, r in ((-70, 10, 46), (-20, -14, 60), (40, -6, 54), (86, 14, 40)): ell(c, cx + bx, cy + by - 8, r * .8, r * .5); c.set_source_rgb(*hx('3b4670')); c.fill()
    if 92 <= n < 150:                                                  # the wind out of the cloud: debris streaming down past him
        r_ = random.Random(n // 2)
        for _ in range(12):
            px, py = cx + r_.uniform(-40, 240), cy + r_.uniform(60, 520); ang = r_.uniform(0, 6.28)
            c.move_to(px + 30, py - 10); c.line_to(px + 90, py - 26); c.set_source_rgba(.75, .88, 1, .5); c.set_line_width(3); c.stroke()
            c.save(); c.translate(px, py); c.rotate(ang)
            if r_.random() < .5: ell(c, 0, 0, 14, 7); fs(c, hx('d9a441'), 3)
            else: c.rectangle(-10, -8, 20, 16); fs(c, hx('f4efe6'), 3)
            c.restore()
    if n >= 120:                                                       # rain: thick, short drops
        r_ = random.Random(n // 2 + 7)
        for _ in range(30):
            rx, ry = cx + r_.uniform(-110, 110), cy + 50 + r_.uniform(0, 600)
            c.move_to(rx, ry); c.line_to(rx - 4, ry + 18); c.set_source_rgba(.72, .86, 1, .85); c.set_line_width(6); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    c.pop_group_to_source(); c.paint_with_alpha(a)
    if 172 <= n < 178:                                                 # the lightning: the sign's top, beside him
        g = cairo.RadialGradient(SIGN[0] + 30, SIGN[1] - 60, 10, SIGN[0] + 30, SIGN[1] - 60, 260); g.add_color_stop_rgba(0, 1, 1, .85, .45); g.add_color_stop_rgba(1, 1, 1, .85, 0)
        ell(c, SIGN[0] + 30, SIGN[1] - 60, 260, 260); c.set_source(g); c.fill(); bolt(c, cx + 40, cy + 60, SIGN[0] + 40, SIGN[1] - 68, seed=n)

# ---------------- the prize
def prize(c, n):
    if n < 174: return                                                 # on the sign (drawn by the sign until it is struck)
    if n < 200:
        u = ss(seg(n, 174, 200)); p0, p3 = (SIGN[0] + 40, SIGN[1] - 40), (290 + 40 * AS, SEAT_Y + 40 - 280 * AS + 160 * AS)
        p1, p2 = (SIGN[0] - 20, SIGN[1] - 300), (520, SIGN[1] - 340)
        x = (1 - u) ** 3 * p0[0] + 3 * (1 - u) ** 2 * u * p1[0] + 3 * (1 - u) * u * u * p2[0] + u ** 3 * p3[0]
        y = (1 - u) ** 3 * p0[1] + 3 * (1 - u) ** 2 * u * p1[1] + 3 * (1 - u) * u * u * p2[1] + u ** 3 * p3[1]
        Wd.prize(c, x, y - 70, k=.8)

def scene(n, bubbles=True, bar=True):
    S = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(S)
    z, wx, wy = cam(n); c.save(); c.scale(z, z); c.translate(-wx, -wy)
    seated = n >= 116
    glow = 1 + .35 * ss(seg(n, 116, 132)) + .1 * ss(seg(n, 200, 214))
    Wd.void(c); Wd.arrow(c)
    sway = math.sin(n * .5) * .12 * (1 - seg(n, 30, 60)) if n >= 12 else 0
    if n < 174:                                                        # the sign: lights running round; the prize sways, glints before the strike
        c.save(); Wd.sign(c, medal=False); c.restore()
        px, py = PRIZE_ON; c.save(); c.translate(px, py - 30); c.rotate(sway); c.translate(-px, -(py - 30)); Wd.prize(c, px, py, k=.62); c.restore()
        if 156 <= n < 172:
            mx, my = px, py + 74 * .62; g_ = 1 - abs(n - 164) / 8
            for a in range(8):
                t = a * math.pi / 4; c.move_to(mx + 36 * math.cos(t), my + 36 * math.sin(t)); c.line_to(mx + (40 + 26 * g_) * math.cos(t), my + (40 + 26 * g_) * math.sin(t)); c.set_source_rgba(1, .95, .6, .95); c.set_line_width(5); c.stroke()
    else: Wd.sign(c, medal=False)
    for i in range(18):                                                # the marquee bulbs run round (the sign's own bulbs are white)
        k_ = (i + n // 2) % 18; bx = SIGN[0] - 104 + 8 + (k_ % 9) * (208 - 16) / 8; by = SIGN[1] - 68 - 6 if k_ < 9 else SIGN[1] + 68 + 6
        if i % 6 == 0: ell(c, bx, by, 7, 7); c.set_source_rgb(1, .9, .4); c.fill()
    if 6 <= n < 12:                                                    # MAGIC flares (0.2 s)
        g = cairo.RadialGradient(SIGN[0], SIGN[1], 10, SIGN[0], SIGN[1], 170); g.add_color_stop_rgba(0, 1, .95, .6, .5 * (1 - abs(n - 9) / 3)); g.add_color_stop_rgba(1, 1, .9, .5, 0)
        ell(c, SIGN[0], SIGN[1], 170, 120); c.set_source(g); c.fill()
    Wd.island(c, glow); Wd.lamp(c, glow)
    if 22 <= n < 34:                                                   # the line ripples where his foot crosses it
        k_ = seg(n, 22, 34); c.save(); cx_, cy_, rx_, ry_ = Wd.ISL; c.translate(cx_, cy_); c.scale(1, ry_ / rx_)
        c.arc(0, 0, rx_ + 22, -.55 - .5 * k_, -.05 + .5 * k_); c.restore(); c.set_source_rgba(1, 1, .8, .8 * (1 - k_)); c.set_line_width(12); c.stroke()
    if not seated or n < 116: Wd.sofa(c)
    else: sofa_back_only(c)
    if n < 116: Wd.cat_asleep(c, SOFA[0] + 105, GL - 128)
    if n < 84: cup(c, HX - 120, GL - 4)
    if 24 <= n < 72:                                                   # the slippers he stepped out of, on the line
        for p in SL: slipper(c, *p)
    if bubbles and n < 52: K1.chalk_line(c)
    eva(c, n)
    on_bridge = False
    robot(c, n)
    hoody(c, n)
    weather(c, n)
    prize(c, n)
    c.restore()
    if 30 <= n < 52 and bubbles: pass
    if bubbles:
        if 140 <= n < 162:
            tip = scr(cam(n), (290 + 92 * AS + TL.GAP, SEAT_Y + 40 - 288 * AS))
            TL.bubble(c, ['COMFY!'], n - 140, tip, cy=760, cx=640, size=60, bend=.1)
        if 228 <= n < 250:
            tip = scr(cam(n), K1.head_side(760))
            TL.bubble(c, ['...magic.'], n - 228, tip, cy=640, cx=250, size=54, bend=.05)
    label = 'IT WON x2' if 204 <= n < 306 else None
    pop = math.sin(math.pi * seg(n, 204, 216)) if 204 <= n < 216 else 0
    g = cairo.RadialGradient(540, 900, 520, 540, 900, 1250); g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, .05, .5)
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    if bar:
        if label and pop: KP.capsule_pop(c, label, 1 + .35 * pop)
        elif label: F.topbar(c, label)
        else: F.topbar(c, ' '); c.rectangle(748, 236, 178, 96); c.rectangle(926, 248, 13, 72); c.set_source_rgb(1, 1, 1); c.fill()
    return S

_BASE = {}
def draw(n, bubbles=True):
    if n == NF - 1: return draw(0, bubbles)
    if n < 306: return scene(n, bubbles)
    if 'b' not in _BASE: _BASE['b'] = scene(0, True, bar=False)        # her photo = frame 0 (with the chalked motto)
    S = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(S)
    if n < 309:                                                         # the flash (3 frames to white, no held white)
        S = scene(305, bubbles); c = cairo.Context(S); c.rectangle(0, 0, W, H); c.set_source_rgba(1, 1, 1, seg(n, 305, 309)); c.fill(); return S
    c.set_source_rgb(*hx('efe6d6')); c.paint()
    k = ss(seg(n, 312, NF - 3)); sc = lerp(.86, 1, k); a = lerp(-.045, 0, k)
    c.save(); c.translate(540, 960 + lerp(30, 0, k)); c.rotate(a); c.scale(sc, sc); c.translate(-540, -960)
    c.rectangle(-22, -14, W + 60, H + 60); c.set_source_rgba(0, 0, 0, .18); c.fill()
    c.rectangle(-34, -34, W + 68, H + 68); c.set_source_rgb(1, 1, 1); c.fill()
    c.set_source_surface(_BASE['b'], 0, 0); c.paint(); c.restore()
    c.rectangle(0, 0, W, H); c.set_source_rgba(1, 1, 1, 1 - seg(n, 309, 316)); c.fill()
    F.topbar(c, ' '); c.rectangle(748, 236, 178, 96); c.rectangle(926, 248, 13, 72); c.set_source_rgb(1, 1, 1); c.fill()
    return S

KEYS = [0, 48, 76, 98, 130, 146, 164, 175, 192, 208, 220, 238, 266, 284, 300, 322]

if __name__ == '__main__':
    from PIL import Image, ImageDraw
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'strips'
    def img(S, w): return Image.frombuffer('RGBA', (W, H), bytes(S.get_data()), 'raw', 'BGRA', 0, 1).convert('RGB').resize((w, int(w * H / W)))
    def grid(frames, path, cols, tw, mute=False):
        th = int(tw * H / W); out = Image.new('RGB', (cols * tw, ((len(frames) + cols - 1) // cols) * (th + 22)), (25, 25, 25)); d = ImageDraw.Draw(out)
        for i, f in enumerate(frames):
            x, y = (i % cols) * tw, (i // cols) * (th + 22); out.paste(img(draw(f, not mute), tw), (x, y + 22)); d.text((x + 4, y + 5), '%d  %.2fs' % (i + 1, f / 30), fill=(255, 255, 0))
        out.save(path)
    if cmd == 'strips':
        fr = list(range(0, NF, 8))
        grid(fr[:22], os.path.join(HERE, 'cz_an_v1_4fps_1.png'), 11, 196); grid(fr[22:], os.path.join(HERE, 'cz_an_v1_4fps_2.png'), 11, 196)
        grid(list(range(44, 104, 4)) + list(range(168, 212, 4)), os.path.join(HERE, 'cz_an_v1_8fps.png'), 13, 166)
    elif cmd == 'keys': grid(KEYS, os.path.join(HERE, 'cz_keys_v3_sheet.png'), 8, 270)
    elif cmd == 'mute':
        out = sys.argv[2]; fr = list(range(0, NF, 8))
        grid(fr[:22], os.path.join(out, 'sheet_1.png'), 11, 196, True); grid(fr[22:], os.path.join(out, 'sheet_2.png'), 11, 196, True)
        grid(list(range(44, 104, 4)) + list(range(168, 212, 4)), os.path.join(out, 'detail.png'), 13, 166, True)
    print('ok')
