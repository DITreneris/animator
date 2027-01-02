"""Dead zones over the whole film. Text boxes must sit in x 60-960, y 210-1600.
Also flags TikTok / Shorts chrome overlaps. Writes deadzones.png.
"""
import os, sys, cairo
import film as F

TT = dict(top=150, rail=(960, 600, 1480), bottom=1480)
SH = dict(top=120, rail=(890, 1000, 1540), bottom=1540)

def hits(b, z):
    s, x0, y0, x1, y1 = b
    r = []
    if y0 < z['top']:
        r.append('top')
    if x1 > z['rail'][0] and y1 > z['rail'][1] and y0 < z['rail'][2]:
        r.append('rail')
    if y1 > z['bottom']:
        r.append('bottom')
    return r

def overlay(c, z, rgb, dash):
    c.set_source_rgba(*rgb, .9)
    c.set_line_width(8)
    c.set_dash(dash)
    c.rectangle(0, 0, 1080, z['top']); c.stroke()
    x, y0, y1 = z['rail']
    c.rectangle(x, y0, 1080 - x, y1 - y0); c.stroke()
    c.rectangle(0, z['bottom'], 1080, 1920 - z['bottom']); c.stroke()
    c.set_dash([])

bad = []
n = 0
worst = {}
for f in range(F.NF):
    F.frame(f)
    for lab, x0, y0, x1, y1 in F.BOXES:
        n += 1
        b = (lab, x0, y0, x1, y1)
        if x0 < 60 or x1 > 960 or y0 < 210 or y1 > 1600:
            bad.append(f'T f{f} {lab!r} ({x0:.0f},{y0:.0f})-({x1:.0f},{y1:.0f})')
        for app, z in (('TikTok', TT), ('Shorts', SH)):
            for h in hits(b, z):
                print(f'NOTE {app} {h} f{f} {lab!r}')
        w = worst.setdefault(lab, [9e9, 9e9, 0, 0])
        worst[lab] = [min(w[0], x0), min(w[1], y0), max(w[2], x1), max(w[3], y1)]

for s, (x0, y0, x1, y1) in worst.items():
    print(f'  {s!r:>20}: x {x0:.0f}-{x1:.0f}, y {y0:.0f}-{y1:.0f}')
for line in sorted(set(bad))[:30]:
    print('FAIL', line)
print(f'{n} text boxes over {F.NF} frames; {len(bad)} misses')
print('TEXT PASS' if not bad else 'TEXT FAIL')

picks = [0, 24, 36, 70, 116, 175, 191, 192, 218, 265, 274, 279, 295, 342, 399, 434]
tw, th, cols = 270, 480, 8
rows = (len(picks) + cols - 1) // cols
S = cairo.ImageSurface(cairo.FORMAT_RGB24, cols * (tw + 8) + 8, rows * (th + 34) + 8)
c = cairo.Context(S)
c.set_source_rgb(.85, .86, .88)
c.paint()
for i, nfr in enumerate(picks):
    fr = F.frame(nfr)
    cc = cairo.Context(fr)
    overlay(cc, TT, (.9, .1, .1), [])
    overlay(cc, SH, (.1, .3, .95), [24, 16])
    x, y = 8 + (i % cols) * (tw + 8), 8 + (i // cols) * (th + 34)
    c.save(); c.translate(x, y); c.scale(tw / 1080, th / 1920); c.set_source_surface(fr, 0, 0); c.paint(); c.restore()
    c.set_source_rgb(0, 0, 0); c.select_font_face('Sans'); c.set_font_size(18)
    c.move_to(x + 4, y + th + 22); c.show_text(f'f{nfr}')
S.write_to_png(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'deadzones.png'))
sys.exit(1 if bad else 0)
