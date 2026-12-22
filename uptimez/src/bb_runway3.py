"""THE BIG BANG (episode 17): 1.2's Runway keys v3, the hands by the canon as it stands in uptimez main (19 Dec).

Tomas, 19 Dec: "ar tokios rankos buvo mūsų numatytos? padarėm daug rankų ir client ir dad, visos yra sugeneruotos su
gemini". v2 (bb_runway.py) drew coded `quiet` v8 on both men; the canon has Gemini hands for them:
  the Client   row `client_hands` is his meeting outfit (green jacket, bare hands: ctm_big_hands, client_ob); here he
               is in his garage T-shirt with oiled forearms (client_ps), for which no Gemini hands exist yet
  Father       no cut-out for this pose
  so both men's hands are painted by Gemini on this shot's own work frame (the canon's way for a pose not cut out yet:
  uptimez CANON.md, "A new pose for a film"), with Father's shared prompt (father_hands_prompt.txt) and the Client's
  hand words from client_sheet_D_edit_prompt.txt, then cut out against the same frame drawn without the hands
  (ctm_big_hands' method). Two paints: W1 (Father holds the burning bill), W2 (both at rest; keys 2 and 3).

  python3 bb_runway3.py work      ->  ../the-big-bang/runway/v3/work_W1.png, work_W2.png (+ _nohands.png for the cut)
  python3 bb_runway3.py keys      ->  ../the-big-bang/runway/v3/key_1_start.png, key_2_fire.png, key_3_out.png
                                      (needs gemini_W1.png, gemini_W2.png in that folder)
"""
import os
import sys
import cairo
import numpy as np
import kit
import pt_room as R
import tr_set
import bb_talkboard as B

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "the-big-bang", "runway", "v3")
SC = 2
CIGAR = (5.0, 17.5)   # v3.1 (19 Dec): was (6, 14), on the cheek over the mouth line
W, H = 540 * SC, 960 * SC


def _setup():
    import canon_enforce as ch
    ch.setup()
    import client_ps                                         # the Client's hands through hands_ps (rv_hands rule 5)
    import rv_hands as rh
    client_ps.hand = rh.client_hand


def draw(k, phase, father_hands=True, bill=True):
    import canon_hands
    import client_ps as cp
    import dh_cast as dc
    import ctm_big_hands as bh
    c = k.c
    cam, _ = tr_set.CAMS["T0"]
    c.save(); c.scale(SC, SC)
    c.save(); R.view(c, *cam); tr_set.scene(c); c.restore()
    c.save(); R.view(c, *cam)
    fx, cx = tr_set.MARKS["father"][0], tr_set.MARKS["client"][0]
    with canon_hands.people():
        if father_hands:
            co = cp.client(k, cx, tr_set.MID, 0.52, look=(-0.7, 0.0)) or {}
        else:
            with bh.no_hands():
                co = cp.client(k, cx, tr_set.MID, 0.52, look=(-0.7, 0.0)) or {}
        if father_hands:
            fo = dc.father(k, fx, tr_set.MID, 0.581672, "stand", "hard", (-0.8, 0.0))
        else:
            with bh.no_hands():
                fo = dc.father(k, fx, tr_set.MID, 0.581672, "stand", "hard", (-0.8, 0.0))
    hx, hy = fo["head"][:2]
    B._cigar(c, hx + CIGAR[0], hy + CIGAR[1], lit=True)   # in the mouth's corner (Tomas 19 Dec: it sat above the lips)
    ccx = co["head"][0]
    if phase == "start" and bill:                           # the bill where his screen-right hand is (Gemini wraps it)
        (lx, ly), (rx, ry) = fo["hands"]
        B._paper(c, rx + 2, ry + 16, 18, 22, 0.1, text="$80\nUNPAID", burning=True)
    elif phase == "fire":
        B._paper(c, ccx - 16, 452, 16, 10, 0.1, text=None, burning=True)
        for dx in (-24, -12):
            B._flame(c, ccx + dx, 430, 22)
    elif phase == "out":
        c.set_source_rgb(0.15, 0.13, 0.12); c.rectangle(ccx - 26, 452, 22, 6); c.fill()
        c.set_source_rgba(0.6, 0.6, 0.6, 0.7)
        for dx, dy, rr in ((-18, 420, 9), (-10, 404, 12), (-20, 386, 10)):
            c.arc(ccx + dx, dy, rr, 0, 6.3); c.fill()
    fh = [c.user_to_device(*p) for p in fo["hands"]]
    c.restore(); c.restore()
    return fh, False


def render(phase, **kw):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(s); c.set_source_rgb(1, 1, 1); c.paint()
    r = draw(kit.Ctx(c, 0), phase, **kw)
    return s, r


def work():
    os.makedirs(OUT, exist_ok=True)
    for name, ph in (("W1", "start"), ("W2", "fire")):
        s, (fh, pasted) = render(ph)
        s.write_to_png(os.path.join(OUT, "work_%s.png" % name))
        n, _ = render(ph, father_hands=False, bill=(name != "W1"))
        n.write_to_png(os.path.join(OUT, "work_%s_nohands.png" % name))
        print("work", name, "Father's hands at", [(int(x), int(y)) for x, y in fh], "| Client's Gemini hands pasted:", pasted)


BOXES = {   # where the four hands are, in 1080x1920 (Father's two, the Client's two; W1's bill hand reaches lower)
    "W1": [(40, 1120, 200, 1330), (260, 1120, 420, 1420), (450, 1170, 640, 1360), (860, 1170, 1030, 1360)],
    "W2": [(40, 1120, 200, 1330), (260, 1120, 420, 1330), (450, 1170, 640, 1360), (860, 1170, 1030, 1360)],
}


def gemini_full(name):
    """Gemini's paint in work-frame coordinates: the bottom tile captured from the page (zoom, 1.25 px per CSS px),
    the top from the work frame itself (nothing above y 870 is cut)."""
    from PIL import Image
    t = Image.open(os.path.join(OUT, "gemini_%s_bottom_tile.png" % name)).convert("RGB")
    t = t.resize((1080, round(t.size[1] * 1080 / t.size[0])), Image.LANCZOS)
    g = np.asarray(Image.open(os.path.join(OUT, "work_%s.png" % name)).convert("RGB")).copy()
    y0 = round(612 * 1080 / 756)
    h = min(t.size[1], H - y0)
    g[y0:y0 + h] = np.asarray(t)[:h]
    return g


def cut(name):
    """ctm_big_hands' method: what the paint has that the frame drawn without the hands has not, inside the hand boxes."""
    from PIL import Image
    from scipy import ndimage
    g = gemini_full(name).astype(np.int16)
    n = np.asarray(Image.open(os.path.join(OUT, "work_%s_nohands.png" % name)).convert("RGB")).astype(np.int16)
    m = np.zeros((H, W), bool)
    box = np.zeros((H, W), bool)
    for x0, y0, x1, y1 in BOXES[name]:
        box[y0:y1, x0:x1] = True
    m = (np.abs(g - n).max(2) > 40) & box
    m = ndimage.binary_opening(m, iterations=1)
    m = ndimage.binary_closing(m, iterations=4)
    m = ndimage.binary_fill_holes(m)
    m = ndimage.binary_dilation(m, iterations=3) & box
    a = ndimage.gaussian_filter(m.astype(float), 1.2)
    rgba = np.dstack([g.astype(np.uint8), (a * 255).astype(np.uint8)])
    Image.fromarray(rgba, "RGBA").save(os.path.join(OUT, "hands_%s_cut.png" % name))
    return rgba


ONLY = []
SUFFIX = [""]


def keys():
    from PIL import Image
    for i, (ph, w) in enumerate((("start", "W1"), ("fire", "W2"), ("out", "W2")), 1):
        if ONLY and ph not in ONLY:
            continue
        s, _ = render(ph, father_hands=False, bill=False)
        p = os.path.join(OUT, "_base.png"); s.write_to_png(p)
        base = Image.open(p).convert("RGBA")
        hands = Image.open(os.path.join(OUT, "hands_%s_cut.png" % w))
        base.alpha_composite(hands)
        base.convert("RGB").save(os.path.join(OUT, "key_%d_%s%s.png" % (i, ph, SUFFIX[0])))
        print("key", i, ph, "hands from", w)
    os.remove(os.path.join(OUT, "_base.png"))


if __name__ == "__main__":
    _setup()
    if sys.argv[1:] == ["work"]:
        work()
    if sys.argv[1:] == ["key1_lips"]:                      # only key 1, the cigar on the lips, as key_1_start_v31.png
        ONLY[:] = ["start"]; SUFFIX[0] = "_v31"; keys()
    if sys.argv[1:] == ["keys"]:
        cut("W1"); cut("W2"); keys()
