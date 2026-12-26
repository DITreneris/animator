"""Ruby TV 3-5, planning boards v1 (23 Dec 2026): The Debate, Now the Weather, Nothing. Finished art + code-drawn graphics.
    python3 ruby_tv_next_boards_v1.py <season-2 dir> <uptimez canon repo> <out dir>
No E02_CUT needed. Captions follow the `strap` row of docs/rules-bubbles.md: cream, a red bar, Inter bold 44, y <= 1440, x <= 940."""
import sys, os, math, cv2, cairo, numpy as np
from PIL import Image, ImageDraw, ImageFont
S2, CAN, OUT = map(os.path.abspath, sys.argv[1:4]); os.makedirs(OUT, exist_ok=True)
CH = S2 + "/characters/"; W, H = 1080, 1920
INK, RED, GOLD, CREAM, DARK = (.16, .11, .09), (.68, .06, .15), (.86, .72, .42), (.98, .93, .85), (.45, .04, .10)
FATHER = CAN + "/the-blueprint/rough_work/pic_hands/father_gemini/library_v1/father_library_%s.png"
FAULTS = []


def ink(im, fn):
    b = np.dstack([im, np.full(im.shape[:2], 255, np.uint8)]).copy(); s = cairo.ImageSurface.create_for_data(b, cairo.FORMAT_ARGB32, im.shape[1], im.shape[0]); fn(cairo.Context(s)); s.flush(); return b[..., :3].copy()


def text(c, t, x, y, z, col=(1, 1, 1), face="Lilita One", bold=False, line=0, mid=True):
    c.select_font_face(face, 0, 1 if bold else 0); c.set_font_size(z); e = c.text_extents(t); x0 = x - e.x_advance / 2 if mid else x
    c.move_to(x0, y); c.text_path(t)
    if line: c.set_source_rgb(*INK); c.set_line_width(line); c.set_line_join(1); c.stroke_preserve()
    c.set_source_rgb(*col); c.fill(); return e.x_advance


def box(c, x, y, w, h, col, lw=6):
    c.rectangle(x, y, w, h); c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(lw); c.stroke()


def head(im, crawl=None):
    """the show's band; the title sits under the apps' top bar (y 120)."""
    def f(c):
        c.rectangle(0, 0, W, 238); c.set_source_rgb(*RED); c.fill(); c.rectangle(0, 230, W, 8); c.set_source_rgb(*GOLD); c.fill()
        c.arc(110, 208, 40, math.pi, 0); c.close_path(); c.set_source_rgb(*GOLD); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
        for a in range(5):
            q = math.pi + math.pi * (a + .5) / 5; c.move_to(110 + 50 * math.cos(q), 208 + 50 * math.sin(q)); c.line_to(110 + 70 * math.cos(q), 208 + 70 * math.sin(q)); c.set_source_rgb(*GOLD); c.set_line_width(9); c.stroke()
        text(c, "GOOD MORNING, RUBY!", 560, 204, 66, CREAM, line=8)
    im = ink(im, f); return im


def live(im, x=40, y=262):
    return ink(im, lambda c: (box(c, x, y, 150, 62, (.83, .10, .14)), text(c, "LIVE", x + 75, y + 46, 42)))


def strap(im, who, s, y1=1430):
    """the show's caption strap: who = None for Ruby (the host is unnamed)."""
    rows = [r for r in s.split("|")]; rows[0] = (who + ": " if who else "") + rows[0]
    def f(c):
        c.select_font_face("Inter", 0, 1); c.set_font_size(44); w = max(c.text_extents(r).x_advance for r in rows) + 74; h = 34 + 56 * len(rows); x = 540 - w / 2; y = y1 - h
        if x + w > 940 or y1 > 1440: FAULTS.append((s, round(x + w)))
        c.rectangle(x, y, w, h); c.set_source_rgb(*CREAM); c.fill(); c.rectangle(x, y, 14, h); c.set_source_rgb(*RED); c.fill()
        for i, r in enumerate(rows): text(c, r, x + 40, y + 58 + 56 * i, 44, INK, "Inter", True, mid=False)
    return ink(im, f)


def put(im, r, k, cx, top, clip=None):
    r = cv2.resize(r, None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC if k > 1 else cv2.INTER_AREA); x, y = int(cx - r.shape[1] / 2), int(top); o = im.copy(); X0, Y0, X1, Y1 = clip or (0, 0, W, H)
    x0, y0, x1, y1 = max(x, X0), max(y, Y0), min(x + r.shape[1], X1), min(y + r.shape[0], Y1)
    if x1 <= x0 or y1 <= y0: return o
    q = r[y0 - y:y1 - y, x0 - x:x1 - x]; a = q[..., 3:] / 255.; o[y0:y1, x0:x1] = (o[y0:y1, x0:x1] * (1 - a) + q[..., :3] * a).astype(np.uint8); return o


def trim(r):
    ys, xs = np.nonzero(r[..., 3] > 40); return r[ys.min():ys.max() + 1, xs.min():xs.max() + 1]


def key(cell, tol=9, up=1, holes=False, only=False):
    """a sheet cell -> RGBA: flood from its border, the biggest body kept."""
    if up > 1: cell = cv2.resize(cell, None, fx=up, fy=up, interpolation=cv2.INTER_CUBIC)
    h, w = cell.shape[:2]; m = np.zeros((h + 2, w + 2), np.uint8); g = cell.copy()
    for p in [(x, 1) for x in range(2, w - 2, 9)] + [(x, y) for y in range(2, h - 2, 9) for x in (1, w - 2)]:
        if m[p[1] + 1, p[0] + 1] == 0: cv2.floodFill(g, m, p, 0, (tol,) * 3, (tol,) * 3, 4 | cv2.FLOODFILL_MASK_ONLY | cv2.FLOODFILL_FIXED_RANGE | (255 << 8))
    a = 255 - m[1:-1, 1:-1]; n, lab, st, _ = cv2.connectedComponentsWithStats((a > 0).astype(np.uint8)); keep = np.zeros_like(a)
    for i in range(1, n):
        if st[i, 4] > .004 * h * w and (not only or i == 1 + int(np.argmax(st[1:, 4]))): keep[lab == i] = 255
    if holes:
        q = (np.abs(cell.astype(int) - cell[3, 3].astype(int)).max(2) < 14).astype(np.uint8); n, lab, st, _ = cv2.connectedComponentsWithStats(q)
        for i in range(1, n):
            if st[i, 4] > .0006 * h * w: keep[lab == i] = 0
        keep = cv2.erode(keep, np.ones((3, 3), np.uint8))
    return trim(np.dstack([cell, cv2.GaussianBlur(keep, (3, 3), 0)]))


def cell(path, rows, cols, n, pad=8, up=1, only=False):
    im = cv2.imread(path); h, w = im.shape[0] / rows, im.shape[1] / cols; r, c = divmod(n - 1, cols); return key(im[int(r * h) + pad:int((r + 1) * h) - pad, int(c * w) + pad:int((c + 1) * w) - pad], up=up, only=only)


cain = lambda n: trim(cv2.imread(CH + "politician/%s.png" % n, -1))
father = lambda s, n, only=False: cell(FATHER % s, 4, 4, n, up=3, only=only)
STUDIO = cv2.imread(S2 + "/split/studio_downtime_C_v3.png")


def ruby(n, k=1.0, x=0, y=236):
    """her library frame under the band."""
    r = cv2.imread(CH + "ruby_library/ruby_%s.png" % n); o = cv2.warpAffine(r, np.float32([[k, 0, x], [0, k, y]]), (W, H), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE)
    if k < 1: m = np.zeros((H, W), bool); m[1390:1720, 552:] = True; o[m] = o[1372, 900]
    return live(head(o))


# ------------------------------------------------------------------------------------------------ 3 The Debate
BL, RD = (.20, .37, .72), (.80, .19, .20); BY0, BY1 = 262, 1276


def split(l=None, r=None, across=None, bar=True):
    """two pictures, one man. l / r = (sprite, cx, top, k) clipped to its box; across = drawn over the bar in both boxes."""
    im = np.zeros((H, W, 3), np.uint8); im[:] = (38, 15, 172)
    def f(c):
        for x, col in ((20, BL), (548, RD)):
            c.rectangle(x, BY0, 512, BY1 - BY0); c.set_source_rgb(*(q * .55 + .42 for q in col)); c.fill(); c.rectangle(x, 1010, 512, BY1 - 1010); c.set_source_rgb(*(q * .75 for q in col)); c.fill()
    im = ink(im, f)
    for q, cl in ((l, (20, BY0, 532, BY1)), (r, (548, BY0, 1060, BY1))):
        if q: im = put(im, q[0], q[3], q[1], q[2], cl)
    def g(c):
        for x, s, col in ((20, "BLUE CORNER", BL), (548, "RED CORNER", RD)):
            c.rectangle(x, BY0, 512, BY1 - BY0); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke(); box(c, x, BY1 - 84, 512, 84, col); text(c, s, x + 256, BY1 - 24, 56, line=7)
        if bar: box(c, 530, BY0 - 4, 20, BY1 - BY0 + 8, GOLD, 5)
    im = ink(im, g)
    if across: im = put(im, across[0], across[3], across[1], across[2], (20, BY0, 1060, BY1 - 84))      # he walks in front of the bar: no line over a face
    return head(im)


def record(im, n):
    """the record he is after (Suzan's news in Ruby TV 2): the counter ticks at every handshake."""
    return ink(im, lambda c: (box(c, 230, 1300, 620, 126, (.08, .08, .12)), text(c, "WORLD RECORD", 262, 1378, 38, (.98, .85, .5), mid=False), text(c, n, 700, 1388, 72, (.35, .95, .5))))


def debate():
    K = 1.32; T = 330
    fr = [(split(across=(cain("smile_R_01"), 520, T, K)), "1. 0:00 frame 0", "Blue candidate walks out of his own box..."),
          (split(r=(cain("turn_07"), 800, T, K)), "2. 0:01 the joke", "...and arrives red in the other. Same man."),
          (strap(ruby("R03"), None, "Good morning! Two candidates!"), "3. Ruby, LIVE", "Cue cards. She sees nothing odd."),
          (strap(split(l=(cain("turn_01"), 280, T, K)), None, "Will you fix the ceiling?|BLUE: Yes."), "4. Question, blue", "The red box is empty."),
          (strap(split(r=(cain("turn_08"), 800, T, K)), None, "Will you leave it?|RED: Yes."), "5. Question, red", "Now the blue box is empty."),
          (strap(split(l=(cain("smile_R_04"), 330, T, K), across=None), None, "Now shake hands!"), "6. The handshake", "Blue offers a hand. Nobody there."),
          (record(split(r=(cain("smile_L_04"), 760, T, K)), "9,999"), "7. The handshake, back", "Red offers it back. Each one counts: +1, +1."),
          (record(split(across=(cain("turn_04"), 540, T, K)), "10,000"), "8. Caught", "The record. Half blue, half red, one man."),
          (strap(ruby("R04"), None, "Finally! Both sides agree!"), "9. Ruby", "Result. She never notices."),
          (strap(split(across=(cain("turn_03"), 540, T, K)), "CAIN", "Yes."), "10. Loop", "He turns and walks on = frame 0.")]
    return fr


# ------------------------------------------------------------------------------------------------ 4 The Weather
sys.path.insert(0, os.path.join(S2, "..", "src")); import bld_set as BS
_s = BS.render("day"); BLD = np.ndarray((_s.get_height(), _s.get_width(), 4), np.uint8, _s.get_data())[..., :3].copy()
MAP = (528, 300, 404, 700)                                  # x y w h of the weather panel: left of the rail


def flo(f):
    """screen point of a floor's front face on the panel (0 = ground, 5 = the sixth)."""
    x, y = BS.P(8, 0, f * 4 + 2); return MAP[0] + (x * 2 - 165) * MAP[2] / 760., MAP[1] + (y * 2 - 100) * MAP[3] / 1317.


def sun(c, x, y, r=62):
    for i in range(12):
        a = i * math.pi / 6; c.move_to(x + r * 1.08 * math.cos(a), y + r * 1.08 * math.sin(a)); c.line_to(x + r * 1.45 * math.cos(a), y + r * 1.45 * math.sin(a)); c.set_source_rgb(*INK); c.set_line_width(20); c.stroke_preserve(); c.set_source_rgb(1, .78, .22); c.set_line_width(11); c.stroke()
    c.arc(x, y, r, 0, 7); c.set_source_rgb(1, .82, .30); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()


def cloud(c, x, y, k=1., col=(.93, .93, .95)):
    c.new_path()
    for dx, dy, r in ((-34, 6, 24), (-6, -10, 32), (28, 4, 25)): c.new_sub_path(); c.arc(x + dx * k, y + dy * k, r * k, 0, 7)
    c.set_source_rgb(*INK); c.set_line_width(11); c.stroke_preserve(); c.set_source_rgb(*col); c.fill()


def wmap(im, icons=(), s=None, stick=False):
    x, y, w, h = MAP; p = cv2.resize(BLD[100:1417, 165:925], (w, h), interpolation=cv2.INTER_AREA); im = im.copy(); im[y:y + h, x:x + w] = p
    def f(c):
        c.rectangle(x, y, w, h); c.set_source_rgb(*INK); c.set_line_width(12); c.stroke(); c.rectangle(x, y, w, h); c.set_source_rgb(*GOLD); c.set_line_width(5); c.stroke()
        cx, cy = flo(4); c.move_to(cx + 60, cy - 46); [c.line_to(cx + 60 + dx, cy - 46 + dy) for dx, dy in ((-14, 30), (6, 58), (-12, 92), (2, 120))]; c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()     # the crack starts at the 5th
        for i in icons:
            fx, fy = flo({"6": 5, "5": 4, "2": 1, "G": 0}[i])
            if i == "6": cloud(c, fx - 40, fy - 30, 1.15, (.45, .45, .48))
            if i == "5":
                cloud(c, fx - 60, fy - 14, .8)
                for q in range(5): c.arc(fx - 98 + q * 20, fy + 22 + (q % 2) * 14, 6, 0, 7); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(3); c.stroke()
            if i == "2":
                for q in range(6): c.arc(fx - 90 + q * 22, fy + (q % 3) * 10 - 8, 7, 0, 7); c.set_source_rgb(.86, .80, .68); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(3); c.stroke()
            if i == "G":
                cloud(c, fx - 60, fy - 22, .8, (.50, .50, .56)); c.move_to(fx - 58, fy - 2); [c.line_to(fx - 58 + a, fy - 2 + b) for a, b in ((-20, 34), (-4, 34), (-18, 66), (22, 22), (6, 22), (18, -2))]; c.close_path(); c.set_source_rgb(1, .82, .2); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
        if s:
            if stick: c.move_to(s[0], s[1] + 60); c.line_to(s[0] + 14, 1330); c.set_source_rgb(*INK); c.set_line_width(24); c.stroke_preserve(); c.set_source_rgb(.72, .52, .32); c.set_line_width(14); c.stroke()
            sun(c, *s)
    return ink(im, f)


def viewer(im, name):
    """a floor, as a viewer's own camera."""
    im = head(im); return ink(im, lambda c: (box(c, 40, 262, 470, 70, CREAM), text(c, name, 275, 314, 46, INK)))


def lump(im, x, y, r=34):
    def f(c):
        for dx, dy, q in ((0, 0, r), (r * 1.6, -r * 1.7, r * .5), (-r * 1.7, -r * 2.2, r * .42)):
            c.new_path(); [c.line_to(x + dx + q * m * math.cos(a), y + dy + q * m * math.sin(a)) for a, m in zip(np.linspace(0, 6.283, 8)[:-1], (1, .8, 1.05, .75, 1, .85, 1.1))]; c.close_path(); c.set_source_rgb(.95, .93, .89); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
    return ink(im, f)


def room(p, y=0):
    im = cv2.resize(cv2.imread(S2 + "/location-pack/" + p), (W, H), interpolation=cv2.INTER_AREA); return im


def weather():
    R = lambda n: ruby(n, .82, -118, 330)
    top = (MAP[0] + 215, 392)
    flat = room("politician-flat/flat_work_v1.png"); fl = flat.copy(); fl = put(fl, cain("turn_03"), 1.75, 540, 560); fl[1330:] = flat[1330:]
    pod = room("vale/gemini/30a_podcast_one.jpg"); v = cv2.imread(S2 + "/location-pack/vale/gemini/people/31b_vale_moves_A.jpg")[10:820, 1036:2036]; po = put(pod, key(v, 12, holes=True), 1.02, 560, 640); po[1445:] = pod[1445:]
    sur = room("dentist/gemini/27d2_surgery_empty.jpg"); ot = put(sur, cell(CH + "new_faces_library/bodies_v2/otto_09-16_A.jpg", 2, 4, 1, 12), 1.75, 560, 470)
    return [(wmap(R("R04"), (), top), "1. 0:00 frame 0", "The house across the street. Sun on the roof."),
            (wmap(R("R04"), (), (flo(2)[0] + 40, flo(2)[1])), "2. 0:01 the joke", "The sun slides down the floors. She smiles on."),
            (strap(wmap(R("R04")), None, "Now, the weather."), "3. No sun left", "It has dropped out of the picture."),
            (strap(wmap(R("R08"), ("6",)), None, "Sixth floor. Still smoking."), "4. 6th: UptimeZ", "A grey cloud on their windows."),
            (strap(wmap(R("R04"), ("6", "5")), None, "Fifth floor. White showers."), "5. 5th: the Cains", "Plaster, drawn as snow."),
            (strap(lump(viewer(fl, "5TH FLOOR"), 560, 520), "CAIN", "Yes."), "6. Viewer's camera", "A lump lands in the hair and is gone."),
            (strap(lump(viewer(po, "2ND FLOOR"), 760, 900, 26), None, "Second floor. Dusty."), "7. 2nd: Mr. Vale", "His brush, for once needed."),
            (strap(viewer(ot, "GROUND FLOOR"), None, "Ground floor.|Thunder at three."), "8. Ground: Dr. Otto", "Thumb up. Plants the film At Three."),
            (strap(wmap(R("R01"), ("6", "5", "2", "G")), None, "And in the studio?"), "9. The whole house", "Everything at once. The crack starts at the 5th."),
            (strap(wmap(R("R04"), (), (top[0] - 6, 470), True), None, "Always sunny."), "10. Loop", "The sun is pushed up on a broomstick.")]


# ------------------------------------------------------------------------------------------------ 5 Nothing.
def table(c, y=1130):
    c.rectangle(-10, y, 1100, 900); c.set_source_rgb(*DARK); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke(); c.rectangle(-10, y, 1100, 190); c.set_source_rgb(.60, .09, .15); c.fill_preserve(); c.set_source_rgb(*INK); c.stroke(); c.rectangle(-10, y + 190, 1100, 26); c.set_source_rgb(*GOLD); c.fill_preserve(); c.set_source_rgb(*INK); c.stroke()


def dome(c, x, y, k=1., price=None):
    c.save(); c.translate(x, y); c.scale(k, k); c.move_to(-92, 0); c.line_to(-92, -90); c.arc(0, -90, 92, math.pi, 0); c.line_to(92, 0); c.close_path(); c.set_source_rgba(.86, .95, 1, .45); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
    c.arc(0, -194, 14, 0, 7); c.set_source_rgb(*GOLD); c.fill_preserve(); c.set_source_rgb(*INK); c.stroke(); c.arc(-40, -100, 34, 3.3, 4.5); c.set_source_rgba(1, 1, 1, .9); c.set_line_width(9); c.stroke()
    box(c, -118, 0, 236, 30, (.55, .36, .22)); box(c, -70, 36, 140, 62, CREAM); text(c, "AI", 0, 84, 54, INK); c.restore()


def ticker(c, s, up=True, x=470, y=270, w=460):
    box(c, x, y, w, 118, (.08, .08, .12)); text(c, s, x + w / 2 - (34 if up else 0), y + 88, 86 if len(s) < 6 else 72, (.35, .95, .5) if up else (.8, .8, .8))
    if up: c.move_to(x + w - 74, y + 84); c.line_to(x + w - 48, y + 34); c.line_to(x + w - 22, y + 84); c.close_path(); c.set_source_rgb(.35, .95, .5); c.fill()


BG = cv2.GaussianBlur(cv2.resize(STUDIO[520:1220, 150:544], (W, H), interpolation=cv2.INTER_CUBIC), (0, 0), 6)


def solo(sheet, n, k=.93, top=430):
    return head(ink(put(BG, father(sheet, n), k, 540, top), table))


def coin(c, x, y, r=30):
    c.arc(x, y, r, 0, 7); c.set_source_rgb(1, .80, .25); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke(); c.arc(x, y, r * .6, 0, 7); c.set_line_width(3); c.stroke()


def pair(rn, n, thrown=None):
    im = ruby(rn, .82, -170, 330); im = put(im, father("C_personal", n, bool(thrown)), .74, 812, 535 if not thrown else 600)
    def f(c):
        table(c); dome(c, 540, 1290, .95)
        if thrown:
            c.set_dash([14, 16]); c.move_to(640, 900); c.curve_to(620, 790, 540, 780, *thrown); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke(); c.set_dash([]); coin(c, *thrown, 24)
    return live(ink(im, f))


def nothing():
    A = lambda s, *a: ink(s, lambda c: (dome(c, 862, 1290, .7), ticker(c, a[0], a[1])))
    return [(pair("R06", 15), "1. 0:00 frame 0", "Father flips a coin. Ruby shows the AI bagel."),
            (pair("R06", 15, (470, 856)), "2. 0:01 the joke", "The coin flies through the hole. Gone."),
            (strap(ruby("R04"), None, "What do you see in it?"), "3. Ruby", "Her open palm shows the empty glass dome."),
            (strap(A(solo("B_gestures", 7), "$1M", True), "DAD", "Nothing."), "4. First nothing", "True: the dome is empty. The price jumps."),
            (strap(ruby("R05"), None, "What could stop it?"), "5. Ruby", "She hears a visionary."),
            (strap(A(solo("B_gestures", 10), "$10M", True), "DAD", "Nothing."), "6. Second nothing", "The same word, now a boast."),
            (strap(ruby("R24"), None, "What did it cost you?"), "7. Ruby", "Palm on her heart: money."),
            (strap(A(solo("B_gestures", 15), "$100M", True), "DAD", "Nothing."), "8. Third nothing", "Whoever saw E02 knows whose cash it is."),
            (strap(ruby("R02"), None, "What do you give your son?"), "9. The turn", "Here the word would be a lie."),
            (strap(A(solo("B_gestures", 4), "$100M", False), "DAD", "Next question."), "10. Loop", "The price stops. Then the coin: frame 0.")]


def sheet(F, name, title, cols=5):
    f = lambda z, b=True: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf" % ("-Bold" if b else ""), z); w, h = 460, 818; rows = -(-len(F) // cols); G = Image.new("RGB", (cols * 486 + 26, rows * 926 + 96), "white"); d = ImageDraw.Draw(G); d.text((26, 24), title, font=f(38), fill=(20, 20, 20))
    for i, (im, a, b) in enumerate(F):
        cv2.imwrite(os.path.join(OUT, "%s_%02d.png" % (name, i + 1)), im); x, y = 26 + i % cols * 486, 92 + i // cols * 926; G.paste(Image.fromarray(cv2.resize(im, (w, h), interpolation=cv2.INTER_AREA)[..., ::-1]), (x, y)); d.text((x, y + h + 10), a, font=f(23), fill=(20, 20, 20)); d.text((x, y + h + 44), b, font=f(17, False), fill=(80, 80, 80))
    G.save(os.path.join(OUT, name + "_board_v1.png"))


if __name__ == "__main__":
    for fn, n, t in ((debate, "Ruby_TV_3_The_Debate", "Ruby TV 3: The Debate"), (weather, "Ruby_TV_4_The_Weather", "Ruby TV 4: Now, the Weather"), (nothing, "Ruby_TV_5_Nothing", "Ruby TV 5: Nothing.")):
        sheet(fn(), n, t)
    print("caption faults:", FAULTS or "none")
