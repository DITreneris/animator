"""E07 The Counter: the props of the opening (27 Dec, Tomas: opening A, the confetti goes in Don's face).
Cannon = canon (src/set_ob_v6.cannon), hall D, Don S2, the TV look of E05 (e05_tv_v1.dress). New: the paper on Don, the count on Ruby's strap, the laptop's lid.
  python3 e07_props_v1.py <out dir>        needs UPTIMEZ_CANON"""
import math, os, random, sys
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = sys.argv[1] if len(sys.argv) > 1 else "/tmp/e07"; E05 = os.path.join(HERE, "..", "05-mentioned"); sys.path.insert(0, E05); sys.argv = ["x"]
import e05_stills_v1 as S, e05_tv_v1 as TVL, cv2, numpy as np, cairo, kit
import set_ob_v6 as OB
SP, GA, TV, W, H = S.SP, S.GA, S.TV, S.W, S.H
CAM = (160, 236, 2.12); DON = dict(x=124, feet=535, s=.78); GUN = (222, 322, .74, 1.22)                                  # Don nearer than the robot's mark: big on a phone
PAPER = ((.80, .10, .14), (.93, .74, .20), (1, 1, 1), (.10, .55, .55))
os.makedirs(OUT, exist_ok=True); sys.path.insert(0, os.path.join(HERE, "../../runway/reusable/ruby-talk")); import ruby_talk


def studio(i=6):
    """Ruby's talk clip on her own city window (E05's paid-mention picture has the same one)"""
    fr = RUBY[i].astype(np.float32); k = .62; q = cv2.resize(fr, None, fx=k, fy=k, interpolation=cv2.INTER_AREA); h, w = q.shape[:2]; x0 = (w - 1080) // 2 - SHIFT; q = q[:, max(0, x0):max(0, x0) + 1080]; im = CITY.copy().astype(np.float32)
    y = 14; n = min(608 - y, q.shape[0]); a = q[:n, :, 3:] / 255; im[y:y + n, :q.shape[1]] = im[y:y + n, :q.shape[1]] * (1 - a) + q[:n, :, :3] * a; return im.astype(np.uint8)


def tv(n, i=6): return TVL.dress(studio(i), "LIVE", "%s MENTIONS" % n)


def scrap(c, x, y, z, a, col, squash=1.0):
    c.save(); c.translate(x, y); c.rotate(a); c.scale(z, z * squash); c.rectangle(-3.4, -2.3, 6.8, 4.6); c.set_source_rgb(*col); c.fill_preserve(); c.restore(); c.set_source_rgb(*kit.INK); c.set_line_width(.75); c.stroke()


def lying(k, hx, hy, r, s, seed=5):
    """paper that stayed on him: along the skull's upper edge, on the headset, the shoulders, one on the nose"""
    c = k.c; R = random.Random(seed)
    for a in (-158, -140, -121, -104, -84, -66, -49, -30, -14):
        q = math.radians(a + R.uniform(-4, 4)); scrap(c, hx + 1.0 * r * math.cos(q), hy + 1.0 * r * math.sin(q), 1.25, q + math.pi / 2 + R.uniform(-.5, .5), R.choice(PAPER))
    for dx, dy, a in ((-.42, -.62, .5), (.12, -.74, -.4), (.55, -.50, .9), (-.05, .36, .25)): scrap(c, hx + dx * r, hy + dy * r, 1.2, a, PAPER[(int(dx * 100) + 60) % 4])
    for dx, dy, a in ((-.98, 1.22, -.4), (-.72, 1.12, .5), (.70, 1.12, -.5), (.95, 1.24, .3), (-.30, 1.62, .8), (.34, 1.86, -.3)): scrap(c, hx + dx * r, hy + dy * r, 1.3, a, R.choice(PAPER))


def floor(k, n=26, seed=3):
    R = random.Random(seed)
    for _ in range(n): scrap(k.c, R.uniform(40, 300), R.uniform(452, 520), 1.1, R.uniform(0, 3), R.choice(PAPER), .55)


def muzzle(): x, y, s, a = GUN; return x - 46 * s * math.sin(a), y - 46 * s * math.cos(a)


def burst(k, hx, hy, r, seed=9):
    """the shot, point-blank: the flash, and paper round his whole head; the eyes stay readable"""
    c = k.c; s = GUN[2]; mx, my = muzzle(); R = random.Random(seed)
    c.save(); c.translate(mx - 3, my); c.new_path()
    for i in range(20): d = (15, 30)[i % 2] * s * 1.25; c.line_to(d * math.cos(i * math.pi / 10), d * math.sin(i * math.pi / 10))
    c.close_path(); c.set_source_rgb(1, .92, .55); c.fill_preserve(); c.set_source_rgb(*kit.INK); c.set_line_width(1.4); c.stroke(); c.restore()
    n = 0
    while n < 95:
        a = R.uniform(0, 2 * math.pi); d = r * R.uniform(.2, 1.9); x, y = hx + d * math.cos(a) - .1 * r, hy + d * math.sin(a) * .95
        if abs(y - (hy + .14 * r)) < .24 * r and abs(x - hx) < .72 * r or abs(y - (hy + .62 * r)) < .22 * r and abs(x - hx) < .30 * r or y < 212: continue
        scrap(c, x, y, R.uniform(1.0, 1.6), R.uniform(0, 3.1), R.choice(PAPER)); n += 1


def cannon(k):
    """the canon's cannon (set_ob_v6.cannon: barrel, bands) on a taller stand, so it points at his face and stays above the app's text"""
    c = k.c; x, y, s, a = GUN; f = 470; SP.R.contact(k, x, f, 26 * s); c.set_source_rgb(*kit.INK); c.set_line_width(3.2 * s); c.set_line_cap(1)
    for dx in (-24, 0, 24): c.move_to(x, y + 6 * s); c.line_to(x + dx * s, f); c.stroke()
    c.save(); c.translate(x, y); c.rotate(-a); OB.cut(k, [(-14 * s, 22 * s), (14 * s, 22 * s), (24 * s, -44 * s), (-24 * s, -44 * s)], (.93, .74, .20), lw=2.2 * s)
    for yy in (8, -12, -32): c.set_source_rgb(.86, .22, .20); c.set_line_width(5 * s); c.move_to(-17 * s, yy * s); c.line_to(17 * s, yy * s); c.stroke()
    c.restore()


def shot(state, face=None):
    d = {"before": dict(face=face or 75, pose="hips"), "hit": dict(face=face or 112, pose="hips"), "after": dict(face=face or 98, pose="hips")}[state]
    layers = [cannon] + ([floor] if state == "after" else []) + [S.don(d["face"], pose=d["pose"], mark=False, **DON)]
    def top(k):
        hx, hy, r = S.HEAD["at"]
        if state == "hit": burst(k, hx, hy, r)
        if state == "after": lying(k, hx, hy, r, DON["s"])
    keep = S.shown(tv("999" if state == "before" else "1,000", 6 if state == "before" else 12))
    try: return SP.render(CAM, TV, layers + [top])
    finally: SP.ruby_16x9 = keep


def counting(c, x, y, s, n):
    """E05's laptop; four digits set smaller so they stay on its screen"""
    S.laptop(c, x, y, s, "MENTIONS", "", (1, 1, 1)); c.save(); c.translate(x, y); c.scale(s, s); c.select_font_face("Inter", 0, 1); c.set_font_size(16.5); e = c.text_extents(n); c.scale(min(1, 43 / e.width), 1); c.move_to(-e.width / 2 - e.x_bearing, -8); c.set_source_rgb(.10, .62, .38); c.show_text(n); c.restore()


def lid(c, x, y, s):
    """the laptop from behind: he has turned it to her"""
    c.save(); c.translate(x, y); c.scale(s, s); c.set_line_join(1); c.move_to(-33, 7); c.line_to(33, 7); c.line_to(27, 0); c.line_to(-27, 0); c.close_path(); c.set_source_rgb(.45, .48, .54); c.fill_preserve(); c.set_source_rgb(*kit.INK); c.set_line_width(1.8); c.stroke()
    c.rectangle(-27, -36, 54, 36); c.set_source_rgb(.55, .58, .64); c.fill_preserve(); c.set_source_rgb(*kit.INK); c.stroke(); c.arc(0, -18, 4.6, 0, 7); c.set_source_rgb(.70, .73, .78); c.fill_preserve(); c.set_line_width(1); c.set_source_rgb(*kit.INK); c.stroke(); c.restore()


SHIFT = 0; CITY = cv2.imread(os.path.join(HERE, "../../ruby-tv/05-alpha/film/set/plate_empty.webp")); CITY = cv2.resize(CITY[430:1203, 66:1440], (1080, 608), interpolation=cv2.INTER_AREA)
RUBY = ruby_talk.read()


def iso(fn, w, h, z, ox, oy, sil=False, bg=(.96, .95, .92)):
    """one thing alone (or its black shape), drawn at size z"""
    f = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h); c = cairo.Context(f); c.translate(ox, oy); c.scale(z, z); k = kit.Ctx(c, 0); fn(k); f.flush(); a = np.ndarray((h, f.get_stride() // 4, 4), np.uint8, f.get_data())[:, :w].astype(np.float32); al = a[..., 3:] / 255
    base = np.full((h, w, 3), [v * 255 for v in bg[::-1]], np.float32); return ((np.where(al > .5, 20, base) if sil else a[..., :3] + base * (1 - al))).astype(np.uint8)


def label(im, t, x, y, size=26, bold=True):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, im.shape[1], im.shape[0]); c = cairo.Context(s); c.select_font_face("Inter", 0, int(bold)); c.set_font_size(size); c.move_to(x, y); c.set_source_rgb(.13, .11, .12); c.show_text(t); s.flush()
    a = np.ndarray((im.shape[0], im.shape[1], 4), np.uint8, s.get_data()); im[:] = (a[..., :3] + im * (1 - a[..., 3:] / 255.)).astype(np.uint8)


def zones(im):
    """the app's own controls over a 1080x1920 picture (SAFE top, RAIL, CLAUDE.md G3)"""
    o = im.copy()
    for x0, y0, x1, y1 in ((0, 0, 1080, 192), (0, 1440, 1080, 1920), (940, 760, 1080, 1440)): o[y0:y1, x0:x1] = (o[y0:y1, x0:x1] * .55 + np.array([60, 60, 220]) * .45).astype(np.uint8)
    return o


def sheet(P):
    im = np.full((1700, 2060, 3), (235, 242, 245), np.uint8); put = lambda a, x, y: im.__setitem__((slice(y, y + a.shape[0]), slice(x, x + a.shape[1])), a); small = lambda a, w: cv2.resize(a, (w, w * a.shape[0] // a.shape[1]), interpolation=cv2.INTER_AREA)
    label(im, "E07 The Counter: pradzios rekvizitai v1".replace("pradzios", "prad\u017eios"), 30, 48, 34)
    for i, (n, t) in enumerate((("before", "0:00"), ("hit", "0:01"), ("after", "po \u0161\u016bvio"))): put(small(P[n], 540), 30 + 560 * i, 110); label(im, t, 34 + 560 * i, 98)
    put(small(P["before"], 270), 1720, 110); put(small(P["after"], 270), 1720, 620); label(im, "270 px (telefone)", 1720, 98, 24)
    y = 1130; label(im, "Patranka ir jos siluetas", 30, y); g = lambda k: (k.c.translate(-GUN[0], -300), cannon(k))
    put(iso(g, 250, 420, 2.3, 140, 24), 30, y + 20); put(iso(g, 250, 420, 2.3, 140, 24, True), 290, y + 20)
    label(im, "Ruby juosta", 580, y); put(small(tv("999"), 420), 580, y + 20); put(small(tv("1,000", 12), 420), 580, y + 270)
    label(im, "Kompiuteris: Pam stalas, 4-as kadras ir toliau", 1040, y)
    for i, f in enumerate((lambda k: counting(k.c, 0, 0, 1, "1,014"), lambda k: counting(k.c, 0, 0, 1, "1,386"), lambda k: lid(k.c, 0, 0, 1))): put(iso(f, 300, 210, 3.9, 150, 165), 1040 + 320 * i, y + 20); label(im, ("Pam spaud\u017eia", "Dad: b\u0117ga greitai", "atsuktas Pam")[i], 1044 + 320 * i, y + 262, 22, False)
    put(small(zones(P["hit"]), 126), 1040, y + 290); label(im, "Zonos: raudona dalis u\u017edengta program\u0117l\u0117s", 1190, y + 330, 22, False); label(im, "veidas, patranka ir skai\u010dius \u012f j\u0105 nepatenka", 1190, y + 362, 22, False)
    return im


if __name__ == "__main__":
    P = {n: shot(n) for n in ("before", "hit", "after")}
    for n in P: cv2.imwrite(OUT + "/p_%s.png" % n, P[n])
    cv2.imwrite(OUT + "/e07_props_sheet_v1.png", sheet(P))
