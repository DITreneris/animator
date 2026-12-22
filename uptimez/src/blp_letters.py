"""UPTIMEZ letters to blow up (Tomas 22 Dec): the logo's own wordmark (brand.py: Inter Bold, navy, the green Z) as paper cut-outs, one piece a letter.
Magenta ground, not green: the Z is green. python3 blp_letters.py -> ../bloopers/runway/L_*.png"""
import cairo, brand, numpy as np, os
OUT = "../bloopers/runway"; INK = (.13, .09, .07)


def letter(c, ch, x, y, size, rot, col):
    c.select_font_face(brand.CORP, 0, 1); c.set_font_size(size); e = c.text_extents(ch); c.save(); c.translate(x, y); c.rotate(rot)
    c.move_to(-e.x_bearing - e.width / 2, -e.y_bearing - e.height / 2); c.text_path(ch); p = c.copy_path(); c.set_line_join(cairo.LINE_JOIN_ROUND)
    for w, k in ((.150, INK), (.112, (1, .985, .95)), (.030, INK)): c.new_path(); c.append_path(p); c.set_line_width(size * w); c.set_source_rgb(*k); c.stroke()
    c.new_path(); c.append_path(p); c.set_source_rgb(*col); c.fill(); c.restore()


def sheet(name, W, H, rows):
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(s); c.set_source_rgb(1, 0, 1); c.paint(); q = np.random.default_rng(3)
    for txt, y, size, gap in rows:
        c.select_font_face(brand.CORP, 0, 1); c.set_font_size(size); w = [c.text_extents(t).width for t in txt]; x = (W - sum(w) - gap * (len(txt) - 1)) / 2
        for t, d in zip(txt, w): letter(c, t, x + d / 2, y + q.normal() * size * .012, size, q.normal() * .035, brand.GREEN if t == "Z" else brand.NAVY); x += d + gap
    s.write_to_png(os.path.join(OUT, name))


sheet("L_uptimez_9x16.png", 1080, 1920, (("UP", 520, 470, 90), ("TIME", 960, 292, 74), ("Z", 1420, 520, 0)))
sheet("L_uptimez_16x9.png", 1920, 1080, (("UPTIMEZ", 540, 292, 78),))
