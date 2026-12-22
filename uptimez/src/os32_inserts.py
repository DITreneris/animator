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


ROWS = {"1.4b-a": i_14b_a, "5.3": i_53}


def build(row):
    im = ROWS[row]()
    im.save(os.path.join(OUT, "I_%s.png" % row))
    return im


if __name__ == "__main__":
    for r in sys.argv[1:] or ROWS:
        build(r)
