"""MMR v6 part 2, shot 9 (21 Dec, Tomas "proceed"; PLAN.md row 9: 1.1 s): the car pulls away with the coin; Hoody turns
his cup over his palm: nothing (a callback to the piggy shake). v5 stage9/street_b.shot9 is the base (the car leaving,
the camera widening from shot 8's close-up, his 'Seriously?' hand coming down); new: the cup stays at his chest and is
turned over about his fist while the free hand comes up under its mouth, palm up; a small shake; nothing falls.

  F0-8    v5's start: the car squats and goes; the free hand comes down from 'Seriously?'; the cup sinks a little
  F8-18   the cup turns over (0 -> -pi) about the fist; the free hand rises under the mouth, palm up
  F18-26  two small shakes of the upturned cup; nothing
  F26-32  held: deadpan
  python3 shot9.py      key stills -> keys/shot9_stills.png
"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__)); V5 = os.path.join(HERE, '..', '..', 'v5')
sys.path.insert(0, V5); sys.path.insert(0, os.path.join(V5, 'stage9')); sys.path.insert(0, os.path.join(HERE, '..', 'gemini_hands'))
import g2, g3, g4, street_b as SB, car_moves as CM

N = 33
FLIP = [False]                                                                          # 21 Dec, Tomas B: no flip (the coded arms broke the elbows); v5 shot 9 played in 33 frames. True = the flip attempt
CUP_DN = [10]                                                                          # px the cup comes down to his belly for the flip (Gemini H7 t1 pose: fist and palm before the belly, elbows at his sides)
LAST = {}
EXTRA = {}                                                                              # extra overrides for this frame (h7: cup_hide)
CUP_IN = 120                                                                            # px the cup comes in toward his middle for the flip (held out right, the free hand could not reach it)
def ease(x): x = min(1.0, max(0.0, x)); return x * x * (3 - 2 * x)           # clamped (street_b.ease is not)


def lerp(a, b, t): return tuple(x + (y - x) * t for x, y in zip(a, b))


def _base(f):
    """v5 shot 9's overrides at local frame f (the car, the face, the free hand coming down), the cup kept at his chest."""
    if not g3._M2:
        import coin_m2; g3._M2.extend(coin_m2.poses())
    ph, o = g3._M2[-1]; o = dict(o)
    dx, dy = CM.leave(min(f * 45 / N, 44), end_dx=SB.END9)                                  # v5's 45 frames of the car, played in 33
    u = ease(min(1, f / 8)); cup0 = g3.P4_CUP[0]; t = ease((f - 6) / 10)
    o['cup'] = (cup0[0] - 25 * u - CUP_IN * t, cup0[1] + 60 * u + CUP_DN[0] * t)                    # the cup sinks only to his chest (v5: to his hip) and comes in before him, in his free hand's reach
    o['face'] = 'aghast' if f < 6 else ('deadpan' if f >= 26 else 'doubt'); o['gz'] = 6 if f < 6 else 10
    return ph, o, dx, dy, u


def _draw(ph, o, dx, dy):
    def M(c):
        g3.OVR.clear(); g3.OVR.update(o); g3.CAR_DY[0] = dy; g3.WHEEL_T[0] = (dx + SB.STOP) / CM.RPX
        old, old3 = g3._car9_flags(True)
        try: g3._T3_frame(ph, car_dx=dx)
        finally:
            g3.OVR.clear(); g3.CAR_DY[0] = 0.0; g3.WHEEL_T[0] = 0.0
            for k_, v_ in old.items(): getattr(g3, k_)[0] = v_
            g3.C3.CUSHIONS[0], g3.C3.FAR_SEAT_DX[0], g3.C3.STACK_LAYERS[0], g3.P.CUP_P4[0] = old3
    return M


def flip(f):
    """The cup's turn (rad, negative: over toward his free hand) and the shake offset."""
    a = -math.pi * ease((f - 8) / 10)
    sh = 7 * math.sin(2 * math.pi * (f - 18) / 4) if 18 <= f < 26 else 0.0
    return a, sh


def frame(f):
    if not FLIP[0]:
        M, z = SB.shot9(min(44, round(f * 44 / (N - 1)))); return M, z                       # v5 shot 9 (45 frames) in 33
    return _frame_flip(f)


def _frame_flip(f):
    ph, o, dx, dy, u = _base(f)
    g3.CUP_INFO[0] = None
    import cairo
    S0 = cairo.ImageSurface(cairo.FORMAT_RGB24, 1080, 1920); _draw(ph, dict(o), dx, dy)(cairo.Context(S0))   # where the fist and the cup are this frame
    ci = g3.CUP_INFO[0]
    a, sh = flip(f); o['cup_rot'] = a
    o['cup'] = (o['cup'][0], o['cup'][1] + sh); o.update(EXTRA)
    pv, an, CK, s = ci['pivot'], ci['anchor'], ci['CK'], ci['s']
    mouth0 = (an[0], an[1] - 150 * CK); ca, sa = math.cos(a), math.sin(a)
    m = (pv[0] + (mouth0[0] - pv[0]) * ca - (mouth0[1] - pv[1]) * sa, pv[1] + (mouth0[0] - pv[0]) * sa + (mouth0[1] - pv[1]) * ca + sh)
    under = (m[0] - 6 * s, m[1] + 46 * s)                                                     # the palm under the mouth
    import coin_m2 as M2_, hoody_arm_keys as HK                                           # v5's free hand coming down from 'Seriously?' (F0-8)
    k0, k1 = HK.KEYS[64], HK.KEYS[0]; od, ed = k0[0] + (k1[0] - k0[0]) * u, HK.no_gap(k0[1] + (k1[1] - k0[1]) * u)
    Hh, Eh = HK.arm_key(M2_.shL, M2_.s, od, ed)
    t = ease((f - 8) / 10)
    if t <= 0:
        o['freeBd'] = min((-1, 1), key=lambda b_: math.hypot(*(p - q for p, q in zip(g3.CV.F.ik2(M2_.shL, Hh, 112 * M2_.s, 104 * M2_.s, b_)[0], Eh))))
        o['freeL'] = (Hh, 'palm' if u < .5 else None)
    else:
        tgt = lerp(Hh, under, t); o['freeL'] = (tgt, 'palm'); o['freeTs'] = -1                   # up under the mouth, palm up
        o.pop('freeBd', None)                                                                    # rig v1 (21 Dec, Tomas A): the free arm across him, as Gemini H7 g0 was painted on
    LAST.update(under=under, shL=M2_.shL, reach=216 * M2_.s)
    z = lerp(SB.CAM8[1], SB.CAM8[0], ease(min(1, max(0, (f - 4) / 20))))
    return g4.vector(_draw(ph, o, dx, dy)), z


def render(f, label='ITS MONEY'):
    """With Hoody's Gemini hands from shot 8 (H6, h6.py's rule): the other hand H6b while it is up ('Seriously?', wrist
    y < 1540), else H6a; the cup hand H6a. g2.STEPS_HANDS records the wrists at camera 1 (device px) and draws no coded hand."""
    import g2, gcut, h6
    M, z = frame(f); g2.STEPS_HANDS[0] = []; g2.STEPS_DEV[0] = True
    try: g4.render((9, 'F%d' % f, M, (1.0, 540, 960), '', {}, [], False)); W = list(g2.STEPS_HANDS[0])
    finally: g2.STEPS_DEV[0] = False
    M, z = frame(f); g2.STEPS_HANDS[0] = []
    try: S, fails = g4.render((9, 'F%d' % f, M, z, label, {}, [], False))
    finally: g2.STEPS_HANDS[0] = None
    if len(W) == 2:
        gcut.lay(S, h6.D, 'H6b' if W[0][0][1] < h6.UP_Y else 'H6a', W, h6.NAMES, z, only=('other',))
        gcut.lay(S, h6.D, 'H6a', W, h6.NAMES, z, only=('cup',))
    return S, fails


def still(fs=(0, 6, 10, 14, 18, 22, 26, 32)):
    from PIL import Image, ImageDraw
    sh = Image.new('RGB', (len(fs) * 270, 510), 'white'); dr = ImageDraw.Draw(sh)
    for i, f in enumerate(fs):
        S, fl = render(f)
        S.write_to_png('/tmp/s9.png'); sh.paste(Image.open('/tmp/s9.png').convert('RGB').resize((270, 480)), (i * 270, 30)); dr.text((i * 270 + 6, 8), 'F%d' % f, fill='black')
    out = os.path.join(HERE, 'keys', 'shot9_stills.png'); sh.save(out); return out


if __name__ == '__main__':
    print(still())
