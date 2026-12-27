"""Ruby TV 4, WHAT DOOR?: its own props in pycairo: party hat, the cake with 99 candles, the $99 bill, the side door, its handle, coins. Every prop draws at (0, 0) = where it stands."""
import math, random, cairo
INK = (.15, .11, .09); GOLD, GOLDD, RED, REDD, CREAM = (.93, .74, .32), (.72, .52, .18), (.72, .13, .17), (.50, .07, .11), (.98, .93, .82)
def fs(c, f, w=9): c.set_source_rgb(*f); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(w); c.set_line_join(1); c.set_line_cap(1); c.stroke()
def hat(c, w=150, h=190, tilt=0.):
    """party cone: gold with red bands, a red pom, the elastic is left out."""
    c.save(); c.rotate(tilt); cone = lambda: (c.new_path(), c.move_to(-w / 2, 0), c.curve_to(-w / 4, 20, w / 4, 20, w / 2, 0), c.line_to(5, -h), c.line_to(-5, -h), c.close_path())
    cone(); c.set_source_rgb(*GOLD); c.fill(); c.save(); cone(); c.clip()
    for i in range(4): y = -h * (.10 + i * .25); c.new_path(); c.move_to(-w, y + 34); c.line_to(w, y - 10); c.line_to(w, y - 34); c.line_to(-w, y + 10); c.close_path(); c.set_source_rgb(*RED); c.fill()
    c.new_path(); c.move_to(w * .12, 30); c.line_to(w, 30); c.line_to(w, -h); c.line_to(0, -h); c.close_path(); c.set_source_rgba(.2, .05, .02, .16); c.fill(); c.restore(); cone(); c.set_source_rgb(*INK); c.set_line_width(9); c.set_line_join(1); c.stroke()
    c.new_path(); n = 11; [c.line_to((25 if i % 2 else 17) * math.cos(i * math.pi / n), -h - 4 + (25 if i % 2 else 17) * math.sin(i * math.pi / n)) for i in range(2 * n)]; c.close_path(); fs(c, RED, 7); c.restore()
def cake(c, w=470, h=170, lit=99, lean=0., seed=4):
    """99 candles, counted: three rows of 33. lit: how many still burn; lean: the flames bend (he blows)."""
    r = random.Random(seed); c.new_path(); c.save(); c.scale(1, .17); c.arc(0, 0, w / 2 + 46, 0, 7); c.restore(); fs(c, (.86, .82, .74))
    body = lambda: (c.new_path(), c.move_to(-w / 2, -h), c.line_to(-w / 2, -14), c.curve_to(-w / 4, 24, w / 4, 24, w / 2, -14), c.line_to(w / 2, -h), c.curve_to(w / 4, -h - 34, -w / 4, -h - 34, -w / 2, -h), c.close_path()); body(); fs(c, CREAM)
    c.save(); body(); c.clip(); c.rectangle(-w, -h * .50, 2 * w, 26); c.set_source_rgb(*RED); c.fill(); c.rectangle(w * .28, -2 * h, w, 3 * h); c.set_source_rgba(.45, .25, .1, .13); c.fill(); c.restore()
    c.new_path(); c.move_to(-w / 2, -h); n = 9
    for i in range(n): x0, x1 = -w / 2 + w * i / n, -w / 2 + w * (i + 1) / n; d = r.uniform(26, 58) + 16 * math.sin(math.pi * (i + .5) / n); c.curve_to(x0 + 2, -h + d, x1 - 2, -h + d, x1, -h + (8 if i < n - 1 else 0))
    c.curve_to(w / 4, -h - 34, -w / 4, -h - 34, -w / 2, -h); c.close_path(); fs(c, RED); T = []
    for row in range(3):
        for i in range(33): x = -w / 2 + 20 + (w - 40) * (i + (.5 if row == 1 else .25 if row == 2 else 0)) / 33.2; T.append((x, -h - 15 + row * 9 - 15 * (1 - (2 * x / w) ** 2) * (1 if row == 0 else .4), 46 + r.uniform(-15, 16), row, len(T)))
    assert len(T) == 99; off = set(r.sample(range(99), 99 - lit))
    for x, y, q, row, k in T:
        c.new_path(); c.rectangle(x - 4, y - q, 8, q); c.set_source_rgb(*((.98, .97, .93) if k % 2 else GOLD)); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(3.2); c.stroke()
        if k in off: c.move_to(x, y - q - 2); c.curve_to(x - 9, y - q - 16, x + 10, y - q - 24, x + 1, y - q - 40); c.set_source_rgba(.85, .82, .80, .55); c.set_line_width(4); c.stroke(); continue
        f = 27 + 13 * math.sin(k * 2.4) + 7 * math.sin(k * 5.1); tx = x + lean * 24; c.new_path(); c.move_to(x - 7, y - q - 6); c.curve_to(x - 9, y - q - 17, tx - 4, y - q - f * .7, tx, y - q - f - 4); c.curve_to(tx + 4, y - q - f * .7, x + 9, y - q - 17, x + 7, y - q - 6); c.curve_to(x + 4, y - q + 1, x - 4, y - q + 1, x - 7, y - q - 6); c.close_path(); c.set_source_rgb(.99, .62, .13); c.fill_preserve(); c.set_source_rgb(.55, .20, .06); c.set_line_width(3); c.stroke(); c.save(); c.translate(x + lean * 5, y - q - 9); c.scale(4, 8); c.arc(0, 0, 1, 0, 7); c.restore(); c.set_source_rgb(1, .93, .55); c.fill()
def bill(c, w=210, h=290, rot=0.):
    """the club's bill: one number, no small print to read."""
    c.save(); c.rotate(rot); c.new_path(); c.move_to(-w / 2, -h / 2); c.line_to(w / 2, -h / 2); c.line_to(w / 2, h / 2); n = 8
    for i in range(n): x = w / 2 - w * i / n; c.line_to(x - w / n / 2, h / 2 - 15); c.line_to(x - w / n, h / 2)
    c.close_path(); fs(c, (.985, .965, .91)); c.set_source_rgb(.72, .68, .62); c.set_line_width(7); h > 200 and [(c.move_to(-w * .34, -h * .32 + i * 26), c.line_to(w * (.34 if i % 2 else .16), -h * .32 + i * 26), c.stroke()) for i in range(3)]
    c.select_font_face("Lilita One", 0, 0); c.set_font_size(98); e = c.text_extents("$99"); c.move_to(-e.width / 2 - e.x_bearing, h * .27); c.set_source_rgb(*RED); c.show_text("$99"); c.restore()
HY = -330
def handle(c, s=1.):
    """brass lever on its plate; it comes off the door whole, two screws hanging."""
    c.save(); c.scale(s, s); r_ = lambda x, y, w, h, r: (c.new_path(), c.arc(x + w - r, y + r, r, -math.pi / 2, 0), c.arc(x + w - r, y + h - r, r, 0, math.pi / 2), c.arc(x + r, y + h - r, r, math.pi / 2, math.pi), c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi), c.close_path())
    r_(-27, -78, 54, 156, 20); fs(c, GOLD, 8); c.new_path(); c.arc(0, 44, 9, 0, 7); c.set_source_rgb(*INK); c.fill(); c.rectangle(-4, 46, 8, 22); c.fill(); [(c.new_path(), c.arc(0, y, 5, 0, 7), c.set_source_rgb(*GOLDD), c.fill()) for y in (-64, 78 - 9)]
    r_(-16, -36, 150, 32, 16); fs(c, GOLD, 8); c.move_to(2, -26); c.line_to(112, -26); c.set_source_rgb(1, .92, .66); c.set_line_width(5); c.stroke(); c.restore()
def door(c, w=380, h=900, handle_on=True):
    """the side door in the club's wall: dark wood, two panels, a red lamp over it."""
    c.rectangle(-w / 2 - 26, -h - 26, w + 52, h + 26); fs(c, GOLD); c.rectangle(-w / 2, -h, w, h); fs(c, (.55, .33, .18)); c.rectangle(-w / 2 + 5, -h + 5, 9, h); c.set_source_rgb(1, .90, .60); c.fill()                      # light in the crack
    for y0, y1 in ((-h + 46, -h * .55), (-h * .48, -46)): c.rectangle(-w / 2 + 44, y0, w - 88, y1 - y0); c.set_source_rgb(.44, .25, .13); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
    if handle_on: c.save(); c.translate(w / 2 - 55, HY); c.scale(-1, 1); handle(c, .92); c.restore()
def coin(c, x, y, r=26, turn=.5, rot=0.):
    c.save(); c.translate(x, y); c.rotate(rot); c.save(); c.scale(max(.22, abs(math.cos(turn))), 1); c.new_path(); c.arc(0, 0, r, 0, 7); c.restore(); fs(c, GOLD, 7); c.save(); c.scale(max(.22, abs(math.cos(turn))), 1); c.new_path(); c.arc(0, 0, r * .6, 0, 7); c.restore(); c.set_source_rgb(*GOLDD); c.set_line_width(5); c.stroke(); c.save(); c.scale(max(.22, abs(math.cos(turn))), 1); c.new_path(); c.arc(0, 0, r * .8, 3.5, 4.9); c.restore(); c.set_source_rgb(1, .97, .82); c.set_line_width(5); c.stroke(); c.restore()
