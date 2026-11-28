"""Every Failure - frame 0 v4 (premise v3, 28 Nov): a still for approval, next to the locked v3 frame.
What changed (Tomas, /grill-me, all a):
- set: no Giza. A "motivational poster" world - sunrise, far mesas, the cliff and the chasm.
- Eva: yellow summer dress (the rig's dress outfit, bare arms), same curls and hoops, no scarf; an iced drink with a straw;
  she WATCHES him (hand on hip), she no longer holds an arm out.
- Hoody glances at her from under the rock: he is doing this for her.
- MY AI already wears a gold medal: the loop's planted detail (this is not his first lap).
Writes frame0_v4.png and frame0_v4_pries_po.png. frame0.py is untouched."""
import os, sys, math, cairo
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import frame0 as F
from frame0 import W, H, GL, CX0, CX1, K, R, E, A, INK, WHITE, hx, ell, rr, fs, txt, limb, GOLD, YEL

def backdrop(c, f=0):
    g = cairo.LinearGradient(0, 0, 0, GL); g.add_color_stop_rgb(0, *hx('ffc48a')); g.add_color_stop_rgb(.55, *hx('ffe2a8')); g.add_color_stop_rgb(1, *hx('fff3cf'))
    c.rectangle(0, 0, W, GL); c.set_source(g); c.fill()
    sx, sy = 600, GL - 170                                                      # the sun, rising behind the far bank (between the two faces)
    for k in range(12):                                                         # soft rays
        a0 = -math.pi + k * math.pi / 12 + .04; a1 = a0 + math.pi / 24
        c.move_to(sx, sy); c.line_to(sx + 1500 * math.cos(a0), sy + 1500 * math.sin(a0)); c.line_to(sx + 1500 * math.cos(a1), sy + 1500 * math.sin(a1)); c.close_path()
        c.set_source_rgba(1, 1, 1, .10); c.fill()
    for r, a in ((230, .18), (170, .3), (118, 1)): ell(c, sx, sy, r, r); c.set_source_rgba(*hx('fff7c2'), a); c.fill()
    for pts, col in (([(0, GL - 150), (0, GL - 250), (90, GL - 262), (150, GL - 330), (300, GL - 336), (350, GL - 250), (470, GL - 240), (520, GL - 150)], 'f3c79a'),
                     ([(640, GL - 150), (700, GL - 236), (800, GL - 244), (850, GL - 300), (1000, GL - 306), (1040, GL - 250), (1080, GL - 246), (1080, GL - 150)], 'f0c092'),
                     ([(300, GL - 150), (380, GL - 196), (520, GL - 200), (600, GL - 176), (760, GL - 180), (820, GL - 150)], 'f7d7ad')):
        c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.close_path(); c.set_source_rgb(*hx(col)); c.fill()   # far mesas: flat, hazed, no outlines
    c.rectangle(0, GL - 150, W, 150); c.set_source_rgb(*hx('f6dcae')); c.fill()                                    # the far plain
    for x, y, w in ((120, 470, 130), (640, 600, 100)):                          # two small clouds, clear of the faces and the sign
        for dx, r in ((-w * .4, w * .28), (0, w * .38), (w * .42, w * .26)): ell(c, x + dx, y, r, r * .62); c.set_source_rgba(1, 1, 1, .7); c.fill()
    c.rectangle(0, GL, W, H - GL); c.set_source_rgb(*F.SAND); c.fill()
    c.move_to(0, GL); c.line_to(W, GL); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()

def iced(c, x, y, s):
    """Her iced drink: a tall clear cup, orange inside, a lid and a straw (replaces the coffee cup)."""
    c.move_to(x - 24 * s, y - 62 * s); c.line_to(x + 24 * s, y - 62 * s); c.line_to(x + 18 * s, y + 14 * s); c.line_to(x - 18 * s, y + 14 * s); c.close_path(); fs(c, hx('fff6e6'), max(3, 5 * s))
    c.move_to(x - 21 * s, y - 34 * s); c.line_to(x + 21 * s, y - 34 * s); c.line_to(x + 17 * s, y + 10 * s); c.line_to(x - 17 * s, y + 10 * s); c.close_path(); c.set_source_rgb(*hx('ff9d3c')); c.fill()
    rr(c, x - 28 * s, y - 70 * s, 56 * s, 12 * s, 5 * s); fs(c, WHITE, max(3, 4 * s))
    c.move_to(x + 4 * s, y - 66 * s); c.line_to(x + 16 * s, y - 112 * s); c.set_source_rgb(*INK); c.set_line_width(9 * s); c.stroke()
    c.move_to(x + 4 * s, y - 66 * s); c.line_to(x + 16 * s, y - 112 * s); c.set_source_rgb(*hx('33bfff')); c.set_line_width(4.5 * s); c.stroke()

def eva_dress(c, x, gy, s, expr='evacalm', sip=0.0, gaze=0, tilt=0, pose='hip', **kw):
    """Eva in the yellow summer dress with bare arms and the iced drink (the series rig, its dress outfit; arm colour and cup patched)."""
    mod = sys.modules[E.eva.__module__]; o_limb, o_coffee = mod.limb, mod.coffee
    def bare(cc, pts, w, col, *a, **k): return o_limb(cc, pts, w * (.84 if col == mod.COAT else 1), mod.SKIN_E if col == mod.COAT else col, *a, **k)
    mod.limb, mod.coffee = bare, iced
    try: return E.eva(c, x, gy, s, expr, sip=sip, gaze=gaze, tilt=tilt, leash=False, pose=pose, outfit='dress', **kw)
    finally: mod.limb, mod.coffee = o_limb, o_coffee

def medal(c, x, gy, s, rot=0):
    """MY AI's gold medal on a blue-and-red ribbon (robot space: body top y 85, chest light at 150)."""
    c.save(); c.translate(x, gy); c.rotate(rot); c.translate(0, -280 * s); c.scale(s, s)
    for q, col in ((-1, '33bfff'), (1, 'd63a32')):
        c.move_to(q * 46, 88); c.line_to(q * 24, 88); c.line_to(q * 2, 134); c.line_to(q * 16, 140); c.close_path(); fs(c, hx(col), 5)
    ell(c, 0, 150, 34, 34); fs(c, GOLD, 6); ell(c, 0, 150, 22, 22); c.set_source_rgb(*hx('ffe27a')); c.fill()
    txt(c, '1', 0, 151, 34, hx('a8780f'), lw=0)
    c.restore()

def draw(f=0, teeter=.09):
    S = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(S)
    backdrop(c, f); F.chasm(c)
    F.rock(c, 60, GL - 34, .4, ''); F.rock(c, 118, GL - 26, .3, '')
    hs, hx_, ex = .85, 315, 890
    F.success_sign(c, 845, 470, 0)
    F.shadow(c, ex, 70); eva_dress(c, ex, GL, .85, 'evacalm', sip=.3, gaze=-14, tilt=-.05, pose='hip')     # she watches him, drink in hand
    F.shadow(c, 122, 70); A.myai(c, 122, GL, .85 * 1.1, eye='open', look=(14, -12), arms=('down', 'down')); medal(c, 122, GL, .85 * 1.1)
    F.shadow(c, hx_ + 10, 95)
    c.save(); c.translate(hx_, GL); c.rotate(teeter); c.translate(-hx_, -GL)
    rs = 1.25 * hs; rc = (hx_ + 10, GL - 300 * hs - 326 * hs - 200 * hs)
    F.rock(c, rc[0], rc[1], rs, 'FAIL', rot=-.06, ty=-34)
    o_face = K.face
    def face(cc, expr, gaze=0, *a, **k): return o_face(cc, expr, 16, *a, **k)                 # his eyes go to her: is she watching?
    K.face = face
    try: hands = F.braced_hoody(c, hx_, hs, f, rc, rs, teeter)
    finally: K.face = o_face
    ell(c, rc[0], rc[1] + 92 * rs + 6, 120 * rs, 20 * rs); c.set_source_rgba(0, 0, 0, .16); c.fill()
    F.sweat(c, hx_ + 150 * hs, GL - 300 * hs - 326 * hs - 20 * hs, hs)
    c.restore()
    F.topbar(c, 'HIS SUCCESS')
    return S, hands, rc

if __name__ == '__main__':
    S, hands, rc = draw(); S.write_to_png(os.path.join(HERE, 'frame0_v4.png'))
    old = F.draw()[0]
    P = cairo.ImageSurface(cairo.FORMAT_RGB24, W * 2 + 40, H + 90); c = cairo.Context(P); c.set_source_rgb(.2, .2, .2); c.paint()
    for i, (s_, t) in enumerate(((old, 'PRIES (v3, uzrakintas)'), (S, 'PO (v4: be Egipto, Eva su suknele, medalis)'))):
        c.set_source_surface(s_, i * (W + 40), 90); c.paint(); txt(c, t, i * (W + 40) + W / 2, 46, 52, WHITE, lw=0)
    P.write_to_png(os.path.join(HERE, 'frame0_v4_pries_po.png')); print('ok')
