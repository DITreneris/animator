"""MMR v6 H7 (21 Dec, Tomas "A"): P2 shot 9, the cup turned over above his empty palm. Gemini H7 g0 (painted on the
rig v1 F22 master: the free arm across him) gives two cuts: 'cup' (the fist and the whole upturned cup, from inside a
box round them) and 'palm' (gcut's skin-and-ink cut). From F18 (the turn done) the rig draws no coded hands and no cup
(g2.STEPS_HANDS list, g3 OVR cup_hide) and the cuts are laid at the rig's wrists (the shake moves the cup's wrist).
  python3 h7.py      builds both cuts and keys/shot9_H7_review.png
"""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__)); V5 = os.path.join(HERE, '..', '..', 'v5'); P2 = os.path.join(HERE, '..', 'part2')
sys.path.insert(0, V5); sys.path.insert(0, os.path.join(V5, 'stage9')); sys.path.insert(0, HERE); sys.path.insert(0, P2)
import numpy as np
import gcut
D = os.path.join(HERE, 'poses', 'H7'); NAMES = ('palm', 'cup'); F_ON = 13                                        # from mid-turn: the cut cup turns the rest of the way (no swap pop at F18)
CUPBOX = (712, 482, 942, 814)                                                            # the fist and cup in the 1440 paint


def wrists_of(f):
    import g2, g4, shot9 as T
    M, z = T.frame(f); g2.STEPS_HANDS[0] = []; g2.STEPS_DEV[0] = True
    try: g4.render((9, 'F%d' % f, M, (1.0, 540, 960), '', {}, [], False)); return list(g2.STEPS_HANDS[0])
    finally: g2.STEPS_HANDS[0] = None; g2.STEPS_DEV[0] = False


def build():
    import cv2
    from PIL import Image
    W = wrists_of(22); A = gcut.build(D, 'H7', W, NAMES)                                 # the palm (and a first cup-hand cut, replaced below)
    J = json.load(open(os.path.join(D, 'H7_work.json'))); bx = J['crop_in_master']; k = J['scale']
    g = np.array(Image.open(os.path.join(D, 'H7_gemini_t1.jpg')).convert('RGB').resize((1440, 1440), Image.LANCZOS)); gi = g.astype(int)
    x0, y0, x1, y1 = CUPBOX; m = np.zeros((1440, 1440), np.uint8); m[y0:y1, x0:x1] = 1
    red = (gi[..., 0] > 150) & (gi[..., 1] < 90) & (gi[..., 2] < 90)
    wr = W[1][0]; wx, wy = (wr[0] - bx[0]) * k, (wr[1] - bx[1]) * k; yy, xx = np.mgrid[0:1440, 0:1440]
    navy = (np.abs(gi - gcut.NAVY).sum(2) < 60) & ((xx - wx) ** 2 + (yy - wy) ** 2 < (34 * k) ** 2)   # the rig's cuff stays the rig's
    m[red | navy] = 0
    n, lab, st, _ = cv2.connectedComponentsWithStats(m); m = (lab == 1 + int(np.argmax(st[1:, 4]))).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8))
    a = cv2.GaussianBlur(m.astype(np.float32), (3, 3), 0); ys, xs = np.where(a > 0.01); b = (xs.min() - 2, ys.min() - 2, xs.max() + 3, ys.max() + 3)
    Image.fromarray(np.dstack([g.astype(np.uint8), (a * 255).astype(np.uint8)])[b[1]:b[3], b[0]:b[2]], 'RGBA').save(os.path.join(D, 'H7_cut_cup.png'))
    A['cup'] = dict(wrist_master=wr, cut_tl_master=(float(bx[0] + b[0] / k), float(bx[1] + b[1] / k)), cut_scale=1 / k)
    json.dump(A, open(os.path.join(D, 'H7_anchor.json'), 'w'), indent=1); gcut._S.clear(); return A


def render(f, label='ITS MONEY'):
    import g2, g4, shot9 as T
    if f < F_ON:
        M, z = T.frame(f); return g4.render((9, 'F%d' % f, M, z, label, {}, [], False))
    W = wrists_of(f); T.EXTRA['cup_hide'] = True
    try:
        M, z = T.frame(f); g2.STEPS_HANDS[0] = []
        try: S, fails = g4.render((9, 'F%d' % f, M, z, label, {}, [], False))
        finally: g2.STEPS_HANDS[0] = None
    finally: T.EXTRA.pop('cup_hide', None)
    gcut.lay(S, D, 'H7', W, NAMES, z, only=('palm',))
    _lay_cup(S, W[1], T.flip(f)[0] + 3.141592653589793, z)
    return S, fails


def _lay_cup(S, w, rot, cam3):
    """The cup cut at the cup wrist, turned by rot (0 = as painted, upside down) about the wrist."""
    import cairo, g4
    A = json.load(open(os.path.join(D, 'H7_anchor.json')))['cup']; wr = w[0]
    if 'cupS' not in gcut._S: gcut._S['cupS'] = cairo.ImageSurface.create_from_png(os.path.join(D, 'H7_cut_cup.png'))
    z, cx, cy = g4.clamp_cam(*cam3); p = g4.cam(wr, z, cx, cy); k = A['cut_scale'] * z
    c = cairo.Context(S); c.translate(*p); c.rotate(rot); c.scale(k, k)
    c.translate((A['cut_tl_master'][0] - A['wrist_master'][0]) / A['cut_scale'], (A['cut_tl_master'][1] - A['wrist_master'][1]) / A['cut_scale'])
    c.set_source_surface(gcut._S['cupS'], 0, 0); c.get_source().set_filter(cairo.FILTER_BEST); c.paint()


if __name__ == '__main__':
    from PIL import Image
    print(build())
    fs = (10, 14, 16, 18, 20, 22, 24, 26, 32); sh = Image.new('RGB', (len(fs) * 216, 384 + 220), 'white')
    for i, f in enumerate(fs):
        S, fl = render(f); S.write_to_png('/tmp/h7f.png'); im = Image.open('/tmp/h7f.png').convert('RGB')
        sh.paste(im.resize((216, 384)), (i * 216, 0)); sh.paste(im.crop((150, 1050, 750, 1650)).resize((216, 216)), (i * 216, 388))
    sh.save(os.path.join(P2, 'keys', 'shot9_H7_review.png')); print('ok')
