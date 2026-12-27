"""E07 The Counter: the opening's props and Don's reaction, v2 after an outside audit (27 Dec): a cannon that can fire, the body takes the shot, three kinds of paper, the ribbon on his one hair.
Cannon = canon (src/set_ob_v6.cannon), hall D, Don S2, the TV look of E05 (e05_tv_v1.dress). New: the paper on Don, the count on Ruby's strap, the laptop's lid.
  python3 e07_props_v2.py <out dir>        needs UPTIMEZ_CANON"""
import math, os, random, sys
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = sys.argv[1] if len(sys.argv) > 1 else "/tmp/e07"; E05 = os.path.join(HERE, "..", "05-mentioned"); sys.path.insert(0, E05); sys.argv = ["x"]
import e05_stills_v1 as S, e05_tv_v1 as TVL, cv2, numpy as np, cairo, kit
import set_ob_v6 as OB
SP, GA, TV, W, H = S.SP, S.GA, S.TV, S.W, S.H
S.MUTE[0] = os.environ.get("E07_MUTE") == "1"                                                    # the mute test: no bubbles
CAM = (160, 236, 2.12); DON = dict(x=117, feet=535, s=.78); GUN = (215, 321, .90, 1.24)                                  # Don nearer than the robot's mark: big on a phone
PAPER = ((.80, .10, .14), (.93, .74, .20), (1, 1, 1), (.10, .55, .55))
os.makedirs(OUT, exist_ok=True); sys.path.insert(0, os.path.join(HERE, "../../runway/reusable/ruby-talk")); import ruby_talk


def studio(i=6):
    """Ruby's talk clip on her own city window (E05's paid-mention picture has the same one)"""
    fr = RUBY[i].astype(np.float32); k = .62; q = cv2.resize(fr, None, fx=k, fy=k, interpolation=cv2.INTER_AREA); h, w = q.shape[:2]; x0 = (w - 1080) // 2 - SHIFT; q = q[:, max(0, x0):max(0, x0) + 1080]; im = CITY.copy().astype(np.float32)
    y = 14; n = min(608 - y, q.shape[0]); a = q[:n, :, 3:] / 255; im[y:y + n, :q.shape[1]] = im[y:y + n, :q.shape[1]] * (1 - a) + q[:n, :, :3] * a; return im.astype(np.uint8)


def tv(n, i=6): return TVL.dress(studio(i), "LIVE", "%s MENTIONS" % n)


import fs_storyboard as sb
_SIGNS, HAIR = sb.don_signs, [None]                                      # HAIR: (bend, stretch) of his one hair, None = the canon curl


def signs(k, head, s_, mic, hair):
    if HAIR[0] is None: return _SIGNS(k, head, s_, mic, hair)
    c = k.c; hx, hy = head; c.save(); c.set_fill_rule(1); c.rectangle(hx - 400, hy - 400, 800, 800); c.rectangle(hx - 24 * s_, hy - 110 * s_, 62 * s_, 60.6 * s_); c.clip(); c.set_fill_rule(0); _SIGNS(k, head, s_, mic, hair); c.restore()
    if len(HAIR[0]) == 3: return hook(c, hx, hy, s_, HAIR[0][2])
    a, z = HAIR[0]; h = 1.7 if sb.SET4[0] else 1.0; c.save(); c.translate(hx + 2 * s_, hy - 50 * s_); c.rotate(a); c.scale(s_, s_ * z); c.set_line_cap(1); c.set_source_rgb(*kit.INK); c.set_line_width(4.6 if sb.SET4[0] else 2.4)
    c.move_to(0, 1); c.curve_to(-2, -14 * h, 12 * h, -20 * h, 10 * h, -10 * h); c.curve_to(8 * h, -4 * h, 2 * h, -8 * h, 6 * h, -12 * h); c.stroke(); c.restore()


HK = lambda u: ((-17, -12, -15, -40, 1, -40), (13, -40, 15 - 2 * u, -8 - 14 * u, 4 + 8 * u, 13 - 34 * u))      # u 0: pulled down in front of his forehead, 1: nearly free


def hook(c, hx, hy, s_, u):
    c.save(); c.translate(hx + 2 * s_, hy - 50 * s_); c.scale(s_, s_); c.set_line_cap(1); c.set_line_join(1); c.set_source_rgb(*kit.INK); c.set_line_width(4.6); c.new_path(); c.move_to(0, 1); [c.curve_to(*q) for q in HK(u)]; c.stroke(); c.restore()


sb.don_signs = signs
def tip(hx, hy, s_): q = HK(HAIR[0][2])[1]; return hx + (2 + q[4]) * s_, hy + (-50 + q[5]) * s_


def _ink(c, col, w): c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(*kit.INK); c.set_line_width(w); c.stroke()
def scrap(c, x, y, z, a, col, squash=1.0, kind=0):
    """0 a small rectangle, 1 a long strip, 2 a curled ribbon"""
    c.save(); c.translate(x, y); c.rotate(a); c.scale(z, z * squash)
    if kind == 2:
        for w, q in ((3.6, kit.INK), (2.2, col)):
            c.set_source_rgb(*q); c.set_line_width(w); c.set_line_cap(1); c.set_line_join(1); c.move_to(-9, 0)
            for n in range(3): c.rel_curve_to(1.5, -6, 4.5, -6, 6, 0); 
            c.stroke()
        c.restore(); return
    (c.rectangle(-3.0, -2.0, 6, 4) if kind == 0 else c.rectangle(-7.5, -1.3, 15, 2.6)); c.restore(); _ink(c, col, .75)


def kinds(R): q = R.random(); return 0 if q < .7 else 1 if q < .9 else 2


def lying(k, hx, hy, r, seed=5, nose=True):
    """what stayed on him: few, uneven, more on the side the shot came from"""
    c = k.c; R = random.Random(seed)
    for a, kd, z in ((-28, 0, 1.3), (-47, 1, 1.0), (-60, 0, 1.2), (-122, 0, 1.2), (-151, 1, .9)):
        q = math.radians(a); scrap(c, hx + 1.0 * r * math.cos(q), hy + 1.0 * r * math.sin(q), z, q + math.pi / 2 + R.uniform(-.3, .3), R.choice(PAPER), kind=kd)
    for dx, dy, a, n, kd in ((.62, -.40, .9, 0, 0), (.30, -.66, -.4, 1, 0), (-.52, -.58, .6, 3, 0), (.72, .26, .3, 2, 0)) + (((.03, .37, .25, 3, 0),) if nose else ()): scrap(c, hx + dx * r, hy + dy * r, 1.2, a, PAPER[n], kind=kd)
    for dx, dy, a, n, kd in ((-.82, 1.16, -.3, 1, 0), (.62, 1.10, -.5, 3, 1), (.98, 1.24, .3, 0, 0), (.80, 1.16, .9, 1, 0), (.26, 1.75, .8, 2, 0), (-.46, 1.5, .4, 0, 0)): scrap(c, hx + dx * r, hy + dy * r, 1.3, a, PAPER[n], kind=kd)


def floor(k, n=26, seed=3):
    R = random.Random(seed)
    for _ in range(n): scrap(k.c, R.uniform(40, 300), R.uniform(452, 520), 1.1, R.uniform(0, 3), R.choice(PAPER), .55, kinds(R))


def muzzle(dx=0): x, y, s_, a = GUN; return x + dx - 46 * s_ * math.sin(a), y - 46 * s_ * math.cos(a)


def burst(k, hx, hy, r, seed=21):
    """the shot, right to left: a flash at the mouth, a widening stream that breaks on his head and flies on past it"""
    c = k.c; s_ = GUN[2]; mx, my = muzzle(5); R = random.Random(seed); c.save(); c.translate(mx - 2, my); c.new_path()
    for i in range(20): d = (14, 29)[i % 2] * s_ * 1.2; c.line_to(d * math.cos(i * math.pi / 10) * 1.15, d * math.sin(i * math.pi / 10))
    c.close_path(); _ink(c, (1, .92, .55), 1.4); c.restore(); n = 0
    while n < 92:
        u = R.uniform(.08, 1); x = mx - u * 138; w = 8 + 62 * u; y = my + 2 + max(-1.15, min(1.15, R.gauss(0, .55))) * w - 16 * u
        if (abs(y - (hy + .14 * r)) < .24 * r and abs(x - hx) < .70 * r) or (abs(y - (hy + .62 * r)) < .22 * r and abs(x - hx) < .30 * r) or y < 210 or y > 366: continue
        slope = math.atan2(y - my, x - mx); scrap(c, x, y, R.uniform(1.0, 1.55), slope + R.uniform(-.45, .45), R.choice(PAPER), kind=kinds(R)); n += 1


def cannon(k, kick=0, spark=False, fuse=True):
    """the canon's cannon (set_ob_v6.cannon: gold barrel, red bands, the fuse) a fifth bigger, with a dark mouth ring and a black bore; kick: how far the shot throws it back"""
    c = k.c; x, y, s_, a = GUN; x += kick; a -= .012 * kick; f = 470; SP.R.contact(k, x, f, 30 * s_)
    for w, col in ((8.4 * s_, kit.INK), (5.0 * s_, (.36, .37, .42))):
        c.set_source_rgb(*col); c.set_line_width(w); c.set_line_cap(1)
        for dx in (-26, 0, 26): c.move_to(x, y + 8 * s_); c.line_to(x + dx * s_, f); c.stroke()
    c.save(); c.translate(x, y); c.rotate(-a); c.scale(s_, s_); c.set_line_cap(1); c.set_line_join(1)
    if fuse: c.move_to(0, 22); c.curve_to(-8, 30, -14, 24, -20, 32); c.set_source_rgb(*kit.INK); c.set_line_width(2.4); c.stroke()
    if spark:
        c.new_path()
        for i in range(12): d = (4, 10)[i % 2]; c.line_to(-20 + d * math.cos(i * math.pi / 6), 34 + d * math.sin(i * math.pi / 6))
        c.close_path(); _ink(c, (1, .78, .20), 1.2)
    OB.cut(k, [(-15, 22), (15, 22), (23, -42), (-23, -42)], (.93, .74, .20), lw=2.4)
    for yy in (10, -8, -25): c.set_source_rgb(.86, .22, .20); c.set_line_width(5.5); c.move_to(-16.5 + yy * .08, yy); c.line_to(16.5 - yy * .08, yy); c.stroke()
    c.save(); c.translate(0, -42); c.scale(1, .42); c.new_path(); c.arc(0, 0, 28, 0, 7); c.restore(); _ink(c, (.27, .28, .33), 2.4); c.save(); c.translate(0, -43); c.scale(1, .42); c.new_path(); c.arc(0, 0, 20, 0, 7); c.restore(); c.set_source_rgb(.04, .04, .05); c.fill()
    c.restore(); c.new_path(); c.arc(x, y + 6 * s_, 5 * s_, 0, 7); _ink(c, (.27, .28, .33), 1.6)


def ribbon(k, x, y, length, sway=0.0, w=4.4):
    """one long gold ribbon, hanging from (x, y), curling more towards its end"""
    c = k.c; P = [(x + sway * (i / 40) + math.sin(i * .62) * (1.2 + 5.2 * i / 40), y + length * i / 40) for i in range(41)]
    for q, col in ((w + 1.8, kit.INK), (w, (.96, .78, .16))):
        c.set_source_rgb(*col); c.set_line_width(q); c.set_line_cap(1); c.set_line_join(1); c.new_path(); [c.line_to(*p_) for p_ in P]; c.stroke()


# state -> face, his body (lean about the belt, stretch), the hair, the cannon's kick
ST = {"proud": dict(face=75, body=(.035, 1.02)), "bam": dict(face=112, body=(-.20, 1.05), hair=(-.75, 1.1), kick=7), "freeze": dict(face=112, body=(-.10, 1.0), hair=(-.2, 1.0), kick=1),
      "hang": dict(face=98, body=(-.02, 1.0), hair=(0, 1, 0)), "slide": dict(face=98, body=(0, 1.0), hair=(0, 1, .75)), "up": dict(face=45, body=(.035, 1.02), hair=(-.10, 1.12))}


def proud(k):
    """him as in the start frame, for the clips"""
    c = k.c; x, f, s_ = DON["x"], DON["feet"], DON["s"]; lean, z = ST["proud"]["body"]; wy = f - 118 * s_; c.save(); c.translate(x, wy); c.rotate(lean); c.scale(2 - z, z); c.translate(-x, -wy); S.don(75, pose="hips", mark=False, **DON)(k); c.restore()


def shot(state):
    d = ST[state]; x, f, s_ = DON["x"], DON["feet"], DON["s"]; lean, z = d["body"]; wy = f - 118 * s_; first = state == "proud"
    def body(k):
        c = k.c; c.save(); c.translate(x, wy); c.rotate(lean); c.scale(2 - z, z); c.translate(-x, -wy); HAIR[0] = d.get("hair")
        try:
            S.don(d["face"], pose="hips", mark=False, **DON)(k); hx, hy, r = S.HEAD["at"]
            if state not in ("proud", "bam"): lying(k, hx, hy, r, nose=state == "freeze")
            if state in ("hang", "slide"): q = tip(hx, hy, s_); dy = 26 if state == "slide" else -2; ribbon(k, q[0] - (6 if dy > 0 else 0), q[1] + dy, 66, -3)
            if state == "up": ribbon(k, hx + .92 * r, hy + 1.02 * r, 66, 10)
        finally: HAIR[0] = None; c.restore()
    def top(k):
        if state == "bam": hx, hy, r = S.HEAD["at"]; q = lean; burst(k, x + (hx - x) * math.cos(q) - (hy - wy) * z * math.sin(q), wy + (hy - wy) * z * math.cos(q), r)
    keep = S.shown(tv("999" if first else "1,000", 6 if first else 12))
    try: return SP.render(CAM, TV, ([floor] if not first and state != "bam" else []) + [lambda k: cannon(k, d.get("kick", 0), first), body, top])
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
    im = np.full((1800, 2060, 3), (235, 242, 245), np.uint8); put = lambda a, x, y: im.__setitem__((slice(y, y + a.shape[0]), slice(x, x + a.shape[1])), a); small = lambda a, w: cv2.resize(a, (w, w * a.shape[0] // a.shape[1]), interpolation=cv2.INTER_AREA)
    label(im, "E07 The Counter: prad\u017eia v2", 30, 48, 34); T = (("proud", "0:00  dagtis dega"), ("bam", "0:01  BAM"), ("freeze", "sustingsta"), ("hang", "serpantinas ant plauko"), ("slide", "nuslysta"), ("up", "plaukas atsitiesia"))
    for i, (n, t) in enumerate(T): x, y = 30 + 460 * (i % 3), 106 + 850 * (i // 3); label(im, t, x + 2, y - 12, 24); put(small(P[n], 440), x, y)
    for i, n in enumerate(("proud", "bam", "hang")): put(small(P[n], 190), 1430 + 205 * i, 106)
    label(im, "Suma\u017einta iki 190 px", 1430, 94, 24); label(im, "Patranka ir siluetas", 1430, 500, 24); g = lambda k: (k.c.translate(-GUN[0], -278), cannon(k, 0, True))
    put(iso(g, 290, 440, 2.3, 160, 24), 1430, 515); put(iso(g, 290, 440, 2.3, 160, 24, True), 1735, 515)
    label(im, "Trys popieri\u0173 r\u016b\u0161ys", 1430, 1000, 24)
    def pp(k):
        for i in range(3): scrap(k.c, 22 + 40 * i, 14, 1.5, .1, PAPER[i + (i == 2)], kind=i)
    put(iso(pp, 595, 130, 4.4, 10, 4), 1430, 1015); label(im, "Zonos", 1430, 1190, 24); put(small(zones(P["bam"]), 290), 1430, 1205); put(small(zones(P["hang"]), 290), 1735, 1205)
    label(im, "raudona dalis u\u017edengta program\u0117l\u0117s", 1430, 1755, 22, False); return im


if __name__ == "__main__":
    P = {n: shot(n) for n in ST}
    for n in P: cv2.imwrite(OUT + "/p_%s.png" % n, P[n])
    cv2.imwrite(OUT + "/e07_props_sheet_v2.png", sheet(P))
