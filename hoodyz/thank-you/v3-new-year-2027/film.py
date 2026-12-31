"""Thank You v3, New Year 2027. v2 (../v2) is imported and untouched: same story, voices, sound, timing and loop. Changes:
1 the bar reads HAPPY 2027 for the whole film (v2: HIS THANKS).
2 the 3:12 AM shot: HAPPY NEW YEAR 2027 replaces 10 YEARS AGO; fireworks and confetti behind the characters, this shot only.
3 the toaster wears a party hat in every shot, on its right corner (clear of the toast and of the I REMEMBER tail).
4 the rewind: 2037 held 7 frames, then 2027 (5), 2024 (3) (v2: 2037, 2032, 2028, 2024, equal steps). Still 15 frames.
Usage: python3 film.py stills OUTDIR"""
import sys, os, math, random, importlib.util, cairo
HERE = os.path.dirname(os.path.abspath(__file__)); V2 = os.path.join(HERE, '..', 'v2')
_s = importlib.util.spec_from_file_location('ty_v2_film', os.path.join(V2, 'film.py')); F = importlib.util.module_from_spec(_s); _s.loader.exec_module(F)
R, Vv, SC, hx, fs, rr, ell, YEL, WHITE, RED, INK = F.R, F.Vv, F.SC, F.hx, F.fs, F.rr, F.ell, F.YEL, F.WHITE, F.RED, F.INK
START, SHOTS, NF, SAFE, BOXES = F.START, F.SHOTS, F.NF, F.SAFE, F.BOXES

# 1 ---- the bar
F.topbar = lambda c, pill=None: SC.topbar(c, 'HAPPY 2027')

# 3 ---- the party hat: part of the toaster's own drawing, so it follows every walk, hop and scale
HATS = []                                                     # hat tip, screen px, this frame
HX, HY, HROT = 76, -70, .30
def hat(c):
    c.save(); c.translate(HX, HY); c.rotate(HROT)
    c.move_to(-40, 0); c.line_to(0, -104); c.line_to(40, 0); c.curve_to(20, 12, -20, 12, -40, 0); c.close_path()
    c.save(); c.clip_preserve(); c.set_source_rgb(*hx('ff4fa0')); c.paint()
    c.new_path(); c.set_source_rgb(*YEL); c.set_line_width(13)
    for y in (-78, -46, -14): c.move_to(-50, y + 14); c.line_to(50, y - 14); c.stroke()
    c.restore()
    c.move_to(-40, 0); c.line_to(0, -104); c.line_to(40, 0); c.curve_to(20, 12, -20, 12, -40, 0); c.close_path()
    c.set_source_rgb(*INK); c.set_line_width(8); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
    ell(c, 0, -106, 15, 15); fs(c, WHITE, 6)
    HATS.append(c.user_to_device(0, -106)); c.restore()
_toaster = R.toaster
def toaster(c, x, y, s, *a, **k):
    _toaster(c, x, y, s, *a, **k); c.save(); c.translate(x, y); c.scale(s, s); hat(c); c.restore()
R.toaster = toaster

# 4 ---- the rewind
_D, _Rtxt = R.D, R.txt
def D(c, f):
    r = f - 165; yr = '2037' if r < 7 else '2027' if r < 12 else '2024'
    R.txt = lambda c, t, *a, **k: _Rtxt(c, yr, *a, **k)
    try: _D(c, f)
    finally: R.txt = _Rtxt
R.D = D

# 2 ---- New Year's night, 3:12 AM
COL = [hx(h) for h in ('ffd84a', 'ff4fa0', '58e0ff', 'ffffff', '8dff8a')]
BURSTS = [(120, 690, 0, 190, 0), (955, 960, 5, 200, 1), (700, 95, 11, 170, 2), (110, 1180, 19, 170, 4), (985, 640, 23, 170, 0)]
def party(c, r):
    for x, y, t0, rad, ci in BURSTS:
        u = (r - t0) / 22
        if not 0 <= u <= 1: continue
        o = 1 - (1 - u) ** 3; a = 1 - u ** 2; c.set_line_cap(cairo.LINE_CAP_ROUND)
        for i in range(12):
            th = i * math.pi / 6; q = rad * o; p = q * (.45 + .4 * u); dy = 40 * u * u
            c.move_to(x + p * math.cos(th), y + p * math.sin(th) + dy); c.line_to(x + q * math.cos(th), y + q * math.sin(th) + dy)
            c.set_source_rgba(*COL[ci], a); c.set_line_width(10); c.stroke()
    rnd = random.Random(27)
    for i in range(46):
        x, y, v, w, ph = rnd.uniform(0, 1080), rnd.uniform(-100, 1440), rnd.uniform(5, 9), rnd.uniform(.12, .3), rnd.uniform(0, 6)
        c.save(); c.translate(x + 14 * math.sin(r * w + ph), (y + r * v) % 1500 - 40); c.rotate(ph + r * w); c.scale(1, .35 + .65 * abs(math.cos(r * w + ph)))
        c.rectangle(-11, -7, 22, 14); c.set_source_rgb(*COL[i % 5]); c.fill(); c.restore()
_Hs, _Ftxt, _bg = F.Hs, F.txt, Vv.bg
def Hs(c, f, r):
    def bg(c2, *a, **k): _bg(c2, *a, **k); party(c2, r)
    def txt(c2, t, x, y, size, col, **k):
        if t == '3:12 AM': return _Ftxt(c2, t, x, 424, 84, col, **k)
        if t == '10 YEARS AGO':
            t, y, size = 'HAPPY NEW YEAR 2027', 508, 74
            c2.save(); c2.select_font_face('Lilita One'); c2.set_font_size(size); w = c2.text_extents(t).width; c2.restore()
            BOXES.append((t, x - w / 2 - 8, y - 38, x + w / 2 + 8, y + 38)); return _Ftxt(c2, t, x, y, size, YEL, lw=16)
        return _Ftxt(c2, t, x, y, size, col, **k)
    Vv.bg, F.txt, R.toaster = bg, txt, _toaster
    try: _Hs(c, f, r)
    finally: Vv.bg, F.txt, R.toaster = _bg, _Ftxt, toaster
    c.save()                                                  # the hat last, in front of the flying toast, with the shot's own shake
    if r < 6: c.translate(Vv.noise(f, 1) * (6 - r) * 5, Vv.noise(f, 2) * (6 - r) * 5)
    c.translate(830, 1320); c.scale(.95, .95); hat(c); c.restore()
F.Hs = Hs

def draw(f): HATS.clear(); return F.draw(f)
STILLS = [(0, '1_frame_0'), (START['D'] + 10, '2_rewind_2027'), (START['H'] + 24, '3_3-12_AM'), (START['I'] + 45, '4_I_remember'), (NF - 1, '5_last_frame')]
if __name__ == '__main__':
    out = sys.argv[2] if len(sys.argv) > 2 else '.'; os.makedirs(out, exist_ok=True)
    for f, n in STILLS: draw(f).write_to_png(os.path.join(out, n + '.png'))
