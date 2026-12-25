"""One Star v32 stage 5: the v31 inserts with the reviews' changes, drawn over v31's own frames (the inserts are not
redrawn, plan point 6; cs_film_v31.setup no longer runs on main: cs_grips reads client_ob's shoulder source, which
E16's merge changed):
  1.4b-a  the reply lands and the old post dims behind it (review 1 point 2: "Stupid human." is what we read)
  5.3     the contact note reads "Finds things." (review 2, Tomas 10:26), same place, size and colour as v31's
  python3 os32_inserts.py   -> customer-success/stage5/I_<row>.png"""
import os, sys
import cairo
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "customer-success", "stage5")
DIM = 0.55                     # 1.4b-a: how far the old post fades toward the screen's white
POST_BOX = (60, 66, 480, 588)  # the post above the reply's grey box (540 space, v31 frame 11.2 s)
T = {"1.4b-a": 11.2, "5.3": 53.0}


def _v31(row):
    import os32_board5 as BD
    return BD.v31_frame(T[row], "/tmp/v31_%s.png" % row).convert("RGB")


def i_14b_a():
    import cs_props as cp
    im = _v31("1.4b-a")
    x0, y0, x1, y1 = [v * 2 for v in POST_BOX]
    over = Image.new("RGB", (x1 - x0, y1 - y0), tuple(int(v * 255) for v in cp.LIGHT))
    im.paste(Image.blend(im.crop((x0, y0, x1, y1)), over, DIM), (x0, y0))
    return im


def i_53():
    import cs_props as cp, cs_scene5 as s5
    im = _v31("5.3")
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1080, 1920); s.set_device_scale(2, 2)
    c = cairo.Context(s)
    x0, y0, w = 58, 70, 424                                   # s5_3's BIG53 note block, as drawn
    c.set_source_rgb(*cp.LIGHT); c.rectangle(x0 + 8, y0 + 452, w - 16, 112); c.fill()
    cp.T(c, "note:", 270, y0 + 482, 28, col=cp.GREY, bold=False)
    note = "Finds things."
    scratch = cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32, 8, 8))
    full = cp.T(scratch, note, 0, 0, 51, col=s5.NOTE_COL, center=False)
    lx = 270 - (full if isinstance(full, (int, float)) else 300) / 2.0
    cp.T(c, note, lx, y0 + 540, 51, col=s5.NOTE_COL, center=False)
    lay = Image.frombuffer("RGBA", (1080, 1920), bytes(s.get_data()), "raw", "BGRA", 0, 1)
    im = im.convert("RGBA"); im.alpha_composite(lay)
    return im.convert("RGB")


# ---- review 3 (Tomas 22 Dec 12:03 "negriaunam, tobulinam"): the counts tell the gag; the reply is the big thing ----
BG = (242 / 255.0, 243 / 255.0, 250 / 255.0)     # the post's white as v31 drew it (measured)
RED = (236 / 255.0, 61 / 255.0, 43 / 255.0)
BOX = (0.86, 0.88, 0.92)
POST_N = 10                                       # the complaint ends at 10K (1.2a), dimmed at that in 1.4b-a


def _k(n):
    return ("%dK" % round(n)) if n >= 9.95 else ("%.1fK" % n)


def count_12a(t):
    """the post's reactions over 1.2a (2.0 s): fast and growing, 1.3K -> 2K -> 5K -> 10K by 1.4 s, a pop, then held"""
    u = min(1.0, t / 1.4)
    n = 1.3 * (POST_N / 1.3) ** (u ** 1.6)
    pop = {1.4: 1.2, 1.5: 1.1}.get(round(t, 1), 1.0)
    return _k(n), pop


def _layer(draw):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1080, 1920); s.set_device_scale(2, 2)
    c = cairo.Context(s); draw(c)
    return Image.frombuffer("RGBA", (1080, 1920), bytes(s.get_data()), "raw", "BGRA", 0, 1)


def _count(c, txt, x, y, size, col, bold, pop):
    import cs_props as cp
    c.save(); c.translate(x, y); c.scale(pop, pop)
    cp.T(c, txt, 0, 0, size, col=col, bold=bold, center=False)
    c.restore()


def post_12a(t):
    """1.2a at time t: v31's post (its floating reactions as they were) with the count of count_12a"""
    import os32_board5 as BD
    im = BD.v31_frame(2.2 + t, "/tmp/v31_12a.png").convert("RGBA")
    txt, pop = count_12a(t)

    def d(c):
        c.set_source_rgb(*BG); c.rectangle(174, 624, 140, 46); c.fill()
        _count(c, txt, 178, 662, 32, (0.42, 0.44, 0.50), False, pop)
    im.alpha_composite(_layer(d))
    return im.convert("RGB")


REPLY_N = [0.4, 2, 6, 12, 21, 33, 44, 48, 48, 48]   # the reply's reactions over 1.4b-a (1.0 s): past the post's 10K
REPLY_POP = {7: 1.2, 8: 1.1}                      # at the 4th drawing, then 48K with a pop


def reply_14b_a(t):
    """1.4b-a at time t: the post dimmed (as I_1.4b-a), its count 10K; the reply grown to the card's bottom half
    ("Stupid human." big), with its own count climbing past the post's"""
    import clown as CL
    import cs_props as cp
    im = i_14b_a().convert("RGBA")
    raw = _v31("1.4b-a")
    emo = raw.crop((180, 1060, 336, 1116)).convert("RGBA")    # v31's three reaction faces, undimmed, off their white
    import numpy as np
    a = np.array(emo); a[..., 3] = np.where(np.abs(a[..., :3].astype(int) - [242, 243, 250]).sum(-1) < 24, 0, 255)
    emo = Image.fromarray(a)
    pb = tuple(v / 255.0 for v in im.getpixel((330, 1140))[:3])   # the dimmed post's own white
    i = min(9, int(round(t * 10)))
    dim = tuple(v * (1 - DIM) + l * DIM for v, l in zip(RED, cp.LIGHT))

    def d(c):
        c.set_source_rgb(*pb); c.rectangle(176, 524, 120, 48); c.fill()              # the post's 48K -> 10K, dimmed
        _count(c, _k(POST_N), 180, 563, 40, dim, True, 1.0)
        c.set_source_rgb(*BOX); c.rectangle(68, 680, 405, 202); c.fill()             # the reply, to the card's foot
        c.rectangle(150, 644, 323, 40); c.fill()                                     # v31's reply text right of the icon
        cp.T(c, "\u201cStupid", 98, 738, 62, center=False)                          # (under v31's icon row)
        w = cp.T(c, "human.\u201d", 98, 808, 62, center=False)
        CL.clown(c, 98 + (w if isinstance(w, (int, float)) else 240) + 36, 788, 28)
        _count(c, _k(REPLY_N[i]), 180, 866, 40, RED, True, REPLY_POP.get(i, 1.0))
    im.alpha_composite(_layer(d))
    im.alpha_composite(emo, (184, 1678))
    return im.convert("RGB")


ROWS = {"1.4b-a": lambda: reply_14b_a(0.9), "1.2a": lambda: post_12a(1.9), "5.3": i_53}   # review 3: the last drawings


def build(row):
    im = ROWS[row]()
    im.save(os.path.join(OUT, "I_%s.png" % row))
    return im


if __name__ == "__main__":
    for r in sys.argv[1:] or ROWS:
        build(r)
