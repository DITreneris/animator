"""Day One v4 in the Blueprint office: the ground plan (top view), before any drawing. Not a render.
Every Day One piece and person gets a floor point on the canon's planes (bp_set: wall F 400, against the wall 408,
back 418, desk feet 448, mid 458, front 500) and the canon's home scales (Don 0.60, Pam 0.50, Sofía 0.47).
One coordinate system for everything: room x, feet y. Depth is drawn x3 so the rows can be read.
python3 day1_bp_plan.py out.png"""
import sys
import math
import cairo

INK = (0.13, 0.12, 0.11)
F, CAB, BACK, DESK_FEET, MID, FRONT = 400, 408, 418, 448, 458, 500
X0, Y0, DS = 40, 150, 3.0          # page origin; depth scale
BOTTOM = 540                       # the wide frame's bottom edge


def P(x, y):
    return X0 + x, Y0 + (y - F) * DS


def text(c, s, x, y, size=13, bold=True, col=INK):
    c.set_source_rgb(*col); c.select_font_face("Inter", 0, 1 if bold else 0); c.set_font_size(size)
    c.move_to(x, y); c.show_text(s)


def box(c, x0, x1, y0, y1, fill, label=None, lcol=INK, size=12):
    a, b = P(x0, y0); cc, d = P(x1, y1)
    c.new_path(); c.set_source_rgb(*fill); c.rectangle(a, b, cc - a, d - b); c.fill_preserve()
    c.set_source_rgb(*INK); c.set_line_width(1.6); c.stroke()
    if label:
        text(c, label, a + 3, b + (d - b) / 2 + 4, size, True, lcol)


def person(c, x, y, name, col, note=""):
    px, py = P(x, y)
    c.new_path(); c.set_source_rgb(*col); c.arc(px, py, 9, 0, 2 * math.pi); c.fill_preserve()
    c.set_source_rgb(*INK); c.set_line_width(1.6); c.stroke()
    text(c, name, px + 12, py + 4, 12)
    if note:
        text(c, note, px + 12, py + 18, 10, False)


def arrow(c, pts, col, dash=True):
    c.new_path(); c.set_source_rgb(*col); c.set_line_width(2.4)
    if dash:
        c.set_dash([7, 5])
    c.move_to(*P(*pts[0]))
    for p in pts[1:]:
        c.line_to(*P(*p))
    c.stroke(); c.set_dash([])
    (x1, y1), (x2, y2) = P(*pts[-2]), P(*pts[-1])
    a = math.atan2(y2 - y1, x2 - x1)
    c.new_path(); c.move_to(x2, y2); c.line_to(x2 - 11 * math.cos(a - 0.4), y2 - 11 * math.sin(a - 0.4))
    c.line_to(x2 - 11 * math.cos(a + 0.4), y2 - 11 * math.sin(a + 0.4)); c.close_path(); c.fill()


def main(out):
    W, H = 1130, 900
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    c = cairo.Context(s)
    c.set_source_rgb(0.96, 0.94, 0.90); c.paint()
    text(c, "DAY ONE v4 · ground plan in the Blueprint office (top view, depth x3)", 40, 44, 22)
    text(c, "One system: room x, feet y on the canon's planes. Heights match the canon (Don 221, Sofía 164, Pam 164, DON 2.0 148). Nothing drawn yet.", 40, 70, 13, False)

    # zones
    for z, x0, x1, col, job in (("A", 0, 280, (0.20, 0.45, 0.85), "arrivals: the door, the ficus. Sofía comes in here"),
                                ("B", 280, 570, (0.85, 0.30, 0.25), "Don's desk, DON 2.0, the partition, the railway"),
                                ("C", 570, 960, (0.20, 0.60, 0.35), "coffee (FILES' place) and Pam's desk")):
        a, _ = P(x0, F); b, _ = P(x1, F)
        c.set_source_rgba(*col, 0.10); c.rectangle(a, Y0 - 44, b - a, (BOTTOM - F) * DS + 44); c.fill()
        text(c, z, a + 6, Y0 - 18, 22, True, col)
        text(c, job, a + 30, Y0 - 22, 10, False, col)

    # planes
    for name, y in (("wall F 400", F), ("against the wall 408", CAB), ("back 418 (Pam)", BACK), ("desk feet 448", DESK_FEET),
                    ("mid 458", MID), ("front 500", FRONT), ("frame bottom 540", BOTTOM)):
        a, py = P(-20, y); b, _ = P(980, y)
        c.set_source_rgba(*INK, 0.25 if y != F else 0.9); c.set_line_width(1 if y != F else 3)
        c.move_to(a + 20, py); c.line_to(b - 20, py); c.stroke()
        text(c, name, b - 18, py + 4, 9, False)

    # canon furniture (stays where the lock has it)
    WALLC, CANON = (0.80, 0.78, 0.74), (0.86, 0.84, 0.80)
    box(c, 18, 134, F, F + 4, WALLC, None)
    text(c, "glass door", P(30, F)[0], P(30, F)[1] - 6, 10, False)
    box(c, 4, 168, 402, 448, (0.55, 0.45, 0.40), "mat", (1, 1, 1), 10)
    px, py = P(188, 404); c.new_path(); c.set_source_rgb(0.30, 0.45, 0.32); c.arc(px, py, 11, 0, 2 * math.pi); c.fill()
    text(c, "ficus", px + 14, py + 4, 10, False)
    box(c, 658, 846, 428, DESK_FEET, CANON, None)
    text(c, "Pam's desk (canon)", P(760, 440)[0], P(760, 440)[1] + 4, 10, True)
    box(c, 888, 932, F, F + 4, WALLC, None)
    text(c, "DON door", P(880, F)[0], P(880, F)[1] - 6, 10, False)

    # Day One pieces, each on the floor
    COFFEE = (0.62, 0.50, 0.40)
    box(c, 540, 588, 404, 420, COFFEE, None)
    text(c, "coffee cabinet", P(536, 420)[0], P(536, 420)[1] + 14, 10, True)
    text(c, "on the floor, plinth, back to the wall", P(536, 420)[0], P(536, 420)[1] + 26, 9, False)
    box(c, 318, 448, 456, 470, (0.55, 0.40, 0.28), "Don's desk", (1, 1, 1), 10)
    box(c, 452, 530, 468, 471, (0.55, 0.60, 0.68), None)
    text(c, "partition: hides DON 2.0 until 9:10, slides right", P(452, 471)[0], P(452, 471)[1] + 14, 9, False)
    cx, cy = P(400, 486); c.new_path(); c.save(); c.translate(cx, cy); c.scale(78, 7 * DS); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
    c.set_source_rgb(0.45, 0.32, 0.22); c.set_line_width(2); c.stroke()
    text(c, "railway (the APPROVE train)", cx - 70, cy + 4 + 7 * DS + 12, 9, False)

    # people: canon scales
    PINK, BLUE, PURP, GREY = (0.90, 0.75, 0.30), (0.25, 0.35, 0.60), (0.50, 0.35, 0.65), (0.65, 0.68, 0.72)
    person(c, 384, 452, "Don 0.624", BLUE)
    person(c, 492, 452, "DON 2.0 0.399", GREY)
    person(c, 694, BACK, "Pam 0.498", PURP)
    person(c, 638, 424, "", PINK)
    text(c, "Sofía 0.484 at the machine, 9:00 + 17:00", P(536, 420)[0], P(536, 420)[1] + 40, 10, True, (0.75, 0.55, 0.10))
    person(c, 300, 505, "Sofía 9:02", PINK, "in front of Don's desk")
    person(c, 470, 505, "Sofía 9:05", PINK, "at DON 2.0")

    arrow(c, [(150, 470), (300, 522), (560, 522), (632, 432)], PINK)
    text(c, "Sofía in: door, in front of everything, to the machine", P(300, 522)[0] - 10, P(300, 522)[1] + 20, 10, True, PINK)
    arrow(c, [(694, 418), (650, 436), (612, 470), (500, 500)], PURP)
    text(c, "Pam with the mug: round the desk's LEFT end, past the machine", P(610, 470)[0] + 10, P(610, 470)[1] + 4, 10, True, PURP)

    # the gag check (numbers, not a picture)
    yb = P(0, BOTTOM)[1] + 40
    text(c, "The gag, measured: one geometry with the close-up", 40, yb, 15)
    lines = ["Close-up (Day One units, Sofía 1.0): machine foot 123 above her feet, machine 152 to her left.",
             "Here at Sofía 0.484: foot 60 above her feet = y 364 for feet 424; machine centre 74 left = x 564 (the cabinet's middle).",
             "So the cabinet top is y 364 and its plinth stands on y 420: 56 tall, on the floor, not hanging.",
             "Sofía's feet 424 and the cabinet's 420: one plane, so the fist reaches the hoop exactly as in the close-up."]
    for i, l in enumerate(lines):
        text(c, l, 40, yb + 24 + i * 18, 11, False)

    yc = yb + 110
    text(c, "Cameras (9:16 width = 540 / zoom room units)", 40, yc, 15)
    cams = [("CAM01 coffee", 600, 2.6, (0.20, 0.60, 0.35)), ("CAM02 gag (as the close-up)", 600, 3.8, (0.85, 0.30, 0.25)),
            ("CAM03 9:02 Sofía + Don", 360, 2.4, (0.25, 0.35, 0.60)), ("CAM04 everyone, Pam whole", 520, 1.4, (0.40, 0.40, 0.40))]
    for i, (name, cx, z, col) in enumerate(cams):
        w = 540 / z
        a, _ = P(cx - w / 2, F); b, _ = P(cx + w / 2, F)
        y = yc + 16 + i * 22
        c.set_source_rgba(*col, 0.7); c.rectangle(a, y, b - a, 14); c.fill()
        text(c, "%s  x %d–%d" % (name, cx - w / 2, cx + w / 2), b + 8, y + 12, 11, True, col)
    s.write_to_png(out)
    return out


if __name__ == "__main__":
    print(main(sys.argv[1] if len(sys.argv) > 1 else "day1_bp_plan_v1.png"))
