"""MMR v6 part 1: a 10 fps strip of shots 6 and 7 and the seam into frame 0 (shot 1 F0-6), plus the per-frame change
across shot 7's push and the seam (30 fps). Stills only, no render.  python3 strip_6_7.py -> keys/p1_strip_6_7_seam.png"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import numpy as np
from PIL import Image, ImageDraw
import shot6 as S6x, shot7 as S7x, g4, g2


def shot1(f):
    import s6_strip as S6
    g2.PREV_POSE[0] = None; g4.master(lambda: g2.panel_A('slot')); cam0 = g4.seam_cam(g2.CLAW0[0])
    import animatic as A_, h1; A_.alive(f)
    return h1.shot1_frame(f, cam0)[0]


def png(S):
    S.write_to_png('/tmp/st.png'); return Image.open('/tmp/st.png').convert('RGB')


def main():
    S7x.frame0()
    tiles = []
    for f in range(0, 60, 3):
        tiles.append(('6 F%d' % f, png(S6x.render(f)[0])))
    seq = []
    for f in range(0, 54):
        M, z = S7x.frame(f); im = png(g4.render((7, '', M, z, S7x.label(f), {}, [], False))[0]); seq.append(im)
        if f % 3 == 2 or f == 53: tiles.append(('7 F%d' % f, im))
    for f in range(0, 7):
        im = png(shot1(f)); seq.append(im)
        if f % 3 == 0: tiles.append(('1 F%d%s' % (f, ' SEAM' if f == 0 else ''), im))
    a = [np.asarray(x.resize((270, 480)), np.int16) for x in seq]
    ch = [float(np.abs(a[i + 1] - a[i]).mean()) for i in range(len(a) - 1)]
    print('shot 7 F20-53 then seam (mean |diff| per frame, 270 px):')
    print(' '.join('%d:%.1f' % (20 + i, v) for i, v in enumerate(ch[20:])))
    cols = 14; tw, th = 135, 240; rows = (len(tiles) + cols - 1) // cols
    sh = Image.new('RGB', (cols * tw, rows * (th + 18)), 'white'); d = ImageDraw.Draw(sh)
    for i, (t, im) in enumerate(tiles):
        x, y = (i % cols) * tw, (i // cols) * (th + 18); sh.paste(im.resize((tw, th)), (x, y + 18)); d.text((x + 3, y + 3), t, fill='red' if 'SEAM' in t else 'black')
    out = os.path.join(HERE, 'keys', 'p1_strip_6_7_seam.png'); sh.save(out); print(out)


if __name__ == '__main__':
    main()
