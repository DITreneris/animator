"""E06 rig v1 (stage 0a, 31 Dec): the painted heads of Don and Flora move in the waist shots (k04-k07).
No cut-outs, so no holes: the head is turned and nodded by a smooth warp around a neck pivot, full inside the head,
fading to nothing at the neck and a little way outside the hair. The speaker nods on the stresses of his own line
(the lips' loudness envelope); the listener sways slowly. Nothing moves on a CHIK (rule: one thing at a time).
Called after lips and the life layer, before the waist crop. 0 generations."""
import numpy as np, cv2, json

D = "/home/claude/e06g/"
VIS = json.load(open(D + "e06_visemes.json"))
# shot -> who -> head box (1080 wide drawing), from life.HEADS / lips.CFG
HEADS = {
    4: {'don': (330, 1000, 530, 1180), 'flora': (610, 1000, 800, 1180)},
    5: {'don': (320, 1000, 520, 1180), 'flora': (610, 1000, 820, 1180)},
    6: {'don': (320, 1000, 520, 1180), 'flora': (610, 1000, 820, 1180)},
    7: {'don': (330, 1000, 530, 1180), 'flora': (610, 1000, 820, 1180)},
}
SKIP = {(4, 'flora')}                       # k04: her head is his green take, it moves already
# lines: start -> (who); the envelope comes from the lips' visemes (30 fps)
LINES = {0.7: 'flora', 2.7: 'don', 4.13: 'don', 5.84: 'flora', 7.2: 'don', 9.0: 'flora',
         11.3: 'don', 12.8: 'flora', 14.6: 'don', 16.7: 'flora'}
CHIKS = [0.0, 6.5, 9.8, 13.8, 18.6, 18.78]
SIDE = {'don': 1.0, 'flora': -1.0}          # which way each one tips toward the other (Don left of Flora)


def _accents(t0):
    e = np.asarray(VIS[str(t0)]["env"], np.float32)
    if e.max() <= 0: return []
    e = np.convolve(e, np.ones(3) / 3, 'same'); thr = 0.55 * e.max(); out = []
    for i in range(1, len(e) - 1):
        if e[i] >= thr and e[i] >= e[i - 1] and e[i] > e[i + 1] and (not out or i - out[-1][0] >= 6):
            out.append((i, float(e[i] / e.max())))
    return [(t0 + i / 30.0, a) for i, a in out]


ACC = {t0: _accents(t0) for t0 in LINES}


def _pulse(u, up=0.10, tau=0.22):
    """one stress: up in 0.1 s, settles over 0.45 s"""
    if u < 0: return 0.0
    if u < up: return u / up
    return float(np.exp(-(u - up) / tau))


def pose(who, t):
    """(angle in degrees, dx, dy) for one head at time t"""
    ang = dx = dy = 0.0
    speaking = False
    for t0, w in LINES.items():
        if w != who: continue
        acc = ACC[t0]
        if not acc or t < t0 - 0.2 or t > acc[-1][0] + 0.8: continue
        speaking = True
        gain = 1.8 if t0 == 12.8 else 1.0                              # k07b is her close-up (31 Dec): the nod must read there
        for j, (ta, a) in enumerate(acc):
            p = (_pulse(t - ta, 0.16, 0.40) if gain > 1 else _pulse(t - ta)) * a * gain
            ang += p * 2.6 * (1 if j % 2 == 0 else -0.6) * SIDE[who]   # tip toward the other, a smaller tip back
            dy += p * 5.0                                              # the nod
            dx += p * 3.0 * SIDE[who]                                 # leans in a little on the word
    if not speaking:                                                   # listening: a slow sway, one every 3 s
        ph = 0.0 if who == 'don' else 1.3
        ang += 1.1 * np.sin(2 * np.pi * t / 3.0 + ph)
        dy += 1.2 * (0.5 - 0.5 * np.cos(2 * np.pi * t / 3.0 + ph))
    calm = min([1.0] + [min(1.0, abs(t - c) / 0.35) for c in CHIKS])   # on a CHIK, nothing moves
    calm = calm * calm * (3 - 2 * calm)
    ang, dx, dy = ang * calm, dx * calm, dy * calm
    if who == 'flora':                                                 # 1 Jan: past ~3 deg her long hair and bow tear at Pam's head: soft ceiling
        ang = 3.6 * np.tanh(ang / 3.6); dx = 6.5 * np.tanh(dx / 6.5); dy = 11.0 * np.tanh(dy / 11.0)
    return ang, dx, dy


_W = {}
def _weights(img, box, key):
    """1 on the head itself (what differs from the empty set), gone 10 px outside it: the wall and the window
    lines behind stay put. Fades out down the neck. Measured once per shot (the head's shape does not change)."""
    if key not in _W:
        from stage1 import P
        H, W = img.shape[:2]; x0, y0, x1, y1 = box
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2 - 25
        ax, ay = (x1 - x0) / 2 + 30, (y1 - y0) / 2 + 55
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        r = np.sqrt(((xx - cx) / ax) ** 2 + ((yy - cy) / ay) ** 2)
        m = ((np.abs(img.astype(int) - P.astype(int)).max(2) > 40) & (r < 1.15)).astype(np.uint8)
        m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8))
        # the set's straight lines (door jamb, window bars) are not the head: long straight dark strokes go
        g = (img.max(2) < 95).astype(np.uint8) * 255
        g[:max(0, y0 - 140)] = 0; g[y1 + 60:] = 0; g[:, :max(0, x0 - 80)] = 0; g[:, x1 + 80:] = 0
        ls = cv2.HoughLinesP(g, 1, np.pi / 180, 60, minLineLength=70, maxLineGap=4)
        if ls is not None:
            cut = np.zeros_like(m)
            for X1_, Y1_, X2_, Y2_ in ls.reshape(-1, 4):
                if abs(X2_ - X1_) < 6 or abs(Y2_ - Y1_) < 6: cv2.line(cut, (int(X1_), int(Y1_)), (int(X2_), int(Y2_)), 1, 13)
            m[cut > 0] = 0
        # thin set lines (the door jamb, the window bar) touch the head: cut them off, keep the head's own antenna
        e = cv2.erode(m, np.ones((11, 11), np.uint8))
        n, l, st, _ = cv2.connectedComponentsWithStats(e)
        if n > 1: e = (l == 1 + np.argmax(st[1:, 4])).astype(np.uint8)
        core = cv2.dilate(e, np.ones((13, 13), np.uint8)) & m
        ant = m & cv2.dilate(core, np.ones((61, 61), np.uint8)) & (np.abs(xx - cx) < 45)[..., None].squeeze().astype(np.uint8) & (yy < y0 + 20).astype(np.uint8)
        n2, l2, st2, _ = cv2.connectedComponentsWithStats(ant | core)
        m = (l2 == l2[int(cy), int(cx)]).astype(np.uint8) if l2[int(cy), int(cx)] else core
        # zones round the skull: the circle itself, the antenna above it, the headset at the sides; nothing else
        (qx, qy), R = cv2.minEnclosingCircle(cv2.findNonZero(cv2.erode(core, np.ones((15, 15), np.uint8))))
        R += 7; d = np.sqrt((xx - qx) ** 2 + (yy - qy) ** 2)
        zone = (d < R + 12) | ((yy < qy - 0.6 * R) & (np.abs(xx - qx) < 45) & (d < R + 70)) | ((np.abs(yy - qy) < 0.85 * R) & (d < R + 60)) | (yy > qy)
        m = m & zone.astype(np.uint8)
        n3, l3, st3, _ = cv2.connectedComponentsWithStats(m)
        if l3[int(qy), int(qx)]: m = (l3 == l3[int(qy), int(qx)]).astype(np.uint8)
        c, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); cv2.drawContours(m, c, -1, 1, -1)
        w = cv2.GaussianBlur(cv2.dilate(m, np.ones((9, 9), np.uint8)).astype(np.float32), (0, 0), 3.5)
        w = np.clip(w * 1.4, 0, 1)
        w *= np.clip((y1 + 40 - yy) / 40.0, 0, 1)                      # full to the chin, gone 40 px down the neck
        w = w * w * (3 - 2 * w)
        _W[key] = (w, xx, yy)
    return _W[key]


def _weights_flora(img, box, key):
    """1 Jan (he saw her face move and her hair stay): the whole head moves as one, bandana, face and hair;
    the hair fades out toward the shoulders, the face's neck and collar stay. Pam's head (right, lower) and the scissors
    (left) are never in it."""
    if key not in _W:
        from stage1 import P
        H, W = img.shape[:2]; x0, y0, x1, y1 = box
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        m = (np.abs(img.astype(int) - P.astype(int)).max(2) > 35)
        m &= (xx >= 570) & (xx <= 885) & (yy >= 848) & (yy <= 1235)
        pam = np.zeros((H, W), np.uint8)
        cv2.fillPoly(pam, [np.int32([(782, 1250), (782, 1085), (800, 1062), (850, 1052), (960, 1052), (960, 1250)])], 1)
        m &= ~pam.astype(bool)
        bow = np.zeros((H, W), bool); bow[852:955, 640:810] = True          # the bow's thin ends: the whole patch moves (wall there is flat)
        m |= bow & (yy < y0 - 40)
        m = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
        n, l, st, _ = cv2.connectedComponentsWithStats(m)
        cx, cy = int((x0 + x1) / 2), int((y0 + y1) / 2)
        if l[cy, cx]: m = (l == l[cy, cx]).astype(np.uint8)
        c, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); cv2.drawContours(m, c, -1, 1, -1)
        m &= (1 - pam)
        w = cv2.GaussianBlur(cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (25, 25))).astype(np.float32), (0, 0), 4.0)
        w = np.clip(w * 1.6, 0, 1)                                      # a margin of flat wall moves with her: thin ribbon ends and hair tips never shear
        face_col = (xx > x0 + 25) & (xx < x1 - 25)                       # under the chin: neck and collar stay
        fade = np.where(face_col, np.clip((y1 + 10 - yy) / 35.0, 0, 1), np.clip((y1 + 55 - yy) / 90.0, 0, 1))
        w *= fade
        w *= 1 - cv2.GaussianBlur(pam.astype(np.float32), (0, 0), 2.0)
        w *= np.clip((yy - 842) / 14.0, 0, 1)                             # 1 Jan: the shelf's front edge (y ~832) never moves with her
        w = w * w * (3 - 2 * w)
        _W[key] = (w, xx, yy)
    return _W[key]


def _src(xx, yy, px, py, ang, dx, dy):
    a = np.radians(ang); c, s = np.cos(a), np.sin(a)
    ux, uy = xx - px - dx, yy - py - dy
    return px + c * ux - s * uy, py + s * ux + c * uy


def head(img, box, ang, dx, dy, key, lag=None):
    if abs(ang) < 0.02 and abs(dx) < 0.05 and abs(dy) < 0.05 and (lag is None or max(map(abs, lag)) < 0.05): return img
    w, xx, yy = (_weights_flora if key[-1] == 'flora' else _weights)(img, box, key)
    x0, y0, x1, y1 = box; px, py = (x0 + x1) / 2, y1 + 12                # the neck
    # where each output pixel came from: inverse turn about the neck, weighted
    sx, sy = _src(xx, yy, px, py, ang, dx, dy)
    if lag is not None:                                                # 1 Jan: her hair below the ears follows the head a beat late
        lx, ly = _src(xx, yy, px, py, *lag)
        h = np.clip((yy - (y0 + 0.3 * (y1 - y0))) / (0.7 * (y1 - y0) + 60), 0, 1); h = h * h * (3 - 2 * h)
        sx = sx + h * (lx - sx); sy = sy + h * (ly - sy)
    mapx = (xx + w * (sx - xx)).astype(np.float32); mapy = (yy + w * (sy - yy)).astype(np.float32)
    return cv2.remap(img, mapx, mapy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)


_S = {}
def _don_parts(img, box, key):
    """Don's head as a cut-out: the skull is a disc (the skin's circle plus its outline), the antenna above it and
    the earpiece at its side by colour, touching the disc. The headset's boom stays (Flora's scissors cross it).
    Behind it: the drawing with the head painted out from around it (only a few px of it ever show)."""
    if key not in _S:
        H, W = img.shape[:2]; x0, y0, x1, y1 = box
        f = img.astype(np.int16); r = f[y0:y1, x0:x1]
        skin0 = np.median(r[(r.min(2) > 120) & (r[..., 2] - r[..., 0] > 30)].reshape(-1, 3), 0)
        sk = (np.abs(f - skin0).max(2) < 38).astype(np.uint8); sk[:y0 - 40] = 0; sk[y1 + 30:] = 0; sk[:, :x0 - 40] = 0; sk[:, x1 + 40:] = 0
        n, l, st, _ = cv2.connectedComponentsWithStats(sk)
        sk = (l == 1 + np.argmax(st[1:, 4])).astype(np.uint8)
        (qx, qy), R = cv2.minEnclosingCircle(cv2.findNonZero(sk))
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); d = np.hypot(xx - qx, yy - qy)
        disc = d < R + 9                                               # the skin's circle and all of its outline
        dark = f.max(2) < 110
        grey = ((f.max(2) - f.min(2)) < 28) & (f.max(2) > 60) & (f.max(2) < 195)
        ant = dark & (yy < qy - 0.75 * R) & (yy > qy - R - 90) & (np.abs(xx - qx) < 55)
        ear = (grey | dark) & (xx < qx - 0.55 * R) & (xx > qx - R - 70) & (yy > qy - 0.45 * R) & (yy < qy + 0.45 * R)
        boom = (grey | dark) & (xx > qx + 0.55 * R) & (yy < qy + 0.2 * R) & (d > R - 4)   # the boom stays where it is
        boom = cv2.dilate(boom.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool) & ~(d < R - 2)
        m = ((disc & ~boom) | ant | ear).astype(np.uint8)
        n, l, st, _ = cv2.connectedComponentsWithStats(m)
        m = (l == l[int(qy), int(qx)]).astype(np.uint8)
        hole = cv2.dilate(m, np.ones((9, 9), np.uint8))
        back = cv2.inpaint(img, hole, 5, cv2.INPAINT_TELEA)
        a = cv2.GaussianBlur(m.astype(np.float32), (3, 3), 0)
        _S[key] = (back, a, (qx, qy + R))
    return _S[key]


def don_head(img, box, ang, dx, dy, key):
    if abs(ang) < 0.02 and abs(dx) < 0.05 and abs(dy) < 0.05: return img
    back, a, (px, py) = _don_parts(img, box, key)
    M = cv2.getRotationMatrix2D((px, py), ang, 1.0); M[0, 2] += dx; M[1, 2] += dy
    H, W = img.shape[:2]
    pre = img.astype(np.float32) * a[..., None]                    # premultiplied: the edge carries only the head's own ink
    spr = cv2.warpAffine(pre, M, (W, H), flags=cv2.INTER_LINEAR)
    aw = cv2.warpAffine(a, M, (W, H), flags=cv2.INTER_LINEAR)[..., None]
    spr = spr / np.maximum(aw, 1e-3)
    gone = (a > 0.01) & (aw[..., 0] < 0.99)                         # where the head was and is not now: the painted-out drawing
    gone = cv2.dilate(gone.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool) & (cv2.dilate((a > 0.01).astype(np.uint8), np.ones((7, 7), np.uint8)) > 0)
    base = img.copy(); base[gone] = back[gone]
    return (spr * aw + base.astype(np.float32) * (1 - aw)).astype(np.uint8)


def apply(img, k, t):
    for who, box in HEADS.get(k, {}).items():
        if (k, who) in SKIP: continue
        ang, dx, dy = pose(who, t)
        img = don_head(img, box, ang, dx, dy, (k, who)) if who == 'don' else head(img, box, ang, dx, dy, (k, who), lag=pose(who, t - 0.2))
    return img
