"""Photo Booth covers v1 (13 Dec), rules-covers.md: three different covers, each one emotion / one conflict / one object
and a 2-4 word headline, drawn as vectors from the film's own shot renderers through a cover camera (cover_lib), the
series bar and the caption off, the brand once and small.
  A  ONE PHOTO TOGETHER.  ensemble of reactions after the take-back (s7b): Hoody deadpan to us, Eva laughing, MY AI beaming
  B  WHERE AM I?!         outrage (s5b): Hoody snatches the strip up, every photo is the robot
  C  ONE PHOTO TOGETHER. (v2; v1 ITS PHOTO.) the shove (shot 1, f12): MY AI's elbow pushes Hoody out of his own photo; plain curtain behind
python3 cover_photo_booth.py [--face EXPR] -> cover_A.png, cover_B.png, cover_C.png, cover.png (the pick), stills/cover_checks.png"""
import os, sys, cairo
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import cover_lib as L
from kit import txt, WHITE, YEL, INK, NAVY, rr, fs
X, F, W, H = L.X, L.F, L.W, L.H
PICK = 'C'
CAM_C = (500, 790, 1.22)                      # v2: pulled back, his hair inside the frame, faces nearer a quarter of the width
FACE_C = ['blown']                            # picked from the 120 px face strip (shock, panic, blown, confused, dawning): outrage reads

def title(c, lines, y0, size=150):
    """The film's joke type (Lilita One, ink outline, the series' white / yellow), slightly tilted, on a plain area."""
    c.save(); c.translate(W / 2, y0); c.rotate(-.04)
    for i, (s, col, sz) in enumerate(lines):
        txt(c, s, 0, sum(l[2] for l in lines[:i]) * 1.0, sz, col, lw=16)
    c.restore()

def nosign(fn):
    """The booth's own sign word off for the cover only (rules-covers 1.6: nothing to read under the title)."""
    ot = X.txt; X.txt = lambda c_, s_, *a, **k: None if s_ == 'PHOTO' else ot(c_, s_, *a, **k)
    try: return fn()
    finally: X.txt = ot

def brand(c, y=1730):
    """The brand once, small: the series name in its navy pill."""
    c.save(); c.select_font_face('Lilita One'); c.set_font_size(40); w = c.text_extents('HOODYZ  ·  ME + MY AI').width + 56; c.restore()
    rr(c, W / 2 - w / 2, y - 32, w, 64, 32); fs(c, NAVY, 5); txt(c, 'HOODYZ  ·  ME + MY AI', W / 2, y, 40, WHITE, lw=0)

def cover(v):
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(s)
    if v == 'A':
        r = L.rec(lambda: nosign(lambda: X.shot7('b', ai=(112, None, 6)))); L.shoot(c, r, 470, 830, 1.5)
        title(c, [('ONE PHOTO', WHITE, 140), ('TOGETHER.', YEL, 150)], 400)
    elif v == 'B':
        r = L.rec(lambda: nosign(lambda: X.shot5('b'))); L.shoot(c, r, 450, 790, 1.75)
        title(c, [('WHERE', WHITE, 150), ('AM I?!', YEL, 170)], 380)
    else:
        oh = F.hoody
        if FACE_C[0]: F.hoody = lambda c_, f, pop=0.0, expr='happy', back_drop=0.0: oh(c_, f, pop, FACE_C[0], back_drop)
        try: r = L.rec(lambda: F.booth(12))
        finally: F.hoody = oh
        L.shoot(c, r, CAM_C[0], CAM_C[1], CAM_C[2])
        title(c, [('ONE PHOTO', WHITE, 130), ('TOGETHER.', YEL, 150)], 430)
        F.topbar(c, 'ITS PHOTO')                                # v2 (Tomas A, 13 Dec): the series' bar, as on every Hoodyz cover
        return s
    brand(c)
    return s

def sheet(covers, path):
    """Full size + 120x213 feed + the profile-grid crop (y 240-1680) for each version, the pick marked."""
    fw, fh = 360, 640; gw, gh = 270, 360
    S = cairo.ImageSurface(cairo.FORMAT_RGB24, len(covers) * (fw + gw + 120 + 40) + 20, fh + 70); c = cairo.Context(S)
    c.set_source_rgb(.88, .89, .91); c.paint()
    for i, (v, s) in enumerate(covers):
        x = 20 + i * (fw + gw + 160)
        c.save(); c.translate(x, 20); c.scale(fw / W, fh / H); c.set_source_surface(s); c.paint(); c.restore()
        c.save(); c.translate(x + fw + 10, 20); c.scale(120 / W, 213 / H); c.set_source_surface(s); c.paint(); c.restore()
        c.save(); c.translate(x + fw + 140, 20); c.rectangle(0, 0, gw, gh); c.clip(); c.scale(gw / W, gh / 1440); c.set_source_surface(s, 0, -240); c.paint(); c.restore()
        c.set_source_rgb(0, 0, 0); c.select_font_face('Sans'); c.set_font_size(22)
        c.move_to(x, fh + 52); c.show_text(f'{v}{"  (pick)" if v == PICK else ""}   full · 120 px · grid 1080x1440')
    S.write_to_png(path)

if __name__ == '__main__':
    if '--face' in sys.argv:                                     # the face strip for C: candidates at 120 px
        exprs = sys.argv[sys.argv.index('--face') + 1].split(',')
        S = cairo.ImageSurface(cairo.FORMAT_RGB24, len(exprs) * 150 + 20, 330); c = cairo.Context(S); c.set_source_rgb(.88, .89, .91); c.paint()
        for i, e in enumerate(exprs):
            FACE_C[0] = e; s = cover('C')
            c.save(); c.translate(20 + i * 150, 10); c.scale(120 / W, 213 / H); c.set_source_surface(s); c.paint(); c.restore()
            c.set_source_rgb(0, 0, 0); c.set_font_size(16); c.move_to(20 + i * 150, 250); c.show_text(e)
        S.write_to_png(os.path.join(HERE, 'stills', 'cover_faces.png')); sys.exit(0)
    out = []
    for v in 'ABC':
        s = cover(v); s.write_to_png(os.path.join(HERE, f'cover_{v}.png')); out.append((v, s))
        if v == PICK: s.write_to_png(os.path.join(HERE, 'cover.png'))
    sheet(out, os.path.join(HERE, 'stills', 'cover_checks.png'))
    from PIL import Image
    im = Image.open(os.path.join(HERE, 'cover.png')); print('cover.png', im.size, os.path.getsize(os.path.join(HERE, 'cover.png')), 'bytes')
