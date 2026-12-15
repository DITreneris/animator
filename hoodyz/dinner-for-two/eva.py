import kit as K
from kit import INK, WHITE, NAVY, YEL, RED, rr, fs, ell, limb, txt, hx

SKIN_E = hx('e8b48c'); HAIR_E = hx('3b2416'); COAT = hx('ffcf2e'); TROUS = hx('8193ad'); SHOE = hx('1f2230')   # trousers grey-blue (15 Nov): navy read as Hoody's legs
DRESS = COAT                    # indoors she wears the series' yellow party dress (perfect-date eva outfit='dress'), not the coat
LEG = '#e8b48c'; LEG_FAR = '#cf9a74'
GOLD = hx('e7b84b')             # hoops: her permanent accessory
SCARF = hx('33bfff')            # matches MY AI's eyes: the one hint she likes machines
PENDANT = SCARF                 # the dress keeps that blue as a pendant at the neckline
BROWN = hx('9a5b2e'); DARKB = hx('5e3416')

_mouth = K.mouth
def mouth(c, kind, op):
    if kind == 'soft' and op <= 0:
        c.set_source_rgb(*INK); c.set_line_width(7); c.move_to(-20, 64); c.curve_to(-8, 80, 8, 80, 20, 64); c.stroke(); return
    return _mouth(c, kind, op)
K.mouth = mouth
K.FACES.update({
    'evacalm':   ('open', (None, None), 'soft'),
    'charmed':   ('happy', (None, None), 'grin'),
    'amused':    ('smug', ('flat', 'up'), 'smirk'),
    'impressed': ('open', ('raised', 'raised'), 'o'),
    'laugh':     ('happy', ('raised', 'raised'), 'grin'),
    'notices':   ('open', ('raised', None), 'soft'),
})
HAPPY = {'charmed', 'laugh', 'happy'}
OPEN = {'evacalm', 'calm', 'amused', 'impressed', 'notices', 'polite', 'shock', 'hopeful'}

BACK = [(-98, -40, 54), (-62, -98, 56), (0, -120, 60), (62, -98, 56), (98, -40, 54), (-114, 18, 42), (114, 20, 42),
        (-106, 72, 34), (106, 74, 34), (150, 34, 38), (178, 68, 30), (190, 102, 22)]
FRINGE = [(-74, -64, 30), (-36, -82, 32), (8, -86, 32), (50, -72, 30), (80, -44, 24)]

def eva_head(c, x, y, s, expr='evacalm', gaze=0, tilt=0, blink=False, op=0):
    c.save(); c.translate(x, y); c.rotate(tilt); c.scale(s, s)
    for b in BACK: ell(c, *b[:2], b[2], b[2])
    c.set_source_rgb(*INK); c.set_line_width(16); c.stroke()
    for b in BACK: ell(c, *b[:2], b[2], b[2])
    c.set_source_rgb(*HAIR_E); c.fill()
    rr(c, -92, -70, 184, 176, 84); fs(c, SKIN_E)
    for b in FRINGE: ell(c, *b[:2], b[2], b[2])
    c.set_source_rgb(*HAIR_E); c.fill()
    for q in (-1, 1):                                      # gold mini hoops
        ell(c, q * 100, 92, 15, 17); c.set_source_rgb(*INK); c.set_line_width(13); c.stroke()
        ell(c, q * 100, 92, 15, 17); c.set_source_rgb(*GOLD); c.set_line_width(6); c.stroke()
    old = K.SKIN; K.SKIN = SKIN_E
    try: K.face(c, expr, gaze, blink, op)
    finally: K.SKIN = old
    for q in (-1, 1):                                      # a lash flick on every expression: open or closed eyes
        if expr in HAPPY or blink: c.move_to(q * 60, 20); c.line_to(q * 74, 12)
        else: c.move_to(q * 60, -6); c.line_to(q * 74, -16)
        c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
    c.restore()


