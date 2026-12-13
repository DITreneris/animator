"""The canon's blinds: one drawing for every window with blinds, 16:9 and 9:16 (Tomas 26 Nov).

ps_set.blinds (9:16, episode 14) stays as shipped. A new shot draws blinds with draw() here, in the same
colours and the same rail, bar and cord.

    draw(k, (x, y, w, h), state, inside=None, peek=None, leak=None, tone=None, seed=6000, cord=1)

(x, y, w, h) is the glass the blinds hang in. The rail sits on its top edge.

  closed   slats down and shut. leak: light between the slats (a lit room behind them at night)
  tilted   slats down and open. inside(k) shows in the gaps between them
  raised   the slats stacked under the rail. inside(k) shows below the stack
  peek     closed, two slats bent apart at peek = (x, y), a lens of the room behind them. The fingers that
           part them are the hand canon's job: draw() returns the lens's ends for the hands

cord: 1 right, -1 left, 2 both (the front door: Don's white pull on the left, the robot's grey pull on the right,
as in Pick a Side), 0 none. tone maps a colour to the frame's grade (the night). Returns {"lens": ((x0, y), (x1, y))} for peek, else {}.
"""
import math

from kit import INK, rect, ellipse

SLAT, SLAT_D, RAIL = (0.94, 0.94, 0.91), (0.60, 0.60, 0.56), (0.80, 0.80, 0.77)
CORD, PULL, PULL_R = (0.30, 0.30, 0.30), (0.97, 0.96, 0.92), (0.55, 0.57, 0.60)
PITCH = 7.0            # one slat, the 9:16 blinds' spacing
STATES = ("closed", "tilted", "raised", "peek")
LENS_W, LENS_H = 30.0, 9.0


def _same(col):
    return col


def _slat_lines(c, x, w, y0, y1, col, lw=1.2):
    c.set_source_rgb(*col)
    c.set_line_width(lw)
    yy = y0 + PITCH
    while yy < y1 - 1:
        c.move_to(x - 2, yy)
        c.curve_to(x + w / 3, yy + 1.5, x + 2 * w / 3, yy + 1.5, x + w + 2, yy)
        c.stroke()
        yy += PITCH


def _cord(c, x, y0, y1, tone, pull=PULL):
    c.set_source_rgb(*tone(CORD))
    c.set_line_width(2.4)
    c.new_path()
    c.move_to(x, y0)
    c.line_to(x, y1)
    c.stroke()
    c.save()
    c.translate(x, y1 + 6)
    c.scale(4, 6.5)
    c.new_path()
    c.arc(0, 0, 1, 0, 2 * math.pi)
    c.restore()
    c.set_source_rgb(*tone(pull))
    c.fill_preserve()
    c.set_source_rgb(*INK)
    c.set_line_width(1.2)
    c.stroke()


def draw(k, glass, state="closed", inside=None, peek=None, leak=None, tone=None, seed=6000, cord=1):
    if state not in STATES:
        raise ValueError("blinds state %r: one of %s" % (state, ", ".join(STATES)))
    tone = tone or _same
    c = k.c
    x, y, w, h = glass
    top = y + 8                                                   # under the rail
    out = {}
    c.save()
    c.rectangle(x, y, w, h)
    c.clip()
    if state != "closed" and inside is not None:
        inside(k)
    if state in ("closed", "peek"):
        c.set_source_rgb(*tone(SLAT))
        c.rectangle(x, top, w, h - 8)
        c.fill()
        _slat_lines(c, x, w, top, y + h, tone(SLAT_D))
        if leak is not None:                                      # the room's light, in the gap under each slat
            c.set_source_rgba(*leak)
            c.set_line_width(1.5)
            yy = top + PITCH
            while yy < y + h - 1:
                c.move_to(x - 2, yy + 1.9)
                c.curve_to(x + w / 3, yy + 3.4, x + 2 * w / 3, yy + 3.4, x + w + 2, yy + 1.9)
                c.stroke()
                yy += PITCH
        if state == "peek":
            px, py = peek
            x0, x1 = px - LENS_W / 2, px + LENS_W / 2
            c.save()
            c.new_path()
            c.move_to(x0, py)
            c.curve_to(px - LENS_W / 4, py - LENS_H, px + LENS_W / 4, py - LENS_H, x1, py)
            c.curve_to(px + LENS_W / 4, py + LENS_H, px - LENS_W / 4, py + LENS_H, x0, py)
            c.close_path()
            c.clip_preserve()
            if inside is not None:
                inside(k)
            c.restore()
            c.set_source_rgb(*tone(SLAT_D))
            c.set_line_width(1.6)
            for sgn in (-1, 1):                                   # the two bent slats' edges
                c.move_to(x0 - 4, py + sgn * 1.5)
                c.curve_to(px - LENS_W / 4, py + sgn * (LENS_H + 1.5), px + LENS_W / 4, py + sgn * (LENS_H + 1.5),
                           x1 + 4, py + sgn * 1.5)
                c.stroke()
            out["lens"] = ((x0, py), (x1, py))
        bot = y + h
    elif state == "tilted":
        yy = top
        while yy < y + h:
            c.set_source_rgb(*tone(SLAT))
            c.rectangle(x, yy, w, PITCH * 0.55)
            c.fill()
            c.set_source_rgb(*tone(SLAT_D))
            c.set_line_width(1.0)
            c.move_to(x, yy + PITCH * 0.55)
            c.line_to(x + w, yy + PITCH * 0.55)
            c.stroke()
            yy += PITCH
        bot = y + h
    else:                                                         # raised: the stack under the rail
        n = 6
        for i in range(n):
            rect(k, x - 1, top + i * 3.4, w + 2, 4.4, tone(SLAT if i % 2 else (0.88, 0.88, 0.85)), seed + 10 + i,
                 shadow=False, lw=1.0)
        bot = top + n * 3.4 + 5
    c.restore()
    rect(k, x - 2, bot - 5, w + 4, 6, tone(RAIL), seed + 2, shadow=False, lw=1.4)          # the bottom bar
    rect(k, x - 5, y - 2, w + 10, 10, tone(RAIL), seed + 3, shadow=False, lw=1.8)         # the rail
    end = y + h * 0.48 if state == "raised" else min(bot + 24, y + h * 0.78)
    if cord == 2:                                                 # the front door's pair: Don's left, the robot's right
        _cord(c, x + 8, y + 8, end, tone)
        _cord(c, x + w - 8, y + 8, end, tone, PULL_R)
    elif cord:
        _cord(c, x + w - 10 if cord > 0 else x + 10, y + 8, end, tone)
    return out
