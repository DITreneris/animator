"""MMR v6 H4 (21 Dec): Hoody's two hands on the steps (g2.hoody_steps: the screen-left hand on his knee, the screen-right
hand round the cup) = Gemini cut-outs (poses/H4/H4_gemini_t1.jpg, painted on shot 5's master F195 at 1440/540).
g2.STEPS_HANDS (opt-in) records both wrists in hoody_arm and draws no coded hand; the cup stays the rig's (any state:
empty, coin, bill), the painted fingers lie on its front. Each hand rides its own wrist; the camera scales it.

The cut keeps only the painted skin and the ink round it (dark, sum < 90): not the cup, jeans, cuff or steps under it.
  python3 h4.py      builds poses/H4/H4_cut_{L,R}.png + H4_anchor.json, and a look at shot 5's master
"""
import os, sys, json
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); V5 = os.path.join(HERE, '..', '..', 'v5'); sys.path.insert(0, V5)
D = os.path.join(HERE, 'poses', 'H4')
SK = np.array([252, 220, 190])


def wrists(master_fn):
    import g2, g4
    g2.STEPS_HANDS[0] = []
    try: M = g4.master(master_fn); w = list(g2.STEPS_HANDS[0])
    finally: g2.STEPS_HANDS[0] = None
    return M, w


def build():
    import cv2, g3
    from PIL import Image
    J = json.load(open(os.path.join(D, 'H4_work.json'))); bx = J['crop_in_master']; k = J['scale']
    g = np.array(Image.open(os.path.join(D, 'H4_gemini_t1.jpg')).convert('RGB').resize((1440, 1440), Image.LANCZOS))
    _, W = wrists(lambda: g3.T2()[0][1])
    W = W[:2]                                                                               # g3.T2() draws its three keys; [0] is the first pair
    gi = g.astype(int); skin = ((np.abs(gi - SK).sum(2) < 70) & (gi[..., 0] - gi[..., 2] > 45)).astype(np.uint8)   # skin, not the cream cup (R-B 25)
    yy, xx = np.mgrid[0:1440, 0:1440]; skin[yy < 560] = 0                                    # not his face
    n, lab, st, cen = cv2.connectedComponentsWithStats(skin)
    WX = [((wr[0] - bx[0]) * k, (wr[1] - bx[1]) * k) for wr, d in W]
    own = {0: [], 1: []}                                                                    # each skin piece (palm, each finger) to its nearest wrist
    for i in range(1, n):
        if st[i, 4] < 120: continue
        dd = [(cen[i][0] - x) ** 2 + (cen[i][1] - y) ** 2 for x, y in WX]; j = int(np.argmin(dd))
        if dd[j] < 230 ** 2: own[j].append(i)
    A = {}
    for h, (name, (wr, d)) in enumerate(zip(('L', 'R'), W)):
        wx, wy = WX[h]
        hand = np.isin(lab, own[h]).astype(np.uint8)
        ring = cv2.dilate(hand, np.ones((45, 45), np.uint8))
        ink = (g.astype(int).sum(2) < 90).astype(np.uint8) & ring
        hand = cv2.morphologyEx(hand, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))           # the fingers' inner lines back into the hand
        navy = (np.abs(gi - np.array([22, 32, 58])).sum(2) < 40)
        cuff = navy & ((xx - wx) ** 2 + (yy - wy) ** 2 < (26 * k) ** 2)                       # the rig's cuff stays the rig's
        m = np.maximum(hand, ink); m[cuff & (hand == 0)] = 0
        if name == 'R':                                                                     # v6 shot 5's lowering: the fingers alone (the painted cup body only fits the rest pose)
            a0 = cv2.GaussianBlur(m.astype(np.float32), (3, 3), 0); ys0, xs0 = np.where(a0 > 0.01); b0 = (xs0.min() - 2, ys0.min() - 2, xs0.max() + 3, ys0.max() + 3)
            Image.fromarray(np.dstack([g, (a0 * 255).astype(np.uint8)])[b0[1]:b0[3], b0[0]:b0[2]], 'RGBA').save(os.path.join(D, 'H4_cut_Rf.png'))
            A['Rf'] = dict(dir=d, wrist_master=wr, cut_tl_master=(bx[0] + b0[0] / k, bx[1] + b0[1] / k), cut_scale=1 / k)
        if name == 'R':                                                                     # the cup's body round the fingers is the painted one (the rig's sleeve band showed beside them)
            cream = (np.abs(gi - np.array([238, 230, 214])).sum(2) < 40) & (cv2.dilate(hand, np.ones((71, 71), np.uint8)) > 0) & (yy > 560 + 0)
            top = np.where(hand)[0].min() - 4; cream[:top] = False                          # never the rim or what is in the cup
            m = np.maximum(m, cream.astype(np.uint8))
        a = cv2.GaussianBlur(m.astype(np.float32), (3, 3), 0)
        ys, xs = np.where(a > 0.01); b = (xs.min() - 2, ys.min() - 2, xs.max() + 3, ys.max() + 3)
        Image.fromarray(np.dstack([g, (a * 255).astype(np.uint8)])[b[1]:b[3], b[0]:b[2]], 'RGBA').save(os.path.join(D, 'H4_cut_%s.png' % name))
        A[name] = dict(dir=d, wrist_master=wr, cut_tl_master=(bx[0] + b[0] / k, bx[1] + b[1] / k), cut_scale=1 / k)
    json.dump(A, open(os.path.join(D, 'H4_anchor.json'), 'w'), indent=1); return A


_S = {}


ROTATE = [False]                                                                          # v6 shot 5's lowering (opt-in): turn the cut with the forearm
FINGERS = [False]                                                                         # v6 shot 5's lowering (opt-in): the cup hand without the painted cup body


def lay(S, W, cam3):
    """Lay both hands over a rendered frame S; W = [(wrist, dir) L, R] in master px; cam3 = the shot's (z, cx, cy)."""
    import cairo, g4
    A = _S.get('A') or _S.setdefault('A', json.load(open(os.path.join(D, 'H4_anchor.json'))))
    z, cx, cy = g4.clamp_cam(*cam3)
    for name, (wr, d) in zip(('L', 'Rf' if FINGERS[0] else 'R'), W):
        if name not in _S: _S[name] = cairo.ImageSurface.create_from_png(os.path.join(D, 'H4_cut_%s.png' % name))
        a = A[name]; import math
        rot = (math.atan2(d[1], d[0]) - math.atan2(a['dir'][1], a['dir'][0])) if ('dir' in a and ROTATE[0]) else 0.0   # the forearm's turn since the paint, about the wrist
        p = g4.cam(wr, z, cx, cy); c = cairo.Context(S); c.translate(*p); c.scale(z, z); c.rotate(rot)
        c.translate(a['cut_tl_master'][0] - a['wrist_master'][0], a['cut_tl_master'][1] - a['wrist_master'][1]); c.scale(a['cut_scale'], a['cut_scale'])
        c.set_source_surface(_S[name], 0, 0); c.get_source().set_filter(cairo.FILTER_BEST); c.paint()


def render(shot, master_fn, pair=-1):
    """g4.render with H4: master_fn draws a steps panel (each hoody_steps records two wrists); pair = which pair is the
    one shown (-1 the last drawn; g3.T2()[k] draws all three keys: pair k)."""
    import g4
    M, W = wrists(master_fn); S, fails = g4.render((shot[0], shot[1], M) + tuple(shot[3:]))
    P = [W[i:i + 2] for i in range(0, len(W) - 1, 2)]
    if P: lay(S, P[pair], shot[3])
    return S, fails


if __name__ == '__main__':
    import g3, g4
    from PIL import Image
    print(build())
    S, f = render((5, 'F195', None, (1.0, 540, 960), 'ITS MONEY', {}, [], False), lambda: g3.T2()[0][1], pair=0)
    S.write_to_png(os.path.join(D, 'H4_shot5_master_pasted.png'))
    im = Image.open(os.path.join(D, 'H4_shot5_master_pasted.png')).convert('RGB')
    im.crop((180, 1380, 520, 1640)).resize((1020, 780), Image.NEAREST).save('/tmp/h4_3x.png')


def draw_in_pair():
    """A g2.STEPS_HANDS callable that draws the two cuts in place, in hoody_arm's own z-order (a cat's tail or anything
    drawn after Hoody stays in front of his hands): the first call of a frame is the screen-left hand, the second the cup
    hand. Wrists come in the arm's own coordinates (a translate of master px: the anchor offsets hold as they are).
    Make a fresh one per frame."""
    import cairo, math
    A = _S.get('A') or _S.setdefault('A', json.load(open(os.path.join(D, 'H4_anchor.json'))))
    n = [0]
    def draw(c, wr, d):
        name = ('L', 'Rf' if FINGERS[0] else 'R')[n[0] % 2]; n[0] += 1                      # pairs: a shot that draws him twice gets L, R, L, R
        if name not in _S: _S[name] = cairo.ImageSurface.create_from_png(os.path.join(D, 'H4_cut_%s.png' % name))
        a = A[name]
        rot = (math.atan2(d[1], d[0]) - math.atan2(a['dir'][1], a['dir'][0])) if ('dir' in a and ROTATE[0]) else 0.0
        c.save(); c.translate(*wr); c.rotate(rot)
        c.translate(a['cut_tl_master'][0] - a['wrist_master'][0], a['cut_tl_master'][1] - a['wrist_master'][1]); c.scale(a['cut_scale'], a['cut_scale'])
        c.set_source_surface(_S[name], 0, 0); c.get_source().set_filter(cairo.FILTER_BEST); c.paint(); c.restore()
    return draw
