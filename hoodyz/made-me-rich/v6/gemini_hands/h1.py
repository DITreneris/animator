"""MMR v6 H1 (21 Dec, Tomas "proceed"): Hoody's hug hand on the pig = one Gemini cut-out (poses/H1/H1_gemini_t1.jpg,
painted on frame 0's own 2x work frame), laid over the rendered frame at the rig's wrist. g2.HUG_HAND (opt-in) records the
wrist in hug_arm and draws no coded palm, so no coded hand shows under it. The cut-out holds for this pose only: the
hug (frame 0, shot 1, 2b, part 2's R); it moves with the wrist, the camera scales it.

  import h1; with h1.on(): surf, fails = g4.render(...)      (h1.on() wraps the master + render; see frame())
  python3 h1.py      builds poses/H1/H1_cut_2x.png (RGBA) + H1_anchor.json from the Gemini paint, and checks frame 0
"""
import os, sys, json, contextlib
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); V5 = os.path.join(HERE, '..', '..', 'v5'); sys.path.insert(0, V5)
D = os.path.join(HERE, 'poses', 'H1')
WRIST_2X = (680, 828)                                                                    # frame 0's wrist in the work frame (the cuff's centre side)
SK = np.array([252, 220, 190]); NAVY = np.array([22, 32, 58])


def build():
    """The cut: the painted hand's skin + its outline (dilated), never the cuff; RGBA at the work frame's 2x."""
    import cv2
    from PIL import Image
    g = np.array(Image.open(os.path.join(D, 'H1_gemini_t1.jpg')).convert('RGB').resize((1440, 1440), Image.LANCZOS))
    w = np.array(Image.open(os.path.join(D, 'H1_work.png')).convert('RGB'))
    x0, y0, x1, y1 = 640, 730, 1000, 1040
    s = np.zeros(g.shape[:2], np.uint8); s[y0:y1, x0:x1] = (np.abs(g[y0:y1, x0:x1].astype(int) - SK).sum(2) < 70)
    n, lab, st, _ = cv2.connectedComponentsWithStats(s); hand = np.zeros_like(s)
    for i in range(1, n):
        if st[i, 4] > 300: hand[lab == i] = 1
    m = cv2.dilate(hand, np.ones((35, 35), np.uint8))                                      # skin + the full ink outline (14-16 px at 2x); the pig pink is dropped below
    yy, xx = np.mgrid[0:g.shape[0], 0:g.shape[1]]; wx, wy = WRIST_2X                     # the cuff: the rig's navy round the wrist, not the hand's ink
    cuff = (np.abs(w.astype(int) - NAVY).sum(2) < 30) & ((xx - wx) ** 2 + (yy - wy) ** 2 < 62 ** 2); m[cuff] = 0
    a = cv2.GaussianBlur(m.astype(np.float32), (5, 5), 0)
    pink = np.abs(g.astype(int) - np.array([255, 155, 178])).sum(2) < 45; a[pink] = 0       # the pig's own pink stays the rig's (no lighter halo)
    ys, xs = np.where(a > 0.01); bx = (xs.min() - 2, ys.min() - 2, xs.max() + 3, ys.max() + 3)
    rgba = np.dstack([g, (a * 255).astype(np.uint8)])[bx[1]:bx[3], bx[0]:bx[2]]
    Image.fromarray(rgba, 'RGBA').save(os.path.join(D, 'H1_cut_2x.png'))
    return bx


def _cam0():
    sys.path.insert(0, os.path.join(HERE, '..', 'part1')); import shot2b
    return shot2b.cam()


def anchor():
    """Frame 0's wrist in frame px, and the cut's top-left in frame px (the work frame was the frame's (0, 900, 720, 1620) at 2x)."""
    import g2, g4
    bx = build(); crop = json.load(open(os.path.join(D, 'H1_work.json')))['crop_in_frame']
    c0 = _cam0(); g2.PREV_POSE[0] = None; g2.HUG_HAND[0] = {}
    try: g4.master(lambda: g2.panel_A('slot'))
    finally: wr = g2.HUG_HAND[0]['wr']; g2.HUG_HAND[0] = None
    z, cx, cy = g4.clamp_cam(*c0); wf = g4.cam(wr, z, cx, cy)
    tl = (crop[0] + bx[0] / 2, crop[1] + bx[1] / 2)
    A = dict(wrist_frame0=wf, z0=z, cut_tl_frame0=tl, cut_scale=0.5)
    json.dump(A, open(os.path.join(D, 'H1_anchor.json'), 'w'), indent=1); return A


_SURF = {}


def lay(S, wr_master, cam3):
    """Lay the cut over a rendered frame S: at the wrist (master px) through the camera; scaled with the camera's z."""
    import cairo, g4
    A = json.load(open(os.path.join(D, 'H1_anchor.json')))
    if 'cut' not in _SURF: _SURF['cut'] = cairo.ImageSurface.create_from_png(os.path.join(D, 'H1_cut_2x.png'))
    z, cx, cy = g4.clamp_cam(*cam3); wf = g4.cam(wr_master, z, cx, cy); k = z / A['z0']
    ox, oy = A['cut_tl_frame0'][0] - A['wrist_frame0'][0], A['cut_tl_frame0'][1] - A['wrist_frame0'][1]
    c = cairo.Context(S); c.translate(wf[0] + ox * k, wf[1] + oy * k); c.scale(A['cut_scale'] * k, A['cut_scale'] * k)
    c.set_source_surface(_SURF['cut'], 0, 0); c.get_source().set_filter(cairo.FILTER_BEST); c.paint()


def render(shot, master_fn):
    """g4.render with H1: master_fn draws the panel (its hug_arm records the wrist), the cut goes on after the camera."""
    import g2, g4
    g2.HUG_HAND[0] = {}
    try: M = g4.master(master_fn); wr = g2.HUG_HAND[0].get('wr')
    finally: g2.HUG_HAND[0] = None
    shot = (shot[0], shot[1], M) + tuple(shot[3:])
    S, fails = g4.render(shot)
    if wr: lay(S, wr, shot[3])
    return S, fails


if __name__ == '__main__':
    import g2, g4
    from PIL import Image
    A = anchor(); print(A)
    c0 = _cam0(); g2.PREV_POSE[0] = None
    S, f = render((0, 'F0', None, c0, 'ITS MONEY', {}, [], False), lambda: g2.panel_A('slot'))
    S.write_to_png(os.path.join(D, 'H1_frame0_rig.png'))
    a = np.array(Image.open(os.path.join(D, 'H1_frame0_rig.png')).convert('RGB')).astype(int)
    b = np.array(Image.open(os.path.join(D, 'H1_frame0_pasted.png')).convert('RGB')).astype(int)
    d = np.abs(a - b).sum(2); print('vs the approved still: mean', round(d.mean(), 3), 'px>60:', int((d > 60).sum()))
    S2, _ = render((0, 'F0', None, c0, 'ITS MONEY', {}, [], False), lambda: g2.panel_A('slot'))
    S2.write_to_png('/tmp/h1_again.png')
    e = np.abs(np.array(Image.open('/tmp/h1_again.png').convert('RGB')).astype(int) - a).sum(); print('frame 0 twice, diff:', e)


def shot1_frame(f, cam0):
    """v5 shot 1's frame f (s6_strip.frame) with the H1 hand: the wrist recorded while its master draws, the cut laid after
    the camera (over the frame, under nothing: the bubble is at his head, the hand at the pig). Part 1's shot 1 and frame 0
    (shot 7's photo), part 2's R."""
    import g2, g4, s6_strip as S6
    rec = {}; old = g4.render
    def render_h1(shot):
        S, fails = old(shot)
        if rec.get('wr'): lay(S, rec['wr'], shot[3])
        return S, fails
    g2.HUG_HAND[0] = rec; g4.render = render_h1
    try: return S6.frame(f, cam0)
    finally: g4.render = old; g2.HUG_HAND[0] = None
