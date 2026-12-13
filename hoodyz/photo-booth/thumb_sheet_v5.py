"""The thumb, v4 vs v5a vs v5b, posed as in 3b (cuff from the left, fingers right): colour, silhouette, at lens size
(as s6 at 1080 wide), and at phone size (s6 shown 270 px wide), colour and black.  python3 thumb_sheet_v5.py"""
import os, sys, cairo
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import thumb_v4 as T4, thumb_v5 as T5
SKIN = (1, .87, .76); INK = T4.INK; BG = (.93, .58, .50)
def hand(kind, w, fill):
    if kind == 'v4': return lambda c, x, y: T4.draw(c, x, y, w, fill, side=-1, d=(1, 0), arm_w=.42 * w)
    return lambda c, x, y: T5.draw(c, x, y, w, fill, side=-1, d=(1, 0), arm_w=.42 * w, variant=kind[-1])
def cell(kind, w, black, smile, scale=1, size=(300, 380)):
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, *size); c = cairo.Context(s)
    c.set_source_rgb(*((1, 1, 1) if black else BG)); c.paint()
    c.set_line_cap(1); c.set_line_join(1)
    x, y = size[0] * .48, size[1] * .86 if w > 60 else size[1] * .62
    (tx, ty), wt = hand(kind, w, INK if black else SKIN)(c, x, y)
    if smile and not black:
        r = wt * .515 * .5; c.arc(tx, ty + wt * .5, r, 0, 6.3); c.set_source_rgb(1, .84, .2); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(max(1, r * .12)); c.stroke()
    return s
cols = [('colour', lambda k: cell(k, 180, False, True)), ('silhouette', lambda k: cell(k, 180, True, False)),
        ('lens size', lambda k: cell(k, 116, False, True)), ('phone 270', lambda k: cell(k, 29, False, True, size=(300, 380))),
        ('phone 270 black', lambda k: cell(k, 29, True, False, size=(300, 380)))]
PW, PH = 300, 380
out = cairo.ImageSurface(cairo.FORMAT_RGB24, len(cols) * (PW + 10) + 10, 3 * (PH + 44) + 10); c = cairo.Context(out); c.set_source_rgb(.85, .86, .88); c.paint()
for r, k in enumerate(('v4', 'v5a', 'v5b')):
    for i, (t, fn) in enumerate(cols):
        y = 10 + r * (PH + 44); c.set_source_surface(fn(k), 10 + i * (PW + 10), y); c.paint()
        c.select_font_face('DejaVu Sans'); c.set_font_size(18); c.set_source_rgb(0, 0, 0); c.move_to(14 + i * (PW + 10), y + PH + 28); c.show_text(k + ': ' + t)
out.write_to_png(os.path.join(HERE, 'stills', 'thumb_v5_sheet.png')); print('stills/thumb_v5_sheet.png')
