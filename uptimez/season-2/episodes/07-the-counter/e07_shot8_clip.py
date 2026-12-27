"""E07 shots 7-8c on Tomas's Gemini clip (27 Dec, 15:35). It came as 1280x720 out of our 9:16 start picture: exactly its band y 656-1264. The room above and below, and the tops of both heads, are ours and follow the clip's heads.
Ours too: the running count until his palm covers it; Pam's mouth where the clip gave her lips.
  python3 e07_shot8_clip.py <clip.mp4> <out.mp4> [stills dir]"""
import sys; CLIP, DST = sys.argv[1:3]; ST = sys.argv[3] if len(sys.argv) > 3 else None; sys.argv = ["x"]
import e07_start_end as EN, cv2, numpy as np, subprocess, soundfile as sf, os, cairo
P, GA, SP, S, HN = EN.P, EN.GA, EN.SP, EN.S, EN.HN; W, H, Y0, BH = 1080, 1920, 656, 608; FPS = 24
PLAN = [*range(1, 43), *(round(43 + 1.56 * i) for i in range(33)), *range(95, 97), *range(106, 135)]          # she takes the mug briskly; out as soon as the laptop is hers again

Q0 = [(424, 333), (645, 333), (645, 470), (424, 470)]                       # the white screen in the band, and how it turns (tl, tr, bl measured, br from them)
TURN = {116: ((422, 334), (642, 333), (422, 471)), 117: ((417, 334), (635, 332), (419, 472)), 118: ((412, 335), (623, 331), (416, 474)), 119: ((405, 337), (606, 330), (415, 478)), 120: ((405, 338), (584, 329), (417, 481)), 121: ((408, 340), (558, 328), (425, 484)), 122: ((419, 341), (529, 328), (437, 488)), 123: ((434, 343), (500, 327), (457, 492))}
E = lambda r: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (r, r))


def pictures():
    full = EN.picture(); dad = [SP.render(EN.CAM, EN.TV, [], behind=[EN.dad])]; room = SP.render(EN.CAM, EN.TV, [], behind=[])
    pam = SP.render(EN.CAM, EN.TV, [], behind=[lambda k: GA.armless_only(k, "pam", EN.PAM, EN.F, .62, "stare", (.7, .6))])
    def top(pic):                                                        # one head over the band's top edge, with its edge soft
        m = (cv2.absdiff(pic, room).max(2) > 10).astype(np.uint8); m[Y0 + 70:] = 0; m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, E(9)); n, L, st, _ = cv2.connectedComponentsWithStats(m); m = (L == 1 + np.argmax(st[1:, 4])).astype(np.uint8)
        c, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); cv2.drawContours(m, c, -1, 1, -1); return cv2.GaussianBlur(m.astype(np.float32), (3, 3), 0)
    return full, room, [(pam, top(pam)), (dad[0], top(dad[0]))]


HEADS = (np.s_[0:78, 4:380], np.s_[0:140, 705:1060])                     # in the band: what tells how each head has moved
def moved(g0, g, box, last):
    a, b = g0[box], g[box]; m = np.full(a.shape, 255, np.uint8)
    if box is HEADS[0]: m[:, 88:322] = 0; m[:44, 60:330] = 255           # her eyes and glasses do not count
    else: m[62:140, 70:290] = 0
    try: _, M = cv2.findTransformECC(a, b, last.copy(), cv2.MOTION_EUCLIDEAN, (3, 60, 1e-5), m, 3)
    except cv2.error: M = last.copy()
    return M


def whole(M, box):                                                       # the band's own move -> the whole picture's
    x, y = box[1].start, Y0 + box[0].start; T = np.float32([[1, 0, x], [0, 1, y], [0, 0, 1]]); return (T @ np.vstack([M, [0, 0, 1]]) @ np.linalg.inv(T))[:2]


FAST, CYCLE, CUT = (42, 75), (52, 54, 56, 58, 60), 525          # by place in PLAN. His finger alone goes nearly twice as fast: right of x 525 the band is his; five pictures from touch to touch
HITS = [14, 18] + [*range(FAST[0], FAST[1] - 3, 5)]          # when a fingertip is lowest (measured): hers, his, then his by the machine
def number(o, n, fr, t):
    a = np.full((H, W, 4), 255, np.uint8); f = cairo.ImageSurface.create_for_data(a, cairo.FORMAT_RGB24, W, H); c = cairo.Context(f); HM.hit(min((t - q for q in HITS if t >= q), default=99) / FPS); pop = HM.PRESS["pop"]; HM.button(c, 535, 997, 190, 58, HM.PRESS["down"], dx=.09); c.select_font_face("Inter", 0, 1)
    c.set_font_size(56 * pop); e = c.text_extents(n); c.set_source_rgb(.10, .62, .38); c.move_to(538 - e.width / 2 - e.x_bearing, 1113 + 12 * (pop - 1)); c.show_text(n)
    f.flush(); a = a[..., :3]
    if fr in TURN: tl, tr, bl = TURN[fr]; q = [tl, tr, (tr[0] + bl[0] - tl[0], tr[1] + bl[1] - tl[1]), bl]; up = lambda v: np.float32([(x, y + Y0) for x, y in v]); a = cv2.warpPerspective(a, cv2.getPerspectiveTransform(up(Q0), up(q)), (W, H), flags=cv2.INTER_AREA, borderValue=(255, 255, 255))
    s = np.s_[980:1150, 400:655]; w = cv2.dilate((o[s].min(2) > 214).astype(np.uint8), np.ones((3, 3), np.uint8)) > 0; o[s][w] = np.minimum(o[s], a[s])[w]; return o


def no_lips(o):
    s = np.s_[770:890, 90:330]; q = o[s].astype(int); m = ((q[..., 2] - q[..., 1] > 62) & (q[..., 2] > 120)).astype(np.uint8)
    if m.sum() < 60: return o
    y, x = np.nonzero(m); cy, cx = y.mean(), x.mean(); m = cv2.dilate(m, E(9)); near = np.zeros_like(m); cv2.ellipse(near, (int(cx), int(cy)), (48, 26), 0, 0, 360, 1, -1); m &= near; ink = o[s].max(2) < 95; m[ink] = 0
    sk = np.median(o[s][int(cy) + 22:int(cy) + 30, int(cx) - 25:int(cx) + 25].reshape(-1, 3), 0); a = cv2.GaussianBlur(m.astype(np.float32), (3, 3), 0)[..., None]; o[s] = (o[s] * (1 - a) + sk * a).astype(np.uint8)
    yy, xx = np.nonzero(ink & (near > 0))
    if len(xx) > 40: k = np.polyfit(xx, yy, 1); l, r = xx.min() + 4, xx.max() - 4; p = lambda v: (int(90 + v), int(770 + np.polyval(k, v))); cv2.line(o, p(l), p(r), tuple(int(v * 255) for v in P.kit.INK[::-1]), 10, cv2.LINE_AA)
    return o


START = int(os.environ.get("E07_START", 1005)); MOVE = .12; FACE, TICK, SHOW, FLY = 32, 11, 15, 18                                                        # the last pictures are ours: her face, the number in her glasses; it steps on her tap
CAM8 = (700, 268, 8.0)
def glasses(look, lid, tap, lit):
    """the screen is hers again: its button shines in both half-moon glasses, bent by them, half see-through; red light on her cheeks. look: her eyes; lid 0..1: one slow blink; the mouth never moves"""
    HN.left_points(); im = SP.render(CAM8, EN.TV, [lambda k: GA.lay(k, "pam", "type/press", 700, EN.F, .62, turn=(0, tap))], behind=[lambda k: GA.armless_only(k, "pam", 700, EN.F, .62, "stare", look)])
    for e in (EYES if lid else ()):
        ys = np.nonzero(e)[0]; y0, y1 = ys.min(), ys.max(); cut = int(y0 + (y1 - y0) * lid); up = e.copy(); up[cut:] = 0; im[up > 0] = SKIN; line = e.copy(); line[:max(0, cut - 11)] = 0; line[cut + 1:] = 0; im[line > 0] = [int(v * 255) for v in P.kit.INK[::-1]]
    s = np.s_[700:960, 200:880]; m = (np.abs(im[s].astype(int) - LENS_BGR).max(2) < 9).astype(np.uint8); k, L, st, _ = cv2.connectedComponentsWithStats(m); two = sorted(sorted(range(1, k), key=lambda i: -st[i, 4])[:2], key=lambda i: st[i, 0]); assert len(two) == 2 and min(st[i, 4] for i in two) > 5000, "her glasses are not found"
    glow = np.zeros((H, W), np.float32); LENSES.clear()
    for i in two:
        x, y, w, h = (int(v) for v in st[i][:4]); x, y = x + 200, y + 700; a = np.full((H, W, 4), 255, np.uint8); f = cairo.ImageSurface.create_for_data(a, cairo.FORMAT_RGB24, W, H); c = cairo.Context(f); c.set_source_rgb(*((1, .84, .82) if lit else (.97, .98, 1))); c.paint(); HM.button(c, x + w / 2, y + 3, w * .90, h * .60, lit); f.flush()
        Y, X = np.mgrid[0:H, 0:W].astype(np.float32); u = np.clip((X - x - w / 2) / (w / 2), -1.2, 1.2); bent = cv2.remap(a[..., :3].copy(), X, Y + 13 * u * u - 2, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)          # its ends curl up with the glass
        al = np.zeros((H, W), np.float32); al[s] = (L == i); full = np.zeros((H, W), np.uint8); yy, xx = np.nonzero(al); cv2.fillConvexPoly(full, cv2.convexHull(np.stack([xx, yy], 1).astype(np.int32)), 1); LENSES.append((float(x + w / 2), float(y + h / 2), cv2.GaussianBlur(full.astype(np.float32), (3, 3), 0))); al = cv2.GaussianBlur(al, (3, 3), 0)[..., None] * (.92 if lit else .74); im = (im * (1 - al) + bent * al).astype(np.uint8); cv2.ellipse(glow, (x + w // 2, y + h + 34), (int(w * .62), 62), 0, 0, 360, 1, -1)
    g = cv2.resize(cv2.GaussianBlur(cv2.resize(glow, (W // 8, H // 8)), (0, 0), 5), (W, H))[..., None] * (.34 if lit else .16); return (im * (1 - g) + np.array((96, 104, 255)) * g).astype(np.uint8)


SKIN = None
def beat(t):
    """her last pictures, t in 24ths: a look at him, the button, and she does it"""
    return (1.5, -.1) if t < 7 else (.35, .95), 0.0, -.12 if TICK - 4 <= t < TICK - 1 else 0.0, t >= TICK


AIM, S0 = (560, 1235), .24                                                # the point of the first picture that sits in the glass: between Don's face and the cannon
def fly(im, first, t):
    """the seam: after the tap the hall is in her glasses, and the camera goes through the right one. The next picture is the film's first one, at the same size and place"""
    u = 0 if t < FLY else (t - FLY + 1) / (FACE - FLY + 1); e = u * u * (3 - 2 * u); sc = S0 ** (1 - e); zm = 60 ** (u ** 1.15); a = np.zeros((H, W, 3), np.uint8); m = np.zeros((H, W), np.float32)
    for q, (cx, cy, mask) in enumerate(LENSES):
        if q == 0 and u > .6: continue
        fx, fy = LENSES[1][:2]; tx, ty = (fx + (AIM[0] - fx) * e, fy + (AIM[1] - fy) * e); X, Y = tx + (cx - fx) * zm, ty + (cy - fy) * zm          # where this glass is now
        s_ = sc if q else S0 * zm; pic = cv2.warpAffine(first, np.float32([[s_, 0, X - s_ * AIM[0]], [0, s_, Y - s_ * AIM[1]]]), (W, H), flags=cv2.INTER_AREA if s_ < .6 else cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        k = cv2.warpAffine(mask, np.float32([[zm, 0, X - zm * cx], [0, zm, Y - zm * cy]]), (W, H), flags=cv2.INTER_LINEAR); a = np.where(k[..., None] > m[..., None], pic, a); m = np.maximum(m, k)
    fx, fy = LENSES[1][:2]; tx, ty = (fx + (AIM[0] - fx) * e, fy + (AIM[1] - fy) * e); im = cv2.warpAffine(im, np.float32([[zm, 0, tx - zm * fx], [0, zm, ty - zm * fy]]), (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); m = m[..., None] * (.9 + .1 * min(1, u * 4)); return (im * (1 - m) + a * m).astype(np.uint8)


LENS_BGR = HM = None; EYES = []; LENSES = []
def lens():
    """the glass's own colour in this picture, over skin"""
    global LENS_BGR; im = SP.render(CAM8, EN.TV, [], behind=[lambda k: GA.armless_only(k, "pam", 700, EN.F, .62, "stare", (.35, .9))]); LENS_BGR = np.median(im[850:866, 375:405].reshape(-1, 3), 0); globals()["SKIN"] = np.median(im[1045:1065, 500:580].reshape(-1, 3), 0)
    q = np.s_[600:830, 200:880]; f = SP.render(CAM8, EN.TV, [], behind=[lambda k: GA.armless_only(k, "pam", 700, EN.F, .62, "stare", (0, .3))])[q]; m = cv2.morphologyEx((f.min(2) > 243).astype(np.uint8), cv2.MORPH_OPEN, E(5)); k, L, st, ce = cv2.connectedComponentsWithStats(m)
    for side in (0, 1):                                                    # the shape of each eye, from the whites round a pupil that looks straight on
        y, x = np.nonzero(np.isin(L, [i for i in range(1, k) if st[i, 4] > 500 and ce[i][1] < 190 and (ce[i][0] > 340) == bool(side)])); e = np.zeros((H, W), np.uint8); cv2.fillConvexPoly(e, cv2.convexHull(np.stack([x + 200, y + 600], 1).astype(np.int32)), 1); EYES.append(cv2.dilate(e, E(5)))


def main():
    full, room, heads = pictures(); cap = cv2.VideoCapture(CLIP); F = {}; n = 0
    while True:
        ok, f = cap.read(); n += 1
        if not ok: break
        F[n] = cv2.resize(f, (W, BH), interpolation=cv2.INTER_AREA)
    F0 = dict(F); gray = lambda n: cv2.cvtColor(F[n], cv2.COLOR_BGR2GRAY); g0 = gray(1); last = [np.eye(2, 3, dtype=np.float32) for _ in HEADS]; base = full.copy(); base[:Y0] = room[:Y0]; far = []
    sys.argv = ["x", CLIP, DST]; import e07_shot1_clip as A, e07_mid; globals()["HM"] = HM = e07_mid; vo = sf.read(os.path.join(P.HERE, "voices/7_father.wav")); A.SAY.clear(); A.SAY["7_father"] = MOVE; A.V = {"7_father": vo}; lip = A.lips("7_father"); talk = lambda t: MOVE - .06 <= t < MOVE + len(vo[0]) / vo[1] + .15          # only now: e07_mid moves Father's mark, and our pictures of him are made
    # the count: a step each time his finger comes down or hers does; it runs faster than anyone taps
    step = lambda t: START + sum(t >= q for q in HITS)
    e = subprocess.Popen(("ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r %d -i - -i /tmp/e07/clip4_cut.wav -c:v libx264 -crf 15 -pix_fmt yuv420p -vf scale=out_color_matrix=bt709 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 192k -shortest -movflags +faststart" % FPS).split() + [DST], stdin=subprocess.PIPE)
    for t in range(*FAST): f = F0[PLAN[t]].copy(); f[:, CUT:] = F0[CYCLE[(t - FAST[0]) % 5]][:, CUT:]; F[PLAN[t]] = f
    for t, n in enumerate(PLAN):
        o = base.copy(); o[Y0:Y0 + BH] = F[n]; g = gray(n)
        for i, (pic, al) in enumerate(heads):
            last[i] = moved(g0, g, HEADS[i], last[i]); M = whole(last[i], HEADS[i]); far.append((n, i, M[0, 2], M[1, 2])); p = cv2.warpAffine(pic, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); a = cv2.warpAffine(al, M, (W, H))[:Y0 + 2, :, None]
            fade = np.ones((Y0 + 2, 1, 1), np.float32); fade[-2:] = np.float32([.66, .33])[:, None, None]; a = a * fade; o[:Y0 + 2] = (o[:Y0 + 2] * (1 - a) + p[:Y0 + 2] * a).astype(np.uint8)
        if n < 124: o = number(o, "{:,}".format(step(t)), n, t)
        if n > 145: o = no_lips(o)
        if t // 2 in lip or talk(t / FPS):
            x, y = M @ np.array([882, 824, 1]); sk = np.median(o[int(y) + 24:int(y) + 32, int(x) - 20:int(x) + 20].reshape(-1, 3), 0)[::-1] / 255
            if t // 2 in lip: a = np.dstack([o, np.full((H, W), 255, np.uint8)]).copy(); f = cairo.ImageSurface.create_for_data(a, cairo.FORMAT_RGB24, W, H); c = cairo.Context(f); c.translate(x, y); c.scale(2.75, 2.75); A.IM.mouth(P.kit.Ctx(c, 0), 0, 0, lip[t // 2], tuple(sk), erase=(16, 8)); f.flush(); o = a[..., :3].copy()
            if talk(t / FPS): o = HM.side(o, "Move over.", (375, 386), 359, 338)
        e.stdin.write(cv2.cvtColor(o, cv2.COLOR_BGR2RGB).tobytes())
        if ST: os.makedirs(ST, exist_ok=True); cv2.imwrite(ST + "/%03d.png" % n, o)
    lens(); seen = {}; first = cv2.imread("/tmp/e07/first.png")
    for t in range(FACE):
        key = beat(t)
        if key not in seen: seen[key] = glasses(*key)
        o = seen[key] if t < SHOW else fly(seen[key], first, t); e.stdin.write(cv2.cvtColor(o, cv2.COLOR_BGR2RGB).tobytes()); ST and cv2.imwrite(ST + "/face_%02d.png" % t, o)
    e.stdin.close(); e.wait(); print((len(PLAN) + FACE) / FPS, "s, count to", step(99))


def sound():
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", CLIP, "-ar", "48000", "/tmp/e07/clip4.wav"]); a, sr = sf.read("/tmp/e07/clip4.wav", always_2d=True); k = sr // FPS; out = []; s = 0
    while s < len(PLAN):
        e = s
        while e + 1 < len(PLAN) and PLAN[e + 1] == PLAN[e] + 1: e += 1
        x = a[(PLAN[s] - 1) * k:PLAN[e] * k].copy(); r = 480; x[:r] *= np.linspace(0, 1, r)[:, None]; x[-r:] *= np.linspace(1, 0, r)[:, None]; out.append(x); s = e + 1
    v, r = sf.read(os.path.join(P.HERE, "voices/7_father.wav")); from scipy import signal; v = np.tanh(signal.resample_poly(v, sr, r) * 1.95) * .62
    out.append(np.zeros((FACE * k, a.shape[1]))); out = np.concatenate(out); out = np.tanh(out * 5) * .4; b, _ = sf.read("/tmp/e07/clip3.wav", always_2d=True); b = b.mean(1)[15 * k:20 * k]; b = b / np.abs(b).max() * np.linspace(1, 0, len(b)) ** 2 * .17
    i, e = 36 * k, (FAST[1] + 2) * k; out[i:e] *= .12          # his finger has our own tempo there, so the clip's taps go and ours come
    for q in [n for n in HITS if n >= FAST[0]] + [len(PLAN) + TICK]: i = int((q - .5) * k); out[i:i + len(b)] += b[:len(out) - i, None]
    n = (FACE - FLY + 2) * k; w = np.random.default_rng(5).normal(0, 1, n); w = signal.sosfilt(signal.butter(2, (300, 2600), "band", fs=sr, output="sos"), w); w *= (np.arange(n) / n) ** 2 * np.clip((n - np.arange(n)) / (.8 * k), .25, 1); i = len(out) - n; out[i:] += (w / np.abs(w).max() * .10)[:, None]          # the camera goes in
    f, _ = sf.read("/tmp/e07/clip2.wav", always_2d=True); f = f[:6 * k] * np.linspace(0, 1, 6 * k)[:, None] * .84 / 1.6; out[-6 * k:] += f.mean(1)[:, None]          # the hall's own sound, up to the film's first picture
    j = int(MOVE * sr); out[j:j + len(v)] = out[j:j + len(v)] * .35 + v[:, None] / 1.6; sf.write("/tmp/e07/clip4_cut.wav", out, sr)


if __name__ == "__main__": sound(); main()
