"""E03 *The Terrace*, what really happened: 30.0 s, 15 bars at 120 BPM, 900 frames, 450 drawings on twos. The pictures are Tomas's paintings and the
board's own frames; the motion is on them (soft local turns, state changes, drawn wine), nothing new is painted.
  python3 e03_film_v1.py <dir> [shot ...] | list"""
import math, os, sys, functools, json
import cairo, cv2, numpy as np, soundfile as sf
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, HERE + "/../../../src", HERE + "/../../ruby-tv/01-otto/film", HERE + "/../running-gags"]; os.environ.setdefault("KOKORO_DIR", "/home/claude/models/kokoro")
import speech, speech_gate
from kit import Ctx
W, H = 1080, 1920; G = HERE + "/set_gemini/"; F3 = "/home/claude/ag/out/e03/frames_v3/"; P = "/tmp/e03w/parts/"; VO = HERE + "/voices/"; INK = (.15, .10, .09); WINE = (.45, .05, .22)
once = functools.lru_cache(maxsize=None)
CUTS = [("1", 0, 11), ("2", 11, 27), ("dive", 38, 20), ("3", 58, 30), ("4", 88, 30), ("5", 118, 32), ("6", 150, 34), ("7", 184, 15), ("8", 199, 15), ("drop", 214, 9), ("9", 223, 12), ("10", 235, 27), ("11", 262, 36), ("12", 298, 46), ("13", 344, 30), ("14", 374, 28), ("15", 402, 22), ("16", 424, 26)]
SAY = {"friend": ("I have a friend.", "4", 7), "paying": ("I'm paying her.", "10", 2), "thoughtful": ("How thoughtful.", "12", 8)}      # shot, drawing it starts on


@once
def rd(p): a = cv2.imread(p); return a if a.shape[:2] == (H, W) else cv2.resize(a, (W, H), interpolation=cv2.INTER_AREA)
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(min(1., max(0., u)))
def keys(t, *k):
    if t <= k[0][0]: return k[0][1]
    for (a, x), (b, y) in zip(k, k[1:]):
        if t <= b: return x + (y - x) * ss((t - a) / (b - a))
    return k[-1][1]
def settle(d, amp, w=1.5, z=.38): return 0. if d < 0 else amp * math.exp(-z * d) * math.cos(w * d)
YY, XX = np.mgrid[0:H, 0:W].astype(np.float32)


@once
def ell(cx, cy, rx, ry, soft, a=0.):
    """weight 1 inside the ellipse, soft to nothing over `soft` px outside."""
    q = math.radians(a); x, y = (XX - cx) * math.cos(q) + (YY - cy) * math.sin(q), -(XX - cx) * math.sin(q) + (YY - cy) * math.cos(q); r = np.sqrt((x / rx) ** 2 + (y / ry) ** 2); k = np.clip((r - 1) * min(rx, ry) / soft, 0, 1); return 1 - k * k * (3 - 2 * k)
@once
def poly(pts, soft):
    m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.int32(pts)], 255); m = cv2.dilate(m, np.ones((int(soft) | 1,) * 2, np.uint8)); return cv2.GaussianBlur(m, (0, 0), soft / 2).astype(np.float32) / 255
def bend(im, *mv):
    """mv: (weight, pivot x, y, degrees, dx, dy, scale x, scale y): the picture turned softly where the weight is."""
    dx = dy = None
    for m in mv:
        w, px, py, deg, tx, ty = m[:6]; sx, sy = (m[6:] + (1., 1.))[:2] if len(m) > 6 else (1., 1.)
        if not (deg or tx or ty or sx != 1 or sy != 1): continue
        q = math.radians(-deg); x, y = XX - px - tx, YY - py - ty; X, Y = (x * math.cos(q) - y * math.sin(q)) / sx, (x * math.sin(q) + y * math.cos(q)) / sy
        if dx is None: dx, dy = np.zeros((H, W), np.float32), np.zeros((H, W), np.float32)
        dx += w * (X + px - XX); dy += w * (Y + py - YY)
    return im if dx is None else cv2.remap(im, XX + dx, YY + dy, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
def ripple(im, w, d, a=3.): return cv2.remap(im, XX + w * a * np.sin(YY / 17 - d * 1.9).astype(np.float32), YY, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
def cam(im, w, cx, cy): z = W / w; return im if w == W and (cx, cy) == (540, 960) else cv2.warpAffine(im, np.float32([[z, 0, 540 - cx * z], [0, z, 960 - cy * z]]), (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
def mix(a, b, m): m = m[..., None]; return (a * (1 - m) + b * m).astype(np.uint8)
def draw(im, fn): b = cv2.cvtColor(im, cv2.COLOR_BGR2BGRA).copy(); s = cairo.ImageSurface.create_for_data(b, cairo.FORMAT_RGB24, W, H); c = cairo.Context(s); c.set_line_join(1); c.set_line_cap(1); fn(c); s.flush(); return b[..., :3].copy()
def drop(c, x, y, r=13, lw=4): c.new_path(); c.move_to(x, y - 2.1 * r); c.curve_to(x + .5 * r, y - r, x + r, y - .5 * r, x + r, y + .1 * r); c.arc(x, y + .1 * r, r, 0, math.pi); c.curve_to(x - r, y - .5 * r, x - .5 * r, y - r, x, y - 2.1 * r); c.close_path(); c.set_source_rgb(*WINE); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(lw); c.stroke()
def fall(c, x, y0, d, per=11, r=13, g=5.2, lw=4):
    """drops off an edge: each hangs two drawings, then falls."""
    q = d % per; drop(c, x, y0 + (0 if q < 2 else g * (q - 2) ** 2), r * min(1, .55 + .25 * q), lw)
def lid(im, L, k, skin):
    """a blink: each eye (x, y, rx, ry) closed k of the way in its own skin, a lash line at the bottom."""
    if k <= 0: return im
    def f(c):
        for x, y, rx, ry in L:
            c.save(); c.translate(x, y); c.scale(rx, ry); c.arc(0, 0, 1, 0, 7); c.restore(); c.save(); c.clip(); c.rectangle(x - rx, y - ry, 2 * rx, 2 * ry * k); c.set_source_rgb(*skin); c.fill(); c.restore()
            q = y - ry + 2 * ry * k; h = rx * math.sqrt(max(.1, 1 - ((q - y) / ry) ** 2)) if k < 1 else rx; q = min(q, y + ry * .55); c.move_to(x - h * .95, q - ry * .12); c.curve_to(x - h * .4, q + ry * .22, x + h * .4, q + ry * .22, x + h * .95, q - ry * .12); c.set_source_rgb(*INK); c.set_line_width(max(4, rx * .17)); c.stroke()
    return draw(im, f)
def bl(d, *at): return max([{0: .55, 1: 1., 2: 1., 3: .45}.get(d - a, 0.) for a in at] + [0.])
def px(im, x, y): return tuple(im[y - 1:y + 2, x - 1:x + 2].reshape(-1, 3).mean(0)[::-1] / 255.)


# ---------------------------------------------------------------- Ruby's talking mouth: her own (ruby-tv/01-otto/film/lips.py), on the take's phonemes
@once
def lipsrc():
    s = open(HERE + "/../../ruby-tv/01-otto/film/lips.py").read(); g = dict(cairo=cairo, np=np, math=math, INK=INK); a = s.index("POSE ="); exec(s[a:s.index("SND =")], g); a = s.index("LINE_, LIPC"); exec(s[a:s.index("def draw_otto")], g); return g
@once
def track(name):
    import gemini_talk as GT; a, r = sf.read(VO + name + ".wav"); n = int(len(a) * GT.SR / r); a = np.interp(np.arange(n) / GT.SR, np.arange(len(a)) / r, a); m = int(len(a) / GT.SR * 30) + 8; c = GT.viseme_codes(a, SAY[name][0], 0, m)
    e = np.array([np.sqrt(np.mean(a[int(i * GT.SR / 30):int((i + 1) * GT.SR / 30) + 1] ** 2)) if int(i * GT.SR / 30) < len(a) else 0 for i in range(m)]); return c, e / e.max()
def code(name, d):
    c, e = track(name); i = 2 * (d - SAY[name][2]); return (c[i], float(max(e[i:i + 2]))) if 0 <= i < len(c) - 1 else ("", 0.)
def said(name, d): return SAY[name][2] - 1 <= d <= SAY[name][2] + len(sf.read(VO + name + ".wav")[0]) / 24000 * 15 + 2
def mouth(im, name, d, cx, cy, w, box, skinpt):
    """cx, cy: her mouth's middle at the corners' height, w: its width; box: what the painted smile covers."""
    k, e = code(name, d)
    if k == "" and e < .08: return im
    g = lipsrc(); p = np.array(g["POSE"][k], float); p[3] *= .8 + .35 * e; x0, y0, x1, y1 = box; sk = px(im, *skinpt)
    def f(c):
        c.save(); c.translate((x0 + x1) / 2, (y0 + y1) / 2); c.scale((x1 - x0) / 2, (y1 - y0) / 2); c.arc(0, 0, 1, 0, 7); c.restore(); c.set_source_rgb(*sk); c.fill(); c.save(); c.translate(cx, cy); c.scale(w / 215., w / 215.); g["draw_ruby"](c, p); c.restore()
    return draw(im, f)


GATE = []
def bubble(im, tag, text, head, mth, others=(), avoid=(), **q):
    speech.series_look(); s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s); c.scale(2, 2); h = tuple(v / 2 for v in head); m = tuple(v / 2 for v in mth); O = [tuple(v / 2 for v in o) for o in others]; box, tip = speech.draw(Ctx(c, 0), text, h, mouth=m, others=O, avoid=[speech_gate.RAIL, *avoid], **q)[:2]
    s.flush(); a = np.ndarray((H, W, 4), np.uint8, s.get_data()).astype(np.float32); o = (im * (1 - a[..., 3:] / 255) + a[..., :3]).clip(0, 255).astype(np.uint8)
    if box is None: print("NO PLACE", tag); return o
    s5 = cairo.ImageSurface(cairo.FORMAT_ARGB32, 540, 960); r = np.ndarray((960, 540, 4), np.uint8, s5.get_data()); r[:] = cv2.cvtColor(cv2.resize(o, (540, 960), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2BGRA); s5.mark_dirty(); GATE.append((tag, [round(v) for v in box], speech_gate.check(s5, box, tip, O + [h], avoid=list(avoid)))); return o


# ---------------------------------------------------------------- 1, 2, 15, 16: he watches her, she pours past him
def glow(im, d, cx=418, cy=1246): return cv2.addWeighted(im, 1, np.dstack([np.zeros_like(XX), np.zeros_like(XX), 26 * (.5 + .5 * math.sin(d * .84)) * ell(cx, cy, 150, 90, 170)]).astype(np.uint8), 1, 0)
def wide(im, d):
    im = ripple(im, poly(((815, 905), (850, 905), (925, 960), (925, 1040), (850, 1040)), 14), d, 2.6); q = math.sin(d * .42)
    return glow(bend(im, (ell(285, 380, 205, 200, 60), 300, 580, .9 * q, 0, 2 * q), (ell(808, 480, 170, 190, 60), 800, 700, -1.0 * math.sin(d * .42 + 1), 0, 0), (ell(100, 1460, 100, 110, 60), 100, 1620, .8 * q, 0, 0)), d)
def d1(d): return cam(wide(rd(G + "1_pour/A.png"), d), W, 540, 960)
@once
def dry(src):
    """the cloth before the spill grew: wine on the table painted away beyond the glass's foot."""
    im = rd(src); w = ((im[..., 2] > 60) & (im[..., 1] < 45) & (im[..., 2].astype(int) - im[..., 1] > 45)).astype(np.uint8); zone = np.zeros((H, W), np.uint8); cv2.fillPoly(zone, [np.int32([(470, 1375), (1080, 1375), (1080, 1760), (620, 1760), (620, 1590), (470, 1590)])], 1); w = cv2.dilate(w & zone, np.ones((17, 17), np.uint8)); s = cv2.resize(im, None, fx=.5, fy=.5); return cv2.resize(cv2.inpaint(s, cv2.resize(w, (540, 960), interpolation=cv2.INTER_NEAREST), 5, cv2.INPAINT_TELEA), (W, H), interpolation=cv2.INTER_CUBIC), cv2.GaussianBlur(w.astype(np.float32), (0, 0), 2)
def spill(src, k):
    im = rd(src)
    if k >= 1: return im
    b, w = dry(src); r = np.sqrt(((XX - 890) / 430) ** 2 + ((YY - 1420) / (150 if k < .6 else 260)) ** 2); return mix(im, b, w * (r > max(.14, k * 1.25)).astype(np.float32))
STREAM2 = ((835, 1130), (880, 1130), (1000, 1210), (1000, 1400), (820, 1400)); LAST = ((872, 1645), (925, 1645), (925, 1712), (872, 1712))
def pour(stain, d, a, b, grow):
    """the splash (C), his fright (D) from drawing a to b, then the smile again."""
    c, D = (F3 + "9a2.png", None) if stain else (G + "1_pour/C_fixed.png", G + "1_pour/D.png"); shock = D and a <= d < b; im = spill(D if shock else c, grow(d)); base = dry(c)[0] if not stain else im
    if not stain: im = mix(im, base, poly(LAST, 6))
    im = ripple(im, poly(STREAM2, 14), d, 4.); q = math.sin(d * .42); j = settle(d - a, 20) if shock else settle(d - b, 9) if D and d >= b else 0
    im = bend(im, (ell(810, 640, 190, 240, 70), 810, 850, 1.6 * math.sin(d * 2.4) if shock and d - a < 6 else 1.2 * math.sin(d * .42 + 1), 0, -j), (ell(230, 460, 230, 240, 60), 250, 730, 1.1 * q, 0, 2 * q))
    if shock: im = im
    elif D and d >= b: im = lid(im, [(768, 632, 40, 29), (894, 638, 40, 29)], bl(d, b + 1), px(im, 830, 585))
    if not stain and d > 6: im = draw(im, lambda c_: fall(c_, 899, 1662, d, 9, 14, 7.))
    return im
def d2(d): im = pour(False, d, 9, 18, lambda d: .34 + d / 8.); z = keys(d, (0, 1080), (26, 1030)); return glow(cam(im, z, 560, 940), d, 430, 1725)
def d15(d): im = pour(True, d, 99, 99, lambda d: .34 + d / 10.); return glow(cam(im, keys(d, (0, 1080), (21, 1040)), 560, 940), d, 430, 1725)
@once
def looped():
    """the monitor's picture for the last push: the film's first frame, the set going on softly at its sides."""
    a = d1(0); s = cv2.GaussianBlur(cv2.resize(a, (270, 480)), (0, 0), 14); wall = cv2.resize(s, (2738, H)); f = np.clip(np.minimum(np.arange(1080), np.arange(1079, -1, -1)) / 46., 0, 1)[None, :, None]; wall[:, 829:1909] = (a * f + wall[:, 829:1909] * (1 - f)).astype(np.uint8); k = np.zeros((H, 2738), np.float32); return wall
def d16(d):
    im = wide(rd(F3 + "9b.png"), d)
    if d < 11: return im
    u = (d - 10) / 15.3; z = math.exp(math.log(1920 / 148.) * (u ** 1.6)); MX, MY = 362.5, 1444.; t = (z - 1) / (1920 / 148. - 1); cx, cy = 540 + (MX - 540) * min(1, 1 - (1 - t) / z * 1), 960 + (MY - 960) * min(1, 1 - (1 - t) / z); o = cam(im, W / z, cx, cy)
    p = looped(); s = 148 * z / 1920; M = np.float32([[s, 0, 540 + (MX - cx) * z - 2738 / 2 * s], [0, s, 960 + (MY - cy) * z - 960 * s]]); q = cv2.warpAffine(p, M, (W, H), flags=cv2.INTER_AREA if s < .6 else cv2.INTER_LINEAR); m = cv2.warpAffine(np.full(p.shape[:2], 255, np.uint8), M, (W, H)); return mix(o, q, m / 255. * min(1, (d - 10) / 6.))


# ---------------------------------------------------------------- the two moves from above: one painting nested in the next
AF = [(.5641, 320.2, 895.2), (.5824, 298.5, 682.9)]                                                  # block -> city, building -> block
@once
def sky(): return [np.clip(cv2.imread(G + "7_drone/" + f + ".jpg").astype(np.float32) * (1.03, .97, 1.16) + (10, 0, 14), 0, 255).astype(np.uint8) for f in ("1_city", "2_block", "3_building")]
@once
def edge(): m = np.zeros((2576, 1449), np.uint8); m[70:-70, 70:-70] = 255; return cv2.GaussianBlur(m, (0, 0), 24)
def drone(w, cx, cy):
    """a view w wide about (cx, cy), in the city painting's px."""
    z = W / w; o = None; s, ox, oy = 1., 0., 0.
    for i, a in enumerate(sky()):
        if i: q, x, y = AF[i - 1]; ox, oy, s = ox + x * s, oy + y * s, s * q
        M = np.float32([[z * s, 0, 540 + (ox - cx) * z], [0, z * s, 960 + (oy - cy) * z]]); f = cv2.INTER_AREA if z * s < .7 else cv2.INTER_CUBIC; p = cv2.warpAffine(a, M, (W, H), flags=f, borderMode=cv2.BORDER_REPLICATE); o = p if o is None else mix(o, p, cv2.warpAffine(edge(), M, (W, H)) / 255.)
    return o
TB = lambda x, y: (AF[0][1] + .5641 * (AF[1][1] + .5824 * x), AF[0][2] + .5641 * (AF[1][2] + .5824 * y))
def fly(u, w0, w1, a, b): w = w0 * (w1 / w0) ** u; k = (w0 - w) / (w0 - w1); return drone(w, a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k)
def dive(d): return fly(ss(max(0, d - 2) / 17.5) * .9 + .1 * d / 19., 1449, 215, (724.5, 1288), TB(713, 935))
def ddrop(d): return fly((d / 8.) ** 1.5, 300, 62, TB(713, 1010), TB(612, 1462))


# ---------------------------------------------------------------- 3, 4, 5: the contract, the friend, the card
T3 = G + "2_three/T.png"; CON = ((524, 962), (788, 962), (788, 1040), (524, 1040)); CON5 = ((249, 1014), (449, 1000), (457, 1052), (258, 1070))
def patch(src, pts, plate, soft=2):
    """a flat thing cut off the table: (picture, alpha)"""
    m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.int32(pts)], 255); return rd(src), cv2.GaussianBlur(m, (0, 0), 1)
def laid(im, src, pts, M):
    a, m = patch(src, pts, None); M = np.float32(M); return mix(im, cv2.warpAffine(a, M, (W, H), flags=cv2.INTER_CUBIC), cv2.warpAffine(m, M, (W, H)) / 255.)
@once
def bare3(): a, n = rd(P + "n2b.png"), rd(P + "n3c.png"); return mix(a, n, poly(((522, 960), (790, 960), (790, 1042), (522, 1042)), 5))
@once
def bare5(): a, n = rd(P + "n3c.png"), rd(P + "n2b.png"); return mix(a, n, poly(((236, 996), (472, 990), (476, 1078), (240, 1088)), 4))
def heads(im, d, s=0, r=0, c=0, sy=0, cy=0):
    q = lambda f, p: math.sin(d * f + p); return bend(im, (ell(205, 620, 150, 130, 34), 230, 735, 1.2 * q(.40, 0) + s, 0, sy), (ell(505, 540, 138, 116, 22), 520, 655, .9 * q(.36, 2) + r, 0, 0), (ell(860, 615, 118, 120, 30), 855, 740, 1.0 * q(.38, 4) + c, 0, cy))
EYS = [(214, 607, 31, 30), (289, 607, 31, 30)]; EYC = [(824, 608, 25, 18), (892, 608, 25, 18)]
def seat(im, d, off): return draw(im, lambda c: fall(c, 962, 1064, d + off, 14, 7, 3.4, 3))                                       # the wine goes on off the table's edge, down to his shoe
def d3(d):
    x = -46 * (1 - ss((d - 1) / 8.)); im = bend(bare3(), (poly(((425, 950), (526, 965), (526, 1000), (430, 985)), 16), 425, 965, 0, x * .55, 0)); op = ss((d - 9) / 5.); a = [[1, 0, x], [0, 1, 0]]
    if op < 1:                                                                                         # closed: the left cover alone, then the right page falls open over the spine
        im = laid(im, P + "n2b.png", ((524, 962), (656, 962), (656, 1040), (524, 1040)), a); k = max(.02, op); im = laid(im, P + "n2b.png", ((656, 962), (788, 962), (788, 1040), (656, 1040)), [[k, 0, 656 * (1 - k) + x], [0, 1, 0]]) if op > 0 else im
    else: im = laid(im, P + "n2b.png", CON, a)
    im = lid(im, EYC, bl(d, 21), px(im, 858, 640)); im = lid(im, EYS, bl(d, 16), px(im, 250, 650)); n = keys(d, (11, 0), (16, 5), (24, 5))
    return cam(seat(heads(im, d, 0, 0, n * .5, 0, n), d, 3), keys(d, (0, 1060), (29, 1000)), 545, 940)
def d4(d):
    w, cx, cy = 960, 590, 900
    if d < 3: im = rd(P + "n2b.png")
    else:
        u = ss((d - 3) / 4.); im = bend(rd(T3), (poly(((640, 800), (690, 860), (725, 890), (718, 945), (608, 945), (610, 905), (640, 890)), 12), 640, 700, 0, -12 * (1 - u), -9 * (1 - u)))
    im = mouth(im, "friend", d, 520, 595, 84, (472, 584, 568, 638), (455, 572)); im = lid(im, EYC, bl(d, 17), px(im, 858, 640)); im = heads(im, d, keys(d, (6, 0), (10, 2.5)), 2.2 * code("friend", d)[1], 0); im = cam(im, w, cx, cy); z = W / w; q = lambda x, y, *r: (540 + (x - cx) * z, 960 + (y - cy) * z, *[v * z for v in r])
    return bubble(im, "4 %d" % d, "I have a friend.", q(508, 540, 128), q(520, 600), [q(225, 600, 122), q(862, 600, 125)], below=True, chin=(230, 331), pin=(120, 347, 340, 399)) if said("friend", d) else im
def d5(d):
    im = bare5(); n = rd(T3); u = ss((d - 5) / 8.)
    if d < 9: im = mix(im, n, np.maximum(ell(250, 610, 118, 92, 12), 0)); im = im
    im = laid(im, F3 + "n3c.png", CON5, [[1, 0, 285 * (1 - u)], [0, 1, -44 * (1 - u)]]); k = ss(d / 5.)
    im = bend(im, (poly(((748, 860), (930, 860), (960, 960), (930, 990), (740, 990), (700, 930)), 30), 840, 960, 0, 0, 34 * (1 - k) + (2.5 * math.sin(d * .5) if d > 8 else 0))); im = lid(im, EYC, bl(d, 20), px(im, 858, 640)); im = lid(im, EYS, bl(d, 8, 24), px(im, 250, 650)) if d < 40 else im
    im = heads(seat(im, d, 5), d, keys(d, (8, 0), (12, -2.5)), 0, 0, keys(d, (8, 0), (11, 7), (15, 3)), keys(d, (0, -4), (6, 4))); return cam(im, keys(d, (0, 1040), (12, 1000), (31, 880)), keys(d, (12, 545), (31, 470)), keys(d, (0, 930), (31, 850)))


# ---------------------------------------------------------------- 6, 7, 8: the spoon, the napkin that is already out, the wine
def d6(d):
    im = rd(P + "n4.png"); sw = 4.5 * math.sin(d * .55); up = keys(d, (0, 26), (6, 0), (24, 0), (33, -10)); tw = 7 * math.sin(d * .9) if 8 < d < 22 else 0
    im = bend(im, (poly(((676, 990), (745, 1130), (700, 1235), (605, 1150)), 16), 678, 985, sw, 0, 0), (poly(((440, 955), (465, 1000), (430, 1050), (430, 1130), (360, 1130), (340, 1060), (400, 990)), 26), 380, 1120, tw, 0, up), (ell(330, 700, 175, 165, 34), 340, 880, keys(d, (0, -2), (8, 1.5), (33, 3)) + .8 * math.sin(d * .4), 0, 0), (ell(730, 610, 160, 140, 26), 740, 770, 1.0 * math.sin(d * .36 + 2), 0, 0))
    return cam(im, keys(d, (0, 1080), (33, 900)), keys(d, (0, 540), (33, 500)), keys(d, (0, 960), (33, 860)))
@once
def quiet7():
    im = rd(F3 + "n5a.png"); z = np.zeros((H, W), np.uint8); cv2.fillPoly(z, [np.int32([(575, 735), (720, 735), (712, 800), (680, 800), (660, 790), (640, 760), (650, 850), (575, 835)])], 1); m = cv2.dilate(((im.min(2) > 243) & (z > 0)).astype(np.uint8), np.ones((9, 9), np.uint8)); return cv2.inpaint(im, m, 5, cv2.INPAINT_TELEA)
ARM7 = ((215, 440), (440, 440), (480, 600), (700, 860), (660, 885), (420, 660), (330, 760), (140, 740), (190, 560))
def d7(d):
    hit = d in (3, 4, 9, 10); im = rd(F3 + "n5a.png") if hit else quiet7(); a = keys(d, (0, -7), (3, 0), (4, 0), (6, -8), (9, 0), (11, 0), (14, -5)); t = 0 if d < 3 else settle(d - 3, 1.6) if d < 9 else 2.2 * ss((d - 9) / 5.) * 3 + settle(d - 9, 2)
    im = bend(im, (poly(ARM7, 34), 230, 740, a, 0, 0), (ell(772, 990, 165, 260, 26), 775, 1240, t, 0, 0), (poly(((965, 905), (1080, 1150), (1080, 1330), (990, 1330), (840, 1160)), 24), 965, 905, 2.5 * math.sin(d * .6), 0, 0)); return cam(im, 1080 - 6 * d, 560, 940)
def d8(d):
    if d < 1: im = rd(P + "5b_1.png")
    elif d < 5:
        im, b = rd(P + "5b_2.png"), rd(P + "5b_1.png"); r = np.hypot(XX - 335, YY - 1060); k = (150, 330, 520, 2000)[d - 1]; im = mix(im, b, np.clip((r - k) / 8, 0, 1) * (YY < 1130) * (np.abs(cv2.absdiff(im, b).max(2)) > 0)) if d < 4 else im
    else: im = rd(P + "5b_3.png")
    j = settle(d - 3, 14, 1.4, .3) if d >= 3 else 0; im = bend(im, (ell(480, 420, 290, 280, 60), 510, 590, .35 * j, .5 * j, -.2 * j), (ell(540, 860, 170, 110, 40), 540, 980, 0, .3 * j, 0))
    if d >= 6: im = draw(im, lambda c: [fall(c, x, y, d - 6 + o, 40, r, 4.4) for x, y, r, o in ((470, 1010, 11, 0), (560, 1040, 12, 3), (610, 1000, 10, 1))])
    return cam(im, keys(d, (0, 1010), (4, 1080), (14, 1050)), 530, 900 + 40)


# ---------------------------------------------------------------- 9, 10: one floor down
@once
def office():
    import subprocess; o = []
    tv = "/tmp/e03w/tv_%d.png"
    for i, n in enumerate(("5b_2", "5b_3")): cv2.imwrite(tv % i, cam(rd(P + n + ".png"), 1290, 530, 900)); subprocess.run([sys.executable, HERE + "/e03_office_tv_v4.py", tv % i, "/tmp/e03w/of%d.png" % i, "count"], check=True); o.append(cv2.imread("/tmp/e03w/of%d.png" % i))
    subprocess.run([sys.executable, HERE + "/e03_office_tv_v4.py", tv % 1, "/tmp/e03w/ofl.png", "look"], check=True); return o + [cv2.imread("/tmp/e03w/ofl.png")]
@once
def cell(i):
    s = cv2.imread(HERE + "/../../../bloopers/dad_money/sheet_v1.jpg")[i // 4 * 512:i // 4 * 512 + 512, i % 4 * 512:i % 4 * 512 + 512].astype(np.float32); a = cv2.resize(s, (760, 760), interpolation=cv2.INTER_CUBIC).clip(0, 255); mg = np.minimum(a[..., 0], a[..., 2]) - a[..., 1]; al = 1 - np.clip((mg - 70) / 185, 0, 1); al[al < .12] = 0; a[al < .97] = (23, 26, 38); al[752:] = 0; return a, al
def body(im, i, over=True):
    """his counting body over the frame's own: X -20, Y 730; the desk stays in front. The head (above the collar) only when over."""
    a, al = cell(i); o = im.copy(); y1 = 1480; h = y1 - 730; m = al[:h, 20:].copy(); b = im[730:y1, 0:740]
    if not over: g = np.zeros((760, 760), np.uint8); cv2.fillPoly(g, [np.int32([(0, 760), (0, 330), (212, 328), (268, 385), (350, 412), (375, 410), (432, 392), (478, 365), (500, 326), (760, 326), (760, 760)])], 255); m *= cv2.GaussianBlur(g, (0, 0), 1)[:h, 20:] / 255.
    o[730:y1, 0:740] = (b * (1 - m[..., None]) + a[:h, 20:] * m[..., None]).astype(np.uint8); return o
def bg9(i): return office()[i]
@once
def wall9(i):
    """the office without him: what stands behind is only the wall and the chair, so his body is replaced where it moves."""
    return office()[i]
def d9(d): i = (0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11)[d]; return dad(i, 0 if d < 3 else 1, False)
@once
def nodad(i):
    s = open(HERE + "/e03_office_tv_v4.py").read(); s = s.replace("c.save(); c.scale(.5, .5); c.set_source_surface(dad, X, Y); c.paint(); c.restore()", "").replace("HERE = os.path.dirname(os.path.abspath(__file__))", "HERE = %r" % HERE); p = "/tmp/e03w/office_nodad.py"; open(p, "w").write(s); import subprocess; office(); subprocess.run([sys.executable, p, "/tmp/e03w/tv_%d.png" % i, "/tmp/e03w/nd%d.png" % i, "count"], check=True); return cv2.imread("/tmp/e03w/nd%d.png" % i)
def dad(i, tv, look):
    n = nodad(tv); o = body(n, i)
    if look: L = office()[2]; o = mix(o, L, poly(((60, 720), (640, 720), (640, 1065), (520, 1062), (500, 1100), (447, 1128), (387, 1144), (270, 1118), (212, 1062), (60, 1058)), 3)); 
    d = n; y = 1470; o[y:] = n[y:]; return o
def d10(d):
    im = dad((12, 13, 13)[min(d, 2)] if d < 3 else 13, 1, d >= 1); c, e = code("paying", d); up = 6 * e
    if e > .05 and d >= 1:
        o = {"A": 26, "E": 18, "O": 24, "U": 13, "C": 13, "F": 7, "M": 0, "": 0}[c] * (.35 + .85 * e)
        if o > 3:
            def f(k): k.rectangle(322, 1062, 78, 22); k.set_source_rgb(*px(im, 360, 1045)); k.fill(); k.save(); k.translate(360, 1073); k.scale(33, o / 2 + 3); k.arc(0, 0, 1, 0, 7); k.restore(); k.set_source_rgb(.24, .05, .06); k.fill_preserve(); k.set_source_rgb(*INK); k.set_line_width(7); k.stroke()
            im = draw(im, f)
    im = bend(im, (ell(360, 910, 200, 190, 24), 360, 1100, 0, 0, up)); im = lid(im, [(300, 958, 38, 26), (420, 958, 38, 26)], bl(d, 22), px(im, 360, 1000)); return bubble(im, "10 %d" % d, "I'm paying her.", (359, 963, 172), (360, 1077), safe=(speech.SAFE[0], speech.SAFE[1], 464, speech.SAFE[3])) if d >= 1 and said("paying", d) else im


# ---------------------------------------------------------------- 11: the lamp goes off and so does her face; it comes on and so does the smile
def d11(d):
    on = d < 5 or d >= 31; im = rd(P + ("6a_on" if on else "6a_off") + ".png"); j = settle(d - 5, 5) if 5 <= d < 31 else settle(d - 31, -7) if d >= 31 else 0; wipe = 12 * math.sin(d * 1.25)
    im = lid(im, [(486, 549, 28, 17), (554, 549, 28, 17)], bl(d, 14), px(im, 520, 580)) if not on else im
    im = bend(im, (poly(((483, 795), (530, 900), (485, 970), (432, 900)), 14), 482, 795, 4 * math.sin(d * .5), 0, 0), (ell(505, 540, 138, 116, 22), 520, 655, keys(d, (5, 0), (12, -3), (29, -3), (31, 0)), 0, j), (ell(985, 765, 90, 110, 40), 1000, 680, 1.4 * math.sin(d * 1.25), 0, 0), (ell(1040, 1080, 60, 90, 24), 1040, 1000, 0, wipe * .5, 0), (ell(1035, 1090, 30, 14, 14), 0, 0, 0, wipe, 0), (ell(225, 620, 120, 120, 34), 230, 720, keys(d, (16, 0), (22, 2.5)), 0, 0))
    return (glow(im, d) if on else im)


# ---------------------------------------------------------------- 12, 13, 14: the napkin, the hug, what the hug left
def d12(d):
    im = rd(P + "n7b.png"); dab = 9 * max(0, math.sin(d * .9)) if d < 8 or d > 26 else 0; im = mouth(im, "thoughtful", d, 726, 711, 113, (660, 694, 792, 772), (640, 700)); e = code("thoughtful", d)[1]
    im = bend(im, (ell(690, 1175, 62, 62, 26), 690, 1100, 0, 0, dab), (ell(706, 625, 158, 150, 26), 720, 780, 1.2 * math.sin(d * .3) + 2.6 * e, 0, 3 * e), (ell(330, 715, 178, 160, 34), 335, 880, .9 * math.sin(d * .33 + 1) + keys(d, (22, 0), (30, 2.4)), 0, 0)); im = draw(im, lambda c: fall(c, 696, 1262, d, 12, 9, 2.6, 3))
    w, cx, cy = 1080, 540, 960; return bubble(im, "12 %d" % d, "How thoughtful.", (708, 615, 160), (726, 725), [(330, 700, 165)], below=True, chin=(363, 379), pin=(232, 397, 466, 449)) if said("thoughtful", d) else im
def d13(d):
    im = rd(F3 + "n8a.png"); s = keys(d, (0, .0), (4, 1.), (8, .5), (14, .9), (22, .5), (29, .8)); a = 1.6 * math.sin(d * .42); pat = 7 * max(0, math.sin(d * 1.05)) if d > 6 else 0
    im = bend(im, (poly(((80, 480), (300, 520), (560, 480), (790, 520), (800, 1040), (240, 1070), (70, 1000)), 70), 470, 1040, a, 0, 0, 1 - .02 * s, 1 + .012 * s), (ell(735, 850, 60, 55, 26), 700, 950, 0, -.6 * pat, -pat)); return cam(im, keys(d, (0, 1080), (29, 900)), keys(d, (0, 540), (29, 450)), keys(d, (0, 960), (29, 830)))
def d14(d):
    im = rd(F3 + "n8b.png"); im = lid(im, [(565, 765, 82, 56), (775, 765, 82, 56)], 0, INK)
    q = keys(d, (3, 0), (9, 1)); im = bend(im, (ell(610, 790, 370, 370, 60), 620, 1090, .8 * math.sin(d * .35) + 1.6 * q, 0, -6 * q)); u = ss((d - 5) / 9.); return cam(im, 1080 - 270 * u, 540 + 85 * u, 960 + 140 * u)


DRAW = {"1": d1, "2": d2, "dive": dive, "3": d3, "4": d4, "5": d5, "6": d6, "7": d7, "8": d8, "drop": ddrop, "9": d9, "10": d10, "11": d11, "12": d12, "13": d13, "14": d14, "15": d15, "16": d16}
def main():
    out = sys.argv[1]; os.makedirs(out, exist_ok=True); names = sys.argv[2:] or list(DRAW)
    if names == ["list"]:
        with open(out + "/list.txt", "w") as f: [f.write("file '%s_%02d.png'\nduration 0.0666666667\n" % (n, d)) for n, _, k in CUTS for d in range(k)]
        return
    ND = {n: k for n, _, k in CUTS}; st = int(os.environ.get("STEP", 1))
    for n in names:
        for d in range(0, ND[n], st): cv2.imwrite("%s/%s_%02d.png" % (out, n, d), DRAW[n](d), [cv2.IMWRITE_PNG_COMPRESSION, 1])
        print(n, ND[n], [g for g in GATE if g[0].split()[0] == n and g[2]][:3], [g[1] for g in GATE if g[0].split()[0] == n][:1], flush=True)
if __name__ == "__main__": main()
