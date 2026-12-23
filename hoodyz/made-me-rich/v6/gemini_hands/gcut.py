"""MMR v6: the shared cut for a Gemini hand paint (21 Dec; h4's method, made general for H6 and on).

A pose = a work frame (a crop of a master at camera 1, scaled to 1440) + the Gemini paint of it + the rig's wrists
(g2.STEPS_HANDS list mode: one (wrist, dir) per g2.hoody_arm, master px). Each hand's cut is the painted skin
(R-B > 45: not the cream cup, the wall or white) that lies nearest its wrist, plus the ink round it; the rig's cuff
stays the rig's; a cup hand also takes the painted cup body round its fingers (never its rim or what is in it).
  build(D, tag, wrists, names, cup=None)  ->  D/<tag>_cut_<name>.png + D/<tag>_anchor.json
  lay(S, D, tag, wrists, names, cam3)       the cuts over a rendered frame, each at its own wrist, scaled by the camera
"""
import os, json
import numpy as np
SK = np.array([252, 220, 190]); NAVY = np.array([22, 32, 58]); CREAM = np.array([238, 230, 214])


def build(D, tag, wrists, names, cup=None, near=95, ring=19, cuff=26, outline=False):
    import cv2
    from PIL import Image
    J = json.load(open(os.path.join(D, tag + '_work.json'))); bx = J['crop_in_master']; k = J['scale']
    g = np.array(Image.open(os.path.join(D, tag + '_gemini_t1.jpg')).convert('RGB').resize((1440, 1440), Image.LANCZOS)); gi = g.astype(int)
    skin = ((np.abs(gi - SK).sum(2) < 70) & (gi[..., 0] - gi[..., 2] > 45)).astype(np.uint8)
    n, lab, st, cen = cv2.connectedComponentsWithStats(skin)
    WX = [((wr[0] - bx[0]) * k, (wr[1] - bx[1]) * k) for wr, d in wrists]
    own = {h: [] for h in range(len(WX))}
    for i in range(1, n):
        if st[i, 4] < 120 or st[i, 4] > 200000: continue
        dd = [(cen[i][0] - x) ** 2 + (cen[i][1] - y) ** 2 for x, y in WX]; j = int(np.argmin(dd))
        if dd[j] < (near * k) ** 2: own[j].append(i)
    yy, xx = np.mgrid[0:1440, 0:1440]; A = {}
    for h, (name, (wr, d)) in enumerate(zip(names, wrists)):
        wx, wy = WX[h]
        hand = cv2.morphologyEx(np.isin(lab, own[h]).astype(np.uint8), cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
        if not hand.any(): continue
        ink = (gi.sum(2) < 90).astype(np.uint8) & cv2.dilate(hand, np.ones((int(ring * k) | 1,) * 2, np.uint8))
        cf = (np.abs(gi - NAVY).sum(2) < 40) & ((xx - wx) ** 2 + (yy - wy) ** 2 < (cuff * k) ** 2)
        m = np.maximum(hand, ink); m[cf & (hand == 0)] = 0
        gg = g.copy()
        if outline:
            edge = (cv2.dilate(hand, np.ones((15, 15), np.uint8)) > 0) & (hand == 0) & ((xx - wx) ** 2 + (yy - wy) ** 2 > (cuff * k) ** 2)
            gg[edge] = (16, 18, 30); m[edge] = 1
        if name == cup:
            cr = (np.abs(gi - CREAM).sum(2) < 40) & (cv2.dilate(hand, np.ones((71, 71), np.uint8)) > 0)
            top = np.where(hand)[0].min() - 4; cr[:top] = False; m = np.maximum(m, cr.astype(np.uint8))
        a = cv2.GaussianBlur(m.astype(np.float32), (3, 3), 0)
        ys, xs = np.where(a > 0.01); b = (xs.min() - 2, ys.min() - 2, xs.max() + 3, ys.max() + 3)
        Image.fromarray(np.dstack([gg, (a * 255).astype(np.uint8)])[b[1]:b[3], b[0]:b[2]], 'RGBA').save(os.path.join(D, '%s_cut_%s.png' % (tag, name)))
        A[name] = dict(wrist_master=wr, cut_tl_master=(float(bx[0] + b[0] / k), float(bx[1] + b[1] / k)), cut_scale=1 / k)
    json.dump(A, open(os.path.join(D, tag + '_anchor.json'), 'w'), indent=1); return A


_S = {}


def lay(S, D, tag, wrists, names, cam3, only=None):
    import cairo, g4
    key = (D, tag)
    A = _S.get(key) or _S.setdefault(key, json.load(open(os.path.join(D, tag + '_anchor.json'))))
    z, cx, cy = g4.clamp_cam(*cam3)
    for name, (wr, d) in zip(names, wrists):
        if name not in A or (only and name not in only): continue
        ck = (D, tag, name)
        if ck not in _S: _S[ck] = cairo.ImageSurface.create_from_png(os.path.join(D, '%s_cut_%s.png' % (tag, name)))
        a = A[name]; tl = (a['cut_tl_master'][0] - a['wrist_master'][0] + wr[0], a['cut_tl_master'][1] - a['wrist_master'][1] + wr[1])
        p = g4.cam(tl, z, cx, cy); c = cairo.Context(S); c.translate(*p); c.scale(a['cut_scale'] * z, a['cut_scale'] * z)
        c.set_source_surface(_S[ck], 0, 0); c.get_source().set_filter(cairo.FILTER_BEST); c.paint()
