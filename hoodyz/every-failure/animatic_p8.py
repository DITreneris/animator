"""Every Failure - animatic p8 (29 Nov, Tomas: all a, after the p7 mute test): 1 the robot bows down at the lip, its arms go
into the chasm and it hauls FAIL up with effort (0.4 s), then throws; 2 the medal flies 0.4 s with a sparkle trail, the robot hops
to catch it; 3 Hoody waits for the catch with his hands up, palms up (no T-pose), and sinks under the weight; 4 the push-in 0.6 s.
animatic_p7.py untouched.

p7 notes: Every Failure - animatic p7 (28 Nov, Tomas: "atrodo letai", all a). About 10.5 s instead of 16, same story, the holds cut:
  1 the throws accelerate (the first two slow, the last three in about half a second), each landing shakes the frame;
  2 only three holds kept: his shock after WE DID IT, the push-in on his face, the deadpan to camera;
  3 the robot trots, twice as fast, with a bounce;
  4 BROKE (the cold-test fix; the same misread 3 times, so the gesture changed): the robot no longer touches it. Eva keeps
    taking selfies with the robot; HE grabs BROKE off the ledge himself, lifts it and jumps onto the bridge for her camera;
  5 the leap back has a take-off and a stumble (no floating); the new FAIL comes UP out of the chasm in the robot's hands and is
    tossed across; he catches it into the frame-0 pose; Eva's phone is never the lit, lowered one (read as a cup); the medal
    flies from the sign to the robot; arms 18 % thicker (cast_v7).
Frame 0 and the loop as p6 (close-up; her last photo straightens into frame 0). animatic_p6.py untouched.
  python3 animatic_p7.py sheet | strip A B"""
import os, sys, math, cairo
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import animatic_p6 as A6
import frame0 as F, frame0_v5 as F5, cast_v7 as CV, keyposes as KP, keyposes_v11 as K11
from keyposes import A, TL, slab
from keyposes_v6 import big_medal
from frame0 import W, H, GL, INK, hx, rock
from animatic_p6 import ss, seg, lerp, P, F8, DY, PC, SK, HS7, AS7, HX, AX, EX, SX, STEP_GY, DECK, TOP_STEP, FAILS

# ---------------- the timeline (frames, 30 fps)
FAIL_THROW, FAIL_LAND = 26, 36
STONES = [('OOPS', 'sm', 50, 44), ('NOPE', 'sm', 50, 44), ('REJECTED', 'rej', 61, 56), ('NO', 'sm', 69, 65), ('LATE', 'sm', 69, 65),
          ('LOST', 'deck0', 76, 72), ('FIRED', 'deck1', 88, 84)]
BROKE_SLIP, BROKE_DOWN = 78, 82                    # it slips out of his hands at the chest and drops at his feet (planted)
BROKE_SPOT = A6.BROKE_SPOT
HERO = 88                                          # the hero pose, eyes shut
TROT = (96, 102, 120)                              # up the steps, across the bridge, at her side
MEDAL = (116, 128)                                 # the medal flies from the sign to the robot
SELFIE = (128, 188)
SHOCK = 124
PUSH_IN = (140, 160)
GRAB = (170, 176, 182)                             # he reaches for BROKE, lifts it, has it overhead
JUMP = (182, 190)
FREEZE = (196, 208)                                # the gurgle 190-196, the freeze (her flash, a slight push)
LEAP = (208, 212, 221, 227)                        # take-off crouch, the flight, the stumble
REACH = (226, 232, 246, 258)           # bows down, hauls FAIL up (effort), stands, the toss lands                       # the robot bows into the chasm, FAIL comes up, tossed, caught
CAUGHT = 258
FLASH = (272, 275, 277)                            # her last photo: white up, white, out of the white
NF = 300
OFF = 182                                          # bridge(): p6 frame = this one + OFF from the jump on (p6 landed at 372)

A6.STONES, A6.FAIL_LAND, A6.FAIL_THROW = STONES, FAIL_LAND, FAIL_THROW

def lands():
    return [(FAIL_LAND, 12)] + [(l, 5) for _, _, l, _ in STONES]

# ---------------- camera: the close-up of frame 0, the pull-back, landing shakes, the freeze push
def cam(n):
    z, p = A6.Z0 ** (1 - ss(seg(n, 4, 22))), A6.P0
    if FREEZE[0] - 2 <= n < FREEZE[1] + 4: z, p = A6.Z2 ** (ss(seg(n, FREEZE[0] - 2, FREEZE[0])) * (1 - ss(seg(n, FREEZE[1], FREEZE[1] + 4)))), A6.P2
    wx, wy = p[0] * (1 - 1 / z), p[1] * (1 - 1 / z)
    for l, a in lands():
        if 0 <= n - l < 6: wy += a * math.exp(-(n - l) / 1.6) * (1 if (n - l) % 2 == 0 else -1)
    return z, wx, wy

# ---------------- Eva: the phone held out the whole film (never the lit, lowered pose); bored = head and eyes
EVA = [(0, 'out2', 'evacalm', -26, 0), (40, 'out2', 'dismissive', 14, -.14), (104, 'out2', 'notices', -34, 0),
       (126, 'out1', 'laugh', -20, 0), (128, 'selfie', 'laugh', -20, 0), (186, 'out1', 'amused', -34, 0), (188, 'out2', 'laugh', -34, 0),
       (236, 'out2', 'amused', -34, 0), (262, 'out2', 'evacalm', -26, 0)]
def eva_at(c, n):
    _, pose, ex, gz, tl = [e for e in EVA if e[0] <= n][-1]
    flash = 0.
    if 132 <= n < 137: flash = 1 - (n - 132) / 5                          # the selfie
    if 198 <= n < 205: flash = 1 - (n - 198) / 7                          # the photo of him frozen with BROKE up
    if 270 <= n < 275: flash = 1 - (n - 270) / 5                          # her last photo
    x = EX + (20 if pose == 'selfie' else 0)
    F.shadow(c, x - 24, 56); CV.eva2(c, x, GL, HS7, ex, pose=pose, gaze=gz, head_tilt=tl, flash=flash)

# ---------------- the robot
LIP = 790
def robot_pos(n):
    if n < TROT[0]: return AX, STEP_GY, dict(eye='open', look=(16, -16) if n < 86 else (14, -20))
    if n < TROT[1]:
        k = ss(seg(n, TROT[0], TROT[1])); return lerp(AX, 170, k), lerp(STEP_GY, TOP_STEP[1], k) - 30 * math.sin(math.pi * k), dict(eye='happy', walk=n * .9)
    if n < TROT[2]:
        x = lerp(190, LIP, seg(n, TROT[1], TROT[2])); gy = (GL if x < 341 or x > 780 else DECK) - 16 * abs(math.sin(n * .75))
        return x, gy, dict(eye='happy', walk=n * .9)
    if n < MEDAL[1] + 2:                                                                           # hops to catch the medal
        k = seg(n, MEDAL[1] - 6, MEDAL[1] + 2); return LIP, GL - 40 * math.sin(math.pi * k), dict(eye='happy', arms=('up', 'up'), look=(-4, -20))
    if n < REACH[0]: return LIP, GL, dict(eye='happy', arms=('wave', 'down') if SELFIE[0] <= n < 160 else ('down', 'down'), look=(-12, 0))
    if n < REACH[2]:                                                                               # bows deep at the lip, arms down into the chasm, hauls
        k = ss(seg(n, REACH[0], REACH[1])) * (1 - ss(seg(n, REACH[2] - 4, REACH[2])))
        wob = .05 * math.sin(n * 1.7) if REACH[1] <= n < REACH[2] - 4 else 0
        return LIP, GL, dict(eye='open' if (n // 3) % 2 else 'happy', arms=('down', 'down'), rot=-.62 * k + wob, look=(-10, 20 * k), droop=.3 * k)
    if n < REACH[3]: return LIP, GL, dict(eye='happy', arms=('offer', 'offer'), look=(-16, -8))        # the toss
    return LIP, GL, dict(eye='happy', arms=('down', 'down'), look=(-14, -6))

def caught_c():
    hy = GL - 300 * HS7 + 34 * HS7 - 332 * HS7
    return HX + 6, hy - 186 * HS7 + (1 - F8.RK) * 1.36 * F8.K * 60

def robot_at(c, n):
    x, gy, kw = robot_pos(n)
    F.shadow(c, x, 44, gy); A.myai(c, x, gy, AS7, **kw)
    if n >= MEDAL[1]: big_medal(c, x, gy, AS7, k=1.5)
    fk = F8.K * 1.36 * F8.RK
    if REACH[1] <= n < REACH[2]:                                                                     # FAIL hauled up out of the chasm, in its hands
        rot_ = kw.get('rot', 0); hs = [A.hand_at(x, gy, AS7, q, 'down') for q in (-1, 1)]
        hx_ = sum(p[0] for p in hs) / 2 - x; hy_ = sum(p[1] for p in hs) / 2 - gy
        rx, ry = x + hx_ * math.cos(rot_) - hy_ * math.sin(rot_), gy + hx_ * math.sin(rot_) + hy_ * math.cos(rot_)
        up = ss(seg(n, REACH[1], REACH[2] - 4))
        c.save(); A.myai  # (the rock under the hands: drawn after, the hands' tips over it)
        rx, ry = lerp(700, rx - 6, up), lerp(GL + 300, ry + 24, up)                                  # from deep in the chasm up to its hands
        rock(c, rx, ry, fk * .9, 'FAIL', rot=-.1 + .06 * math.sin(n * 1.7), ty=-30); c.restore()
        if up < .97:                                                                                # the effort: little strain lines
            for q in (-1, 1):
                c.move_to(x + q * 50, gy - 250 * AS7); c.line_to(x + q * 70, gy - 270 * AS7); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
    elif REACH[2] <= n < REACH[3]:                                                                  # tossed across, a high arc
        u = seg(n, REACH[2], REACH[3]); h = A.hand_at(x, gy, AS7, -1, 'up'); t = caught_c()
        rock(c, lerp(h[0] + 30, t[0], u), lerp(h[1] - 60, t[1] - 20, u) - 230 * 4 * u * (1 - u), fk * lerp(.9, 1, u), 'FAIL', rot=-.1 + u * (2 * math.pi + .3), ty=-30)

# ---------------- Hoody
THROWS = [(t, w) for t, w in [(44, ('OOPS', 'NOPE')), (56, ('REJECTED',)), (65, ('NO', 'LATE')), (72, ('LOST',)), (BROKE_SLIP, ('BROKE',)), (84, ('FIRED',))]]
def hoody_at(c, n):
    def braced(expr, crouch, gaze, x=HX, gy=GL, slab_word=None, tip=.07):
        hy = gy - 300 * HS7 + crouch * HS7 - 332 * HS7
        rc = (x + 6, hy - 186 * HS7 + ((1 - F8.RK) * 1.36 * F8.K * 60 if not slab_word else 0))
        F.shadow(c, x + 8, 74, gy)
        c.save(); c.translate(x, gy); c.rotate(tip if not slab_word else 0); c.translate(-x, -gy)
        hands, _ = CV.hoody2(c, x, gy, HS7, expr, 'light', gaze=gaze, arms=('brace', 'braceLo') if not slab_word else ('brace', 'brace'), rock=rc, crouch=crouch)
        if slab_word: slab(c, rc[0], rc[1] + 6, .62, .5, slab_word, -.04)
        else: F.rock(c, rc[0], rc[1], 1.36 * F8.K * F8.RK, 'FAIL', rot=.2, ty=-30)
        for wr, d in hands: CV.under_grip(c, wr, d, 60 * HS7, CV.SKIN_H, 'tips')
        if expr == 'shock': F.sweat(c, x + 140 * HS7, hy - 20 * HS7, HS7)
        c.restore()
    def stand(expr, arms, gaze=0, x=HX, gy=GL, crouch=0, lean=0., rock_c=None):
        F.shadow(c, x + 8, 74, gy); c.save(); c.translate(x, gy); c.rotate(lean); c.translate(-x, -gy)
        out = CV.hoody2(c, x, gy, HS7, expr, 'light', gaze=gaze, arms=arms, crouch=crouch, rock=rock_c); c.restore(); return out
    def chest(expr, words, gaze=18, dip=0., x=HX, crouch=0, at=None):
        rc = at or A6.chest_c(x); rc = (rc[0], rc[1] + dip)
        hands, _ = stand(expr, ('chest', 'chest'), gaze=gaze, rock_c=rc, x=x, crouch=crouch)
        if words == ('BROKE',): slab(c, rc[0], rc[1] - 4, .42, .34, 'BROKE', .06)
        elif len(words) == 2: rock(c, rc[0] - 20, rc[1] - 6, .42, words[0], rot=-.1); rock(c, rc[0] + 22, rc[1] - 10, .42, words[1], rot=.12)
        elif words[0] in ('REJECTED', 'LOST', 'FIRED'): slab(c, rc[0], rc[1] - 6, .5, .38, words[0], .04)
        else: rock(c, rc[0], rc[1] - 6, .42, words[0], rot=.06)
        for wr, d in hands: CV.under_grip(c, wr, d, 60 * HS7, CV.SKIN_H, 'tips')
    if n < FAIL_THROW: braced('shock', 34 - 14 * ss(seg(n, 16, 26)), 18); return                    # the hook: he sees her phone, straightens
    if n < HERO:                                                                                   # the throws, faster and faster
        exp = 'smug' if n > 50 else 'shock'
        last = max([FAIL_THROW] + [t for t, _ in THROWS if t <= n])
        if n - last < 3: stand(exp, ('rest', 'toss'), gaze=18); return
        nxt = [(t, w) for t, w in THROWS if t > n]
        if not nxt: stand('happy', ('rest', 'ease'), gaze=18); return
        t, w = nxt[0]
        if w == ('BROKE',) and n >= BROKE_SLIP - 2: stand('smug', ('rest', 'ease'), gaze=18); return  # slipped: he doesn't notice
        chest(exp, w, dip=14 * HS7 * ss(seg(n, t - 3, t))); return
    if n < SHOCK: stand('happy', ('pocket', 'diag2')); return                                      # the hero pose
    if n < PUSH_IN[1]:
        stand('shock' if n < 150 else ('deadpan' if n < 158 else 'dismissive'), ('pocket', 'diag2') if n < 146 else ('rest', 'ease'), gaze=14); return
    if n < GRAB[0]: stand('dismissive', ('rest', 'ease'), gaze=20); return                          # watches her selfies with the robot
    if n < GRAB[1]:                                                                                # reaches down for BROKE
        k = ss(seg(n, GRAB[0], GRAB[1])); sp = (BROKE_SPOT[0] + 20, BROKE_SPOT[1] - 30)
        chest('smug', ('BROKE',), gaze=-8, crouch=40 * k, at=(lerp(A6.chest_c()[0], sp[0], k), lerp(A6.chest_c()[1], sp[1], k))); return
    if n < GRAB[2]:                                                                                # lifts it
        k = ss(seg(n, GRAB[1], GRAB[2])); sp = (BROKE_SPOT[0] + 20, BROKE_SPOT[1] - 30)
        if k < .5: chest('happy', ('BROKE',), gaze=24, crouch=40 * (1 - 2 * k), at=(lerp(sp[0], A6.chest_c()[0], 2 * k), lerp(sp[1], A6.chest_c()[1], 2 * k)))
        else: braced('happy', 30, 24, slab_word='BROKE')
        return
    if n < JUMP[1]:                                                                                # the jump onto the bridge
        k = seg(n, JUMP[0], JUMP[1]); x = lerp(HX, 545, k); gy = lerp(GL, DECK, k) - 150 * math.sin(math.pi * k)
        braced('happy', 10, 24, x=x, gy=gy, slab_word='BROKE'); return
    if n < LEAP[0]:                                                                                # lands: TA-DA; FAIL gurgles; the freeze
        braced('happy' if n < FREEZE[0] else 'shock', 30, 24 if n < FREEZE[0] else 0, x=545, gy=DECK + 6 * ss(seg(n, JUMP[1], JUMP[1] + 6)) + 10 * ss(seg(n, FREEZE[1] - 4, FREEZE[1])), slab_word='BROKE')
        if n < JUMP[1] + 6:
            for q in (-1, 1):
                for k in range(3):
                    c.move_to(545 + q * (60 + k * 22), GL - 4 - k * 12); c.line_to(545 + q * (96 + k * 26), GL - 18 - k * 16); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
        return
    if n < LEAP[1]: stand('shock', ('fanhi', 'fanlo'), x=545, gy=DECK + 16, crouch=46, lean=.08); return            # the take-off: down, BROKE gone
    if n < LEAP[2]:                                                                                # the flight: short, fast, forward-leaning
        k = seg(n, LEAP[1], LEAP[2]); x = lerp(545, HX, ss(k)); gy = lerp(DECK + 16, GL, k) - 110 * math.sin(math.pi * k)
        stand('shock', ('fanhi', 'fanlo'), x=x, gy=gy, lean=-.16); return
    if n < LEAP[3]:                                                                                # the stumble: lands, knees give, catches himself
        k = seg(n, LEAP[2], LEAP[3]); stand('shock', ('fanout', 'fanout'), crouch=50 * (1 - k), lean=-.18 * (1 - k) + .06 * math.sin(math.pi * k)); return
    if n < REACH[2]: stand('shock' if n < 238 else 'deadpan', ('rest', 'ease'), gaze=30); return
    if n < CAUGHT:                                                                                 # sees it coming: hands up, palms up, ready
        k = ss(seg(n, REACH[2], REACH[2] + 5)); stand('shock', ('brace', 'brace') if k > .5 else ('rest', 'ease'), gaze=30, rock_c=caught_c() if k > .5 else None); return
    braced('deadpan', 34 * min(1.25, 1.25 * ss(seg(n, CAUGHT, CAUGHT + 3))) - 8.5 * ss(seg(n, CAUGHT + 3, CAUGHT + 6)), 0 if n < 268 else 18)   # caught: sinks, half a second at the camera

def flying(c, n):
    hy = GL - 300 * HS7 - 332 * HS7; src_hi = (HX + 6, hy - 186 * HS7 + 14 * HS7)
    if FAIL_THROW <= n < FAIL_LAND:
        u = seg(n, FAIL_THROW, FAIL_LAND); tx, ty = P(*FAILS[1:3]); x = lerp(src_hi[0], tx, u); y = lerp(src_hi[1], ty, u) - 120 * 4 * u * (1 - u)
        rock(c, x, y, F8.K * 1.36 * F8.RK * (1 - .2 * u), 'FAIL', rot=.2 + u * 1.5, ty=-30)
    src = A6.chest_c()
    for w, kind, land, thr in STONES:
        if thr <= n < land:
            u = seg(n, thr, land); tx, ty = P(*A6.stone_target(w, kind))
            x = lerp(src[0], tx, u); y = lerp(src[1], ty, u) - 150 * 4 * u * (1 - u)
            big = 1 + .35 * math.sin(math.pi * u)                                                   # towards the camera at the top of the arc
            if kind == 'sm': rock(c, x, y, .42 * lerp(1, SK, u) * big, w, rot=u * 2)
            else: slab(c, x, y, .5 * lerp(1, SK, u) * big, .38 * lerp(1, SK, u) * big, w, u * 1.5)
    if BROKE_SLIP <= n < BROKE_DOWN:
        u = seg(n, BROKE_SLIP, BROKE_DOWN); slab(c, lerp(src[0], BROKE_SPOT[0], u), lerp(src[1], BROKE_SPOT[1], u ** .7), .42, .34, 'BROKE', u * 1.5)
    if BROKE_DOWN <= n < GRAB[0]: slab(c, BROKE_SPOT[0], BROKE_SPOT[1], .42, .34, 'BROKE', .12)
    if LEAP[0] <= n < LEAP[0] + 14:                                                                # BROKE drops into the chasm
        slab(c, 565, DECK - 160 + .5 * 4200 * ((n - LEAP[0]) / 30.) ** 2, .62, .5, 'BROKE', .3 + (n - LEAP[0]) * .1)

def scene(c, n):
    F8.set_(c)
    lit = ss(seg(n, 122, 130)) * (1 - ss(seg(n, 200, 212)))
    if lit > 0:
        c.save(); c.rectangle(0, 0, W, H + DY); c.rectangle(SX - 80, 470 + DY + 60, 22, H + DY); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.clip(); c.set_fill_rule(cairo.FILL_RULE_WINDING)
        F.success_sign(c, SX, 470 + DY, lit); c.restore()
    else: F8.sign1(c, SX, 470 + DY)
    pm = (SX - 96, 470 + DY + 80)
    if n < MEDAL[0] or n >= FLASH[1]: F5.pole_medal(c, *pm, k=.8)
    elif n < MEDAL[1]:                                                                             # flies to the robot, a little arc
        t = (LIP, GL - 330 * AS7 - 40)
        pos = lambda u: (lerp(pm[0], t[0], u), lerp(pm[1], t[1], u) - 160 * math.sin(math.pi * u))
        for j in range(1, 6):                                                                       # the sparkle trail
            u2 = ss(seg(n - j, MEDAL[0], MEDAL[1]))
            if u2 <= 0: continue
            px, py = pos(u2); r_ = 14 - 2 * j
            c.move_to(px, py - r_); c.line_to(px + r_ * .3, py - r_ * .3); c.line_to(px + r_, py); c.line_to(px + r_ * .3, py + r_ * .3)
            c.line_to(px, py + r_); c.line_to(px - r_ * .3, py + r_ * .3); c.line_to(px - r_, py); c.line_to(px - r_ * .3, py - r_ * .3); c.close_path()
            c.set_source_rgb(*hx('ffd23f')); c.fill()
        F5.pole_medal(c, *pos(ss(seg(n, MEDAL[0], MEDAL[1]))), k=.8)

def label(n): return 'IT WON' if 124 <= n < FLASH[1] else None

_BASE = {}
def photo(n):
    if 'b' not in _BASE: _BASE['b'] = draw(0, with_bubbles=False, bar=False)
    S = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(S)
    c.set_source_rgb(*hx('efe6d6')); c.paint()
    k = ss(seg(n, FLASH[2] + 4, NF - 3)); sc = lerp(.84, 1, k); a = lerp(-.045, 0, k)
    c.save(); c.translate(540, 960 + lerp(30, 0, k)); c.rotate(a); c.scale(sc, sc); c.translate(-540, -960)
    c.rectangle(-22, -14, W + 60, H + 60); c.set_source_rgba(0, 0, 0, .18); c.fill()
    c.rectangle(-34, -34, W + 68, H + 68); c.set_source_rgb(1, 1, 1); c.fill()
    c.set_source_surface(_BASE['b'], 0, 0); c.paint(); c.restore()
    c.rectangle(0, 0, W, H); c.set_source_rgba(1, 1, 1, 1 - seg(n, FLASH[2], FLASH[2] + 5)); c.fill()
    F8.bar_plain(c)
    return S

def draw(n, with_bubbles=True, bar=True):
    if n == NF - 1: return draw(0)
    if n >= FLASH[2]: return photo(n)
    S = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(S)
    z, wx, wy = cam(n); T = lambda p: ((p[0] - wx) * z, (p[1] - wy) * z)
    c.save(); c.scale(z, z); c.translate(-wx, -wy)
    c.save(); c.translate(0, -DY)
    scene(c, n)
    c.save(); c.translate(PC, GL); c.scale(SK, SK); c.translate(-PC, -GL); A6.bridge(c, n + OFF if n >= GRAB[0] else n); c.restore()
    if n < 36: F8.lip_break(c)
    eva_at(c, n)
    r_front = 341 < robot_pos(n)[0] < 800
    if not r_front: robot_at(c, n)
    hoody_at(c, n)
    if r_front: robot_at(c, n)
    flying(c, n)
    c.restore(); c.restore()
    if PUSH_IN[0] <= n < PUSH_IN[1]:
        zz = 1 + .45 * ss(seg(n, PUSH_IN[0], PUSH_IN[0] + 6)) * (1 - ss(seg(n, PUSH_IN[1] - 6, PUSH_IN[1])))
        fx, fy = A6.PUSH
        T2 = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); tc = cairo.Context(T2)
        tc.translate(fx, fy); tc.scale(zz, zz); tc.translate(-fx, -fy); tc.set_source_surface(S, 0, 0); tc.paint(); S = T2; c = cairo.Context(S)
    if with_bubbles:
        ear = K11.ear()
        if 2 <= n < 40:
            k = 1 - ss(seg(n, 4, 22)); TL.bubble(c, ['EVERY FAILURE...'], n - 2, T(ear), cy=lerp(1000, 800, k), cx=lerp(640, 700, k), size=lerp(48, 58, k), bend=-.1)
        elif 42 <= n < 88: TL.bubble(c, ['...BUILDS SUCCESS!'], n - 42, ear, cy=1000, cx=640, size=48, bend=-.1)
        elif 90 <= n < 118: TL.bubble(c, ['SUCCESS!'], n - 90, (HX - 10, GL - DY - 300 * HS7 - 332 * HS7 - 110 * HS7), cy=560, cx=250, size=56, bend=.05)
        elif 130 <= n < 160 and not (PUSH_IN[0] <= n): TL.bubble(c, ['WE DID IT!'], n - 130, (LIP - 40 * AS7, GL - DY - 375 * AS7 - TL.GAP), cy=560, cx=640, size=58, bend=-.1)
        elif JUMP[1] - 2 <= n < FREEZE[0]: TL.bubble(c, ['TA-DA!'], n - JUMP[1] + 2, (545 - 130 * HS7 - TL.GAP, GL - DY - 300 * HS7 - 332 * HS7 + 30 * HS7), cy=520, cx=330, size=56, bend=.05)
    if bar:
        lab = label(n)
        if lab and n < 132: KP.capsule_pop(c, lab, 1 + .35 * math.sin(math.pi * seg(n, 124, 132)))
        elif lab: F.topbar(c, lab)
        else: F8.bar_plain(c)
    if FLASH[0] <= n < FLASH[2]: c.rectangle(0, 0, W, H); c.set_source_rgba(1, 1, 1, seg(n, FLASH[0], FLASH[1])); c.fill(); F8.bar_plain(c)
    return S

if __name__ == '__main__':
    from PIL import Image, ImageDraw
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'sheet'
    def img(S, w): return Image.frombuffer('RGBA', (W, H), bytes(S.get_data()), 'raw', 'BGRA', 0, 1).convert('RGB').resize((w, int(w * H / W)))
    def grid(fr, path, cols=10, tw=216):
        th = int(tw * H / W); out = Image.new('RGB', (min(cols, len(fr)) * tw, ((len(fr) + cols - 1) // cols) * (th + 18)), (25, 25, 25)); d = ImageDraw.Draw(out)
        for i, f in enumerate(fr):
            x, y = (i % cols) * tw, (i // cols) * (th + 18); out.paste(img(draw(f), tw), (x, y + 18)); d.text((x + 3, y + 3), '#%d  %.2fs' % (i + 1, f / 30), fill=(255, 255, 0))
        out.save(os.path.join(HERE, path))
    if cmd == 'sheet': grid(list(range(0, NF, 6)), 'ap8_sheet.png'); print('sheet')
    elif cmd == 'strip': grid(list(range(int(sys.argv[2]), int(sys.argv[3]), 3)), 'ap8_strip.png'); print('strip')
