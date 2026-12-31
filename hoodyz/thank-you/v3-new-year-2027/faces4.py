"""Hoody's faces and everybody's speaking mouths (31 Dec, Tomas: "lip sync, look in the repo; we have better examples").
Faces: the series' own expression sheet, made-me-rich/v4/src/02_hoody.js (cast/RICH_v4_Hoody.png), its eyes, brows and mouths redrawn in cairo at its own numbers, on the
canon head. The shout is Photo Booth's (life.py 'blown'). Mouths: docs/rules-lipsync.md, the Day One set (M C E A O U F) and two more this film needed: S (teeth together: s z t d) and T (the tongue: th l n), timed by phones.json (align.py)."""
import json, math, os, cairo
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
INK = (.07, .08, .13); hx = lambda h: tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
LIPS, TONGUE, ROSE, WHITE, SKIN = hx('8b2e3c'), hx('fa8794'), (1, .45, .42), (1, 1, 1), hx('ffdcb8')
def ell(c, x, y, a, b): c.new_path(); c.save(); c.translate(x, y); c.scale(max(a, .01), max(b, .01)); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
def fill(c, col, lw=0):
    c.set_source_rgb(*col); (c.fill_preserve if lw else c.fill)()
    if lw: pen(c, lw)
def pen(c, w, col=INK): c.set_source_rgb(*col); c.set_line_width(w); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
def q(c, x0, y0, x1, y1, x2, y2, move=True):                                        # a quadratic, as in the sheet
    if move: c.move_to(x0, y0)
    c.curve_to(x0 + 2 / 3 * (x1 - x0), y0 + 2 / 3 * (y1 - y0), x2 + 2 / 3 * (x1 - x2), y2 + 2 / 3 * (y1 - y2), x2, y2)

# ---------------------------------------------------------------- the speaking mouths
SIZE = {'A': (13, 11.5), 'E': (15.5, 6.5), 'O': (9, 10.5), 'U': (7, 7.2), 'C': (11.5, 5), 'F': (11, 4.5), 'S': (13, 4.6), 'T': (11, 6)}
def hole(c, w, h, cv):                                                              # cv 1 smiling, 0 plain, -1 angry or sad: where the corners sit
    y = -cv * h * .55; k = .56; c.new_path(); c.move_to(-w, y)
    c.curve_to(-w, y - (h + y) * k - 1, -w * k, -h, 0, -h); c.curve_to(w * k, -h, w, y - (h + y) * k - 1, w, y)
    c.curve_to(w, y + (h - y) * k + 1, w * k, h, 0, h); c.curve_to(-w * k, h, -w, y + (h - y) * k + 1, -w, y); c.close_path()
def say(c, code, jaw=1., cv=0., k=1., col=LIPS, ink=INK, teeth=WHITE, tongue=TONGUE, lw=3.6):
    if code == 'M':
        w = 10 * k; c.new_path(); q(c, -w, -cv * 2.5, 0, cv * 5, w, -cv * 2.5); pen(c, lw + .6, ink); return
    w, h = SIZE[code]; w, h = w * k, h * k * (jaw if code in 'AEOCTSU' else 1)
    hole(c, w, h, cv); c.set_source_rgb(*col); c.fill(); c.save(); hole(c, w, h, cv); c.clip()
    if code in 'AO' and tongue: ell(c, 0, h * 1.02, w * .62, h * .55); fill(c, tongue)
    if code in 'AECF' and teeth: ell(c, 0, -h * 1.05, w * 1.05, h * {'A': .55, 'E': .95, 'C': .85, 'F': 1.25}[code]); fill(c, teeth)
    if code == 'E' and teeth: c.rectangle(-w, h * .45, 2 * w, h); fill(c, teeth)
    if code == 'S' and teeth: c.rectangle(-w, -h, 2 * w, 2 * h); fill(c, teeth); c.move_to(-w, 0); c.line_to(w, 0); pen(c, 1.8, ink)   # s z t d: teeth together
    if code == 'T':                                                                  # th l n: the tongue comes up behind the upper teeth
        if tongue: ell(c, 0, h * .35, w * .62, h * .62); fill(c, tongue)
        if teeth: ell(c, 0, -h * 1.05, w * 1.05, h * .62); fill(c, teeth)
    c.restore(); hole(c, w, h, cv); pen(c, lw, ink)
    if code == 'F': c.new_path(); q(c, -w * .8, h * .55, 0, h * 1.5, w * .8, h * .55); pen(c, lw * .8, ink)

MAP = {**{x: 'A' for x in 'aæɐɑʌ'}, **{x: 'E' for x in 'ɛeɪiᵻ'}, **{x: 'O' for x in 'oɔ'}, **{x: 'U' for x in 'uʊwɹɜɚ'}, **{x: 'M' for x in 'mbp'}, **{x: 'F' for x in 'fv'}, **{x: 'S' for x in 'sztd'}, **{x: 'T' for x in 'θðln'}}
def track(line, loud, lead=2, fps=30):
    """film frame -> (shape, jaw): the picture leads by 2 frames, a shape holds 2 frames or more, m b p f are never lost, the mouth is shut 3 frames after the voice"""
    P = json.load(open(os.path.join(HERE, 'phones.json')))[line]; on = sorted(f for f, v in loud.items() if v > 0); end = max((on[-1] + 1) / fps, [p for p in P if p[0].isalpha()][-1][1] + .13); seq = []; early = None
    for ch, a, b in P:
        if ch in 'ˈˌ': early = a                                                     # a stress mark's time belongs to the vowel after it, a length mark's and a gap's to the sound before
        elif ch == 'ː' or (ch == ' ' and seq and b - a < .12): seq[-1][2] = min(b, end)
        elif ch.isalpha(): seq.append([MAP.get(ch, 'C') if ch != 'h' else '', a if early is None else early, min(b, end)]); early = None
    for i, s in enumerate(seq):
        if s[0] == '': s[0] = seq[i + 1][0]                                          # h takes the mouth of its vowel
    f0 = int(round(seq[0][1] * fps)) - lead; n = int(round(end * fps)) - lead - f0; out = []
    for i in range(n):
        t0, t1 = (f0 + i + lead) / fps, (f0 + i + 1 + lead) / fps; w = {}
        for s, a, b in seq:
            o = min(b, t1) - max(a, t0)
            if o > 0: w[s] = w.get(s, 0) + o * {'M': 1.2, 'F': 1.2, 'A': 1.5, 'O': 1.5, 'E': 1.3, 'U': 1.3, 'C': .7, 'S': .9, 'T': .9}[s]
        out.append(max(w, key=w.get) if w else (out[-1] if out else 'C'))
    for s, a, b in seq:                                                              # shut lips: two frames, whatever the neighbours lose
        if s in 'MF':
            i = min(max(0, int(round((a + b) / 2 * fps)) - lead - f0 - 1), n - 2); out[i] = out[i + 1] = s
    for _ in range(3):                                                               # a shape held one frame merges into a neighbour; between two shut lips it stays
        for i in range(n):
            L, R = (out[i - 1] if i else None), (out[i + 1] if i < n - 1 else None)
            if out[i] in 'MF' or out[i] in (L, R): continue
            o = [x for x in (R, L) if x and x not in 'MF']
            if o: out[i] = o[0]
    T = {f0 + i: (s, round((.72 + .5 * loud.get(f0 + i + lead, 0.)) * 20) / 20) for i, s in enumerate(out)}
    T[f0 + n] = T[f0 + n + 1] = ('M', 1.); return T

# ---------------------------------------------------------------- the faces: (eyes, left brow (y, angle, arch), right brow, mouth, blush, the voice's corners and size)
FACE = {'terrified': ('white', (-27, .16, 12), (-27, -.16, 12), 'fear', 0, -.6, 1.), 'shock': ('wide', (-25, .13, 10), (-25, -.13, 10), 'o', 0, 0, 1.),
        'hopeful': ('spark', (-23, -.12, 9), (-23, .12, 9), 'open', 1, .8, 1.), 'proud': ('joy', (-20, -.02, 7), (-20, .02, 7), 'laugh', 1, .9, 1.),
        'relieved': ('rest', (-17, -.25, 5), (-17, .25, 5), 'soft', 1, .3, 1.35), 'calm': ('plain', (-19, -.08, 7), (-19, .08, 7), 'smile', 1, .5, 1.),
        'doubt': ('plain', (-15, .12, 4), (-25, .12, 8), 'pinch', 0, 0, 1.), 'realise': ('white', (-25, .05, 9), (-25, -.05, 9), 'thin', 0, -.3, 1.),
        'aghast': ('white', (-20, -.34, 7), (-20, .34, 7), 'wave', 0, -.5, 1.), 'panic': ('white', (-22, -.3, 9), (-22, .3, 9), 'grit', 0, -.5, 1.),
        'sheepish': ('spark', (-18, -.37, 5), (-18, .37, 5), 'side', 0, -.2, 1.), 'forced': ('plead', (-19, -.46, 6), (-19, .46, 6), 'wobble', 1, -.35, 1.05),
        'happy': ('joy', (-19, -.02, 6), (-19, .02, 6), 'laugh', 1, .9, 1.), 'smuggrin': (None, (-18, -.1, 5), (-24, .15, 8), 'laugh', 0, .9, 1.),
        'shout': ('rage', (-13, .42, -2), (-13, -.42, -2), 'bark', 0, -.55, 1.85), 'shutup': ('rage', (-11, .42, -2), (-11, -.42, -2), 'grind', 0, -.5, 1.4)}
def eye(c, kind, d, dx, dy, f):
    x = d * 28
    if kind == 'joy': c.new_path(); q(c, x - 13, 9, x, -14, x + 13, 9); pen(c, 5.2); return
    if kind in ('rest', 'blink'): c.new_path(); q(c, x - 14, 4, x, 13, x + 14, 4); pen(c, 4.6); return
    if kind == 'white':
        ell(c, x, 5, 20, 23); fill(c, WHITE, 4); j = .8 * math.sin(f * 2.1 + d); ell(c, x + dx * .75 + j, 5 + dy, 6.6, 8); fill(c, INK); ell(c, x + dx * .75 - 2 + j, 2 + dy, 2, 2); fill(c, WHITE); return
    k = {'wide': 1.18, 'spark': 1.12, 'plead': 1.34, 'plain': 1.0, 'rage': 1.02}[kind]; X, Y = x + dx * .7, 4 + dy * .66
    if kind == 'rage':                                                               # the lid cuts the eye down toward the nose
        ell(c, x + dx * .3, 4, 17, 17); fill(c, WHITE, 4); ell(c, X, 5, 7.5, 9); fill(c, INK); ell(c, X - 2.5, 1.5, 2.2, 2.2); fill(c, WHITE)
        c.save(); ell(c, x + dx * .3, 4, 19, 19); c.clip(); c.translate(x + dx * .3, -5); c.rotate(d * -.42); c.rectangle(-24, -24, 48, 24); fill(c, SKIN); c.move_to(-17, 0); c.line_to(17, 0); pen(c, 4.4); c.restore(); return
    ell(c, X, Y, 11.5 * k, 14 * k); fill(c, INK); ell(c, X - 3 * k, Y - 5 * k, 3.4 * k, 3.4 * k); fill(c, WHITE)
    if kind in ('spark', 'plead'): ell(c, X + 4 * k, Y + 4 * k, 2.1 * k, 2.1 * k); fill(c, WHITE)
    if kind == 'plead':                                                              # wet: a light rim at the bottom of the eye
        c.save(); ell(c, X, Y, 11.5 * k, 14 * k); c.clip(); ell(c, X, Y + 15 * k, 10 * k, 5.5 * k); fill(c, hx('58c7ff')); c.restore()
def rest(c, m, f):
    c.new_path()
    if m == 'smile': q(c, -14, 33, 0, 49, 14, 33); pen(c, 4)
    elif m == 'soft': q(c, -13, 35, 0, 46, 13, 35); pen(c, 4)
    elif m == 'thin': c.move_to(-9, 39); c.line_to(9, 39); pen(c, 4)
    elif m == 'pinch': ell(c, 3, 38, 5.5, 4.6); fill(c, LIPS, 3)
    elif m == 'o': ell(c, 0, 41, 8.5, 11); fill(c, LIPS, 3.6)
    elif m in ('wave', 'side'): j = .8 * math.sin(f * 1.7); q(c, -12, 39 + j, -7, 33, -1, 38); q(c, -1, 38, 6, 43, 12, 36 - j, False); pen(c, 4)
    elif m == 'wobble': j = 1.2 * math.sin(f * 1.5); q(c, -11, 41, -6, 34 + j, 0, 38); q(c, 0, 38, 6, 42 - j, 11, 38, False); pen(c, 4)
    elif m in ('open', 'laugh'):
        k = 1. if m == 'laugh' else .8; c.save(); c.translate(0, 32); c.scale(k, k)
        def d(): c.new_path(); c.move_to(-20, -2); c.line_to(20, -2); q(c, 20, -2, 18, 21, 0, 21, False); q(c, 0, 21, -18, 21, -20, -2, False); c.close_path()
        d(); fill(c, LIPS); c.save(); d(); c.clip(); ell(c, 0, 19, 12, 8); fill(c, TONGUE); c.rectangle(-22, -4, 44, 7); fill(c, WHITE); c.restore(); d(); pen(c, 4); c.restore()
    elif m == 'fear':                                                                # open, the corners pulled down, the lip trembling
        j = .7 * math.sin(f * 2.3); c.save(); c.translate(0, 42); say(c, 'A', .95 + .05 * j, -.7, 1.); c.restore()
    elif m in ('grit', 'grind'):
        w, h = (15, 5.5) if m == 'grit' else (19, 8); j = .6 * math.sin(f * 2.6); c.save(); c.translate(0, 40 + j); hole(c, w, h, -.6); fill(c, WHITE, 4); hole(c, w, h, -.6); c.clip()
        for x in (-w * .5, 0, w * .5): c.move_to(x, -h); c.line_to(x, h)
        c.move_to(-w, 0); q(c, -w, 1.5, 0, -1.5, w, 1.5, False); pen(c, 1.9); c.restore()
    elif m == 'bark': c.save(); c.translate(0, 41); say(c, 'C', 1., -.55, 1.3); c.restore()
def face(c, name, g=0., gy=0., blink=False, talk=None, f=0, shades=False):
    """in the canon head's units (kit.py: the face is 200 wide; the sheet's is 136)"""
    e, L, R, m, blush, cv, k = FACE[name]; c.save(); c.scale(1.47, 1.47); c.translate(0, -1); dx = g * .34
    if name in ('shout', 'shutup'):
        for d in (-1, 1): ell(c, d * 40, 24, 20, 13); c.set_source_rgba(.92, .16, .2, .34); c.fill()
    if blush and not shades:
        for d in (-1, 1): ell(c, d * 45, 24, 10.5, 5.5); c.set_source_rgba(*ROSE, .42); c.fill()
    for d, b in ((-1, L), (1, R)):
        x = d * 28 + dx * .33
        if not shades and e: eye(c, 'blink' if blink and e not in ('joy', 'rest', 'white') else e, d, dx, gy, f)
        if not shades: c.save(); c.translate(x, b[0]); c.rotate(b[1]); c.new_path(); q(c, -12.5, 0, 0, -b[2], 12.5, 0); pen(c, 5.6 if e in ('white', 'rage') else 4.8); c.restore()
    c.translate(dx * .6, 0)
    if talk and name == 'shout' and talk[0] in 'CET': talk = (talk[0], talk[1] * 1.35)       # a shout keeps the jaw down on the small sounds too
    if talk: c.save(); c.translate(0, 38 + (3 if k > 1.3 else 0)); say(c, talk[0], talk[1], cv, k); c.restore()
    else: rest(c, m, f)
    c.restore()
