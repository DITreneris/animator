"""Happy Compliance v12, stage 2: every setup at 270 px wide under the app mock (the outside review's P0 "verify all
compositions at 270 px with UI overlays"), and the S6b options for Tomas.
Usage: python3 hc_stage2_270.py OUTDIR"""
import sys
import math
import cairo
import kit
import hc_room as HR
import hc_stage2 as S

OUT = sys.argv[1] if len(sys.argv) > 1 else "."
S._measure()

S6B_B = ("S6b-B", "x3.5", (362.1, 343), "B: closer on Sofía; the robot at its tree mark, out of frame, its arm in",
         ("SOFIA",), "the robot out of frame, its arm across; the barred tree partly behind")


def sheet_270(path, setups, cols=5):
    w, h = 270, 480
    rows = (len(setups) + cols - 1) // cols
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 40 + cols * (w + 30), 90 + rows * (h + 70))
    c = cairo.Context(s); c.set_source_rgb(*S.PAPER); c.paint()
    S.label(c, "HAPPY COMPLIANCE v12 · every setup at 270 px, under the app mock (v2 dressing)", 30, 44, 22)
    S.label(c, "As a phone shows them: 270 x 480. Red: y 720 and the rail at full size.", 30, 70, 14, bold=False)
    for i, st in enumerate(setups):
        r, col = divmod(i, cols)
        x, y = 30 + col * (w + 30), 90 + r * (h + 70)
        fr = S.frame(st, censored=range(8) if st[0] in ("S8", "S6b", "S6b-B") else ())
        S.paste(c, fr, x, y + 22, w)
        c.set_source_rgb(*S.INK); c.set_line_width(1); c.rectangle(x, y + 22, w, h); c.stroke()
        S.label(c, f"{st[0]} {st[1]}", x, y + 16, 14)
    s.write_to_png(path)


def s6b_options(path):
    w, h = 405, 720
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 40 + 2 * (w + 60), 180 + h + 80)
    c = cairo.Context(s); c.set_source_rgb(*S.PAPER); c.paint()
    S.label(c, "S6b (Sofía's baubles barred, P3): two ways", 30, 44, 24)
    S.label(c, "The robot must be beside her, not in front, and Pam out of frame; the camera alone cannot clear the tree.",
            30, 74, 15, bold=False)
    a = [st for st in S.SETUPS if st[0] == "S6b"][0]
    for j, (st, title, note) in enumerate((
            (a, "A  as now: the robot upstage on her left", "covers half the barred tree (20,600 of 41,600 px); faces clear"),
            (S6B_B, "B  x3.5 on Sofía; the robot's arm from the left", "robot out of frame (at its tree mark); its arm is a new job (stage 3)"))):
        x = 30 + j * (w + 60)
        fr = S.frame(st, censored=range(8))
        if j == 1:                                     # where the arm would go: an arrow, not a drawing
            cc = cairo.Context(fr)
            cc.set_source_rgba(0.85, 0.10, 0.12, 0.9); cc.set_line_width(4); cc.set_dash([12, 8])
            cc.move_to(0, 640); cc.curve_to(110, 650, 200, 630, 262, 606); cc.stroke(); cc.set_dash([])
            cc.move_to(262, 606); cc.line_to(242, 598); cc.line_to(248, 621); cc.close_path(); cc.fill()
        S.paste(c, fr, x, 150, w)
        c.set_source_rgb(*S.INK); c.set_line_width(1.5); c.rectangle(x, 150, w, h); c.stroke()
        S.label(c, title, x, 120, 16)
        S.label(c, note, x, 150 + h + 26, 13, bold=False)
    s.write_to_png(path)


if __name__ == "__main__":
    sheet_270(f"{OUT}/hc_setups_270_v2.png", S.SETUPS)
    s6b_options(f"{OUT}/hc_s6b_options_v1.png")
