"""Make It Original: the episode's drawing kit.
Self-contained copy of the series helpers (from whos-a-good-boy/v3: v.py, chars.py) plus the new
characters and props. Every function draws at a world point with a scale; frame-deterministic."""
import math, cairo, math, random
W, H, FPS = 1080, 1920, 30
INK = (.07, .08, .13); WHITE = (1, 1, 1); NAVY = (.11, .15, .27); SKIN = (1, .87, .76)
BLUE = (.2, .75, 1); YEL = (1, .84, .15); RED = (.95, .2, .25); GREEN = (.15, .8, .42); GREY = (.62, .65, .72)
hx = lambda h: tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
cl = lambda t: max(0, min(1, t)); lerp = lambda a, b, t: a + (b - a) * t
ss = lambda t: (lambda u: u * u * (3 - 2 * u))(cl(t))
HAIR_DARK = (.25, .13, .09); HAIR_GREY = (.72, .72, .76); ROSE = (1, .55, .6)
DENIM = hx('4a78b8'); TABBY = hx('f08a2c'); TABBY_D = hx('b85a14'); CREAM = hx('fde2b8')
GUITAR = hx('1fb5a8'); MOUTH = hx('7a2230')

def rr(c, x, y, w, h, r):
    c.new_sub_path(); c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); c.close_path()
def fs(c, fill, lw=8, st=INK):
    c.set_source_rgb(*fill)
    if lw: c.fill_preserve(); c.set_source_rgb(*st); c.set_line_width(lw); c.stroke()
    else: c.fill()
def ell(c, x, y, a, b):
    c.save(); c.translate(x, y); c.scale(max(a, .01), max(b, .01)); c.new_sub_path(); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
def limb(c, pts, w, col):
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    for lw, cc in ((w + 14, INK), (w, col)):
        c.move_to(*pts[0])
        for p in pts[1:]: c.line_to(*p)
        c.set_source_rgb(*cc); c.set_line_width(lw); c.stroke()
def txt(c, s, x, y, size, fill=WHITE, lw=None, st=INK, rot=0, align='c', alpha=1):
    c.save(); c.select_font_face('Lilita One'); c.set_font_size(size); e = c.text_extents(s)
    c.translate(x, y); c.rotate(rot)
    ox = -e.width / 2 - e.x_bearing if align == 'c' else (-e.x_bearing if align == 'l' else -e.width - e.x_bearing)
    c.move_to(ox, size * .36); c.text_path(s); c.set_line_join(cairo.LINE_JOIN_ROUND)
    lw = size * .16 if lw is None else lw
    if lw: c.set_source_rgba(*st, alpha); c.set_line_width(lw); c.stroke_preserve()
    c.set_source_rgba(*fill, alpha); c.fill(); c.restore()
def shadow(c, x, y, w):
    ell(c, x, y, w, w * .16); c.set_source_rgba(.1, .12, .18, .18); c.fill()
def blinking(f, seed):
    w = f // 84; o = random.Random(w * 31 + seed).randint(0, 76); return o <= f % 84 < o + 3
def shades(c, x, y, s, rot=0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    rr(c, -92, -28, 84, 58, 22); rr(c, 8, -28, 84, 58, 22); c.set_source_rgb(.04, .04, .07); c.fill_preserve()
    c.set_source_rgb(*YEL); c.set_line_width(8); c.stroke(); c.set_source_rgb(*YEL); c.set_line_width(10)
    c.move_to(-10, -14); c.line_to(10, -14); c.stroke(); c.restore()

# ---------------- faces ----------------
def eye_open(c, q, gx, big=False, lid=0, narrow=False):
    ey = 8
    if big:
        ell(c, q * 42, ey, 30, 34); fs(c, WHITE, 6); ell(c, q * 42 + gx * .6, ey, 10, 12); c.set_source_rgb(*INK); c.fill(); return
    h = 14 if narrow else 27
    ell(c, q * 42 + gx * .5, ey + (6 if narrow else 0), 23, h); c.set_source_rgb(*INK); c.fill()
    ell(c, q * 34 + gx * .5, ey - 8, 7, 7); c.set_source_rgb(1, 1, 1); c.fill()
    if lid:
        c.rectangle(q * 42 - 30, ey - 34, 60, 34 * lid + 2); c.set_source_rgb(*SKIN); c.fill()
        c.move_to(q * 42 - 26, ey - 34 + 34 * lid); c.line_to(q * 42 + 26, ey - 34 + 34 * lid)
        c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
def eye_closed(c, q, happy=True):
    if happy: c.move_to(q * 62, 22); c.curve_to(q * 50, 0, q * 20, 0, q * 12, 22)
    else: c.move_to(q * 62, 10); c.curve_to(q * 50, 18, q * 22, 18, q * 14, 10)
    c.set_source_rgb(*INK); c.set_line_width(9); c.stroke()
def brow(c, q, kind):
    if not kind: return
    if kind == 'angry': c.move_to(q * 74, -34); c.line_to(q * 18, -12)
    elif kind == 'worried': c.move_to(q * 72, -22); c.line_to(q * 20, -40)
    elif kind == 'raised': c.move_to(q * 72, -38); c.curve_to(q * 56, -56, q * 30, -56, q * 18, -42)
    elif kind == 'flat': c.move_to(q * 70, -26); c.line_to(q * 20, -26)
    elif kind == 'up': c.move_to(q * 72, -46); c.curve_to(q * 56, -66, q * 30, -66, q * 18, -50)
    c.set_source_rgb(*INK); c.set_line_width(9); c.stroke()
def mouth(c, kind, op):
    c.set_source_rgb(*INK); c.set_line_width(6)
    if op > 0:
        h = 8 + op * 26; ell(c, 0, 70, 16 + op * 6, h / 2 + 4); fs(c, MOUTH, 6); return
    if kind == 'smile': c.arc(-11, 62, 11, .2, math.pi - .1); c.new_sub_path(); c.arc(11, 62, 11, .1, math.pi - .2); c.stroke()
    elif kind == 'grin': c.move_to(-30, 60); c.curve_to(-20, 96, 20, 96, 30, 60); c.close_path(); fs(c, MOUTH, 6)
    elif kind == 'o': ell(c, 0, 72, 13, 17); fs(c, MOUTH, 5)
    elif kind == 'flat': c.move_to(-18, 68); c.line_to(18, 68); c.stroke()
    elif kind == 'frown': c.arc(0, 84, 18, math.pi + .5, 2 * math.pi - .5); c.stroke()
    elif kind == 'wobble': c.move_to(-22, 70); c.curve_to(-10, 60, -4, 80, 6, 68); c.curve_to(12, 62, 18, 74, 24, 68); c.stroke()
    elif kind == 'smirk': c.set_line_width(8); c.move_to(-20, 70); c.curve_to(0, 74, 18, 70, 30, 56); c.stroke()
    elif kind == 'meh': c.set_line_width(8); c.move_to(-20, 72); c.curve_to(-6, 66, 8, 66, 20, 74); c.stroke()
def blush(c):
    for q in (-1, 1): ell(c, q * 62, 44, 18, 10); c.set_source_rgba(*ROSE, .55); c.fill()
# expression -> (eyes, brows (left,right), mouth)
FACES = {
    'calm': ('open', (None, None), 'smile'), 'happy': ('happy', (None, None), 'grin'),
    'hopeful': ('open', ('raised', 'raised'), 'grin'), 'shock': ('big', ('raised', 'raised'), 'o'),
    'deadpan': ('half', ('flat', 'flat'), 'flat'), 'sheepish': ('open', ('worried', 'worried'), 'wobble'),
    'polite': ('half', (None, None), 'smile'),
    'smug': ('smug', ('flat', 'up'), 'smirk'),              # half-lidded, one brow up, smirk
    'dismissive': ('shut', ('raised', 'raised'), 'meh'),    # eyes closed, brows up, "meh" mouth
    'confident': ('open', ('flat', 'flat'), 'grin'),
}
def face(c, expr, gx=0, blink=False, op=0):
    e, (bl, br), m = FACES.get(expr, FACES['calm'])
    for q, b in ((-1, bl), (1, br)):
        brow(c, q, b)
        if e == 'happy': eye_closed(c, q, True)
        elif e == 'shut' or blink: eye_closed(c, q, False)
        elif e == 'spiral':                                        # dizzy after the landing
            c.move_to(q * 42, 8)
            for i in range(1, 40): a_ = i * .45; rd = i * .7; c.line_to(q * 42 + rd * math.cos(a_ * q), 8 + rd * math.sin(a_ * q))
            c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
        elif e == 'big': eye_open(c, q, gx, big=True)
        elif e == 'half': eye_open(c, q, gx, lid=.5)
        elif e == 'smug': eye_open(c, q, 10, lid=.55)
        else: eye_open(c, q, gx)
    if expr in ('happy',): blush(c)
    if m: mouth(c, m, op)

# ---------------- Hoodyz (and the drummer) ----------------
ERA = {
    1986: dict(hair=HAIR_DARK, volume=1.2, beard=None, glasses=False, streak=False),
    2016: dict(hair=HAIR_DARK, volume=1.0, beard='short', glasses=False, streak=True),
    2026: dict(hair=HAIR_GREY, volume=.92, beard='full', glasses=True, streak=False),
}
BLOBS = [(-92, -58, 48), (-55, -104, 54), (5, -122, 58), (62, -100, 52), (98, -52, 44), (-108, -8, 32), (112, -6, 30), (-25, -132, 36), (40, -136, 32)]
def _hair(c, hair, vol, bob):
    bl = [(x * (1 + (vol - 1) * .55), y * vol - (vol - 1) * 30, r * (1 + (vol - 1) * .8)) for x, y, r in BLOBS]
    if vol > 1.1: bl += [(-130, 20, 38), (132, 22, 36), (-118, 60, 30), (120, 62, 28)]   # '80s volume over the ears
    return bl
def hoodyz_head(c, x, y, s, era=2026, expr='calm', f=0, rot=0, op=0, gaze=0, blink=None, eye_gain=1):
    E = ERA[era]; hair = E['hair']
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    bob = math.sin(f * .5) * 2
    bl = _hair(c, hair, E['volume'], bob)
    for b in bl: ell(c, b[0], b[1] + bob, b[2], b[2])
    c.set_source_rgb(*INK); c.set_line_width(16); c.stroke()
    for q in (-1, 1): ell(c, q * 104, 18, 18, 24); fs(c, SKIN, 7)
    rr(c, -100, -72, 200, 178, 84); fs(c, SKIN)
    bcol = hair if era != 2016 else (.36, .26, .22)
    if E['beard']:
        c.save(); rr(c, -100, -72, 200, 178, 84); c.clip()
        if E['beard'] == 'full': ell(c, 0, 116, 108, 72)
        else: ell(c, 0, 124, 100, 56)
        c.set_source_rgb(*bcol); c.fill(); ell(c, 0, 68, 40, 24); c.set_source_rgb(*SKIN); c.fill(); c.restore()
    for b in bl: ell(c, b[0], b[1] + bob, b[2], b[2])
    c.set_source_rgb(*hair); c.fill()
    for bx, by, br in [(-72, -66, 30), (-30, -80, 31), (18, -84, 30), (62, -66, 28)]:   # fringe lifted: brows sit on skin
        ell(c, bx * (1 + (E['volume'] - 1) * .4), by, br, br); c.fill()
    if E['streak']:
        for bx, by, br in [(-60, -70, 26), (-36, -96, 24), (-20, -120, 20)]:
            ell(c, bx, by + bob * .5, br, br); c.set_source_rgb(*HAIR_GREY); c.fill()
    if expr=='reveal':
        for q in (-1,1):
            # Oversized whites in the existing head, not an enlarged skull.
            ell(c,q*44,6,21.5*eye_gain,26*eye_gain);fs(c,WHITE,6)
            ell(c,q*44+gaze,8,9.5,11);c.set_source_rgb(*INK);c.fill()
            c.move_to(q*73,-47);c.curve_to(q*62,-67,q*35,-67,q*24,-53)
            c.set_source_rgb(*INK);c.set_line_width(7);c.stroke()
        mouth(c,'o',0)
    else:
        face(c, expr, gaze, blinking(f, 3) if blink is None else blink, op)
    if E['glasses']:
        for q in (-1, 1):
            ell(c, q * 44, 10, 36, 32); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
        c.move_to(-10, 6); c.curve_to(-4, 0, 4, 0, 10, 6); c.stroke()
        c.move_to(-80, 6); c.line_to(-100, 0); c.move_to(80, 6); c.line_to(100, 0); c.stroke()
    c.restore()

def hoodie(c, x, y, s, col=NAVY):
    """Torso anchored at the neck (x, y). Returns shoulder points (left, right) in canvas coords."""
    c.save(); c.translate(x, y); c.scale(s, s)
    rr(c, -92, -30, 184, 190, 60); fs(c, col)
    ell(c, 0, -16, 74, 34); fs(c, hx('0b1020'), 6)
    for q in (-1, 1):
        c.move_to(q * 16, 0); c.line_to(q * 18, 56); c.set_source_rgb(.95, .95, .98); c.set_line_width(7); c.stroke()
    c.restore()
    return (x - 82 * s, y + 20 * s), (x + 82 * s, y + 20 * s)


