"""Stage 9, street plan B (Tomas 15 Dec: 'plan ir darom'): the car stops 140 px further right so Hoody shows left of
it; shot 6 opens close on Hoody alone and pulls back as the car arrives; he gets up and steps left toward the car's tail
(cut on the move); shot 8 opens with him walking in from the left to the door, then M2, the camera easing in on the
coin; shot 9 the car pulls away (the coin stays in frame for the match cut). Key stills through the shots' cameras."""
import sys, os, math
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, HERE); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import g3, g4, car_moves as CM
ease = lambda t: t * t * (3 - 2 * t)
lerp = lambda a, b, t: tuple(x + (y - x) * t for x, y in zip(a, b))
STOP = g3.ACT_DX[0]
CAM6 = ((1.7, 380, 1180), (1.0, 540, 960)); CAM8 = ((1.0, 540, 960), (1.10, 555, 1140))      # 17 Dec: Hoody 60 px further left; the push keeps his 'Seriously?' hand in frame. 20 Dec: 1.15 -> 1.10, so CASINO clears the title bar (1.15 sat on the set's floor clamp)
HS = g3.HS; hk = (1900 - g3.SC.VP[1]) / (g3.SC.NEAR_Y - g3.SC.VP[1]); s = HS * hk; HX = 440 + g3.HX9[0]; WALK = 18; WALK_FROM = -640                                   # 16 Dec: he comes in from the left edge, round the car's tail, in front of it


def shot6(f):
    """60 frames: alone 0-8; the car in, stopping at STOP by 33 (bounce 8 px); camera 1.7 on him -> 1.0 by 36;
    he sees them (33), gets up 38-50, steps left toward the tail 50-59."""
    dx, dy = CM.arrive(f); dx = STOP + (dx + 0)                                            # arrive() ends at 0: the stop is STOP
    # 16 Dec (audit 2): he sees it coming and is up before it stops, so he reads as standing behind it, not in it;
    # surprise (12-23) -> recognition (24-31) -> the optimistic smile (32-); the step left toward the tail 50-59
    face = 'hopeful' if f < 12 else 'disbelief' if f < 24 else 'mmr_dawn' if f < 32 else 'mmr_hopeful'
    if f < 12: kw = dict(hoody='seated', hoody_expr=face)
    else:
        p = dict(t=min(1, (f - 12) / 12), step=0.0, dir=-1)
        if f >= 42:                                                                         # 16 Dec: he walks off left along the steps, behind the car, out of frame (round its tail)
            u = (f - 42) / 17; p['wx'] = -560 * (u ** 1.3); p['gz'] = -14
            sw = math.sin(2 * math.pi * (f - 42) / 10); x = 330 + p['wx']; gy = g3.FEET_Y + 10
            if sw > 0: p['stepL'] = (x - 50 * s - 30 * s * sw, gy - 22 * s - 20 * s * sw)
            else: p['stepR'] = (x + 52 * s + 30 * s * sw, gy - 22 * s + 20 * s * sw)
        g3.HOODY6[0] = p; kw = dict(hoody='rise', hoody_expr=face)
    z = lerp(*CAM6, ease(min(1, max(0, (f - 12) / 24))))
    g3.CAR_DY[0] = dy; g3.WHEEL_T[0] = dx / CM.RPX
    def M(c):
        try: g3.T3_frame('drive', car_dx=dx, **kw)
        finally: g3.CAR_DY[0] = 0.0; g3.WHEEL_T[0] = 0.0
    return g4.vector(lambda c: M(c)), z


def shot8(f):
    """75 frames: he walks in from the car's tail (0-11, two steps), then M2's frames 0.. (its hold trimmed); the camera
    eases in on the cup and coin 30-74."""
    if not g3._M2:
        import coin_m2; g3._M2.extend(coin_m2.poses())
    m = max(0, f - WALK); ph, o = g3._M2[min(m, len(g3._M2) - 1)]; o = dict(o)
    if f < WALK:
        t = ease(f / WALK); o['hoody_dx'] = WALK_FROM * (1 - t)
        ph_ = 2 * math.pi * f / 9; sw = math.sin(ph_)                                       # two strides
        x = HX + o['hoody_dx']; gy = 1900
        if sw > 0: o['stepR'] = (x + 56 * s + 26 * s * sw, gy - 22 * s - 26 * s * sw)
        else: o['stepL'] = (x - 50 * s - 26 * s * sw, gy - 22 * s + 26 * s * sw)
    z = lerp(*CAM8, ease(min(1, max(0, (f - 30) / 44))))
    def M(c):
        g3.OVR.clear(); g3.OVR.update(o)
        old, old3 = g3._car9_flags(True)
        try: g3._T3_frame(ph)
        finally:
            g3.OVR.clear()
            for k_, v_ in old.items(): getattr(g3, k_)[0] = v_
            g3.C3.CUSHIONS[0], g3.C3.FAR_SEAT_DX[0], g3.C3.STACK_LAYERS[0], g3.P.CUP_P4[0] = old3
    return g4.vector(lambda c: M(c)), z


DEAD9 = ['deadpan']


END9 = 110                                                                                # the car's pull-away: as far as it can go with the coin still in frame (the match cut to the slot)


def shot9(f):
    """45 frames, continuous with shot 8's end (17 Dec): the same M2 end pose; Hoody's cup comes down over 0-10,
    his face aghast -> deadpan (6); the car squats and pulls away to END9 while the camera widens from 8's close-up."""
    if not g3._M2:
        import coin_m2; g3._M2.extend(coin_m2.poses())
    ph, o = g3._M2[-1]; o = dict(o)
    dx, dy = CM.leave(f, end_dx=END9)
    u = ease(min(1, f / 10)); cup0 = g3.P4_CUP[0]; o['cup'] = (cup0[0] - 25 * u, cup0[1] + 150 * u)   # the cup sinks to his hip
    o['face'] = 'aghast' if f < 6 else DEAD9[0]; o['gz'] = 6 if f < 6 else 10
    import coin_m2 as M2_, hoody_arm_keys as HK                                                   # his free hand comes down from 'Seriously?' with the cup (no pop at the cut)
    k0, k1 = HK.KEYS[64], HK.KEYS[0]; od, ed = k0[0] + (k1[0] - k0[0]) * u, HK.no_gap(k0[1] + (k1[1] - k0[1]) * u)
    Hh, Eh = HK.arm_key(M2_.shL, M2_.s, od, ed)
    o['freeBd'] = min((-1, 1), key=lambda b_: math.hypot(*(p - q for p, q in zip(g3.CV.F.ik2(M2_.shL, Hh, 112 * M2_.s, 104 * M2_.s, b_)[0], Eh))))
    o['freeL'] = (Hh, 'palm' if u < .5 else None)
    def M(c):
        g3.OVR.clear(); g3.OVR.update(o); g3.CAR_DY[0] = dy; g3.WHEEL_T[0] = (dx + STOP) / CM.RPX
        old, old3 = g3._car9_flags(True)
        try: g3._T3_frame(ph, car_dx=dx)
        finally:
            g3.OVR.clear(); g3.CAR_DY[0] = 0.0; g3.WHEEL_T[0] = 0.0
            for k_, v_ in old.items(): getattr(g3, k_)[0] = v_
            g3.C3.CUSHIONS[0], g3.C3.FAR_SEAT_DX[0], g3.C3.STACK_LAYERS[0], g3.P.CUP_P4[0] = old3
    return g4.vector(lambda c: M(c)), lerp(CAM8[1], CAM8[0], ease(min(1, max(0, (f - 6) / 26))))


def still(fn, f):
    M, z = fn(f); return g4.render((0, '', M, z, 'ITS MONEY', {}, [], False))[0]


if __name__ == '__main__':
    from PIL import Image, ImageDraw, ImageFont
    F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 24)
    keys = [(shot6, '6', f) for f in (0, 14, 24, 33, 44, 59)] + [(shot8, '8', f) for f in (0, 12, 40, 48, 74)] + [(shot9, '9', f) for f in (0, 20, 44)]
    tiles = []
    for fn, n, f in keys:
        S = still(fn, f); S.write_to_png('/tmp/sb.png'); im = Image.open('/tmp/sb.png').convert('RGB').resize((270, 480))
        t = Image.new('RGB', (270, 515), (235, 235, 235)); t.paste(im, (0, 35)); ImageDraw.Draw(t).text((5, 5), '%s F%d' % (n, f), fill=(0, 0, 0), font=F); tiles.append(t)
    sh = Image.new('RGB', (7 * 276, 2 * 520), (235, 235, 235))
    for i, t in enumerate(tiles): sh.paste(t, ((i % 7) * 276, (i // 7) * 520))
    sh.save(os.path.join(HERE, 'stage9/street_b_keys.png')); print('ok')
