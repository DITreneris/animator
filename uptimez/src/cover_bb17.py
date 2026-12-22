"""Covers for episode 17 "The Big Bang" (1080x1920), three versions, each one emotion / one conflict / one object / one
headline (docs/rules-covers.md par. 0-2; lessons 45-48, 284). Drawn with the film's own rigs, sets and looks at 2x
(logical 540x960, device scale 2): no film frame is cropped. The Client in his E14 garage look (oil, rag), as the film.
  A  HE NEVER PAYS.  the terrace: Father calm with his cigar; the Client in shock at the burning $80 bill falling
                     between them (the film's cause, 0:01).
  B  ALMOST DONE.    Don beaming, eyes shut, his back to the coffee machine: the dial in the red, steam, sparks.
  C  REST IN PEACE.  the terrace: both men deadpan at the rail, a column of black smoke rising behind them.
Hands stay out of frame (the cameras crop at the chest): E17's hands are Gemini cut-outs per shot, never redrawn.
Usage: python3 cover_bb17.py outdir   (writes bb17_cover_A/B/C.png and bb17_cover_checks.png)"""
import os
import sys
import math
import random
import cairo
import kit
import pt_room as R
import canon_hands

INK = (0.13, 0.11, 0.10)
GOLD = (0.98, 0.80, 0.22)


def client_look():
    """the film's Client: E14 oil, the palm print, the rag; forearms dirty skin (bb_talkboard3.client_look, V4.5b)"""
    import client_ps as cp
    import rv_layouts as rl
    import client_of as cof
    cp.CLEAN[0] = False
    cp.overlay = rl._overlay0
    cof.POCKET_RAG[0] = True
    cp.ARMS_SKIN[0] = True
    import client_ob as cob
    cob.SHOCK_TEETH[0] = False          # Tomas 21 Dec: the white block in his mouth crossed the lip at cover size


def surface():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1080, 1920)
    s.set_device_scale(2, 2)
    c = cairo.Context(s)
    return s, c, kit.Ctx(c, 0)


def headline(c, txt, y, size=78, col=GOLD):
    """the series' joke-cover title (thumb_da15a.headline at half scale): Lilita One, a fat ink outline, a soft drop"""
    c.select_font_face("Lilita One"); c.set_font_size(size)
    e = c.text_extents(txt)
    while e.x_advance > 480:
        size -= 2; c.set_font_size(size); e = c.text_extents(txt)
    x = 270 - e.x_advance / 2
    c.move_to(x + 4, y + 5); c.text_path(txt); c.set_source_rgba(0, 0, 0, 0.35); c.fill()
    c.move_to(x, y); c.text_path(txt)
    c.set_source_rgb(*INK); c.set_line_width(12); c.set_line_join(1); c.stroke_preserve()
    c.set_source_rgb(*col); c.fill()


BRAND_Y = [292]


def brand(c):
    """the brand once, small (rules-covers 1.8)"""
    c.select_font_face("Lilita One"); c.set_font_size(17)
    t = "UPTIMEZ INC."
    e = c.text_extents(t)
    c.move_to(270 - e.x_advance / 2, BRAND_Y[0]); c.text_path(t)
    c.set_source_rgba(*INK, 0.9); c.set_line_width(4); c.set_line_join(1); c.stroke_preserve()
    c.set_source_rgb(1, 1, 1); c.fill()


def flame(c, x, y, h, w):
    """a cartoon flame with an ink outline: red, orange, yellow tongues"""
    for k_, (col, sc) in enumerate((((0.86, 0.18, 0.08), 1.0), ((1.0, 0.55, 0.10), 0.72), ((1.0, 0.86, 0.25), 0.42))):
        hh, ww = h * sc, w * sc
        c.new_path(); c.move_to(x - ww / 2, y)
        c.curve_to(x - ww * 0.75, y - hh * 0.45, x - ww * 0.15, y - hh * 0.55, x - ww * 0.05, y - hh)
        c.curve_to(x + ww * 0.1, y - hh * 0.62, x + ww * 0.35, y - hh * 0.78, x + ww * 0.3, y - hh * 0.95)
        c.curve_to(x + ww * 0.75, y - hh * 0.5, x + ww * 0.62, y - hh * 0.1, x + ww / 2, y)
        c.close_path()
        if k_ == 0:
            c.set_source_rgb(*INK); c.set_line_width(4); c.set_line_join(1); c.stroke_preserve()
        c.set_source_rgb(*col); c.fill()


def bill(c, x, y, ang, w=118, h=64):
    """the unpaid $80: a white invoice with $80 in red, its top edge burning (screen coordinates)"""
    c.save(); c.translate(x, y); c.rotate(ang)
    c.rectangle(-w / 2, -h / 2, w, h)
    c.set_source_rgb(*INK); c.set_line_width(4); c.stroke_preserve()
    c.set_source_rgb(0.98, 0.97, 0.92); c.fill()
    c.select_font_face("Lilita One"); c.set_font_size(h * 0.62)
    t = "$80"; e = c.text_extents(t)
    c.move_to(-e.x_advance / 2, h * 0.24); c.set_source_rgb(0.80, 0.10, 0.08); c.show_text(t)
    c.set_source_rgba(0.25, 0.15, 0.05, 0.55)                         # the charred edge
    c.rectangle(-w / 2, -h / 2, w, h * 0.12); c.fill()
    flame(c, -w * 0.22, -h / 2 + 2, h * 1.25, w * 0.42)
    flame(c, w * 0.16, -h / 2 + 2, h * 1.6, w * 0.5)
    c.restore()


def cigar(c, x, y, sc=1.0):
    """the cigar in his mouth, lit, a thin smoke curl (world coordinates, as bb_talkboard._cigar, inked)"""
    c.save(); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.set_source_rgb(*INK); c.set_line_width(6.0 * sc); c.move_to(x, y); c.line_to(x + 15 * sc, y + 2 * sc); c.stroke()
    c.set_source_rgb(0.42, 0.24, 0.12); c.set_line_width(4.0 * sc); c.move_to(x, y); c.line_to(x + 15 * sc, y + 2 * sc); c.stroke()
    gl = cairo.RadialGradient(x + 16 * sc, y + 2 * sc, 0, x + 16 * sc, y + 2 * sc, 7 * sc)      # the ember glows
    gl.add_color_stop_rgba(0, 1, 0.55, 0.1, 0.7); gl.add_color_stop_rgba(1, 1, 0.55, 0.1, 0.0)
    c.set_source(gl); c.arc(x + 16 * sc, y + 2 * sc, 7 * sc, 0, 6.3); c.fill()
    c.set_source_rgb(1, 0.38, 0.06); c.arc(x + 16 * sc, y + 2 * sc, 2.6 * sc, 0, 6.3); c.fill()
    c.set_source_rgb(1, 0.92, 0.55); c.arc(x + 16.3 * sc, y + 1.7 * sc, 1.2 * sc, 0, 6.3); c.fill()
    c.set_source_rgba(0.55, 0.55, 0.55, 0.75); c.set_line_width(1.3)
    c.move_to(x + 16 * sc, y); c.curve_to(x + 12 * sc, y - 10, x + 22 * sc, y - 16, x + 16 * sc, y - 28); c.stroke()
    c.restore()


def puffs(c, items, shade=(0.30, 0.29, 0.30), body=(0.40, 0.39, 0.41), lite=(0.52, 0.51, 0.53)):
    """cartoon smoke as one cloud (runway-shot-from-canon par. 6): all rims first, then the shade, then the body"""
    for x, y, r in items:
        c.arc(x, y, r + 3.5, 0, 6.3); c.set_source_rgb(*INK); c.fill()
    for x, y, r in items:
        c.arc(x, y, r, 0, 6.3); c.set_source_rgb(*shade); c.fill()
    for x, y, r in items:
        c.arc(x - r * 0.12, y - r * 0.14, r * 0.8, 0, 6.3); c.set_source_rgb(*body); c.fill()
    for x, y, r in items:
        c.arc(x - r * 0.3, y - r * 0.34, r * 0.34, 0, 6.3); c.set_source_rgb(*lite); c.fill()


# ---------------------------------------------------------------- the terrace (A, C)

def terrace(c, k, cam, father_face="hard", father_look=(-0.8, 0.0), client_face="shock", client_look_=(-0.5, 0.9),
            behind=None, front=None):
    import tr_set
    import dh_cast as dc
    import client_ps as cp
    fx, cx, F = FX[0], CX[0], tr_set.MID              # cover placement: closer than the film's marks (440, 575)
    tr_set.LIGHTS[0] = False
    try:
        c.save(); R.view(c, *cam); tr_set.scene(c); c.restore()
    finally:
        tr_set.LIGHTS[0] = True
    if behind:
        behind(c)
    heads = {}
    c.save(); R.view(c, *cam)
    import da_set as ds
    with canon_hands.people(), ds.no_badges():
        heads["Father"] = dc.father(k, fx, F, 0.581672, "stand", father_face, father_look) or {}
        heads["Client"] = cp.client(k, cx, F, 0.52, face=client_face, look=client_look_) or {}
    hx, hy = heads["Father"]["head"]
    cigar(c, hx + 6, hy + 18.5)                         # on his lower lip (Tomas 21 Dec)
    c.restore()
    if front:
        front(c)
    return heads


CAM_T = (514, 281, 4.0)
FX, CX = [470.0], [560.0]


CAM_A = (514, 289, 4.2)      # polish (Tomas 21 Dec, "poliruojam dar"): 5 % closer, the two men ~20 px higher


def cover_a(out):
    s, c, k = surface()
    terrace(c, k, CAM_A, "hard", (-0.8, 0.0), "shock", (-0.55, 0.95),
            front=lambda c: bill(c, 290, 742, -0.18, w=188, h=100))     # the $80 +25 % (its flames grow with it)
    headline(c, "HE NEVER PAYS.", 178)                                   # no brand line: the film says the series
    s.write_to_png(out)


def column(c):
    """the black smoke rising from the 6th floor behind the rail (the film's last shot, 10.2), between the two heads"""
    rnd = random.Random(17)
    items = []
    for i in range(26):
        u = i / 25.0
        y = 790 - u * 500
        x = 290 + math.sin(u * 5.2) * 26 + u * 30
        r = 46 + 30 * u + rnd.uniform(-6, 6)
        items.append((x + rnd.uniform(-14, 14), y, r))
    puffs(c, items[::-1], shade=(0.17, 0.16, 0.17), body=(0.26, 0.25, 0.27), lite=(0.38, 0.37, 0.40))


def cover_c(out):
    s, c, k = surface()
    terrace(c, k, CAM_T, "hard", (0.0, 0.0), "plain", (0.0, 0.0), behind=column)
    BRAND_Y[0] = 208
    headline(c, "REST IN PEACE.", 178)
    brand(c)
    s.write_to_png(out)


# ---------------------------------------------------------------- the office (B)

CAM_B = (762, 246, 2.3)


def cover_b(out):
    import rv_set_bp as S
    import don_ps as dp
    s, c, k = surface()
    c.set_source_rgb(1, 1, 1); c.paint()
    keep, kv2, kst = S.pam, S.PROPS_V2[0], dict(S.PROPS_STATE)
    S.pam = lambda k_: None
    S.PROPS_V2[0] = True
    S.PROPS_STATE.update(chair="none", tag="TOMORROW", needle="red")
    try:
        S.scene(k, CAM_B)
    finally:
        S.pam, S.PROPS_V2[0] = keep, kv2; S.PROPS_STATE.clear(); S.PROPS_STATE.update(kst)
    c.save(); R.view(c, *CAM_B)
    rnd = random.Random(5)                                    # the machine about to go: a red glow, shake lines,
    gl = cairo.RadialGradient(800, 330, 10, 800, 330, 90)      # sparks, black smoke from its top (the film's 3.1i/5.5)
    gl.add_color_stop_rgba(0, 1.0, 0.25, 0.08, 0.55); gl.add_color_stop_rgba(1, 1.0, 0.25, 0.08, 0.0)
    c.set_source(gl); c.arc(800, 330, 90, 0, 6.3); c.fill()
    c.set_source_rgb(*INK); c.set_line_width(2.2); c.set_line_cap(1)
    for (x0, y0, x1, y1) in ((842, 318, 852, 312), (845, 332, 856, 332), (842, 346, 852, 352)):
        c.move_to(x0, y0); c.line_to(x1, y1); c.stroke()
    for (x, y, r) in ((850, 300, 7), (838, 290, 5), (856, 322, 5)):
        c.save(); c.translate(x, y); c.move_to(r, 0)
        for i in range(1, 9):
            a = i * math.pi / 4; rr = r if i % 2 == 0 else r * 0.4
            c.line_to(rr * math.cos(a), rr * math.sin(a))
        c.close_path(); c.set_source_rgb(*INK); c.set_line_width(1.6); c.stroke_preserve()
        c.set_source_rgb(1.0, 0.85, 0.2); c.fill(); c.restore()
    puffs(c, [(792 - i * 3 + math.sin(i * 0.9) * 5 + rnd.uniform(-3, 3), 244 - i * 13, 6 + i * 2.3) for i in range(7)][::-1],
          shade=(0.20, 0.19, 0.20), body=(0.30, 0.29, 0.31), lite=(0.44, 0.43, 0.46))
    c.restore()
    c.save(); R.view(c, *CAM_B)
    import da_set as ds
    with canon_hands.people(), ds.no_badges():
        dp.don(k, 716, 592, 0.95, "stand", "pleased", (0.4, 0.0))     # a nearer plane for the cover
    c.restore()
    BRAND_Y[0] = 262
    headline(c, "ALMOST DONE.", 222)
    brand(c)
    s.write_to_png(out)
    BRAND_Y[0] = 292


def checks(paths, out):
    """full size, 120x213 feed, the 1080x1440 grid crop (y 240-1680), per version"""
    from PIL import Image, ImageDraw
    n = len(paths)
    W = n * (300 + 120 + 225 + 40) + 40
    sheet = Image.new("RGB", (W, 560), "white"); d = ImageDraw.Draw(sheet)
    x = 20
    for p in paths:
        im = Image.open(p).convert("RGB")
        sheet.paste(im.resize((300, 533)), (x, 20)); d.text((x, 4), os.path.basename(p), fill=0)
        sheet.paste(im.resize((120, 213)), (x + 310, 20)); d.text((x + 310, 238), "feed 120", fill=0)
        sheet.paste(im.crop((0, 240, 1080, 1680)).resize((225, 300)), (x + 440, 20)); d.text((x + 440, 324), "grid crop", fill=0)
        x += 300 + 120 + 225 + 40
    sheet.save(out)


if __name__ == "__main__":
    od = sys.argv[1] if len(sys.argv) > 1 else "."
    client_look()
    ps = [os.path.join(od, "bb17_cover_%s.png" % v) for v in "ABC"]
    cover_a(ps[0]); cover_b(ps[1]); cover_c(ps[2])
    checks(ps, os.path.join(od, "bb17_cover_checks.png"))
    print("wrote", *ps)
