"""Toaster v2: Tomas's Gemini design (31 Dec) redrawn in the film's flat style, so it still walks, pops its toast and talks.
war(): 2037, the war machine. home(): 2027, the ordinary kitchen toaster. Same local frame as v1's R.toaster (body x -112..112, feet y 136)."""
import math, cairo
INK = (.07, .08, .13); hx = lambda h: tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
MET, LIT, SIDE, BASE, RED, CORE, MOUTH = hx('aeb9c9'), hx('cdd6e3'), hx('8793a8'), hx('3a4154'), hx('ff2f33'), hx('ffe1da'), hx('5a1420')
def P(c, pts, close=True):
    c.new_path(); c.move_to(*pts[0]); [c.line_to(*p) if len(p) == 2 else c.curve_to(*p) for p in pts[1:]]
    if close: c.close_path()
def F(c, col, lw=8):
    c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgb(*col)
    if lw: c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(lw); c.stroke()
    else: c.fill()
def L(c, pts, col=INK, w=6):
    P(c, pts, False); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgb(*col); c.set_line_width(w); c.stroke()
def O(c, x, y, a, b): c.new_path(); c.save(); c.translate(x, y); c.scale(a, b); c.arc(0, 0, 1, 0, 7); c.restore()
def bread(c, x, y, crust, inside, marks, b=70):
    c.save(); c.translate(x, y); P(c, [(-32, b), (-32, 4), (-46, -10, -40, -36, -16, -36), (16, -36), (40, -36, 46, -10, 32, 4), (32, b)]); F(c, crust, 7)
    P(c, [(-23, b), (-23, 2), (-33, -8, -29, -26, -13, -26), (13, -26), (29, -26, 33, -8, 23, 2), (23, b)]); F(c, inside, 0); marks(c); c.restore()
def brow(c, q, o, i, t=11):                                # a slab: thick at the nose, thin outside
    P(c, [(q * 78, o - 5), (q * 14, i - t), (q * 16, i + t * .7), (q * 72, o + 6)]); F(c, INK, 3)
def mouth(c, m, op=0):
    if op:                                                      # it speaks: (shape, jaw), the shared mouths, no teeth, the glow of its wires inside
        import faces4; c.save(); c.translate(0, 58); faces4.say(c, op[0], op[1], -.25, 1.35, col=MOUTH, teeth=None, tongue=hx('ff5a2a'), lw=5); c.restore(); return
    if m == 'frown': L(c, [(-22, 64), (-10, 54, 10, 54, 22, 64)], w=7)
    elif m == 'flat': L(c, [(-20, 59), (20, 59)], w=7)
    elif m == 'meh': L(c, [(-20, 58), (-4, 54, 8, 56, 22, 66)], w=7)
    elif m == 'grin':
        P(c, [(-36, 46), (-14, 58, 20, 54, 42, 38), (34, 70, -18, 80, -36, 46)]); F(c, (1, 1, 1), 7)
def war(c, face='glare', pop=0, walk=None, op=0):
    a = math.sin(walk) * 14 if walk is not None else 0
    for q in (-1, 1):                                       # legs: joint and foot
        k = a * q; L(c, [(q * 50, 92), (q * 56 - k, 116)], INK, 24); L(c, [(q * 50, 92), (q * 56 - k, 116)], SIDE, 11)
        P(c, [(q * 42 - k, 116), (q * 66 - k, 116), (q * 86 - k, 138), (q * 34 - k, 138)]); F(c, LIT, 6); O(c, q * 53 - k * .6, 106, 6, 6); F(c, RED, 4)
    def hot(c):
        for col, w in ((hx('c4161b'), 9), (hx('ff5a2a'), 5)):                       # still burnt, ten years on: red cracks in the black
            for p in ([(-8, -22), (3, -9), (-7, 4), (4, 18), (-4, 42)], [(3, -9), (17, -15)], [(-7, 4), (-19, 10)]): L(c, p, col, w)
    for q in (-1, 1): bread(c, q * 40, -96 - pop * 90, hx('1d0f0a'), hx('2c130c'), hot, 116)
    P(c, [(104, -8), (138, -14), (144, -4), (138, 8), (104, 10)]); F(c, LIT, 6)                                      # lever
    P(c, [(-88, -78), (88, -78), (118, -46), (118, 66), (92, 98), (-92, 98), (-118, 66), (-118, -46)]); F(c, MET, 0)  # body
    P(c, [(-118, 66), (118, 66), (92, 98), (-92, 98)]); F(c, BASE, 0)
    P(c, [(-88, -78), (-94, -50), (-94, 72), (-118, 66), (-118, -46)]); F(c, SIDE, 0); P(c, [(88, -78), (94, -50), (94, 72), (118, 66), (118, -46)]); F(c, SIDE, 0)
    P(c, [(-86, -76), (86, -76), (92, -56), (-92, -56)]); F(c, LIT, 0)
    for p in ([(-56, -72), (-40, -56), (-22, -56)], [(56, -72), (40, -56), (22, -56)], [(-116, 6), (-92, 24), (-76, 40), (-76, 72)], [(116, 6), (92, 24), (76, 40), (76, 72)]): L(c, p, RED, 5)
    P(c, [(-88, -78), (88, -78), (118, -46), (118, 66), (92, 98), (-92, 98), (-118, 66), (-118, -46)]); c.set_source_rgb(*INK); c.set_line_width(9); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
    g, lid, bot, bl, br, m = {'glare': (-5, 0, 0, (-34, -6), (-34, -6), 'frown'), 'suspicion': (-9, .46, .18, (-22, -16), (-46, -30), 'meh'), 'gotcha': (-9, .3, .15, (-24, -8), (-46, -26), 'grin'),
        'cold': (-5, .42, 0, (-30, -8), (-30, -8), 'flat'), 'unimpressed': (-6, .55, .12, (-22, -20), (-22, -20), 'meh'), 'grin': (-5, .12, .1, (-34, -6), (-34, -6), 'grin')}[face]
    for q, b in ((-1, bl), (1, br)):
        x, y, R = q * 42, 6, 25; O(c, x, y, R, R); F(c, INK, 6)
        c.save(); O(c, x, y, R, R); c.clip(); top, low = y - R + 2 * R * lid, y + R - 2 * R * bot
        c.rectangle(x - 40, top, 80, low - top); c.clip(); O(c, x, y, R, R); F(c, RED, 0); O(c, x + g, y + 3, 9, 10); F(c, CORE, 0); c.restore()
        if lid or bot:
            c.save(); O(c, x, y, R - 1, R - 1); c.clip(); c.set_source_rgb(*SIDE)
            if lid: c.rectangle(x - 40, y - 40, 80, top - y + 40); c.fill(); L(c, [(x - 30, top), (x + 30, top)], w=6)
            if bot: c.set_source_rgb(*SIDE); c.rectangle(x - 40, low, 80, 60); c.fill(); L(c, [(x - 30, low), (x + 30, low)], w=5)
            c.restore()
        brow(c, q, *b)
    mouth(c, m, op)
def home(c, face='cry', pop=0, walk=None, f=0):
    for q in (-1, 1): L(c, [(q * 48, 88), (q * 48, 126)], INK, 30); L(c, [(q * 48, 88), (q * 48, 126)], SIDE, 16)
    def burnt(c):
        for x, y in ((-10, -8), (8, 6)): O(c, x, y, 5, 4); F(c, hx('6b3f28'), 0)
    for q in (-1, 1): bread(c, q * 40, -96 - pop * 90, hx('1d0f0a'), hx('38190f'), burnt)
    L(c, [(110, 4), (134, 4)], INK, 24); L(c, [(112, 4), (134, 4)], SIDE, 10)
    P(c, [(-64, -78), (64, -78), (100, -78, 114, -60, 114, -30), (114, 48), (114, 80, 98, 96, 64, 96), (-64, 96), (-98, 96, -114, 80, -114, 48), (-114, -30), (-114, -60, -100, -78, -64, -78)]); F(c, hx('c9d3e3'), 9)
    c.save(); P(c, [(-64, -74), (64, -74), (96, -74, 110, -58, 110, -30), (110, 48), (110, 78, 96, 92, 64, 92), (-64, 92), (-96, 92, -110, 78, -110, 48), (-110, -30), (-110, -58, -96, -74, -64, -74)]); c.clip()
    for x, y, a, b in ((-52, -78, 40, 15), (56, -78, 34, 20), (108, 70, 26, 30)): O(c, x, y, a, b); F(c, hx('7d6a63'), 0)   # soot
    c.restore(); L(c, [(-92, -36), (-92, -10)], (1, 1, 1), 9)
    k = {'shocked': 0, 'tremble': 1, 'cry': 2}[face]
    for q in (-1, 1):
        x, y = q * 42, 6; O(c, x, y, 26, 28 + 4 * (k == 0)); F(c, (1, 1, 1), 7); p = 9 if k == 0 else 15
        O(c, x - 7, y + 4 * (k > 0), p, p + 2); F(c, INK, 0)
        if k:
            c.save(); O(c, x - 7, y + 4, 13, 15); c.clip(); c.rectangle(x - 30, y + 9, 60, 20); c.set_source_rgb(*hx('2f86c9')); c.fill(); c.restore()
        O(c, x - 12 + 2 * (k == 0), y - 3, 5 - 2 * (k == 0), 6 - 3 * (k == 0)); F(c, (1, 1, 1), 0); brow(c, q, *((-34, -46) if k == 0 else (-22, -42)), 7)
        if k == 1: O(c, x, y + 27, 19, 6); F(c, hx('58c7ff'), 4)
        if k == 2:
            ph = (f % 14) / 14; L(c, [(x + q * 8, 34), (x + q * 13, 72)], INK, 19); L(c, [(x + q * 8, 34), (x + q * 13, 72)], hx('58c7ff'), 10); O(c, x + q * 14, 78 + ph * 30, 7, 10); F(c, hx('58c7ff'), 4)
    if k == 0: O(c, 0, 62, 8, 10); F(c, MOUTH, 6)
    elif k == 1: L(c, [(-20, 63), (-12, 52, -6, 72, 2, 62), (8, 54, 12, 72, 20, 62)], w=7)
    else: P(c, [(-24, 72), (-18, 50, 18, 50, 24, 72), (10, 64, -10, 64, -24, 72)]); F(c, MOUTH, 6)
