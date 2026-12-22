"""Bloopers: the Runway takes (riders rolling in place on green) keyed and drawn anywhere at any scale.
load("A", mp4) -> premultiplied BGRA frames of its loop; draw(k, "A", x, feet, s, t): as blp_board.ride, from the take."""
import cv2, numpy as np, cairo, math
import blp_board as B
T = {}
GEO = {"A": (960 / 3.35 + 34, 1000 / 3.35), "B": (960 / 3.35 - 42, 1015 / 3.35)}      # blp_runway_keys.flat's throne x, feet
ZT = 3.35 * 1280 / 1920                                                              # take px per unit at s 0.60


MATS, CARD, SWING, LID = {}, {}, [0.0], [False]                                  # clean_tag's card per frame; the held frame's own swing and Pam's blink
POLY = np.float32([(422, 164), (413, 174), (413, 237), (541, 237), (541, 174), (531, 164)])   # take B's card, upright; it hangs from EYE
EYE = (476, 175.5)
KEEP = {"A": (715, 350, 790, 490), "B": (795, 360, 870, 500)}      # take px: Pam's green lanyard and badge; no green anywhere else


def key(im, keep=None):
    f = im.astype(np.float32); bg = np.median(f[:, :200].reshape(-1, 3), 0)
    d = f[..., 1] - np.maximum(f[..., 0], f[..., 2]); D = bg[1] - max(bg[0], bg[2])
    m = np.clip((d - 72) / (D - 14 - 72), 0, 1)[..., None]                             # 1 = ground; Pam's lanyard (d ~56) stays
    fg = np.clip(f - m * bg, 0, 255); a = 1 - m                                         # premultiplied, the green taken out
    lim = np.maximum(fg[..., 0], fg[..., 2]) + 60 * a[..., 0]; fg[..., 1] = np.minimum(fg[..., 1], lim)
    e = cv2.dilate((a[..., 0] < .97).astype(np.uint8), np.ones((9, 9), np.uint8)) > 0
    if keep: q = np.ones(e.shape, bool); q[keep[1]:keep[3], keep[0]:keep[2]] = False; e |= q  #          # the outline next to the ground: no green at all
    fg[..., 1] = np.where(e, np.minimum(fg[..., 1], np.maximum(fg[..., 0], fg[..., 2])), fg[..., 1])
    return np.ascontiguousarray(np.dstack([np.minimum(fg, a * 255), a * 255]).astype(np.uint8))


PIV = {"A": (646, 122), "B": (476, 132)}                                            # the cord's knot, take px
SRC = {"A": "A_robot_pushes_pam_first.png", "B": "B_pam_pushes_robot_first.png"}


def clean_tag(frames, name):
    """the take smears the tag's letters as it swings: find its angle in every frame and lay our own card's face back on it."""
    import os
    src = cv2.resize(cv2.imread(os.path.join(B.OUT, "runway", SRC[name])), (1280, 720), interpolation=cv2.INTER_AREA)
    if name == "A":                                                      # B's card is the same drawing with no hair over it
        q = cv2.resize(cv2.imread(os.path.join(B.OUT, "runway", SRC["B"])), (1280, 720), interpolation=cv2.INTER_AREA)
        src = cv2.warpAffine(q, np.float32([[1, 0, PIV["A"][0] - PIV["B"][0]], [0, 1, PIV["A"][1] - PIV["B"][1]]]), (1280, 720))
    px, py = PIV[name]; x0, y0, x1, y1 = px - 56, py + 46, px + 57, py + 99              # inside the card's outline
    face = np.zeros((720, 1280), np.uint8); face[y0:y1, x0:x1] = 255
    face[y0:y0 + 9, px - 14:px + 15] = 0                                                  # the eyelet and the cord stay the take's
    src2 = src
    R = (slice(py - 10, py + 135), slice(px - 100, px + 105)); out, angs = [], []
    fz = [cv2.GaussianBlur(f[R].astype(np.float32), (0, 0), 3) for f in frames]; cand = {}
    full = np.zeros((720, 1280), np.uint8); full[py + 30:py + 104, px - 66:px + 67] = 255
    if name == "A": full[py + 74:, px + 8:] = 0                                            # not where Pam's hair lies over it
    for a in np.arange(-20, 20.1, 1.0):
        M = cv2.getRotationMatrix2D((px, py), float(a), 1)
        cand[a] = (cv2.GaussianBlur(cv2.warpAffine(src2, M, (1280, 720), flags=cv2.INTER_CUBIC)[R].astype(np.float32), (0, 0), 3), cv2.warpAffine(full, M, (1280, 720))[R] > 128)
    for f, z in zip(frames, fz):
        sc = {}
        for a, (w, m) in cand.items():
            m2 = m & (z[..., 2] > 120) ; sc[a] = np.abs(z - w).mean(2)[m].clip(0, 90).mean()
        a = min(sc, key=sc.get); angs.append(a)
    mats = []; angs = np.array(angs); ox, oy = R[1].start, R[0].start; h2 = lambda im: cv2.resize(im, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA)
    sp, mp = h2(src2[R]), h2(full[R]); cx, cy = (px - ox) / 2, (py + 45 - oy) / 2          # turned about the eyelet, then moved: the take shifts the card
    for i, f in enumerate(frames):
        best = None; z = cv2.GaussianBlur(h2(f[R]), (0, 0), .8)
        for a in np.arange(angs[i] - 9, angs[i] + 9.1, 1.0):
            M0 = cv2.getRotationMatrix2D((cx, cy), float(a), 1)
            for dx in range(-13, 14):
                for dy in range(-5, 6):
                    M = M0.copy(); M[0, 2] += dx; M[1, 2] += dy
                    m = cv2.warpAffine(mp, M, (sp.shape[1], sp.shape[0]), flags=cv2.INTER_NEAREST)
                    e = cv2.mean(cv2.absdiff(cv2.warpAffine(sp, M, (sp.shape[1], sp.shape[0])), z), m); e = e[0] + e[1] + e[2]
                    if best is None or e < best[0]: best = (e, a, dx, dy)
        M = cv2.getRotationMatrix2D((px, py + 45), float(best[1]), 1); M[0, 2] += 2 * best[2]; M[1, 2] += 2 * best[3]; best = (best[0], M)
        M = best[1]; mats.append(M); w = cv2.warpAffine(src2, M, (1280, 720), flags=cv2.INTER_CUBIC); m = cv2.warpAffine(face, M, (1280, 720), flags=cv2.INTER_LINEAR).astype(np.float32) / 255
        lit = cv2.morphologyEx((f[..., 2] > 118).astype(np.uint8), cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8)); lit = cv2.erode(lit, np.ones((3, 3), np.uint8))
        m = cv2.GaussianBlur(m * lit, (0, 0), .7)[..., None]; out.append(np.clip(f * (1 - m) + w * m, 0, 255).astype(np.uint8))
    MATS[name] = mats; print(name, "tag angles", angs[::6]); return out


HANDS = [False]                                                   # opt-in (1a shows her whole): take B's cut wrist gets the library's hand, the pushing hand its grip


def lib_hands():
    import os
    im = cv2.imread(os.path.join(B.CANON, "the-blueprint/rough_work/pic_hands/pam_gemini/library_v1/pam_library_D_basic.png")); n = im.shape[0] / 4
    def part(x0, y0, x1, y1):                                     # sheet px at 1200
        q = 1254 / 1200; c = im[int(y0 * q):int(y1 * q), int(x0 * q):int(x1 * q)]; i = c.astype(int)
        skin = ((i[..., 2] > 225) & (i[..., 1] > 185) & (i[..., 1] < 240) & (i[..., 0] < 205) & (i[..., 2] - i[..., 0] > 40)).astype(np.uint8)
        nl, l, st, _ = cv2.connectedComponentsWithStats(cv2.morphologyEx(skin, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))); j = 1 + int(np.argmax(st[1:, 4]))
        m = (l == j).astype(np.uint8); ct, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); m[:] = 0; cv2.drawContours(m, ct, -1, 1, -1)
        a = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7))); a = cv2.GaussianBlur(a.astype(np.float32), (0, 0), .6); return c, a
    return part(1098, 541, 1138, 594), part(832, 1060, 884, 1108)


def fill_beside(q, g):
    """each masked pixel takes the nearest unmasked one in its own row, from the side that is ground or cloth (never the sleeve above)."""
    o = q.copy()
    for y in range(q.shape[0]):
        xs = np.where(g[y])[0]
        if len(xs):
            a, b = max(xs[0] - 1, 0), min(xs[-1] + 1, q.shape[1] - 1); mid = (a + b) // 2; o[y, a + 1:mid] = q[y, a]; o[y, mid:b] = q[y, b]
    return o


def give_hands(fr):
    (hc, ha), (gc, ga) = lib_hands(); out = []; Z = .80; cu, old = [], []
    for f in fr:                                                 # the cuff: where the skin starts under her sleeve
        i = f[478:560, 770:925].astype(int); sk = ((i[..., 2] > 228) & (i[..., 1] > 188) & (i[..., 1] < 236) & (i[..., 0] > 140) & (i[..., 0] < 205)).astype(np.uint8)
        nl, l, st, ce = cv2.connectedComponentsWithStats(sk); j = 1 + int(np.argmax(st[1:, 4])); ys, xs = np.where(l == j); top = ys <= ys.min() + 13
        cu.append((xs[top].mean() + 770, ys.min() + 478 + 1.5)); old.append((l == j).astype(np.uint8))
    cu = np.array(cu); k = np.array([.25, .5, .25]); p = np.pad(cu, ((1, 1), (0, 0)), "edge"); cu = np.stack([np.convolve(p[:, a], k, "valid") for a in (0, 1)], 1); S = np.array([846., 396.])
    for f, (x, y), bl in zip(fr, cu, old):
        o = f.copy(); d = np.degrees(np.arctan2(x - S[0], y - S[1])); a0 = 11.0                      # the library arm hangs 11 deg out
        M = cv2.getRotationMatrix2D((17, 3), float(d - a0), Z); M[0, 2] += x - 17; M[1, 2] += y - 3 - 1
        m = cv2.warpAffine(ha, M, (1280, 720), flags=cv2.INTER_LINEAR); w = cv2.warpAffine(hc, M, (1280, 720), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
        m[:int(y - 1)] *= 0; gone = np.zeros((720, 1280), np.uint8); gone[478:560, 770:925] = cv2.dilate(bl, np.ones((13, 13), np.uint8)); gone[:int(y + 3)] = 0
        sm = (slice(440, 600), slice(740, 960)); q = o[sm].copy(); g8 = gone[sm]; o[sm] = fill_beside(q, g8)                 # what is left of the cut wrist goes
        o = np.clip(o * (1 - m[..., None]) + w * m[..., None], 0, 255).astype(np.uint8)
        M = np.float32([[-.74, 0, 684 + .74 * gc.shape[1] / 2], [0, .74, 474 - .74 * gc.shape[0] / 2]])                  # the fist from the door handle, mirrored, round the gilt post
        m = cv2.warpAffine(ga, M, (1280, 720)); w = cv2.warpAffine(gc, M, (1280, 720), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); o = np.clip(o * (1 - m[..., None]) + w * m[..., None], 0, 255).astype(np.uint8); out.append(o)
    return out


def load(name, mp4, first=None, last=None):
    v = cv2.VideoCapture(mp4); fr = []
    while True:
        ok, im = v.read()
        if not ok: break
        fr.append(im)
    fr = [key(im, KEEP[name]) for im in (give_hands(clean_tag(fr, name)) if HANDS[0] and name == "B" else clean_tag(fr, name))]
    if first is None:                                                                   # the closest pair at least 2 s apart
        g = [cv2.resize(x, None, fx=.25, fy=.25, interpolation=cv2.INTER_AREA).astype(np.float32) for x in fr]
        best = min(((np.abs(g[i] - g[j]).mean(), i, j) for i in range(0, 30) for j in range(i + 48, min(len(g), 84))))
        step = np.median([np.abs(g[i + 1] - g[i]).mean() for i in range(80)]); first, last = best[1], best[2]; print(name, "loop", best, "median step", step)
    T[name] = fr[first:last]; return first, last


def hub(im):
    """the robot's wheel hub in take A (the wheel leans with the robot)."""
    q = im[625:688, 455:545].astype(int); g = (np.abs(q[..., 0] - q[..., 2]) < 30) & (q[..., 2] > 105) & (q[..., 2] < 190) & (q[..., 3] > 240)
    g = cv2.morphologyEx(g.astype(np.uint8), cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)); n, l, st, ce = cv2.connectedComponentsWithStats(g)
    if n < 2: return None
    i = 1 + int(np.argmax(st[1:, 4])); return ce[i][0] + 455, ce[i][1] + 625


def glance(im, u):
    """take B's held frame: Pam's pupils to the robot, the robot's face to her. u 0..1."""
    o = im.copy()
    for ex, ey in ((767, 319), (813, 318)):                                              # her pupils inside their whites
        d = int(round(5 * u)); p = im[ey - 9:ey + 10, ex - 9:ex + 10].copy(); yy, xx = np.mgrid[-9:10, -9:10]; m = (xx ** 2 + yy ** 2) <= 72
        lid = np.zeros_like(m); lid[:2] = True; m &= ~lid
        o[ey - 9:ey + 10, ex - 9:ex + 10][m] = (250, 250, 250, 255); o[ey - 9:ey + 10, ex - 9 - d:ex + 10 - d][m] = p[m]
    yy, xx = np.mgrid[0:720, 0:1280]; inn = ((xx - 547) / 41.) ** 2 + ((yy - 351) / 35.) ** 2 < 1
    lit = cv2.dilate(((im[..., 1] > 88) & inn).astype(np.uint8), np.ones((3, 3), np.uint8)) > 0; d = int(round(9 * u))
    navy = np.median(im[inn & ~lit].reshape(-1, 4), 0).astype(np.uint8); o[lit & inn] = navy
    mv = np.roll(lit, d, 1) & inn; o[mv] = np.roll(im, d, 1)[mv]
    return o


def under(frames, mats, n):
    """the held frame with its card taken off: what lies behind is read from the frames where the card has swung away."""
    im = frames[n].copy(); mk = np.zeros((720, 1280), np.uint8); cv2.fillPoly(mk, [np.int32(POLY)], 255); card = cv2.dilate(mk, np.ones((3, 3), np.uint8))
    fat = cv2.dilate(mk, np.ones((9, 9), np.uint8)); R = (slice(140, 262), slice(390, 566))
    st = np.stack([f[R] for f in frames]).astype(np.float32); cov = np.stack([cv2.warpAffine(fat, M, (1280, 720))[R] > 40 for M in mats])
    st[cov] = np.nan
    with np.errstate(all="ignore"):
        import warnings; warnings.simplefilter("ignore"); med = np.nanmedian(st, 0)
    ok = ~np.isnan(med[..., 0]) & (card[R] > 0); im[R][ok] = med[ok].astype(np.uint8)
    a = im.copy(); c = np.zeros_like(im); q = cv2.erode(card, np.ones((3, 3), np.uint8)).astype(np.float32)[..., None] / 255; c = (frames[n] * q).astype(np.uint8)
    return a, c


def swung(im, n, deg):
    if "B" not in CARD: CARD["B"] = under(T["B"], MATS["B"], n)
    a, c = CARD["B"]; M = cv2.getRotationMatrix2D(EYE, deg, 1); w = cv2.warpAffine(c, M, (1280, 720), flags=cv2.INTER_LINEAR).astype(np.float32); al = w[..., 3:] / 255
    o = im.copy(); R = (slice(140, 262), slice(390, 566)); o[R] = np.clip(a[R] * (1 - al[R]) + w[R], 0, 255).astype(np.uint8); return np.ascontiguousarray(o)


def lids(im):
    """take B, held: Pam's eyes closed, as she blinks in take A."""
    o = im.copy(); skin = im[343, 790].tolist()
    for x, y in ((767, 319), (813, 317)):
        yy, xx = np.mgrid[0:720, 0:1280]; m = ((xx - x) / 12.5) ** 2 + ((yy - y - 0) / 13.) ** 2 < 1; m[:y - 8] = False; m[y + 10:] = False; o[m] = skin
        cv2.line(o, (x - 12, y + 3), (x + 12, y + 2), (18, 22, 33, 255), 3, cv2.LINE_AA)
    return o


def up(im):
    """take B, held: both look up at the hall TV (blooper 1a)."""
    o = im.copy()
    for ex, ey in ((767, 319), (813, 318)):
        yy, xx = np.mgrid[-9:10, -9:10]; m = (xx ** 2 + yy ** 2) <= 60; p = im[ey - 9:ey + 10, ex - 9:ex + 10].copy()
        R = o[ey - 9:ey + 10, ex - 9:ex + 10]; q = m.copy(); q[:3] = False; R[q] = (250, 250, 250, 255)
        for y in range(3, 19):
            for x in range(19):
                sy, sx = y + 3, x + 2
                if sy < 19 and sx < 19 and m[sy, sx] and p[sy, sx, :3].max() < 120: R[y, x] = p[sy, sx]
    yy, xx = np.mgrid[0:720, 0:1280]; inn = ((xx - 547) / 41.) ** 2 + ((yy - 351) / 35.) ** 2 < 1
    lit = cv2.dilate(((im[..., 1] > 88) & inn).astype(np.uint8), np.ones((3, 3), np.uint8)) > 0
    navy = np.median(im[inn & ~lit].reshape(-1, 4), 0).astype(np.uint8); o[lit & inn] = navy; mv = np.roll(lit, (-9, 3), (0, 1)) & inn; o[mv] = np.roll(im, (-9, 3), (0, 1))[mv]
    return o


def talk(im):
    """take B, held: Pam's mouth open."""
    o = im.copy(); cv2.rectangle(o, (771, 349), (814, 363), im[343, 790].tolist(), -1)
    cv2.ellipse(o, (792, 356), (12, 8), -3, 0, 360, (30, 26, 92, 255), -1, cv2.LINE_AA); cv2.ellipse(o, (792, 356), (12, 8), -3, 0, 360, (18, 22, 33, 255), 3, cv2.LINE_AA); return o


UP, TALK = [False], [False]
HUBS, SPOKES, LOOK = {}, [True], [0.0]


def draw(k, name, x, feet, s, t, rate=24, still=False, bump=0.0):
    fr = T[name]; n = int(t * rate) % len(fr); im = fr[n]
    if LOOK[0] > 0 and name == "B": im = glance(im, LOOK[0])
    if name == "B" and still and UP[0]: im = up(im)
    if name == "B" and still and TALK[0]: im = talk(im)
    if name == "B" and LID[0]: im = lids(im)
    if name == "B" and still and abs(SWING[0]) > .15: im = swung(im, n, SWING[0])
    f = s / .60; c = k.c
    y = 0 if still else -abs(math.sin(t * 2 * math.pi * 3.1)) * .5 * f - bump * f                                  # the ride's rattle (the take keeps the throne level)
    B.shadow(k, x, feet, 78 * f); ox = (-98, 116)[name == "B"] * f; B.shadow(k, x + ox, feet + 4 * f, 28 * f)
    im = np.ascontiguousarray(im); sf = cairo.ImageSurface.create_for_data(im, cairo.FORMAT_ARGB32, im.shape[1], im.shape[0])
    c.save(); c.translate(x, feet + y); c.scale(f / ZT, f / ZT); c.translate(-GEO[name][0] * ZT, -GEO[name][1] * ZT)
    c.set_source_surface(sf, 0, 0); c.get_source().set_filter(cairo.FILTER_BEST); c.paint()
    if name == "A" and SPOKES[0]:
        if n not in HUBS: HUBS[n] = hub(im)
        if HUBS[n]:
            hx, hy = HUBS[n]; c.set_source_rgb(.42, .43, .47); c.set_line_width(4); c.set_line_cap(1)
            for i in range(3):
                a = t * 9.0 + i * 2.094; c.move_to(hx + 14 * math.cos(a), hy + 14 * math.sin(a)); c.line_to(hx + 21 * math.cos(a), hy + 21 * math.sin(a)); c.stroke()
    c.restore()
