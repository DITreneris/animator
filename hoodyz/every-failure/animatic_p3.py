"""Every Failure - premise v3 animatic (28 Nov), 16 s = 480 frames, drawn from the approved keys (keyposes_v11) and frame 0 (frame0_v8).
Stills only for now (strips and sheets); no render until Tomas says "renderink". The last frame is frame0_v8.draw() exactly (the loop),
reached under her last photo's flash. Bar: plain, the ITS WIN capsule pops while IT wins.
  python3 animatic_p3.py sheet  -> ap3_sheet_1.png, ap3_sheet_2.png (4 fps)   |   strip A B -> ap3_strip.png (8 fps, frames A..B)"""
import os, sys, math, cairo
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import frame0 as F, frame0_v4 as F4, frame0_v5 as F5, frame0_v8 as F8, cast_v5 as CV, collapse as CO, keyposes as KP
import keyposes_v11 as K11
from pit_v1 import FAILS, REJ, DECKS
from keyposes import A, TL, slab
from keyposes_v6 import big_medal
from frame0 import W, H, GL, INK, WHITE, hx, ell, fs, txt, rock

NF = 480
DY, PC, SK = F8.DY, F8.PC, K11.SK
HS7, AS7 = F8.HS7, F8.AS7
HX, AX, EX, SX = K11.HX, K11.AX, K11.EX, K11.SX
STEP_GY, DECK = K11.STEP_GY, K11.DECK
TOP_STEP = (188, F8.STEPS[2][2])

def ss(t): t = max(0., min(1., t)); return t * t * (3 - 2 * t)
def seg(n, a, b): return max(0., min(1., (n - a) / float(b - a)))
def lerp(a, b, t): return a + (b - a) * t
def P(x, y): return (PC + (x - PC) * SK, GL + (y - GL) * SK)          # stone coords (v8) -> set coords

# ---------------- the stones: (word, kind, land frame, throw frame); positions from the v8 bridge
SM = {w: (x, y, s_) for w, x, y, s_ in CO.SM}
STONES = [('OOPS', 'sm', 60, 52), ('NOPE', 'sm', 60, 52), ('REJECTED', 'rej', 76, 66), ('NO', 'sm', 90, 82), ('LATE', 'sm', 90, 82),
          ('LOST', 'deck0', 104, 96), ('FIRED', 'deck1', 122, 114)]
FAIL_THROW, FAIL_LAND = 36, 48
BROKE_THROW, BROKE_LAND = 106, 112                                     # thrown short: it lands on his own ledge
BROKE_SPOT = (262, GL - 18)

def stone_draw(c, w, kind, dx=0, dy=0, rot=0):
    if kind == 'sm': x, y, s_ = SM[w]; rock(c, x + dx, y + dy, s_, w, rot=(x % 7 - 3) * .06 + rot)
    elif kind == 'rej': w_, x, y, sx, sy, r = REJ; CO.shade_slab(c, x + dx, y + dy, sx, sy, w_, r + rot)
    else:
        d = DECKS[0 if kind == 'deck0' else 1]; CO.shade_slab(c, d[1] + dx, d[2] + dy, d[3], d[4], 'LOST' if kind == 'deck0' else d[0], d[5] + rot)

def stone_target(w, kind):
    if kind == 'sm': return SM[w][:2]
    if kind == 'rej': return REJ[1:3]
    d = DECKS[0 if kind == 'deck0' else 1]; return d[1:3]

def bridge(c, n):
    """The bridge in v8 stone coordinates (call under the SK transform). Before 366 everything stands; after, the collapse."""
    t = (n - 366) / 30.0                                                 # seconds since his landing
    fall = lambda t0: .5 * 4200 * max(0., t - t0) ** 2
    fx = FAILS
    if n >= FAIL_LAND:
        frot = .55 * ss(seg(n, 370, 380)) + .8 * ss(seg(n, 380, 392)); fd = 8 * ss(seg(n, 366, 372)) + 30 * ss(seg(n, 378, 384)) + fall(.42)
        dy0 = (1 - ss(seg(n, FAIL_LAND, FAIL_LAND + 3))) * -14 if n < FAIL_LAND + 6 else 0
        CO.shade_slab(c, fx[1] + 10 * ss(seg(n, 378, 390)), fx[2] + fd + dy0, fx[3], fx[4], fx[0], fx[5] + frot)
        if n < 378: CO.wall_cracks(c, fx[1], fx[2], fx[3], fx[4])
    if n >= 378:                                                         # intact, the shelf is part of the wall (frame 0 has it so)
        d = fall(.4); c.save(); c.translate(694, GL + 326 + d); c.rotate(.6 + (n - 378) * .2); c.translate(-680, -GL - 326)
        c.move_to(*CO.LEDGE[0]); [c.line_to(*p) for p in CO.LEDGE[1:]]; c.close_path(); fs(c, hx('8f6338'), 5); c.restore()
    if 366 <= n < 380: CO.crack(c, ss(seg(n, 368, 378)) * .45)
    for i, (w, kind, land, _) in enumerate(STONES):
        if n < land: continue
        bounce = -10 * abs(math.sin(math.pi * (n - land) / 3)) * (1 - (n - land) / 6) if n - land < 6 else 0
        d = fall(.48 + i * .03); rot = (.012 * d) * (1 if i % 2 else -1)
        stone_draw(c, w, kind, dx=(i % 3 - 1) * d * .08, dy=bounce + d + 4 * ss(seg(n, 366, 372)), rot=rot)
    if 378 <= n < 420: CO.dust(c, 570, GL + 150, t + .82, 1.2); CO.grains(c, 670, GL + 330, t + .82, 1.2, n=14, seed=5, spread=60)
    if n >= 420: return

# ---------------- the cast
def eva_at(c, n):
    flash = 0.
    if n < 75: pose, ex, gz, tl = 'out2', 'evacalm', -26, 0
    elif n < 186: pose, ex, gz, tl = 'both2', 'dismissive', 0, -.2
    elif n < 212: pose, ex, gz, tl = 'out2', 'notices', -34, 0
    elif n < 266: pose, ex, gz, tl = 'selfie', 'laugh', -20, 0
    elif n < 360: pose, ex, gz, tl = 'both2', 'amused', 0, -.15
    elif n < 444: pose, ex, gz, tl = 'out2', 'laugh' if n < 400 else 'amused', -34, 0
    else: pose, ex, gz, tl = 'out2', 'evacalm', -26, 0
    if 226 <= n < 232: flash = 1 - (n - 226) / 6                         # the selfie
    if 378 <= n < 386: flash = 1 - (n - 378) / 8                         # the photo of his fall
    if 452 <= n < 462: flash = 1 - (n - 452) / 10                        # her last photo (the loop)
    x = EX + (20 if pose == 'selfie' else 0)
    F.shadow(c, x - 24, 56); CV.eva2(c, x, GL, HS7, ex, pose=pose, gaze=gz, head_tilt=tl, flash=flash)

def robot_at(c, n):
    """Steps -> his ledge -> over the bridge -> her side -> back -> the steps; the medal from 214; FAIL from the pile for the loop."""
    medal = 214 <= n < 456
    if n < 156: x, gy, kw = AX, STEP_GY, dict(eye='open', look=(16, -16) if n < 126 else (14, -20))
    elif n < 168:
        k = ss(seg(n, 150, 168)); x, gy, kw = lerp(AX, 150, k), lerp(STEP_GY, TOP_STEP[1], k), dict(eye='happy', walk=n * .5)   # up the steps
    elif n < 206:
        k = seg(n, 168, 206); x = lerp(190, 820, k); gy = GL if x < 341 or x > 800 else DECK; kw = dict(eye='happy', walk=n * .55)
    elif n < 290: x, gy, kw = 820, GL, dict(eye='happy', arms=('wave', 'down') if 222 <= n < 260 else ('down', 'down'), look=(-12, 0))
    elif n < 322:
        k = seg(n, 290, 322); x = lerp(820, 200, k); gy = GL if x < 341 or x > 800 else DECK; kw = dict(eye='happy', walk=n * .55)
    elif n < 340: x, gy, kw = 200, GL, dict(eye='happy', arms=('offer', 'offer'), look=(16, -12))
    elif n < 400: x, gy, kw = 190, GL, dict(eye='happy', look=(20, -10))
    elif n < 412:
        k = ss(seg(n, 400, 412)); x, gy, kw = lerp(190, AX, k), lerp(GL, STEP_GY, k), dict(eye='happy', walk=n * .5)
    else: x, gy, kw = AX, STEP_GY, dict(eye='happy', arms=('up', 'up') if n < 430 else ('down', 'down'), look=(16, -12))
    F.shadow(c, x, 44, gy); A.myai(c, x, gy, AS7, **kw)
    if medal: big_medal(c, x, gy, AS7, k=1.5)
    if 322 <= n < 340:                                                   # holding BROKE out to him
        hl = A.hand_at(x, gy, AS7, -1, 'offer'); hr = A.hand_at(x, gy, AS7, 1, 'offer')
        slab(c, (hl[0] + hr[0]) / 2 + 6, (hl[1] + hr[1]) / 2 - 14, .36, .3, 'BROKE', .06)
    if 412 <= n < 430:                                                   # the new FAIL, lifted from the pile, up to him
        hl = A.hand_at(x, gy, AS7, -1, 'up'); k = ss(seg(n, 412, 422))
        rock(c, lerp(60, hl[0] + 40, k), lerp(GL - 34, hl[1] - 50, k), lerp(.4, .7, k), 'FAIL', rot=-.06)
    return x, gy

def hoody_at(c, n):
    """Returns nothing; draws Hoody for frame n (set coordinates)."""
    def braced(expr, crouch, gaze, rock_k=1.36 * F8.K, word='FAIL', x=HX, gy=GL, slab_word=None):
        hy = gy - 300 * HS7 + crouch * HS7 - 332 * HS7; rc = (x + 6, hy - 186 * HS7)
        F.shadow(c, x + 8, 74, gy)
        c.save(); c.translate(x, gy); c.rotate(.07 if not slab_word else 0); c.translate(-x, -gy)
        hands, _ = CV.hoody2(c, x, gy, HS7, expr, 'light', gaze=gaze, arms=('brace', 'braceLo') if not slab_word else ('brace', 'brace'), rock=rc, crouch=crouch)
        if slab_word: slab(c, rc[0], rc[1] + 6, .62, .5, slab_word, -.04)
        else: F.rock(c, rc[0], rc[1], rock_k, word, rot=.2, ty=-30)
        for wr, d in hands: CV.under_grip(c, wr, d, 60 * HS7, CV.SKIN_H, 'tips')
        if expr == 'shock': F.sweat(c, x + 140 * HS7, hy - 20 * HS7, HS7)
        c.restore()
    def stand(expr, arms, gaze=0, x=HX, gy=GL, crouch=0, lean=0.):
        F.shadow(c, x + 8, 74, gy); c.save(); c.translate(x, gy); c.rotate(lean); c.translate(-x, -gy)
        out = CV.hoody2(c, x, gy, HS7, expr, 'light', gaze=gaze, arms=arms, crouch=crouch); c.restore(); return out
    if n < FAIL_THROW:                                                   # the hook: braced, he notices the phone and straightens
        braced('shock', 34 - 14 * ss(seg(n, 14, 30)), 18); return
    if n < 126:                                                          # the throws: each stone up from the pile behind him, held like a trophy, thrown
        throws = [FAIL_THROW] + [s[3] for s in STONES] + [BROKE_THROW]
        follow = any(0 <= n - t < 4 for t in throws)
        if follow: stand('smug' if n > 60 else 'shock', ('hip', 'diag'), gaze=18); return
        hands, rc = stand('smug' if n > 60 else 'shock', ('hip', 'stone'), gaze=18)
        nxt = [s for s in STONES if s[3] > n]
        if nxt: w, kind = nxt[0][0], nxt[0][1]
        elif n < BROKE_THROW: w, kind = 'BROKE', 'b'
        else: return
        if n < BROKE_THROW and (not nxt or nxt[0][3] > BROKE_THROW) and n > STONES[-2][3]: w, kind = 'BROKE', 'b'
        if kind == 'sm': rock(c, rc[0], rc[1], .42, w, rot=.06)
        elif kind == 'b': slab(c, rc[0], rc[1], .42, .34, 'BROKE', .06)
        else: slab(c, rc[0], rc[1], .5, .38, w, .06)
        CV.under_grip(c, hands[1][0], hands[1][1], 60 * HS7, CV.SKIN_H, 'tips'); return
    if n < 216: stand('happy', ('pocket', 'diag')); return              # the hero pose, eyes shut
    if n < 300: stand('shock' if n < 272 else ('deadpan' if n < 282 else 'dismissive'), ('pocket', 'diag') if n < 262 else ('rest', 'ease'), gaze=14); return
    if n < 336: stand('calm', ('rest', 'ease'), gaze=-10 if n > 316 else 10); return
    if n < 346:                                                          # takes BROKE
        hands, rc = stand('happy', ('hip', 'stone'), gaze=24); slab(c, rc[0], rc[1], .42, .34, 'BROKE', .06); CV.under_grip(c, hands[1][0], hands[1][1], 60 * HS7, CV.SKIN_H, 'tips'); return
    if n < 354: braced('happy', 30, 24, slab_word='BROKE'); return       # BROKE over his head, eyes on her phone
    if n < 366:                                                          # the jump onto the bridge
        k = seg(n, 354, 366); x = lerp(HX, 545, k); gy = lerp(GL, DECK, k) - 160 * math.sin(math.pi * k)
        braced('happy', 10, 24, x=x, gy=gy, slab_word='BROKE'); return
    if n < 380:                                                          # lands: TA-DA - the deck gives under him
        braced('happy' if n < 374 else 'shock', 30, 24, x=545, gy=DECK + 6 * ss(seg(n, 366, 372)), slab_word='BROKE')
        if n < 372:
            for q in (-1, 1):
                for k in range(3):
                    c.move_to(545 + q * (60 + k * 22), GL - 4 - k * 12); c.line_to(545 + q * (96 + k * 26), GL - 18 - k * 16); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
        return
    if n < 394:                                                          # the bridge goes: he drops BROKE and leaps back, flailing
        k = seg(n, 380, 394); x = lerp(545, HX, ss(k)); gy = lerp(DECK, GL, k) - 150 * math.sin(math.pi * k)
        stand('shock', ('fanhi', 'fanlo'), x=x, gy=gy, lean=-.1)
        slab(c, 545 + 20, DECK - 160 + .5 * 4200 * ((n - 380) / 30.) ** 2, .62, .5, 'BROKE', .3 + (n - 380) * .1); return
    if n < 425: stand('shock' if n < 410 else 'deadpan', ('fanhi', 'fanlo') if n < 404 else ('rest', 'ease'), crouch=20 * (1 - seg(n, 394, 410))); return
    if n < 452: braced('deadpan', 34, 0); return                         # the new FAIL on him: half a second at the camera
    braced('shock', 34, 18)

def scene(c, n):
    F8.set_(c)
    lit = ss(seg(n, 212, 222)) * (1 - ss(seg(n, 282, 296)))
    if lit > 0:
        c.save(); c.rectangle(0, 0, W, H + DY); c.rectangle(SX - 80, 470 + DY + 60, 22, H + DY); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.clip(); c.set_fill_rule(cairo.FILL_RULE_WINDING)
        F.success_sign(c, SX, 470 + DY, lit); c.restore()
    else: F8.sign1(c, SX, 470 + DY)
    if n < 212 or n >= 456: F5.pole_medal(c, SX - 96, 470 + DY + 80, k=.8)
    elif n < 214: F5.pole_medal(c, lerp(SX - 96, 820, seg(n, 212, 214)), lerp(550 + DY, 1080, seg(n, 212, 214)), k=.8)

def flying(c, n):
    """Stones in the air (set coordinates)."""
    hy = GL - 300 * HS7 - 332 * HS7; src = (HX + 150 * HS7, hy - 196 * HS7)
    for w, kind, land, thr in [('FAIL', 'fail', FAIL_LAND, FAIL_THROW)] + STONES:
        if thr <= n < land:
            u = seg(n, thr, land); tx, ty = P(*stone_target(w, kind)) if kind != 'fail' else P(*FAILS[1:3])
            x = lerp(src[0], tx, u); y = lerp(src[1], ty, u) - 120 * 4 * u * (1 - u)
            if kind == 'fail': rock(c, x, y, F8.K * 1.36 * (1 - .2 * u), 'FAIL', rot=.2 + u * 1.5, ty=-30)
            elif kind == 'sm': rock(c, x, y, .42 * SK, w, rot=u * 2)
            else: slab(c, x, y, .5 * SK, .38 * SK, w, u * 1.5)
    if BROKE_THROW <= n < BROKE_LAND:
        u = seg(n, BROKE_THROW, BROKE_LAND); slab(c, lerp(src[0], BROKE_SPOT[0], u), lerp(src[1], BROKE_SPOT[1], u) - 60 * 4 * u * (1 - u), .42, .34, 'BROKE', u * 2)
    if BROKE_LAND <= n < 322: slab(c, BROKE_SPOT[0], BROKE_SPOT[1], .42, .34, 'BROKE', .12)     # on his ledge, in front of his feet (drawn after him)

def label(n):
    return 'ITS WIN' if 212 <= n < 440 else None

def draw(n, with_bubbles=True):
    if n >= 462: S = F8.draw(capsule=False); return S                    # the loop target (her photo)
    if n < 14:                                                           # the hook holds frame 0 itself (the seam), with the first line
        S = F8.draw(capsule=False); c = cairo.Context(S)
        if with_bubbles and n >= 2: TL.bubble(c, ['EVERY FAILURE...'], n - 2, K11.ear(), cy=1000, cx=640, size=48, bend=-.1)
        return S
    S = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(S)
    c.save(); c.translate(0, -DY)
    scene(c, n)
    c.save(); c.translate(PC, GL); c.scale(SK, SK); c.translate(-PC, -GL); bridge(c, n); c.restore()
    if n < 36: F8.lip_break(c)
    eva_at(c, n)
    if not (156 <= n < 322 and 341 < (lerp(190, 820, seg(n, 168, 206)) if n < 290 else lerp(820, 200, seg(n, 290, 322))) < 800): robot_at(c, n); r_done = True
    else: r_done = False
    hoody_at(c, n)
    if not r_done: robot_at(c, n)                                        # on the bridge: in front of him
    flying(c, n)
    c.restore()
    if 264 <= n < 300:                                                   # the push-in on his face (in the same scene)
        z = 1 + .7 * ss(seg(n, 264, 274)) * (1 - ss(seg(n, 292, 300)))
        fx, fy = HX, GL - DY - 300 * HS7 - 332 * HS7
        T = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); tc = cairo.Context(T)
        tc.translate(fx, fy + 140 * (z - 1)); tc.scale(z, z); tc.translate(-fx, -fy); tc.set_source_surface(S, 0, 0); tc.paint(); S = T; c = cairo.Context(S)
    if with_bubbles:
        ear = K11.ear()
        if 2 <= n < 48: TL.bubble(c, ['EVERY FAILURE...'], n - 2, ear, cy=1000, cx=640, size=48, bend=-.1)
        elif 52 <= n < 112: TL.bubble(c, ['...BUILDS SUCCESS!'], n - 52, ear, cy=1000, cx=640, size=48, bend=-.1)
        elif 130 <= n < 168: TL.bubble(c, ['SUCCESS!'], n - 130, (HX - 10, GL - DY - 300 * HS7 - 332 * HS7 - 110 * HS7), cy=560, cx=250, size=56, bend=.05)
        elif 222 <= n < 258: TL.bubble(c, ['WE DID IT!'], n - 222, (820 - 40 * AS7, GL - DY - 375 * AS7 - TL.GAP), cy=560, cx=640, size=58, bend=-.1)
        elif 322 <= n < 350: TL.bubble(c, ['YOU DROPPED', 'THIS!'], n - 322, (200 + 40 * AS7, GL - DY - 375 * AS7 - TL.GAP), cy=560, cx=320, size=50, bend=-.05)
        elif 362 <= n < 380: TL.bubble(c, ['TA-DA!'], n - 362, (545 - 130 * HS7 - TL.GAP, GL - DY - 300 * HS7 - 332 * HS7 + 30 * HS7), cy=520, cx=330, size=56, bend=.05)
    lab = label(n)
    if lab and n < 222: KP.capsule_pop(c, lab, 1 + .35 * math.sin(math.pi * seg(n, 212, 222)))
    elif lab: F.topbar(c, lab)
    else: F8.bar_plain(c)
    for a, b in ((452, 462),):                                           # her last photo: the frame goes white, then frame 0
        if a <= n < b: c.rectangle(0, 0, W, H); c.set_source_rgba(1, 1, 1, .85 * (1 - (n - a) / (b - a)) ** .5); c.fill()
    return S

if __name__ == '__main__':
    from PIL import Image, ImageDraw
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'sheet'
    def img(S, w): return Image.frombuffer('RGBA', (W, H), bytes(S.get_data()), 'raw', 'BGRA', 0, 1).convert('RGB').resize((w, int(w * H / W)))
    if cmd == 'sheet':
        fr = list(range(0, NF, 8)); tw = 216; th = int(tw * H / W)
        for p in range(0, len(fr), 30):
            ch = fr[p:p + 30]; rows = (len(ch) + 9) // 10
            im = Image.new('RGB', (10 * tw, rows * (th + 18)), (25, 25, 25)); d = ImageDraw.Draw(im)
            for i, f in enumerate(ch):
                x, y = (i % 10) * tw, (i // 10) * (th + 18); im.paste(img(draw(f), tw), (x, y + 18)); d.text((x + 3, y + 3), '#%d  %.2fs' % (p + i + 1, f / 30), fill=(255, 255, 0))
            im.save(os.path.join(HERE, f'ap3_sheet_{p // 30 + 1}.png'))
        print('sheets')
    elif cmd == 'strip':
        a, b = int(sys.argv[2]), int(sys.argv[3]); fr = list(range(a, b, 4)); tw = 216; th = int(tw * H / W)
        im = Image.new('RGB', (min(10, len(fr)) * tw, ((len(fr) + 9) // 10) * (th + 18)), (25, 25, 25)); d = ImageDraw.Draw(im)
        for i, f in enumerate(fr):
            x, y = (i % 10) * tw, (i // 10) * (th + 18); im.paste(img(draw(f), tw), (x, y + 18)); d.text((x + 3, y + 3), '%.2fs' % (f / 30), fill=(255, 255, 0))
        im.save(os.path.join(HERE, 'ap3_strip.png')); print('strip')
