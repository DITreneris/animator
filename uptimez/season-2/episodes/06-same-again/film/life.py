"""E06 life layer (grill 30 Dec): blinks from the libraries and a slow breath on whoever stands still.
Off during the main gags (k09, k10, k14, k15, the CHIKs) and off the speaker's own lines for blinks.
Blink: the eye (white, pupil, outline) is filled with skin and the library's closed eye goes on
(Don: library_v2 103 'shut, flat'; Flora: new_faces_library 30). 3 frames. 0 generations."""
import numpy as np, cv2

DON_LIB = '/home/claude/uptimez/the-blueprint/rough_work/pic_hands/don_gemini/library_v2/faces/cut/103.png'
FLO_LIB = '/home/claude/wt-e06/uptimez/season-2/characters/new_faces_library/flora/30.png'

# shot -> who -> head box in the shot's 1080 drawing (from lips.CFG, checked on the keys)
HEADS = {
    2: {'flora': (600, 1040, 800, 1200)},
    4: {'don': (330, 1000, 530, 1180), 'flora': (610, 1000, 800, 1180)},
    5: {'don': (320, 1000, 520, 1180), 'flora': (610, 1000, 820, 1180)},
    6: {'don': (320, 1000, 520, 1180), 'flora': (610, 1000, 820, 1180)},
    7: {'don': (330, 1000, 530, 1180), 'flora': (610, 1000, 820, 1180)},
}
BLINKS = {}          # filled by plan(): (shot, who) -> start time
CHIKS = []
BREATH = {}          # shot -> list of (x0, y0, x1, y1, phase) bands
BREATH_PX = 4.0


def _closed(path, who):
    a = cv2.imread(path, cv2.IMREAD_UNCHANGED)
    if a.shape[2] == 3:
        a = np.dstack([a, np.full(a.shape[:2], 255, np.uint8)])
    rgb = a[..., :3].astype(int); al = a[..., 3] > 40
    if who == 'don':
        dark = al & (rgb.max(2) < 90)
        band = dark.copy(); band[:150] = False; band[200:] = False   # the shut eyes, under the brows
    else:
        dark = rgb.max(2) < 80
        band = dark.copy(); band[:165] = False; band[205:] = False; band[:, :95] = False; band[:, 260:] = False
    n, l, st, c = cv2.connectedComponentsWithStats(band.astype(np.uint8))
    comps = sorted([j for j in range(1, n) if st[j, 4] > 30], key=lambda j: -st[j, 4])[:2]
    eyes = []
    for j in sorted(comps, key=lambda j: c[j][0]):
        x, y, w, h = st[j, :4]
        m = (l == j)[y - 2:y + h + 2, x - 2:x + w + 2].astype(np.uint8)
        m = cv2.dilate(m, np.ones((3, 3), np.uint8))
        spr = np.dstack([a[y - 2:y + h + 2, x - 2:x + w + 2, :3], cv2.GaussianBlur(m * 255, (3, 3), 0)])
        eyes.append((spr, w))
    return eyes


_EYES = {}


def eyes_of(who):
    if who not in _EYES:
        _EYES[who] = _closed(DON_LIB if who == 'don' else FLO_LIB, who)
    return _EYES[who]


def find_eyes(img, box, lid=9):
    """the two eye whites in the upper part of the head box: (cx, cy, w, h, mask) each"""
    x0, y0, x1, y1 = box
    r = img[y0:y1, x0:x1].astype(int)
    white = (r.min(2) > 215).astype(np.uint8)
    white[int((y1 - y0) * 0.75):] = 0
    n, l, st, c = cv2.connectedComponentsWithStats(white)
    cand = [j for j in range(1, n) if 80 < st[j, 4] < 3000 and st[j, 3] < 60]
    cand = sorted(cand, key=lambda j: -st[j, 4])[:2]
    out = []
    for j in sorted(cand, key=lambda j: c[j][0]):
        m = (l == j).astype(np.uint8)
        cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
        hull = np.zeros_like(m); cv2.drawContours(hull, [cv2.convexHull(cs[0])], -1, 1, -1)   # the pupil too
        hull = cv2.dilate(hull, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9)))
        dark = (r.max(2) < 120).astype(np.uint8)                                              # outline, lid, lashes
        nd, ld, sd, _ = cv2.connectedComponentsWithStats(dark)
        reach = hull if lid > 9 else cv2.dilate(hull, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (23, 23)))   # 1 Jan: Flora's outer lashes stand apart from the white
        touch = np.unique(ld[(reach > 0) & (dark > 0)]); touch = touch[touch > 0]
        for q in touch:
            if sd[q, 4] < 2500 and sd[q, 3] < (y1 - y0) * 0.4:                                   # not the head's rim
                cq = (ld == q).astype(np.uint8); cq[:max(0, st[j, 1] - lid)] = 0                        # the brow above stays
                hull |= cq
        hull = cv2.dilate(hull, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7)))
        full = np.zeros(img.shape[:2], np.uint8); full[y0:y1, x0:x1] = hull
        x, y, w, h = st[j, :4]
        if lid > 9:                                                    # the brow itself stays even where it touches the lid
            yy_ = np.arange(full.shape[0])[:, None]
            brow = (img.max(2) < 120) & (yy_ < y0 + st[j, 1] - 13)
            full[brow] = 0
        out.append((x0 + x + w / 2, y0 + y + h / 2, w, h, full))
    return out if len(out) == 2 else []


def blink(img, who, box):
    ey = find_eyes(img, box, 20 if who == 'don' else 9)              # Don's heavy lids sit higher above the white
    if not ey: return img
    o = img.copy()
    for (cx, cy, w, h, full), (spr, sw) in zip(ey, eyes_of(who)):
        ring = cv2.dilate(full, np.ones((15, 15), np.uint8)) - full
        ys_, xs_ = np.nonzero(ring); low = ys_ > cy + h * 0.3                 # the cheek right under the eye
        px = img[ys_[low], xs_[low]].astype(int)
        px = px[(px[:, 2] > 150) & (px[:, 2] - px[:, 0] > 25) & (px.min(1) < 215)]   # skin only: no outline, no white
        skin = np.median(px, 0)
        if who == 'flora' and cx == ey[0][0]:                          # 1 Jan: her outer lashes and a speck left of the eye stayed on the cheek
            X0, X1 = int(cx - w / 2 - 0.5 * w), int(cx - w / 2 + 0.25 * w); Y0, Y1 = int(cy - 0.8 * h), int(cy + 1.5 * h)
            reg = img[Y0:Y1, X0:X1].astype(int); far = np.abs(reg - skin).max(2) > 35
            full = full.copy(); full[Y0:Y1, X0:X1] |= far.astype(np.uint8)
        fa = cv2.GaussianBlur(cv2.dilate(full, np.ones((5, 5), np.uint8)).astype(np.float32), (0, 0), 3.0)
        fa = np.clip(fa * 1.6, 0, 1)[..., None]                          # feathered: the face's shading shows through at the edge
        o = (skin * fa + o * (1 - fa)).astype(np.uint8)
        s = w * 1.05 / sw
        hh, ww = spr.shape[:2]
        M = np.float32([[s, 0, cx - ww * s / 2], [0, s, cy + h * 0.15 - hh * s / 2]])
        rgb = cv2.warpAffine(np.ascontiguousarray(spr[..., :3]), M, (o.shape[1], o.shape[0]), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
        al = cv2.warpAffine(spr[..., 3], M, (o.shape[1], o.shape[0])).astype(np.float32)[..., None] / 255
        o = (rgb * al + o * (1 - al)).astype(np.uint8)
    return o


def breathe(img, k, t):
    bands = BREATH.get(k)
    if not bands: return img
    H, W = img.shape[:2]
    dy = np.zeros((H, W), np.float32)
    yy = np.arange(H, dtype=np.float32)[:, None]; xx = np.arange(W, dtype=np.float32)[None]
    for x0, y0, x1, y1, ph in bands:
        a = BREATH_PX * (0.5 - 0.5 * np.cos(2 * np.pi * (t / 3.2 + ph)))   # one breath every 3.2 s; 2 Jan: 1.6 -> 4 px (his note: Don a stick; 1.6 px was under a pixel on the phone)
        wy = np.clip((y1 - yy) / (y1 - y0), 0, 1)                      # nothing at the waist, all of it from the shoulders up
        wy = np.where(yy < y0, 1.0, wy)
        wx = np.clip(np.minimum(xx - x0, x1 - xx) / 30.0, 0, 1)
        top = np.clip((yy - (y0 - 260)) / 40.0, 0, 1)                  # above the head: fades out
        dy += a * wy * wx * top
    if np.abs(dy).max() < 0.05: return img
    mapx = np.broadcast_to(xx, (H, W)).astype(np.float32)
    mapy = (yy + dy).astype(np.float32)                                # the body rises: sample from below
    return cv2.remap(img, mapx, mapy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)


def apply(img, k, t):
    for who, box in HEADS.get(k, {}).items():
        t0 = BLINKS.get((k, who))
        if t0 is not None and 0 <= t - t0 < 0.1:
            img = blink(img, who, box)
    if any(abs(t - c) < 0.35 for c in CHIKS): return img          # nothing else moves on a CHIK
    return breathe(img, k, t)


def plan(cuts, T, visemes, chiks):
    """one blink per (shot, who) in the longest free stretch (off own line, off CHIKs), breathing bands per shot"""
    import json
    lines = {'don': [], 'flora': []}
    import lips as LP
    for t0, cfg in LP.CFG.items():
        v = visemes.get(str(t0))
        if v: lines[cfg[1]].append((v['start'] - 0.15, v['end'] + 0.15))
    ends = {k: (cuts[i + 1][0] if i + 1 < len(cuts) else T) for i, (c, k) in enumerate(cuts)}
    starts = {k: c for c, k in cuts}
    for k, heads in HEADS.items():
        taken = []
        for who in heads:
            a, b = starts[k] + 0.4, ends[k] - 0.3
            ts = np.arange(a, b, 1 / 30)
            ok = [all(not (s0 <= t <= s1) for s0, s1 in lines[who]) and all(abs(t - c) > 0.35 for c in chiks)
                  and all(abs(t - u) > 0.5 for u in taken) for t in ts]
            best, cur, bs = (0, None), 0, None
            for t, g in zip(ts, ok):
                if g:
                    cur += 1; bs = t if cur == 1 else bs
                    if cur > best[0]: best = (cur, bs)
                else: cur = 0
            if (k, who) == (5, 'don'): continue                            # his furrowed brow is drawn into the lid: a blink tears it
            if best[0] >= 18:                                          # a free stretch of 0.6 s or more
                t0 = best[1] + best[0] / 30 * 0.45
                BLINKS[(k, who)] = t0; taken.append(t0)
    BREATH.update({
        2: [(560, 1200, 860, 1390, 0.45)],
        4: [(180, 1190, 590, 1450, 0.0), (590, 1190, 930, 1430, 0.45)],
        5: [(180, 1190, 590, 1450, 0.0), (590, 1190, 930, 1430, 0.45)],
        6: [(180, 1190, 590, 1450, 0.0), (590, 1190, 930, 1430, 0.45)],
        7: [(180, 1190, 590, 1450, 0.0), (590, 1190, 930, 1430, 0.45)],
    })
    return BLINKS
