"""Day One v4 in the Blueprint office: sizes and proportions, measured (not a render of the room).
Every Day One rig scaled to the canon Blueprint heights, measured in the canon env (bp_set homes, 9 Dec):
Don 221, Sofía 164, Pam 164 room units; DON 2.0 at the canon robot's 148 (Don stays the tallest).
Props follow: Don's desk and the partition at Don's scale x their own factor; the machine and its cabinet at
Sofía's scale (the gag's geometry: the close-up is one picture with the wide).
python3 day1_bp_lineup.py out.png"""
import sys
import cairo
import kit
import day1_anim_v4 as film
import day1_kit as dk
import day1_sb_v3 as sb
import day1_bp_sheets as bps
from charsheets import corp, wrap

H1 = {"DON": 354, "SOFIA": 339, "PAM": 329, "ROBOT": 371}            # Day One rigs at 1.0, measured (alpha box)
CANON = {"DON": 221, "SOFIA": 164, "PAM": 164, "ROBOT": 148}         # Blueprint at home scales, measured in the canon env
SC = {k: CANON[k] / H1[k] for k in H1}
PART_H = 174                                                          # hides DON 2.0 (148) standing 18 behind it
PART_K = PART_H / 220.0


def main(out):
    Z = 1.75
    W, Hh = 1180, 760
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, Hh)
    c = cairo.Context(s); k = kit.Ctx(c, 0)
    c.set_source_rgb(0.97, 0.96, 0.93); c.paint()
    corp(c, "DAY ONE v4 · sizes on the Blueprint canon (one floor, room units x%.1f)" % Z, 24, 44, 24, kit.INK, True)
    wrap(c, "Scales: Don %.3f, Sofía %.3f, Pam %.3f, DON 2.0 %.3f (was taller than Don). Grey outlines: the canon's own "
            "FILES cabinet (101) and Pam's desk (108). Lines every 20 units." % (SC["DON"], SC["SOFIA"], SC["PAM"], SC["ROBOT"]),
         24, 72, 14, W - 48)
    FY = 640
    c.save(); c.translate(0, FY); c.scale(Z, Z)
    for h in range(0, 241, 20):
        c.set_source_rgba(0.2, 0.2, 0.25, 0.18 if h else 0.6); c.set_line_width(0.4 if h else 1.0)
        c.move_to(4, -h); c.line_to(W / Z - 4, -h); c.stroke()
        c.set_source_rgb(0.4, 0.4, 0.45); c.select_font_face("Inter", 0, 0); c.set_font_size(5); c.move_to(4, -h - 1.5); c.show_text(str(h))
    c.set_source_rgba(0.4, 0.4, 0.45, 0.8); c.set_line_width(0.8); c.set_dash([2, 2])
    c.rectangle(28, -101, 48, 101); c.stroke()
    c.rectangle(84, -108, 70, 108); c.stroke(); c.set_dash([])
    c.select_font_face("Inter", 0, 1); c.set_font_size(5.5); c.set_source_rgb(0.3, 0.3, 0.35)
    c.move_to(30, -104); c.show_text("FILES 101"); c.move_to(86, -111); c.show_text("Pam's desk 108")
    # Don's desk, Don behind it, DON 2.0 behind the partition
    old = (kit.BADGE_HOOK, film.mt.SofProxy.BADGE_HOOK)
    kit.BADGE_HOOK = sb.person_badge
    try:
        film.person(k, "DON", 230, 0, SC["DON"], pose="stand", face="happy", seed=500)
        c.save(); c.translate(230, 0); c.scale(SC["DON"], SC["DON"]); kit.desk(k, -100, -130, 200, 501); c.restore()
        dk.robot(k, 330, 0, SC["ROBOT"], badge="DON 2.0")
        c.save(); c.translate(395, 0); c.scale(PART_K, PART_K); dk.partition(k, -50, 50, -220, 0); c.restore()
        c.set_source_rgba(0.85, 0.2, 0.2, 0.8); c.set_line_width(0.8); c.set_dash([3, 2])
        c.move_to(300, -148); c.line_to(440, -148); c.stroke(); c.move_to(300, -174); c.line_to(440, -174); c.stroke(); c.set_dash([])
        film.person(k, "PAM", 490, 0, SC["PAM"], pose="stand", seed=44)
        c.save(); c.translate(490, 0); c.set_source_rgba(0.93, 0.89, 0.80, 0.85); c.rectangle(-40, -78, 80, 78); c.fill()
        c.set_source_rgb(0.3, 0.3, 0.35); c.set_line_width(0.6); c.rectangle(-40, -78, 80, 78); c.stroke(); c.restore()
        # the coffee cabinet and the machine through the gag's geometry, Sofía at her machine mark
        c.save(); c.translate(-bps.SOF_MACH[0], -bps.SOF_MACH[1]); c.translate(560 + 75, 0)
        oldS = bps.S
        bps.S = SC["SOFIA"]
        try:
            c.save(); bps.apply_G(c); bps.cabinet(k); film.machine(k, film.m.MX, sb.COUNTER, 1.0, "waiting"); c.restore()
        finally:
            bps.S = oldS
        c.restore()
        film.mt.SofProxy.BADGE_HOOK = lambda k_, bt, seed: sb.day1_sticker(k_, 2, bt + 30)
        film.mt.SofProxy.sofia(k, 635, 0, SC["SOFIA"], "stand", "neutral", look=(-1, 0), seed=7, folder="none")
    finally:
        kit.BADGE_HOOK, film.mt.SofProxy.BADGE_HOOK = old
    c.select_font_face("Inter", 0, 1); c.set_font_size(6); c.set_source_rgb(*kit.INK)
    for x, lbl in ((205, "Don 221"), (312, "DON 2.0 148"), (378, "partition 174"), (462, "Pam 164"),
                   (530, "cabinet 60 + machine"), (615, "Sofía 164")):
        c.move_to(x, 10); c.show_text(lbl)
    c.restore()
    s.write_to_png(out)
    return out


if __name__ == "__main__":
    print(main(sys.argv[1]))
