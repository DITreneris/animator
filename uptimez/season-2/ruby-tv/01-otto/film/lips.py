"""Talking mouths, drawn. Every sound has its own shape (lips, teeth, tongue), the times are the voice model's own (times.py), and the mouth travels from shape to shape. Replaces the squashed grin of moves.py.
Ruby's in her canon lips (measured on R01: 215 wide, corners at y 764), Otto's in his ink-line D."""
from moves import *
TIMES = json.load(open(VOX + 'times.json')); LAG = .07; LEAD = 1 / 30       # the model's lengths run .07 s behind the sound (read off the spectrogram); the lips lead by a frame
#        half width, bow, upper inner line, opening, lower lip, upper teeth, lower teeth, tongue, corners up
POSE = {'': (107, 17, 22, 33, 27, 60, 0, 0, 0), 'A': (92, 23, 8, 60, 21, 19, 0, 24, 2), 'Æ': (100, 21, 10, 55, 22, 21, 0, 20, 0), 'E': (101, 19, 14, 40, 24, 22, 0, 12, 0), 'I': (108, 18, 19, 31, 25, 60, 0, 0, 0),
        'O': (58, 27, 2, 54, 22, 9, 0, 14, 6), 'U': (44, 26, 4, 28, 24, 0, 0, 0, 7), 'R': (56, 24, 6, 27, 24, 14, 0, 0, 5), 'S': (90, 18, 15, 21, 24, 60, 0, 0, 1), 'J': (62, 25, 6, 30, 25, 60, 0, 0, 4),
        'L': (92, 20, 11, 41, 23, 17, 0, 31, 1), 'C': (90, 19, 13, 29, 24, 19, 0, 10, 1), 'F': (91, 20, 13, 17, 15, 60, 0, 0, 1), 'M': (93, 13, 9, 0, 19, 0, 0, 0, 1)}
SND = dict(zip("aæɐɑʌəɛeɪiɜɚoɔuʊwɹjpbmfvszʃʒlðθtdnŋkɡhɾ", ("A Æ A A A C E E E I R R O O U U U R I M M M F F S S J J L L L C C C C C C C C").split())); KEEP = set('MFUOJ')
def track(k):
    """[(start, code)]: marks folded into their sound; tʃ dʒ and the pairs the eye can't split joined; closures always kept."""
    P = []; hold = None
    for p, a, b in TIMES[k]:
        a, b = a - LAG, b - LAG
        if p == 'ˈ' or p == 'ˌ': hold = a; continue
        if p == 'ː':
            if P: P[-1][2] = b
            continue
        if p not in SND: hold = None; continue
        if hold is not None and SND[p] in 'AÆEIOURC': a = hold
        elif hold is not None and P: P[-1][2] = hold
        hold = None; P.append([a, SND[p], b])
    o = []
    for a, c, b in P:
        if o and c == o[-1][1]: o[-1][2] = b; continue
        if o and c == 'J' and o[-1][1] == 'C': o[-1][1], o[-1][2] = 'J', b; continue
        if o and a - o[-1][0] < .062:                        # under two frames: the one the eye reads wins
            if c == 'C' or (o[-1][1] in KEEP and c not in KEEP): o[-1][2] = b; a = o[-1][0] + .067; c = c if b - a > .03 and c != 'C' else None
            elif o[-1][1] in KEEP: a = o[-1][0] + .067
            else: o.pop() if len(o) > 1 and o[-1][1] == 'C' else None
        if c: o.append([a, c, b])
    return o
class Say:
    def __init__(s, k, start):
        a, sr = sf.read(VOX + '%s.wav' % k); s.k, s.a, s.sr, s.t0 = k, a, sr, start; s.end = start + len(a) / sr; h = sr // 100; e = np.array([np.sqrt((a[i:i + h] ** 2).mean()) for i in range(0, len(a) - h, h)]); s.e = np.convolve(e / e.max(), np.ones(7) / 7, 'same'); s.q = track(k); s.beats = [start + max(0, a - LAG) for p, a, b in TIMES[k] if p in 'ˈˌ']; s.last = min(max(0., s.q[-1][2]), max(s.q[-1][0] + .07, float(np.nonzero(e / e.max() > .09)[0][-1]) / 100 + .02))
    def loud(s, u): i = int(u * 100); return float(s.e[i]) if 0 <= i < len(s.e) else 0.
    def key(s, i):
        a, c, b = s.q[i]; p = np.array(POSE[c], float); m = (max(0, a), b); g = .80 + .32 * max(s.loud(m[0] + (m[1] - m[0]) * j / 4) for j in range(5)); p[3] *= g if c in 'AÆEOL' else 1; return p
    def pose(s, t, rest=''):
        """the mouth at film time t, or None when it rests."""
        u = t - s.t0 + LEAD
        if u < s.q[0][0] - .067 or u > s.last + .10: return None
        P = [(-9., np.array(POSE[rest], float))] + [(q[0], s.key(i)) for i, q in enumerate(s.q)] + [(s.last, np.array(POSE[rest], float))]; j = max(i for i, x in enumerate(P) if x[0] <= u + 1 / 30); a, p = P[j]; prev = P[max(0, j - 1)][1]; f = sm((u - a + 1 / 30) / (2.4 / 30)); f = .55 + .45 * f if j < len(P) - 1 else max(.35, f); return prev * (1 - f) + p * f
LINE_, LIPC, TEETH, DARK, TONG, SHINE = (.396, .078, .165), (.612, .157, .282), (.995, .98, .965), (.24, .05, .09), (.80, .33, .40), (.84, .62, .69)
def draw_ruby(c, p):
    """her mouth about its corners' middle, native size."""
    hw, uh, iu, op, lt, tt, tb, tg, lift = p; c.set_line_join(1); c.set_line_cap(1); y0 = lift; iw = hw - 9; yl = iu + op                       # yl: the lower lip's inner edge at the middle
    sx, yb = max(hw * .55, iw), yl + lt                                                                                                     # the lower lip starts just inside the corners
    def outer(): c.move_to(-hw, y0); c.curve_to(-hw * .62, -uh * .95, -hw * .24, -uh * 1.35, 0, -uh * .55); c.curve_to(hw * .24, -uh * 1.35, hw * .62, -uh * .95, hw, y0); c.line_to(sx - 2, y0 + 8); c.curve_to(sx * .86, y0 + (yb - y0) * .66, sx * .50, yb, 0, yb); c.curve_to(-sx * .50, yb, -sx * .86, y0 + (yb - y0) * .66, -sx + 2, y0 + 8); c.close_path()
    def hole(): z = 4 / 3.; c.move_to(-iw, y0 + 2); c.curve_to(-iw * .5, y0 + 2 + (iu - y0 - 2) * z, iw * .5, y0 + 2 + (iu - y0 - 2) * z, iw, y0 + 2); w = y0 + 2 + (yl - y0 - 2) * z; k = .62; c.curve_to(iw * k * 1.06, w, -iw * k * 1.06, w, -iw, y0 + 2); c.close_path()
    outer(); c.set_source_rgb(*LIPC); c.fill_preserve(); c.set_source_rgb(*LINE_); c.set_line_width(8); c.stroke()
    if op > 3:
        hole(); c.save(); c.clip(); c.set_source_rgb(*DARK); c.paint()
        if tg > 1: c.save(); c.translate(0, yl + 6); c.scale(iw * .60, tg + 6); c.arc(0, 0, 1, 0, 7); c.restore(); c.set_source_rgb(*TONG); c.fill()
        if tt > 1: d = iu + min(tt, op + 4); c.move_to(-iw - 4, y0 - 30); c.line_to(-iw - 4, y0 + 4); c.curve_to(-iw * .55, y0 + (d - y0) * 1.30, iw * .55, y0 + (d - y0) * 1.30, iw + 4, y0 + 4); c.line_to(iw + 4, y0 - 30); c.close_path(); c.set_source_rgb(*TEETH); c.fill()
        if tb > 0: c.move_to(-iw, y0 + 3); c.curve_to(-iw * .5, y0 + (iu + op * .5 - y0) * 1.33, iw * .5, y0 + (iu + op * .5 - y0) * 1.33, iw, y0 + 3); c.set_source_rgb(.60, .50, .50); c.set_line_width(4); c.stroke()      # clenched: the line between the two rows
        c.restore(); hole(); c.set_source_rgb(*LINE_); c.set_line_width(7); c.stroke()
    else: c.move_to(-hw + 6, y0); c.curve_to(-hw * .45, y0 + iu * 1.3, hw * .45, y0 + iu * 1.3, hw - 6, y0); c.set_source_rgb(*LINE_); c.set_line_width(9); c.stroke()
    y = yl + lt * .52; w = min(17, hw * .3); c.move_to(-9 - w + 4, y); c.line_to(-9 + w + 4, y); c.set_source_rgb(*SHINE); c.set_line_width(8); c.stroke()
def draw_otto(c, p):
    """his: a flat ink top line, a D below it, white rows of teeth. 133 half width, native to the film's Otto."""
    hw, uh, iu, op, lt, tt, tb, tg, lift = p; hw *= 1.21; h = min(114., max(0., op) * 1.75 + (18 if op > 3 else 0)); c.set_line_join(1); c.set_line_cap(1)
    if op < 3: c.move_to(-hw, 0); c.curve_to(-hw * .5, 34, hw * .5, 34, hw, 0); c.set_source_rgb(*INK); c.set_line_width(15); c.stroke(); return
    def D(): c.move_to(-hw, 0); c.line_to(hw, 0); c.curve_to(hw * .86, h * 1.02, hw * .42, h * 1.05, 0, h * 1.05); c.curve_to(-hw * .42, h * 1.05, -hw * .86, h * 1.02, -hw, 0); c.close_path()
    D(); c.save(); c.clip(); c.set_source_rgb(*DARK); c.paint(); c.save(); c.translate(0, h * 1.02); c.scale(hw * .5, h * .34); c.arc(0, 0, 1, 0, 7); c.restore(); c.set_source_rgb(*TONG); c.fill(); c.rectangle(-hw, 0, 2 * hw, h * .40); c.set_source_rgb(1, 1, 1); c.fill(); c.restore(); D(); c.set_source_rgb(*INK); c.set_line_width(14); c.stroke()
def put(im, mouth, p, draw=draw_ruby, k=1., at=None):
    """the drawn mouth goes, the skin stays, the new one is drawn there. mouth: moves.Mouth on the same picture."""
    x0, y0, x1, y1 = mouth.box
    if not hasattr(mouth, 'clean'):                                                   # the skin behind: her own skin colour carried across, no dark pulled in from the mic or the nose
        q = im[y0:y1, x0:x1, :3].astype(np.float32); m = cv2.dilate(mouth.m, np.ones((9, 9), np.uint8)); sk = np.median(q[2:10, 4:24].reshape(-1, 3), 0); ok = ((m == 0) & (np.abs(q - sk).max(2) < 24)).astype(np.float32)[..., None]; g = cv2.GaussianBlur(q * ok, (0, 0), 24) / np.maximum(cv2.GaussianBlur(ok, (0, 0), 24)[..., None], 1e-4); a = cv2.GaussianBlur(m, (5, 5), 0)[..., None] / 255.; mouth.bare = q * (1 - a) + g * a; mouth.clean = True
    cx, cy = at or (x0 + mouth.cx, y0 + mouth.top + 20 * k); o = im.copy(); o[y0:y1, x0:x1, :3] = np.clip(mouth.bare, 0, 255).astype(np.uint8)
    X0, X1, Y0, Y1 = int(cx - 170 * k), int(cx + 170 * k), int(cy - 70 * k), int(cy + 150 * k); b = np.zeros((Y1 - Y0, X1 - X0, 4), np.uint8); s = cairo.ImageSurface.create_for_data(b, cairo.FORMAT_ARGB32, X1 - X0, Y1 - Y0); c = cairo.Context(s); c.translate(cx - X0, cy - Y0); c.scale(k, k); draw(c, p); s.flush(); a = b[..., 3:] / 255.; o[Y0:Y1, X0:X1, :3] = (o[Y0:Y1, X0:X1, :3] * (1 - a) + b[..., :3]).clip(0, 255).astype(np.uint8); return o


# ---------------------------------------------------------------- acting on the stressed syllables
def hit(x):
    """one accent: a breath up before it, down on it, a soft swing out."""
    if x < -.12 or x > 1.2: return 0.
    return -.34 * math.sin(math.pi * (x + .12) / .12) if x < 0 else sm(x / .07) * math.exp(-6.5 * max(0, x - .07)) * math.cos(12 * max(0, x - .07))
def beats(line, t, d=0.): return sum(hit(t - d - b) for b in line.beats)
def swing(line, t, d=0.): return sum((1 if i % 2 else -1) * hit(t - d - b) for i, b in enumerate(line.beats))
