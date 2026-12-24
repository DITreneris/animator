"""Vote for Cain v3 (Tomas, 23 Dec 16:11: voices and text approved; fix the animation, Runway music, titles as in Ruby's show).
One set everywhere (the picture of Runway take r1), mouths warped from the drawing itself, heads that nod, a whip turn between blue and red, Ruby's strap, a living end card.
    RW=/tmp/rw [MUSIC=take.mp3] python3 wom_cain_ad_v3.py [out.mp4]"""
import os, sys, math, subprocess, cv2, numpy as np, soundfile as sf
import wom_cain_ad_v2 as V, wom_suzan_board_v1 as SB, politician_walk as PW
K, C, W, HH, FPS, SR, INK = V.K, V, V.W, V.HH, 30, 48000, V.INK; ink, ell, text = V.ink, V.ell, V.text; rd = lambda n: cv2.imread(os.path.join(K.RW, "f1", "%03d.png" % n)); X, Y = np.meshgrid(np.arange(1920, dtype=np.float32), np.arange(1080, dtype=np.float32))


def plate():
    """r1's first picture without the fire: the hair's end comes from Tomas's own picture, the wall behind it from the wet frames."""
    a, wet = rd(1), rd(121); s = cv2.resize(V.SRC, (1920, 1080), interpolation=cv2.INTER_AREA); s = cv2.warpAffine(s, np.float32([[1.056, 0, -161.6], [0, 1.056, 20.8]]), (1920, 1080), flags=cv2.INTER_CUBIC); o = a.copy(); hs = cv2.cvtColor(a, cv2.COLOR_BGR2HSV); fl = ((hs[..., 0] < 30) & (hs[..., 1] > 170) & (hs[..., 2] > 205)).astype(np.uint8); fl[:, :1165] = 0; fl[:, 1312:] = 0; fl[200:] = 0; fl = cv2.dilate(cv2.morphologyEx(fl, cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8)), np.ones((13, 13), np.uint8)); fm = cv2.GaussianBlur(fl.astype(np.float32), (0, 0), 1.2)[..., None]; o = (a * (1 - fm) + wet * fm)
    y0, y1, x0, x1 = 50, 350, 1165, 1520; t = s[y0:y1, x0:x1]; hv = cv2.cvtColor(t, cv2.COLOR_BGR2HSV); lav = (t[..., 0].astype(int) > 165) & (t.min(2) > 120) & (hv[..., 1] < 75); lav[:, 330:] &= np.arange(300)[:, None] < 250; m = cv2.morphologyEx(lav.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8)); n, l, st, _ = cv2.connectedComponentsWithStats(m); m = (l == 1 + int(np.argmax(st[1:, 4]))).astype(np.uint8); m |= cv2.dilate(m, np.ones((9, 9), np.uint8)) & (cv2.GaussianBlur(t, (3, 3), 0).max(2) < 112).astype(np.uint8); m = cv2.GaussianBlur(m.astype(np.float32), (0, 0), .8)[..., None]
    o[y0:y1, x0:x1] = o[y0:y1, x0:x1] * (1 - m) + t * m; o = np.clip(o, 0, 255).astype(np.uint8); return o


P = plate()


def warp(im, dx, dy):
    return cv2.remap(im, X - dx, Y - dy, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)


def hump(cx, cy, rx, ry):
    """1 over the head, falling smoothly to 0."""
    d = np.sqrt(((X - cx) / rx) ** 2 + ((Y - cy) / ry) ** 2); u = np.clip((1.75 - d) / .75, 0, 1); return u * u * (3 - 2 * u)


HM, HS = hump(1350, 230, 200, 205), hump(645, 270, 165, 215)


def turn(field, px, py, deg, tx=0., ty=0.):
    a = math.radians(deg); return field * (-(Y - py) * a + tx), field * ((X - px) * a + ty)


MOUTH = {"suzan": (629., 711., 341.5, 343., 10., 35., 21.), "mike": (1306., 1380., 347.5, 340.5, 7., 27., 19.)}      # corners x0 x1, their y, sag of the upper lip's lower edge, depth of the open mouth, skin below that gives way


def mouth(who, s):
    """dy field: the drawn mouth closed to s of its opening (1 = as drawn): the teeth and the lower lip travel, the upper lip stays."""
    x0, x1, ya, yb, sag, dep, give = MOUTH[who]; t = np.clip((X - x0) / (x1 - x0), 0, 1); b = np.clip(4 * t * (1 - t), 0, 1); y0 = ya + (yb - ya) * t + sag * b; L = np.maximum(dep * b ** .7 - sag * b * .3, .01); v = Y - y0; out = np.zeros_like(Y); ns = np.maximum(L * s, .01); inn = (v >= 0) & (v < ns); src = v / ns * L; out[inn] = (src - v)[inn]
    J = L + give * b ** .5 + .01; low = (v >= ns) & (v < J); q = L + (v - ns) / np.maximum(J - ns, .01) * (J - L); out[low] = (q - v)[low]; out[(X < x0) | (X > x1)] = 0; return -out


LID = {"suzan": ((624, 276, 26, 20), (706, 277, 20, 19), (.735, .465, .285, 1)), "mike": ((1302, 281, 13, 12), (1364, 282, 20, 12), (.93, .72, .55, 1))}


def blink(im, who):
    a, b, col = LID[who]

    def fn(c):
        for x, y, rx, ry in (a, b):
            ell(c, x, y, rx, ry, col); c.move_to(x - rx, y + 1); c.curve_to(x - rx * .4, y + ry * .75, x + rx * .4, y + ry * .75, x + rx, y); c.set_source_rgb(*INK); c.set_line_width(5 if who == "suzan" else 4); c.stroke()
    return ink(im, fn)


VIS = {}


def viseme(l, k):
    """mouth opening for drawing k (12 a second) of line l, from its own loudness: held shapes, shut in the gaps."""
    if l not in VIS:
        z = V.VO[l]; n = SR // 12; e = np.array([np.sqrt((z[i:i + n] ** 2).mean()) for i in range(0, len(z), n)]); e /= np.percentile(e, 92); q = np.digitize(e, (.16, .45, .80)); VIS[l] = [(.44, .56, .80, 1.12)[v] for v in q]
        for i in range(1, len(VIS[l])):                             # two neighbours never sit on the same open shape: speech moves
            if VIS[l][i] == VIS[l][i - 1] and VIS[l][i] > .3:
                VIS[l][i] = {.52: .68, .80: .60, 1.12: .88}.get(VIS[l][i], .7)
    return VIS[l][k] if 0 <= k < len(VIS[l]) else None


def life(f, talk=None, k=0, nod=0., tilt=0.):
    """one drawing of the table: breath, small head turns, mouths, blinks, the candle of the take."""
    im = P.copy(); n = 1 + (f * 24 // 30) % 24; im[618:716, 1128:1216] = rd(n)[618:716, 1128:1216]
    if f % 96 in (38, 39, 40, 41):
        im = blink(im, "suzan")
    if (f + 34) % 88 in (0, 1, 2, 3):
        im = blink(im, "mike")
    dx = np.zeros_like(X); dy = np.zeros_like(Y)
    if talk:
        s = viseme(talk[1], k)
        if s is not None:
            m = mouth(talk[0], s); im = warp(im, dx, m)
            nod += {"mike": 3.5, "suzan": 2.}[talk[0]] * max(0, s - .4)
    a, b = turn(HM, 1400, 420, .5 * math.sin(f / 23.) + (nod * .30 if not talk or talk[0] == "mike" else 0), 0, .9 * math.sin(f / 15.) + (nod if not talk or talk[0] == "mike" else 0)); dx += a; dy += b
    a, b = turn(HS, 650, 430, .7 * math.sin(f / 27. + 1) + tilt, 0, .9 * math.sin(f / 17. + 2) + (nod if talk and talk[0] == "suzan" else 0)); dx += a; dy += b; return warp(im, dx, dy)


def crop(im, cx, y, w):
    k = W / w; return cv2.warpAffine(im, np.float32([[k, 0, -(cx - w / 2) * k], [0, k, -y * k]]), (W, HH), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)


def strap(im, s, u=1., y=1330):
    """the caption of Good Morning, Ruby! (e02_show_look.caption): cream, a red edge, dark Inter; it slides in with its first frames."""
    def fn(c):
        c.select_font_face("Inter", 0, 1); c.set_font_size(50); e = c.text_extents(s); x = 540 - e.width / 2; c.rectangle(x - 34, y - 52, (e.width + 56) * u, 74); c.clip(); c.set_source_rgb(.98, .96, .92); c.rectangle(x - 22, y - 52, e.width + 44, 74); c.fill(); c.set_source_rgb(.68, .06, .15); c.rectangle(x - 34, y - 52, 12, 74); c.fill(); c.set_source_rgb(*INK); c.move_to(x - e.x_bearing, y); c.show_text(s)
    return ink(im, fn)


def panel(q, cx=1040., w=1155.):
    """the wide in the campaign's frame."""
    o = np.zeros((HH, W, 3), np.uint8); o[:, :540] = [int(v * 255) for v in V.BL[::-1]]; o[:, 540:] = [int(v * 255) for v in V.RD[::-1]]; k = W / w; H0 = q.shape[0]; h = int(min(1010, H0 * k)); y = (H0 - h / k) * .25; o[420:420 + h] = cv2.warpAffine(q, np.float32([[k, 0, -(cx - w / 2) * k], [0, k, -y * k]]), (W, h), flags=cv2.INTER_AREA)

    def fn(c):
        c.set_source_rgb(1, 1, 1); c.rectangle(0, 404, W, 16); c.rectangle(0, 420 + h, W, 16); c.fill(); text(c, "MIKE CAIN", 540, 345, 150, line=16); text(c, "HE SAYS", 330, 1580, 84, line=12); text(c, "YES.", 720, 1590, 150, (1, .85, .30), 16)
    return ink(o, fn)


SUIT = np.int32([(1165, 700), (1165, 560), (1290, 400), (1350, 345), (1440, 360), (1560, 410), (1625, 640), (1610, 700)]); SG = np.zeros((1080, 1920), np.uint8); cv2.fillPoly(SG, [SUIT], 1)


def other_side(im):
    """the same man seen from his other side: the picture mirrored, his colours changed back, so blue stays his right half."""
    hs = cv2.cvtColor(im, cv2.COLOR_BGR2HSV); v = hs[..., 2].astype(np.float32); b = (hs[..., 0] > 98) & (hs[..., 0] < 126) & (hs[..., 1] > 95) & (SG > 0); r = ((hs[..., 0] < 7) | (hs[..., 0] > 170)) & (hs[..., 1] > 140) & (hs[..., 2] > 42) & (SG > 0) & ~((Y < 385) & (X < 1392)); q, lb, st, _ = cv2.connectedComponentsWithStats(r.astype(np.uint8)); r = cv2.dilate(np.isin(lb, [j for j in range(1, q) if st[j, 4] > 350]).astype(np.uint8), np.ones((3, 3), np.uint8)); b = cv2.morphologyEx(b.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)); cb, cr = np.median(im[b > 0], 0), np.median(im[r > 0], 0); vb, vr = np.median(v[b > 0]), np.median(v[r > 0]); o = im.astype(np.float32)
    for m, col, ref in ((b, cr, vb), (r, cb, vr)):
        k = cv2.GaussianBlur(cv2.dilate(m, np.ones((3, 3), np.uint8)).astype(np.float32), (0, 0), .8)[..., None]; o = o * (1 - k) + np.float32(col) * np.clip(v / ref, .10, 1.2)[..., None] * k
    return np.clip(o, 0, 255).astype(np.uint8)[:, ::-1].copy()


def bust():
    i = SB.PT.cut(SB.FACE, 1284, 945, 1702, 1416, 9); ys, xs = np.nonzero(i[..., 3] > 20); x, y = 1490 - 1284 - xs.min(), 1243 - 945 - ys.min(); i = i[ys.min():ys.max() + 1, xs.min():xs.max() + 1]; o = i.copy()

    def fn(c):
        ell(c, x, y + 1, 31, 17, (.80, .545, .37, 1)); ell(c, x, y + 4, 25, 17, (.62, .27, .22, 1)); ell(c, x, y + 4, 18, 10.5, (.25, .06, .07, 1)); ell(c, x, y - 2, 13, 3.6, (.97, .95, .92, 1))
    o[..., :3] = ink(i[..., :3].copy(), fn); return i, o


TIRED, OPEN = bust()
RNG = np.random.default_rng(5); CONF = [(RNG.uniform(0, W), RNG.uniform(-1500, 0), RNG.uniform(260, 460), RNG.uniform(0, 6), RNG.integers(0, 3)) for _ in range(70)]


def back(u, s=1.7):
    u = min(1, max(0, u)) - 1; return 1 + (s + 1) * u ** 3 + s * u * u


def end(g, amp=None, g2=None):
    o = np.zeros((HH, W, 3), np.uint8); o[:, :540] = [int(v * 255) for v in V.BL[::-1]]; o[:, 540:] = [int(v * 255) for v in V.RD[::-1]]

    def pop(c, s, y, size, u, col=(1, 1, 1), line=16):
        if u <= 0:
            return
        z = max(.05, back(u)); c.save(); c.translate(540, y - size * .35); c.scale(z, z); c.translate(-540, -(y - size * .35)); text(c, s, 540, y, size, col, line); c.restore()

    def fn(c):
        for x, y, v, a, k in CONF:
            yy = y + v * 2.2 * g / FPS + 500
            if -40 < yy < HH:
                c.save(); c.translate(x + 26 * math.sin(g / 9. + a), yy); c.rotate(a + g / 11.); c.rectangle(-13, -8 * abs(math.cos(g / 7. + a)) - 2, 26, 16 * abs(math.cos(g / 7. + a)) + 4); c.set_source_rgb(*((1, 1, 1), (.35, .55, .95), (1, .45, .42))[k]); c.fill(); c.restore()
        pop(c, "VOTE FOR", 470, 140, (g + 2) / 7.); pop(c, "CAIN", 780, 360, (g - 5) / 7., line=28); pop(c, "YES.", 1000, 160, (g - 15) / 7., (1, .85, .30))
        if g > 22:
            text(c, "a film by Mr. Vale", 540, 1085, 44)
    im = ink(o, fn)
    if g2 is not None:                                              # Suzan comes up over the edge of her husband's poster, off duty
        u = back(g2 / 8., 1.1); y = int(HH + 230 + 900 - 900 * u); f = OPEN if amp and amp > .55 else TIRED; im = SB.put(im, f, 540, y, 900)
    return im


def fire_on(q, n):
    z = K.key(60 + n - 23)[:640].astype(np.float32); hs = cv2.cvtColor(z[..., :3].astype(np.uint8), cv2.COLOR_BGR2HSV); z[..., 3] *= ((hs[..., 0] < 32) & (hs[..., 1] > 190) & (hs[..., 2] > 190)); z = cv2.resize(z[260:640, 270:850][:, ::-1], None, fx=.56, fy=.50, interpolation=cv2.INTER_AREA); h, w = z.shape[:2]; x, y = 1190, 171 - h; c0 = max(0, -y); a = z[c0:, :, 3:] / 255; q[y + c0:y + h, x:x + w] = q[y + c0:y + h, x:x + w] * (1 - a) + z[c0:, :, :3] * a; return q


def frame(f):
    f0 = f; f = f // 2 * 2                                          # the drawings change 15 times a second, like the rest of the series; cameras on every frame
    T = V.T; i = [k for k in T if T[k][0] <= f0 < T[k][0] + T[k][1]][0]; t0, d, l0, l = T[i]; g = f0 - t0; f = max(f, t0); on = l and l0 - 2 <= f0 < l0 + len(V.VO[l]) / SR * FPS + 5; k = int((f - l0) / FPS * 12) if l else 0; u = min(1, (f0 - l0 + 3) / 5.) if l else 1; tx = V.LINES[l][0] if l else ""; bump = lambda c, r=7: max(0., 1 - abs(f - c) / r)
    if i == "1":
        half = l0 + len(V.VO[l]) / SR * FPS * .45; im = panel(life(f, nod=7 * bump(l0 + 14), tilt=3.2 * min(1, max(0, (f - half - 6) / 8.))), 1040 + 5 * g / d, 1155 - 45 * g / d); a = f0 < half; return strap(im, "Meet Mike Cain." if a else "And his lovely wife, Suzan.", min(1, (f0 - (l0 if a else half) + 3) / 5.)) if on else im
    if i in ("2", "2b", "2c"):
        who = None if i == "2" else ("mike", l); q = life(f, who, k, nod=9 * bump(l0 + 3, 6) if who else 3 * bump(l0 + 30, 10)); cam = (1390, 8, 590 - 30 * g / d) if i == "2" else (1390, 22, 470)
        side = other_side(q) if i == "2c" else q; x = 1920 - cam[0] if i == "2c" else cam[0]; im = crop(side, x, cam[1], cam[2])
        sw = (d - g) if i == "2b" else g                             # the whip between his two sides: four frames out, four in
        if (i == "2b" and sw <= 4) or (i == "2c" and sw < 4):
            z = (5 - sw) / 5. if i == "2b" else (4 - sw) / 5.; im = cv2.blur(np.roll(im, int((-1 if i == "2b" else 1) * 620 * z * z), 1), (int(30 + 330 * z), 1))
        return strap(im, tx, u) if on else im
    if i == "3":
        im = crop(life(f, ("suzan", l), k, tilt=-1.5 * min(1, max(0, (f - l0) / 20.))), 640, 30, 560 - 34 * g / d); return strap(im, tx, u) if on else im
    if i == "4":
        n = min(121, 13 + int(g / FPS * 24)); r = K.key(n).astype(np.float32); e = min(1, max(0, (g / d - .50) / .22)); e = e * e * (3 - 2 * e); w = 640 + 100 * e; cx = 545 - 40 * e; r[..., :3] *= r[..., 3:] / 255; r = cv2.warpAffine(r, np.float32([[W / w, 0, -(cx - w / 2) * W / w], [0, W / w, -245 * W / w]]), (W, HH), flags=cv2.INTER_CUBIC); im = np.clip(V.ROOM * (1 - np.clip(r[..., 3:] / 255, 0, 1)) + r[..., :3], 0, 255).astype(np.uint8); return strap(im, tx, u) if on else im
    if i == "5":
        n = 23 + int(g / FPS * 24); q = rd(n); q = fire_on(q, n) if n < 48 else q; sh = 7 * math.exp(-(n - 48) / 4.) * (1, -1)[n % 2] if n >= 48 else 0; return panel(q, 1045 + sh, 1110)
    if i == "5b":
        return crop(rd(min(121, 80 + int(g / FPS * 24))), 1378, 0, 600 - 25 * g / d)
    if i == "6":
        im = end(g); return strap(im, tx, u, 1260) if on else im
    s = viseme(l, k); im = end(g + T["6"][1], s, g); return strap(im, tx, u, 1172) if on else im


def music():
    p = os.environ.get("MUSIC", os.path.join(V.H, "music", "vote_for_cain_A.mp3")); a = np.zeros(int(V.N / FPS * SR) + SR, np.float32)
    if p:
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", p, "-ac", "1", "-ar", str(SR), "/tmp/_mus.wav"], check=True); z = sf.read("/tmp/_mus.wav")[0].astype(np.float32); z *= .050 / np.sqrt((z ** 2).mean()); cut = int((V.T["5"][0] / FPS + .92) * SR); a[:cut] = z[:cut]; a[cut - 400:cut] *= np.linspace(1, 0, 400)      # dead at the water
        e = int(V.T["6"][0] / FPS * SR); L = V.N / FPS - V.T["6"][0] / FPS + .0; q = np.nonzero(np.abs(z) > .01)[0][-1]; t = z[max(0, q - int(L * SR)):q]; t = t.copy(); t[:300] *= np.linspace(0, 1, 300); a[e:e + len(t)] += t          # its own last bars under the card
    return a


if __name__ == "__main__":
    V.plan(); w = "/tmp/cain3.wav"; out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(V.H, "board", "wom_cain_ad_v3.mp4"); sf.write(w, V.mix(music()), SR); G = []
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1080x1920", "-r", "30", "-i", "-", "-i", w, "-af", "loudnorm=I=-13.6:TP=-1.8:LRA=9,aresample=48000", "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    for f in range(V.N):
        i = np.ascontiguousarray(frame(f)); p.stdin.write(i.tobytes())
        if f % 12 == 6:
            G.append(cv2.resize(i, (180, 320), interpolation=cv2.INTER_AREA))
    p.stdin.close(); p.wait(); G += [np.full_like(G[0], 255)] * (-len(G) % 11); cv2.imwrite("/tmp/rw/v3all.png", np.vstack([np.hstack(G[k:k + 11]) for k in range(0, len(G), 11)])); print("%.2f s" % (V.N / FPS))
