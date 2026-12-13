"""Comfort Zone V9 - the master scene (12 Dec, Tomas "visi a": photo loop without the TV room; the lightning knocks the medal
down, it rolls along the floor to the robot's slipper; one clean file, gates G1-G5). v1-v8 stay untouched and are not imported.

ONE scene in ONE coordinate system (screen px of the wide shot, 1080x1920; the camera only zooms and pans through it).
Every prop is a row in PROPS: anchor (its contact point on its parent), parent, z, states. Nothing is placed per shot.
The set is built 1.25x bigger than v3's and stacked upwards, so in the wide the cast is ~590 px tall (v8: ~430), the sign is
whole above his head, and the rug's label is whole inside the safe zone (text x 60-960, y 210-1600).

Depth lanes on the floor: BACK (lamp, sign post), MID (sofa, the cast), FRONT (slippers, the medal's roll).

  python3 scene_v9.py g1   -> cz9_g1_set.png (the static set, no people), cz9_g1_marks.png (anchors, marks, safe zone)"""
import os, sys, math, cairo
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', 'every-failure'))
import frame0 as F                                                       # the series kit and title bar (every-failure's, untouched)
from frame0 import W, H, INK, hx, ell, fs, rr, txt

GL = 1500                                                                # the floor line of the MID lane
BACK, MID, FRONT = GL - 16, GL, GL + 26
LINE_X = 734                                                             # where the zone ends on the floor (the dashed circle's right end)
RUG = (350, GL + 12, 362, 92)                                            # centre, rx, ry
SOFA = (110, 510)                                                        # x0, x1
SEAT_Y = GL - 160                                                        # the top of the seat cushion
LAMP_X, LAMP_H = 496, 745                                                # behind the sofa's right arm, tall: the shade hangs above every head (G2: at 590 it met his hair and Eva's phone)
SIGN = (828, 540, 232, 150)                                              # (Tomas 12 Dec, the leap) 80 px higher again: he leaps under the medal, which hangs over his path                                              # (G1 audit) 40 px higher: the medal hangs 70 px clear of his hair                                              # centre x, y, plate w, h; the post at its right end
POST_X = SIGN[0] + SIGN[2] / 2 + 14
HOOK = (SIGN[0] - SIGN[2] / 2 + 22, SIGN[1] + SIGN[3] / 2 + 13)          # under the plate's left end: the prize hangs over the line
MEDAL_K = .874                                                           # (G4 polish, Tomas 12 Dec) +12 % everywhere: one size on the hook, in the air, in the hand, on the chest
CHALK, WARM = (1, .97, .88), hx('ffbf66')

# where the cast will stand (G2); no one is drawn in G1
HS, AS, CS = .797, .877, .775                                            # Hoody / Eva, MY AI (0.6 of his height), the cat: v3's rigs x 1.25
A_X, B_X = 615, 825                                                      # Hoody inside the zone (in his slippers) and outside it (B: 135 px left of the Shorts buttons)
RX = 392                                                                 # the robot's seat: the right cushion, the cup's arm in reach
MARKS = dict(hoody_in=(A_X, MID), hoody_out=(B_X, MID), eva_behind_sofa=(132, BACK), robot_start=(250, FRONT), robot_slippers=(A_X, MID), robot_seat=(RX, SEAT_Y), cat=(392, SEAT_Y))
ROLL = [(HOOK[0], FRONT + 4), (430, FRONT + 4)]                          # the medal's path on the floor: from under the hook to the slipper at the sofa

# ---------------------------------------------------------------- props (each draws at its anchor)
def void(c):
    g = cairo.LinearGradient(0, 300, 0, H); g.add_color_stop_rgb(0, *hx('101c40')); g.add_color_stop_rgb(.5, *hx('0b1330')); g.add_color_stop_rgb(1, *hx('050816'))
    c.rectangle(-400, -400, W + 800, H + 800); c.set_source(g); c.fill()
    g = cairo.LinearGradient(0, GL - 90, 0, GL + 420); g.add_color_stop_rgba(0, .2, .32, .62, 0); g.add_color_stop_rgba(.14, .2, .32, .62, .35)
    g.add_color_stop_rgba(.2, .05, .08, .2, .9); g.add_color_stop_rgba(1, .02, .03, .09, 1)
    c.rectangle(-400, GL - 90, W + 800, 900); c.set_source(g); c.fill()                              # a cold horizon, the floor of the void
    import random; r = random.Random(4)
    for _ in range(40): x, y = r.uniform(620, 1080), r.uniform(380, GL - 110); ell(c, x, y, 3, 3); c.set_source_rgba(.75, .85, 1, r.uniform(.15, .45)); c.fill()

def glow(c, k=1.0):
    g = cairo.RadialGradient(LAMP_X, GL - 560, 40, LAMP_X - 150, GL - 260, 470)   # (G1 audit) a tighter pool: the lamp lights the island, not the void
    g.add_color_stop_rgba(0, 1, .78, .42, .6 * k); g.add_color_stop_rgba(.55, 1, .66, .3, .24 * k); g.add_color_stop_rgba(1, 1, .6, .25, 0)
    c.rectangle(-400, -400, W + 800, H + 800); c.set_source(g); c.fill()

def rug(c):
    cx, cy, rx, ry = RUG
    c.save(); c.translate(cx, cy); c.scale(1, ry / float(rx))
    c.arc(0, 0, rx + 52, 0, 2 * math.pi); c.set_source_rgba(1, .7, .35, .25); c.fill()                 # light spilling past the rug
    c.arc(0, 0, rx, 0, 2 * math.pi); c.set_source_rgb(*hx('c9603f')); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(10); c.stroke()
    c.arc(0, 0, rx - 40, 0, 2 * math.pi); c.set_source_rgb(*hx('e9a15a')); c.fill()
    c.arc(0, 0, rx - 140, 0, 2 * math.pi); c.set_source_rgb(*hx('f2c27a')); c.fill()
    c.restore()

def zone_line(c):
    cx, cy, rx, ry = RUG
    c.save(); c.translate(cx, cy); c.scale(1, ry / float(rx)); c.arc(0, 0, rx + 22, 0, 2 * math.pi); c.restore()
    c.set_source_rgb(*CHALK); c.set_line_width(8); c.set_dash([30, 20]); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); c.set_dash([])

def label(c):
    b = txt(c, 'COMFORT ZONE', RUG[0], GL + 64, 56, CHALK, lw=6); return (RUG[0] - 210, GL + 34, RUG[0] + 210, GL + 94)

def arrow(c):
    tx, ty = B_X, FRONT + 34                                              # (G1 audit) it points at his mark outside, not at the post; the line's own dash
    c.move_to(LINE_X - 50, FRONT + 74); c.curve_to(LINE_X + 20, FRONT + 96, tx + 30, FRONT + 100, tx + 6, ty + 10)
    c.set_source_rgba(*CHALK, .6);                                        # (G4 polish) quieter for the whole film: it must not compete with the cast
    c.set_line_width(8); c.set_dash([30, 20]); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); c.set_dash([])
    c.move_to(tx - 24, ty + 22); c.line_to(tx, ty); c.line_to(tx + 28, ty + 20); c.stroke()

def shadow(c, x, y, w, a=.3):
    ell(c, x, y + 4, w, max(8, w * .2)); c.set_source_rgba(0, 0, .04, a); c.fill()

def lamp(c, on=1.0):
    x = LAMP_X; shadow(c, x, BACK, 56)
    T = LAMP_H
    c.rectangle(x - 6, BACK - T + 90, 12, T - 96); c.set_source_rgb(*INK); c.fill(); ell(c, x, BACK - 6, 54, 14); fs(c, hx('3a2a22'), 7)
    c.move_to(x - 54, BACK - T); c.line_to(x + 54, BACK - T); c.line_to(x + 86, BACK - T + 122); c.line_to(x - 86, BACK - T + 122); c.close_path()
    fs(c, tuple(.75 * a + .25 for a in hx('ffd98a')), 8)
    g = cairo.RadialGradient(x, BACK - T + 90, 12, x, BACK - T + 90, 170); g.add_color_stop_rgba(0, 1, .9, .6, .55 * on); g.add_color_stop_rgba(1, 1, .8, .4, 0)
    ell(c, x, BACK - T + 90, 170, 170); c.set_source(g); c.fill()

def sofa(c):
    x0, x1 = SOFA; w = x1 - x0; top = GL - 310
    shadow(c, (x0 + x1) / 2, GL, w * .56, .28)
    for xx in (x0 + 26, x1 - 46): c.rectangle(xx, GL - 44, 20, 42); c.set_source_rgb(*INK); c.fill()  # the legs touch the floor
    rr(c, x0, top, w, 236, 56); fs(c, hx('7f9b6e'), 9)                                               # the back
    rr(c, x0 + 22, SEAT_Y, w - 44, 114, 36); fs(c, hx('93b081'), 9)                                  # the seat
    c.move_to(x0 + w / 2, SEAT_Y + 8); c.line_to(x0 + w / 2, GL - 54); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
    for xx in (x0 - 20, x1 - 62): rr(c, xx, GL - 236, 82, 194, 36); fs(c, hx('6c8a5c'), 9)            # the arms

def plaid(c, cx, cy, w=186, h=118, rot=.04):
    c.save(); c.translate(cx, cy); c.rotate(rot); c.translate(-w / 2, -h / 2); rr(c, 0, 0, w, h, 20); fs(c, hx('c23b33'), 8)
    c.save(); rr(c, 0, 0, w, h, 20); c.clip()
    for k in range(1, int(w / 36) + 1): c.rectangle(k * 36 - 5, 0, 10, h)
    for k in range(1, 4): c.rectangle(0, k * h / 4 - 4, w, 8)
    c.set_source_rgba(1, .92, .8, .55); c.fill(); c.restore(); c.restore()

def cup(c, x, y, steam=True):
    c.save(); c.translate(x, y); c.scale(1.25, 1.25)
    rr(c, -16, -32, 32, 32, 8); fs(c, hx('f4efe6'), 6); c.arc(18, -16, 9, -1.2, 1.2); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
    if steam:
        for k in (-1, 1): c.move_to(k * 6, -40); c.curve_to(k * 6 - 6, -52, k * 6 + 6, -60, k * 6, -72); c.set_source_rgba(1, 1, 1, .7); c.set_line_width(4); c.stroke()
    c.restore()

# HIS SLIPPERS (Tomas 12 Dec, prop sheet: B, white bunny slippers; peach on the orange rug read 4/10 on a phone, four cold reads missed them).
# One design everywhere (on the floor, on his feet, on the robot's): white, pink inside, two eyes and a pink nose on each, two ears
# leaning forward (15 % shorter than the sheet: they read as antennae). EAR['flop'] bends the ears for a moment when a foot drops in.
ENVS = {}                                                                # opt-in (V9 motion): sway (the medal on its hook), chase (the sign's bulbs), lamp_off; empty = stills as before
BUNNY_K = 1.25                                                          # 25 % bigger than the old pair (the two stay apart on the rug)
EAR = {'flop': 0.0}
def bunny(c):
    """One bunny slipper in its own units: toe to +x, the sole on y = 10."""
    W_, P_ = hx('fbfbfb'), hx('f4a7b9')
    c.translate(12, 0)                                                   # the foot (the origin) sits in the opening, not on the heel: the two heels part (Tomas: two slippers, not one prop)
    for ex, r in ((12, -.12), (23, .26)):                               # the ears, behind the body
        c.save(); c.translate(ex, -14); c.rotate(r + .28 + EAR['flop']); ell(c, 0, -18.5, 6.5, 18.5); fs(c, W_, 4); ell(c, 0, -17, 3.2, 12.5); c.set_source_rgb(*P_); c.fill(); c.restore()
    c.move_to(-30, 8); c.curve_to(-32, -16, -4, -24, 14, -16); c.curve_to(34, -10, 46, -2, 44, 10); c.line_to(-30, 10); c.close_path(); fs(c, W_, 5)
    ell(c, -17, -12, 10, 5); c.set_source_rgb(*P_); c.fill()                                   # the opening: the foot goes in here
    for ex in (25, 34): ell(c, ex, -5, 3.2, 3.8); c.set_source_rgb(*INK); c.fill(); ell(c, ex + .8, -6.3, 1, 1); c.set_source_rgb(1, 1, 1); c.fill()
    ell(c, 41, 1, 3.6, 2.8); c.set_source_rgb(*P_); c.fill()                                    # the nose, on the toe
def slipper(c, x, y, q=1, s=.96):                                        # (was .877) the size they have on his feet (HS*1.2) and on the robot's (AS*1.1)
    shadow(c, x + q * 6, y + 8, 40 * s * BUNNY_K, .3)
    c.save(); c.translate(x, y); c.scale(q * s * BUNNY_K, s * BUNNY_K); bunny(c); c.restore()

def sign(c, glint=0.0, jerk=0.0, spark=False):
    """jerk: the plate kicked about its brackets (radians; + lifts the hook's end) when the lightning hits its right corner."""
    x, y, w, h = SIGN
    shadow(c, POST_X, BACK, 44, .4)
    c.rectangle(POST_X - 9, y - h / 2 - 30, 18, BACK - (y - h / 2 - 30)); c.set_source_rgb(*hx('3f5fae')); c.fill()      # the post: to the floor, right of the plate
    c.rectangle(POST_X - 9, y - h / 2 - 30, 6, BACK - (y - h / 2 - 30)); c.set_source_rgb(*hx('7fa4e8')); c.fill()
    ell(c, POST_X, BACK, 40, 10); c.set_source_rgb(*hx('3f5fae')); c.fill()
    for yy in (y - 40, y + 40): c.rectangle(x + w / 2, yy - 6, 16, 12); c.set_source_rgb(*hx('3f5fae')); c.fill()        # two brackets hold the plate
    c.save(); c.translate(x + w / 2 + 8, y); c.rotate(jerk); c.translate(-(x + w / 2 + 8), -y)
    g = cairo.RadialGradient(x, y, 44, x, y, 212); g.add_color_stop_rgba(0, .55, .8, 1, .35); g.add_color_stop_rgba(1, .4, .6, 1, 0); ell(c, x, y, 212, 187); c.set_source(g); c.fill()
    rr(c, x - w / 2 - 13, y - h / 2 - 13, w + 26, h + 26, 32); fs(c, hx('bfe0ff'), 8)
    rr(c, x - w / 2, y - h / 2, w, h, 22); fs(c, hx('14224a'), 5)
    for i in range(9):
        for j, yy in enumerate((y - h / 2 - 6, y + h / 2 + 6)):
            on = ENVS.get('chase') is None or (i + j + ENVS['chase']) % 3 == 0
            ell(c, x - w / 2 + 9 + i * (w - 18) / 8, yy, 5.5 if on else 4.5, 5.5 if on else 4.5); c.set_source_rgb(*((1, 1, 1) if on else (.45, .6, .85))); c.fill()
    txt(c, 'WHERE THE', x, y - 44, 26, hx('bfe0ff'), lw=0); txt(c, 'MAGIC', x, y + 2, 64, hx('ffe27a'), lw=0); txt(c, 'HAPPENS', x, y + 50, 28, hx('bfe0ff'), lw=0)
    c.move_to(HOOK[0], HOOK[1]); c.line_to(HOOK[0], HOOK[1] + 20); c.set_source_rgb(*hx('bfe0ff')); c.set_line_width(6); c.stroke()   # the hook
    if spark:
        for a in range(8):
            t = a * math.pi / 4 + .3; r0, r1 = 12, 34 if a % 2 else 24
            c.move_to(HOOK[0] + r0 * math.cos(t), HOOK[1] + 22 + r0 * math.sin(t)); c.line_to(HOOK[0] + r1 * math.cos(t), HOOK[1] + 22 + r1 * math.sin(t))
            c.set_source_rgb(1, .95, .55); c.set_line_width(5); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    c.restore()
    return (x - w / 2 - 13, y - h / 2 - 13, x + w / 2 + 13, y + h / 2 + 13)

def medal(c, x, y, k=MEDAL_K, ribbon=True, rot=0.0):
    """The gold "1". Anchor = the ribbon's top (hung) - the disc's centre is 74k below it."""
    c.save(); c.translate(x, y); c.rotate(rot)
    if ribbon:
        for q, col in ((-1, '33bfff'), (1, 'd63a32')):
            c.move_to(q * 4, -6 * k); c.line_to(q * 30 * k, 54 * k); c.line_to(q * 12 * k, 60 * k); c.line_to(-q * 6, 0); c.close_path(); fs(c, hx(col), 4)
    ell(c, 0, 94 * k, 44 * k, 44 * k); fs(c, F.GOLD, 6); ell(c, 0, 94 * k, 30 * k, 30 * k); c.set_source_rgb(*hx('ffe27a')); c.fill()
    txt(c, '1', 0, 96 * k, 44 * k, hx('a8780f'), lw=0); c.restore()

def medal_free(c, cx, cy, spin=0.0, trail=-math.pi / 2, limp=1.0, k=MEDAL_K):
    """The medal off its hook (G1 audit, P1): the disc at its centre, turned by `spin`; the ribbon is cloth - two limp strips that
    trail from the disc's edge in direction `trail` (up while it falls, behind it on the floor while it rolls, flat when it rests)."""
    r = 44 * k; ax, ay = cx + r * .9 * math.cos(trail), cy + r * .9 * math.sin(trail)
    px, py = -math.sin(trail), math.cos(trail)
    for q, col in ((-1, '33bfff'), (1, 'd63a32')):
        ex, ey = ax + 70 * k * math.cos(trail) + q * 16 * k * px, ay + 70 * k * math.sin(trail) + q * 16 * k * py + 10 * limp * k
        mx, my = (ax + ex) / 2 + q * 14 * limp * k * px, (ay + ey) / 2 + q * 14 * limp * k * py + 12 * limp * k
        c.move_to(ax, ay); c.curve_to(mx, my, mx, my, ex, ey); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.set_source_rgb(*INK); c.set_line_width(22 * k); c.stroke_preserve(); c.set_source_rgb(*hx(col)); c.set_line_width(13 * k); c.stroke()
    c.save(); c.translate(cx, cy); c.rotate(spin)
    ell(c, 0, 0, r, r); fs(c, F.GOLD, 6); ell(c, 0, 0, 30 * k, 30 * k); c.set_source_rgb(*hx('ffe27a')); c.fill(); txt(c, '1', 0, 2 * k, 44 * k, hx('a8780f'), lw=0)
    c.restore()

def cloud(c, x, y, rain=1.0, seed=3, t=0):
    """keys_v1's cloud, unchanged (1.25x)."""
    import random
    for bx, by, r in ((-70, 10, 46), (-20, -14, 60), (40, -6, 54), (86, 14, 40), (0, 24, 50)): ell(c, x + bx * 1.25, y + by * 1.25, r * 1.25, r); c.set_source_rgb(*hx('2a3354')); c.fill()
    for bx, by, r in ((-70, 10, 46), (-20, -14, 60), (40, -6, 54), (86, 14, 40)): ell(c, x + bx * 1.25, y + by * 1.25 - 10, r, r * .62); c.set_source_rgb(*hx('3b4670')); c.fill()
    r_ = random.Random(seed)
    for _ in range(int(30 * rain)):
        rx, ry = x + r_.uniform(-130, 130), y + 60 + (r_.uniform(0, 760) + t * 34) % 760     # t (frames, V9 motion): the drops fall; t=0 draws as before
        c.move_to(rx, ry); c.line_to(rx - 7, ry + 30); c.set_source_rgba(.7, .85, 1, .8); c.set_line_width(4); c.stroke()

def bolt(c, x0, y0, x1, y1, seed=2):
    """keys_v1's lightning, unchanged."""
    import random; r_ = random.Random(seed); pts = [(x0, y0)]
    for k in range(1, 7): t = k / 7.; pts.append((x0 + (x1 - x0) * t + r_.uniform(-34, 34), y0 + (y1 - y0) * t))
    pts.append((x1, y1))
    for w_, col in ((26, (1, 1, .7, .35)), (12, (1, 1, .85, 1)), (5, (1, 1, 1, 1))):
        c.move_to(*pts[0]); [c.line_to(*p_) for p_ in pts[1:]]; c.set_source_rgba(*col); c.set_line_width(w_); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()

# ---------------------------------------------------------------- the registry: one row per prop
#        name        anchor (contact point)            parent            z   states through the film
PROPS = [('void',     (0, 0),                           'world',          0, 'fixed'),
         ('sign',     (POST_X, BACK),                   'floor BACK',     1, 'fixed; top struck by the lightning'),
         ('medal',    (HOOK[0], HOOK[1] + 20),          'sign hook',      2, 'on hook > falls > rolls on FRONT > at slipper > robot hand > robot chest'),
         ('arrow',    (LINE_X + 40, FRONT + 26),        'floor',          3, 'fixed'),
         ('rug',      (RUG[0], RUG[1]),                 'floor',          4, 'fixed'),
         ('label',    (RUG[0], GL + 64),                'rug',            5, 'fixed'),
         ('line',     (LINE_X, GL + 12),                'floor',          6, 'fixed'),
         ('lamp',     (LAMP_X, BACK),                   'floor BACK',     7, 'fixed'),
         ('sofa',     ((SOFA[0] + SOFA[1]) / 2, MID),   'floor MID',      8, 'fixed'),
         ('plaid',    (SOFA[1] - 150, GL - 262),        'sofa back',      9, 'on the back > on the robot lap'),
         ('cup',      (SOFA[0] + 21, GL - 236),         'sofa left arm',  10, 'fixed (G2: on the right arm his elbow covered it; nobody takes it)'),
         ('slipperL', (A_X - 52 * HS, MID - 10 * HS),   'floor at mark A', 11, 'on Hoody > left where he stood > on the robot'),   # exactly where the rig puts his feet at A:
         ('slipperR', (A_X + 58 * HS, MID - 10 * HS),   'floor at mark A', 11, 'on Hoody > left where he stood > on the robot')]   # the right toe ends 17 px inside the rug's edge
A = {n: a for n, a, *_ in PROPS}

def scene(c, state=None):
    """The static set. state: overrides for the moving props (medal=None hides it, etc.)."""
    st = dict(medal='hook', plaid='back', cup='arm', slippers='line'); st.update(state or {})
    void(c); B = {}
    B['sign'] = sign(c)
    if st['medal'] == 'hook': medal(c, *A['medal'])
    arrow(c); glow(c); rug(c); B['label'] = label(c); zone_line(c)
    lamp(c); sofa(c)
    if st['plaid'] == 'back': plaid(c, *A['plaid'])
    if st['cup'] == 'arm': cup(c, *A['cup'])
    if st['slippers'] == 'line': slipper(c, *A['slipperL'], q=-1); slipper(c, *A['slipperR'])
    return B

def draw(cam=(1.0, 0, 0), state=None, bar='HIS MEDAL'):
    """cam = (zoom, window left, window top) in scene px. The wide is (1, 0, 0)."""
    S = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(S)
    z, wx, wy = cam; c.save(); c.scale(z, z); c.translate(-wx, -wy); B = scene(c, state); c.restore()
    g = cairo.RadialGradient(540, 960, 560, 540, 960, 1300); g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, .05, .5)
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    if bar: F.topbar(c, bar)
    return S, B

def marks_sheet():
    S, B = draw(); c = cairo.Context(S)
    c.rectangle(60, 210, 900, 1390); c.set_source_rgba(.3, 1, .5, .8); c.set_line_width(3); c.set_dash([14, 10]); c.stroke(); c.set_dash([])   # the text safe zone
    for nm, b in B.items(): c.rectangle(b[0], b[1], b[2] - b[0], b[3] - b[1]); c.set_source_rgba(1, .3, .9, .9); c.set_line_width(3); c.stroke()
    c.move_to(*ROLL[0]); c.line_to(*ROLL[1]); c.set_source_rgba(1, .9, .3, .95); c.set_line_width(5); c.set_dash([12, 9]); c.stroke(); c.set_dash([])
    rows = []
    for i, (nm, (x, y), par, z, _) in enumerate(PROPS[1:], 1):
        ell(c, x, y, 15, 15); c.set_source_rgb(.85, .12, .12); c.fill(); txt(c, str(i), x, y + 1, 20, (1, 1, 1), lw=0); rows.append(('%d %s  (on: %s)' % (i, nm, par), (1, .6, .6)))
    for j, (nm, (x, y)) in enumerate(MARKS.items()):
        k = 'ABCDEFGH'[j]; ell(c, x, y, 15, 15); c.set_source_rgb(.1, .5, .75); c.fill(); txt(c, k, x, y + 1, 20, (1, 1, 1), lw=0); rows.append(('%s mark: %s' % (k, nm), (.6, .9, 1)))
    rows.append(('- - -  the medal rolls here', (1, .9, .3)))
    for i, (t, col) in enumerate(rows):
        c.select_font_face('DejaVu Sans', 0, 1); c.set_font_size(22); c.move_to(80, 392 + i * 29); c.set_source_rgb(*col); c.show_text(t)
    return S, B

if __name__ == '__main__':
    S, B = draw(); S.write_to_png(os.path.join(HERE, 'cz9_g1_set.png'))
    S2, _ = marks_sheet(); S2.write_to_png(os.path.join(HERE, 'cz9_g1_marks.png'))
    ok = True
    for nm, (x0, y0, x1, y1) in B.items():
        good = x0 >= 60 and x1 <= 960 and y0 >= 210 and y1 <= 1600; ok &= good
        print('%-6s text box %4d-%4d x %4d-%4d  %s' % (nm, x0, x1, y0, y1, 'in zone' if good else 'OUTSIDE'))
    sys.exit(0 if ok else 1)
