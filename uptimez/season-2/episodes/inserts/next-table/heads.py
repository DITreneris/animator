"""Suzan and Mike speak (28 Dec, Tomas: her head moved and her hair did not; no lip sync). One picture holds for the whole line. Only the lips change, sound by sound, on the voice's own times
(voices/times.json, the track of ruby-tv/01-otto/film/lips.py), and the head nods on the stressed syllables in one piece with the hair. rules-lipsync.md, sections 1-3."""
import os, sys, math, types, json, cv2, cairo, numpy as np, soundfile as sf
import ruby_face as RF, work_t1 as T
H_ = os.path.dirname(os.path.abspath(__file__)); W, H = 1152, 2048; PLATE = RF.PLATE; INK = (.13, .06, .07)
N = dict(np=np, math=math, json=json, sf=sf, VOX=H_ + '/voices/', sm=RF.sm); exec(open(RF.S2 + 'ruby-tv/01-otto/film/lips.py').read().split('from moves import *')[1], N)
#          half width, sag of the smile, tongue, opening, teeth: all by the half width of the drawn mouth
N['POSE'] = {'': (1., .30, 0, .44, 1.), 'A': (.80, .16, 1, .66, .24), 'Æ': (.90, .20, 1, .54, .28), 'E': (.94, .24, .6, .40, .36), 'I': (1., .28, 0, .24, 1.), 'O': (.50, .03, 0, .58, .12), 'U': (.34, .02, 0, .34, 0.), 'R': (.48, .05, 0, .26, .4),
             'S': (.86, .22, 0, .17, 1.), 'J': (.54, .06, 0, .26, 1.), 'L': (.86, .20, 1, .40, .30), 'C': (.84, .20, .3, .27, .45), 'F': (.80, .17, 0, .13, 1.), 'M': (.82, .17, 0, 0., 0.)}
#    picture: left corner, right corner, lowest point of the mouth, its upper edge at the middle, lips
G = {'S1': ((280, 724), (388, 710), 768, 723, 1), 'S4': ((280, 724), (388, 710), 768, 723, 1), 'S26': ((311, 741), (393, 740), 781, 740, 1), 'M1': ((770, 727), (867, 706), 769, 733, 0), 'M2': ((767, 729), (865, 707), 771, 733, 0), 'M20': ((766, 715), (882, 697), 766, 726, 0)}
NOSE = dict(M1=(721, 13, 770), M2=(721, 13, 770), M20=(721, 13, 770), S1=(714, 7, 779), S4=(714, 7, 779), S26=(734, 8, 791)); LIPS = {1: ((.50, .10, .11), (.62, .15, .16)), 0: None}; PIV = dict(S=(312, 818), M=(832, 792)); bare_, lay_ = {}, {}
def frame_(g): (x0, y0), (x1, y1) = g[0], g[1]; return (x0 + x1) / 2, (y0 + y1) / 2, math.hypot(x1 - x0, y1 - y0) / 2, math.atan2(y1 - y0, x1 - x0)
def bare(k, im):
    """the drawn mouth gone, her own skin carried across it"""
    g = G[k]; cx, cy, h, a = frame_(g); X0, Y0, X1, Y1 = int(cx - h * 1.6), int(cy - h * 1.1), int(cx + h * 1.6), int(cy + h * 1.8); m = np.zeros((Y1 - Y0, X1 - X0), np.uint8); u = np.linspace(-1, 1, 40); ca, sa = math.cos(a), math.sin(a)
    top, bot = (g[3] - cy) - 6, (g[2] - cy) + 5; P = [(x * (h + 5), top * (1 - x * x) - 5 * (abs(x) > .8)) for x in u] + [(x * (h + 5), bot * (1 - abs(x) ** 2.2) + 4) for x in u[::-1]]; cv2.fillPoly(m, [np.int32([(cx - X0 + x * ca - y * sa, cy - Y0 + x * sa + y * ca) for x, y in P])], 255)
    q = im[Y0:Y1, X0:X1].astype(np.float32); ring = (cv2.dilate(m, np.ones((15, 15), np.uint8)) > 0) & (cv2.dilate(m, np.ones((5, 5), np.uint8)) == 0); sk = np.median(q[ring], 0); ok = ((m == 0) & (np.abs(q - sk).max(2) < 26)).astype(np.float32)[..., None]
    f = cv2.GaussianBlur(q * ok, (0, 0), 13) / np.maximum(cv2.GaussianBlur(ok, (0, 0), 13)[..., None], 1e-4); w = cv2.GaussianBlur(m, (5, 5), 0)[..., None] / 255.; o = im.copy(); o[Y0:Y1, X0:X1] = np.clip(q * (1 - w) + f * w, 0, 255).astype(np.uint8); return o
def mouth(im, k, p):
    g = G[k]; cx, cy, h, a = frame_(g); w, sag, tg, op, tt = p; w, sag, op = w * h, sag * h, max(0., op) * h; lip = LIPS[g[4]]; Z = 3; S_ = int(h * 2.2); b = np.zeros((2 * S_ * Z, 2 * S_ * Z, 4), np.uint8); s = cairo.ImageSurface.create_for_data(b, cairo.FORMAT_ARGB32, 2 * S_ * Z, 2 * S_ * Z); c = cairo.Context(s)
    X0, Y0 = int(cx) - S_, int(cy) - S_; c.scale(Z, Z); c.translate(cx - X0, cy - Y0); c.rotate(a); rnd = np.clip((.62 - w / h) / .2, 0, 1); dy = ((g[3] - cy) * .55 + (0 if lip else 15)) * (1 - w / h)
    ny, gap, chin = NOSE[k]      # 28 Dec, 21:11: the mouth climbed on the nose; its upper edge now stays under the nose, the lower one above the chin
    top = lambda q: sag - 8.5 * .95 - q * .3 * rnd if lip else (.25 * q * .42 * rnd + .75 * ((sag - q * .16 * rnd) * 1.33 - q * .3 * rnd)) if rnd > .02 else sag * .9975
    for _ in range(40):
        dy2 = max(dy, ny + gap - cy - top(op))
        if op < 3 or dy2 + .25 * op * .42 * rnd + 1.02 * (sag + op + (10.5 if lip else 0)) <= chin - cy: break
        op *= .96
    dy = dy2; low = sag + op
    c.translate(0, dy); c.set_line_join(1); c.set_line_cap(1); lw = 3.1
    low = sag + op; rnd = np.clip((.62 - w / h) / .2, 0, 1); kx = .80 + .28 * rnd                      # round mouths have no corners
    def hole():
        c.new_path(); c.move_to(-w, op * .42 * rnd); c.curve_to(-w * .9, (sag - op * .16 * rnd) * 1.33 - op * .3 * rnd, w * .9, (sag - op * .16 * rnd) * 1.33 - op * .3 * rnd, w, op * .42 * rnd) if rnd > .02 else c.curve_to(-w * .5, sag * 1.33, w * .5, sag * 1.33, w, 0)
        c.curve_to(w * kx, low * 1.36, -w * kx, low * 1.36, -w, op * .42 * rnd); c.close_path()
    if lip:
        t, l = 8.5 * (1 - .25 * rnd), 10.5; c.new_path(); c.move_to(-w - 3, -1 + op * .42 * rnd); c.curve_to(-w * .6, sag * .7 - t * .9 - op * .3 * rnd, -w * .25, sag - t * 1.25 - op * .3 * rnd, 0, sag - t * .75 - op * .3 * rnd); c.curve_to(w * .25, sag - t * 1.25 - op * .3 * rnd, w * .6, sag * .7 - t * .9 - op * .3 * rnd, w + 3, -1 + op * .42 * rnd)
        c.curve_to(w * (kx + .06), (low + l) * 1.33, -w * (kx + .06), (low + l) * 1.33, -w - 3, -1 + op * .42 * rnd); c.close_path(); gr = cairo.LinearGradient(0, sag - t, 0, low + l); gr.add_color_stop_rgb(0, *lip[0]); gr.add_color_stop_rgb(1, *lip[1]); c.set_source(gr); c.fill_preserve(); c.set_source_rgba(.25, .05, .06, .75); c.set_line_width(1.3); c.stroke()
    if op > 2.2:
        hole(); c.save(); c.clip(); c.set_source_rgb(.22, .05, .09); c.paint()
        if tg > .25: c.save(); c.translate(0, low + 3); c.scale(w * .55, max(3., op * .36 * tg)); c.arc(0, 0, 1, 0, 7); c.restore(); c.set_source_rgb(.84, .36, .37); c.fill()
        if tt > .05: d = op * min(1.2, tt * 1.15); c.new_path(); c.move_to(-w - 4, -30); c.line_to(-w - 4, 1); c.curve_to(-w * .5, (sag + d) * 1.33, w * .5, (sag + d) * 1.33, w + 4, 1); c.line_to(w + 4, -30); c.close_path(); c.set_source_rgb(.985, .98, .975); c.fill()
        c.restore(); hole(); c.set_source_rgb(*INK); c.set_line_width(lw); c.stroke()
    else: c.new_path(); c.move_to(-w, 0); c.curve_to(-w * .5, sag * 1.33, w * .5, sag * 1.33, w, 0); c.set_source_rgb(*INK); c.set_line_width(lw); c.stroke()
    s.flush(); q = cv2.resize(b, (2 * S_, 2 * S_), interpolation=cv2.INTER_AREA).astype(np.float32); al = q[..., 3:] / 255; z = im[Y0:Y0 + 2 * S_, X0:X0 + 2 * S_]; z[:] = np.clip(z * (1 - al) + q[..., :3], 0, 255).astype(np.uint8); return im
def layer(k, im):
    """the whole head with its hair as one piece, and the picture without it"""
    if k not in lay_:
        h, s, v = [q.astype(int) for q in cv2.split(cv2.cvtColor(im, cv2.COLOR_BGR2HSV))]; d = np.abs(im.astype(int) - PLATE).max(2) > 20; yy, xx = np.mgrid[:H, :W]
        if k[0] == 'S': m = d & ((h < 24) | (h > 168) | (v < 60)) & (yy > 440) & (yy < 905) & (xx > 60) & (xx < 540); m &= ~((yy > 800) & (np.abs(xx - 318) < 78 + (yy - 800) * .1)); q = ~((h > 60) & (h < 100) & (s > 60)); m &= q
        else: m = d & (yy > 420) & (yy < 1010) & (xx > 600) & (xx < 1010) & ((yy < 742) | (((h < 20) | (h > 172)) & (s > 60) & (s < 178) & (v > 110) & (yy < 812)))
        if k[0] == 'M': j = ((h < 20) | (h > 172)) & (s > 60) & (s < 178) & (v > 110) & (yy > 690) & (yy < 806) & (xx > 735) & (xx < 892); j = cv2.morphologyEx(j.astype(np.uint8), cv2.MORPH_OPEN, np.ones((7, 7), np.uint8)); hu = cv2.convexHull(np.column_stack(np.nonzero(j)[::-1]).astype(np.int32)); m |= cv2.fillConvexPoly(np.zeros((H, W), np.uint8), hu, 1) > 0      # the whole jaw, mouth and all
        el = lambda j: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (j, j)); m = m.astype(np.uint8); n, l, st, _ = cv2.connectedComponentsWithStats(cv2.morphologyEx(cv2.morphologyEx(m, cv2.MORPH_CLOSE, el(5)), cv2.MORPH_OPEN, el(17))); m &= cv2.dilate((l == 1 + np.argmax(st[1:, 4])).astype(np.uint8), el(13)); n, l, st, _ = cv2.connectedComponentsWithStats(m); m = (l == 1 + np.argmax(st[1:, 4])).astype(np.uint8); cc, _ = cv2.findContours(cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8)), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); m = cv2.drawContours(np.zeros_like(m), cc, -1, 1, -1)
        big = cv2.dilate(m, np.ones((9, 9), np.uint8)); y0, y1, x0, x1 = 400, 960, 40, 1060; u = im.copy(); z = cv2.inpaint(cv2.resize(im[y0:y1, x0:x1], None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA), cv2.resize(big[y0:y1, x0:x1], None, fx=.5, fy=.5, interpolation=cv2.INTER_NEAREST), 4, cv2.INPAINT_TELEA); z = cv2.resize(z, (x1 - x0, y1 - y0), interpolation=cv2.INTER_CUBIC); w = cv2.GaussianBlur(big[y0:y1, x0:x1].astype(np.float32), (3, 3), 0)[..., None]; u[y0:y1, x0:x1] = (im[y0:y1, x0:x1] * (1 - w) + z * w).astype(np.uint8)
        pl = (yy < (738 if k[0] == 'M' else 790)) & (big > 0); u[pl] = PLATE[pl]; lay_[k] = cv2.GaussianBlur(m.astype(np.float32), (3, 3), 0), u
    return lay_[k]
def turn(k, src, im, deg, dy=0.):
    """im (picture k with any mouth) with its head turned by deg about the neck"""
    if abs(deg) < .05 and abs(dy) < .2: return im
    m, u = layer(k, src); M = cv2.getRotationMatrix2D(PIV[k[0]], deg, 1.); M[1, 2] += dy; a = cv2.warpAffine(m, M, (W, H), flags=cv2.INTER_LINEAR)[..., None]; return (u * (1 - a) + cv2.warpAffine(im, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE) * a).astype(np.uint8)
class Line:
    def __init__(s, k, start): s.say = N['Say'](k, start); b = s.say.beats; l = [s.say.loud(x - start + .06) for x in b]; s.beats = [x for x, v in zip(b, l) if v >= .55 * max(l)]
    def pose(s, t): return s.say.pose(t)
    def nod(s, t):
        """0..1: down on the stressed syllable, held, and back"""
        e = 0.
        for b in s.beats: u = t - b + .05; e = max(e, RF.sm(u / .09) if u < .20 else 1 - RF.sm((u - .20) / .20))
        return e
def speak(k, src, line, t, more=None):
    p = line.pose(t); im = src.copy()
    if p is not None:
        if k not in bare_: bare_[k] = bare(k, src)
        im = mouth(bare_[k].copy(), k, p)
    if more: im = more(im)
    d = {'S': -2.6, 'M': 2.4}[k[0]] * line.nod(t); return turn(k, src, im, d, 2.5 * line.nod(t))
# ---------------------------------------------------------------- 28 Dec, 20:11: Ruby nods too; blinks; sweat; the Client's glance at us; the kick shakes the table
def neck(u, x, im):
    """what her chin hides: the neck in shade between the two ends of the collar; x is the neck's left edge"""
    c = [int(v) for v in np.median(im[866:869, x + 25:x + 45].reshape(-1, 3), 0)]; b = [int(v) for v in np.median(im[872:876, x + 20:x + 50].reshape(-1, 3), 0)]; o = (int(INK[2] * 255), int(INK[1] * 255), int(INK[0] * 255)); q = lambda P: [np.round(np.float32([(x + a, y) for a, y in P]) * 8).astype(np.int32)]; k = dict(lineType=cv2.LINE_AA, shift=3)
    w = u[840:866, x - 52:x + 98]; w[:] = PLATE[840:866, x - 52:x + 98]; cv2.fillPoly(u, q([(-52, 864.5), (0, 858), (72, 861), (98, 865), (98, 868), (-52, 868)]), b, **k); cv2.fillPoly(u, q([(0, 848), (72, 848), (72, 863), (62, 867), (50, 869.5), (34, 870.5), (20, 868.5), (8, 865), (0, 861)]), c, **k)
    for P in ([(-52, 863), (-26, 859), (0, 858)], [(72, 861), (86, 862.5), (98, 864.5)]): cv2.polylines(u, q(P), False, o, 5, **k)
def seam(im):
    """the join of the pasted head across her hair, y 860"""
    im = im.copy(); a, b = im[855, :190].astype(np.float32), im[866, :190].astype(np.float32); hair = lambda c: (c[:, 2] > 120) & (c[:, 1] < 90) & (c[:, 0] < 70); m = hair(a) & hair(b)
    for y in range(856, 866): f = (y - 855) / 11.; im[y, :190][m] = (a * (1 - f) + b * f)[m].astype(np.uint8)
    return im
def layer_ruby(k, im):
    """her hair, face and earring as one piece; in 25-32 the raised sleeve stays in front of her hair"""
    if k not in lay_:
        h, s, v = [q.astype(int) for q in cv2.split(cv2.cvtColor(im, cv2.COLOR_BGR2HSV))]; yy, xx = np.mgrid[:H, :W]; d = np.min([np.abs(im.astype(np.int16) - np.roll(PLATE, (a, b), (0, 1))).max(2) for a in (-3, -1, 0, 1, 3) for b in (-3, -1, 0, 1, 3)], 0) > 24; el = lambda j: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (j, j)); arm = int(k[1:]) >= 25
        hair = ((h < 13) | (h > 175)) & (s > 150) & (v > 60) & (v < 215) & (yy >= 850) & (yy < 1060) & (xx < 200); hair = cv2.dilate(cv2.morphologyEx(hair.astype(np.uint8), cv2.MORPH_OPEN, el(9)), el(15)) > 0; soft = ((h > 15) & (h < 32) & (s > 60) & (v > 200)) | ((h < 16) & (s < 150) & (v > 215))      # dress and arms
        wall = (((h > 118) & (h < 160)) | ((h > 14) & (h < 28) & (s > 70) & (v > 95) & (yy < 772) & ((xx < 140) | (xx > 330)))) & (yy < 861); d &= ~wall; m = (d & (yy < 861) & (yy > 545) & (xx < 415)) | (hair & ~soft & (yy < 1062)); m |= d & (xx > 306) & (xx < 412) & (yy > 765) & (yy < 872) & ~((yy > 850) & (xx < 340 - 38 * arm - 0)); nx = 226 - (0 if not arm else 15 if int(k[1:]) == 25 else 38); m &= ~((yy > 856) & (xx > nx - 52) & (xx < nx + 80 + 24 * (not arm)) & ((xx < nx - 3) | (xx > nx + 74))); a = np.zeros((H, W), np.uint8)
        if arm: a = cv2.dilate(cv2.morphologyEx((soft & (yy > 866) & (yy < 944) & (xx < 172)).astype(np.uint8), cv2.MORPH_CLOSE, el(15)), el(13)); a[:862] = 0; m &= a == 0
        m = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_CLOSE, el(5)); core = cv2.morphologyEx(m, cv2.MORPH_OPEN, el(15)); m &= np.where(yy < 775, cv2.dilate(core, el(3)), cv2.dilate(core, el(13))).astype(np.uint8) | ((xx > 306) & (yy > 774)).astype(np.uint8); cc, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); m = cv2.drawContours(np.zeros_like(m), [c for c in cc if cv2.contourArea(c) > 300], -1, 1, -1); m &= a == 0
        if arm: n, l = cv2.connectedComponents(m); m = (l == l[720, 220]).astype(np.uint8)      # the tail below the sleeve hangs still, the sleeve hides the join
        big = cv2.dilate(m, np.ones((9, 9), np.uint8)); y0, y1, x0, x1 = 520, 1100, 0, 460; z = cv2.inpaint(cv2.resize(im[y0:y1, x0:x1], None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA), cv2.resize(big[y0:y1, x0:x1], None, fx=.5, fy=.5, interpolation=cv2.INTER_NEAREST), 4, cv2.INPAINT_TELEA); z = cv2.resize(z, (x1 - x0, y1 - y0), interpolation=cv2.INTER_CUBIC); w = cv2.GaussianBlur(big[y0:y1, x0:x1].astype(np.float32), (3, 3), 0)[..., None]; u = im.copy(); u[y0:y1, x0:x1] = (im[y0:y1, x0:x1] * (1 - w) + z * w).astype(np.uint8); pl = (big > 0) & (yy < 856); u[pl] = PLATE[pl]; f = np.clip((436 - xx) / 24., 0, 1) * np.clip((yy - 548) / 6., 0, 1) * np.clip((848 - yy) / 14., 0, 1); f = f[540:850, :440, None]; u[540:850, :440] = (u[540:850, :440] * (1 - f) + PLATE[540:850, :440] * f).astype(np.uint8); neck(u, 226 - (0 if not arm else 15 if int(k[1:]) == 25 else 38), im)
        lay_[k] = cv2.GaussianBlur(m.astype(np.float32), (3, 3), 0), u, cv2.GaussianBlur(a.astype(np.float32), (3, 3), 0)[..., None]
    return lay_[k]
def turn_ruby(k, src, im, e):
    if e < .02: return im
    m, u, a = layer_ruby(k, src); M = cv2.getRotationMatrix2D((262 - (28 if int(k[1:]) >= 25 else 0), 858), 2.3 * e, 1.); M[1, 2] += 2. * e; w = cv2.warpAffine(m, M, (W, H), flags=cv2.INTER_LINEAR)[..., None]; o = u * (1 - w) + cv2.warpAffine(im, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE) * w; return (o * (1 - a) + src * a).astype(np.uint8)
EYES = dict(S1=((287, 668, 28, 20, 0), (378, 654, 27, 19, -18)), M1=((771, 667, 21, 19, 0), (846, 656, 24, 19, -8)), M2=((766, 670, 21, 19, 0), (841, 657, 23, 19, -8)), M20=((780, 665, 23, 21, 0), (853, 656, 23, 21, 0))); EYES['S4'] = EYES['S1']
def lids(im, k):
    im = im.copy(); c = (int(INK[2] * 255), int(INK[1] * 255), int(INK[0] * 255))
    for x, y, a, b, r in EYES[k]: sk = np.median(im[y - b - 9:y - b - 5, x - 5:x + 6].reshape(-1, 3), 0); cv2.ellipse(im, (x, y), (a, b), r, 0, 360, [int(v) for v in sk], -1, cv2.LINE_AA); cv2.ellipse(im, (x, y - 3), (a - 1, int(b * .72)), r, 8, 172, c, 5 if k[0] == 'S' else 3, cv2.LINE_AA)
    return im
def drop(im, x, y, s):
    """one drop of sweat, as in his picture 22"""
    Z = 8; n = int(s * 3) + 3; b = np.zeros((2 * n * Z, 2 * n * Z, 4), np.uint8); q = cairo.ImageSurface.create_for_data(b, cairo.FORMAT_ARGB32, 2 * n * Z, 2 * n * Z); c = cairo.Context(q); X, Y = int(x) - n, int(y) - n; c.scale(Z, Z); c.translate(x - X, y - Y); c.scale(s, s); c.move_to(0, -1.9); c.curve_to(.25, -1., 1., -.4, 1., .3); c.arc(0, .3, 1., 0, math.pi); c.curve_to(-1., -.4, -.25, -1., 0, -1.9); c.close_path(); c.set_source_rgb(.62, .86, .96); c.fill_preserve(); c.set_source_rgb(.23, .45, .62); c.set_line_width(.26); c.stroke(); c.arc(-.35, .25, .25, 0, 7); c.set_source_rgb(1, 1, 1); c.fill(); q.flush()
    b = cv2.resize(b, (2 * n, 2 * n), interpolation=cv2.INTER_AREA).astype(np.float32); z = im[Y:Y + 2 * n, X:X + 2 * n]; z[:] = np.clip(z * (1 - b[..., 3:] / 255) + b[..., :3], 0, 255).astype(np.uint8); return im
def sweat(im, u, s, side=1):
    """a drop runs down his temple (picture 20), u 0..1"""
    if not 0 < u < 1: return im
    return drop(im, 885 + 4 * min(1, u * 1.2) if side > 0 else 749 - 1 * u, (590 + 74 * u ** 1.4) if side > 0 else (622 + 34 * u ** 1.4), s * min(1., u / .12) * min(1., (1 - u) / .08))      # on the temples, never under the eyes: there it reads as tears
def glance(im):
    """the Client of picture 6 looks at us: his own irises, moved to the middle of his eyes"""
    o = im.copy()
    for dx in (0, 92):
        m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.int32([(674 + dx, 632), (722 + dx, 632), (724 + dx, 652), (720 + dx, 675), (700 + dx, 673), (678 + dx, 677), (673 + dx, 655)])], 255, cv2.LINE_AA); w = cv2.GaussianBlur(m, (3, 3), 0)[..., None] / 255.; o = (o * (1 - w) + np.array([250, 253, 255]) * w).astype(np.uint8); c = np.zeros((H, W), np.uint8); cv2.circle(c, (687 + dx, 658), 15, 255, -1, cv2.LINE_AA); M = np.float32([[1, 0, 12], [0, 1, -1]]); c = cv2.warpAffine(c, M, (W, H))[..., None] / 255. * (m[..., None] > 0); o = (o * (1 - c) + cv2.warpAffine(im, M, (W, H)) * c).astype(np.uint8)
    return o
GL = np.float32([(390, 1043), (397, 1038), (419, 1036), (441, 1038), (448, 1043), (448, 1062), (445, 1086), (434, 1101), (427, 1106), (427, 1146), (448, 1151), (448, 1161), (420, 1165), (391, 1161), (391, 1151), (413, 1146), (413, 1106), (402, 1100), (391, 1082)]); THINGS = [(GL, 0., 1.), (np.float32([(559, 1067), (597, 1062), (636, 1067), (636, 1147), (598, 1152), (559, 1147)]), .03, -.6), (GL + (359, 2), .05, -1.)]
def shake(im, t):
    """t after the kick: the glasses and the candle hop twice and land; nothing else moves"""
    if not 0 <= t < .55: return im
    o = im.copy()
    for P, d, s in THINGS:
        u = t - d; h = 21 * math.sin(math.pi * u / .22) if 0 < u < .22 else 7 * math.sin(math.pi * (u - .22) / .14) if .22 <= u < .36 else 0.
        if h < .3: continue
        x0, y0 = np.int32(P.min(0)) - 12; x1, y1 = np.int32(P.max(0)) + 12; m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.int32(P)], 255, cv2.LINE_AA); o[y0:y1, x0:x1] = cv2.inpaint(o[y0:y1, x0:x1], cv2.dilate(m, np.ones((5, 5), np.uint8))[y0:y1, x0:x1], 5, cv2.INPAINT_TELEA)
        M = cv2.getRotationMatrix2D((float(P[:, 0].mean()), float(P[:, 1].max())), s * h * .30, 1.); M[1, 2] -= h; a = cv2.warpAffine(m, M, (W, H))[..., None] / 255.; o = (o * (1 - a) + cv2.warpAffine(im, M, (W, H), flags=cv2.INTER_CUBIC) * a).astype(np.uint8)
    return o
# ---------------------------------------------------------------- 28 Dec, 21:02: the table reacts
def thump(im, t):
    """picture 18, t after the cut: her fist has just landed, her own glass is in the air and comes down (smaller than the kick)"""
    h = 15 * math.sin(math.pi * (t + .06) / .20) if t < .14 else 5 * math.sin(math.pi * (t - .14) / .11) if t < .25 else 0.
    if h < .3: return im
    P = GL; x0, y0 = np.int32(P.min(0)) - 12; x1, y1 = np.int32(P.max(0)) + 12; m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.int32(P)], 255, cv2.LINE_AA); o = im.copy(); o[y0:y1, x0:x1] = cv2.inpaint(o[y0:y1, x0:x1], cv2.dilate(m, np.ones((5, 5), np.uint8))[y0:y1, x0:x1], 5, cv2.INPAINT_TELEA)
    M = cv2.getRotationMatrix2D((419., 1163.), .2 * h, 1.); M[1, 2] -= h; a = cv2.warpAffine(m, M, (W, H))[..., None] / 255.; return (o * (1 - a) + cv2.warpAffine(im, M, (W, H), flags=cv2.INTER_CUBIC) * a).astype(np.uint8)
def wine(im, t, a):
    """the wine in Mike's glass trembles, a in pixels of the picture; only the liquid's surface moves, the glass stands"""
    x0, x1, y0, y1 = 753, 805, 1056, 1092; yy, xx = np.mgrid[y0:y1, x0:x1].astype(np.float32); side = np.clip(np.minimum(xx - x0, x1 - 1 - xx) / 5., 0, 1); fall = np.where(yy < 1071, np.clip((yy - y0) / 9., 0, 1), np.clip((y1 - yy) / 15., 0, 1)); d = a * side * fall * np.sin(2 * math.pi * (xx - x0) / 21.) * math.cos(2 * math.pi * 8.5 * t); o = im.copy(); o[y0:y1, x0:x1] = cv2.remap(im, xx, (yy + d).astype(np.float32), cv2.INTER_CUBIC); return o
