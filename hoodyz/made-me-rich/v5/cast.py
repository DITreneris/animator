"""My AI Made Me Rich v5 - the cast line-up (character sheets, step 1). Rigs from the repo, nothing redrawn:
Hoody and Eva = comfort-zone/cast_cz2 (hoody2, eva2; hands from the uptimez canon's hands_ps), MY AI = perfect-date/characters/myai.py,
the cat = comfort-zone/stage_v9.cat. The two women: women.py (v6, 13 Dec): built from Eva's construction (series parts), their own
hair, dress, earrings, stance and prop; eva2 itself is not touched. (v5's recoloured eva2 with feathers and bunny ears is retired.)

Scales are measured, not guessed (rig heights at s=1: Hoody 819 px, Eva 826, MY AI 464, the cat 182):
the size rule Hoody = Eva = 740 px standing, MY AI = 0.6 of it (444), the cat as in Comfort Zone (0.216 of Hoody).

  python3 cast.py   -> cast/mmr5_lineup.png (colour, black silhouettes, 270 px), cast/mmr5_door_test.png (+ _270)"""
import os, sys, math, cairo
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); CZ = os.path.join(HERE, '..', '..', 'comfort-zone')
sys.path.insert(0, CZ); _cwd = os.getcwd(); os.chdir(CZ)
import stage_v9 as ST                                                    # the Comfort Zone V9 cast wiring (untouched)
os.chdir(_cwd); sys.path.insert(0, HERE)
import scene as SC
from frame0 import INK, hx, ell, fs, rr
CV, AI = ST.CV, ST.AI
OUT = os.path.join(HERE, 'cast'); os.makedirs(OUT, exist_ok=True)

H_STAND = 740
HS = H_STAND / 819.; ES = H_STAND / 826.; AS = .6 * H_STAND / 464.; CS = .216 * H_STAND / 182.

# the two women: eva2 recoloured (exact rig colours -> theirs)
EVA_COLS = dict(dress=(255, 207, 46), fold=(206, 159, 21), hair=(59, 36, 22), skin=(232, 180, 140), sash=(51, 191, 255))
GOWN = False                                                           # the floor-length gown drawn over the rig covered her hand on the hip (3 tries): off until a rig flag decides
WOMEN = {'A': dict(dress='d8263f', fold='a3122b', hair='f2c14e', skin='f0c19a', sash='ffd23f', do='curls', costume='showgirl'),  # red sequin gown, feathers
         'B': dict(dress='14a37a', fold='0c7556', hair='1d1a24', skin='a9704e', sash='ffd23f', do='straight', costume='hostess')}   # emerald, bunny ears, bow tie
# Tomas 13 Dec (pick 1a): one showgirl, one hostess; both covered, the series' proportions; their difference is the silhouette above the head.

def hair_behind(c, x, gy, s, do, col):
    """Her own hair silhouette, drawn before the rig: wider than Eva's curls (A) or tall above the head (B)."""
    hy = gy - 690 * s
    if do == 'curls':
        for dx, dy, r in ((-112, 10, 62), (112, 10, 62), (-128, 92, 54), (128, 92, 54), (-100, 160, 44), (100, 160, 44), (0, -70, 80), (-70, -46, 64), (70, -46, 64)):
            ell(c, x + dx * s, hy + dy * s, r * s, r * s); fs(c, col, max(3, 6 * s))
    else:
        rr(c, x - 104 * s, hy - 40 * s, 208 * s, 230 * s, 70 * s); fs(c, col, max(3, 6 * s))       # straight hair to the shoulders

def costume_behind(c, x, gy, s, kind):
    """What sticks up above the head, drawn before the rig (its hair hides the base): feathers or bunny ears."""
    hy = gy - 690 * s
    if kind == 'showgirl':
        cols = [hx('ffd23f'), hx('ff8fc4'), hx('fff4dc'), hx('ff8fc4'), hx('ffd23f'), hx('ff8fc4'), hx('fff4dc')]
        for i, a in enumerate(range(-66, 67, 22)):
            c.save(); c.translate(x, hy - 96 * s); c.rotate(math.radians(a)); ell(c, 0, -120 * s, 30 * s, 118 * s); fs(c, cols[i], max(3, 6 * s))
            c.move_to(0, -10 * s); c.line_to(0, -220 * s); c.set_source_rgba(.7, .5, .1, .6); c.set_line_width(3 * s); c.stroke(); c.restore()
    else:
        for q in (-1, 1):
            c.save(); c.translate(x + q * 46 * s, hy - 104 * s); c.rotate(q * .2)
            ell(c, 0, -96 * s, 34 * s, 104 * s); fs(c, hx('1d1a24'), max(3, 6 * s)); ell(c, 0, -90 * s, 16 * s, 76 * s); c.set_source_rgb(*hx('ff9db8')); c.fill(); c.restore()

def costume_front(c, x, gy, s, kind, w):
    """Drawn after the rig: the showgirl's jewel band and floor-length gown, the hostess's bow tie."""
    hy = gy - 690 * s; sh_y = hy + 112 * s
    if kind == 'showgirl':
        rr(c, x - 92 * s, hy - 118 * s, 184 * s, 30 * s, 14 * s); fs(c, hx('ffd23f'), max(3, 5 * s))      # the jewel band at the hairline
        ell(c, x, hy - 103 * s, 15 * s, 15 * s); fs(c, hx('3fd0ff'), max(2, 4 * s))
        if not GOWN: return
        c.move_to(x - 78 * s, gy - 356 * s); c.line_to(x + 78 * s, gy - 356 * s); c.line_to(x + 182 * s, gy - 12 * s); c.line_to(x - 182 * s, gy - 12 * s); c.close_path()
        c.set_source_rgb(*hx(w['dress'])); c.fill()                                                         # the gown to the floor (covered), one piece with the bodice:
        c.move_to(x - 78 * s, gy - 356 * s); c.line_to(x - 182 * s, gy - 12 * s); c.line_to(x + 182 * s, gy - 12 * s); c.line_to(x + 78 * s, gy - 356 * s)   # no seam at the old hem
        c.set_source_rgb(*INK); c.set_line_width(max(3, 6 * s)); c.stroke()
        for i in range(-2, 3): c.move_to(x + i * 22 * s, gy - 330 * s); c.line_to(x + i * 62 * s, gy - 20 * s); c.set_source_rgb(*hx(w['fold'])); c.set_line_width(4 * s); c.stroke()
        import random; r = random.Random(3)
        for _ in range(26): ell(c, x + r.uniform(-150, 150) * s, gy - r.uniform(30, 190) * s, 3 * s, 3 * s); c.set_source_rgb(.85, .95, 1); c.fill()
    else:
        for q in (-1, 1):
            c.move_to(x, sh_y + 16 * s); c.line_to(x + q * 30 * s, sh_y + 2 * s); c.line_to(x + q * 30 * s, sh_y + 30 * s); c.close_path(); fs(c, hx('1d1a24'), max(2, 4 * s))
        ell(c, x, sh_y + 16 * s, 8 * s, 8 * s); fs(c, hx('1d1a24'), max(2, 3 * s))
        for q in (-1, 1): c.move_to(x + q * 6 * s, sh_y - 4 * s); c.line_to(x + q * 26 * s, sh_y + 6 * s); c.set_source_rgb(1, 1, 1); c.set_line_width(5 * s); c.stroke()   # the white collar

import women as WM                                                       # the two women, v6 (film-local rig from the series' parts)
def woman(c, x, gy, s, key): WM.woman(c, x, gy, s, key)

CAST = [('HOODY', lambda c, x, gy, k: CV.hoody2(c, x, gy, HS * k, 'calm', 'light')),
        ('EVA', lambda c, x, gy, k: CV.eva2(c, x, gy, ES * k)),
        ('MY AI', lambda c, x, gy, k: AI.myai(c, x, gy, AS * k)),
        ('THE CAT', lambda c, x, gy, k: ST.cat(c, x, gy, CS * k, 'awake')),
        ('WOMAN A', lambda c, x, gy, k: woman(c, x, gy, ES * k, 'A')),
        ('WOMAN B', lambda c, x, gy, k: woman(c, x, gy, ES * k, 'B'))]

def layer(fn, w, h):
    S = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h); fn(cairo.Context(S)); return S

def silhouette(S):
    a = np.ndarray((S.get_height(), S.get_stride() // 4, 4), np.uint8, S.get_data()); a[..., :3] = 0; S.mark_dirty(); return S

def lineup():
    step, gy, Wd, Hd = 360, 1080, 360 * 6 + 300, 2580; X0 = 300
    S = cairo.ImageSurface(cairo.FORMAT_RGB24, Wd, Hd); c = cairo.Context(S); c.set_source_rgb(*hx('fff4e6')); c.paint()
    def title(t, y, size=46): c.select_font_face('Lilita One'); c.set_font_size(size); c.move_to(60, y); c.set_source_rgb(*hx('1b2440')); c.show_text(t)
    title('MY AI MADE ME RICH v5  -  CAST LINE-UP  (size rule: Hoody = Eva = 740 px, MY AI = 0.6)', 80)
    for hgt, lab in ((H_STAND, '740 Hoody, Eva'), (.6 * H_STAND, '444 MY AI 0.6')):                 # the ruler lines
        c.move_to(40, gy - hgt); c.line_to(Wd - 40, gy - hgt); c.set_source_rgba(.85, .2, .3, .7); c.set_line_width(3); c.set_dash([16, 10]); c.stroke(); c.set_dash([])
        c.select_font_face('DejaVu Sans', 0, 1); c.set_font_size(22); c.move_to(40, gy - hgt - 12); c.show_text(lab)
    c.move_to(40, gy); c.line_to(Wd - 40, gy); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    for i, (nm, fn) in enumerate(CAST):
        x = X0 + step / 2 + i * step
        ell(c, x, gy + 4, 110 if nm != 'THE CAT' else 70, 14); c.set_source_rgba(0, 0, .05, .2); c.fill()
        fn(c, x, gy, 1.0)
        c.select_font_face('Lilita One'); c.set_font_size(38); e = c.text_extents(nm); c.move_to(x - e.width / 2, gy + 70); c.set_source_rgb(*hx('1b2440')); c.show_text(nm)
    # black silhouettes, same scale
    title('SILHOUETTES (every figure must read as a different person)', gy + 170, 34)
    gy2 = gy + 1000
    for i, (nm, fn) in enumerate(CAST):
        x = X0 + step / 2 + i * step
        L = silhouette(layer(lambda lc: fn(lc, x, gy2, 1.0), Wd, Hd)); c.set_source_surface(L, 0, 0); c.paint()
    c.move_to(40, gy2); c.line_to(Wd - 40, gy2); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    # the colour line-up at feed size, inset bottom right
    title('the colour row at feed scale (270/1080):', gy2 + 120, 30)
    return S, gy2

def door_test():
    """G2 preview of the hardest scale: Eva, the two women and MY AI at the casino door (depth CASINO_K), in the street set."""
    S, _ = SC.draw('street'); c = cairo.Context(S); k = SC.CASINO_K; gy = SC.CASINO_BASE
    for x, fn in ((790, CAST[1][1]), (842, CAST[2][1]), (885, CAST[4][1]), (930, CAST[5][1])):
        fn(c, x, gy, k)
    return S

if __name__ == '__main__':
    S, gy2 = lineup()
    row = cairo.ImageSurface(cairo.FORMAT_RGB24, S.get_width(), 1000); rc = cairo.Context(row); rc.set_source_surface(S, 0, -140); rc.paint()   # the colour row only
    k = 270. / 1080; T = cairo.ImageSurface(cairo.FORMAT_RGB24, int(row.get_width() * k), int(1000 * k)); tc = cairo.Context(T); tc.scale(k, k)
    tc.set_source_surface(row, 0, 0); tc.get_source().set_filter(cairo.FILTER_BEST); tc.paint()                               # at the scale a 1080 frame has on a 270 px phone tile
    c = cairo.Context(S); c.set_source_surface(T, 60, gy2 + 150); c.paint()
    c.select_font_face('DejaVu Sans', 0, 1); c.set_font_size(22); c.move_to(60 + T.get_width() + 30, gy2 + 260); c.set_source_rgb(.2, .2, .3)
    c.show_text('(scale 270/1080: a full-height figure in a 1080 frame, seen in the feed)')
    S.write_to_png(os.path.join(OUT, 'mmr5_lineup.png'))
    D = door_test(); D.write_to_png(os.path.join(OUT, 'mmr5_door_test.png')); SC.small(D, 270).write_to_png(os.path.join(OUT, 'mmr5_door_test_270.png'))
    print('elbow inner angles:', WM.ANGLES)
    print('scales: Hoody %.3f  Eva %.3f  MY AI %.3f  cat %.3f  casino depth %.2f' % (HS, ES, AS, CS, SC.CASINO_K))
