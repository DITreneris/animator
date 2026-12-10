"""Day One v4: the approval train and its APPROVE button as a prop sheet (Tomas, 9 Dec: "traukinuko ir mygtuko
atskirai .png"). Three designs side by side, each: big, in colour and as a black silhouette, then at the train
shot's size and at feed size (270 px), parked and leaving. Pick one; the film then draws only that one.
  A  the engine pulls a flatcar; the button's pole stands in a braced socket on it (board v5)
  B  the button grows out of the engine itself: one object, a tall stalk from the cab roof
  C  a tall boxcar behind the engine, desk high; the button sits on its roof, no pole
python3 day1_train_sheet.py out.png"""
import sys
import math
import cairo
import kit
from kit import INK, rect, ellipse, text
import day1_kit as dk

YEL = (0.85, 0.70, 0.25)
TOP_Y = -118                    # the button's top: desk height above the rails (v3: DESK_TOP - 16 over the track)


def button(k, x, top, pressed=False, seed=900):
    r = 21 if not pressed else 19
    ellipse(k, x, top - 6, r + 6, 9, (0.15, 0.40, 0.25), seed, shadow=False, lw=2)
    ellipse(k, x, top - 12 + (3 if pressed else 0), r, 12, dk.GREEN, seed + 1, lw=2)
    rect(k, x - 31, top + 5, 62, 18, (0.12, 0.30, 0.20), seed + 2, shadow=False, lw=1.6)
    text(k, "APPROVE", x, top + 14, 11, (1, 1, 1), font="Inter", bold=True)


def engine(k, x, y, K=1.35, seed=910):
    rect(k, x - 26 * K, y - 30 * K, 52 * K, 30 * K, dk.TRAIN, seed, lw=2.4)
    rect(k, x - 22 * K, y - 46 * K, 18 * K, 18 * K, dk.TRAIN, seed + 1, shadow=False, lw=2.4)
    rect(k, x + 6 * K, y - 40 * K, 12 * K, 10 * K, (0.75, 0.88, 0.95), seed + 2, shadow=False, lw=1.6)
    for wx in (-14, 14):
        ellipse(k, x + wx * K, y, 7 * K, 7 * K, INK, seed + 3 + wx, shadow=False, outline=False)


def design_a(k, x, y, pressed=False):
    """Engine + flatcar, the pole in a braced socket (what board v5 draws)."""
    bx = x + 70
    k.c.set_source_rgb(*INK); k.c.set_line_width(4); k.c.move_to(x, y - 10); k.c.line_to(bx, y - 10); k.c.stroke()
    engine(k, x, y)
    rect(k, bx - 34, y - 16, 68, 9, YEL, 920, lw=2.2)
    for wx in (-22, 22):
        ellipse(k, bx + wx, y - 2, 8, 8, INK, 921 + wx, shadow=False, outline=False)
    c = k.c; c.set_source_rgb(*INK); c.set_line_width(3.2)
    c.move_to(bx - 24, y - 16); c.line_to(bx - 4, y - 52); c.move_to(bx + 24, y - 16); c.line_to(bx + 4, y - 52); c.stroke()
    rect(k, bx - 9, y - 30, 18, 14, dk.METAL, 922, shadow=False, lw=1.6)
    rect(k, bx - 5, y + TOP_Y, 10, -30 - TOP_Y, dk.METAL, 923, shadow=False, lw=1.5)
    button(k, bx, y + TOP_Y, pressed)
    return bx, y + TOP_Y - 12


def design_b(k, x, y, pressed=False):
    """The button on a stalk out of the engine's roof: one object, nothing to fall off."""
    K = 1.6
    engine(k, x, y, K)
    rect(k, x - 8, y - 46 * K - 10, 16, 12, dk.METAL, 930, shadow=False, lw=1.6)         # the collar on the roof
    rect(k, x - 5, y + TOP_Y, 10, -46 * K - 10 - TOP_Y, dk.METAL, 931, shadow=False, lw=1.5)
    button(k, x, y + TOP_Y, pressed)
    return x, y + TOP_Y - 12


def design_c(k, x, y, pressed=False):
    """A tall yellow boxcar, desk high, behind the engine; the button sits on its roof."""
    bx = x + 74
    k.c.set_source_rgb(*INK); k.c.set_line_width(4); k.c.move_to(x, y - 10); k.c.line_to(bx, y - 10); k.c.stroke()
    engine(k, x, y)
    top = y + TOP_Y + 22
    rect(k, bx - 36, top, 72, y - 8 - top, YEL, 940, lw=2.4)
    c = k.c; c.set_source_rgba(*INK, 0.6); c.set_line_width(1.6)
    for yy in range(int(top) + 14, int(y - 14), 14):
        c.move_to(bx - 30, yy); c.line_to(bx + 30, yy); c.stroke()
    for wx in (-24, 24):
        ellipse(k, bx + wx, y - 2, 9, 9, INK, 941 + wx, shadow=False, outline=False)
    button(k, bx, y + TOP_Y + 22 - 2, pressed)
    return bx, top - 14


DESIGNS = [("A  flatcar + braced pole", design_a), ("B  button on the engine", design_b), ("C  tall boxcar, button on its roof", design_c)]


def silhouette(fn, w, h, x, y, s):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h)
    c = cairo.Context(surf); k = kit.Ctx(c, 0)
    c.translate(x, y); c.scale(s, s); fn(k, 0, 0)
    out = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h)
    c2 = cairo.Context(out); c2.set_source_rgb(0.10, 0.10, 0.12); c2.mask_surface(surf, 0, 0)
    return out


def main(path):
    W, H = 1500, 1120
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(s); k = kit.Ctx(c, 0)
    c.set_source_rgb(0.97, 0.96, 0.93); c.paint()

    c.set_source_rgb(*INK); c.select_font_face("Inter", 0, 1); c.set_font_size(28); c.move_to(24, 44)
    c.show_text("DAY ONE · the approval train: three designs")
    c.select_font_face("Inter", 0, 0); c.set_font_size(15); c.move_to(24, 72)
    c.show_text("Row 1: big. Row 2: silhouette (does it read as one object?). Row 3: the train shot's size, parked and "
                "leaving. Row 4: feed size, 270 px.")
    colw = W // 3
    for i, (name, fn) in enumerate(DESIGNS):
        x0 = i * colw
        c.set_source_rgb(*INK); c.select_font_face("Inter", 0, 1); c.set_font_size(20); c.move_to(x0 + 24, 116); c.show_text(name)
        # row 1: big, with rails
        c.save(); c.translate(x0 + colw / 2 - 30, 400); c.scale(1.5, 1.5)
        c.set_source_rgb(0.45, 0.32, 0.22); c.set_line_width(2.5); c.move_to(-120, 2); c.line_to(170, 2); c.stroke()
        fn(k, 0, 0)
        c.restore()
        # row 2: silhouette
        sil = silhouette(fn, colw, 260, colw / 2 - 30, 230, 1.3)
        c.set_source_surface(sil, x0, 420); c.paint()
        # row 3: at the shot's size (x0.56 room scale, then x2.3 camera) parked and leaving
        for j, (dx, lbl) in enumerate(((0, "parked, his hand on it"), (130, "leaving"))):
            c.save(); c.translate(x0 + 80 + j * 230, 860); c.scale(0.56 * 2.3 * 0.5, 0.56 * 2.3 * 0.5)
            c.set_source_rgb(0.45, 0.32, 0.22); c.set_line_width(3); c.move_to(-120, 2); c.line_to(220, 2); c.stroke()
            fn(k, dx, 0, pressed=(j == 0))
            c.restore()
            c.set_source_rgb(*INK); c.select_font_face("Inter", 0, 0); c.set_font_size(12); c.move_to(x0 + 30 + j * 230, 880); c.show_text(lbl)
        # row 4: feed size: the same at half again
        c.save(); c.translate(x0 + 120, 1060); c.scale(0.56 * 2.3 * 0.25, 0.56 * 2.3 * 0.25)
        c.set_source_rgb(0.45, 0.32, 0.22); c.set_line_width(5); c.move_to(-120, 2); c.line_to(220, 2); c.stroke()
        fn(k, 0, 0)
        c.restore()
        c.set_source_rgb(*INK); c.select_font_face("Inter", 0, 0); c.set_font_size(12); c.move_to(x0 + 30, 1090); c.show_text("feed size (270 px)")
        if i:
            c.set_source_rgba(0, 0, 0, 0.15); c.set_line_width(1); c.move_to(x0, 100); c.line_to(x0, H - 10); c.stroke()
    s.write_to_png(path)
    return path


def main_v2(path, strip_png=None):
    """C v2 alone: big (released and pressed), its silhouette, the shot's size and feed size; then the train beat in
    the office with Don's hand on the button (strip_png, from day1_bp_board's tiles)."""
    W, H = 1500, 1000 if strip_png is None else 1560
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(s); k = kit.Ctx(c, 0)
    c.set_source_rgb(0.97, 0.96, 0.93); c.paint()
    c.set_source_rgb(*INK); c.select_font_face("Inter", 0, 1); c.set_font_size(28); c.move_to(24, 44)
    c.show_text("DAY ONE · the approval train, C v2")
    c.select_font_face("Inter", 0, 0); c.set_font_size(15); c.move_to(24, 72)
    c.show_text("Engine with boiler, chimney, cab and cowcatcher; a coupling; the APPROVAL car with a panel, slots, a padlock, "
                "a big plate; a button with a housing. Series wobble kept.")
    def draw(k_, x, y, sc, pressed=False, rails=True):
        k_.c.save(); k_.c.translate(x, y); k_.c.scale(sc, sc)
        if rails:
            k_.c.set_source_rgb(0.45, 0.32, 0.22); k_.c.set_line_width(2.5); k_.c.move_to(-160, 0); k_.c.line_to(200, 0); k_.c.stroke()
        dk.train_c(k_, 645, 0, 645, 0.001, math.pi, -118, pressed)      # a straight run: engine at 0, car 120 to its right
        k_.c.restore()
    for j, (pressed, lbl) in enumerate(((False, "released"), (True, "pressed"))):
        draw(k, 170 + j * 520, 420, 1.6, pressed)
        c.set_source_rgb(*INK); c.select_font_face("Inter", 0, 1); c.set_font_size(16); c.move_to(120 + j * 520, 470); c.show_text(lbl)
    sil = silhouette(lambda k_, x, y: dk.train_c(k_, 645, 0, 645, 0.001, math.pi, -118, False), 500, 300, 170, 250, 1.0)
    c.set_source_surface(sil, 1000, 140); c.paint()
    c.set_source_rgb(*INK); c.set_font_size(16); c.move_to(1110, 470); c.show_text("silhouette")
    for j, (sc, lbl) in enumerate(((0.56 * 2.3 * 0.5 * 1.18, "the shot's size"), (0.56 * 2.3 * 0.25 * 1.18, "feed size (270 px)"))):
        draw(k, 200 + j * 420, 760, sc)
        c.set_source_rgb(*INK); c.select_font_face("Inter", 0, 0); c.set_font_size(13); c.move_to(120 + j * 420, 800); c.show_text(lbl)
    if strip_png:
        im = cairo.ImageSurface.create_from_png(strip_png)
        c.set_source_rgb(*INK); c.select_font_face("Inter", 0, 1); c.set_font_size(18); c.move_to(24, 880)
        c.show_text("In the office: he presses, his hand on it, the train takes it away (the board's camera)")
        sc = min((W - 48) / im.get_width(), 640 / im.get_height())
        c.save(); c.translate(24, 900); c.scale(sc, sc); c.set_source_surface(im, 0, 0); c.paint(); c.restore()
    s.write_to_png(path)
    return path


if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[2] == "v2":
        print(main_v2(sys.argv[1], sys.argv[3] if len(sys.argv) > 3 else None))
    else:
        print(main(sys.argv[1]))

