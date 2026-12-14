"""Happy Compliance v12, stage 3: Sofía's red baubles at her hips, row pinch (Tomas 14 Dec: "C pinch"), drawn by her
rig through hc_canon (edition 2026-12-13): the canon's arm and wrist, the left and right hands mirrored (hands_lr),
the loop between the pads. Pam's arms, now drawn past the hem clip. 4x and at film size (S3, x2.5).
  python3 hc_bauble_hold.py -> ../happy-compliance/hc_bauble_hold_v2.png"""
import os
import cairo
import kit
import hands_lr
import hc_canon as hc
import hc_stage2 as S

OUT = os.path.join(os.path.dirname(__file__), "..", "happy-compliance", "hc_bauble_hold_v2.png")


def main():
    S._measure()
    hc.enable()
    import sofia_xmas as sx
    import pam_xmas3 as px
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, 1500, 640)
    c = cairo.Context(surf); c.set_source_rgb(1, 1, 1); c.paint(); k = kit.Ctx(c, 0)
    ss = S.height("SOFIA", 458) / S.H1["SOFIA"]
    sp = S.height("PAM", 458) / S.H1["PAM"]
    with hc.jobs(SOFIA=("pinch", "pinch")):
        c.save(); c.rectangle(0, 0, 560, 600); c.clip()
        c.translate(280 - 300 * 7, 300 - 412 * 7); c.scale(7, 7)                 # Sofía's hands, 7x
        sx.sofia(k, 300, 458, ss, orn="two"); c.restore()
        c.save(); c.translate(700 - 300 * 2.5, 600 - 458 * 2.5); c.scale(2.5, 2.5)   # film size (S3, x2.5)
        sx.sofia(k, 300, 458, ss, orn="two"); c.restore()
    c.save(); c.translate(900 - 300 * 2.5, 600 - 458 * 2.5); c.scale(2.5, 2.5)
    px.pam(k, 300, 458, sp); c.restore()
    c.save(); c.rectangle(1000, 0, 500, 600); c.clip()
    c.translate(1250 - 300 * 7, 300 - 420 * 7); c.scale(7, 7)                     # Pam's hands, 7x
    px.pam(k, 300, 458, sp); c.restore()
    hc.disable()
    for x_, s_ in ((280, "Sofía: pinch, 7x"), (800, "film size (S3)"), (1250, "Pam: hands, 7x")):
        kit.text(k, s_, x_, 622, 20, kit.INK)
    surf.write_to_png(OUT)


if __name__ == "__main__":
    main()
