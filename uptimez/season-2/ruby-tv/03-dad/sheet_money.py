"""The prop sheet: the tower's states, their silhouettes, and in the shot with Dad and Ruby (stand-in poses). python3 sheet_money.py <season-2> <uptimez repo> <work dir>"""
import os, sys
D0 = os.path.dirname(os.path.abspath(__file__)); S_, U_, W_ = sys.argv[1:4]; sys.path[:0] = [D0, S_ + '/runway/reusable/ruby-mic', S_ + '/ruby-tv/01-otto/film', S_ + '/split']
from film import *
import money_tower as MT, ruby_mic as RM
def _lion():
    """the club's own mark, taken from the money bag's code (props/bag_sheet_v3.py) without running that sheet."""
    src = open(S_ + '/props/bag_sheet_v3.py').read(); i = src.index('def lion_mark'); j = src.index('def lion_micro'); g = dict(math=math, GOLD=(.86, .66, .25), INK=INK, cairo=cairo); exec(src[i:j], g); return g['lion_mark']
LION = _lion()
VEL, VELD, WOODT, WOODK = (.545, .125, .15), (.36, .06, .09), (.24, .15, .10), (.15, .09, .065)
def booth(c):
    """Father's bench and table in the warm club (split/club_s2_v1's colours), the camera close: no TV, no lamp in the way."""
    c.rectangle(0, 0, W, H); c.set_source_rgb(.22, .065, .075); c.fill(); c.rectangle(24, 372, W - 48, 1040); c.set_source_rgb(*VEL); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(9); c.stroke()
    for x in range(24 + 172, W - 40, 172):
        c.move_to(x, 420); c.line_to(x, 1390); c.set_source_rgb(*VELD); c.set_line_width(8); c.stroke()
        for y in range(520, 1390, 190): c.arc(x, y, 11, 0, 7); c.set_source_rgb(*VELD); c.fill()
    c.save(); c.translate(196, 482); c.scale(3.7, 3.7); LION(c); c.restore(); text(c, "CLUB", 432, 522, 124, (.93, .74, .32), line=9)
    for w, a in ((60, .10), (32, .22), (11, .95)): c.move_to(290, 312); c.line_to(W - 70, 312); c.set_source_rgba(1, .20, .25, a); c.set_line_width(w); c.set_line_cap(1); c.stroke()
TY = 1392
def table(c):
    c.rectangle(-20, TY - 28, W + 40, 62); c.set_source_rgb(*WOODT); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(9); c.stroke(); c.rectangle(-20, TY + 38, W + 40, 700); c.set_source_rgb(*WOODK); c.fill(); c.rectangle(-20, TY + 38, W + 40, 9); c.set_source_rgb(.72, .55, .20); c.fill()
    front(c)
def front(c):
    """the table's front: three carved panels, the club's lion in dull brass on the middle one. Dim: the app's text lies over it."""
    for x in (-300, 60, 420, 780, 1140):
        X, w = x - 45, 330; y, h = TY + 92, 396
        for d, col, lw in ((0, (.105, .06, .042), 12), (9, (.225, .14, .098), 4), (26, (.105, .06, .042), 6)): c.rectangle(X + d, y + d, w - 2 * d, h - 2 * d); c.set_source_rgb(*col); c.set_line_width(lw); c.stroke()
    c.push_group(); c.translate(540, TY + 290); c.scale(3.1, 3.1); LION(c); c.pop_group_to_source(); c.paint_with_alpha(.42)
RIG = RM.Rig(); RK = .86; HD = 470 * RK; DS = HD / 950.01      # Father's hair-to-chin in his 2048 picture
G_ = D0 + '/gemini/'
def take(f, fix=None, dx=0):
    """a Gemini picture of him painted on dad_lay_note_work.png (2352 square, his picture 304 px in), keyed from magenta, on the shot's canvas."""
    a = cv2.imread(G_ + f); n = a.shape[0]
    if fix is not None: u = n / 1932; Y, X = slice(int(1040 * u), int(1178 * u)), slice(int(840 * u), int(1330 * u)); a[Y, X] = cv2.imread(G_ + fix)[Y, X]                    # the chin of the other take: one jaw in the whole film
    q = a.astype(int); m = ((q[..., 0] > 140) & (q[..., 2] > 140) & (q[..., 1] < 110) & (np.minimum(q[..., 0], q[..., 2]) - q[..., 1] > 70)).astype(np.uint8); al = cv2.GaussianBlur(cv2.erode((1 - m) * 255, np.ones((5, 5), np.uint8)), (3, 3), 0); s = DS * 2352 / n
    return cv2.warpAffine(np.dstack([a, al]), np.float32([[s, 0, 775 - 1324 * DS + dx], [0, s, TY - 20 - 2352 * DS]]), (W, H), flags=cv2.INTER_AREA)
def part(im, box, green=True, grow=17):
    """the hand (and its note) inside box (x0, y0, x1, y1) with its outline, as a layer of its own."""
    q = im.astype(int); m = (q[..., 2] > 150) & (q[..., 1] > 120)
    if green: m = m | ((q[..., 1] > q[..., 2] + 5) & (q[..., 1] > 70))
    w = np.zeros((H, W), np.uint8); w[box[1]:box[3], box[0]:box[2]] = 1; n, l, st, _ = cv2.connectedComponentsWithStats((m & (w > 0)).astype(np.uint8)); b = np.isin(l, [i for i in range(1, n) if st[i, 4] > 60]).astype(np.uint8); b = cv2.dilate(b, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (grow, grow))) * w; o = im.copy(); o[..., 3] = (o[..., 3] * cv2.GaussianBlur(b.astype(np.float32), (3, 3), 0)).astype(np.uint8); return o, b
LAY = take('dad_lay_note_take.jpg'); HAND, hb = part(LAY, (300, 850, 588, 1128)); BODY = LAY.copy(); BODY[..., 3] = BODY[..., 3] * (1 - hb)
ONE = take('dad_one_take.jpg', 'dad_lay_note_take.jpg', -170); OHAND, ob = part(ONE, (20, 1235, 350, 1372), green=False, grow=15); q = ONE.astype(int); ob = cv2.dilate(((q[..., 1] > q[..., 2] + 5) & (q[..., 1] > 60)).astype(np.uint8), np.ones((19, 19), np.uint8)); ob[:, 330:] = 0; ob[:1300] = 0; ONE[..., 3] = ONE[..., 3] * (1 - ob)      # its own note was cut by the picture's edge: ours lies there
def lift(t):
    """how far above its painted place the hand is: it lays the note on the tower (0-.5), rests there; the tower goes, the hand comes down and stays in the air with the note."""
    e = lambda a, b: (lambda q: q * q * (3 - 2 * q))(min(1, max(0, (t - a) / (b - a)))); return 108 - 84 * e(.12, .5) - 24 * e(.68, .84)
def eyes(c, dx, dy):
    """Father's eyes, the lids and lines of his own drawing; only the pupils go: (0, 0) down at his hands, as drawn."""
    for ex in (712.5, 840.5):
        c.new_path(); c.move_to(ex - 36, 776); c.curve_to(ex - 37, 806, ex - 18, 823, ex, 824); c.curve_to(ex + 18, 823, ex + 37, 806, ex + 36, 776); c.close_path(); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.save(); c.clip_preserve(); c.new_path(); c.arc(ex + dx, 810 + dy, 16.5, 0, 7); c.set_source_rgb(*INK); c.fill(); c.restore()
        c.new_path(); c.move_to(ex - 36, 776); c.curve_to(ex - 37, 806, ex - 18, 823, ex, 824); c.curve_to(ex + 18, 823, ex + 37, 806, ex + 36, 776); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke(); c.move_to(ex - 39, 776); c.line_to(ex + 39, 776); c.set_line_width(10.5); c.set_line_cap(1); c.stroke()
TOP, TX, TALK, BREAK = TY - 24, 478, .56, .66                                              # the arm leaves at .56, touches at .60, the tower gives way at .66
def mic_at(t): RIG.frame(.64 + t, np.zeros((H, W, 3), np.uint8), (783, 895), at=(-545, TY + 120), k=RK, talk=1.2, hold=3., gaze='camera', out=True); return -545 + RIG.mic[0] * RK, TY + 120 + (RIG.mic[1] - 1080) * RK
def push_at(t): X, Y = mic_at(t); return max(0, X + 34 - (TX - MT.NW / 2)), Y
PB, HB = push_at(BREAK); FALL = MT.Fall(TX, TOP, PB, HB)
def look(t):
    """Father: his hands; 1.10 the pile; 1.45-1.80 slowly up to Ruby. Nothing else moves."""
    e = lambda a, b: (lambda q: q * q * (3 - 2 * q))(min(1, max(0, (t - a) / (b - a)))); return -13 * e(1.02, 1.12) - 5 * e(1.45, 1.8), 1 - 13 * e(1.45, 1.8)
def shot(t):
    im = over_(np.zeros((H, W, 3), np.uint8), cairo_layer(booth)); im = over_(im, BODY if t <= BREAK else LAY); d = lift(t)
    if t <= BREAK or d > .5: im = over_(im if t <= BREAK else over_(over_(np.zeros((H, W, 3), np.uint8), cairo_layer(booth)), BODY), cv2.warpAffine(HAND, np.float32([[1, 0, -8 * d / 108], [0, 1, -d]]), (W, H)))
    if t > 1.02: im = over_(im, cairo_layer(lambda c: eyes(c, *look(t))))
    im = over_(im, cairo_layer(table)); p, hy = push_at(t)
    im = over_(im, cairo_layer(lambda c: MT.tower(c, TX, TOP) if p <= 0 else MT.slip(c, TX, TOP, p, hy) if t <= BREAK else FALL.draw(c, t - BREAK)))
    im = RIG.frame(.64 + t, im, (783, 895), at=(-545, TY + 120), k=RK, talk=1.2, hold=3., gaze='camera'); print(t, 'push', round(p), 'at', round(hy), 'short', round(float(RIG.short)))
    im = over_(im, cairo_layer(lambda c: (c.rectangle(0, TY - 40, 352, 900), c.clip(), table(c))))
    if t > BREAK: im = over_(im, cairo_layer(lambda c: FALL.draw(c, t - BREAK, over=True)))
    return live_(im)
def one():
    """5.2 s: his own shot. He lays one note on the empty table and looks at Ruby (she is off to the left)."""
    im = over_(np.zeros((H, W, 3), np.uint8), cairo_layer(booth)); im = over_(im, ONE); im = over_(im, cairo_layer(table)); im = over_(im, cairo_layer(lambda c: MT.note(c, 214, TY - 10, -.03, 1.12, .5)))
    return live_(over_(im, cv2.warpAffine(OHAND, np.float32([[1, 0, 0], [0, 1, 8]]), (W, H))))
if __name__ == '__main__':
    TT = (0., .50, .62, .66, .78, 1.0, 1.8); F = [shot(t) for t in TT] + [one()]; R = []
    for t, f in zip(TT + (5.2,), F): cv2.imwrite(W_ + '/dad_%.2f.png' % t, f); g = cv2.resize(f[230:1530], (540, 650), interpolation=cv2.INTER_AREA); cv2.putText(g, '%.2f s' % t, (380, 632), 0, 1., (235, 235, 235), 3, cv2.LINE_AA); R.append(cv2.copyMakeBorder(g, 6, 6, 6, 6, cv2.BORDER_CONSTANT, value=(240,) * 3))
    cv2.imwrite(W_ + '/dad_money_strip.png', np.vstack([np.hstack(R[:4]), np.hstack(R[4:])]))
