"""E16 (21 Dec, Tomas: "ieškom don veidų ir išraiškų... paruošk veidą, pagaminsiu dar išraiškų"): Don's head as E16
draws it (don_ps, office v4, headset, curl), big, for new expressions painted outside (Gemini):
  rv_don_face_base.py -> ../the-review/don_faces/don_head_neutral.png   the film's face ("neutral", eyes front)
                         ../the-review/don_faces/don_head_blank.png     the same head, no eyes, brows or mouth
                         ../the-review/don_faces/don_head_grid.png      the face's construction marks (eye line, mouth line)
Nothing shared is edited: kit.face_draw is wrapped only inside this script."""
import os
import sys

import cairo

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import kit  # noqa: E402

OUT = os.path.join(HERE, "..", "the-review", "don_faces")
BG = (0.93, 0.89, 0.83)          # the face bank's paper (tg5_don_faces)
N = 1080


def draw(face="neutral", blank=False, marks=False):
    import don_ps as dp
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, N, N)
    c = cairo.Context(s)
    c.set_source_rgb(*BG); c.paint()
    k = kit.Ctx(c, 0)
    # a dry pass: where is his head
    d = cairo.ImageSurface(cairo.FORMAT_ARGB32, 8, 8)
    o = dp.don(kit.Ctx(cairo.Context(d), 0), 0, 0, 0.60, "stand", face, (0, 0))
    hx, hy = o["head"][0], o["head"][1]
    z = 7.0                                            # the head (r ~ 50 at s 0.6) about 2/3 of the frame
    c.translate(N / 2, N * 0.47); c.scale(z, z); c.translate(-hx, -hy)
    keep = kit.face_draw
    got = []

    def fd(k_, x, y, *a, **kw):
        got.append((x, y))
        if blank:
            return None
        return keep(k_, x, y, *a, **kw)
    kit.face_draw = fd
    try:
        dp.don(k, 0, 0, 0.60, "stand", face, (0, 0))
    finally:
        kit.face_draw = keep
    if marks and got:
        x, y = got[-1]
        c.set_line_width(0.25); c.set_source_rgba(0.85, 0.1, 0.1, 0.8)
        for yy, lab in ((y, "eyes"), (y + 18, "mouth")):
            c.move_to(x - 60, yy); c.line_to(x + 60, yy); c.stroke()
    return s, got


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for name, kw in (("neutral", {}), ("blank", {"blank": True}), ("grid", {"blank": True, "marks": True})):
        s, got = draw(**kw)
        s.write_to_png(os.path.join(OUT, "don_head_%s.png" % name))
        print(name, got[-1:] if got else "no face call")
