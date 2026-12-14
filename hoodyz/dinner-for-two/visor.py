import cairo,math
from kit import ell,hx
EYE = hx('33bfff'); VISOR = hx('0b1020'); EARS = (.62, .65, .72); CHEST = (.82, .86, .93); PINK = hx('ff5c8a')
def eyes(c, mode, look=(0, 0)):
    gx, gy = look
    for q in (-1, 1):
        m = mode
        if mode == 'wink': m = 'happy' if q == 1 else 'open'
        if mode == 'confused': m = 'wide' if q == -1 else 'small'
        x, y = q * 36 + gx, -8 + gy
        if m == 'open':  ell(c, x, y, 18, 24); c.set_source_rgb(*EYE); c.fill()
        elif m == 'wide': ell(c, x, y, 23, 31); c.set_source_rgb(*EYE); c.fill(); ell(c, x - 6, y - 10, 6, 6); c.set_source_rgb(1, 1, 1); c.fill()
        elif m == 'small': ell(c, x, y + 6, 11, 11); c.set_source_rgb(*EYE); c.fill()
        elif m == 'blank': ell(c, x, y + 4, 7, 7); c.set_source_rgb(*EYE); c.fill()
        elif m == 'focus': ell(c, x, y + 4, 21, 8); c.set_source_rgb(*EYE); c.fill()
        elif m == 'happy':
            c.arc(x, y + 14, 19, math.pi + .35, 2 * math.pi - .35); c.set_source_rgb(*EYE); c.set_line_width(11); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
        elif m == 'heart':
            c.save(); c.translate(x, y + 2); c.scale(.95, .95)
            c.move_to(0, 18); c.curve_to(-30, -2, -18, -30, 0, -12); c.curve_to(18, -30, 30, -2, 0, 18); c.close_path()
            c.set_source_rgb(*PINK); c.fill(); c.restore()


