"""Dead zones over the WHOLE film (safe.py covers shot 1 only), TikTok and YouTube Shorts drawn apart (13 Dec).
  T  every text box of every frame (the caption, the two pops) inside the series' combined box x 60-960, y 210-1600;
  then each app's own UI boxes at 1080x1920 (approximate, from the apps' published safe-zone guides):
    TikTok: top bar y < 150; right rail x > 960 for y 600-1480; caption, sound and buttons y > 1480
    Shorts: top bar y < 120; right rail x > 890 for y 1000-1540; title and channel y > 1540
  Text is measured; story (faces, hands, the strip, the thumb) is checked by eye on the sheet, one frame per shot plus the pops.
  python3 deadzones.py  -> prints the text gate, writes stills/deadzones_v13.png. Exits 1 on any text miss."""
import os, sys, cairo
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import film as FM

TT = dict(top=150, rail=(960, 600, 1480), bottom=1480)
SH = dict(top=120, rail=(890, 1000, 1540), bottom=1540)

def boxes(n):
    FM.F.BOXES.clear()
    surf = FM.frame(n)
    out = [(s, *b) for s, *b in FM.F.BOXES]
    for a, label in FM.POPS:
        if a <= n < a + FM.POP_LEN:
            out.append((label, *FM.pill_pop(cairo.ImageSurface(cairo.FORMAT_RGB24, 1080, 1920), label, (n - a) / (FM.POP_LEN - 1))))
    return n, out

def hits(b, z):
    s, x0, y0, x1, y1 = b; r = []
    if y0 < z['top']: r.append('top')
    if x1 > z['rail'][0] and y1 > z['rail'][1] and y0 < z['rail'][2]: r.append('rail')
    if y1 > z['bottom']: r.append('bottom')
    return r

def overlay(c, z, rgb, dash):
    c.set_source_rgba(*rgb, .9); c.set_line_width(8); c.set_dash(dash)
    c.rectangle(0, 0, 1080, z['top']); c.stroke()
    x, y0, y1 = z['rail']; c.rectangle(x, y0, 1080 - x, y1 - y0); c.stroke()
    c.rectangle(0, z['bottom'], 1080, 1920 - z['bottom']); c.stroke(); c.set_dash([])

if __name__ == '__main__':
    bad = []; nb = 0; worst = {}
    with Pool(2) as p:
      if '--sheet' not in sys.argv:
       for n, bs in p.imap(boxes, range(FM.N), chunksize=8):
            for b in bs:
                nb += 1; s, x0, y0, x1, y1 = b
                if x0 < 60 or x1 > 960 or y0 < 210 or y1 > 1600: bad.append(f'T f{n} {s!r} ({x0:.0f},{y0:.0f})-({x1:.0f},{y1:.0f})')
                for app, z in (('TikTok', TT), ('Shorts', SH)):
                    for h in hits(b, z): bad.append(f'{app} {h} f{n} {s!r}')
                w = worst.setdefault(s, [9e9, 9e9, 0, 0])
                worst[s] = [min(w[0], x0), min(w[1], y0), max(w[2], x1), max(w[3], y1)]
    for s, (x0, y0, x1, y1) in worst.items(): print(f'  {s!r:>45}: x {x0:.0f}-{x1:.0f}, y {y0:.0f}-{y1:.0f}')
    for b in sorted(set(bad))[:20]: print('FAIL', b)
    print(f'{nb} text boxes over {FM.N} frames; {len(bad)} misses'); print('TEXT PASS' if not bad else 'TEXT FAIL')
    # the sheet: one frame per shot plus both pops at full apex, TikTok red solid, Shorts blue dashed
    picks = sorted(set([(a + b) // 2 for _, a, b in FM.SHOTS] + [26, 476, 0, 262, 351, 446]))
    tw, th, cols = 270, 480, 7
    rows = (len(picks) + cols - 1) // cols
    S = cairo.ImageSurface(cairo.FORMAT_RGB24, cols * (tw + 8) + 8, rows * (th + 34) + 8); c = cairo.Context(S)
    c.set_source_rgb(.85, .86, .88); c.paint()
    for i, n in enumerate(picks):
        f = FM.frame(n); cc = cairo.Context(f); overlay(cc, TT, (.9, .1, .1), []); overlay(cc, SH, (.1, .3, .95), [24, 16])
        x, y = 8 + (i % cols) * (tw + 8), 8 + (i // cols) * (th + 34)
        c.save(); c.translate(x, y); c.scale(tw / 1080, th / 1920); c.set_source_surface(f, 0, 0); c.paint(); c.restore()
        c.set_source_rgb(0, 0, 0); c.select_font_face('Sans'); c.set_font_size(18); c.move_to(x + 4, y + th + 22); c.show_text(f'f{n}')
    S.write_to_png(os.path.join(HERE, 'stills', 'deadzones_v13.png'))
    sys.exit(1 if bad else 0)
