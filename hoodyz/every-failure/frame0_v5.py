"""Every Failure - frame 0 v5 (premise v3, 28 Nov): the loop target with the approved pieces.
Hoody v1 (cast_v5) braced under FAIL, eyes on her phone; Eva v2 FILMING him (phone held out in front, two hands - silhouette test 2,
shoot a); the medal hangs on the SUCCESS sign's pole (the prize, Tomas: a); MY AI without a medal; the narrowing crevasse, empty;
bar HIS FAIL. The film's last frame is drawn by this same function (her last photo). Writes frame0_v5.png and frame0_v5_pries_po.png."""
import os, sys, math, cairo
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import frame0 as F, frame0_v4 as F4, keyposes_v8 as K8, cast_v5 as CV
from keyposes import A, GL, HX, HS, AX, AS, EX
from frame0 import W, H, INK, WHITE, hx, ell, fs, txt, GOLD

def pole_medal(c, x=775, y=560, k=1.0):
    """The prize: a big gold medal hung on the sign's left pole by its ribbon."""
    for q, col in ((-1, '33bfff'), (1, 'd63a32')):
        c.move_to(x + q * 4, y - 26 * k); c.line_to(x + q * 30 * k, y + 34 * k); c.line_to(x + q * 12 * k, y + 40 * k); c.line_to(x - q * 6, y - 20 * k); c.close_path(); fs(c, hx(col), 4)
    ell(c, x, y + 74 * k, 44 * k, 44 * k); fs(c, GOLD, 6); ell(c, x, y + 74 * k, 30 * k, 30 * k); c.set_source_rgb(*hx('ffe27a')); c.fill()
    txt(c, '1', x, y + 76 * k, 44 * k, hx('a8780f'), lw=0)

def draw(f=0, flash=0.0, expr='shock'):
    S = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(S)
    K8.set_(c)                                                                     # backdrop, empty crevasse, the pile, the sign
    pole_medal(c)
    F.shadow(c, EX, 70); CV.eva2(c, EX + 40, GL, HS, 'evacalm', pose='out2', gaze=-26, flash=flash)
    F.shadow(c, AX, 60); A.myai(c, AX, GL, AS, eye='open', look=(14, -12))
    F.shadow(c, HX + 10, 95)
    c.save(); c.translate(HX, GL); c.rotate(.07); c.translate(-HX, -GL)            # the weight tips him towards the gap
    hy = GL - 300 * HS - 332 * HS; rc = (HX + 4, hy - 168 * HS)
    hands, _ = CV.hoody2(c, HX, GL, HS, expr, 'light', gaze=18, arms=('brace', 'brace'), rock=rc)
    F.rock(c, rc[0], rc[1], 1.18, 'FAIL', rot=-.06, ty=-30)
    for wr, d in hands: CV.under_grip(c, wr, d, 60 * HS, CV.SKIN_H, 'tips')
    F.sweat(c, HX + 140 * HS, hy - 20 * HS, HS)
    c.restore()
    F.topbar(c, 'HIS FAIL')
    return S

if __name__ == '__main__':
    S = draw(); S.write_to_png(os.path.join(HERE, 'frame0_v5.png'))
    old = F4.draw()[0]
    P = cairo.ImageSurface(cairo.FORMAT_RGB24, W * 2 + 40, H + 90); c = cairo.Context(P); c.set_source_rgb(.2, .2, .2); c.paint()
    for i, (s_, t) in enumerate(((old, 'PRIES (v4)'), (S, 'PO (v5: telefonas, medalis ant stulpo, Hoody v1)'))):
        c.set_source_surface(s_, i * (W + 40), 90); c.paint(); txt(c, t, i * (W + 40) + W / 2, 46, 48, WHITE, lw=0)
    P.write_to_png(os.path.join(HERE, 'frame0_v5_pries_po.png')); print('ok')
