"""THE BIG BANG (episode 17): three clean keys of 1.2 for Runway (Tomas, 19 Dec: "paruošk man 3 frame ... būtent uždegimo").

v2 (19 Dec, Tomas: "labai blogai kad kadrai su blogomis rankomis ne pagal canon"). v1 drew the cast with tr_set's rigs,
which are built for silhouettes and pin no hands edition: Father's hand was the old ball with a ring, the bill was laid
over it (no hold), the Client's gloves were balls; Runway copied all of it into every frame. v2 draws through the canon:
canon_enforce.setup() (current edition, STRICT), rv_hands with CANON and CLIENT_CANON on, and the rows named before
drawing (docs/rules-hands-and-phones.md, Jobs):
  Father's right (screen-right), key 1, the bill held at his side   sheet_hold  (canon_hands.sheet_hold: back, bill, front)
  Father's right, keys 2-3 (let go) and his left, all keys           quiet v8
  the Client's two hanging gloved hands, all keys                    quiet v8   (rv_hands.CLIENT_CANON: hands_ps)
`sheet_hold` is a row on the rules page (14 Dec) but not yet a name in canon_enforce.JOBS (a locked copy): job() is called
for quiet only, and the sheet hold goes through canon_hands.sheet_hold, the function the row names.

T0 two-shot, 1080x1920 (2x of the 540 board), no sketch tag:
  1 start: Father holds the burning $80 bill at his side by its edge, cigar lit; the Client looks ahead
  2 fire : the bill on the Client's shoe, his trouser hem burning
  3 out  : stamped out, a small puff
  python3 bb_runway.py  ->  ../the-big-bang/runway/bb_runway_v2_1_start.png, _2_fire.png, _3_out.png (+ hand crops)
v1's keys stay as they were (bb_runway_1_start.png ...): Tomas's first Runway takes were made from them.
"""
import os
import math
import cairo
import kit
import pt_room as R
import tr_set
import bb_talkboard as B

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "the-big-bang", "runway")
KEYS = ["start", "fire", "out"]
SC = 2


def _setup():
    """canon_enforce.setup() alone (current edition, STRICT). Not rv_hands.setup(): it imports episode 15's modules,
    whose kit.arm patch paints the Client's oily forearms and gloves in skin (measured 19 Dec: the forearm pixel goes
    from oil (43, 33, 28) to skin (230, 176, 140) with rv_hands.setup() and stays oil with canon_enforce.setup()).
    From rv_hands only its rule 5 is taken: the Client's hands through hands_ps (rv_hands.client_hand)."""
    import canon_enforce as ch
    ch.setup()
    ch.job("quiet")
    import client_ps
    import rv_hands as rh
    client_ps.hand = rh.client_hand


def _bill(c, x, y, d, burning=True):
    """the $80 bill hanging from the hold: its edge at (x, y), the sheet running on along d, its words upright."""
    W, H = 15, 22
    a = math.atan2(d[1], d[0]) - math.pi / 2                 # the sheet's long side along the forearm
    c.save(); c.translate(x, y); c.rotate(a)
    c.translate(-3, 0)                                       # the held edge just inside the fingers
    c.set_source_rgb(0.98, 0.97, 0.93); c.rectangle(-2, 0, W, H); c.fill_preserve()
    c.set_source_rgb(0.2, 0.2, 0.2); c.set_line_width(0.8); c.stroke()
    c.set_source_rgb(0.78, 0.12, 0.10); c.select_font_face("sans-serif", 0, 1); c.set_font_size(4.2)
    for i, t in enumerate(("$80", "UNPAID")):
        e = c.text_extents(t); c.move_to(-2 + W / 2 - e.width / 2, 11 + i * 5); c.show_text(t)
    if burning:                                              # the far corner burning, the flame rising past it
        c.restore(); c.save()
        tip = (x + math.cos(a) * (W - 4) - math.sin(a) * H * 0.15, y + math.sin(a) * (W - 4) + math.cos(a) * H * 0.15)
        B._flame(c, tip[0], tip[1] + 2, 13)
    c.restore()


def key(phase):
    import canon_hands
    import hands_ps as hp
    import rv_hands as rh
    import dh_cast as dc
    import client_ps as cp
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 540 * SC, 960 * SC)
    c = cairo.Context(s); c.set_source_rgb(1, 1, 1); c.paint()
    r = draw(kit.Ctx(c, 0), phase)
    return (s,) + r


def draw(k, phase):
    """the whole key into k (device = 1080x1920); returns (hands, crop, faults, heads)."""
    import canon_hands
    import hands_ps as hp
    import rv_hands as rh
    import dh_cast as dc
    import client_ps as cp
    c = k.c
    cam, _ = tr_set.CAMS["T0"]
    c.save(); c.scale(SC, SC)
    c.save(); R.view(c, *cam); tr_set.scene(c); c.restore()
    import hands_lr
    del hands_lr.LOG[:]
    canon_hands.frame(cut=True)
    c.save(); R.view(c, *cam)
    fx, cx = tr_set.MARKS["father"][0], tr_set.MARKS["client"][0]
    with canon_hands.people():                               # the Client first (he stands behind Father's line? no:
        hp.reset("quiet", "quiet")                           # tr_set's T0 order, Client then Father)
        co = cp.client(k, cx, tr_set.MID, 0.52, look=(-0.7, 0.0)) or {}
        draw_f = lambda: dc.father(k, fx, tr_set.MID, 0.581672, "stand", "hard", (-0.8, 0.0))
        if phase == "start":
            fo, held = rh.without_hands(k, draw_f, (1,), ("quiet", "quiet"))
        else:
            fo, held = rh.without_hands(k, draw_f, (), ("quiet", "quiet"))
    hx, hy = fo["head"][:2]
    B._cigar(c, hx + 6, hy + 14, lit=True)
    ccx = co["head"][0]
    crop = None
    if phase == "start":
        import hands_lr
        h = held[1]
        x, y, d, w = rh._local(k, h)
        arm = hands_lr.side(h["arm"], d)
        canon_hands.sheet_hold(k, x, y, w, h["skin"], d, arm, "back")
        ex, ey = canon_hands.sheet_edge(x, y, w, d)
        _bill(c, ex, ey, d)
        canon_hands.sheet_hold(k, x, y, w, h["skin"], d, arm, "front")
        crop = c.user_to_device(x, y)
    elif phase == "fire":
        B._paper(c, ccx - 16, 452, 16, 10, 0.1, text=None, burning=True)
        for dx in (-24, -12):
            B._flame(c, ccx + dx, 430, 22)
    else:
        c.set_source_rgb(0.15, 0.13, 0.12); c.rectangle(ccx - 26, 452, 22, 6); c.fill()
        c.set_source_rgba(0.6, 0.6, 0.6, 0.7)
        for dx, dy, rr in ((-18, 420, 9), (-10, 404, 12), (-20, 386, 10)):
            c.arc(ccx + dx, dy, rr, 0, 6.3); c.fill()
    hands = [c.user_to_device(*p) for p in (fo.get("hands") or [])] + [c.user_to_device(*p) for p in (co.get("hands") or [])]
    heads = [c.user_to_device(*o_["head"][:2]) + (40 * cam[2] * SC,) for o_ in (fo, co)]
    c.restore(); c.restore()
    faults = canon_hands.faults(jobs=0, figures=[2, 1 if phase == "start" else 2])   # per figure: side by side,
                                                             # the gate pairs one's right hand with the other's left
    return hands, crop, faults, heads


def hand_sheet(s, pts, out):
    """each hand at full size (240 px boxes) and at feed size (the frame at 270 px wide, the hand's box from it)."""
    n = len(pts)
    o = cairo.ImageSurface(cairo.FORMAT_RGB24, 260 * n, 260 + 140)
    c = cairo.Context(o); c.set_source_rgb(1, 1, 1); c.paint()
    small = cairo.ImageSurface(cairo.FORMAT_ARGB32, 270, 480)
    sc = cairo.Context(small); sc.scale(270 / s.get_width(), 270 / s.get_width()); sc.set_source_surface(s, 0, 0); sc.paint()
    f = 270 / s.get_width()
    for i, (x, y) in enumerate(pts):
        c.save(); c.translate(i * 260 + 10, 10); c.rectangle(0, 0, 240, 240); c.clip()
        c.set_source_surface(s, -x + 120, -y + 120); c.paint(); c.restore()
        c.save(); c.translate(i * 260 + 10 + 85, 270); c.rectangle(0, 0, 70, 120); c.clip()
        c.scale(1, 1); c.set_source_surface(small, -x * f + 35, -y * f + 60); c.paint(); c.restore()
    o.write_to_png(out)


def cam_z():
    return tr_set.CAMS["T0"][0][2] * 0.581672


if __name__ == "__main__":
    _setup()
    os.makedirs(OUT, exist_ok=True)
    for i, ph in enumerate(KEYS, 1):
        s, hands, crop, faults, heads = key(ph)
        import canon_picture
        pic = canon_picture.check(lambda k_: draw(k_, ph), (540 * SC, 960 * SC), heads, hand_px=17 * cam_z() * SC)
        faults = list(faults) + pic
        p = os.path.join(OUT, "bb_runway_v2_%d_%s.png" % (i, ph)); s.write_to_png(p)
        hand_sheet(s, hands, os.path.join(OUT, "bb_runway_v2_%d_hands.png" % i))
        print("wrote", p, "| hands", len(hands), "| canon faults:", faults or "none")
