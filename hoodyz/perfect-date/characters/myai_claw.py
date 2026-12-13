"""MY AI's claw: a series prop (Photo Booth, 12 Dec; Tomas: "pasiskolinam ir pasidarom savo, mums reikes ateityje").
Borrowed from UptimeZ's robot gripper (animator uptimez/src/rv_keys.py `_gripper`: two jaws closed on the thing held;
its cold round, 2 of 2: a claw alone at the frame's edge reads "hard to tell it is a robot", so show the elbow and a
second segment), redrawn in MY AI's own style: white, INK outline at the rig's weight, the round mitt kept, two jaws out
of it, one blue LED (the visor's EYE colour) on the mitt.
Not used by any shipped film (myai.py is untouched); an episode opts in by importing it.

draw(c, x, y, ang, s=1, open_=0, gap=10): (x, y) the mitt's centre; ang the direction the jaws point (radians); s the
  rig scale; open_ 0 = jaws closed on a thing `gap` thick (rig units), 1 = wide open. Draw the held thing FIRST (its butt
  between the jaws, ending at the mitt), then the claw over it.
jaw_tips(x, y, ang, s, gap): where the jaws close, to place the held thing.
Writes myai_claw_sheet.png when run."""
import os, sys, math, cairo
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..')); sys.path.insert(0, HERE)
from kit import INK, WHITE, fs, ell, hx
import myai as A

R = A.HAND_R                     # 21: the mitt
JW = 10                          # a jaw's thickness (white)
OL = 6                           # its INK outline, each side
JL = 40                          # a jaw's length from its root
ROOT = .55 * R                   # roots inside the mitt's rim

def _jaw(c, side, gap, open_):
    """One jaw in the claw's frame (x along the jaws), side +1 below, -1 above. Its outline's inner edge sits on the
    held thing's edge (gap = the thing's thickness); the tip bends in to just touch it."""
    y0 = side * (gap / 2 + JW / 2 + OL)
    c.save(); c.translate(ROOT, y0); c.rotate(side * math.radians(38) * open_)
    pts = [(-ROOT, -side * 4), (JL * .70, 0), (JL, -side * (JW / 2 + OL) * .55)]
    for wd, col in ((JW + 2 * OL, INK), (JW, WHITE)):
        c.new_path(); c.move_to(*pts[0])
        for p in pts[1:]: c.line_to(*p)
        c.set_source_rgb(*col); c.set_line_width(wd); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
    c.restore()

def draw(c, x, y, ang, s=1.0, open_=0.0, gap=10):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    for side in (-1, 1): _jaw(c, side, gap, open_)
    ell(c, 0, 0, R, R); fs(c, WHITE, 6)                                               # the mitt over the jaws' roots
    ell(c, -R * .22, -R * .30, 4.2, 4.2); c.set_source_rgb(*A.EYE); c.fill()          # the LED
    c.restore()

def jaw_tips(x, y, ang, s=1.0, gap=10):
    u = (math.cos(ang), math.sin(ang)); d = (ROOT + JL * .85) * s
    return (x + u[0] * d, y + u[1] * d)

if __name__ == '__main__':
    W_, H_ = 1200, 520
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W_, H_); c = cairo.Context(surf); c.set_source_rgb(.95, .96, .97); c.paint()
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    def handle(c, x, y, ang, L, th):
        c.save(); c.translate(x, y); c.rotate(ang); c.rectangle(-8, -th / 2, L, th); c.set_source_rgb(*hx('8a4b2a')); c.fill_preserve()
        c.set_source_rgb(*INK); c.set_line_width(5); c.stroke(); c.restore()
    def arm_to(c, pts, s):
        for wd, col in ((A.ARM_W * s + 16, INK), (A.ARM_W * s, WHITE)):
            c.new_path(); c.move_to(*pts[0])
            for p in pts[1:]: c.line_to(*p)
            c.set_source_rgb(*col); c.set_line_width(wd); c.stroke()
    cells = [('closed, empty', 0, False), ('open', 1, False), ('holding a handle', 0, True)]
    for i, (lab, op, hold) in enumerate(cells):
        x0 = 60 + i * 380; s = 2.4; mx, my = x0 + 110, 250
        arm_to(c, [(x0 - 60, 470), (x0 + 10, 330), (mx, my)], s)
        if hold: handle(c, mx + 10, my, 0, 230, 34)
        draw(c, mx, my, 0, s, op, gap=34 / s if hold else 2)
        c.set_source_rgb(0, 0, 0); c.select_font_face('DejaVu Sans'); c.set_font_size(20); c.move_to(x0, 500); c.show_text(lab)
    surf.write_to_png(os.path.join(HERE, 'myai_claw_sheet.png')); print('myai_claw_sheet.png')
