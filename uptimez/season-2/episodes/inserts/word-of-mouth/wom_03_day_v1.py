"""From the call to the evening (Tomas 27 Dec 19:09 "is Benny already there? has any time passed?"; 19:11 "A"): one still camera, Vale alone, the guest's chair empty; he lays the phone down, shakes the crumbs off, sits, and the day goes dark round him: the window, the sun on the wall, the lamp, the neon, ON AIR.
    light(img, p): p = 0 noon ... .5 sunset ... 1 the studio as it always is."""
import os, math, cv2, cairo, numpy as np
import wom_03_props_v1 as K, wom_03_board_v1 as B
P, V, W, H = K.P, K.V, 1080, 1920; _c = {}; sm = lambda u: (lambda q: q * q * (3 - 2 * q))(min(1., max(0., u)))
PH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "location-pack", "vale", "gemini", "people", "phone_down"); Z = 2.57
def mix(a, b, u): return tuple(x * (1 - u) + y * u for x, y in zip(a, b))
SKY = ((0., (.47, .74, .93), (.80, .92, .97)), (.45, (.93, .56, .38), (1., .82, .50)), (.7, (.33, .22, .45), (.80, .42, .42)), (1., (.05, .08, .22), (.08, .11, .28)))


def at(p):
    for (a, t0, b0), (b, t1, b1) in zip(SKY, SKY[1:]):
        if p <= b: u = (p - a) / (b - a); return mix(t0, t1, u), mix(b0, b1, u)
    return SKY[-1][1:]


def window(img, p):
    """the glass of the right-hand window: the sky of the hour, his floor lamp in front of it, off by day."""
    if p >= 1: return img
    t, b = at(p); on = sm((p - .72) / .08)
    def f(c):
        c.save(); c.rectangle(917, 374, 163, 684); c.clip(); g = cairo.LinearGradient(0, 374, 0, 1058); g.add_color_stop_rgb(0, *t); g.add_color_stop_rgb(1, *b); c.set_source(g); c.paint()
        if p < .75:                                                                    # two clouds, moving as fast as the hours
            for x, y, r in ((965 + 160 * p, 470, 26), (1040 + 260 * p, 860, 32)): c.new_path(); [c.arc(x + d * r, y - e * r, r * q, 0, 7) or c.close_path() for d, e, q in ((-1., 0, .7), (0, .35, 1.), (1.05, 0, .75))]; c.set_source_rgba(1, .97, .94, .85 * (1 - p / .75)); c.fill()
        c.move_to(930, 374); c.line_to(1000, 374); c.line_to(972, 1058); c.line_to(930, 1058); c.close_path(); c.set_source_rgba(1, 1, 1, .10); c.fill()
        if on: V.glow(c, 1010, 632, 230, (1., .86, .55), .75 * on)
        c.rectangle(1003, 662, 14, 400); V.fs(c, (.86, .66, .27), 5)
        K.path(c, [(988, 654), (1034, 654), (1026, 668), (996, 668)]); V.fs(c, (.86, .66, .27), 5)
        for x in (984, 1036): c.new_path(); c.arc(x, 632, 27, 0, 7); V.fs(c, mix((.80, .81, .80), (1., .96, .83), on), 5)
        c.restore()
    return K.cv(img, f)


def light(img, p, win=True):
    """the hour on everything in the picture."""
    if win: img = window(img, p)
    if p >= 1: return img
    d = 1 - sm((p - .25) / .55); w = math.exp(-((p - .47) / .17) ** 2); k = 1 - .30 * math.exp(-((p - .74) / .09) ** 2)                      # day, sunset, and the dark minute before the lamps
    x = np.arange(256) / 255.; L = np.stack([np.clip((x ** (1 - .22 * d) * (1 - .015 * d) + .015 * d) * k * g, 0, 1) for g in (1 + .02 * d - .22 * w, 1 + .01 * d - .07 * w, 1 - .02 * d + .06 * w)], 1); o = cv2.LUT(np.ascontiguousarray(img[..., :3]), np.uint8(L * 255)[None])
    return o


def sun(img, p):
    """the sun through the window, on the wall behind him: a slanted patch that climbs and goes."""
    d = 1 - sm((p - .25) / .55); w = math.exp(-((p - .47) / .17) ** 2); s = d * .34 + w * .30
    if s < .02: return img
    m = np.zeros((H, W), np.uint8); x0 = 330 + 330 * p; y0 = 800 - 330 * p
    for i in (0, 1): a = x0 + i * 165; cv2.fillPoly(m, [np.int32([(a, y0 + 36 * i), (a + 146, y0 + 36 + 36 * i), (a + 66, y0 + 520 + 36 * i), (a - 80, y0 + 484 + 36 * i)])], 255)
    m = cv2.GaussianBlur(m, (0, 0), 4)[..., None] / 255. * s; col = np.float32(mix((.72, .93, 1.), (.32, .64, 1.), min(1, w * 1.3))) * 255; return np.uint8(np.clip(img * (1 - m * .5) + col * m * .75, 0, 255))


def neon_off(img, room):
    """the letters stand there as grey glass."""
    d = cv2.absdiff(img[..., :3], room[..., :3]).max(2) > 6; d[700:] = False; g = cv2.cvtColor(img[..., :3], cv2.COLOR_BGR2GRAY)[..., None]; o = img[..., :3].copy(); core = (g[..., 0] > 200) & d; o[d] = room[..., :3][d]; pink = d & (g[..., 0] > 120) & ~core; o[cv2.dilate(np.uint8(core), np.ones((9, 9), np.uint8)) > 0] = (58, 50, 56); o[core] = (150, 140, 146); return o


def laid(i):
    """his own phase i of laying the phone down: the figure above the desk, and what lies on it (hands, phone)."""
    if i not in _c:
        f = cv2.resize(cv2.imread("%s/%02d.png" % (PH, i)), None, fx=4, fy=4, interpolation=cv2.INTER_CUBIC); h, w = f.shape[:2]; line = 266 * 4; v = f.astype(int); m = np.zeros((h + 2, w + 2), np.uint8); bg = f[20, 20].astype(int); a = np.uint8(np.abs(v - bg).max(2) > 26); a[line:] = 0
        n, l, st, _ = cv2.connectedComponentsWithStats(a); a = np.uint8(l == 1 + st[1:, 4].argmax()); inv = np.uint8(a == 0); inv[line:] = 0; n, l, st, _ = cv2.connectedComponentsWithStats(inv, connectivity=4)
        for z in range(1, n):
            if st[z, 4] < 900 or np.abs(np.median(v[l == z], 0) - bg).max() > 12: a[l == z] = 1                              # light spots inside him are his
        skin = np.uint8((v[..., 2] > 200) & (v[..., 2] - v[..., 0] > 60) & (v[..., 1] > 150)); dark = np.uint8(v.max(2) < 75); dark[:, :600] = 0; dark = cv2.morphologyEx(dark, cv2.MORPH_OPEN, P.EL(25)); low = np.maximum(cv2.morphologyEx(skin, cv2.MORPH_OPEN, np.ones((7, 7), np.uint8)), dark); low[:line - 60] = 0; n, l, st, _ = cv2.connectedComponentsWithStats(low); hands = np.isin(l, [z for z in range(1, n) if st[z, 4] > 1500 and st[z, 3] > 22]); a = np.maximum(a, np.uint8(cv2.dilate(np.uint8(hands), P.EL(17)) & (np.maximum(np.uint8(v.max(2) < 95), np.uint8(hands)))))
        b_ = a.copy(); a[:line - 8] = cv2.erode(b_, P.EL(9))[:line - 8]; a[line - 8:line + 14] &= cv2.dilate(np.uint8(hands), P.EL(17))[line - 8:line + 14]
        a = cv2.GaussianBlur(a * 255, (7, 7), 0); a = np.clip((a.astype(float) - 128) * 3, 0, 255).astype(np.uint8); a[line - 2:, :600] = 0
        t = lambda q, m_: np.median(q[m_][:, :3], 0); cb = P.who("vale")[0]; ct = cb[..., :3].astype(int); teal = (v[..., 0] > v[..., 2] + 70); f = f.astype(np.float32); f = np.clip(f + np.clip((v[..., 0] - v[..., 2] - 70) / 90., 0, 1)[..., None] * (t(ct, (ct[..., 0] > ct[..., 2] + 70) & (cb[..., 3] > 200)) - t(v, teal)), 0, 255); f = f.astype(np.uint8)
        _c[i] = cv2.resize(np.dstack([f, a]), None, fx=Z / 4, fy=Z / 4, interpolation=cv2.INTER_AREA)
    return _c[i]


def scene(p, phase=None, who="vale", neon=False, air=False, tv=None, over=None):
    """the wide studio at the hour p; phase: 1-16 of the phone, else his usual figure with the phone lying on the desk."""
    base = K.R.load(("podcast", 1)); img = P.s2_tv.on_plate(base.copy(), B.DARK if tv is None else K.number(tv), hang=False, std=V.POD_TV); lit = K.sign(img.copy(), 0., air); img = lit if neon else K.sign(neon_off(lit, img), 0., air, glow=False) if 0 else np.where(np.arange(H)[:, None, None] < 700, neon_off(lit, img), lit[..., :3]).astype(np.uint8)
    img = np.ascontiguousarray(img[..., :3]); img = sun(window(img, p), p)
    if phase: f = laid(phase); V.blit(img, f, int(285 - 153 * Z), int(1441 - 267 * Z)); h, T = P.who("vale")[1:]; h = h.copy(); h[:, 500:] = 0; V.blit(img, cv2.resize(h, None, fx=B.KV, fy=B.KV, interpolation=cv2.INTER_AREA), int(B.XV - K.C / 2 * B.KV), 1439 - int(round(T * B.KV)))                      # the hand that does not move is his usual one
    else: K.cells(img, who, B.XV, B.KV, None, base=base); img = B.phone_flat(img, 556)
    P.lay(img, P.prop("mic"), 915, 1486, .36); img = K.cv(img, over) if over else img; return light(img, p, False)


LAY = (3, 6, 7, 8, 9, 11, 13, 15); SH = 16; DUSK = (34, 57); NEON, AIR = 57, 62                                  # frames of the shot: the phone goes down, he shakes his head, the day goes, the neon, ON AIR
def hour(n): return sm((n - DUSK[0]) / (DUSK[1] - DUSK[0])) if n < DUSK[1] else 1.
