"""Hoodyz faces library (13 Dec 2026, made for My AI Made Me Rich v5, kept for the series).

Opt-in and additive: `import faces_lib` registers new face parts and expressions on top of perfect-date/kit.py at run time.
kit.py itself is not edited, and no film that doesn't import this module changes by a pixel.

The kit draws a face as (eyes, (left brow, right brow), mouth). This module adds:
  eyes    dollar, heart, star, tiny (panic pupils), narrow (squint), side (side-eye), tear, sob, sleepy, wink, x
  brows   set (Comfort Zone's), knit, sad
  mouths  grit (Comfort Zone's), pout, gasp, teeth, drool, tongue, zigzag, down, yawn, smirkl
and about 40 expressions in families: greed, joy, sadness, anger, fear, doubt, the forced and the tired.
Existing kit and film names (calm, happy, shock, realise, resent, forced ...) are kept as they are; the ones other films
registered at run time (eager, aghast, strain, smuggrin, fury, bored, critic, desperate, doubt ...) are registered here too, with
the same parts, so a film can use them without importing that film.

Use:  import faces_lib            then  K.hoodyz_head(..., expr='greedy')  or  hoody2(..., expr='greedy')
Sheet: python3 faces_lib.py [out.png]   (every face, big and at 270 px, by family)
"""
import os, sys, math, cairo
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, 'perfect-date'))
import kit as K
from kit import INK, WHITE, SKIN, RED, YEL, GREEN, ROSE, MOUTH, ell, fs, rr

if not getattr(K, '_faces_lib', False):
    K._faces_lib = True
    TEARB = (.45, .78, 1.0)

    # ---------------------------------------------------------------- brows
    _brow = K.brow
    def brow(c, q, kind):
        if kind == 'set': c.move_to(q * 74, -36); c.line_to(q * 20, -22)                  # Comfort Zone: half an angry brow's slope
        elif kind == 'knit': c.move_to(q * 70, -30); c.line_to(q * 22, -18)                # annoyed: low, drawn in
        elif kind == 'sad': c.move_to(q * 74, -18); c.line_to(q * 20, -44)                 # steeper than worried
        else: return _brow(c, q, kind)
        c.set_source_rgb(*INK); c.set_line_width(9); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    K.brow = brow

    # ---------------------------------------------------------------- mouths
    _mouth = K.mouth
    def mouth(c, kind, op):
        if op > 0: return _mouth(c, kind, op)
        c.set_source_rgb(*INK); c.set_line_width(6); c.set_line_cap(cairo.LINE_CAP_ROUND)
        if kind == 'grit':                                                                 # Comfort Zone: a smile through gritted teeth
            rr(c, -32, 58, 64, 26, 9); fs(c, WHITE, 6)
            for xx in (-16, 0, 16): c.move_to(xx, 59); c.line_to(xx, 83)
            c.move_to(-31, 71); c.line_to(31, 71); c.set_source_rgb(*INK); c.set_line_width(3.5); c.stroke()
        elif kind == 'teeth':                                                              # clenched, flat: seething
            rr(c, -30, 62, 60, 18, 6); fs(c, WHITE, 6)
            for xx in (-15, 0, 15): c.move_to(xx, 63); c.line_to(xx, 79)
            c.set_source_rgb(*INK); c.set_line_width(3); c.stroke()
        elif kind == 'pout': ell(c, 0, 72, 9, 7); fs(c, MOUTH, 5)
        elif kind == 'gasp': ell(c, 0, 76, 20, 26); fs(c, MOUTH, 6)
        elif kind == 'yawn': ell(c, 0, 78, 16, 30); fs(c, MOUTH, 6); ell(c, 0, 92, 9, 8); c.set_source_rgb(*ROSE); c.fill()
        elif kind == 'drool':
            c.move_to(-30, 60); c.curve_to(-20, 96, 20, 96, 30, 60); c.close_path(); fs(c, MOUTH, 6)
            c.move_to(18, 82); c.curve_to(14, 96, 26, 104, 26, 96); c.curve_to(30, 90, 24, 84, 18, 82); fs(c, TEARB, 3)
        elif kind == 'tongue':
            c.arc(0, 62, 20, .25, math.pi - .25); c.stroke(); ell(c, 6, 84, 10, 12); fs(c, ROSE, 4)
        elif kind == 'zigzag':
            c.move_to(-24, 70)
            for i, xx in enumerate((-14, -4, 6, 16, 24)): c.line_to(xx, 64 if i % 2 == 0 else 76)
            c.stroke()
        elif kind == 'down': c.arc(0, 82, 12, math.pi + .6, 2 * math.pi - .6); c.stroke()
        elif kind == 'smirkl': c.set_line_width(8); c.move_to(20, 70); c.curve_to(0, 74, -18, 70, -30, 56); c.stroke()
        else: return _mouth(c, kind, op)
    K.mouth = mouth

    # ---------------------------------------------------------------- eyes
    def star(c, x, y, r, col):
        c.move_to(x, y - r)
        for i in range(1, 10): a = -math.pi / 2 + i * math.pi / 5; rr_ = r if i % 2 == 0 else r * .45; c.line_to(x + rr_ * math.cos(a), y + rr_ * math.sin(a))
        c.close_path(); fs(c, col, 5)

    def heart(c, x, y, r, col):
        c.move_to(x, y + r * .9); c.curve_to(x - r * 1.6, y - r * .2, x - r * .6, y - r * 1.3, x, y - r * .4)
        c.curve_to(x + r * .6, y - r * 1.3, x + r * 1.6, y - r * .2, x, y + r * .9); c.close_path(); fs(c, col, 5)

    def eye(c, q, kind, gx, blink):
        x, y = q * 42, 8
        if blink and kind not in ('x',): return K.eye_closed(c, q, False)
        if kind == 'dollar':
            ell(c, x, y, 26, 30); fs(c, WHITE, 6)
            c.save(); c.select_font_face('Lilita One'); c.set_font_size(44); e = c.text_extents('$')
            c.move_to(x - e.width / 2 - e.x_bearing, y + 16); c.text_path('$'); c.set_source_rgb(*hx_('1f9d55')); c.fill(); c.restore()
        elif kind == 'heart': heart(c, x, y + 2, 20, RED)
        elif kind == 'star': star(c, x, y, 28, YEL)
        elif kind == 'tiny': ell(c, x, y, 26, 30); fs(c, WHITE, 6); ell(c, x + gx * .3, y, 5, 5); c.set_source_rgb(*INK); c.fill()
        elif kind == 'narrow': ell(c, x + gx * .4, y + 8, 22, 9); c.set_source_rgb(*INK); c.fill()
        elif kind == 'side': K.eye_open(c, q, 26, lid=.45)
        elif kind == 'sleepy': K.eye_open(c, q, gx, lid=.78)
        elif kind == 'tear':
            K.eye_open(c, q, gx); c.move_to(x + q * 14, y + 30); c.curve_to(x + q * 4, y + 52, x + q * 24, y + 60, x + q * 20, y + 44); c.close_path(); fs(c, TEARB, 3)
        elif kind == 'sob':
            K.eye_closed(c, q, False)
            for k_ in (0, 1): c.move_to(x + q * (6 + 18 * k_), y + 18); c.line_to(x + q * (8 + 18 * k_), y + 96)
            c.set_source_rgba(*TEARB, .9); c.set_line_width(9); c.stroke()
        elif kind == 'wink':
            if q < 0: K.eye_closed(c, q, True)
            else: K.eye_open(c, q, gx)
        elif kind == 'x':
            for d in (-1, 1): c.move_to(x - 16, y - 16 * d); c.line_to(x + 16, y + 16 * d)
            c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
        else: return False
        return True

    def hx_(h): return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))

    BLUSH = set()
    _face = K.face
    def face(c, expr, gx=0, blink=False, op=0):
        e, (bl, br), m = K.FACES.get(expr, K.FACES['calm'])
        if e not in ('dollar', 'heart', 'star', 'tiny', 'narrow', 'side', 'sleepy', 'tear', 'sob', 'wink', 'x'):
            _face(c, expr, gx, blink, op)
        else:
            for q, b in ((-1, bl), (1, br)): K.brow(c, q, b); eye(c, q, e, gx, blink)
            if m: K.mouth(c, m, op)
        if expr in BLUSH: K.blush(c)
    K.face = face
    K.FACES_BLUSH = BLUSH

    # ---------------------------------------------------------------- expressions, by family (name: eyes, brows, mouth)
    FAMILIES = {
        'greed': {
            'greedy': ('dollar', ('up', 'up'), 'grin'), 'drooling': ('dollar', ('raised', 'raised'), 'drool'),
            'scheming': ('narrow', ('angry', 'angry'), 'smirk'), 'smug': None, 'smuggrin': ('smug', ('flat', 'up'), 'grin'),
            'eager': ('open', ('up', 'up'), 'grin')},
        'joy': {
            'happy': None, 'bliss': ('shut', ('raised', 'raised'), 'grin'), 'excited': ('big', ('up', 'up'), 'grin'),
            'starstruck': ('star', ('up', 'up'), 'gasp'), 'smitten': ('heart', ('raised', 'raised'), 'smile'),
            'relieved': ('shut', ('raised', 'raised'), 'smile'), 'wink': ('wink', ('flat', 'up'), 'smirk'),
            'cheeky': ('wink', ('raised', 'raised'), 'tongue'), 'proud': ('happy', ('raised', 'raised'), 'grin')},
        'sadness': {
            'sad': ('open', ('sad', 'sad'), 'down'), 'teary': ('tear', ('worried', 'worried'), 'wobble'),
            'sobbing': ('sob', ('sad', 'sad'), 'gasp'), 'deflated': ('sleepy', ('worried', 'worried'), 'flat'),
            'beaten': ('half', ('worried', 'worried'), 'frown'), 'sheepish': None},
        'anger': {
            'annoyed': ('half', ('knit', 'knit'), 'flat'), 'grumpy': ('half', ('angry', 'angry'), 'down'),
            'resent': ('half', ('angry', 'angry'), 'frown'), 'fury': ('open', ('angry', 'angry'), 'frown'),
            'outraged': ('big', ('angry', 'angry'), 'gasp'), 'seething': ('narrow', ('angry', 'angry'), 'teeth'),
            'determined': ('open', ('set', 'set'), 'grit'), 'strain': ('open', ('angry', 'angry'), 'grin')},
        'fear and shock': {
            'shock': None, 'panic': ('tiny', ('worried', 'worried'), 'zigzag'), 'terrified': ('tiny', ('up', 'up'), 'gasp'),
            'aghast': ('big', ('worried', 'worried'), 'wobble'), 'nervous': ('open', ('worried', 'worried'), 'zigzag'),
            'embarrassed': ('open', ('worried', 'worried'), 'wobble'), 'realise': ('big', ('worried', 'worried'), 'flat'),
            'disbelief': ('big', ('raised', 'flat'), 'wobble')},
        'doubt and thought': {
            'suspicious': ('narrow', ('flat', 'raised'), 'flat'), 'sideeye': ('side', ('flat', 'flat'), 'down'),
            'thinking': ('side', ('raised', 'flat'), 'pout'), 'confused': ('open', ('raised', 'worried'), 'zigzag'),
            'doubt': ('open', ('raised', 'flat'), 'meh'), 'critic': ('half', ('flat', 'raised'), 'flat'), 'deadpan': None},
        'forced and tired': {
            'forced': ('open', ('worried', 'worried'), 'grit'), 'bitter': ('half', ('worried', 'worried'), 'smirkl'),
            'desperate': ('open', ('worried', 'worried'), 'grin'), 'bored': ('half', ('flat', 'flat'), 'meh'),
            'sleepy': ('sleepy', ('flat', 'flat'), 'yawn'), 'dizzy': ('spiral', (None, None), 'wobble'),
            'knocked out': ('x', (None, None), 'tongue')},
    }
    for fam in FAMILIES.values():
        for name, parts in fam.items():
            if parts and name not in K.FACES: K.FACES[name] = parts
    BLUSH.update({'smitten', 'cheeky', 'embarrassed'})
    K.FACE_FAMILIES = FAMILIES

FAMILIES = K.FACE_FAMILIES


def sheet(out):
    if 'young' not in K.ERA: K.ERA['young'] = dict(hair=K.HAIR_DARK, volume=1.0, beard=None, glasses=False, streak=False)   # as perfect-date/chars.py
    sys.path.insert(0, os.path.join(HERE, 'every-failure'))
    cw, ch, pad, cols = 240, 300, 14, 9
    rows = sum((len(f) + cols - 1) // cols for f in FAMILIES.values())
    S = cairo.ImageSurface(cairo.FORMAT_RGB24, cols * (cw + pad) + 260, rows * (ch + pad) + 120 + 40 * len(FAMILIES)); c = cairo.Context(S)
    c.set_source_rgb(.93, .9, .86); c.paint()
    def text(s, x, y, size, col=INK):
        c.save(); c.select_font_face('Lilita One'); c.set_font_size(size); e = c.text_extents(s); c.move_to(x - e.width / 2 - e.x_bearing, y + size * .36); c.text_path(s); c.set_source_rgb(*col); c.fill(); c.restore()
    text('HOODYZ FACES LIBRARY: faces_lib.py (opt-in; kit.py untouched)', S.get_width() / 2, 44, 34)
    Y = 100
    for fam, faces in FAMILIES.items():
        for j, part in enumerate(fam.upper().split(' AND ')): text(part + (' AND' if j == 0 and ' AND ' in fam.upper() else ''), 130, Y + ch / 2 - 14 + j * 30, 24)
        names = list(faces)
        for i, name in enumerate(names):
            X = 260 + (i % cols) * (cw + pad); y = Y + (i // cols) * (ch + pad)
            rr(c, X, y, cw, ch, 14); fs(c, (1, .98, .95), 3)
            K.hoodyz_head(c, X + cw / 2, y + 128, .62, era='young', expr=name, blink=False)
            K.hoodyz_head(c, X + cw - 40, y + 44, .62 * 270 / 1080 * 1.5, era='young', expr=name, blink=False)
            text(name, X + cw / 2, y + 256, 22)
        Y += ((len(names) + cols - 1) // cols) * (ch + pad) + 40
    S.write_to_png(out)


if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, 'faces_lib.png')
    sheet(out); print(out, sum(len(f) for f in FAMILIES.values()), 'faces')
