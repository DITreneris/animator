"""Happy Compliance v12, stage 3: the four in costume on one floor line (458), canon hands (hc_canon, edition
2026-12-13), the head line drawn. Two sheets: EYE_LEVEL "SOFIA_UP" (A) and "PAM_DOWN" (B); robot hands rest / gripper.
  python3 hc_lineup.py -> ../happy-compliance/hc_lineup_v1.png"""
import os
import cairo
import kit
import hc_canon as hc
import hc_stage2 as S

OUT = os.path.join(os.path.dirname(__file__), "..", "happy-compliance", "hc_lineup_v1.png")


def panel(c, k, mode, label, rob):
    S.EYE_LEVEL[0] = mode
    heads = {}
    xs = {"SOFIA": 60, "PAM": 135, "DON": 215, "ROBOT": 290}
    jobs = {"SOFIA": ("quiet", "quiet"), "PAM": ("quiet", "quiet"), "DON": ("quiet", "quiet"), "ROBOT": rob}
    for who in ("SOFIA", "PAM", "DON", "ROBOT"):
        s = S.height(who, 458) / S.H1[who]
        with hc.jobs(**{who: jobs[who]}):
            r = S.RIG[who](k, xs[who], 458, s)
        if isinstance(r, dict) and "head" in r:
            heads[who] = r["head"][1]
    c.set_source_rgb(0.85, 0.15, 0.15); c.set_line_width(0.6); c.set_dash([3, 2])
    for who in ("SOFIA", "PAM"):
        c.move_to(15, heads[who]); c.line_to(170, heads[who]); c.stroke()
    c.set_dash([])
    kit.text(k, label, 175, 472, 9, kit.INK)
    return heads


def main():
    S._measure()
    hc.enable()
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, 1400, 520)
    c = cairo.Context(surf); c.set_source_rgb(1, 1, 1); c.paint(); k = kit.Ctx(c, 0)
    for i, (mode, label, rob) in enumerate((("SOFIA_UP", "A  Sofía up to Pam's head (layout: 2 fails)", ("rest", "rest")),
                                            ("PAM_DOWN", "B  Pam down to Sofía's head (layout: clear)", ("rest", "grip")))):
        c.save(); c.translate(i * 700 - 10, -440); c.scale(2.0, 2.0)
        print(mode, panel(c, k, mode, label, rob))
        c.restore()
    hc.disable()
    S.EYE_LEVEL[0] = "PAM_DOWN"
    surf.write_to_png(OUT)


if __name__ == "__main__":
    main()
