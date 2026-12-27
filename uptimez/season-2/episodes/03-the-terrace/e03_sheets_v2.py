"""E03: the set + prop sheet and the board sheet.   python3 e03_sheets_v2.py props|board"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import cairo
OUT = os.environ.get("E03_OUT", "/home/claude/ag/out/e03")
SHOTS = [("1a", 2.0, "Ruby, LIVE, smiles into the lens and pours: past his glass, over his hand", ""), ("1b", 1.0, "Insert: it runs onto his shoe", ""),
         ("2a", 1.0, "Sofia: the first contract, still closed", ""), ("2b", 2.0, "It is open in front of him. He looks at Ruby", ""), ("3a", 1.5, "Ruby lays Vale's card beside it", "RUBY: I have a friend."),
         ("3b", 1.0, "Insert: one finger pushes it back to her side", ""), ("3c", 1.0, "The card in both hands. Sofia looks at it", ""),
         ("4", 2.5, "Sofia: the spoon up, her napkin ALREADY unfolding", ""), ("5a", 1.0, "Insert: the spoon taps Ruby's glass; the napkin is there first", ""),
         ("5b", 1.0, "The wine flies onto the dress. LIVE is on: the smile stays", ""), ("5c", 1.0, "Father sees it LIVE. His face does not move", ""),
         ("6a", 2.0, "LIVE goes OFF: her face cools. Sofia looks down, he wipes his shoe", ""), ("6b", 1.0, "Ruby: the napkin, too early. She knows", ""),
         ("7a", 1.5, "LIVE is ON, the smile is back. She dabs the dress", ""), ("7b", 2.0, "A-B: the soaked napkin into Sofia's palm", "RUBY: How thoughtful."),
         ("7c", 1.5, "C-D: covered, one polite squeeze", ""), ("8a", 1.5, "E: she wrings the napkin; it stains her white cuff", ""),
         ("8b", 1.5, "Sofia looks at it. Her smile holds. Ruby is on the lens", ""), ("9a", 2.0, "He moves his glass under the stream. She misses again", ""),
         ("9b", 2.0, "Frame 0's camera, the dress soaked: the loop", "")]


def T(c, x, y, s, size=20, bold=0, col=(.13, .12, .16)):
    c.select_font_face("Inter", 0, bold); c.set_font_size(size); c.set_source_rgb(*col); c.move_to(x, y); c.show_text(s)


def wrapped(c, x, y, s, size, w, lh, col=(.13, .12, .16)):
    c.select_font_face("Inter", 0, 0); c.set_font_size(size); row = ""
    for t in s.split():
        if c.text_extents(row + " " + t).width > w: T(c, x, y, row, size, 0, col); y += lh; row = t
        else: row = (row + " " + t).strip()
    T(c, x, y, row, size, 0, col); return y


def img(c, path, x, y, w):
    p = cairo.ImageSurface.create_from_png(path); z = w / p.get_width(); c.save(); c.translate(x, y); c.scale(z, z); q = cairo.SurfacePattern(p); q.set_filter(cairo.FILTER_BEST); c.set_source(q); c.paint(); c.restore()
    c.rectangle(x, y, w, w * 16 / 9); c.set_source_rgb(.13, .12, .16); c.set_line_width(2); c.stroke()


def board():
    n, w, g, top, cap = 5, 420, 28, 120, 128; rows = -(-len(SHOTS) // n); h = int(w * 16 / 9); W = n * (w + g) + g; H = top + rows * (h + cap) + 20
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(s); c.set_source_rgb(.96, .95, .92); c.paint(); t = 0.0
    T(c, g, 52, "E03 The Terrace: WORK board v2 (stills)", 34, 1); T(c, g, 88, "30.0 s, a loop, 120 BPM grid. A magenta ring marked WORK = a placeholder hand that Gemini repaints. Coded hands without a ring are not final either (hand_jobs.md).", 20)
    for i, (id_, d, what, line) in enumerate(SHOTS):
        x, y = g + (i % n) * (w + g), top + (i // n) * (h + cap); img(c, os.path.join(OUT, "frames", id_ + ".png"), x, y, w)
        T(c, x, y + h + 28, id_, 24, 1, (.72, .06, .16)); T(c, x + 54, y + h + 28, "%.1f s   +%.1f s" % (t, d), 20, 1); yy = wrapped(c, x, y + h + 54, what, 18, w, 22)
        if line: T(c, x, yy + 24, line, 18, 1, (.05, .40, .42))
        t += d
    assert abs(t - 30) < 1e-6, t
    s.write_to_png(os.path.join(OUT, "e03_board_v2.png")); print("board", W, H, t)


def props():
    import e03_board_v2 as B; E = B.E
    s = B.Shot((392, 398, 2.3)); c = s.c; E.table(c)
    for x, y in ((322, 406), (352, 398), (476, 392)): E.shadow(c, x, y, 8); E.glass(c, x, y, 1.05, .5)
    E.shadow(c, 420, 392, 9); E.bottle(c, 418, 376, 0, 1.0); E.contract(c, 424, 416, .92, 0, .40, .8); E.napkin_folded(c, 338, 416, 1.0); E.napkin_folded(c, 380, 402, 1.0); E.napkin_folded(c, 462, 408, 1.0); E.spoon(c, 316, 419, 84, .9)
    s.frame(); p = "/tmp/e03/set.png"; s.surf.write_to_png(p); s = B.Shot((392, 398, 2.3)); s.frame(); s.surf.write_to_png("/tmp/e03/set0.png")
    W, H = 2560, 2400; f = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(f); c.set_source_rgb(.96, .95, .92); c.paint()
    T(c, 40, 56, "E03 The Terrace: the evening terrace and the dinner's props, v2", 34, 1); T(c, 40, 90, "The locked terrace (tr_set.py, untouched) in an opt-in evening state. New: dusk sky, lit windows and bulbs, one nearer string, bulbs on the rail, a cloth on the round table.", 20)
    img(c, p, 40, 120, 1010); img(c, "/tmp/e03/set0.png", 1090, 120, 300); T(c, 1090, 686, "the empty set", 18); img(c, p, 1090, 720, 270); T(c, 1090, 1230, "270 px", 18)
    X, Y = 1450, 120; c.rectangle(X, Y, 1070, 2240); c.set_source_rgb(*E.CLOTH); c.fill(); c.rectangle(X, Y, 1070, 2240); c.set_source_rgb(.13, .12, .16); c.set_line_width(2); c.stroke(); wh = (1, 1, 1)
    T(c, X + 24, Y + 40, "Props at their size in a 1080x1920 frame: left = the wide shots, right = the closest shot", 19, 1, wh)
    small = 2.4 * 2
    rows = [("bottle, no words, a gold half sun", 368, lambda z: E.bottle(c, 0, -20, 0, 1.0), 6.6, "wide 9a", "close 1a, 9b"), ("glass: three on the table", 292, lambda z: E.glass(c, 0, 0, 1.05, .5), 8.2, "wide", "4, 5a (x1.5)"),
            ("teaspoon: the series' one (Sofia's painted cuts W3, W8)", 268, lambda z: E.spoon(c, 0, -14, 0, .9), 8.2, "wide", "4"), ("napkin, dry, folded", 132, lambda z: E.napkin_folded(c, 0, -6), 8.2, "wide", "4"),
            ("napkin, soaked", 236, lambda z: E.napkin_soaked(c, 0, -12, .95, .9, 2), 9.0, "wide", "7a, 7b"), ("Mr. Vale's card: his teal scarf with gold dots, no words", 290, lambda z: E.card(c, 0, -10, 1.0), 12.8, "wide", "3b"),
            ("the first contract, folder closed", 212, lambda z: E.contract(c, 0, -10, .8, 0, .7, .8, open_=False), 6.4, "wide", "2a"), ("the first contract, open", 326, lambda z: E.contract(c, 0, -10, .86, 0, .7, .8), 10.0, "wide", "3b")]
    y = Y + 60
    for lab, h, fn, big, a, b in rows:
        y += h
        for x, z, l in ((X + 200, small, a), (X + 690, big, b)):
            c.save(); c.translate(x, y - 34); c.scale(z, z); E.shadow(c, 0, 0, 10, 2.4, .2); fn(z); c.restore(); T(c, x - 170 if l != b or lab[-4:] != 'open' else x + 276, y - 40, l, 16, 0, wh)
        T(c, X + 24, y, lab, 18, 1, wh)
    f.write_to_png(os.path.join(OUT, "e03_set_props_v2.png")); print("props", y - Y)


if __name__ == "__main__": dict(props=props, board=board)[sys.argv[1]]()
