"""Day One v4: Sofía's hand jobs with the canon's hands (day1_sofia_hands), at film size and at feed size.
python3 day1_sofia_hand_sheet.py out.png"""
import sys
import cairo
import kit
import anim
import sofia_v4 as sv
import day1_sb_v3 as sb
import day1_motion_test_v4 as mt
import day1_sofia_hands as sh
from charsheets import corp, wrap

CASES = [("stand", "stand", None, None, False), ("tuck: the folder", "tuck", None, None, False),
         ("offer: the folder held out", "offer", None, None, False), ("mug", "mug", None, None, True),
         ("\"Pam?\": hand up", sb.SOF_PAM, None, None, False), ("0:00 the press", "press", mt.PRESS, ("point", "quiet"), False),
         ("the hit: hands to chest", "press", mt.JUMP, ("palm", "palm"), False),
         ("E2: reaches for the cup", "press", (-78, 8, 8, 0), ("palm", "quiet"), False)]


def main(path):
    tw, th = 220, 380
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, len(CASES) * (tw + 10) + 10, th + 260)
    c = cairo.Context(s); k = kit.Ctx(c, 0)
    c.set_source_rgb(0.97, 0.96, 0.93); c.paint()
    corp(c, "DAY ONE v4 · Sofía's hands: the canon's rows (sofia_v4 NO_BALL + canon hands)", 10, 30, 20, kit.INK, True)
    for i, (lbl, pose, tup, jobs, mug) in enumerate(CASES):
        x0 = 10 + i * (tw + 10)
        old = sv.POSES["press"]
        if tup:
            sv.POSES["press"] = tup
        sh.JOBS[0] = jobs
        try:
            for scale, y0 in ((0.62, 400), (0.62 * 0.5, 600)):
                sh.sofia(sv.sofia, k, x0 + tw / 2, y0, scale, pose, "neutral", look=(0, 0), seed=7, mug=mug)
        finally:
            sv.POSES["press"] = old; sh.JOBS[0] = None
        c.set_source_rgb(*kit.INK); c.select_font_face("Inter", 0, 1); c.set_font_size(12); c.move_to(x0, 56); c.show_text(lbl)
        o = sh.jobs_for(pose) if not jobs else jobs
        c.select_font_face("Inter", 0, 0); c.set_font_size(11); c.move_to(x0, 630); c.show_text("L %s · R %s" % (o[0], o[1]))
    c.set_source_rgb(*kit.INK); c.set_font_size(11); c.move_to(10, 412); c.show_text("film size (a medium shot)")
    c.move_to(10, 612); c.show_text("feed size")
    s.write_to_png(path)
    return path


if __name__ == "__main__":
    print(main(sys.argv[1]))
