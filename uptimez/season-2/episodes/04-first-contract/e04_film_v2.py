"""E04 *The First Contract*, film v2 (30 Dec, Tomas: "no dialogue, no close shots, no movement"; words and board approved 12:31, 12:38).
The v1 shots stay; ten talking close shots go between them. Drawings at 15 a second.
  python3 e04_film_v2.py <frames dir> [shot ...]     python3 e04_film_v2.py <frames dir> list"""
import os, sys, math, json, cv2, numpy as np, soundfile as sf
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, os.path.join(HERE, "..", "running-gags")]
import e04_talk_v1 as T, gemini_talk as GT
M, BH, DF = T.M, T.BH, T.DF; W, H, XX, YY = M.W, M.H, M.XX, M.YY; once, keys, spring, ss = T.once, M.keys, M.spring, M.ss

# ---------------------------------------------------------------- lines: file, words, seconds into the shot
SAY = {"1.1": [("b_fresh", "Fresh bagels!", .62)], "b1": [("b_hello", "Hello?", .27)], "d1": [("don", "Want to be found?", .22)], "b2": [("b_right", "I'm right here!", .16)], "d2": [("d_nothere", "Not here.", .14), ("d_online2", "Online.", 1.400)], "b3": [("b_all", "All of them?", .14), ("b_me", "For me?", 1.10)],
       "b4": [("b_long", "The contract is so long!", .22)], "d3": [("d_std", "That's standard.", .18)], "4.4": [("d_sign", "Sign here.", .10)], "c1": [("c_found", "Is he found?", .32)], "d4": [("d_signed", "He signed.", .14)], "b5": [("b_hello", "Hello?", .14), ("b_right2", "I'm right here.", 1.12)], "5.4": [("passer", "Did you hear about UptimeZ?", M.SAY["passer"][1])]}
@once
def wav(f): a, r = sf.read(os.path.join(HERE, "voices", f + ".wav")); n = int(len(a) * GT.SR / r); return np.interp(np.arange(n) / GT.SR, np.arange(len(a)) / r, a)
@once
def mouth_keys(shot): k = np.zeros(200, int); [np.maximum(k, GT.talk_keys(wav(f), t, at, 200), out=k) for f, t, at in SAY[shot]]; return k
def mk(shot, d): return int(mouth_keys(shot)[min(199, 2 * d + 1)])
def loud(shot, u):
    for f, t, at in SAY[shot]:
        a = wav(f); i = int((u - at) * GT.SR)
        if 0 <= i < len(a): q = a[max(0, i - 1600):i + 1600]; return float(min(1, np.sqrt(np.mean(q ** 2)) / .16))
    return 0.
def on(shot, u, j=0):
    """the bubble: from the first syllable to the next line or the cut"""
    L = SAY[shot]; return u >= L[j][2] - .04 and (j + 1 >= len(L) or u < L[j + 1][2] - .04)

# ---------------------------------------------------------------- Benny close
TALK = {"plain": (2, 15, 21), "glad": (1, 22, 11), "sad": (13, 15, 21), "down": (27, 15, 21)}
def B(shot, d, u, pose, face, mirror=False, deg=0., dx=0., dy=0., top=0., sx=0., z=2.0, cx=560, cy=925):
    """face: a library number, or a talk triple's name (the line's mouth); deg/dx/dy move the head, top the whole man, sx leans him"""
    no = TALK[face][mk(shot, d)] if isinstance(face, str) else face; hd, bd, hx, ht, hw, ch = T.parts(pose, no, mirror); q = hw / BH.CAP; k = BH.CAP / hw * z; X, Y = W / 2 + (655 - cx) * z, H / 2 + (700 + top - cy) * z; A = np.float32([[k, 0, X - hx * k], [0, k, Y - ht * k], [0, 0, 1]])
    R = np.vstack([M.rot(hx, ch - .12 * hw, deg, 1, dx * q, dy * q), [0, 0, 1]]); up = lambda l, m: cv2.warpAffine(l, np.float32((A @ m)[:2]), (W, H), flags=cv2.INTER_CUBIC).clip(0, 255); hl, bl = up(hd, R), up(bd, np.eye(3)); L = hl + bl * (1 - hl[..., 3:] / 255); back = H / 2 + (BH.BACK - cy) * z      # the head turns stiff about the chin
    if sx: L = cv2.remap(L, (XX - sx * z * np.clip((back - YY) / 700, 0, 1.4)).astype(np.float32), YY, cv2.INTER_LINEAR)
    L = L * (YY < back)[..., None]; hy = back - (H / 2 + (700 + 1.0 * BH.CAP - cy) * z); return M.comp(plate_b(z, cx, cy), L), (X / 2 + (dx + sx * hy / 700) * z / 2 + .45 * hw * k / 2 * math.sin(math.radians(deg)), Y / 2 + dy * z / 2)
@once
def plate_b(z, cx, cy): return T.crop(T.bg(), cx, cy, z)
TIPS = {}; DRY = [False]                      # first pass: where the cheek or the scalp is in each drawing; second pass: one tip that lies on skin in all of them
def still(tag, text, p, side):
    k = (tag.split()[0], text); L = TIPS.setdefault(k, {}); L[tag] = p; v = list(L.values()); return (max(q[0] for q in v) + 1, float(np.mean([q[1] for q in v]))) if side else (float(np.mean([q[0] for q in v])), max(q[1] for q in v) + 1)
def bsay(im, tag, text, at_, w=200):
    x, t = at_; hw = 77.5 * 2.; tip = still(tag, text, (x - .60 * hw, t + 1.12 * hw), True); return im if DRY[0] else T.say(im, tag, text, "left", tip, (x, t + .92 * hw, .56 * hw), w=w)

# ---------------------------------------------------------------- Don close
DT = {"brow": (81, 82, 83), "smug": (75, 76, 77), "raise": (87, 88, 89), "flat": ((117, 117), (117, 70), (117, 71))}
@once
def feat(no):
    """a library face as (rgba, box); (eyes, mouth): the eyes of one, the mouth of another"""
    if not isinstance(no, tuple): return cv2.imread(DF.L + "%d.png" % no, -1), DF.META[str(no)]["box"]
    def runs(g): r = (g[..., 3] > 60).any(1); e = np.nonzero(np.diff(np.r_[0, r.astype(int), 0]))[0]; return e[-2] - 2, e[-1] + 2
    a, ba = feat(no[0]); b, bb = feat(no[1]); o = a.copy()
    if no[0] == no[1]: return o, ba
    y0, _ = runs(a); o[max(0, y0):] = 0; m0, m1 = runs(b); q = b.copy(); q[:max(0, m0)] = 0; q = cv2.warpAffine(q, np.float32([[1, 0, ba["cx"] - bb["cx"]], [0, 1, y0 - m0 - 1]]), (a.shape[1], a.shape[0])); k = q[..., 3:] > o[..., 3:]; return np.where(k, q, o), ba
@once
def don(pose, no):
    d = T.clean(T.DC.don(pose)); f, (x0, y0, _, _), k, line, poly, hair, (cx, cy, rx, ry), hand = T.DC.P[pose]; big = pose != "point"; X, Y, R = (int((cx - x0) * k), int((cy - y0) * k), int(rx * k)) if big else (cx, cy, rx)
    c, ok, (a0, b0, a1, b1) = DF.prep(pose, d[..., :3].copy(), (X, int(Y - .55 * R)), (int(X - 1.02 * R), int(Y - 1.04 * R), int(X + 1.02 * R), int(Y + 1.04 * R)), int(Y - .52 * R)); g, b = feat(no); hw = 1.74 * R; s = hw / b["w"]; sx = .95; al = g[..., 3:].astype(np.uint16); p = np.dstack([(g[..., :3] * al // 255).astype(np.uint8), g[..., 3]])
    if s < .7: p = cv2.GaussianBlur(p, (0, 0), .35 / s)
    q = cv2.warpAffine(p, np.float32([[s * sx, 0, X - .06 * R - a0 - b["cx"] * s * sx], [0, s, Y + .12 * R - b0 - b["cy"] * s]]), (a1 - a0, b1 - b0), flags=cv2.INTER_CUBIC) * ok[..., None]; w = q[..., 3:] / 255.; d = d.copy(); d[b0:b1, a0:a1, :3] = (c * (1 - w) + q[..., :3]).clip(0, 255).astype(np.uint8); return d, X, Y, R
def DN(base, shot, d, pose, face, x, y, hw, mirror, deg=0., dx=0., dy=0., grow=0., lean=0., top=0., line=None):
    """deg: the head about the neck; grow: he comes closer (scaled about the counter); lean, top: the whole man"""
    no = DT[face][mk(shot, d)] if isinstance(face, str) else face; c, X, Y, R = don(pose, no); L = M.pm(c); h, w = L.shape[:2]; yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    if deg or dx or dy: wt = ss((Y + 1.10 * R - yy) / (.16 * R)) * ss((1.30 * R - np.abs(xx - X)) / (.07 * R)); L = M.bend(L, wt, X, Y + 1.05 * R, -deg if mirror else deg, (-dx if mirror else dx) * 2 * R / hw, dy * 2 * R / hw)
    s = hw / (2 * R) * (1 + grow); by = line or 1920; yb = by - (by - y) * (1 + grow) + top; xb = x + lean; A = np.float32([[-s, 0, xb + X * s], [0, s, yb - Y * s]]) if mirror else np.float32([[s, 0, xb - X * s], [0, s, yb - Y * s]]); L = cv2.warpAffine(L, A, (W, H), flags=cv2.INTER_AREA if s < 1 else cv2.INTER_CUBIC).clip(0, 255)
    if line: L = L * (YY < line)[..., None]
    a = math.radians(deg); r = R * s; return M.comp(base, L), (xb + dx + math.sin(a) * 1.05 * r, yb + dy + (1 - math.cos(a)) * r, r)
def dsay(im, tag, text, head, rest, tx, bx, w=300):
    """over his bare scalp; the box stands, the tail follows"""
    X, Y, R = head; tip = still(tag, text, ((rest[0] + tx * rest[2]) / 2, (Y - math.sqrt(max(0, R * R - (rest[0] + tx * rest[2] - X) ** 2))) / 2 + 4), False); return im if DRY[0] else T.say(im, tag, text, "overhead", tip, (X / 2, Y / 2, R * .46), at=(rest[0] + bx * rest[2]) / 2, w=w)
@once
def hall_cu(z, x, y): return T.crop(T.hall(), x, y, z)

# ---------------------------------------------------------------- the ten talking shots: a pose, an act, a settled face
def b1(u, d):
    """she is gone: the wave stops half way, he leans after her"""
    if u < .20: im, a = B("b1", d, u, "small", 2, True, deg=-3, sx=-6, top=4, cx=618)
    else: v = u - .20; im, a = B("b1", d, u, "flat", "plain" if u < .92 else 3, deg=keys(v, (0, 5), (.14, -6), (.6, -4), (.8, -7)), dx=keys(v, (0, 6), (.16, -10)), dy=-6 * loud("b1", u), sx=-14 * spring(v, .5, 15), top=26 * (1 - spring(v, .5, 17)), cx=618)
    return bsay(im, "b1 %02d" % d, "Hello?", a) if on("b1", u) else im
def d1(u, d):
    """Don slides up from behind the counter's edge, the finger goes up on the words"""
    l = loud("d1", u); b = T.hall(); rest = (430, 930, 240)
    if u < .16: im, h = DN(b, "d1", d, "calm", 75, 430, 930, 480, True, top=keys(u, (0, 170), (.13, -10)), line=1482)
    else: v = u - .16; im, h = DN(b, "d1", d, "point", "brow" if u < 1.36 else 84, 430, 930, 480, True, deg=keys(v, (0, -5), (.14, 4), (.5, -2), (.8, 4), (1.2, 2)), dy=-8 * l, top=34 * (1 - spring(v, .42, 17)), lean=keys(v, (0, -12), (.2, 8), (.9, 0), (1.15, 10)), line=1482)
    return dsay(im, "d1 %02d" % d, "Want to be found?", h, rest, -.45, -.55, 170) if on("d1", u) else im
def b2(u, d):
    """both hands open... no: the hand lands on his own chest"""
    if u < .13: im, a = B("b2", d, u, "flat", 7, deg=3, dx=4)
    else: v = u - .13; im, a = B("b2", d, u, "chest", "plain" if u < 1.16 else 14, deg=keys(v, (0, 6), (.14, -4), (.45, 3), (.75, -3), (1.05, 0)), dy=-9 * loud("b2", u), top=30 * (1 - spring(v, .42, 18)) - 10 * loud("b2", u), sx=keys(v, (0, 6), (.2, -8), (.9, -4)))
    return bsay(im, "b2 %02d" % d, "I'm right here.", a, 230) if on("b2", u) else im
def d2(u, d):
    """"Not here." with a shake; a pause, he only looks; then he comes close with the secret: "Online." (Tomas 30 Dec 13:15)"""
    l = loud("d2", u); T2 = SAY["d2"][1][2]; e1 = SAY["d2"][0][2] + len(wav("d_nothere")) / GT.SR; v = u - T2; rest = lambda g: (520, 1482 - 582 * (1 + g), 280 * (1 + g))
    if v < -.29: f = "smug" if u < e1 + .04 else 75 if u < e1 + .22 else (117, 117); q = dict(deg=keys(u, (0, 0), (.12, -7), (.30, 7), (.50, -6), (.72, 4), (e1, 0)), dx=keys(u, (0, 0), (.12, -10), (.30, 10), (.50, -8), (.72, 0)), dy=-7 * l, grow=.18, lean=keys(u, (0, 24), (.16, 0)))
    else: f = "raise" if v < len(wav("d_online2")) / GT.SR + .03 else 87; q = dict(deg=keys(v, (-.29, 0), (-.05, 6), (.40, 2), (.8, 5)), dy=-5 * l, grow=keys(v, (-.29, .16), (-.06, .32), (.06, .31)), lean=keys(v, (-.29, 0), (-.05, 26), (.5, 18)))
    im, h = DN(T.hall(), "d2", d, "calm", f, 520, 900, 560, True, line=1482, **q)
    if on("d2", u, 0) and u < e1 + .25: return dsay(im, "d2 %02d" % d, "Not here.", h, rest(.18), -.42, -.44)
    return dsay(im, "d2 %02d" % d, "Online.", h, rest(.31), -.42, -.44) if on("d2", u, 1) else im
def b3(u, d):
    """he sees the queue; the hands fly up; then it sinks in"""
    if u < .10: im, a = B("b3", d, u, "flat", 3, deg=-3)
    elif u < 1.02: v = u - .10; im, a = B("b3", d, u, "oh", "plain" if u < .92 else 3, deg=keys(v, (0, 5), (.14, -5), (.5, 4), (.8, -6)), dy=-8 * loud("b3", u), top=38 * (1 - spring(v, .38, 18)) - 8 * loud("b3", u), sx=keys(v, (0, 6), (.5, -8), (.85, -12)))
    else: v = u - 1.02; im, a = B("b3", d, u, "chest", "glad" if u < 1.74 else 10, deg=keys(v, (0, -7), (.16, 5), (.5, -2), (.75, 4)), dy=-8 * loud("b3", u), top=34 * (1 - spring(v, .40, 18)), sx=keys(v, (0, -8), (.2, 6)))
    if on("b3", u, 0): return bsay(im, "b3 %02d" % d, "All of them?", a)
    return bsay(im, "b3 %02d" % d, "For me?", a) if on("b3", u, 1) else im
def b4(u, d):
    """he follows the paper down, up to Don, down again on the last word; the hands close (Tomas 30 Dec: the word contract is said)"""
    e = 1.79; k = .86; im, a = B("b4", d, u, "flat" if u < k else "clasp", 26 if u < .16 else "plain" if u < k else "down" if u < e + .03 else 14, deg=keys(u, (0, -5), (.16, 4), (.40, -4), (.62, 4), (k, -2), (k + .16, 5), (e, -3), (e + .2, 1)), dy=keys(u, (0, 0), (.14, 16), (.30, 0), (.70, 0), (k + .14, 14), (e, 8), (e + .12, -6)) - 5 * loud("b4", u), top=(18 * (1 - spring(u - k, .45, 18)) if u >= k else 8 * M.eio(u / .2)), sx=keys(u, (0, 0), (.2, -10), (.5, 2), (k, -6), (k + .2, -12), (e + .1, 4)))
    return bsay(im, "b4 %02d" % d, "The contract is so long!", a) if on("b4", u) else im
def d3(u, d):
    """stone; one slow blink after the word, and one brow"""
    l = loud("d3", u); f = "flat" if u < 1.16 else 66 if u < 1.28 else (117, 117); im, h = DN(T.hall(), "d3", d, "calm", f, 500, 900, 560, True, deg=keys(u, (0, 3), (.2, -3), (.55, 3), (.9, -2), (1.15, 0)), dy=-9 * l + keys(u, (1.10, 0), (1.22, 9), (1.4, 0)), grow=.20 + .07 * M.eio(u / 1.2), lean=keys(u, (0, -14), (.4, 6), (1.0, -4)), line=1482)
    return dsay(im, "d3 %02d" % d, "That's standard.", h, (500, 1482 - 582 * 1.22, 280 * 1.22), -.5, -.60) if on("d3", u) else im
@once
def seat():
    """the Client and his chair off the wall: (wall, layer)"""
    im = T.office(1); row = cv2.GaussianBlur(np.median(im[:, 850:875], 1).astype(np.float32)[:, None], (1, 1), 0); d = (np.abs(im.astype(int) - row).max(2) > 15).astype(np.uint8); d[:300] = 0; d[1300:] = 0; d[:, 800:] = 0; f = cv2.morphologyEx(d, cv2.MORPH_CLOSE, np.ones((41, 1), np.uint8)); f[:, :150] = d[:, :150]; f[:, 740:] = d[:, 740:]; d = f; m = M.solid(M.big(cv2.morphologyEx(d, cv2.MORPH_OPEN, np.ones((7, 7), np.uint8)))); m[1290:, :800] = 1; m = cv2.GaussianBlur(m.astype(np.float32), (3, 3), 0)
    k = cv2.GaussianBlur(cv2.dilate((m > .02).astype(np.uint8), np.ones((7, 7), np.uint8)).astype(np.float32), (3, 3), 0)[..., None] * (YY < 1290)[..., None]; row = np.broadcast_to(row, im.shape).copy()
    for y in range(300, 1290):                                  # the wall behind goes on from the wall beside
        q = np.nonzero(k[y, :800, 0] > .02)[0]
        if len(q): a, b = max(0, q[0] - 3), min(W - 1, q[-1] + 3); row[y, :420] = im[y, a]; row[y, 420:] = im[y, b]
    return (im * (1 - k) + row * k).clip(0, 255).astype(np.uint8), M.layer(im, m)
def c1(u, d):
    """he leans back with the chair to see the TV past Don, and asks without a look"""
    cx, cy, z = 465, 797, 1.7; wall, L = seat(); l = loud("c1", u); deg = keys(u, (0, 2), (.30, -3), (.6, -1.5), (.9, -2.5), (1.2, 0)); dy = -4 * l; back = keys(u, (0, 12), (.33, -42), (.46, -34), (1.0, -36), (1.3, -30)); b = M.bend(L, c1w(), 420, 700, deg, 0, dy); b = M.comp(wall, cv2.remap(b, (XX - back * ss((1290 - YY) / 950)).astype(np.float32), YY, cv2.INTER_LINEAR)); keep = T.office; T.office = lambda take=2: b
    try: im = T.client_cu(z, 0, cx, cy)
    finally: T.office = keep
    lx = back * float(ss((1290 - 655) / 950)); k = mk("c1", d); im = cmouth(im, k, deg, dy, z, cx, cy, lx) if k else im
    if not on("c1", u): return im
    a = math.radians(deg); px, py = 566 - 420, 655 - 700; p = (270 + (420 + px * math.cos(a) - py * math.sin(a) + lx - cx) * z / 2 + 1, 480 + (700 + px * math.sin(a) + py * math.cos(a) + dy - cy) * z / 2); t = TIPS.setdefault(("c1", "x"), {}); t[d] = p; v = list(t.values()); tip = (min(q[0] for q in v) - 1, float(np.mean([q[1] for q in v])))
    return im if DRY[0] else T.say(im, "c1 %02d" % d, "Is he found?", "right", tip, (270 + (440 + lx - cx) * .85, 296, 85), at=335, w=130)
def tone(g):
    """his picture's colours brought to the shot before it: one linear map, fitted on the same man in 48 take 1"""
    k = 1.0348; o = cv2.warpAffine(T.office(1), np.float32([[k, 0, 960 - 430 * k], [0, k, 1080 - 1357 * k]]), (1920, 1080), flags=cv2.INTER_AREA).astype(np.float32); m = (g[..., 1] - np.maximum(g[..., 0], g[..., 2]) < 8); m[:60] = 0; m[900:, 1040:] = 0; m[:, 1250:] = 0; m &= np.abs(g - o).max(2) < 45; X = np.c_[g[m], np.full(int(m.sum()), 255.)]; A = np.linalg.lstsq(X, o[m], rcond=None)[0]; q = np.concatenate([g, np.full(g.shape[:2] + (1,), 255.)], 2) @ A; keep = (g[..., 1] - np.maximum(g[..., 0], g[..., 2]) >= 8)[..., None]; return np.where(keep, g, q).clip(0, 255).astype(np.float32)
@once
def rock():
    """the Client alone, Tomas's clean picture (50_client_green_clean.png), keyed and laid over the office at his own place"""
    g = cv2.imread(os.path.join(M.HERE if hasattr(M, "HERE") else os.path.dirname(os.path.abspath(__file__)), "set/set_gemini/office/50_client_green_clean.png")); g = cv2.resize(g, (1920, 1080), interpolation=cv2.INTER_AREA).astype(np.float32); g = tone(g); ex = g[..., 1] - np.maximum(g[..., 0], g[..., 2]); a = 1 - np.clip((cv2.GaussianBlur(ex, (0, 0), .8) - 8) / 70, 0, 1); g[..., 1] = np.minimum(g[..., 1], np.maximum(g[..., 0], g[..., 2]) + 2); L = np.dstack([g * a[..., None], a * 255])
    k = 1 / 1.0348; A = np.float32([[k, 0, 430 - 960 * k], [0, k, 1357 - 1080 * k]]); L = cv2.warpAffine(L, A, (W, H), flags=cv2.INTER_AREA); L[1356:] = 0; im = T.office(1).copy(); wall = seat()[0]; flat = np.median(im[700:840, 850:875].reshape(-1, 3), 0); im[:1356] = wall[:1356]; im[990:1356] = flat; im[840:990, 640:] = flat; return M.comp(im, L)
def c1s(u, d):
    """he does not move: the lips, one brow, one slow blink; Don has let go of the pen"""
    cx, cy, z = 465, 789, 1.7; b = rock().copy(); up = keys(u, (.28, 0), (.42, -11), (1.15, -11), (1.28, 0)); w = M.poly([(392, 545), (400, 505), (470, 490), (520, 500), (520, 535), (470, 546), (410, 562)], 8); b = cv2.remap(b, XX, (YY - w * up).astype(np.float32), cv2.INTER_CUBIC) if up else b
    lid = {2: .55, 3: 1., 4: .5}.get(d, 0)
    if lid:
        s, c = M.surf(); sk = np.median(b[596:602, 440:470].reshape(-1, 3), 0) / 255.; c.save(); c.translate(462, 571); c.rotate(-.12); c.scale(28, 24); c.arc(0, 0, 1, 0, 7); c.restore(); c.save(); c.clip(); c.rectangle(420, 530, 90, 17 + 52 * lid); c.set_source_rgb(*[float(q) for q in sk[::-1]]); c.fill(); c.restore(); y = 547 + 41 * lid; h = 27 * math.sqrt(max(0, 1 - ((y - 566) / 26.) ** 2)) if lid < 1 else 25; y = min(y, 584); c.move_to(462 - h, y - 1); c.curve_to(455, y + 5, 472, y + 5, 462 + h, y - 5); c.set_source_rgb(.13, .07, .07); c.set_line_width(5); c.set_line_cap(1); c.stroke(); b = M.over(b, s)
    keep = T.office; T.office = lambda take=2: b
    try: im = T.client_cu(z, mk("c1", d), cx, cy)
    finally: T.office = keep
    if not on("c1", u): return im
    tip = (270 + (566 - cx) * z / 2, 480 + (655 - cy) * z / 2); return im if DRY[0] else T.say(im, "c1 %02d" % d, "Is he found?", "right", tip, (270 + (440 - cx) * .85, 296, 85), at=335, w=130)
@once
def c1w(): return ss((742 - YY) / 40) * ss((XX - 150) / 40) * ss((640 - XX) / 40) * hairmask()
@once
def hairmask():
    """the head and its hair, not the chair behind it"""
    return M.poly([(205, 470), (240, 380), (330, 330), (470, 340), (560, 420), (600, 520), (600, 620), (585, 700), (540, 742), (380, 760), (250, 760), (205, 640)], 10)
def cmouth(im, k, deg, dy, z, cx, cy, lx=0):
    f = T.client_cu(z, k, cx, cy) ; g = T.client_cu(z, 0, cx, cy); m = (np.abs(f.astype(int) - g).max(2) > 0).astype(np.float32); L = M.layer(f, m); A = M.rot(W / 2 + (420 - cx) * z, H / 2 + (700 - cy) * z, deg, 1, lx * z, dy * z); return M.comp(im, L, A)
def d4(u, d):
    """the finger again: a sale is a sale"""
    l = loud("d4", u); b = T_office_wall(); rest = (600, 1035, 380)
    if u < .52: im, h = DN(b, "d4", d, "calm", "brow", 600, 1035, 760, False, deg=keys(u, (0, 4), (.14, -5), (.4, 3)), dy=-9 * l, top=26 * (1 - spring(u, .45, 17)), lean=keys(u, (0, -16), (.3, 0)))
    else: im, h = DN(b, "d4", d, "calm", "brow" if u < .98 else 84, 600, 1035, 760, False, deg=keys(u, (.52, 3), (.68, -4), (.95, -6), (1.2, -3)), dy=-9 * l + keys(u, (.95, 0), (1.05, -8), (1.2, 0)), lean=keys(u, (.52, 0), (.95, 10)))
    return dsay(im, "d4 %02d" % d, "He signed.", h, rest, .42, .52) if on("d4", u) else im
@once
def T_office_wall(): col = np.median(T.office(1)[215:600, 850:875], 1); return np.repeat(cv2.resize(col[:, None], (1, H), interpolation=cv2.INTER_LINEAR), W, 1).clip(0, 255).astype(np.uint8)
def b5(u, d):
    """the wave again, smaller; then the hand on the chest, and the smile goes"""
    if u < .96: im, a = B("b5", d, u, "small", "plain" if u < .84 else 2, True, deg=keys(u, (0, -3), (.2, 5), (.45, -4), (.7, 3), (.95, -4)), dx=keys(u, (0, 0), (.8, -8)), dy=-7 * loud("b5", u), sx=keys(u, (0, 4), (.3, -10), (.6, -4), (.95, -14)), top=8 * abs(math.sin(u * 8)), cx=618)
    else: v = u - .96; im, a = B("b5", d, u, "chest", 19 if u < 1.08 else "sad" if u < 2.22 else 26, deg=keys(v, (0, 5), (.16, -3), (.7, 2), (1.2, -5)), dy=keys(v, (0, 0), (1.1, 0), (1.35, 16)) - 5 * loud("b5", u), top=28 * (1 - spring(v, .45, 17)) + 12 * M.eio((v - 1.1) / .3), sx=keys(v, (0, 6), (.2, -6)), cx=618)
    if on("b5", u, 0) and u < .96: return bsay(im, "b5 %02d" % d, "Hello?", a)
    return bsay(im, "b5 %02d" % d, "I'm right here.", a, 140) if on("b5", u, 1) else im

# ---------------------------------------------------------------- lines on v1's shots
def pov_talk(im, k):
    """his mouth in Zoe's view: his painted smile is the open one"""
    if k == 2: return im
    s, c = M.surf(); sk = np.median(im[1052:1060, 840:872].reshape(-1, 3), 0) / 255.; c.save(); c.translate(856, 1036); c.scale(1.0, .5); c.arc(0, 0, 37, 0, 7); c.restore(); c.set_source_rgb(*[float(q) for q in sk[::-1]]); c.fill()
    if k: c.save(); c.translate(856, 1035); c.scale(1, .72); c.arc(0, 0, 12, 0, 7); c.restore(); c.set_source_rgb(.38, .08, .08); c.fill_preserve(); c.set_source_rgb(.13, .07, .07); c.set_line_width(3.4); c.stroke()
    else: c.move_to(838, 1033); c.curve_to(848, 1038, 864, 1038, 874, 1033); c.set_source_rgb(.13, .07, .07); c.set_line_width(4); c.set_line_cap(1); c.stroke()
    return M.over(im, s)
def pov_line(fn, u0, tag):
    def f(u, d):
        im = fn(u, d); q = u + u0; dd = int(round(q * 15)); k = mk("1.1", dd) if q < 1.16 else 2; im = pov_talk(im, k); return T.say(im, "%s %02d" % (tag, d), "Fresh bagels!", "below", (424, 529), (428, 480, 42), at=409, w=120) if q < 1.24 else im
    return f
def s44(u, d):
    im = M.d4_4(u, d); return T.say(im, "4.4 %02d" % d, "Sign here.", "overhead", (118, 512), (138, 560, 48), at=106) if on("4.4", u) else im

# ---------------------------------------------------------------- three quiet v1 shots acted (Tomas 30 Dec: "darom")
@once
def hopw(): return ss((YY - 725) / 65) * ss((1235 - YY) / 110) * ss((XX - 505) / 45)
def p12(u, d):
    """he jumps behind his counter so that she looks up; she does not"""
    v = u - .06; h = 44 * max(0, math.sin(math.pi * v / .42)) if 0 < v < .42 else 34 * max(0, math.sin(math.pi * (v - .46) / .38)) if .46 < v < .84 else 0; im = M.d1_2(u, d); return cv2.remap(im, XX, (YY + hopw() * h).astype(np.float32), cv2.INTER_LINEAR) if h else im
def b41(u, d):
    """he leans over to look into the promise, jumps back up when the people come; Don presents it with his whole back"""
    keep, kd = M.benny, M.don_back; sx = keys(u, (.42, 0), (.66, -46), (1.22, -52), (1.40, 0), (1.72, -14), (1.95, 10), (2.2, -14), (2.45, 8)); up = keys(u, (.42, 0), (.66, 16), (1.22, 18), (1.36, 30), (1.52, -34), (1.70, 8), (1.88, -26), (2.02, 6), (2.18, -24), (2.32, 6), (2.6, 0)); ln = keys(u, (0, -22), (.28, 26), (.62, 22), (.86, -14), (1.3, -10), (1.55, 24), (2.1, 18), (2.4, -8))
    M.benny = lambda b, name, cx=655, top=700, **k: keep(b, name, cx=cx + sx, top=top + max(up, -34 if name == "oh" else 0), **k); M.don_back = lambda b, w=39, **k: kd(M.walk(b, "gym", 470 * u + 20, 1040, 650, 1605), w, **k)       # behind the promise of a queue a real customer walks by, and behind Don
    try: return M.d4_1(u, d)
    finally: M.benny, M.don_back = keep, kd
@once
def don62():
    """Don above his belt as a layer of his own, and the office without that part of him"""
    im = M.G62(); m = np.zeros((H, W), np.uint8); cv2.ellipse(m, (814, 1148), (77, 79), 0, 0, 360, 255, -1, cv2.LINE_AA); m = m / 255.
    for p in ([(744, 1143), (734, 1151), (727, 1163), (731, 1176), (747, 1180), (754, 1165)], [(796, 1076), (806, 1065), (820, 1062), (836, 1066), (850, 1080)],
              [(650, 1305), (655, 1291), (664, 1286), (706, 1287), (720, 1289), (729, 1299), (732, 1286), (744, 1256), (752, 1246), (764, 1237), (783, 1225), (800, 1205), (850, 1212), (856, 1223), (881, 1237), (895, 1254), (904, 1290), (904, 1332), (898, 1364), (889, 1377), (894, 1441), (881, 1451), (880, 1470), (718, 1470), (721, 1420), (716, 1386), (700, 1380), (684, 1374), (671, 1364), (667, 1345), (669, 1330), (653, 1322)]): m = np.maximum(m, M.poly(p))
    hair = np.clip((110 - im.max(2).astype(np.float32)) / 50, 0, 1) * M.poly([(764, 1026), (808, 1026), (808, 1062), (792, 1078), (764, 1078)]); m = np.maximum(m, hair); m = m * (YY < 1470); row = cv2.GaussianBlur(np.median(im[:, 935:1000], 1).astype(np.float32)[:, None], (1, 3), 0)
    k = cv2.GaussianBlur(cv2.dilate((m > .02).astype(np.uint8), np.ones((3, 3), np.uint8)).astype(np.float32), (3, 3), 0); wide = cv2.dilate((m > .02).astype(np.uint8), np.ones((11, 11), np.uint8)) * (XX > 745); wide[(YY > 1022) & (YY < 1092) & (XX > 758) & (XX < 814)] = 1; k = np.maximum(k, cv2.GaussianBlur(wide.astype(np.float32), (5, 5), 0))[..., None] * (YY < 1470)[..., None]; row = np.broadcast_to(row, im.shape).copy(); row[1280:1299, 640:726] = im[1279, 640:726]; bg = (im * (1 - k) + row * k).clip(0, 255).astype(np.uint8); return bg, M.layer(im, m)
def o62(u, d):
    """Don hauls the contract in: two pulls with his whole back, the Client does not blink"""
    bg, L = don62(); keep = M.office; M.office = lambda: (bg, np.zeros((H, W), np.float32)); kc = M.cam; M.cam = lambda im, *a, **k: im
    try: im = M.d6_2(u, d)
    finally: M.office, M.cam = keep, kc
    q = keys(u, (.06, -6), (.28, 62), (.46, 54), (.60, -4), (.82, 66), (1.0, 56), (1.13, 10)); w = ss((1462 - YY) / 400); L = cv2.remap(L, (XX - w * q).astype(np.float32), (YY - w * abs(q) * .16).astype(np.float32), cv2.INTER_LINEAR); return M.cam(M.comp(im, L), 1 + .06 * M.eio(u / 1.5), 520, 880)

# ---------------------------------------------------------------- the hall is full of people, and nobody looks (Tomas 30 Dec: Zoe passes once, the others from the npc_walkers library)
def crowd(fn, *people):
    """fn's own walk() call is replaced: people = (who, start x, speed px/s, head start, height, feet, to the right?)"""
    def f(u, d):
        keep = M.walk
        def many(im, who, *a, **k):
            for w, x0, v, h0, h, ft, right in people: im = keep(im, w, v * u + h0, x0, h, ft, flip=right) if w != "zoe" else keep(im, who, *a, **k)
            return im
        M.walk = many
        try: return fn(u, d)
        finally: M.walk = keep
    return f
p13 = crowd(M.d1_3, ("suit", 215, 430, 20, 640, 1590, True), ("zoe",) + (0,) * 6)
p101 = crowd(M.d10_1, ("green", 150, 430, 40, 640, 1440, True), ("hipster", 985, 470, 60, 668, 1482, False))
p102 = crowd(M.d10_2, ("mustard", 1010, 210, 0, 215, 1084, False), ("red", 40, 440, 40, 335, 1181, True), ("biker", 1090, 330, 20, 470, 1290, False))
import e04_open_v1 as OP       # the first second: the phone at the glass, the drop (Tomas 30 Dec)
import e04_polish_v1 as PO     # 4.1 the FIND app, 7.1 Don's eye, 8.2 and 5.1s light and shadow (Tomas 31 Dec)
import e04_strip_v2 as ST      # the contract's tail: it jams in the CEO door and lands in the office (Tomas 30 Dec)
#        name: function, drawings, the drawing of the source it starts from  (7.3, APPROVE, is out since 31 Dec, Tomas: after "He signed." three cards in a row said the same)
S_ = [("1.1", OP.d11, 8, 0), ("1.2", OP.d12, 18, 0), ("1.3", p13, 22, 0), ("b1", b1, 17, 0), ("d1", d1, 24, 0), ("b2", b2, 20, 0), ("d2", d2, 37, 0), ("4.1", b41, 39, 0), ("b3", b3, 29, 0), ("4.1b", M.d4_1, 6, 39), ("4.2", M.d4_2, 15, 0), ("4.3", M.d4_3, 28, 0),
      ("b4", b4, 32, 0), ("d3", d3, 22, 0), ("4.4", s44, 16, 0), ("5.1", M.d5_1, 14, 0), ("5.1s", PO.d51s, 14, 0), ("5.2", ST.d52, 15, 0), ("5.3", ST.d53, 8, 0), ("5.4", M.d5_4, 30, 0), ("6.1", ST.d61, ST.N61, 0), ("6.2", ST.d62, ST.N62, 0), ("7.1", ST.d71, 21, 0), ("c1", c1s, 20, 0), ("d4", d4, 19, 0), ("7.2", M.d7_2, 14, 0), ("8.2", PO.d82, 15, 0), ("10.1", p101, 16, 0), ("b5", b5, 38, 0), ("10.2", OP.closing(p102), 30, 0)]
AT, n_ = {}, 0
for q in S_: AT[q[0]] = n_ / 15.; n_ += q[2]
N, DUR = n_, n_ / 15.
def main():
    out = sys.argv[1]; os.makedirs(out, exist_ok=True); names = sys.argv[2:]
    if names == ["list"]:
        with open(os.path.join(out, "list.txt"), "w") as f: [f.write("file '%s_%02d.png'\nduration 0.0333333333\n" % (n, d)) for n, fn, k, o in S_ for d in range(k) for _ in range(2)]
        json.dump([[n, AT[n], AT[n] + k / 15.] for n, fn, k, o in S_], open(os.path.join(out, "cuts.json"), "w")); print(N * 2, DUR); return
    sz = tuple(int(v) for v in os.environ.get("E04_SIZE", "1080x1920").split("x"))
    for n, fn, k, o in S_:
        if names and n not in names: continue
        if n[0] in "bdc":
            DRY[0] = True; [fn(d / 15., d) for d in range(k)]; DRY[0] = False
        for d in range(k): im = fn((d + o) / 15., d + o); cv2.imwrite(os.path.join(out, "%s_%02d.png" % (n, d)), im if sz == (W, H) else cv2.resize(im, sz, interpolation=cv2.INTER_AREA), [cv2.IMWRITE_PNG_COMPRESSION, 2])
        g = [(t, v) for t, v in T.GATE.items() if t.split()[0] == n]; print(n, k, "gate %d bad %d" % (len(g), sum(bool(v[1]) for _, v in g)) if g else "", [(t, v[1][:1]) for t, v in g if v[1]][:3], flush=True)
if __name__ == "__main__": main()
