"""MMR v6 part 1, shots 4 -> 5 (21 Dec, Tomas "proceed"; PLAN.md rows 4-5): his palm, still up in the empty room, turns
over into a begging hand (shot 4, 1.0 s) and the cut matches it to the same hand, the same screen place and size, now
holding the cup on the church steps; shot 5 pulls back to the steps (1.4 s). Coded hands first (stills to Tomas); the
Gemini hand H3 goes on after.

  shot 4, 30 frames: F0-6 the palm held up (doubt); F6-22 the arm lowers forward and the hand turns over ('fan' -> 'palm'
          at F14), the face falls (doubt -> sheepish); F22-29 held, the camera ending on the hand at P with zoom ZE
  shot 5, 42 frames: F0 the cup hand at P with zoom ZE (one size rule: both are HS); F0-30 the pull back to the steps
          at camera 1; F30-41 held (the coin is part 2's).
  python3 shot4_5.py        key stills -> keys/shot4_5_stills.png
"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__)); V5 = os.path.join(HERE, '..', '..', 'v5'); sys.path.insert(0, V5)
import cairo
import g2, g3, g4

N4, N5 = 30, 42
P = (540, 1100); ZE = 3.6
UP, BEG = (100, -70), (150, -20)                                                       # the palm's offset from the shoulder: up (shot 3's HF) -> forward, low, begging


def ease(x): x = min(1, max(0, x)); return x * x * (3 - 2 * x)


def lerp(a, b, t): return tuple(x + (y - x) * t for x, y in zip(a, b))


def _wrist(draw):
    """The palm's wrist in master px (camera 1): the panel drawn once with g2's recording hook."""
    g2.STEPS_HANDS[0] = []; g2.STEPS_DEV[0] = True
    try: S = cairo.ImageSurface(cairo.FORMAT_RGB24, 1080, 1920); draw(cairo.Context(S)); W = list(g2.STEPS_HANDS[0])
    finally: g2.STEPS_HANDS[0] = None; g2.STEPS_DEV[0] = False
    return W


def cam_on(wr, z):
    """The camera whose zoom is z and that puts the master point wr at the screen point P."""
    return (z, wr[0] - (P[0] - 540) / z, wr[1] - (P[1] - 960) / z)


def pose4(f):
    t = ease((f - 6) / 16)
    return lerp(UP, BEG, t), ('fan' if f < 14 else 'palm'), ('doubt' if f < 12 else 'sheepish')


def draw4(f):
    off, shape, expr = pose4(f)
    def d(c):
        old, olds = g4.HF[0], g4.HF_SHAPE[0]; g4.HF[0] = off; g4.HF_SHAPE[0] = shape
        try: g4.m_home_highfive(c, robot=False, expr=expr)
        finally: g4.HF[0] = old; g4.HF_SHAPE[0] = olds
    return d


def shot4(f):
    d = draw4(f); wr = _wrist(draw4(N4 - 1))[0][0]
    z = lerp((1.0, 540, 960), cam_on(wr, ZE), ease(f / (N4 - 1)) ** 1.6)
    return d, z


SWAP = .85                                                                            # the cup leaves the palm for the fist while the forearm is still level (at .5 it hung off a downturned palm)
OUT5 = (6, 26)                                                                         # B (Tomas 21 Dec): F0-6 the cup held out on his palm (shot 4's begging hand), F6-26 lowered to his knee


COIN = (26, 35)                                                                        # round 2 (audits: the coin hand froze and vanished): F26 the flick, F35 in the cup
OUTH = (34, 41)                                                                        # the passer-by's hand withdraws off the right edge


def coin_key(f):
    """v5 g3.T2's key 0 (the passer-by's hand holding the coin) made to play: the coin arcs from the hand into the cup
    mouth (F26-35), then the hand withdraws (F34-41); his face sheepish -> hopeful as it lands. g3's own pieces, v5 untouched."""
    import math, props as P
    S, c = g3.frame('street'); landed = f >= COIN[1]
    mouth = g3.hoody_on_steps(c, 'coin' if landed else 'empty', 'hopeful' if landed else 'sheepish', gaze=(10 if COIN[0] <= f < COIN[1] else 0))
    y = g3.SEAT_Y - 260; c.save(); c.translate(260 * ease((f - OUTH[0]) / (OUTH[1] - OUTH[0])), 0)
    g3.passer_hand(c, y, (g3.W - 250, y - 30) if f < COIN[0] else None); c.restore()
    if COIN[0] <= f < COIN[1]:
        t = (f - COIN[0]) / (COIN[1] - COIN[0]); a = (g3.W - 250, y - 30); b = (mouth[0], mouth[1] - 6)
        x = a[0] + (b[0] - a[0]) * t; yy = a[1] + (b[1] - a[1]) * t - 150 * math.sin(math.pi * t)   # a small arc, down into the mouth
        P.coin(c, x, yy, .9)
    g3.SC.F.topbar(c, 'ITS MONEY'); return S


def shot5(f):
    u = 1 - ease((f - OUT5[0]) / (OUT5[1] - OUT5[0]))
    g2.STEPS_BEG[0] = dict(t=u, off=BEG, swap=SWAP) if u > 0 else None
    try: M = g4.master(lambda: coin_key(f))
    finally: g2.STEPS_BEG[0] = None
    wr = _cup_wrist(1.0)
    z = lerp(cam_on(wr, ZE), (1.0, 540, 960), ease(min(1, f / 30)))
    return M, z


_CW = []


def _cup_wrist(t=1.0):
    """Shot 5's cup hand wrist in master px at the hold out t (1: on the palm, as F0): T2's first key drawn with the
    recording hook (device px; its first pair)."""
    if not _CW:
        g2.STEPS_HANDS[0] = []; g2.STEPS_DEV[0] = True; g2.STEPS_BEG[0] = dict(t=t, off=BEG)
        try: g4.master(lambda: g3.T2()[0][1]); _CW.append(g2.STEPS_HANDS[0][1][0])
        finally: g2.STEPS_HANDS[0] = None; g2.STEPS_DEV[0] = False; g2.STEPS_BEG[0] = None
    return _CW[0]


def still(fs4=(0, 8, 14, 18, 22, 29), fs5=(0, 10, 20, 30)):
    from PIL import Image
    ims = []
    for f in fs4:
        d, z = shot4(f); S, fl = g4.render((4, 'F%d' % f, d, z, 'ITS MONEY', {}, [], False)); ims.append(('4 F%d' % f, S))
    for f in fs5:
        M, z = shot5(f); S, fl = g4.render((5, 'F%d' % f, M, z, 'ITS MONEY', {}, [], False)); ims.append(('5 F%d' % f, S))
    sh = Image.new('RGB', (len(ims) * 270, 480 + 30), 'white')
    from PIL import ImageDraw; dr = ImageDraw.Draw(sh)
    for i, (lab, S) in enumerate(ims):
        S.write_to_png('/tmp/k.png'); sh.paste(Image.open('/tmp/k.png').convert('RGB').resize((270, 480)), (i * 270, 30)); dr.text((i * 270 + 6, 8), lab, fill='black')
    out = os.path.join(HERE, 'keys', 'shot4_5_stills.png'); sh.save(out); return out


if __name__ == '__main__':
    print(still())
