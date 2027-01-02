"""A2 work sheet for Gemini: the Golden Lion hoop sign in six states on flat green (layout only, Gemini paints it).
Library: lion_mark (S2/props/bag_sheet_v3.py), cat_ears + neon_text look (S2/split/club_s2_v1.py), brass of the club kit."""
import math, sys, cairo
import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import bag_sheet_v3 as B

W, H, CW, CH = 1200, 1800, 600, 600
GREEN = (0.0, 0.78, 0.0); INK = (0.17, 0.09, 0.05)
BRASS, BRASS_D, BRASS_L = (0.93, 0.70, 0.22), (0.70, 0.46, 0.10), (1.0, 0.90, 0.55)
NEON = (1.0, 0.15, 0.25); TUBE_OFF = (0.45, 0.30, 0.32); CREAM = (0.98, 0.93, 0.80)

def stroke_fill(c, fill, lw=6):
    c.set_source_rgb(*fill); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(lw); c.stroke()

def chains(c, x, top, y):
    for sx in (-1, 1):
        for i in range(int((y - top) / 22)):
            c.save(); c.translate(x + sx * 110, top + 11 + i * 22); c.scale(1, 1.6)
            c.new_path(); c.arc(0, 0, 6, 0, 2*math.pi); c.restore(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()

def hoop(c, x, y, r=150, sy=1.0, crest=True, plate="ok", centre=None):
    c.save(); c.translate(x, y); c.scale(1, sy)
    c.new_path(); c.arc(0, 0, r, 0, 2*math.pi); c.new_sub_path(); c.arc_negative(0, 0, r - 26, 2*math.pi, 0); c.restore(); c.save(); stroke_fill(c, BRASS)
    c.translate(x, y); c.scale(1, sy); c.new_path(); c.set_source_rgba(*BRASS_L, .9); c.set_line_width(5); c.arc(0, 0, r - 8, 3.6, 4.6); c.stroke()
    c.restore()
    if centre:
        lit = centre == "lit"
        c.save(); c.translate(x, y - 20); c.scale(2.6, 2.6); c.new_path()
        c.move_to(-26, 8); c.line_to(-20, -18); c.line_to(-8, -6); c.curve_to(-3, -8, 3, -8, 8, -6)
        c.line_to(20, -18); c.line_to(26, 8); c.curve_to(14, 20, -14, 20, -26, 8)
        if lit:
            for wd, al in ((10, .18), (5, .4)):
                c.set_source_rgba(*NEON, al); c.set_line_width(wd); c.stroke_preserve()
        c.set_source_rgb(*(NEON if lit else TUBE_OFF)); c.set_line_width(2.4); c.stroke()
        c.restore()
        c.select_font_face("Lilita One", 0, 0); c.set_font_size(46); e = c.text_extents("PAM-CAT")
        c.new_path(); c.move_to(x - e.width / 2 - e.x_bearing, y + 62); c.text_path("PAM-CAT")
        if lit:
            for wd, al in ((12, .15), (6, .3)):
                c.set_source_rgba(*NEON, al); c.set_line_width(wd); c.stroke_preserve()
        c.set_source_rgb(*((1, .6, .65) if lit else TUBE_OFF)); c.fill()
    # CLUB bar across the bottom of the hoop
    by = y + r * sy - 10
    c.save(); c.translate(x, by)
    c.new_path(); c.rectangle(-110, -26, 220, 52); stroke_fill(c, INK if False else (0.36, 0.10, 0.10))
    c.select_font_face("Lilita One", 0, 0); c.set_font_size(40); e = c.text_extents("CLUB")
    c.move_to(-e.width / 2 - e.x_bearing, 14); c.set_source_rgb(*BRASS); c.show_text("CLUB"); c.new_path()
    if plate == "cracked":
        c.move_to(-20, -26); c.line_to(-6, -4); c.line_to(-18, 8); c.line_to(-2, 26)
        c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
    c.restore(); c.new_path()
    if crest:
        lion(c, x, y - r * sy - 10, 2.4)
    elif centre:                                   # the empty mount where the crest was
        c.new_path(); c.rectangle(x - 14, y - r * sy - 22, 28, 18); stroke_fill(c, BRASS_D, 4)

def lion(c, x, y, s, rot=0):
    c.new_path(); c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); B.lion_mark(c); c.restore(); c.new_path()

def label(c, x, y, t):
    c.select_font_face("Inter", 0, 1); c.set_font_size(26); c.set_source_rgb(1, 1, 1)
    e = c.text_extents(t); c.new_path(); c.move_to(x - e.width / 2, y); c.show_text(t); c.new_path()

s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(s)
c.set_source_rgb(*GREEN); c.paint()
c.set_source_rgb(1, 1, 1); c.set_line_width(2)
for i in (1,): c.move_to(CW, 0); c.line_to(CW, H); c.stroke()
for j in (1, 2): c.move_to(0, CH * j); c.line_to(W, CH * j); c.stroke()
# 1 whole, hanging
chains(c, 300, 0, 330 - 100); hoop(c, 300, 330); label(c, 300, 585, "1  WHOLE, HANGING")
# 2 fallen flat on the floor, plate cracked
hoop(c, 900, 360, sy=.32, plate="cracked"); label(c, 900, 585, "2  FALLEN, PLATE CRACKED")
# 3 crest tipped off, lying beside the hoop
hoop(c, 280, 960, sy=.32, plate="cracked", crest=False); lion(c, 470, 900, 2.0, .9); label(c, 300, 1185, "3  CREST TIPPED OFF")
# 4 the lion crest alone, to be held in two hands
lion(c, 900, 880, 4.2); label(c, 900, 1185, "4  LION CREST ALONE (FRONT)")
# 5 new centre, tubes off, crest gone
chains(c, 300, 1200, 1530 - 100); hoop(c, 300, 1530, crest=False, centre="off"); label(c, 300, 1785, "5  PAM-CAT, NEON OFF")
# 6 new centre lit
chains(c, 900, 1200, 1530 - 100); hoop(c, 900, 1530, crest=False, centre="lit"); label(c, 900, 1785, "6  PAM-CAT, NEON ON")
s.write_to_png("hoop_work_v1.png")
