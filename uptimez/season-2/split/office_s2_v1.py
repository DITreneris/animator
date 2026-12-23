"""Season 2: the CEO office from inside (Tomas 20 Dec, "A": a room of its own with its own TV, so the bosses get the same
split shot as the staff). Sketch v1 for the set page ceo-office-set-v1.md: NOT a lock. World units and rules as the
Blueprint (960x540 world, floor line F 400, planes BACK 418 / MID 458 / FRONT 500) and the TV and camera as the hall's
split D (zoom 1.75; the TV's outer frame 74 % of the width, centred, top 13 %, bottom ~37 %).
Marks: 1 the CEO's chair behind the desk (the Client), 2 the guest seat at the desk's left (Father, folding chair),
3 a standing place at the desk's right (a visitor: Sofia, Don, Ruby). Season-2 looks are not drawn yet (S0.5).
  python3 office_s2_v1.py <ruby still png> <out dir>"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, "..", "..", "src"))
STILL, OUT = sys.argv[1], sys.argv[2]
sys.argv = [sys.argv[0], STILL, OUT]
import rv_poses                                            # first: its rv_hands.setup() runs da_arms.setup()
import split_s2_v1 as SP                                   # the TV, the rigs' wrappers, CE.setup()  # (Approved's order)
import cairo, cv2, numpy as np
import kit
from kit import Ctx, rect, cut
import bp_set as bs
import pt_room as R

W, H = 1080, 1920
CAM = (480, 254.2, 1.75)
TV = (372.7, 58.3, 214.6)                                  # D's TV, moved to this wall's centre
WALL_O = (0.80, 0.72, 0.60)                                # the office: a step darker and warmer than the hall's sand
PANEL, PANEL_DARK = bs.WOOD, bs.WOOD_DARK                  # the CEO door's wood, as a wainscot
CARPET = (0.48, 0.20, 0.22)                                # a deep wine carpet: the boss's floor
MARKS = {"ceo": (480, 458), "guest": (398, 486), "visitor": (592, 470)}   # sketch v1b: Father clear of the left edge


def office(k):
    c = k.c
    c.set_source_rgb(*WALL_O); c.rectangle(-200, -400, 1360, 800); c.fill()
    c.set_source_rgb(*PANEL); c.rectangle(-200, 300, 1360, 100); c.fill()          # the wainscot
    c.set_source_rgb(*PANEL_DARK); c.set_line_width(3)
    for x in range(-200, 1160, 70):
        c.rectangle(x + 8, 310, 54, 80); c.stroke()
    c.set_source_rgb(0.30, 0.24, 0.20); c.set_line_width(2.5); c.move_to(-200, 300); c.line_to(1160, 300); c.stroke()
    c.set_source_rgb(*CARPET); c.rectangle(-200, 400, 1360, 400); c.fill()
    c.set_source_rgb(0.25, 0.10, 0.12); c.rectangle(-200, 396, 1360, 8); c.fill()  # the baseboard
    for i, a in enumerate((0.05, 0.035)):                                             # the light from the TV
        c.set_source_rgba(1, 0.95, 0.85, a); c.arc(480, 140, 260 + 90 * i, 0, 6.3); c.fill()


def ceo_chair(k, x, f):
    """the tall chair behind the desk: office_inside's shape at character size, black, a gold stud."""
    cut(k, [(x - 34, f - 40), (x - 38, f - 250), (x - 28, f - 268), (x + 28, f - 268), (x + 38, f - 250), (x + 34, f - 40)],
        (0.14, 0.13, 0.13), shadow=False, lw=2.2)
    k.c.set_source_rgb(0.85, 0.68, 0.30); k.c.arc(x, f - 240, 4, 0, 6.3); k.c.fill()


def desk(k, x0=428, x1=572, top=368, f=500):
    """the executive desk seen front on: a top, a wood front to the floor, a blank gold plate (an icon, no words)."""
    rect(k, x0 - 8, top - 10, x1 - x0 + 16, 14, (0.93, 0.89, 0.80), 3301, shadow=False, lw=2.0)
    rect(k, x0, top + 4, x1 - x0, f - top - 4, PANEL, 3302, shadow=False, lw=2.0)
    for xx in (x0 + 14, (x0 + x1) / 2 + 6):
        rect(k, xx, top + 22, (x1 - x0) / 2 - 20, f - top - 44, PANEL_DARK, 3303, shadow=False, lw=1.4)
    rect(k, (x0 + x1) / 2 - 20, top - 22, 40, 12, (0.85, 0.68, 0.30), 3304, shadow=False, lw=1.4)
    k.c.set_source_rgba(0, 0, 0, 0.25); k.c.rectangle(x0 - 10, f, x1 - x0 + 20, 6); k.c.fill()


def father_seated(k, x, f):
    import rv_poses as rpo, rv_props2 as p2
    return rpo.father_folding(k, x, f, 0.581672, "B", chair_s=0.60, look=(0.3, -1),
                              chair_fn=lambda k_, xx, ff: p2.chair(k_, xx, ff, 0.60, "fixed"))


def visitor_mark(k, x, f):
    c = k.c
    c.set_source_rgba(0.95, 0.95, 0.95, 0.8); c.set_line_width(2.5); c.set_dash([8, 6])
    c.save(); c.translate(x, f); c.scale(1, 0.28); c.arc(0, 0, 36, 0, 6.3); c.restore(); c.stroke(); c.set_dash([])


def render(marks_on=True):
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    c = cairo.Context(s); k = Ctx(c, 0)
    c.save(); c.scale(2, 2); R.view(c, *CAM)
    office(k)
    SP.tv(k, *TV, pic=SP.ruby_16x9())
    ceo_chair(k, *MARKS["ceo"])
    SP.client(k, MARKS["ceo"][0], MARKS["ceo"][1], 0.52, look=(0, -1))
    if marks_on:
        visitor_mark(k, *MARKS["visitor"])
    desk(k)
    father_seated(k, *MARKS["guest"])
    c.restore()
    return np.ndarray((H, W, 4), np.uint8, s.get_data())[..., :3].copy()


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    img = render()
    cv2.imwrite(os.path.join(OUT, "office_s2_v1.png"), img)
    o = SP.checks(img)
    cv2.imwrite(os.path.join(OUT, "office_s2_v1_checks.png"), np.hstack([cv2.resize(img, (540, 960)), cv2.resize(o, (540, 960))]))
    print("wrote", OUT)
