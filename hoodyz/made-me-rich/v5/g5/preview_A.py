"""G5 option A preview (nothing saved to the film): both ends of the loop pushed in to 1.6 on the claw, and the $100 in
the cup drawn as frame 0's note (flat, upright, half out) instead of the folded one."""
import os, sys, math, cairo
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, HERE); os.chdir(HERE)
import g4, g2, props as P
W = g4.W
o_cup = P.cup
def cup(c, x, y, k=1.0, state='empty'):
    if state != 'bill': return o_cup(c, x, y, k, state)
    o_cup(c, x, y, k, 'empty')
    c.save(); c.rectangle(-5000, -5000, 10000, 5000 + y - 150 * k + 4); c.clip(); P.bill(c, x + 6, y - 150 * k, .32, math.pi / 2); c.restore()
for m in list(sys.modules.values()):
    try:
        if getattr(m, 'cup', None) is o_cup: m.cup = cup
    except Exception: pass
sh = {str(s[0]): s for s in g4.shots()}
s1 = list(sh['1']); s1[3] = (1.6, 452.8, 984.5); s1[6] = [('MAKE ME RICH!', 'Hoody', (330, 520))]
s14 = list(sh['14']); s14[3] = (1.6, 359, 1320); s14[6] = []
A = g4.render(tuple(s1))[0]; B = g4.render(tuple(s14))[0]
A.write_to_png('g5/A_frame0.png'); B.write_to_png('g5/A_frame719.png')
T = cairo.ImageSurface(cairo.FORMAT_RGB24, 3 * 410 + 20, 740); c = cairo.Context(T); c.set_source_rgb(.85, .85, .85); c.paint()
for i, (S, lab) in enumerate(((A, 'frame 0 (z 1.6)'), (B, 'frame 719 (z 1.6)'), (None, 'overlay 50 %'))):
    c.save(); c.translate(10 + i * 410, 30); c.scale(.375, .375)
    if S is None: c.set_source_surface(A, 0, 0); c.paint(); c.set_source_surface(B, 0, 0); c.paint_with_alpha(.5)
    else: c.set_source_surface(S, 0, 0); c.paint()
    c.restore(); c.set_source_rgb(0, 0, 0); c.set_font_size(20); c.move_to(10 + i * 410, 22); c.show_text(lab)
T.write_to_png('g5/preview_A.png')
