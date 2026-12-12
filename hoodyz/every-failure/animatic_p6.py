"""Every Failure - animatic p6 (28 Nov, Tomas: frame 0 as a close-up, all a): frame 0 = Hoody, the stone and the chasm only (2x, drawn at
that scale, not enlarged); the camera pulls back over the first line (0.2-1 s) to the wide set; a third close-up on the bridge freeze (her flash);
the end: her flash -> white -> her PHOTO (a white card, tilted) that straightens into frame 0 exactly. animatic_p5.py untouched.

p5 notes: Every Failure - animatic p5 (28 Nov, Tomas 4a): p4 with frame 0 v9 (the FAIL stone 20 % smaller, everywhere it is that stone).
animatic_p4.py untouched.

p4 notes: Every Failure - premise v3 animatic, polish p4 (28 Nov, Tomas: all a): 1 the stones held at the chest, thrown underhand;
2 the robot comes back to the top step, lifts BROKE off the ledge and holds it up to him (a gap between them); 3 Eva goes through 'low'
between phone poses; 5 push-in 1.45x with the sign in frame; 6 the collapse in two beats (FAIL gurgles, he freezes 0.4 s with BROKE up, then
it goes); 7 the label IT WON. (4, the arms under the stone, is held: in reach they hide his face.) animatic_p3.py untouched.

p3 notes: Every Failure - premise v3 animatic (28 Nov), 16 s = 480 frames, drawn from the approved keys (keyposes_v11) and frame 0 (frame0_v8).
Stills only for now (strips and sheets); no render until Tomas says "renderink". The last frame is frame0_v8.draw() exactly (the loop),
reached under her last photo's flash. Bar: plain, the ITS WIN capsule pops while IT wins.
  python3 animatic_p6.py sheet  -> ap6_sheet_1.png, ap6_sheet_2.png (4 fps)   |   strip A B -> ap6_strip.png (8 fps, frames A..B)"""
import os, sys, math, cairo
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import frame0 as F, frame0_v4 as F4, frame0_v5 as F5, frame0_v9 as F8, cast_v6 as CV, collapse as CO, keyposes as KP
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
TOP_STEP = (165, F8.STEPS[2][2])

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
BROKE_SPOT = (244, GL - 18)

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
    n = n if n < 366 else (365 if n < 372 else (n - 6 if n < 378 else (372 if n < 390 else n - 18)))              # p4: landing at 372, the gurgle, a 0.4 s freeze, then it goes
    t = (n - 366) / 30.0                                                 # seconds since his landing
    fall = lambda t0: .5 * 4200 * max(0., t - t0) ** 2
    fx = FAILS
    if n >= FAIL_LAND:
        frot = .12 * ss(seg(n, 366, 370)) + .55 * ss(seg(n, 372, 380)) + .8 * ss(seg(n, 380, 392)); fd = 8 * ss(seg(n, 366, 372)) + 30 * ss(seg(n, 378, 384)) + fall(.42)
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
EVA = [(0, 'out2', 'evacalm', -26, 0), (75, 'both2', 'dismissive', 0, -.2), (186, 'out2', 'notices', -34, 0), (212, 'selfie', 'laugh', -20, 0),
       (266, 'both2', 'amused', 0, -.15), (350, 'out2', 'laugh', -34, 0), (410, 'out2', 'amused', -34, 0), (444, 'out2', 'evacalm', -26, 0)]
def eva_at(c, n):
    i = max(k for k, e in enumerate(EVA) if e[0] <= n); _, pose, ex, gz, tl = EVA[i]
    nxt = EVA[i + 1] if i + 1 < len(EVA) else None
    if pose != 'low' and ((nxt and nxt[1] != pose and nxt[0] - n <= 3) or (i and EVA[i - 1][1] != pose and n - EVA[i][0] < 3)):
        pose, gz = 'low', 0                                              # p4 3a: through the lowered phone between two phone poses (6 frames)
    flash = 0.
    if 226 <= n < 232: flash = 1 - (n - 226) / 6                         # the selfie
    if 380 <= n < 388: flash = 1 - (n - 380) / 8                         # the photo of him frozen with BROKE up
    if 452 <= n < 462: flash = 1 - (n - 452) / 10                        # her last photo (the loop)
    x = EX + (20 if pose == 'selfie' else 0)
    F.shadow(c, x - 24, 56); CV.eva2(c, x, GL, HS7, ex, pose=pose, gaze=gz, head_tilt=tl, flash=flash)

def mix(a, b, k): return (lerp(POS[a][0], POS[b][0], k), lerp(POS[a][1], POS[b][1], k))
POS = dict(MYAI=__import__('myai').POSES)['MYAI']
def robot_pos(n):
    """x, ground y and myai kwargs for frame n; the robot is on the bridge (in front of Hoody) when 341 < x < 800."""
    if n < 156: return AX, STEP_GY, dict(eye='open', look=(16, -16) if n < 126 else (14, -20))
    if n < 168: k = ss(seg(n, 150, 168)); return lerp(AX, 150, k), lerp(STEP_GY, TOP_STEP[1], k), dict(eye='happy', walk=n * .5)
    if n < 206:
        x = lerp(190, 820, seg(n, 168, 206)); return x, (GL if x < 341 or x > 800 else DECK), dict(eye='happy', walk=n * .55)
    if n < 290: return 820, GL, dict(eye='happy', arms=('wave', 'down') if 222 <= n < 260 else ('down', 'down'), look=(-12, 0))
    if n < 312:
        x = lerp(820, 240, seg(n, 290, 312)); return x, (GL if x < 341 or x > 800 else DECK), dict(eye='happy', walk=n * .55)
    if n < 322: k = ss(seg(n, 312, 322)); return lerp(240, TOP_STEP[0], k), lerp(GL, TOP_STEP[1], k), dict(eye='happy', walk=n * .5)
    if n < 332:                                                          # reaches up to the ledge and lifts BROKE (0.3 s)
        k = ss(seg(n, 322, 328)); a = mix('down', 'offer', k)
        return TOP_STEP[0], TOP_STEP[1], dict(eye='happy', arms=(a, a), look=(18, -6), tilt=-6 * k)
    if n < 350:                                                          # holds it up over its head, towards him
        k = ss(seg(n, 332, 338)); a = (lerp(POS['offer'][0], 132, k), lerp(POS['offer'][1], 12, k))
        return TOP_STEP[0], TOP_STEP[1], dict(eye='happy', arms=(a, a), look=(18, -20))
    if n < 400: return TOP_STEP[0], TOP_STEP[1], dict(eye='happy', look=(20, -12))
    if n < 412: k = ss(seg(n, 400, 412)); return lerp(TOP_STEP[0], AX, k), lerp(TOP_STEP[1], STEP_GY, k), dict(eye='happy', walk=n * .5)
    return AX, STEP_GY, dict(eye='happy', arms=('up', 'up') if n < 432 else ('down', 'down'), look=(16, -12))

def robot_at(c, n):
    x, gy, kw = robot_pos(n)
    F.shadow(c, x, 44, gy); A.myai(c, x, gy, AS7, **kw)
    if 214 <= n < 456: big_medal(c, x, gy, AS7, k=1.5)
    if 322 <= n < 350:                                                   # BROKE: lifted off the ledge, held up to him
        arms = kw['arms']; hl = A.hand_at(x, gy, AS7, -1, arms[0]); hr = A.hand_at(x, gy, AS7, 1, arms[1])
        hx_, hy_ = (hl[0] + hr[0]) / 2, (hl[1] + hr[1]) / 2 - 16
        k = ss(seg(n, 324, 330)); bx, by = (lerp(BROKE_SPOT[0], hx_ + 6, k), lerp(BROKE_SPOT[1], hy_, k)) if n < 332 else (hx_ + 6, hy_)
        if n >= 346: k2 = ss(seg(n, 346, 350)); bx, by = lerp(bx, HX + 10, k2), lerp(by, GL - 330 * HS7, k2)
        slab(c, bx, by, .5, .4, 'BROKE', .06)
    if 418 <= n < 432:                                                   # the new FAIL, lifted from the pile, up to him
        hl = A.hand_at(x, gy, AS7, -1, 'up'); k = ss(seg(n, 418, 428))
        rock(c, lerp(60, hl[0] + 40, k), lerp(GL - 34, hl[1] - 50, k), lerp(.4, .7, k), 'FAIL', rot=-.06)

THROWS = [(52, ('OOPS', 'NOPE')), (66, ('REJECTED',)), (82, ('NO', 'LATE')), (96, ('LOST',)), (BROKE_THROW, ('BROKE',)), (114, ('FIRED',))]
def chest_c(x=HX, gy=GL): return (x + 12 * HS7, gy - 632 * HS7 + 274 * HS7)          # p4 1a: where a stone is held at the chest

def hoody_at(c, n):
    def braced(expr, crouch, gaze, rock_k=1.36 * F8.K * F8.RK, word='FAIL', x=HX, gy=GL, slab_word=None):
        hy = gy - 300 * HS7 + crouch * HS7 - 332 * HS7; rc = (x + 6, hy - 186 * HS7 + ((1 - F8.RK) * 1.36 * F8.K * 60 if not slab_word else 0))
        F.shadow(c, x + 8, 74, gy)
        c.save(); c.translate(x, gy); c.rotate(.07 if not slab_word else 0); c.translate(-x, -gy)
        hands, _ = CV.hoody2(c, x, gy, HS7, expr, 'light', gaze=gaze, arms=('brace', 'braceLo') if not slab_word else ('brace', 'brace'), rock=rc, crouch=crouch)
        if slab_word: slab(c, rc[0], rc[1] + 6, .62, .5, slab_word, -.04)
        else: F.rock(c, rc[0], rc[1], rock_k, word, rot=.2, ty=-30)
        for wr, d in hands: CV.under_grip(c, wr, d, 60 * HS7, CV.SKIN_H, 'tips')
        if expr == 'shock': F.sweat(c, x + 140 * HS7, hy - 20 * HS7, HS7)
        c.restore()
    def stand(expr, arms, gaze=0, x=HX, gy=GL, crouch=0, lean=0., rock=None):
        F.shadow(c, x + 8, 74, gy); c.save(); c.translate(x, gy); c.rotate(lean); c.translate(-x, -gy)
        out = CV.hoody2(c, x, gy, HS7, expr, 'light', gaze=gaze, arms=arms, crouch=crouch, rock=rock); c.restore(); return out
    def chest(expr, words, gaze=18, dip=0., x=HX):
        rc = chest_c(x); rc = (rc[0], rc[1] + dip)
        hands, _ = stand(expr, ('chest', 'chest'), gaze=gaze, rock=rc, x=x)
        if words == ('BROKE',): slab(c, rc[0], rc[1] - 4, .42, .34, 'BROKE', .06)
        elif len(words) == 2:
            rock(c, rc[0] - 20, rc[1] - 6, .42, words[0], rot=-.1); rock(c, rc[0] + 22, rc[1] - 10, .42, words[1], rot=.12)
        elif words[0] in ('REJECTED', 'LOST', 'FIRED'): slab(c, rc[0], rc[1] - 6, .5, .38, words[0], .04)
        else: rock(c, rc[0], rc[1] - 6, .42, words[0], rot=.06)
        for wr, d in hands: CV.under_grip(c, wr, d, 60 * HS7, CV.SKIN_H, 'tips')
    if n < FAIL_THROW: braced('shock', 34 - 14 * ss(seg(n, 26, 36)), 18); return       # the hook
    if n < 126:                                                          # the throws: each stone at the chest, a dip, an underhand lob
        exp = 'smug' if n > 60 else 'shock'
        last = max([FAIL_THROW] + [t for t, _ in THROWS if t <= n])
        if n - last < 4: stand(exp, ('rest', 'fanout'), gaze=18); return            # the follow-through: the hand open, forward
        nxt = [(t, w) for t, w in THROWS if t > n]
        if not nxt: stand('happy', ('rest', 'ease'), gaze=18); return
        t, w = nxt[0]
        chest(exp, w, dip=14 * HS7 * ss(seg(n, t - 5, t)))
        return
    if n < 216: stand('happy', ('pocket', 'diag')); return              # the hero pose, eyes shut
    if n < 300: stand('shock' if n < 272 else ('deadpan' if n < 282 else 'dismissive'), ('pocket', 'diag') if n < 262 else ('rest', 'ease'), gaze=14); return
    sx = HX + 30 * ss(seg(n, 306, 318))                                   # a half step aside as the robot comes past behind him (a gap for the hand-over)
    if n < 336: stand('calm', ('rest', 'ease'), gaze=-12 if n > 306 else 10, x=sx); return
    if n < 350: stand('happy' if n >= 340 else 'calm', ('rest', 'ease'), gaze=-18, x=sx); return    # looks down at the robot holding BROKE up
    if n < 356: chest('happy', ('BROKE',), gaze=24, x=lerp(HX + 30, HX, ss(seg(n, 350, 356)))); return   # takes it, stepping back to his spot
    if n < 362: braced('happy', 30, 24, slab_word='BROKE'); return       # BROKE over his head, eyes on her phone
    if n < 372:                                                          # the jump onto the bridge
        k = seg(n, 362, 372); x = lerp(HX, 545, k); gy = lerp(GL, DECK, k) - 160 * math.sin(math.pi * k)
        braced('happy', 10, 24, x=x, gy=gy, slab_word='BROKE'); return
    if n < 396:                                                          # lands: TA-DA; FAIL gurgles; he freezes, BROKE still up; then it goes
        braced('happy' if n < 378 else 'shock', 30, 24 if n < 378 else 0, x=545, gy=DECK + 6 * ss(seg(n, 372, 378)) + 10 * ss(seg(n, 390, 396)), slab_word='BROKE')
        if n < 378:
            for q in (-1, 1):
                for k in range(3):
                    c.move_to(545 + q * (60 + k * 22), GL - 4 - k * 12); c.line_to(545 + q * (96 + k * 26), GL - 18 - k * 16); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
        return
    if n < 410:                                                          # he drops BROKE and leaps back, flailing
        k = seg(n, 396, 410); x = lerp(545, HX, ss(k)); gy = lerp(DECK, GL, k) - 150 * math.sin(math.pi * k)
        stand('shock', ('fanhi', 'fanlo'), x=x, gy=gy, lean=-.1)
        slab(c, 565, DECK - 160 + .5 * 4200 * ((n - 396) / 30.) ** 2, .62, .5, 'BROKE', .3 + (n - 396) * .1); return
    if n < 432: stand('shock' if n < 420 else 'deadpan', ('fanhi', 'fanlo') if n < 418 else ('rest', 'ease'), crouch=20 * (1 - seg(n, 410, 424))); return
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
    """Stones in the air (set coordinates): FAIL from over his head (the hook); the rest lobbed underhand from the chest."""
    hy = GL - 300 * HS7 - 332 * HS7; src_hi = (HX + 6, hy - 186 * HS7 + 14 * HS7)
    if FAIL_THROW <= n < FAIL_LAND:
        u = seg(n, FAIL_THROW, FAIL_LAND); tx, ty = P(*FAILS[1:3]); x = lerp(src_hi[0], tx, u); y = lerp(src_hi[1], ty, u) - 120 * 4 * u * (1 - u)
        rock(c, x, y, F8.K * 1.36 * F8.RK * (1 - .2 * u), 'FAIL', rot=.2 + u * 1.5, ty=-30)
    src = chest_c()
    for w, kind, land, thr in STONES:
        if thr <= n < land:
            u = seg(n, thr, land); tx, ty = P(*stone_target(w, kind))
            x = lerp(src[0], tx, u); y = lerp(src[1], ty, u) - 170 * 4 * u * (1 - u)
            if kind == 'sm': rock(c, x, y, .42 * lerp(1, SK, u), w, rot=u * 2)
            else: slab(c, x, y, .5 * lerp(1, SK, u), .38 * lerp(1, SK, u), w, u * 1.5)
    if BROKE_THROW <= n < BROKE_LAND:                                    # it slips out of his hands, drops and bounces back to the ledge's end
        u = seg(n, BROKE_THROW, BROKE_LAND); slab(c, lerp(src[0], BROKE_SPOT[0], u), lerp(src[1], BROKE_SPOT[1], u ** .6) - 40 * math.sin(math.pi * u) * (u > .5), .42, .34, 'BROKE', u * 2)
    if BROKE_LAND <= n < 324: slab(c, BROKE_SPOT[0], BROKE_SPOT[1], .42, .34, 'BROKE', .12)     # on the ledge's end, until the robot lifts it

PUSH = (690, 700)

def label(n):
    return 'IT WON' if 212 <= n < 440 else None

Z0, P0 = 2.3, (364.5, 638.7)                                                 # frame 0: the close-up's zoom and its fixed point (his face)
Z2, P2 = 1.25, (800, 470)                                                 # the bridge freeze
def cam(n):
    """(z, wx, wy): the window's zoom and its top-left corner in wide-screen coordinates."""
    z, p = Z0 ** (1 - ss(seg(n, 6, 30))), P0
    if 380 <= n < 396: z, p = Z2 ** (ss(seg(n, 380, 382)) * (1 - ss(seg(n, 390, 395)))), P2
    return z, p[0] * (1 - 1 / z), p[1] * (1 - 1 / z)

_BASE = {}
def photo(n):
    """Her last photo: frame 0 as a white-bordered card, a little small and tilted, straightening to fill the frame (= frame 0) by 478."""
    if 'b' not in _BASE: _BASE['b'] = draw(0, with_bubbles=False, bar=False)
    S = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(S)
    c.set_source_rgb(*hx('efe6d6')); c.paint()
    k = ss(seg(n, 466, 478)); sc = lerp(.84, 1, k); a = lerp(-.045, 0, k)
    c.save(); c.translate(540, 960 + lerp(30, 0, k)); c.rotate(a); c.scale(sc, sc); c.translate(-540, -960)
    c.rectangle(-22, -14, W + 60, H + 60); c.set_source_rgba(0, 0, 0, .18); c.fill()                # the card's shadow
    c.rectangle(-34, -34, W + 68, H + 68); c.set_source_rgb(1, 1, 1); c.fill()                      # the white border
    c.set_source_surface(_BASE['b'], 0, 0); c.paint(); c.restore()
    c.rectangle(0, 0, W, H); c.set_source_rgba(1, 1, 1, 1 - seg(n, 456, 464)); c.fill()             # out of the flash
    F8.bar_plain(c)
    return S

def draw(n, with_bubbles=True, bar=True):
    if n == NF - 1: return draw(0)                                       # the seam
    if n >= 456: return photo(n)
    S = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(S)
    z, wx, wy = cam(n); T = lambda p: ((p[0] - wx) * z, (p[1] - wy) * z)
    c.save(); c.scale(z, z); c.translate(-wx, -wy)
    c.save(); c.translate(0, -DY)
    scene(c, n)
    c.save(); c.translate(PC, GL); c.scale(SK, SK); c.translate(-PC, -GL); bridge(c, n); c.restore()
    if n < 36: F8.lip_break(c)
    eva_at(c, n)
    r_done = not (341 < robot_pos(n)[0] < 800)
    if r_done: robot_at(c, n)
    hoody_at(c, n)
    if not r_done: robot_at(c, n)                                        # on the bridge: in front of him
    flying(c, n)
    c.restore(); c.restore()
    if 264 <= n < 300:                                                   # p4 5a: push-in 1.45x, his face and the lit sign both in frame
        zz = 1 + .45 * ss(seg(n, 264, 274)) * (1 - ss(seg(n, 292, 300)))
        fx, fy = PUSH
        T2 = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); tc = cairo.Context(T2)
        tc.translate(fx, fy); tc.scale(zz, zz); tc.translate(-fx, -fy); tc.set_source_surface(S, 0, 0); tc.paint(); S = T2; c = cairo.Context(S)
    if with_bubbles:
        ear = K11.ear()
        if 2 <= n < 48:
            k = 1 - ss(seg(n, 6, 30)); TL.bubble(c, ['EVERY FAILURE...'], n - 2, T(ear), cy=lerp(1000, 800, k), cx=lerp(640, 700, k), size=lerp(48, 58, k), bend=-.1)
        elif 52 <= n < 112: TL.bubble(c, ['...BUILDS SUCCESS!'], n - 52, ear, cy=1000, cx=640, size=48, bend=-.1)
        elif 130 <= n < 168: TL.bubble(c, ['SUCCESS!'], n - 130, (HX - 10, GL - DY - 300 * HS7 - 332 * HS7 - 110 * HS7), cy=560, cx=250, size=56, bend=.05)
        elif 222 <= n < 258: TL.bubble(c, ['WE DID IT!'], n - 222, (820 - 40 * AS7, GL - DY - 375 * AS7 - TL.GAP), cy=560, cx=640, size=58, bend=-.1)
        elif 332 <= n < 362: TL.bubble(c, ['YOU DROPPED', 'THIS!'], n - 332, (TOP_STEP[0] - 10 * AS7, TOP_STEP[1] - DY - 375 * AS7 - TL.GAP), cy=560, cx=250, size=50, bend=-.05)
        elif 368 <= n < 380: TL.bubble(c, ['TA-DA!'], n - 368, (545 - 130 * HS7 - TL.GAP, GL - DY - 300 * HS7 - 332 * HS7 + 30 * HS7), cy=520, cx=330, size=56, bend=.05)
    if bar:
        lab = label(n)
        if lab and n < 222: KP.capsule_pop(c, lab, 1 + .35 * math.sin(math.pi * seg(n, 212, 222)))
        elif lab: F.topbar(c, lab)
        else: F8.bar_plain(c)
    if 450 <= n < 456: c.rectangle(0, 0, W, H); c.set_source_rgba(1, 1, 1, seg(n, 450, 453)); c.fill(); F8.bar_plain(c)    # her last photo: the flash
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
            im.save(os.path.join(HERE, f'ap6_sheet_{p // 30 + 1}.png'))
        print('sheets')
    elif cmd == 'strip':
        a, b = int(sys.argv[2]), int(sys.argv[3]); fr = list(range(a, b, 4)); tw = 216; th = int(tw * H / W)
        im = Image.new('RGB', (min(10, len(fr)) * tw, ((len(fr) + 9) // 10) * (th + 18)), (25, 25, 25)); d = ImageDraw.Draw(im)
        for i, f in enumerate(fr):
            x, y = (i % 10) * tw, (i // 10) * (th + 18); im.paste(img(draw(f), tw), (x, y + 18)); d.text((x + 3, y + 3), '%.2fs' % (f / 30), fill=(255, 255, 0))
        im.save(os.path.join(HERE, 'ap6_strip.png')); print('strip')
