"""MMR v6 H8 (21 Dec, Tomas: "pats sugeneruok su gemini", with an example): MY AI's free hand pointing at its own chest
in P2 shot 14 ("make ME rich"). Painted by Gemini on the rig's F66 master (g4.M14_FREE (10, 150): the arm already at its
chest) with G1.10 (Hoody's index point) as the shape example; grabbed from the Gemini viewer at 700 px (downloads are
not reachable from here). The cut = what the paint changed near the hand (|paint - work| > 28, closed, dilated) inside a
box round it, so the robot's own body round it stays the rig's; laid in master px at the shot's camera.
  python3 h8.py      builds poses/H8/H8_cut.png + H8_anchor.json and a look"""
import os, sys, json
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); V5 = os.path.join(HERE, '..', '..', 'v5')
sys.path.insert(0, V5); sys.path.insert(0, os.path.join(V5, 'stage9'))
D = os.path.join(HERE, 'poses', 'H8')
BOX = (290, 262, 440, 392)                                                               # the hand in the 700 px paint


def build():
    import cv2
    from PIL import Image
    J = json.load(open(os.path.join(D, 'H8_work.json'))); bx = J['crop_in_master']; k = 700 / (bx[2] - bx[0])
    g = np.array(Image.open(os.path.join(D, 'H8_gemini_t1_screen700.png')).convert('RGB'))
    w = np.array(Image.open(os.path.join(D, 'H8_work.png')).convert('RGB').resize((700, 700), Image.LANCZOS))
    d = (np.abs(g.astype(int) - w.astype(int)).sum(2) > 28 * 3 // 2).astype(np.uint8)
    m = np.zeros_like(d); x0, y0, x1, y1 = BOX; m[y0:y1, x0:x1] = d[y0:y1, x0:x1]
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8)); m = cv2.dilate(m, np.ones((5, 5), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(m); keep = [i for i in range(1, n) if st[i, 4] > 60]; m = np.isin(lab, keep).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((17, 17), np.uint8))                 # the hand's white inside equals the body's: close it, then fill the holes
    ff = m.copy(); cv2.floodFill(ff, np.zeros((702, 702), np.uint8), (0, 0), 1); m = (m | (1 - ff)).astype(np.float32)
    a = cv2.GaussianBlur(m, (5, 5), 0); a[:y0] = 0; a[y1:] = 0; a[:, :x0] = 0; a[:, x1:] = 0
    ys, xs = np.where(a > 0.01); b = (xs.min(), ys.min(), xs.max() + 1, ys.max() + 1)
    Image.fromarray(np.dstack([g, (a * 255).astype(np.uint8)])[b[1]:b[3], b[0]:b[2]], 'RGBA').save(os.path.join(D, 'H8_cut.png'))
    A = dict(tl_master=(bx[0] + b[0] / k, bx[1] + b[1] / k), scale=1 / k)
    json.dump(A, open(os.path.join(D, 'H8_anchor.json'), 'w'), indent=1); return A


_S = {}


def lay(S, cam3):
    """The pointing hand over a rendered frame at the shot's camera (the robot stands still from F50: its place is fixed)."""
    import cairo, g4
    A = _S.get('A') or _S.setdefault('A', json.load(open(os.path.join(D, 'H8_anchor.json'))))
    if 'cut' not in _S: _S['cut'] = cairo.ImageSurface.create_from_png(os.path.join(D, 'H8_cut.png'))
    z, cx, cy = g4.clamp_cam(*cam3); p = g4.cam(A['tl_master'], z, cx, cy)
    c = cairo.Context(S); c.translate(*p); c.scale(A['scale'] * z, A['scale'] * z)
    c.set_source_surface(_S['cut'], 0, 0); c.get_source().set_filter(cairo.FILTER_BEST); c.paint()


if __name__ == '__main__':
    print(build())
