"""Office Noir 5: the props review pack (Tomas 30 Nov: "paruosk lapus su rekvizitais review, platesni spektra").

Pages (PNG each, and one PDF of all):
  01 brief: the film, the rules every prop keeps (decided: not open for review), what we ask the reviewer
  02 overview: every prop of the film, current version, grouped by owner
  03-07 one page per owner: each prop in its states (colour), in a medium shot after the film's grey pass, at 270 px
  08 in the frame: crops of the props where the board uses them (4.3, 5.2, 5.3)
  09 tests so far: what cold viewers named the props, as silhouettes and in the frame

  python3 on5_props_review.py OUTDIR
"""
import math
import os
import sys
import cairo
from PIL import Image
from kit import Ctx, INK

PW, PH = 1600, 2200
BG = (0.94, 0.93, 0.90)
CELL = (0.62, 0.62, 0.64)
SETS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "office-noir-5", "sets")


def _page():
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, PW, PH)
    c = cairo.Context(s); c.set_source_rgb(*BG); c.paint()
    return s, c


def _text(c, x, y, t, size=22, bold=False, col=INK):
    c.select_font_face("Inter", 0, 1 if bold else 0); c.set_font_size(size); c.set_source_rgb(*col)
    c.move_to(x, y); c.show_text(t)


def _header(c, title, sub):
    _text(c, 60, 80, "OFFICE NOIR 5 - THE RED THREAD  |  PROPS REVIEW PACK (30 Nov 2026)", 20, True, (0.35, 0.35, 0.38))
    _text(c, 60, 130, title, 40, True)
    _text(c, 60, 170, sub, 21)


def _wrap(c, x, y, text, width, size=21, lead=1.45, bold=False):
    c.select_font_face("Inter", 0, 1 if bold else 0); c.set_font_size(size); c.set_source_rgb(*INK)
    for para in text.split("\n"):
        line = ""
        for w in para.split(" "):
            t = (line + " " + w).strip()
            if c.text_extents(t).x_advance > width and line:
                c.move_to(x, y); c.show_text(line); y += size * lead; line = w
            else:
                line = t
        c.move_to(x, y); c.show_text(line); y += size * lead
    return y


def _render(draw, pad=0):
    """The prop drawn at its own scale on a big clear surface; returns (surface, bbox) of its pixels."""
    import numpy as np
    N = 2400
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, N, N)
    cc = cairo.Context(surf); cc.translate(N / 2, N / 2)
    draw(Ctx(cc, 0))
    surf.flush()
    a = np.ndarray((N, N, 4), np.uint8, surf.get_data(), strides=(surf.get_stride(), 4, 1))[:, :, 3]
    ys, xs = np.nonzero(a > 8)
    if len(xs) == 0:
        return surf, (0, 0, N, N)
    return surf, (xs.min() - pad, ys.min() - pad, xs.max() + pad, ys.max() + pad)


def _cell(c, x, y, w, h, draw, label=None, note=None, fill=0.82):
    """The prop fitted to the cell (same fit for every state of one prop when `fit` is given)."""
    c.save(); c.rectangle(x, y, w, h); c.set_source_rgb(*CELL); c.fill_preserve(); c.clip()
    surf, (x0, y0, x1, y1) = draw if isinstance(draw, tuple) else _render(draw)
    sc = min(w * fill / max(x1 - x0, 1), h * fill / max(y1 - y0, 1), 6.0)
    c.translate(x + w / 2, y + h / 2); c.scale(sc, sc); c.translate(-(x0 + x1) / 2, -(y0 + y1) / 2)
    c.set_source_surface(surf, 0, 0); c.get_source().set_filter(cairo.FILTER_GOOD); c.paint()
    c.restore()
    if label:
        _text(c, x + 8, y + h + 26, label, 19, True)
    if note:
        _text(c, x + 8, y + h + 48, note, 15)


def _union(rs):
    """One frame for all states of a prop, so their sizes compare."""
    bb = [r[1] for r in rs]
    u = (min(b[0] for b in bb), min(b[1] for b in bb), max(b[2] for b in bb), max(b[3] for b in bb))
    return [(r[0], u) for r in rs]


def _film(c, x, y, w, h, draw, scale=3.5):
    """The prop at a medium shot's size (px at 1080 wide per prop unit), on the set's grey, after the film's grey pass;
    beside it the same at 270 px (1/4)."""
    import on5_board as ob
    import mom_on5 as m5
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, int(w), int(h))
    cc = cairo.Context(surf); cc.set_source_rgb(0.42, 0.42, 0.44); cc.paint(); cc.translate(w / 2, h * 0.55)
    draw(Ctx(cc, 0), scale)
    ob.grey_layer(surf, ob.CHAR_G, 0.0, m5.ACCENTS5)
    c.save(); c.set_source_surface(surf, x, y); c.paint(); c.restore()
    small = cairo.ImageSurface(cairo.FORMAT_RGB24, int(w) // 4, int(h) // 4)
    cs = cairo.Context(small); cs.scale(0.25, 0.25); cs.set_source_surface(surf, 0, 0); cs.paint()
    c.save(); c.translate(x + w + 20, y); c.scale(2, 2); c.set_source_surface(small, 0, 0)
    c.get_source().set_filter(cairo.FILTER_NEAREST); c.paint(); c.restore()


def _with(flags, fn):
    def d(k, *a):
        old = [f[0] for f in flags]
        for f, v in zip(flags, [True] * len(flags)):
            f[0] = 3 if f is __import__("pam_on5").FORK_V2 else True
        try:
            return fn(k, *a)
        finally:
            for f, v in zip(flags, old):
                f[0] = v
    return d


def props():
    """Every prop of the film, current version: (owner, name, version, states [(draw, label)], film draw, note)."""
    import props_on5 as po
    import pam_on5 as pm5
    import umbrella_on5 as u
    import cabaret_on5 as cb
    gold = [po.MOUTH_GOLD]
    fork3 = [pm5.FORK_V2]

    def fork_held(k, x=0, y=0, s=1.0, ang=0.0):
        pm5.FORK_V2[0] = 3
        try:
            pm5.fork(k, x - 38 * s, y, ang, s, stuck=False)
        finally:
            pm5.FORK_V2[0] = False

    def fork_stuck(k, s=1.0):
        pm5.FORK_V2[0] = 3
        try:
            c = k.c
            c.save(); c.translate(-60 * s, -10 * s); c.rotate(0.0)
            c.new_path(); c.rectangle(-30, -40, 60, 80); c.set_source_rgb(0.52, 0.48, 0.42); c.fill(); c.restore()
            pm5.fork_stuck3(k, -60 * s, -10 * s, s, 0.42)
        finally:
            pm5.FORK_V2[0] = False
    return [
        ("Mom (old, practical)", "Umbrella, shut", "v2 (own sheet)", [(lambda k: u.furled(k, 0, 70, -math.pi / 2 + 0.25, 0.55), "shut: sword, hook, cane")],
         lambda k, s: u.furled(k, 0, 40 * s / 3.5, -math.pi / 2 + 0.25, 0.3 * s / 3.5 * 1.6), "1.1, 2.1, 2.3, 3.4, 7.2; her grip: the canon's handle_grip v5b"),
        ("Mom (old, practical)", "Umbrella, open: the board", "v2 (own sheet)", [(lambda k: u.open_three(k, 0, 90, 0.55, 1.0, 2), "stage 2: photos, red threads to Don")],
         lambda k, s: u.open_three(k, 0, 60 * s / 3.5, 0.32 * s / 3.5 * 1.4, 1.0, 2), "1.2, 3.1, 5.4, 5.7, 7.5"),
        ("Mom (old, practical)", "Knitting", "v2", [(lambda k: po.knitting(k, -20, -10, 2.2), "neutral"), (lambda k: po.knitting(k, -20, -10, 2.2, tension=1.0), "yarn taut (6.4)")],
         lambda k, s: po.knitting(k, -10, -6, s * 0.7), "the one red; V stitches; steel-grey needles"),
        ("Mom (old, practical)", "Yarn ball", "v2 (new)", [(lambda k: po.yarn_ball(k, -10, 0, 2.6), "at her feet (1.2, 4.3)")],
         lambda k, s: po.yarn_ball(k, 0, 0, s * 0.7), "the thread off it runs 5.9-6.5"),
        ("Mom (old, practical)", "Bench (the square)", "v1 (new)", [(lambda k: po.bench(k, 0, 40, 1.6), "4.3: she sits, watching")],
         lambda k, s: po.bench(k, 0, 20 * s / 3.5, s * 0.45), "set furniture with a job: her lookout"),
        ("Don (theatrical: Santa, then the cop)", "Trumpet", "v3", [(_with(gold, lambda k: po.trumpet(k, -90, 0, 1.35)), "at rest"),
                                                                 (_with(gold, lambda k: po.trumpet(k, -90, 0, 1.35, pressed=3)), "valves down (4.2)")],
         _with(gold, lambda k, s: po.trumpet(k, -60 * s / 3.5, 0, s * 0.33)), "antique gold (#B59446): one of the film's three golds"),
        ("Don (theatrical: Santa, then the cop)", "Trumpet case + coins", "v3", [(lambda k: po.case3(k, 0, 0, 2.0, "open"), "open, three coins"), (lambda k: po.case3(k, 0, 0, 2.0, "shut"), "shut")],
         lambda k, s: po.case3(k, 0, 0, s * 0.3), "black leather, grey-blue plush (no red), silver latches (no brass)"),
        ("Don (theatrical: Santa, then the cop)", "Santa beard", "v3", [(lambda k: po.beard3(k, 0, -20, 2.2, 0, "on"), "on (the band taut)"), (lambda k: po.beard3(k, 0, -20, 2.2, 0, "loose"), "loose (held, 6.1)"),
                                                                     (lambda k: po.beard3(k, 0, 0, 2.2, 0, "limp"), "limp (on the torch, her shoulder)")],
         lambda k, s: po.beard3(k, 0, -5, s * 0.33, 0, "on"), "below his mouth: no prop over a face (canon)"),
        ("Don (theatrical: Santa, then the cop)", "Torch", "v2", [(lambda k: po.torch(k, -150, 0, 2.0, 0.0, True, beam=50), "on, the beam (6.2)"), (lambda k: po.torch(k, -60, 0, 2.0, 0.0, False), "off")],
         lambda k, s: po.torch(k, -20 * s / 3.5, 0, s * 0.33), "knurled grip, switch, reflector, lens"),
        ("Don (theatrical: Santa, then the cop)", "Whistle", "v3", [(lambda k: po.whistle3(k, -60, -10, 3.0), "at his lips (6.1)")],
         lambda k, s: po.whistle3(k, -15 * s / 3.5, 0, s * 0.33), "chrome, the classic police shape"),
        ("Father (heavy, costly)", "Father's keys", "v2", [(lambda k: po.keys(k, 0, -90, 3.0), "hanging"), (lambda k: po.keys(k, 0, -90, 3.0, swing=0.5), "swinging (6.6, 7.3)")],
         lambda k, s: po.keys(k, 0, -12 * s / 3.5, s * 0.33), "antique gold; one ornate key"),
        ("Father (heavy, costly)", "Booth's table lamp", "v2", [(lambda k: po.lamp(k, 0, 70, 2.6, True), "on"), (lambda k: po.lamp(k, 0, 70, 2.6, False), "off")],
         lambda k, s: po.lamp(k, 0, 16 * s / 3.5, s * 0.33), "its light is the set's glow (cabaret_on5)"),
        ("Father (heavy, costly)", "Drink glass", "v3", [(lambda k: po.glass3(k, 0, 80, 3.0, "full"), "full"), (lambda k: po.glass3(k, 0, 80, 3.0, "tilted", -0.5), "tilted (5.5)"),
                                                         (lambda k: po.glass3(k, 0, 80, 3.0, "empty"), "empty (5.6)")],
         lambda k, s: po.glass3(k, 0, 12 * s / 3.5, s * 0.3), "two on the booth table; the swap 5.4"),
        ("Sofia (her macabre gift)", "Poison bottle + bow", "v2", [(lambda k: po.poison(k, 0, 70, 2.6), "corked, the bow (4.3)"), (lambda k: po.poison(k, 0, 70, 2.6, 0.0, False, True), "open (5.2b)"),
                                                                    (lambda k: po.poison(k, 40, -20, 2.4, 2.6, False, True), "tipped (5.2c)")],
         lambda k, s: po.poison(k, 0, 14 * s / 3.5, s * 0.33), "dark glass, ivory label (grey in the film), silk bow"),
        ("Sofia (her macabre gift)", "Cork", "v3", [(lambda k: po.cork3(k, 0, 0, 7.0), "in the bottle / her teeth"), (lambda k: po.cork3(k, 0, 0, 7.0, 1.2), "flying (5.2b)")],
         lambda k, s: po.cork3(k, 0, 0, s * 0.33), "the cork's tone on top too (a light top read as a cup)"),
        ("Pam (precise)", "Fork", "v3 head", [(lambda k: fork_held(k, 0, 0, 2.6), "held / thrown"), (lambda k: fork_stuck(k, 2.0), "stuck (a patch of the board)")],
         lambda k, s: fork_held(k, 0, 0, s * 0.33), "one size for every fork (x 1.9 of Pam's scale)"),
    ]


def page_brief(out):
    s, c = _page()
    _header(c, "Brief", "A 76-second 9:16 animated noir short (UptimeZ Inc. series), grey world, two accents. Paper cut-out style.")
    y = 240
    y = _wrap(c, 60, y, "WHAT WE ASK", 1480, 26, bold=True)
    y = _wrap(c, 60, y + 6, "Review the props for: (1) recognisability at phone size (the 270 px column, and the frames on page 07); "
              "(2) the silhouette and material in the series' paper cut-out style (three flat tones, one ink outline, thinner inner lines); "
              "(3) whether each prop says who owns it; (4) the states the shots need (listed under each prop); (5) contact with hands "
              "(page 07). Score each prop OK / PARTIAL / FAIL with one concrete fix. Name the one prop you would redesign first.", 1480)
    y = _wrap(c, 60, y + 24, "DECIDED: NOT OPEN FOR REVIEW (the series' rules)", 1480, 26, bold=True)
    rules = [
        "The film is grey. One grey pass turns every colour to grey except the accents. Judge props by value, shape and line, not hue.",
        "THE red is only Mom's yarn (her hat, the knitting, the red thread, the ball). No other red, no bordo, no velvet red.",
        "Gold (antique, #B59446) only on Sofia's hoop earrings, Father's keys and Don's trumpet. No brass anywhere else.",
        "No brands, no logos, no lions or masonic signs. Props without a job in the script are not added (no pocket watch, tray, ashtray, ice bucket, cigarette case, microphone).",
        "Costumes, not redesigns: the characters' rigs (Don's grey ear pieces, Sofia's jointed arms) are not props.",
        "Hands: one hand for the whole cast (the canon's hand shapes); the object is drawn first, the fingers over it.",
        "No prop over a face in a reaction shot (the beard sits below the mouth).",
    ]
    for r in rules:
        y = _wrap(c, 80, y + 6, "- " + r, 1440)
    y = _wrap(c, 60, y + 24, "HOW TO READ THE PAGES", 1480, 26, bold=True)
    y = _wrap(c, 60, y + 6, "Page 02 shows every prop at once. Pages 03-06 give one row per prop: its states in colour on a mid-grey card | "
              "the same prop small, after the film's grey pass (approx. its size in a medium shot) | a quarter of that (a 270 px phone feed), pixels shown x2. "
              "Page 07 crops the board frames where the props are used. Page 08 lists what fresh viewers named them.", 1480)
    y = _wrap(c, 60, y + 24, "THE STORY, IN ONE LINE (for context)", 1480, 26, bold=True)
    _wrap(c, 60, y + 6, "In Sofia's dream, Santa Don hands her a gift, a poison bottle with a bow, in the square while Mom, a granny-detective, "
          "watches; in the cabaret Sofia doses Father's glass, Pam (Pierrot) catches the robot's fork, Mom swaps the glasses under her "
          "umbrella, and Don the cop arrives with a torch. The props are the plot.", 1480)
    s.write_to_png(out)


def page_overview(out, items):
    s, c = _page()
    _header(c, "Overview: every prop, current version", "Grouped by owner, first state of each, each fitted to its cell (not to scale with each other).")
    cols, cw, ch = 6, 236, 190
    y = 230
    owners = []
    for it in items:
        if it[0] not in owners:
            owners.append(it[0])
    for own in owners:
        rows = [it for it in items if it[0] == own]
        _text(c, 60, y + 4, own.upper(), 20, True, (0.30, 0.30, 0.34)); y += 22
        for i, (o, name, ver, states, film, note) in enumerate(rows):
            if i and i % cols == 0:
                y += ch + 64
            x = 60 + (i % cols) * (cw + 14)
            _cell(c, x, y, cw, ch, states[0][0], name, ver)
        y += ch + 84
    s.write_to_png(out)


def page_owner(out, owners, items, idx):
    s, c = _page()
    rows = [it for it in items if it[0] in owners]
    _header(c, "%02d  %s" % (idx, " + ".join(owners)), "Each row: the states (colour, one scale per row) | small, after the film's grey pass | a quarter of that (270 px feed, pixels x2).")
    y = 230
    rh = int((PH - 300) / max(len(rows), 4))
    for (own, name, ver, states, film, note) in rows:
        cw = int(880 / len(states)) - 12
        fits = _union([_render(d) for d, lab in states])
        for j, (d, lab) in enumerate(states):
            _cell(c, 60 + j * (cw + 12), y, cw, rh - 90, fits[j], None)
            _text(c, 64 + j * (cw + 12), y + rh - 64, lab, 15)
        _film(c, 970, y, 380, rh - 90, film)
        _text(c, 970, y + rh - 64, "grey pass, small", 14)
        _text(c, 1410, y + rh - 64, "1/4: 270 feed", 14)
        _text(c, 60, y + rh - 36, "%s  (%s)%s" % (name, ver, "" if len(owners) == 1 else "  - " + own.split(" (")[0]), 21, True)
        _text(c, 60, y + rh - 12, note, 16)
        y += rh
    s.write_to_png(out)


def page_context(out):
    s, c = _page()
    _header(c, "07  In the frame", "Crops of the board frames (1080 x 1920) where the props are used, at 1:2. Below each: what to look at.")
    crops = [
        ("on5_board_4.3a_v6.png", (120, 360, 900, 1260), "4.3a: the coin into the case; the trumpet; the granny knitting"),
        ("on5_board_4.3b_v6.png", (120, 300, 1080, 1300), "4.3b: the gift handed over (both hands); the beard; the granny sees"),
        ("on5_board_4.3c_v6.png", (180, 560, 1080, 1460), "4.3c: she goes with the bottle; he plays; the case"),
        ("on5_board_5.2a_v4.png", (250, 450, 1000, 1350), "5.2a: the cork in her teeth, the bow"),
        ("on5_board_5.2c_v4.png", (300, 600, 1060, 1350), "5.2c: the bottle tipped, the drops, the glass"),
        ("on5_board_5.3a_v11.png", (120, 700, 1080, 1500), "5.3a: the stuck forks aimed at her, the caught fork"),
    ]
    cw, ch = 700, 520
    for i, (f, box, lab) in enumerate(crops):
        x = 60 + (i % 2) * (cw + 80); y = 220 + (i // 2) * (ch + 90)
        im = Image.open(os.path.join(SETS, f)).convert("RGB").crop(box)
        im.thumbnail((cw, ch))
        tmp = "/tmp/_ctx.png"; im.save(tmp)
        src = cairo.ImageSurface.create_from_png(tmp)
        c.save(); c.set_source_surface(src, x, y); c.paint(); c.restore()
        _text(c, x, y + ch + 34, lab, 18)
    s.write_to_png(out)


def page_tests(out):
    s, c = _page()
    _header(c, "08  Tests so far (fresh viewers, no names given)", "What two cold viewers per round called each prop. 2/2 = both named it as meant.")
    rows = [
        ("Silhouettes alone, 270 px (v3)", ""),
        ("  fork", "2/2 'fork' (sure)"), ("  whistle", "2/2 'whistle on a cord' (sure)"), ("  glass", "2/2 'wine glass' (sure)"),
        ("  beard", "0/2 'bead necklace on two cords'"), ("  trumpet case (shut)", "0/2 'carrot / baguette'"), ("  cork", "0/2 'paper cup'"),
        ("In the frame (4.3 v5, then v6)", ""),
        ("  trumpet, beard, case, bottle, knitting, yarn ball, bench", "2/2 named and placed with their owners"),
        ("  the bottle", "2/2 'poison' (skull label), handed Santa -> her"),
        ("  the coin", "v5 'a pill?'; v6 85 % / fairly sure"),
        ("  the trumpet's mouthpiece", "v5 'a cigarette' -> v6 gold, short: not mentioned"),
        ("  the case", "v6: 'case' 90 %, 'violin-shaped' (1 of 2)"),
        ("Still open", ""),
        ("  at 270 px in a wide shot", "the bottle in her hand and the knitting become blobs"),
        ("  Don's grey ear pieces, the stain", "rig and a planted stain: not props, but viewers ask"),
    ]
    y = 250
    for a, b in rows:
        bold = not a.startswith("  ")
        _text(c, 60, y, a.strip() if bold else a, 24 if bold else 21, bold)
        if b:
            _text(c, 760, y, b, 21)
        y += 44 if bold else 38
    sil = os.path.join("/tmp", "sil_q8", "shapes_270.png")
    if os.path.exists(sil):
        src = cairo.ImageSurface.create_from_png(sil)
        c.save(); c.translate(60, y + 30); c.scale(1.6, 1.6); c.set_source_surface(src, 0, 0); c.paint(); c.restore()
        _text(c, 60, y + 30 + 1.6 * src.get_height() + 30, "the silhouettes tested: 1 beard, 2 case (shut), 3 fork, 4 whistle, 5 glass, 6 cork", 18)
    s.write_to_png(out)


def main(d):
    os.makedirs(d, exist_ok=True)
    items = props()
    pages = []
    p = os.path.join(d, "on5_props_review_01_brief.png"); page_brief(p); pages.append(p)
    p = os.path.join(d, "on5_props_review_02_overview.png"); page_overview(p, items); pages.append(p)
    owners = []
    for it in items:
        if it[0] not in owners:
            owners.append(it[0])
    groups = [owners[0:1], owners[1:2], owners[2:3], owners[3:5]]
    for i, g in enumerate(groups):
        p = os.path.join(d, "on5_props_review_%02d_%s.png" % (3 + i, "_".join(o.split()[0].lower() for o in g)))
        page_owner(p, g, items, 3 + i); pages.append(p)
    p = os.path.join(d, "on5_props_review_07_in_the_frame.png"); page_context(p); pages.append(p)
    p = os.path.join(d, "on5_props_review_08_tests.png"); page_tests(p); pages.append(p)
    ims = [Image.open(q).convert("RGB") for q in pages]
    ims[0].save(os.path.join(d, "on5_props_review_v1.pdf"), save_all=True, append_images=ims[1:], resolution=150)
    return pages


if __name__ == "__main__":
    for p in main(sys.argv[1] if len(sys.argv) > 1 else "/tmp/on5_review"):
        print(p)
