"""E06 k13 (audit 30 Dec, his pick A): Flora picks the scissors up off the counter as Don leaves,
so in k14 they are in her hand. Her own drawn arm turns about the shoulder to the handles, the
scissors go under her fingers and lift with the hand. 0 generations, her drawing only."""
import numpy as np, cv2
from stage1 import put, ease

T_REACH, T_GRIP, T_LIFT, T_END = 26.40, 26.62, 26.70, 26.95
ARM_BOX = (470, 1255, 610, 1460)
SCI_BOX = (572, 1380, 700, 1462)
_C = {}


def _prep(F):
    f = F.astype(int); b, g, r = f[..., 0], f[..., 1], f[..., 2]
    line = (f.max(2) < 100).astype(np.uint8)
    x0, y0, x1, y1 = ARM_BOX
    region = np.zeros(F.shape[:2], np.uint8); region[y0:y1, x0:x1] = 1
    inside = np.zeros(F.shape[:2], np.uint8)
    for seed in ((588, 1320), (570, 1370), (552, 1405), (515, 1428)):   # her arm and hand, filled between their lines
        ff = ((1 - line) * region).astype(np.uint8) * 255
        msk = np.zeros((F.shape[0] + 2, F.shape[1] + 2), np.uint8)
        if ff[seed[1], seed[0]]:
            cv2.floodFill(ff, msk, seed, 128)
            inside |= (ff == 128).astype(np.uint8)
    inside[:1262] = 0                                                   # below the sleeve
    m = cv2.dilate(inside, np.ones((9, 9), np.uint8)) & cv2.dilate(region, np.ones((1, 1), np.uint8))   # with its outline
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
    ys, xs = np.nonzero(m); top = ys.min()
    piv = (float(xs[ys < top + 6].mean()), float(top + 4))             # where the arm leaves the sleeve
    hy = ys.max(); hand = (float(xs[ys > hy - 30].mean()), float(hy - 14))
    # scissors: everything in their box that is neither the counter nor the wall, nor her hand
    x0, y0, x1, y1 = SCI_BOX
    reg = f[y0:y1, x0:x1]
    counter = np.array([30, 60, 103]); wall = np.array([123, 164, 199])
    far = (np.abs(reg - counter).max(2) > 45) & (np.abs(reg - wall).max(2) > 30)
    far &= ~((reg[..., 1] > reg[..., 2] + 5) & (reg[..., 1] > reg[..., 0] + 5))   # not the green apron
    far &= ~((reg.max(2) < 95) & (np.abs(reg[..., 2] - reg[..., 0]) > 25) & (reg[..., 2] > reg[..., 0]))   # nor the brown counter edge
    s = np.zeros(F.shape[:2], np.uint8); s[y0:y1, x0:x1] = far
    s[m.astype(bool)] = 0; s[:, 690:] = 0
    n2, l2, st2, _ = cv2.connectedComponentsWithStats(s)
    s = np.isin(l2, [j for j in range(1, n2) if st2[j, 4] > 60]).astype(np.uint8)
    s = cv2.morphologyEx(s, cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8))
    hull = np.zeros_like(s); cv2.fillConvexPoly(hull, cv2.convexHull(cv2.findNonZero(s)), 1)
    keep = (np.abs(f - counter).max(2) > 30) & (np.abs(f - wall).max(2) > 22) & ~((f[..., 1] > f[..., 2] + 5) & (f[..., 1] > f[..., 0] + 5))
    s = (cv2.dilate(hull, np.ones((5, 5), np.uint8)).astype(bool) & keep & ~m.astype(bool)).astype(np.uint8)   # the pink rings too
    s[:, 690:] = 0
    ys2, xs2 = np.nonzero(s); grip = (float(xs2[xs2 > xs2.max() - 40].mean()), float(ys2[xs2 > xs2.max() - 40].mean()))   # the handles
    hole = cv2.dilate(m | s, np.ones((5, 5), np.uint8))
    _C.update(m=m, s=s, piv=piv, hand=hand, grip=grip, hole=hole)
    return _C


def _sprite(F, m):
    ys, xs = np.nonzero(m); y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    rgba = np.dstack([F[y0:y1, x0:x1], m[y0:y1, x0:x1] * 255]).astype(np.uint8)
    return rgba, ((x0 + x1) / 2, (y0 + y1) / 2)


def apply(im, F, t):
    if t < T_REACH: return im
    C = _C or _prep(F)
    piv, hand, grip = np.array(C['piv']), np.array(C['hand']), np.array(C['grip'])
    a0 = np.degrees(np.arctan2(hand[0] - piv[0], hand[1] - piv[1]))
    a1 = np.degrees(np.arctan2(grip[0] - piv[0], grip[1] - piv[1] + 6))
    reach = a1 - a0                                                     # turn that brings the hand over the handles
    if t < T_GRIP: ang, lift, carry = reach * ease((t - T_REACH) / (T_GRIP - T_REACH)), 0.0, False
    elif t < T_LIFT: ang, lift, carry = reach, 0.0, True
    else: ang, lift, carry = reach - 14 * ease(min(1, (t - T_LIFT) / (T_END - T_LIFT))), 0.0, True
    import stage1
    o = im.copy(); hb = C['hole'].astype(bool); wall = hb.copy(); wall[1388:] = False
    o[wall] = stage1.P[wall]                                            # the empty shop wall behind her arm
    o = cv2.inpaint(o, (hb & ~wall).astype(np.uint8), 5, cv2.INPAINT_TELEA)   # the counter top under the hand
    if not carry:                                                       # the scissors still lie on the counter
        s, sc = _sprite(F, C['s']); o = put(o, s, sc)
    arm, ac = _sprite(F, C['m'])
    M = cv2.getRotationMatrix2D(tuple(piv), ang, 1.0)                   # cv2: + is counter-clockwise on screen
    if carry:                                                           # scissors under her fingers, moving with the hand
        s, sc = _sprite(F, C['s'])
        off = np.array(sc) - grip                                       # handles go where the hand is
        hpos = M @ np.array([grip[0], grip[1], 1.0]) if False else None
        Mh = cv2.getRotationMatrix2D(tuple(piv), ang - reach, 1.0)
        hand_now = M @ np.array([hand[0], hand[1], 1.0])
        o = put(o, s, (hand_now[0] + off[0] + 4, hand_now[1] + off[1] - 4), ang - reach)
    nc = M @ np.array([ac[0], ac[1], 1.0])
    return put(o, arm, nc, ang)
