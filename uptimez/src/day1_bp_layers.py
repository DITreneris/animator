"""Day One v4 in the Blueprint office: the room's two layers, drawn by the CANON room code (DITreneris/uptimez,
src/bp_set.py, main), never by a copy. Runs inside the uptimez checkout's src/ (its own kit, acts_ob, blinds...):
    UPTIMEZ_SRC=/path/to/uptimez/src python3 day1_bp_layers.py out_dir w h scale cx cy z [cx cy z ...]
For each camera it writes back_<i>.png (everything behind Pam) and desk_<i>.png (the desk and the monitor, on
transparency: drawn over Pam). Camera: room point (cx, cy) to the frame's centre, zoom z, frame w x h logical.

Grill picks 9 Dec: the room as locked, minus what arrives in later episodes (STORYLINE.md): the HR robot (ep 3),
Mom, her plate, her mug and the 0 FOUND poster (ep 8), the OUR FIRST CLIENT portrait, the Client, the ARCHIVE
shredder (ep 9), the taped plan (ep 10); the FILES / LOST FILES cabinet's place takes the coffee cabinet (drawn by
Day One, not here). The search box is empty. Nothing in bp_set.py changes: this file calls its pieces in draw()'s
order and leaves out the ones above."""
import os
import sys

SRC = os.environ.get("UPTIMEZ_SRC", "/home/claude/uptimez/src")
sys.path.insert(0, SRC)
os.chdir(SRC)
import cairo        # noqa: E402
import kit          # noqa: E402
import bp_set as bs  # noqa: E402
import fs_set as fs  # noqa: E402
import set_ob as st  # noqa: E402
from kit import INK  # noqa: E402

assert os.path.dirname(os.path.abspath(bs.__file__)) == os.path.abspath(SRC), "bp_set must be the canon's"


def blank_query(k, x, y, w, h):
    """fs.screen types "blueprint"; on day one the box is empty, the cursor blinking at its start."""
    c = k.c
    sc = w / 150.0
    bx, by, bw, bh = x + 8 * sc, y + 21 * sc, w - 16 * sc, 18 * sc
    c.set_source_rgb(1, 1, 1); c.rectangle(bx + 1.2, by + 1.2, bw - 2.4, bh - 2.4); c.fill()
    c.set_source_rgb(*INK); c.rectangle(bx + 6 * sc, by + 3 * sc, 1.6 * sc, 12 * sc); c.fill()


def back(k):
    """bp_set.draw up to the people, without the later episodes' wall things; then Pam's chair."""
    saved = st.DOOR
    st.DOOR = (18, bs.F - 214, 116, 214)
    try:
        x0, w = bs._span()
        k.c.set_source_rgb(*bs.WALL); k.c.rectangle(x0, -40, w, bs.F + 40); k.c.fill()
        bs._wall_band(k)
        bs._floor(k)
        bs._ambience(k)
        st.door(k, 0.85)
        bs._glass_cool(k)
        if bs.DOOR_BLINDS[0]:
            bs.blinds.draw(k, st.DOOR, bs.DOOR_BLINDS[0], tone=bs._day_tone, seed=4900, cord=2)
        bs._mat(k)
        bs._ficus(k)
        fs.screen(k, "query", 148, 48, 136, 72)
        blank_query(k, 148, 48, 136, 72)
        bs._logo(k)
        bs._clock(k, 612, 118)
        bs._board(k, 668, 88)
        bs._cctv(k, 756, 100)
        bs._certificate(k, 796, 96)
        bs._office_glass(k)
        bs._ceo_door(k)
        bs._chair(k, bs.PAM[0] - 36, bs.BACK)
    finally:
        st.DOOR = saved


def desk(k):
    """The counter and the monitor; no plan, no plate, no mug (Mom's)."""
    bs._counter(k)
    top = bs.TOP_FRONT
    surface = top - 10
    bs.s3.monitor(k, 676, surface, 0.38)
    c = k.c
    c.save(); c.translate(676, surface); c.scale(0.38, 0.38)
    c.set_source_rgba(0.86, 0.93, 0.96, 0.75); c.set_line_width(6); c.move_to(-20, -41); c.line_to(2, -24); c.stroke()
    c.restore()


def layer(fn, w, h, scale, cx, cy, z, opaque):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, int(w * scale), int(h * scale))
    s.set_device_scale(scale, scale)
    c = cairo.Context(s); k = kit.Ctx(c, 0)
    if opaque:
        c.set_source_rgb(*bs.WALL); c.paint()
    c.translate(w / 2.0, h / 2.0); c.scale(z, z); c.translate(-cx, -cy)
    fn(k)
    return s


if __name__ == "__main__":
    out, w, h, scale = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4])
    cams = [tuple(map(float, sys.argv[i:i + 3])) for i in range(5, len(sys.argv), 3)]
    os.makedirs(out, exist_ok=True)
    for i, (cx, cy, z) in enumerate(cams):
        layer(back, w, h, scale, cx, cy, z, True).write_to_png(os.path.join(out, "back_%d.png" % i))
        layer(desk, w, h, scale, cx, cy, z, False).write_to_png(os.path.join(out, "desk_%d.png" % i))
    print("layers", len(cams), "from", os.path.abspath(bs.__file__))
