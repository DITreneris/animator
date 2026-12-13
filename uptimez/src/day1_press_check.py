"""Day One v4 in the office: the press, checked (Tomas 9 Dec: "the press is never checked, though the coordinates and
the force changed"). Every press moment as a close crop on the hand and the cap, with the numbers: the arm's reach
against its length (96) and the hand's distance from where it should be (on the cap's top; the cap sinks 7 pressed).
python3 day1_press_check.py out.png"""
import sys
import math
import cairo
import kit
import day1_anim_v4 as film
import day1_bp_room as r
import day1_bp_sheets as bps
import day1_bp_board as b

CASES = [("9:00 DING, pressed", 10.6, None), ("9:00 DING, let go", 10.9, None), ("17:00 before", 23.1, None),
         ("17:00 pressing", 23.3, None), ("17:00 after (cap up)", 23.55, None),
         ("train: still pressing", 23.5, ("TR", 0.08)), ("train: pressing air", 23.5, ("TR", 0.85))]


def main(path):
    W, H = 540, 960
    tiles = []
    for name, t, sp in CASES:
        r.PRESS_LOG.clear()
        so = b.special(*sp)[0] if sp else None
        # first pass to learn the cap, then the crop camera on it
        lay0 = bps.layers(W, H, [(410, 390, 2.3)])[0]
        r.frame(W, H, (410, 390, 2.3), lay0, t, st_over=so)
        log = list(r.PRESS_LOG)
        if log:
            cx, cy = r.about_don(*log[-1]["cap"])
        else:
            cx, cy = r.about_don(*r.cap_at(film.sb.TRAIN_5PM, False))
        cam = (cx, cy - 18, 6.5)
        lay = bps.layers(W, H, [cam])[0]
        f = r.frame(W, H, cam, lay, t, st_over=so)
        log = list(r.PRESS_LOG)
        tiles.append((name, f, log))
    tw, th = 250, int(250 * 960 / 540)
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, len(tiles) * (tw + 12) + 12, th + 150)
    c = cairo.Context(s); c.set_source_rgb(0.97, 0.96, 0.93); c.paint()
    c.set_source_rgb(*kit.INK); c.select_font_face("Inter", 0, 1); c.set_font_size(20); c.move_to(12, 30)
    c.show_text("DAY ONE v4 · the press, checked: canon point_t, fingertip on the cap (numbers in v3 units)")
    for i, (name, f, log) in enumerate(tiles):
        x = 12 + i * (tw + 12)
        c.save(); c.translate(x, 60); c.scale(tw / 540, tw / 540); c.set_source_surface(f, 0, 0); c.paint(); c.restore()
        c.set_source_rgb(*kit.INK); c.select_font_face("Inter", 0, 1); c.set_font_size(12); c.move_to(x, 52); c.show_text(name)
        c.select_font_face("Inter", 0, 0); c.set_font_size(11)
        y = 60 + th + 18
        for e in log:
            off = math.hypot(e["hand"][0] - e["target"][0], e["hand"][1] - e["target"][1])
            for line in ("%s arm: reach %.0f / 96" % ("right" if e["side"] == 1 else "left", e["reach"]),
                         "fingertip off the cap: %.1f" % off, "finger %.0f deg from straight down" % e["finger_angle"], "elbow %s" % ("OUT (ok)" if e["elbow_out"] else "IN: FAIL"), "cap %s" % ("down (pressed)" if e["target"][1] + r.HAND_ABOVE > r.cap_at(film.sb.TRAIN_5PM, False)[1] + 1 else "up")):
                c.move_to(x, y); c.show_text(line); y += 15
        if not log:
            c.move_to(x, y); c.show_text("no hand on the button")
    s.write_to_png(path)
    return path


if __name__ == "__main__":
    print(main(sys.argv[1]))
