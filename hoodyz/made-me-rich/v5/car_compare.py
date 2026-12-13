import os, sys, cairo, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); os.chdir(HERE)
import props as P, car2 as C2, car3 as C3
from props import txt, hx, INK, rr, fs
SW, SH = 2600, 2060
S = cairo.ImageSurface(cairo.FORMAT_RGB24, SW, SH); c = cairo.Context(S); c.set_source_rgb(*hx('ece6dc')); c.paint()
txt(c, 'RED CAR: V2 vs V3 (polish round 2 of 2)', SW / 2, 60, 46, INK); k = 1.6
for i, (lab, fn, M) in enumerate((('V2', C2.car2, C2), ('V3', C3.car3, C3))):
    Y = 140 + i * 900; rr(c, 30, Y, SW - 60, 860, 18); fs(c, hx('fffaf2'), 3); txt(c, lab, 120, Y + 40, 34, INK)
    gy = Y + 720; rep = {}; fn(c, 900, gy, k, report=rep); print(lab, rep)
    P.C.CV.eva2(c, 1720, gy, M.E * k / 826, 'evacalm')
    if i == 1:
        # without the robot, at feed size, colour and black
        for j, black in enumerate((False, True)):
            T = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1400, 500); t = cairo.Context(T); C3.car3(t, 700, 460, 1.6, with_driver=False)
            if black: a = np.ndarray((500, T.get_stride() // 4, 4), np.uint8, T.get_data()); a[..., :3] = 0; T.mark_dirty()
            c.save(); c.translate(1980, Y + 120 + j * 300); rr(c, 0, 0, 520, 240, 12); fs(c, hx('ffffff'), 2); c.scale(.36, .36); c.set_source_surface(T, 20, 80); c.paint(); c.restore()
        txt(c, 'without the robot, small: colour / silhouette', 2240, Y + 700, 20, hx('4b5563'))
        c.select_font_face('Lilita One'); c.set_font_size(20); c.set_source_rgb(*hx('1f7a3a'))
        it = ['%s %.2f' % (n.replace('_', ' '), v) for n, v in C3.RATIOS.items()]
        c.move_to(1900, Y + 750); c.show_text('   '.join(it[:4])); c.move_to(1900, Y + 782); c.show_text('   '.join(it[4:]))
S.write_to_png('props/mmr5_car_v2_v3.png')
