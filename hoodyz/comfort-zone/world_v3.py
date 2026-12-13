"""Comfort Zone (Hoodyz) - the world and frame 0, v3 (29 Nov, Tomas 1a): the prize on the sign is medal no. 2 (gold, "2"); the
robot's old medal no. 1 is silver and smaller (medals(), used by the keys). Nothing else changed: world_v2.py untouched.

v2 notes: Comfort Zone (Hoodyz) - the world and frame 0, v2 (29 Nov, after the cold test of v1: 2 viewers read the saying at once and picked
the pointing pose, and both named the same faults). v2: a real stride (the body leans, the leading foot reaches OVER the dashed line,
rim-lit, its shadow on the cold floor) instead of the "flamingo" knee; the arm points level, clear of the sign; the sign's pole is
visible and the medal hangs on a hook; the floor arrow is brighter; the title bar's corner notch is gone. world_v1.py untouched.

v1 notes: Comfort Zone (Hoodyz) - the world and frame 0, v1 (29 Nov). Concept doc: https://claude.ai/artifact/HfLoULWogphN7mnVigN89b
The world is his living room without walls: a warm island (rug, sofa, lamp) in a dark-blue void. The dashed rim of the rug is the
diagram's circle (COMFORT ZONE written along it); far in the cold stands the sign WHERE THE MAGIC HAPPENS with medal no. 2.
Frame 0 is a close-up (camera 2x, drawn at that scale): the lamp's glow at the left edge, Hoody with one foot raised over the line,
his arm out towards the sign. Characters reuse every-failure's rigs (cast_v7, the series' MY AI, eva2) at its sizes.
  python3 world_v1.py -> cz_frame0_v3.png, cz_wide_v3.png"""
import os, sys, math, cairo
HERE = os.path.dirname(os.path.abspath(__file__)); EF = os.path.join(HERE, '..', 'every-failure'); sys.path.insert(0, EF)
import frame0 as F, frame0_v5 as F5, frame0_v9 as F8, cast_v7 as _CV0
sys.path.insert(0, HERE); import cast_cz as CV
from frame0 import W, H, INK, hx, ell, fs, rr, txt
from keyposes import A
from keyposes_v6 import big_medal
K = F.K
K.FACES['hero'] = ('open', ('set', 'set'), 'grin')                 # set brows (half an angry brow's slope), a grin, eyes to the camera
_brow = K.brow
def brow(c, q, kind):
    if kind != 'set': return _brow(c, q, kind)
    c.move_to(q * 74, -36); c.line_to(q * 20, -22); c.set_source_rgb(*INK); c.set_line_width(9); c.stroke()
K.brow = brow

GL = 1250; HS, AS = .6375, .70125
ISL = (300, GL + 10, 430, 105)                                       # the island: centre x, y, rim rx, ry
HX, EX, AX, LAMP, SOFA, SIGN = 670, 75, 380, 520, (110, 450), (916, 816)
CAM0 = (1.8, 480, 529)                                               # frame 0: zoom, window top-left (world)
CAMW = (.9, -60, -28)                                                # the wide shot after the pull-back
WARM, COLD0, COLD1 = hx('ffbf66'), hx('101c40'), hx('050816')

def void(c, x0=-400, x1=1600):
    g = cairo.LinearGradient(0, 300, 0, 1920); g.add_color_stop_rgb(0, *COLD0); g.add_color_stop_rgb(.5, *hx('0b1330')); g.add_color_stop_rgb(1, *COLD1)
    c.rectangle(x0, -800, x1 - x0, 3200); c.set_source(g); c.fill()
    g = cairo.LinearGradient(0, GL - 70, 0, GL + 500); g.add_color_stop_rgba(0, .2, .32, .62, .0); g.add_color_stop_rgba(.12, .2, .32, .62, .35); g.add_color_stop_rgba(.16, .05, .08, .2, .9); g.add_color_stop_rgba(1, .02, .03, .09, 1)
    c.rectangle(x0, GL - 70, x1 - x0, 800); c.set_source(g); c.fill()                                   # a cold horizon and the floor of the void
    import random; r = random.Random(4)
    for _ in range(46):                                                                              # dust in the cold
        x, y = r.uniform(560, 1500), r.uniform(380, GL - 90); ell(c, x, y, r.uniform(1.5, 3.2), r.uniform(1.5, 3.2)); c.set_source_rgba(.75, .85, 1, r.uniform(.15, .5)); c.fill()

def island(c, glow=1.0):
    cx, cy, rx, ry = ISL
    g = cairo.RadialGradient(LAMP, GL - 380, 30, LAMP - 140, GL - 200, 470)                           # the lamp's pool of light
    g.add_color_stop_rgba(0, 1, .78, .42, .6 * glow); g.add_color_stop_rgba(.55, 1, .66, .3, .24 * glow); g.add_color_stop_rgba(1, 1, .6, .25, 0)
    c.rectangle(-600, -200, 2400, 2600); c.set_source(g); c.fill()
    c.save(); c.translate(cx, cy); c.scale(1, ry / rx)
    c.arc(0, 0, rx + 46, 0, 2 * math.pi); c.set_source_rgba(1, .7, .35, .25 * glow); c.fill()          # light spilling past the rug
    c.arc(0, 0, rx, 0, 2 * math.pi); c.set_source_rgb(*hx('c9603f')); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(9); c.stroke()
    c.arc(0, 0, rx - 34, 0, 2 * math.pi); c.set_source_rgb(*hx('e9a15a')); c.fill()                    # the rug: terracotta border, honey middle
    c.arc(0, 0, rx - 120, 0, 2 * math.pi); c.set_source_rgb(*hx('f2c27a')); c.fill()
    c.restore()
    c.save(); c.translate(cx, cy); c.scale(1, ry / rx); c.arc(0, 0, rx + 22, 0, 2 * math.pi); c.restore()   # the diagram's dashed circle, just outside the rug
    c.set_source_rgb(1, .97, .88); c.set_line_width(7); c.set_dash([26, 18]); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); c.set_dash([])
    # the diagram's label, chalked on the floor of the void beside the line (white on dark: it reads at phone size)
    c.save(); c.translate(672, GL + 140); c.rotate(-.06); txt(c, 'COMFORT ZONE', 0, 0, 36, (1, .97, .88), lw=0); c.restore()
    c.move_to(560, GL + 128); c.curve_to(530, GL + 124, 520, GL + 112, 524, GL + 98); c.set_source_rgba(1, .97, .88, .8); c.set_line_width(5); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    c.move_to(512, GL + 108); c.line_to(524, GL + 96); c.line_to(538, GL + 108); c.stroke()

def lamp(c, on=1.0):
    x = LAMP
    c.rectangle(x - 5, GL - 400, 10, 392); c.set_source_rgb(*INK); c.fill(); ell(c, x, GL - 6, 44, 12); fs(c, hx('3a2a22'), 6)
    c.move_to(x - 44, GL - 470); c.line_to(x + 44, GL - 470); c.line_to(x + 70, GL - 372); c.line_to(x - 70, GL - 372); c.close_path(); fs(c, tuple(.75 * a + .25 * b for a, b in zip(hx('ffd98a'), (1, 1, 1))), 7)
    g = cairo.RadialGradient(x, GL - 400, 10, x, GL - 400, 170); g.add_color_stop_rgba(0, 1, .9, .6, .55 * on); g.add_color_stop_rgba(1, 1, .8, .4, 0)
    ell(c, x, GL - 400, 170, 170); c.set_source(g); c.fill()

def sofa(c):
    x0, x1 = SOFA; w = x1 - x0; top = GL - 250
    rr(c, x0, top, w, 190, 46); fs(c, hx('7f9b6e'), 8)                                               # the back: sage green
    rr(c, x0 + 18, GL - 130, w - 36, 92, 30); fs(c, hx('93b081'), 8)                                 # the seat
    c.move_to(x0 + w / 2, GL - 124); c.line_to(x0 + w / 2, GL - 44); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
    for xx in (x0 - 16, x1 - 50): rr(c, xx, GL - 190, 66, 156, 30); fs(c, hx('6c8a5c'), 8)            # the arms
    for xx in (x0 + 20, x1 - 36): c.rectangle(xx, GL - 36, 16, 34); c.set_source_rgb(*INK); c.fill()
    # the plaid over the back, the cup on the arm
    c.save(); c.translate(x0 + 60, top - 8); c.rotate(.04)
    rr(c, 0, 0, 150, 96, 14); fs(c, hx('c23b33'), 7)
    c.save(); rr(c, 0, 0, 150, 96, 14); c.clip()
    for k in range(1, 5): c.rectangle(k * 30 - 4, 0, 8, 96); c.rectangle(0, k * 22 - 4, 150, 7)
    c.set_source_rgba(1, .92, .8, .55); c.fill(); c.restore(); c.restore()
    cx_, cy_ = x1 - 18, GL - 200
    rr(c, cx_ - 16, cy_ - 22, 32, 32, 8); fs(c, hx('f4efe6'), 6); c.arc(cx_ + 18, cy_ - 6, 9, -1.2, 1.2); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
    for k in (-1, 1): c.move_to(cx_ + k * 6, cy_ - 30); c.curve_to(cx_ + k * 6 - 6, cy_ - 42, cx_ + k * 6 + 6, cy_ - 50, cx_ + k * 6, cy_ - 62); c.set_source_rgba(1, 1, 1, .7); c.set_line_width(4); c.stroke()

def cat_asleep(c, x, y, s=.62):
    c.save(); c.translate(x, y); c.scale(s, s)
    TAB, TAB_D = hx('e8a04a'), hx('b56f22')
    ell(c, 0, -34, 92, 40); fs(c, TAB, 8)                                                            # a loaf
    for i in range(4): c.arc(-46 + i * 30, -52, 20, math.pi * 1.2, math.pi * 1.8); c.set_source_rgb(*TAB_D); c.set_line_width(7); c.stroke()
    ell(c, 74, -44, 44, 38); fs(c, TAB, 8)
    for q in (-1, 1): c.move_to(74 + q * 34, -66); c.line_to(74 + q * 26, -104); c.line_to(74 + q * 6, -78); c.close_path(); fs(c, TAB, 7)
    for q in (-1, 1): c.arc(74 + q * 16, -42, 9, .2, math.pi - .2); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    c.move_to(-88, -30); c.curve_to(-130, -20, -120, 6, -60, 2); c.set_source_rgb(*INK); c.set_line_width(24); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke_preserve(); c.set_source_rgb(*TAB); c.set_line_width(13); c.stroke()
    c.restore()

def sign(c, medal=True, glint=0.0):
    x, y = SIGN; w, h = 208, 136
    c.rectangle(x - 8, y + h / 2, 16, GL - 62 - y - h / 2); c.set_source_rgb(*hx('3f5fae')); c.fill()
    c.rectangle(x - 8, y + h / 2, 5, GL - 62 - y - h / 2); c.set_source_rgb(*hx('7fa4e8')); c.fill()
    ell(c, x, GL - 60, 36, 9); c.set_source_rgb(*hx('3f5fae')); c.fill()
    g = cairo.RadialGradient(x, y, 40, x, y, 230); g.add_color_stop_rgba(0, .55, .8, 1, .35); g.add_color_stop_rgba(1, .4, .6, 1, 0); ell(c, x, y, 230, 200); c.set_source(g); c.fill()
    rr(c, x - w / 2 - 12, y - h / 2 - 12, w + 24, h + 24, 30); fs(c, hx('bfe0ff'), 7)
    rr(c, x - w / 2, y - h / 2, w, h, 20); fs(c, hx('14224a'), 5)
    for i in range(9):                                                                               # cold bulbs
        for yy in (y - h / 2 - 6, y + h / 2 + 6): ell(c, x - w / 2 + 8 + i * (w - 16) / 8, yy, 5, 5); c.set_source_rgb(1, 1, 1); c.fill()
    txt(c, 'WHERE THE', x, y - 40, 24, hx('bfe0ff'), lw=0); txt(c, 'MAGIC', x, y + 2, 58, hx('ffe27a'), lw=0); txt(c, 'HAPPENS', x, y + 46, 26, hx('bfe0ff'), lw=0)
    for sx, sy, r in ((x - 118, y - 78, 12), (x + 122, y - 60, 9), (x + 112, y + 74, 11)):           # sparkles
        c.move_to(sx, sy - r); c.line_to(sx + r * .28, sy - r * .28); c.line_to(sx + r, sy); c.line_to(sx + r * .28, sy + r * .28); c.line_to(sx, sy + r)
        c.line_to(sx - r * .28, sy + r * .28); c.line_to(sx - r, sy); c.line_to(sx - r * .28, sy - r * .28); c.close_path(); c.set_source_rgb(1, 1, .85); c.fill()
    if medal:
        c.move_to(x + 66, y + h / 2 + 10); c.line_to(x + 66, y + h / 2 + 30); c.set_source_rgb(*hx('bfe0ff')); c.set_line_width(5); c.stroke()   # the hook
        prize(c, x + 66, y + h / 2 + 50, k=.62)

def prize(c, x, y, k=1.0):
    """Medal no. 2 hung by its ribbon (as every-failure's pole_medal, with a 2)."""
    for q, col in ((-1, '33bfff'), (1, 'd63a32')):
        c.move_to(x + q * 4, y - 26 * k); c.line_to(x + q * 30 * k, y + 34 * k); c.line_to(x + q * 12 * k, y + 40 * k); c.line_to(x - q * 6, y - 20 * k); c.close_path(); fs(c, hx(col), 4)
    ell(c, x, y + 74 * k, 44 * k, 44 * k); fs(c, F.GOLD, 6); ell(c, x, y + 74 * k, 30 * k, 30 * k); c.set_source_rgb(*hx('ffe27a')); c.fill()
    txt(c, '2', x, y + 76 * k, 44 * k, hx('a8780f'), lw=0)

def medals(c, x, gy, s, n=1, glint=0.0):
    """On the robot: medal no. 1 silver and smaller (an old win); no. 2 gold and big, beside it (n=2)."""
    def one(dx, k, rim, face, num, ink, ribbon=(('9aa6b8', '9aa6b8'))):
        c.save(); c.translate(x + dx * s, gy - 280 * s); c.scale(s, s)
        for q, col in ((-1, ribbon[0]), (1, ribbon[1])):
            c.move_to(q * 56 - dx * .3, 88); c.line_to(q * 26 - dx * .3, 88); c.line_to(q * 4, 150); c.line_to(q * 26, 158); c.close_path(); fs(c, hx(col), 5)
        ell(c, 0, 196, 34 * k, 34 * k); fs(c, rim, 7); ell(c, 0, 196, 23 * k, 23 * k); c.set_source_rgb(*face); c.fill()
        txt(c, num, 0, 198, 34 * k, ink, lw=0); c.restore()
    if n == 1: one(0, 1.15, hx('aeb6c4'), hx('e3e8ef'), '1', hx('6b7488'))
    else:
        one(-46, 1.0, hx('aeb6c4'), hx('e3e8ef'), '1', hx('6b7488'))
        one(40, 1.6, F.GOLD, hx('ffe27a'), '2', hx('a8780f'), ribbon=('33bfff', 'd63a32'))
        if glint:
            cx_, cy_ = x + 40 * s, gy - 280 * s + 196 * s
            for a in range(8):
                t = a * math.pi / 4; c.move_to(cx_ + 64 * s * math.cos(t), cy_ + 64 * s * math.sin(t)); c.line_to(cx_ + (64 + 46 * glint) * s * math.cos(t), cy_ + (64 + 46 * glint) * s * math.sin(t))
                c.set_source_rgba(1, .95, .6, .95); c.set_line_width(6 * s); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()

def arrow(c):
    """The diagram's arrow, chalked on the floor of the void: from the line towards the sign."""
    c.move_to(790, GL + 34); c.curve_to(900, GL + 40, 990, GL + 4, 950, GL - 40)
    c.set_source_rgba(1, .97, .88, .85); c.set_line_width(6); c.set_dash([18, 14]); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); c.set_dash([])
    c.move_to(938, GL - 20); c.line_to(948, GL - 46); c.line_to(970, GL - 30); c.stroke()

def hoody0(c, pose='point', light=True):
    s = HS; x = HX
    step = (x + 214 * s, GL - 96 * s)                                     # the stride: the leading foot reaches over the line (in reach: 270 of 286)
    arms = {'point': ('hip', 'pointfwd'), 'hips': ('hip', 'hip'), 'fist': ('pocket', 'diag2')}[pose]
    F.shadow(c, x - 20, 60, GL)
    ell(c, x + 150, GL + 14, 46, 9); c.set_source_rgba(0, 0, .05, .55); c.fill()          # the leading foot's shadow, already on the cold side
    g = cairo.RadialGradient(x + 150, GL - 40, 8, x + 150, GL - 40, 96); g.add_color_stop_rgba(0, .6, .8, 1, .34); g.add_color_stop_rgba(1, .6, .8, 1, 0)   # cold light behind the leading foot: it shows against the void
    ell(c, x + 150, GL - 40, 96, 96); c.set_source(g); c.fill()
    c.push_group()
    c.save(); c.translate(x, GL); c.rotate(.085); c.translate(-x, -GL)   # leaning into the stride
    CV.hoody2(c, x, GL, s, 'hero', 'light', gaze=14, arms=arms, step=step)
    c.restore()
    if light:                                                            # lit by the two worlds: the lamp from behind-left, the cold from the right
        c.set_operator(cairo.OPERATOR_ATOP)
        g = cairo.LinearGradient(x - 150, 0, x + 190, 0); g.add_color_stop_rgba(0, 1, .7, .3, .26); g.add_color_stop_rgba(.4, 1, .7, .3, 0); g.add_color_stop_rgba(.7, .35, .55, 1, 0); g.add_color_stop_rgba(1, .35, .55, 1, .13)
        c.rectangle(x - 400, GL - 700, 900, 760); c.set_source(g); c.fill(); c.set_operator(cairo.OPERATOR_OVER)
    c.pop_group_to_source(); c.paint()

def world(c, frame0=True, pose='point'):
    void(c); arrow(c); sign(c)
    island(c); lamp(c); sofa(c); cat_asleep(c, SOFA[0] + 105, GL - 128)
    CV.eva2(c, EX, GL, HS, 'evacalm', pose='out2', gaze=-26)
    A.myai(c, AX, GL, AS, eye='happy', look=(16, -10)); medals(c, AX, GL, AS, 1)
    hoody0(c, pose)

def draw(cam=CAM0, pose='point', bar=True):
    S = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(S)
    z, wx, wy = cam; c.save(); c.scale(z, z); c.translate(-wx, -wy); world(c, pose=pose); c.restore()
    g = cairo.RadialGradient(540, 900, 520, 540, 900, 1250); g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, .05, .5)   # a vignette
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    if bar: F.topbar(c, ' '); c.rectangle(748, 236, 178, 96); c.rectangle(926, 248, 13, 72); c.set_source_rgb(1, 1, 1); c.fill()   # the plain bar (the blank pill painted out, clear of the corner)
    return S

if __name__ == '__main__':
    draw().write_to_png(os.path.join(HERE, 'cz_frame0_v3.png')); draw(cam=CAMW).write_to_png(os.path.join(HERE, 'cz_wide_v3.png')); print('ok')
