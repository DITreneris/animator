"""E04, the talking shots (Tomas 30 Dec: no dialogue, no close shots, no acting; the words approved 12:31). Close shots of Benny, Don and
the Client from what the season has: Benny's body sheets and his 48 faces, Don's approved front cut-outs (don_seat_cut) with library faces
(dface), the office take 48. Nothing new is painted.   python3 e04_talk_v1.py <out dir>   -> stills"""
import os, sys, functools, cv2, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); S2 = os.path.normpath(os.path.join(HERE, "..", "..")); os.environ.setdefault("UPTIMEZ_CANON", "/home/claude/ag/canon")
sys.path[:0] = [HERE, os.path.join(S2, "episodes/inserts/word-of-mouth"), os.path.join(S2, "runway/reusable/don-faces-on-paint")]
import e04_film_v1 as M, e04_benny_hands_v1 as BH, don_seat_cut as DC, dface as DF
W, H = 1080, 1920; FACES = os.path.join(S2, "characters/new_faces_library/benny"); once = functools.lru_cache(None)
YY, XX = M.YY, M.XX


# ---------------------------------------------------------------- Benny
def crop(im, cx, cy, z):
    """z times closer, (cx, cy) in the middle"""
    return cv2.warpAffine(im, np.float32([[z, 0, W / 2 - cx * z], [0, z, H / 2 - cy * z]]), (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
@once
def face(no):
    f = cv2.imread(os.path.join(FACES, "%02d.png" % no), -1); ys, xs = np.nonzero(f[..., 3] > 128); return f[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
@once
def parts(pose, no, mirror=False):
    """a pose of his sheets without its head, and a face of his library where it was: (head, body) layers, cap x/top/width, chin y"""
    z = M.pose(pose, mirror).copy(); hx, ht, hw = BH.hat(z); f = face(no); c = f[:int(f.shape[0] * .28)]; xs = np.nonzero((c[..., 3] > 128).sum(0) > 8)[0]; s = hw * 1.03 / (xs[-1] - xs[0]); L = cv2.warpAffine(M.pm(f), np.float32([[s, 0, hx - (xs[0] + xs[-1]) / 2 * s], [0, s, ht - 2]]), (z.shape[1], z.shape[0]), flags=cv2.INTER_CUBIC).clip(0, 255)
    p = M.pm(z); h, w = z.shape[:2]; yy, xx = np.mgrid[0:h, 0:w]; hs = cv2.cvtColor(z[..., :3], cv2.COLOR_BGR2HSV); red = ((hs[..., 1] > 150) & ((hs[..., 0] < 6) | (hs[..., 0] > 172)) & (hs[..., 2] > 120) & (z[..., 3] > 128) & (yy > ht + 1.0 * hw) & (yy < ht + 2.2 * hw) & (np.abs(xx - hx) < .6 * hw)).astype(np.uint8)
    red = M.big(cv2.morphologyEx(red, cv2.MORPH_CLOSE, np.ones((25, 25), np.uint8))); top = np.array([np.nonzero(red[:, x])[0][0] if red[:, x].any() else 10 ** 6 for x in range(w)]); ry = int(np.percentile(top[top < 10 ** 6], 60)); scarf = cv2.dilate(red, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15))) > 0       # the chin lies over the neckerchief's band, its knot hangs free
    own = (yy < ry - 4) & (np.abs(xx - hx) < .70 * hw) & ~scarf; own |= (yy < ry - .42 * hw) & (np.abs(xx - hx) < 1.0 * hw) & (yy < ht + 1.25 * hw)
    q = p * (1 - cv2.GaussianBlur(own.astype(np.float32), (0, 0), .8)[..., None]); f2 = face(2); c2 = np.nonzero((f2[:int(f2.shape[0] * .28), :, 3] > 128).sum(0) > 8)[0]; chin = ht - 2 + f2.shape[0] * hw * 1.03 / (c2[-1] - c2[0]); dy = ry + .13 * hw - chin; L = cv2.warpAffine(L, np.float32([[1, 0, 0], [0, 1, dy]]), (w, h))
    return L, q, hx, ht, hw, ry + .13 * hw
@once
def body(pose, no, mirror=False):
    L, q = parts(pose, no, mirror)[:2]; p = L + q * (1 - L[..., 3:] / 255); a = np.maximum(p[..., 3:], 1e-3) / 255
    return np.dstack([(p[..., :3] / a).clip(0, 255), p[..., 3]]).astype(np.uint8)
@once
def bg(): im = M.bg42().copy(); k = M.poly([(84, 350), (590, 345), (600, 540), (84, 545)], 3)[..., None]; w = np.median(im[300:560, 625:650], 1); w = cv2.GaussianBlur(np.broadcast_to(w[:, None], (260, W, 3)).astype(np.float32), (0, 0), 9); im = im.astype(np.float32); im[300:560] = im[300:560] * (1 - k[300:560]) + w * k[300:560]; return im.clip(0, 255).astype(np.uint8)
def benny_cu(pose, no=None, cx=560, cy=925, z=2.0, stuck=False, mirror=False, dy=0):
    bg = globals()["bg"]() if not stuck else M.N.stuck(M.bg42().copy(), False); s = body(pose, no, mirror) if no else M.pose(pose, mirror); hx, ht, hw = BH.hat(s); k = BH.CAP / hw * z; bg = crop(bg, cx, cy, z); X, Y = W / 2 + (655 - cx) * z, H / 2 + (700 + dy - cy) * z
    L = cv2.warpAffine(M.pm(s), np.float32([[k, 0, X - hx * k], [0, k, Y - ht * k]]), (W, H), flags=cv2.INTER_CUBIC).clip(0, 255); back = H / 2 + (BH.BACK - cy) * z; keep = (YY < back).astype(np.float32); return M.comp(bg, L * keep[..., None])


# ---------------------------------------------------------------- Don
@once
def hall():
    """what Benny sees from behind his counter: order 38b without his own hand and phone; the floor drawn again in its colours"""
    im = cv2.resize(cv2.imread(os.path.join(HERE, "set/set_gemini/pov/38b_empty_hall.jpg")), (W, H), interpolation=cv2.INTER_CUBIC); out = im.copy(); y0, y1 = 898, 1476; fl = M.poly([(68, y0 - 6), (850, y0 - 6), (1010, 942), (1010, y1), (68, y1)]) > .5
    v = np.clip((YY - y0) / (y1 - y0), 0, 1); base = np.float32([150, 98, 84]) * (1 - v[..., None]) + np.float32([166, 112, 98]) * v[..., None]; g = np.exp(-(((XX - 900) / 300) ** 2 + ((YY - 1420) / 210) ** 2))[..., None]; base = base * (1 - .8 * g) + np.float32([88, 160, 222]) * .8 * g
    s_, c = M.surf(); c.rectangle(68, y0, 942, y1 - y0); c.clip(); vx, vy = 520, 640; ys = [y0 + 578 * q for q in (.03, .13, .27, .46, .70)]; [(c.move_to(60, y + 14 * (i % 2)), c.line_to(1020, y + 6)) for i, y in enumerate(ys)]; [(c.move_to(vx + (x - vx) * (y0 - vy) / (y1 - vy), y0), c.line_to(x, y1)) for x in range(-1500, 2700, 215)]; c.set_source_rgba(.17, .21, .38, .8); c.set_line_width(4.5); c.stroke(); base = M.over(base.clip(0, 255).astype(np.uint8), s_)
    m = cv2.dilate((M.poly([(150, 915), (560, 890), (670, 1010), (670, 1300), (560, 1478), (68, 1478), (90, 1080)]) > .5).astype(np.uint8), np.ones((3, 3))) > 0; out[fl] = base[fl]; wall = m & ~fl & (YY < y0); out[wall] = np.median(im[800:870, 200:700].reshape(-1, 3), 0); out[1478:] = np.median(im[1478:, 800:1000], 1)[:, None]; out[y0 - 8:y0 - 3, 68:852] = (34, 24, 26); return out
HEAD = {"point": (318, 268, 281), "calm": (876, 712, 112), "worry": (878, 718, 112), "shock": (893, 717, 112)}
def clean(d):
    """the cut's loose edge: what lies outside his ink line goes, the outline is drawn again even"""
    d = d.copy(); m = (d[..., 3] > 128).astype(np.uint8); H_ = m.shape[0]; ink = d[..., :3].max(2) < 105; K = np.ones((3, 3), np.uint8); pad = lambda q: cv2.copyMakeBorder(q, 0, 40, 0, 0, cv2.BORDER_REPLICATE)
    q = m.copy()
    for _ in range(9): e = cv2.erode(pad(q), K)[:H_]; q[(q > 0) & (e == 0) & ~ink] = 0
    q = cv2.morphologyEx(pad(q), cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (31, 31)))[:H_] & m; q = M.solid(M.big(cv2.morphologyEx(q, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))))
    a = cv2.GaussianBlur(pad(q).astype(np.float32), (0, 0), 4.)[:H_]; a = np.clip((a - .5) * 5 + .5, 0, 1); hair = cv2.dilate(m, K) & (np.arange(H_)[:, None] < np.nonzero(m.sum(1) > 90)[0][0] + 26); a = np.maximum(a, d[..., 3] / 255. * hair * (d[..., :3].max(2) < 120)); body_ = q > 0
    rim = np.clip((cv2.GaussianBlur(cv2.erode(pad(q), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9))).astype(np.float32), (0, 0), 2.)[:H_] - .5) * 3 + .5, 0, 1); rgb = d[..., :3].astype(np.float32); inkc = np.float32([24, 18, 30]); near = (1 - rim)[..., None]; rgb = rgb * (1 - near) + inkc * near; return np.dstack([rgb, a * 255]).clip(0, 255).astype(np.uint8)
@once
def don(pose, no):
    """his cut-out with a library face; -> RGBA facing left, head centre x, y, head width"""
    d = clean(DC.don(pose)); f, (x0, y0, _, _), k, line, poly, hair, (cx, cy, rx, ry), hand = DC.P[pose]; big = pose != "point"; X, Y, R = (int((cx - x0) * k), int((cy - y0) * k), int(rx * k)) if big else (cx, cy, rx)
    if no:
        im = d[..., :3].copy(); q = DF.put(pose, im, no, X - .06 * R, Y + .12 * R, 1.74 * R, sx=.95, seed=(X, int(Y - .55 * R)), box=(int(X - 1.02 * R), int(Y - 1.04 * R), int(X + 1.02 * R), int(Y + 1.04 * R)), ylim=int(Y - .52 * R)); d[..., :3] = q
    return d, X, Y, 2 * R
def don_put(base, pose, no, x, y, hw, mirror=True, line=None):
    d, X, Y, w = don(pose, no); s = hw / w; A = np.float32([[-s, 0, x + X * s], [0, s, y - Y * s]]) if mirror else np.float32([[s, 0, x - X * s], [0, s, y - Y * s]]); L = cv2.warpAffine(M.pm(d), A, (W, H), flags=cv2.INTER_AREA if s < 1 else cv2.INTER_CUBIC).clip(0, 255)
    if line: L = L * (YY < line)[..., None]
    return M.comp(base, L)
def don_cu(pose, no, z=1., hw=560, x=520, y=900):
    im = don_put(hall(), pose, no, x, y, hw, True, 1482); return crop(im, x + (540 - x) / z, y + 60 / z, z) if z != 1 else im


# ---------------------------------------------------------------- the office
@once
def office(take=2): return cv2.resize(cv2.imread(os.path.join(HERE, "set/set_gemini/office/48_take%d.jpg" % take)), (W, H), interpolation=cv2.INTER_CUBIC)
def client_cu(z=1.9, mouth=0, cx=500, cy=740):
    """he never takes his eyes off the TV; mouth 0 shut (his own line), 1 half, 2 open"""
    im = crop(office(1), cx, cy, z)
    if not mouth: return im
    s, c = M.surf(); c.translate(W / 2 - cx * z, H / 2 - cy * z); c.scale(z, z); o = 9 if mouth == 1 else 19
    def path(): c.new_path(); c.move_to(513, 671); c.curve_to(524, 653, 540, 642, 559, 638); c.line_to(560, 638 + o * .5); c.curve_to(561, 645 + o, 543, 662 + o, 527, 670 + o * .6); c.curve_to(520, 673 + o * .3, 514, 675, 513, 671); c.close_path()
    path(); c.set_source_rgb(.30, .06, .07); c.fill(); path(); c.save(); c.clip(); c.move_to(513, 671); c.curve_to(524, 653, 540, 642, 559, 638); c.set_source_rgb(.96, .94, .90); c.set_line_width(o * .75); c.stroke(); c.restore(); path(); c.set_source_rgb(.13, .07, .07); c.set_line_width(4.2); c.set_line_join(1); c.stroke(); return M.over(im, s)
def c_say(mouth=2): cx = 465; return say(client_cu(1.7, mouth, cx, 797), "13", "Is he found?", "right", (271 + (566 - cx) * .85, 360), (270 + (440 - cx) * .85, 296, 85), at=335, w=130)
def don_office(pose, no):
    col = np.median(office(1)[215:600, 850:875], 1); b = np.repeat(cv2.resize(col[:, None], (1, H), interpolation=cv2.INTER_LINEAR), W, 1).clip(0, 255).astype(np.uint8); return don_put(b, pose, no, 600, 1035, 760, False)


# ---------------------------------------------------------------- the lines: one bubble, measured once, the gate on its pixels
GATE = {}
def say(im, tag, text, place, tip, face, at=None, w=300, tip0=None):
    """place side-left / side-right / overhead; tip and face in 540 units; at: the box's free coordinate"""
    s, c = M.surf(); c.scale(2, 2); M.speech.series_look(); k = M.Ctx(c, 0); rows, size, font, bw, bh = M.speech._metrics(k, text, False, w); g = 15; x, y = tip0 or tip
    box = dict(left=(x - g - bw, (at or y) - bh / 2), right=(x + g, (at or y) - bh / 2), overhead=((at or x) - bw / 2, y - g - bh), below=((at or x) - bw / 2, y + g))[place]; box = (box[0], box[1], box[0] + bw, box[1] + bh); M.speech._paint(k, box, tip, rows, size, font); out = M.over(im, s)
    s5 = M.cairo.ImageSurface(M.cairo.FORMAT_ARGB32, 540, 960); arr = np.ndarray((960, 540, 4), np.uint8, s5.get_data()); arr[:] = cv2.cvtColor(cv2.resize(out, (540, 960), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2BGRA); s5.mark_dirty(); GATE[tag] = ([round(v) for v in box], M.speech_gate.check(s5, box, tip, [face], above=tip if place == "overhead" else None, aim=tip, avoid=[M.speech_gate.RAIL])); return out
def b_say(tag, text, **kw):
    im = benny_cu(**kw); z, cx, cy = kw.get("z", 2.0), kw.get("cx", 560), kw.get("cy", 925); hw = BH.CAP * z / 2; x = 270 + (655 - cx) * z / 2; top = 480 + (700 - cy) * z / 2; return say(im, tag, text, "left", (x - .60 * hw, top + 1.12 * hw), (x, top + .92 * hw, .56 * hw), w=200)
def d_say(tag, text, pose, no, z=1., hw=560, x=520, y=900, tx=-.1, office_=False, bx=None, w=300):
    im = don_office(pose, no) if office_ else don_cu(pose, no, z, hw, x, y); X, Y, R = (300, 517, 190) if office_ else (270, (y - (y + 60 / z)) * z / 2 + 480 if z != 1 else y / 2, hw * z / 4); X = x / 2 if z == 1 and not office_ else X; return say(im, tag, text, "overhead", (X + tx * R, Y - R * .985 + 6), (X, Y, R * .9), at=X + (tx if bx is None else bx) * R, w=w)
STILLS = {"01": lambda: say(M.d1_1(.2, 3), "01", "Fresh bagels!", "below", (424, 529), (428, 480, 42), at=409, w=120), "02": lambda: M.d1_3(.6, 9), "03": lambda: b_say("03", "Hello?", pose="flat", no=22), "04": lambda: d_say("04", "Want to be found?", "point", 82, hw=480, x=430, y=930, tx=-.45, bx=-.55, w=170),
          "05": lambda: b_say("05", "I'm right here.", pose="chest", no=21), "06": lambda: d_say("06", "Not online.", "calm", 76, 1.3, tx=-.42, bx=-.46), "07": lambda: M.d4_1(2.1, 31), "08": lambda: b_say("08", "All of them? For me?", pose="oh", no=21), "09": lambda: say(M.d4_4(.8, 12), "09", "Sign here.", "overhead", (136, 508), (138, 560, 48), at=120),
          "10": lambda: M.d4_3(1.8, 27), "11": lambda: b_say("11", "That's long.", pose="clasp", no=27), "12": lambda: d_say("12", "That's standard.", "calm", 117, 1.3, tx=-.5, bx=-.66), "13": lambda: c_say(), "14": lambda: d_say("14", "He signed.", "calm", 83, office_=True, tx=.4, bx=.52), "15": lambda: M.d10_1(.5, 7), "16": lambda: b_say("16", "I'm right here.", pose="chest", no=19)}
if __name__ == "__main__":
    o = sys.argv[1]; os.makedirs(o, exist_ok=True)
    for n in sys.argv[2:] or STILLS: cv2.imwrite(os.path.join(o, n + ".png"), STILLS[n]())
    for t, g in GATE.items(): print(t, g)
