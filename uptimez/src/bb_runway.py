"""THE BIG BANG (episode 17): three clean keys of 1.2 for Runway (Tomas, 19 Dec: "paruošk man 3 frame ... būtent uždegimo").

T0 two-shot on the terrace, the real rigs, 1080x1920 (2x of the 540 board), no sketch tag, no dashed path:
  1 start: Father holds the burning $80 bill at his side, cigar lit; the Client looks ahead
  2 fire : the bill on the Client's shoe, his trouser hem burning
  3 out  : stamped out, a small puff
  python3 bb_runway.py  ->  ../the-big-bang/runway/bb_runway_1_start.png, _2_fire.png, _3_out.png
"""
import os
import cairo
import kit
import pt_room as R
import tr_set
import canon_hands
import bb_talkboard as B

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "the-big-bang", "runway")
KEYS = ["start", "fire", "out"]


def key(phase):
    cam, _ = tr_set.CAMS["T0"]
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1080, 1920)
    c = cairo.Context(s); c.scale(2, 2)
    c.set_source_rgb(1, 1, 1); c.paint()
    c.save(); R.view(c, *cam); tr_set.scene(c); c.restore()
    k = kit.Ctx(c, 0)
    heads = {}
    c.save(); R.view(c, *cam)
    with canon_hands.people():
        for who, fn in tr_set.CAST["T0"]:
            heads[who] = fn(k) or {}
    fh, ch = heads["Father"], heads["Client"]
    (lx, ly), (rx, ry) = fh["hands"]
    hx, hy = fh["head"]
    B._cigar(c, hx + 6, hy + 14, lit=True)
    cx_ = ch["head"][0]
    if phase == "start":                                   # held at his side, burning, about to be let go
        B._paper(c, rx + 2, ry + 14, 18, 22, 0.15, text="$80\nUNPAID", burning=True)
    elif phase == "fire":
        B._paper(c, cx_ - 16, 452, 16, 10, 0.1, text=None, burning=True)
        for dx in (-24, -12):
            B._flame(c, cx_ + dx, 430, 22)
    else:
        c.set_source_rgb(0.15, 0.13, 0.12); c.rectangle(cx_ - 26, 452, 22, 6); c.fill()
        c.set_source_rgba(0.6, 0.6, 0.6, 0.7)
        for dx, dy, rr in ((-18, 420, 9), (-10, 404, 12), (-20, 386, 10)):
            c.arc(cx_ + dx, dy, rr, 0, 6.3); c.fill()
    c.restore()
    return s


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for i, ph in enumerate(KEYS, 1):
        p = os.path.join(OUT, "bb_runway_%d_%s.png" % (i, ph)); key(ph).write_to_png(p); print("wrote", p)
