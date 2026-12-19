"""Cover v4 for "The Best Candidate": the v3.1 picture unchanged, the title in gold and red.

Tomas, 16 Dec: "zalias virselis nera einamas Youtube, darom gold and red pavadinima, visa koncepta islaikom."
So the picture is v3.1 byte for byte (thumb_bc_v3.cover_b: the BIAS MONITOR's green tick, Mom with her handbag in
front, Don uneasy behind) and only `headline` changes. The gold is the series' own title gold, imported from
Happy Compliance v12's cover (`cover_hc_v12.GOLD`/`headline_gold`, rules-covers 1.8: reuse by import, never a
redrawn copy); the red is the film's own set red (bc_set.RED).

Three readings of "gold and red", picked at feed size (rules-covers 1.4, lesson 45):

R1  gold letters, red rim   the canon gold fill and dark outline, a red band outside the outline
R2  100% red / UNBIASED gold  the two words in the two colours, the canon dark outline on both
R3  red letters, gold rim   the mirror of R1: red fill, a gold band outside the outline

Usage: python3 thumb_bc_v4.py sheet OUTDIR   (the three titles + checks)
       python3 thumb_bc_v4.py ban OUTDIR     (v4b: the ban sign, Don's face strip)
       python3 thumb_bc_v4.py final ../the-best-candidate   (the pick: TOO OLD? -> bc_cover_v4.png + checks)

The pick (16 Dec, /grill-me): none of R1-R3/A1-A3 but v4b below: TOO OLD? in yellow, a crossed-out 60+ on the
monitor's red AGEISM screen, Mom sweet, Don panic_o (lesson 299).
"""
import os
import sys

import cairo

import thumb_bc_v3 as T3
import cover_hc_v12 as HC            # the series' title gold, imported (rules-covers 1.8)

INK = T3.INK
GOLD = ((0.99, 0.86, 0.50), (0.96, 0.74, 0.26), (0.86, 0.60, 0.16))     # HC v12 headline_gold(soft=True)
RED = ((0.93, 0.33, 0.30), (0.82, 0.16, 0.18), (0.60, 0.07, 0.11))      # bc_set.RED, lifted and deepened
assert HC.GOLD and callable(HC.headline_gold)                            # the gold comes from the HC v12 cover


def _grad(top, bot, stops):
    g = cairo.LinearGradient(0, top, 0, bot)
    g.add_color_stop_rgb(0.0, *stops[0])
    g.add_color_stop_rgb(0.45, *stops[1])
    g.add_color_stop_rgb(1.0, *stops[2])
    return g


def headline_gold_red(c, txt, y, size=150, max_w=960, lw=22, rim=None, fill=GOLD, split=None):
    """thumb_bc_v3.headline with a gradient fill and an optional coloured rim outside the dark outline.

    rim:   (colour, extra width) drawn under the dark outline, so the letters keep their canon contrast.
    split: (n, stops_a, stops_b) fills the first n characters with stops_a and the rest with stops_b.
    """
    c.save(); c.identity_matrix()
    c.select_font_face("Lilita One"); c.set_font_size(size)
    e = c.text_extents(txt)
    while e.x_advance > max_w:
        size -= 4; c.set_font_size(size); e = c.text_extents(txt)
    x = 540 - e.x_advance / 2 - e.x_bearing
    top, bot = y + e.y_bearing, y + e.y_bearing + e.height

    c.move_to(x + 8, y + 10); c.text_path(txt); c.set_source_rgba(0, 0, 0, 0.35); c.fill()
    if rim is not None:
        col, extra = rim
        c.move_to(x, y); c.text_path(txt)
        c.set_source_rgb(*col); c.set_line_width(lw + extra); c.set_line_join(1); c.stroke()
    c.move_to(x, y); c.text_path(txt)
    c.set_source_rgb(*INK); c.set_line_width(lw); c.set_line_join(1); c.stroke_preserve()
    if split is None:
        c.set_source(_grad(top, bot, fill)); c.fill()
    else:
        n, sa, sb = split
        c.new_path()
        cut = x + e.x_bearing + c.text_extents(txt[:n]).x_advance
        spans = ((x + e.x_bearing - 40, cut, sa), (cut, x + e.x_bearing + e.x_advance + 40, sb))
        for x0, x1, stops in spans:
            c.save()
            c.move_to(x, y); c.text_path(txt); c.clip()
            c.rectangle(x0, top - 40, x1 - x0, e.height + 80); c.clip()
            c.set_source(_grad(top, bot, stops)); c.paint()
            c.restore()
    c.save(); c.move_to(x, y); c.text_path(txt); c.clip()                 # the light rim on the letters' top edge
    c.set_source_rgba(1, 0.97, 0.85, 0.55)
    c.rectangle(x - 10, top - 4, e.x_advance + 20, e.height * 0.16); c.fill()
    c.restore()
    c.restore()


VARIANTS = {
    "R1": dict(fill=GOLD, rim=(RED[1], 16)),
    "R2": dict(split=(4, RED, GOLD)),                                     # "100%" red, " UNBIASED." gold
    "R3": dict(fill=RED, rim=(GOLD[1], 16)),
    # Tomas, 16 Dec: "o gal geriau AGEISM DETECTED! ir raudonai?" - the monitor's own machine words, in red
    "A1": dict(fill=RED, rim=(GOLD[1], 16), text="AGEISM DETECTED!"),
    "A2": dict(fill=RED, text="AGEISM DETECTED!"),                        # red, the canon dark outline only
    "A3": dict(fill=RED, rim=(GOLD[1], 16), text="NO BIAS DETECTED."),    # the monitor's own line in the film
}


def cover(name):
    """The v3.1 picture, only the headline swapped."""
    kw = dict(VARIANTS[name])
    text = kw.pop("text", None)
    old = T3.headline
    T3.headline = lambda c, txt, yy, size=124, col=(1, 1, 1): headline_gold_red(
        c, text or txt, yy, size=size, **kw)
    try:
        return T3.cover_b()
    finally:
        T3.headline = old


def _checks(out, pngs, labels, tag):
    """rules-covers 2: full size, 120x213 feed, grid crop 1080x1440, old vs new at 120 px."""
    from PIL import Image, ImageDraw
    old = Image.open("../the-best-candidate/bc_cover_v3_1.png").convert("RGB")
    ims = [Image.open(p).convert("RGB") for p in pngs]
    n = len(ims)
    W_ = 300
    sheet = Image.new("RGB", (max(W_ * n + 20 * (n + 1), 700), 534 + 30 + 400 + 30 + 240 + 40), "white")
    dr = ImageDraw.Draw(sheet)
    for i, (lab, im) in enumerate(zip(labels, ims)):
        x = 20 + i * (W_ + 20)
        sheet.paste(im.resize((W_, 534), Image.LANCZOS), (x, 10))
        dr.text((x, 548), "%s  full size" % lab, fill="black")
        g = im.crop((0, 240, 1080, 1680)).resize((W_, 400), Image.LANCZOS)
        sheet.paste(g, (x, 574)); dr.text((x, 978), "grid crop 1080x1440", fill="black")
    y = 1010
    feed = [("v3.1 (old)", old)] + list(zip(labels, ims))
    for i, (lab, im) in enumerate(feed):
        sheet.paste(im.resize((120, 213), Image.LANCZOS), (20 + i * 150, y))
        dr.text((20 + i * 150, y + 216), lab + " 120 px", fill="black")
    p = os.path.join(out, "bc_cover_v4_%s.png" % tag)
    sheet.save(p); print("wrote", p)


if __name__ == "__main__":
    T3.A.load_pushes()
    mode, out = sys.argv[1], sys.argv[2]
    os.makedirs(out, exist_ok=True)
    if mode in ("ban", "final"):
        pass
    elif mode in ("sheet", "ageism"):
        pngs, labels = [], []
        for name in (("R1", "R2", "R3") if mode == "sheet" else ("A1", "A2", "A3")):
            p = os.path.join(out, "bc_cover_v4_%s.png" % name)
            cover(name).write_to_png(p); print("wrote", name)
            pngs.append(p); labels.append(name)
        _checks(out, pngs, labels, "title_sheet" if mode == "sheet" else "ageism_sheet")
        T3.cover_b().write_to_png(os.path.join(out, "_reproduce_v3_1.png"))   # the import changed no rig
    elif mode not in ("ban", "final"):
        p = os.path.join(out, "bc_cover_v4.png")
        cover(mode).write_to_png(p); print("wrote", p)
        _checks(out, [p], ["v4 (%s)" % mode], "checks")


# ---- v4b (Tomas 16 Dec, /grill-me): crossed-out 60+ on a RED screen (the film's AGEISM state, script 3.7),
# ---- the title TOO OLD? in yellow, Mom sweet, Don in panic. Green leaves the cover.
import math
import kit
MON_RED = (0.82, 0.16, 0.18)                                   # bc_set_v3.RED: the monitor's AGEISM red
YELLOW = ((1.00, 0.94, 0.40), (1.00, 0.85, 0.10), (0.97, 0.70, 0.04))


def ban_sign(c, x, y, r, txt="60+"):
    """A road-sign ban: white disc, the number in ink, a red ring and a red slash over it (an icon, no words)."""
    c.new_path(); c.arc(x, y, r, 0, 2 * math.pi)
    c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(r * 0.10); c.stroke()
    c.new_path(); c.arc(x, y, r * 0.84, 0, 2 * math.pi)
    c.set_source_rgb(*MON_RED); c.set_line_width(r * 0.17); c.stroke()
    a = math.radians(45); rr = r * 0.84
    c.move_to(x - rr * math.cos(a), y - rr * math.sin(a)); c.line_to(x + rr * math.cos(a), y + rr * math.sin(a))
    c.set_line_cap(0); c.set_line_width(r * 0.17); c.stroke()
    c.select_font_face("Lilita One"); c.set_font_size(r * 0.86)      # the number over the slash, a white edge:
    e = c.text_extents(txt)                                          # under it the 0 was lost at 120 px
    c.move_to(x - e.width / 2 - e.x_bearing, y - e.y_bearing - e.height / 2); c.text_path(txt)
    c.set_source_rgb(1, 1, 1); c.set_line_width(r * 0.13); c.set_line_join(1); c.stroke_preserve()
    c.set_source_rgb(*INK); c.fill()


def monitor_ban(k, x, y, w, h):
    """The BIAS MONITOR in its canon frame (thumb_bc_v3.monitor_tick's), the screen in its AGEISM red."""
    kit.cut(k, [(x - w / 2 - 9, y - h / 2 - 9), (x + w / 2 + 9, y - h / 2 - 9), (x + w / 2 + 9, y + h / 2 + 9),
                (x - w / 2 - 9, y + h / 2 + 9)], (0.16, 0.16, 0.19), lw=3)
    kit.cut(k, [(x - w / 2, y - h / 2), (x + w / 2, y - h / 2), (x + w / 2, y + h / 2), (x - w / 2, y + h / 2)], MON_RED,
            shadow=False, lw=2)
    ban_sign(k.c, x, y, h * 0.45)


def cover_ban(don_face="panic", title="TOO OLD?", size=190):
    B, S = T3.B, T3.S
    mx = B.MOM_X

    def d(k):
        S.backdrop(k, 0.0, "clear")
        monitor_ban(k, mx + 50, S.FEET - 405, 150, 84)
        B.don_up(k, B.DON_X - 4, "stand", don_face, look=(-1, 0.3), tense=True)
        B.mom_up(k, mx, S.FEET, 1.0, "bag", "sweet", look=(0, 0), bag=True)
    surf, c = T3.stage((mx + 50, S.FEET - 292, 1.45 * T3.B1_ZOOM), d)
    headline_gold_red(c, title, 430, size=size, fill=YELLOW)
    return surf


def ban_main(out):
    from PIL import Image, ImageDraw
    faces = ["panic", "panic_o", "mortified", "obey"]
    if len(sys.argv) > 3:
        faces = [sys.argv[3]]
    ims = []
    for f in faces:
        p = os.path.join(out, "bc_cover_v4b_%s.png" % f)
        cover_ban(f).write_to_png(p); ims.append(Image.open(p).convert("RGB")); print("wrote", f)
    old = Image.open("../the-best-candidate/bc_cover_v3_1.png").convert("RGB")
    sh = Image.new("RGB", (20 + 5 * 150, 213 + 30 + 250 + 30), "white"); dr = ImageDraw.Draw(sh)
    for i, (lab, im) in enumerate([("v3.1 (old)", old)] + list(zip(faces, ims))):
        sh.paste(im.resize((120, 213), Image.LANCZOS), (20 + i * 150, 10)); dr.text((20 + i * 150, 226), lab, fill="black")
        sh.paste(im.crop((560, 760, 920, 1120)).resize((140, 140), Image.LANCZOS), (10 + i * 150, 250))
    sh.save(os.path.join(out, "bc_cover_v4b_face_strip.png")); print("wrote strip")


if len(sys.argv) > 1 and sys.argv[1] == "ban":
    ban_main(sys.argv[2])
if len(sys.argv) > 1 and sys.argv[1] == "final":           # the pick (Tomas 16 Dec): TOO OLD?, Don panic_o
    _p = os.path.join(sys.argv[2], "bc_cover_v4.png")
    cover_ban("panic_o").write_to_png(_p); print("wrote", _p)
    _checks(sys.argv[2], [_p], ["v4"], "checks")
