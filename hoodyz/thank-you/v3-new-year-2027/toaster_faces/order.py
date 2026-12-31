"""Toaster faces, the Gemini order: 1_sketches.png (12 guide faces on the film's own toaster, no hat, no ray) and 2_style.png (its two approved faces).
Usage: python3 order.py OUTDIR"""
import sys, os, math, cairo
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import film as N
rr, ell, fs, hx, INK = N.rr, N.ell, N.fs, N.hx, N.INK
RED, BLUE, BODY, TEAR, MOUTH = (1, .22, .2), (.2, .75, 1), hx('c9d3e3'), hx('58c7ff'), hx('7a2230')
def line(c, pts, w=9):
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgb(*INK); c.set_line_width(w)
    c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.stroke()
def body(c):                                              # the film's drawing, then its face painted out
    N._toaster(c, 0, 0, 1, 'glare'); rr(c, -100, -40, 200, 122, 34); c.set_source_rgb(*BODY); c.fill()
def eye(c, q, col, rx=17, ry=19, g=0, gy=0, top=0, bot=0, slant=0):
    x, y = q * 38 + g, 8 + gy; ell(c, x, y, rx, ry); c.set_source_rgb(*col); c.fill()
    if top:
        yy = y - ry + 2 * ry * top; a, b = (yy - q * slant, yy + q * slant)
        c.move_to(x - rx - 5, y - ry - 6); c.line_to(x + rx + 5, y - ry - 6); c.line_to(x + rx + 5, b); c.line_to(x - rx - 5, a); c.close_path(); c.set_source_rgb(*BODY); c.fill()
        line(c, [(x - rx - 3, a), (x + rx + 3, b)], 8)
    if bot:
        yy = y + ry - 2 * ry * bot; c.rectangle(x - rx - 5, yy, 2 * rx + 10, ry * 2); c.set_source_rgb(*BODY); c.fill(); line(c, [(x - rx - 2, yy), (x + rx + 2, yy)], 7)
def brow(c, q, o, i): line(c, [(q * 64, o), (q * 18, i)])
def curve(c, x0, y0, x1, y1, d, w=8):
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgb(*INK); c.set_line_width(w); c.move_to(x0, y0); c.curve_to(x0 + (x1 - x0) * .3, y0 + d, x0 + (x1 - x0) * .7, y1 + d, x1, y1); c.stroke()
def tear(c, x, y, k=1): ell(c, x, y, 8 * k, 12 * k); fs(c, TEAR, 3)
def face(c, n):
    E = lambda col, **k: [eye(c, q, col, **k) for q in (-1, 1)]
    B = lambda o, i: [brow(c, q, o, i) for q in (-1, 1)]
    if n == 1: E(RED, g=-7); B(-32, -8); curve(c, -20, 62, 20, 62, -16)
    elif n == 2: E(RED, g=-9, top=.45, bot=.22); brow(c, -1, -20, -18); brow(c, 1, -36, -28); curve(c, -18, 58, 14, 60, -3)
    elif n == 3: E(RED, g=9, top=.38); brow(c, -1, -18, -12); brow(c, 1, -38, -30); curve(c, -16, 58, 28, 46, 14)
    elif n == 4: E(RED, top=.3, bot=.3); B(-26, -8); c.new_path(); c.move_to(-30, 48); c.curve_to(-16, 58, 16, 58, 30, 48); c.curve_to(22, 78, -22, 78, -30, 48); c.close_path(); fs(c, (1, 1, 1), 7); line(c, [(-10, 56), (-10, 69)], 4); line(c, [(10, 56), (10, 69)], 4)
    elif n == 5: E(BLUE, rx=21, ry=26, g=-3); B(-30, -38); ell(c, 0, 62, 9, 11); fs(c, MOUTH, 6)
    elif n == 6:
        E(BLUE, rx=19, ry=22, g=-4); B(-10, -34); c.new_path(); curve(c, -18, 62, 0, 62, -8, 7); curve(c, 0, 62, 18, 62, 8, 7)
        for q in (-1, 1): ell(c, q * 38 - 4, 26, 15, 5); c.set_source_rgb(*TEAR); c.fill(); ell(c, q * 38 - 10, -2, 5, 5); c.set_source_rgb(1, 1, 1); c.fill()
    elif n == 7:
        for q in (-1, 1):
            curve(c, q * 38 - 20, 6, q * 38 + 20, 6, 12, 9); c.set_line_width(10); c.set_source_rgb(*TEAR); c.move_to(q * 46, 20); c.line_to(q * 48, 80); c.stroke()
        B(-8, -34); c.new_path(); c.arc(0, 78, 24, math.pi, 2 * math.pi); c.close_path(); fs(c, MOUTH, 7)
    elif n == 8: E(BLUE, g=5, gy=5, top=.4); B(-10, -26); curve(c, -14, 62, 14, 62, -9); tear(c, 50, 42)
    elif n in (9, 10, 11):
        E(RED, g=-6, top=.42, slant=0); B(-30, -14)
        if n == 9: line(c, [(-18, 60), (18, 60)], 8)
        elif n == 10: ell(c, 0, 60, 15, 8); fs(c, MOUTH, 6)
        else: rr(c, -20, 46, 40, 30, 14); fs(c, MOUTH, 6)
    elif n == 12: E(RED, g=-6, top=.58, bot=.12); brow(c, -1, -20, -20); brow(c, 1, -20, -20); curve(c, -18, 60, 18, 63, -4)
NAMES = ['GLARE', 'SUSPICION', 'GOTCHA', 'EVIL GRIN', 'SHOCKED', 'LIP TREMBLES', 'SOBBING', 'HURT', 'COLD, CLOSED', 'COLD, HALF', 'COLD, OPEN', 'UNIMPRESSED']
def label(c, t, x, y, size):
    c.select_font_face('Lilita One'); c.set_font_size(size); e = c.text_extents(t); c.set_source_rgb(*INK); c.move_to(x - e.width / 2 - e.x_bearing, y); c.show_text(t)
if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    S = cairo.ImageSurface(cairo.FORMAT_RGB24, 2400, 1800); c = cairo.Context(S); c.set_source_rgb(1, 1, 1); c.paint()
    for i in range(12):
        x, y = 300 + i % 4 * 600, 272 + i // 4 * 600
        c.save(); c.translate(x, y); c.scale(1.85, 1.85); body(c); face(c, i + 1); c.restore(); label(c, f'{i + 1} {NAMES[i]}', x, y + 312, 38)
    S.write_to_png(os.path.join(out, 'toaster_1_sketches.png'))
    S = cairo.ImageSurface(cairo.FORMAT_RGB24, 1800, 1000); c = cairo.Context(S); c.set_source_rgb(1, 1, 1); c.paint()
    for x, m in ((470, 'glare'), (1330, 'sad')):
        c.save(); c.translate(x, 540); c.scale(3, 3); N._toaster(c, 0, 0, 1, m, f=3); c.restore()
    S.write_to_png(os.path.join(out, 'toaster_2_style.png'))
