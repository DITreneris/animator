"""v5 (29 Nov): the same as v4, her umbrella now the approved prop (umbrella_on5 v2, mom_on5.PROP_V2). v4 kept.
v4 (29 Nov, Tomas: "bad: the granny lost her features, too big a gap between the ego and the super-ego"; his picks):
Mom's own glasses on the pearl chain on BOTH looks, her set grey curls in view under a small beanie pushed back. The switch
is the glasses and the eyes: on the nose and a warm smile (granny), pushed up on the curls and the keen look (agent).
v3's sheet is kept.
v3 (29 Nov, after the second outside review, "OK with corrections, 8.3/10", and Tomas's "tobulinam"): a silver rim
light (4 px) and a thin one behind; chin up, one hand behind her back; clear reading glasses; Don at a glance on the
board; the deduction ritual (knits, freezes, a brow up, pulls one thread, opens the board); the board as a half-frame
insert (5.7). v2's sheet is kept.
v2 (29 Nov, after the outside review "FAIL as a super-detective, OK as an agent disguised as a granny" and Tomas's
"tvarkom"): the agent's face "keen" (one brow cocked, calm, a corner of a smile), upright with her weight on the umbrella
like a cane, the collar up to the jaw, no pompom, a rim of light; and the board: the inside of her umbrella, three stages.
v1's sheet (uptimez-mom-on5-v1-sheet.png) is kept; mom_on5's v1 look is POMPOM[0] = True, COLLAR_HI[0] = False.
Model sheet and phone check for Mom in Office Noir 5: The Red Thread (mom_on5, 29 Nov).
Sheet: her last noir look (Office Noir 3's queen) beside the two new ones at one scale; the agent's four jobs with the
umbrella (stand, sword, hook, shield) and the granny's three (knitting, under the open umbrella, on it as a cane); the
two faces close; the cast at series scale (Sofia 0.47, Mom 0.50) with the red thread; the switch of 1.1 -> 1.2 at
phone size (270 px). Everything through the dream's look: grey, and only the yarn red (mom_on5.ACCENTS).
Usage: python3 mom_sheet_on5.py [out_dir] -> uptimez-mom-on5-v1-sheet.png"""
import sys
import math
import cairo
import kit
import engine_on as eo
import mom_on3 as q
import mom_on5 as m
import noir2_cast as n2
import alley_on5 as al
from kit import Ctx, INK

PAPER = (0.95, 0.93, 0.88)


def label(c, t, x, y, size=20, bold=True, col=INK):
    c.select_font_face("Inter", 0, 1 if bold else 0); c.set_font_size(size); c.set_source_rgb(*col)
    e = c.text_extents(t); c.move_to(x - e.x_advance / 2, y); c.show_text(t)


def wall(w, h, lamp_x):
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, w, h); c = cairo.Context(s)
    g = cairo.RadialGradient(lamp_x, h * 0.25, 20, lamp_x, h * 0.25, w * 0.75)
    g.add_color_stop_rgb(0, 0.80, 0.80, 0.80); g.add_color_stop_rgb(1, 0.38, 0.38, 0.40)
    c.set_source(g); c.paint()
    c.set_source_rgb(0.24, 0.24, 0.26); c.rectangle(0, h - 40, w, 40); c.fill()
    return s, c, Ctx(c, 0)


def looks(w=1640, h=600):
    s, c, k = wall(w, h, w / 2)
    fl = h - 44
    xs = [100, 290, 470, 650, 840, 1100, 1310, 1500]
    m.PROP_V2[0] = False
    m.agent(k, xs[0], fl, 0.6, "a_poise2")                                                     # v4, for comparison
    m.PROP_V2[0] = True
    R = lambda f: m.rim_light(k, f)
    R(lambda: m.agent(k, xs[1], fl, 0.6, "a_poise2", look=(0.5, 0)))
    R(lambda: m.agent(k, xs[2], fl, 0.6, "a_sword", brolly="shut"))
    R(lambda: m.agent(k, xs[3], fl, 0.6, "a_hook", brolly="shut"))
    R(lambda: m.agent(k, xs[4], fl, 0.6, "a_shield", brolly="open"))
    R(lambda: m.granny(k, xs[5], fl, 0.6, "g_knit"))
    R(lambda: m.granny(k, xs[6], fl, 0.6, "g_brolly", brolly="open"))
    R(lambda: m.granny(k, xs[7], fl, 0.6, "g_cane", brolly="cane"))
    eo.accent_pass(s, m.ACCENTS)
    names = ["v4 (the old umbrella)", "v5 agent, the duck cane", "sword (1.1)", "hook (2.1)", "shield (3.1)", "granny, knitting", "open (1.2, 3.3)",
             "cane (5.4)"]
    return s, xs, names


def ritual(w=1640, h=600):
    """The deduction (5.7): she knits; she freezes, one brow up; she pulls one thread taut; the board opens."""
    s, c, k = wall(w, h, w * 0.3)
    fl = h - 44
    R = lambda f: m.rim_light(k, f)
    R(lambda: m.granny(k, 160, fl, 0.75, "g_knit", look=(0.2, 0.4)))
    R(lambda: m.granny(k, 500, fl, 0.75, "g_knit", face="keen", look=(0.9, -0.1), lean=2.0, tilt=0.0, stoop=0.97))
    R(lambda: m.granny(k, 840, fl, 0.75, "g_tug", face="keen", look=(0.6, -0.6), lean=0.0, tilt=0.0, stoop=1.0))
    R(lambda: m.granny(k, 1180, fl, 0.75, "g_show", face="keen", look=(0.9, 0), lean=0.0, tilt=0.0, stoop=1.0, board=2))
    eo.accent_pass(s, m.ACCENTS)
    return s


def insert57():
    """5.7 as a phone frame: the board half the frame, Father's hat and eyes at the edge, Mom's glove on the handle."""
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, 540, 960); c = cairo.Context(s); k = Ctx(c, 0)
    g = cairo.RadialGradient(300, 420, 30, 300, 420, 520)
    g.add_color_stop_rgb(0, 0.42, 0.42, 0.44); g.add_color_stop_rgb(1, 0.08, 0.08, 0.10); c.set_source(g); c.paint()
    m.brolly_board(k, 300, 430, 250, 2)
    c.set_source_rgb(0.04, 0.04, 0.05)                               # Father at the left edge, the hat and one eye
    c.rectangle(-10, 640, 150, 340); c.fill()
    c.new_path(); c.move_to(-20, 650); c.line_to(170, 650); c.line_to(150, 630); c.line_to(0, 630); c.close_path(); c.fill()
    c.rectangle(10, 560, 110, 74); c.fill()
    c.set_source_rgb(0.62, 0.62, 0.64); c.new_path(); c.save(); c.translate(70, 700); c.scale(52, 60); c.arc(0, 0, 1, 0, 2 * math.pi)
    c.restore(); c.fill()
    c.set_source_rgb(1, 1, 1); c.new_path(); c.arc(92, 694, 9, 0, 2 * math.pi); c.fill()
    c.set_source_rgb(*INK); c.new_path(); c.arc(97, 692, 4, 0, 2 * math.pi); c.fill()
    eo.accent_pass(s, m.ACCENTS)
    return s


def faces(w=640, h=420):
    s, c, k = wall(w, h, w / 2)
    m.agent(k, 170, 230 + 294 * 1.75, 1.75, "a_stand", brolly=None, look=(0.6, 0), chin=6.0)
    m.granny(k, 470, 230 + 294 * 1.75, 1.75, "g_knit", knit=False, look=(-0.3, 0.2), lean=0.0, stoop=1.0)
    eo.accent_pass(s, m.ACCENTS)
    return s


def boards(w=1000, h=420):
    s, c, k = wall(w, h, w / 2)
    for i, st in enumerate((1, 2, 3)):
        m.brolly_board(k, 170 + i * 330, 205, 160, st)
    eo.accent_pass(s, m.ACCENTS)
    return s


def lineup(w=640, h=420):
    s, c, k = wall(w, h, w / 2)
    fl = h - 44
    n2.sofia(k, 120, fl, 0.47 * 0.92, "n_walk", umbrella_=False)
    o = m.rim_light(k, lambda: m.agent(k, 300, fl, 0.50 * 0.92, "a_poise2"))
    m.rim_light(k, lambda: m.granny(k, 500, fl, 0.50 * 0.92, "g_knit"))
    yx, yy = o["yarn"]
    m.yarn(k, [(yx, yy), (yx - 16, yy + 30), (yx - 8, yy + 110), (yx + 40, fl - 40), (yx + 120, fl - 8), (w + 10, fl - 4)])
    eo.accent_pass(s, m.ACCENTS)
    return s


def phone(which):
    """Shot 1.1 / 1.2 on the alley (camera A1): Sofia hurrying past, Mom behind her (agent, then granny)."""
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, 540, 960); c = cairo.Context(s); k = Ctx(c, 0)
    c.save(); al.view(c, *al.CAMS["A1"]); al.draw(k); c.restore()
    if which == "1.1":
        o = m.rim_light(k, lambda: m.agent(k, 400, 760, 0.80, "a_sword", brolly="shut", look=(-0.8, 0)), dx=-4.5, rgb=(0.86, 0.88, 0.94))
    else:
        o = m.rim_light(k, lambda: m.granny(k, 400, 760, 0.80, "g_brolly", brolly="open", look=(-0.6, 0.2)), dx=-4.5, rgb=(0.86, 0.88, 0.94))
    yx, yy = o["yarn"]
    m.yarn(k, [(yx, yy), (yx + 30, yy + 40), (500, 560), (548, 540)])
    n2.sofia(k, 150, 930, 0.80, "n_walk", umbrella_=False, look=(0.9, 0), lean=-3)
    eo.accent_pass(s, m.ACCENTS)
    return s


def sheet(out):
    W, H = 1700, 2490
    S = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(S)
    c.set_source_rgb(*PAPER); c.paint()
    label(c, "MOM in OFFICE NOIR 5: THE RED THREAD  (v5, 29 Nov: with the umbrella v2)", W / 2, 46, 30)
    label(c, "One woman, Mom as ever (her glasses on the pearl chain, her grey curls, the curler): glasses on the nose = the granny; "
          "glasses pushed up, eyes narrowed = the agent.", W / 2, 78, 16, False)
    ls, xs, names = looks()
    c.set_source_surface(ls, 30, 100); c.paint()
    for x, n in zip(xs, names):
        label(c, n, 30 + x, 730, 15)
    rs = ritual(); c.set_source_surface(rs, 30, 760); c.paint()
    for i, t in enumerate(("1  she knits", "2  she freezes: a brow up", "3  she pulls one thread", "4  the board opens")):
        label(c, t, 30 + 160 + i * 340, 1390, 16)
    label(c, "the deduction ritual (5.7)", 30 + 1500, 1390, 16)
    fs = faces(); c.set_source_surface(fs, 30, 1420); c.paint()
    label(c, "the switch: glasses up, keen (agent)  /  glasses on, sweet (granny)", 30 + 320, 1866, 16)
    lu = lineup(); c.set_source_surface(lu, 700, 1420); c.paint()
    label(c, "series scale: Sofia 0.47, Mom 0.50; a silver rim on the black", 700 + 320, 1866, 16)
    p1, p2 = phone("1.1"), phone("1.2")
    for i, p in enumerate((p1, p2)):
        c.save(); c.translate(1352 + i * 172, 1420); c.scale(0.31, 0.31); c.set_source_surface(p, 0, 0); c.paint(); c.restore()
        label(c, ("1.1", "1.2")[i] + " at 167 px", 1352 + i * 172 + 84, 1724, 13)
    bs = boards(); c.set_source_surface(bs, 30, 1900); c.paint()
    for i, t in enumerate(("1  alley (1.2): Sofia, Don", "2  club (5.7): + 6 more", "3  awake (7.5): + office, robot")):
        label(c, t, 30 + 170 + i * 330, 2342, 14)
    ins = insert57()
    c.save(); c.translate(1060, 1900); c.scale(0.5, 0.5); c.set_source_surface(ins, 0, 0); c.paint(); c.restore()
    label(c, "5.7 at 270 px (Father a stand-in shape)", 1060 + 135, 2396, 13)
    c.save(); c.translate(1360, 1760); c.scale(0.30, 0.30); c.set_source_surface(bs, 0, 0); c.paint(); c.restore()
    label(c, "the three boards at 300 px", 1360 + 150, 1900, 13)
    rules = ["Rules this sheet keeps (v4)",
             "- the one red is the yarn: hat, loose end, knitting, the board's threads and pins; she never looks angry: keen, calm",
             "- both looks are Mom: her glasses on the pearl chain, her curls, the curler; only the glasses' place and the eyes change",
             "- the board: drawings, no words; Don at the hub; on a phone it is shown as a half-frame insert",
             "- not yet: knit / hush / trumpet (pending rows), the hand behind her back (pending: 'hidden')"]
    for i, r in enumerate(rules):
        c.select_font_face("Inter", 0, 1 if i == 0 else 0); c.set_font_size(16); c.set_source_rgb(*INK)
        c.move_to(40, 2368 + i * 22); c.show_text(r)
    S.write_to_png(out)


if __name__ == "__main__":
    d = sys.argv[1] if len(sys.argv) > 1 else "../characters"
    sheet(d + "/uptimez-mom-on5-v5-sheet.png")
    print("ok")
