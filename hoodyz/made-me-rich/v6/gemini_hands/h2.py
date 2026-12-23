"""MMR v6 H2 (21 Dec): Hoody's high-five palm in shot 3 = one Gemini cut-out (poses/H2/H2_gemini_t1.jpg, painted on
shot 3 F12, staging A, at 3x). g2.STEPS_HANDS (opt-in) records hoody_arm's wrist and draws no coded palm; the cut rides
that wrist through the shot (the leap included); the camera scales it.

The cut: the painted skin (R-B > 45: not the cream or white robot) and the ink round it; the rig's cuff stays.
  python3 h2.py      builds poses/H2/H2_cut.png + H2_anchor.json and a 3x look at F12
"""
import os, sys, json
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); V5 = os.path.join(HERE, '..', '..', 'v5')
sys.path.insert(0, V5); sys.path.insert(0, os.path.join(V5, 'stage9'))
D = os.path.join(HERE, 'poses', 'H2')
SK = np.array([252, 220, 190]); NAVY = np.array([22, 32, 58])


def wrist(fn):
    """Draw fn (a shot-3 draw function) once on a scratch surface; the palm's wrist (frame px at camera 1)."""
    import cairo, g2
    g2.STEPS_HANDS[0] = []
    try: S = cairo.ImageSurface(cairo.FORMAT_RGB24, 1080, 1920); fn(cairo.Context(S)); W = list(g2.STEPS_HANDS[0])
    finally: g2.STEPS_HANDS[0] = None
    return W


def build():
    import cv2, highfive_t6 as T6
    from PIL import Image
    J = json.load(open(os.path.join(D, 'H2_work.json'))); bx = J['crop_in_frame']; k = J['scale']
    g = np.array(Image.open(os.path.join(D, 'H2_gemini_t1.jpg')).convert('RGB').resize((1440, 1440), Image.LANCZOS)); gi = g.astype(int)
    (wr, d), = wrist(T6.shot3(12)[0])
    wx, wy = (wr[0] - bx[0]) * k, (wr[1] - bx[1]) * k
    skin = ((np.abs(gi - SK).sum(2) < 70) & (gi[..., 0] - gi[..., 2] > 45)).astype(np.uint8)
    n, lab, st, cen = cv2.connectedComponentsWithStats(skin)
    keep = [i for i in range(1, n) if st[i, 4] > 120 and (cen[i][0] - wx) ** 2 + (cen[i][1] - wy) ** 2 < 260 ** 2 and cen[i][1] < wy + 40]
    hand = cv2.morphologyEx(np.isin(lab, keep).astype(np.uint8), cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
    ink = (gi.sum(2) < 90).astype(np.uint8) & cv2.dilate(hand, np.ones((25, 25), np.uint8))
    yy, xx = np.mgrid[0:1440, 0:1440]
    cuff = (np.abs(gi - NAVY).sum(2) < 40) & ((xx - wx) ** 2 + (yy - wy) ** 2 < (26 * k) ** 2)
    hand = hand & ~(cv2.dilate((gi.sum(2) < 90).astype(np.uint8), np.ones((3, 3), np.uint8)) & (1 - cv2.erode(hand, np.ones((25, 25), np.uint8))))  # not the wall through a gap
    edge = (cv2.dilate(hand, np.ones((15, 15), np.uint8)) > 0) & (hand == 0)               # the palm's own outline all round (its edge met the robot's ink)
    g = g.copy(); g[edge] = (16, 18, 30); gi = g.astype(int)
    m = np.maximum(hand, ink); m[edge] = 1; m[((xx - wx) ** 2 + (yy - wy) ** 2 < (26 * k) ** 2) & (hand == 0)] = 0
    a = cv2.GaussianBlur(m.astype(np.float32), (3, 3), 0)
    ys, xs = np.where(a > 0.01); b = (xs.min() - 2, ys.min() - 2, xs.max() + 3, ys.max() + 3)
    Image.fromarray(np.dstack([g, (a * 255).astype(np.uint8)])[b[1]:b[3], b[0]:b[2]], 'RGBA').save(os.path.join(D, 'H2_cut.png'))
    A = dict(wrist_frame=wr, cut_tl_frame=(bx[0] + b[0] / k, bx[1] + b[1] / k), cut_scale=1 / k)
    json.dump(A, open(os.path.join(D, 'H2_anchor.json'), 'w'), indent=1); return A


_S = {}


def lay(S, wr, cam3):
    import cairo, g4
    A = _S.get('A') or _S.setdefault('A', json.load(open(os.path.join(D, 'H2_anchor.json'))))
    if 'cut' not in _S: _S['cut'] = cairo.ImageSurface.create_from_png(os.path.join(D, 'H2_cut.png'))
    z, cx, cy = g4.clamp_cam(*cam3)
    tl = (A['cut_tl_frame'][0] - A['wrist_frame'][0] + wr[0], A['cut_tl_frame'][1] - A['wrist_frame'][1] + wr[1])
    p = g4.cam(tl, z, cx, cy); c = cairo.Context(S); c.translate(*p); c.scale(A['cut_scale'] * z, A['cut_scale'] * z)
    c.set_source_surface(_S['cut'], 0, 0); c.get_source().set_filter(cairo.FILTER_BEST); c.paint()


def draw_in(c, wr, d):
    """Called from g2.hoody_arm in place of the coded palm: the cut drawn into the shot's own context, in its own
    z-order (MY AI's rising hand stays in front of the palm). Shot 3 draws at camera 1, so frame px = master px."""
    import cairo
    A = _S.get('A') or _S.setdefault('A', json.load(open(os.path.join(D, 'H2_anchor.json'))))
    if 'cut' not in _S: _S['cut'] = cairo.ImageSurface.create_from_png(os.path.join(D, 'H2_cut.png'))
    c.save(); c.translate(A['cut_tl_frame'][0] - A['wrist_frame'][0] + wr[0], A['cut_tl_frame'][1] - A['wrist_frame'][1] + wr[1])
    c.scale(A['cut_scale'], A['cut_scale']); c.set_source_surface(_S['cut'], 0, 0); c.get_source().set_filter(cairo.FILTER_BEST); c.paint(); c.restore()


def render(shot):
    """g4.render of a shot-3 tuple (its M is the draw function) with the Gemini palm drawn in place."""
    import g2, g4
    g2.STEPS_HANDS[0] = draw_in
    try: return g4.render(shot)
    finally: g2.STEPS_HANDS[0] = None


if __name__ == '__main__':
    import highfive_t6 as T6
    from PIL import Image
    print(build())
    fn, cam = T6.shot3(12); S, f = render((3, 'F12', fn, cam, 'OUR MONEY', {}, [], False))
    S.write_to_png(os.path.join(D, 'H2_F12_pasted.png'))
    Image.open(os.path.join(D, 'H2_F12_pasted.png')).convert('RGB').crop((440, 820, 700, 1060)).resize((780, 720), Image.NEAREST).save('/tmp/h2_3x.png')
