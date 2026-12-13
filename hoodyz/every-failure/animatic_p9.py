"""Every Failure - animatic p9 (29 Nov): p8 re-timed to Tomas's guru takes (recordings 67-69). Real line lengths set the timeline:
his motto "Every failure... makes success." runs to 3.5 s and his drawn-out "Success!" is 1.8 s, so the hero pose grows from
0.27 s to 1.6 s (he savours it, leaning back, while the robot trots past from 4.5 s) and everything after moves 40 frames later.
The bubbles follow the voices (drawn here, by film time; the motto bubble says BUILDS: Tomas re-recorded it with that word (recording 70)). 11.3 s, 340 frames.
animatic_p8.py untouched: this file draws p8's frames at re-mapped (fractional) times."""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import animatic_p8 as A8
from animatic_p6 import ss, seg, lerp, HS7, AS7, HX, GL, DY, TOP_STEP
import keyposes_v11 as K11
from keyposes import TL
import cairo

HOLD_AT, HOLD_SRC, D = 88, 8, 40              # p8's 88-96 (the hero pose) drawn over 48 frames
NF = A8.NF + D

def m_of(n):
    if n < HOLD_AT: return n
    if n < HOLD_AT + HOLD_SRC + D: return HOLD_AT + (n - HOLD_AT) * HOLD_SRC / (HOLD_SRC + D)
    return n - D

_orig_hoody = A8.hoody_at
def hoody_at(c, m):
    """The hero pose savoured: a slow lean back and up on his toes while he says it, back to p8's pose by the end."""
    if HOLD_AT <= m < HOLD_AT + HOLD_SRC:
        k = math.sin(math.pi * (m - HOLD_AT) / HOLD_SRC)
        import frame0 as F; import cast_v7 as CV
        F.shadow(c, HX + 8, 74, GL); c.save(); c.translate(HX, GL); c.rotate(-.07 * k); c.translate(-HX, -GL - 8 * k)
        CV.hoody2(c, HX, GL, HS7, 'happy', 'light', gaze=0, arms=('pocket', 'diag2')); c.restore(); return
    return _orig_hoody(c, m)
A8.hoody_at = hoody_at

# the voices (film seconds) and their bubbles (film frames)
LINES = [('every', 0.05), ('makes', 1.62), ('success_tail', 2.42), ('success', 3.75), ('wedidit', 5.7), ('tada', 7.40)]
PUSH_IN_N = (A8.PUSH_IN[0] + D, A8.PUSH_IN[1] + D)

def draw(n, with_bubbles=True, bar=True):
    if n == NF - 1: return draw(0, with_bubbles, bar)                   # the seam
    m = m_of(n)
    S = A8.draw(m, with_bubbles=False, bar=bar)
    if not with_bubbles: return S
    c = cairo.Context(S); ear = K11.ear()
    z, wx, wy = A8.cam(m); T = lambda p: ((p[0] - wx) * z, (p[1] - wy) * z)
    zz = 1 + .45 * ss(seg(m, A8.PUSH_IN[0], A8.PUSH_IN[0] + 6)) * (1 - ss(seg(m, A8.PUSH_IN[1] - 6, A8.PUSH_IN[1]))) if A8.PUSH_IN[0] <= m < A8.PUSH_IN[1] else 1
    P_ = lambda p: (A8.A6.PUSH[0] + (p[0] - A8.A6.PUSH[0]) * zz, A8.A6.PUSH[1] + (p[1] - A8.A6.PUSH[1]) * zz)
    hy = GL - DY - 300 * HS7 - 332 * HS7
    if 2 <= n < 44:
        k = 1 - ss(seg(m, 4, 22)); TL.bubble(c, ['EVERY FAILURE...'], n - 2, T(ear), cy=lerp(1000, 800, k), cx=lerp(640, 700, k), size=lerp(48, 58, k), bend=-.1)
    elif 44 <= n < 106: TL.bubble(c, ['...BUILDS SUCCESS!'], n - 44, ear, cy=1000, cx=640, size=48, bend=-.1)
    elif 112 <= n < 166: TL.bubble(c, ['SUCCESS!'], n - 112, (HX - 10, hy - 110 * HS7), cy=560, cx=250, size=56, bend=.05)
    elif 170 <= n < 200: TL.bubble(c, ['WE DID IT!'], n - 170, P_((A8.LIP - 40 * AS7, GL - DY - 375 * AS7 - TL.GAP)), cy=560, cx=640, size=58, bend=-.1)
    elif 220 <= n < 246: TL.bubble(c, ['TA-DA!'], n - 220, (545 - 130 * HS7 - TL.GAP, hy + 30 * HS7), cy=520, cx=330, size=56, bend=.05)
    return S

if __name__ == '__main__':
    from PIL import Image, ImageDraw
    W, H = 1080, 1920
    def img(S, w): return Image.frombuffer('RGBA', (W, H), bytes(S.get_data()), 'raw', 'BGRA', 0, 1).convert('RGB').resize((w, int(w * H / W)))
    fr = list(range(0, NF, 6)); tw = 216; th = int(tw * H / W)
    out = Image.new('RGB', (10 * tw, ((len(fr) + 9) // 10) * (th + 18)), (25, 25, 25)); d = ImageDraw.Draw(out)
    for i, f in enumerate(fr):
        x, y = (i % 10) * tw, (i // 10) * (th + 18); out.paste(img(draw(f), tw), (x, y + 18)); d.text((x + 3, y + 3), '#%d  %.2fs' % (i + 1, f / 30), fill=(255, 255, 0))
    out.save(os.path.join(HERE, 'ap9_sheet.png')); print('sheet')
