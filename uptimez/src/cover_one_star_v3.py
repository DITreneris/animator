"""ONE STAR (episode 11) cover v3, from V33m's own drawings (canon room, badges off), A/B/C at 1080 x 1920.
A STUPID HUMAN.  robot proud with its 1/5 visor, Don's shock (1.4b-b hold, no bubble)
B 99% CONFIDENT  Don smug handing the AI site plan over the Client's shoulder (K33_A, as in the film)
C APPROVED.      Don half-asleep approving, the robot with the 1/5 (1.4 hold, no bubble)
  PYTHONPATH=/home/claude/stubs python3 cover_one_star_v3.py      -> ../customer-success/one_star_cover_v3{A,B,C}.png"""
import os
import cairo
from PIL import Image
import os32_anim as A
import os32_strips as ST

INK = (0.13, 0.09, 0.07)
GOLD = (1.0, 0.80, 0.16)
OUT = os.path.join(ST.CS, "one_star_cover_v3%s.png")


def headline(im, lines, y, size=190, col=GOLD, lw=24):
    """Lilita One, gold on a thick ink outline with a soft drop (thumb_stc.headline's look), centred"""
    im = im.convert("RGB")
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1080, 1920); c = cairo.Context(s)
    c.select_font_face("Lilita One")
    for t in lines:
        sz = size; c.set_font_size(sz)
        while c.text_extents(t).x_advance > 960:
            sz -= 4; c.set_font_size(sz)
        x = 540 - c.text_extents(t).x_advance / 2
        for pas in (0, 1, 2):
            c.new_path(); c.move_to(x + (8 if pas == 0 else 0), y + (10 if pas == 0 else 0)); c.text_path(t)
            if pas == 0:
                c.set_source_rgba(0, 0, 0, 0.35); c.fill()
            elif pas == 1:
                c.set_source_rgb(*INK); c.set_line_width(lw); c.set_line_join(1); c.stroke()
            else:
                c.set_source_rgb(*col); c.fill()
        y += sz * 0.92
    import numpy as np
    a = np.ndarray((1920, 1080, 4), np.uint8, s.get_data())
    lay = Image.fromarray(a[..., [2, 1, 0, 3]].copy(), "RGBA")
    out = im.convert("RGBA"); out.alpha_composite(lay)
    return out.convert("RGB")


def frame(im, z, cx, cy, dy):
    """the drawing pushed in by z about (cx, cy) and moved down dy so the title has the plain wall; the top filled
    with the drawing's own top row (rules-covers: no band, nothing behind the title)"""
    import numpy as np
    im = A._zoom(im.convert("RGB"), z, cx, cy)
    a = np.asarray(im); out = np.empty_like(a)
    out[dy:] = a[:1920 - dy]; out[:dy] = a[0:1]
    return Image.fromarray(out)


def cover_a():
    fr, _ = A.hold("1.4b-b", 1 / 30, 93, 0.0, robot=(9, 9), t0=10.7)
    im = frame(fr[0], 1.35, 460, 585, 280)
    return headline(im, ["STUPID", "HUMAN."], 410, 165)


def cover_b():
    im = Image.open(os.path.join(ST.CS, "gemini32", "keys33", "K33_A.png")).convert("RGB").resize((1080, 1920))
    im = frame(im, 1.2, 600, 585, 300)
    return headline(im, ["99%", "CONFIDENT"], 410, 165)


def cover_c():
    fr, _ = A.hold("1.4", 1 / 30, (75, 76, 77), 0.0, t0=6.0)
    im = frame(fr[0], 1.3, 620, 650, 250)
    return headline(im, ["APPROVED."], 420, 175)


if __name__ == "__main__":
    for k, f in (("A", cover_a), ("B", cover_b), ("C", cover_c)):
        f().save(OUT % k); print(OUT % k)
