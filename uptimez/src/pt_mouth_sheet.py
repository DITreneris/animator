"""Mouth sheet for the Prompt Telephone loop: the repo's own mouths (iwry_mouths, the Day One set: M A E O U F C,
lessons 256, 272, 273) on this film's three speakers, at the film's faces. Nothing new is drawn: Don through
im.don_mouth, Pam through pam_mf's mouth= argument, RUSH through im.mouth with his skin over rush_v3's face."""
import sys
import cairo
import kit
import canon_hands
import iwry_mouths as im
import don_v4 as dv
import pam_mf as pm
import rush_v3 as rv

CODES = ["", "M", "C", "E", "A", "O", "U", "F"]
NAMES = {"": "rest (own mouth)", "M": "M  m b p", "C": "C  consonants", "E": "E  e i", "A": "A  a", "O": "O  o",
         "U": "U  u w r", "F": "F  f v"}


def rush_mouth(k, head, code, seed=660):
    hx, hy = head
    im.mouth(k, hx, hy + 4 + 24, code, kit.PEOPLE["RUSH"]["skin"], erase=(21, 13), seed=seed)


def main(out):
    canon_hands.setup(edition="2026-12-10")
    W, H = 8 * 250, 3 * 300 + 60
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(s); c.set_source_rgb(0.91, 0.88, 0.80); c.paint()
    k = kit.Ctx(c, 0)
    c.select_font_face("Sans"); c.set_source_rgb(0.1, 0.1, 0.1)
    for i, code in enumerate(CODES):
        x = i * 250 + 125
        c.set_font_size(20); c.set_source_rgb(0.1, 0.1, 0.1); c.move_to(x - 80, 34); c.show_text(NAMES[code])
        for r in range(3):
            c.save(); c.rectangle(i * 250, 50 + r * 300, 250, 300); c.clip()
            feet = 50 + r * 300 + (560 if r == 2 else 620)
            with canon_hands.people():
                if r == 0:
                    o = dv.don(k, x, feet, 1.5, "stand", "panic" if code == "" else "neutral", look=(-0.3, 0.2))
                    if code:
                        c.save(); c.translate(x, feet); c.scale(1.5, 1.5)
                        hx, hy = (o["head"][0] - x) / 1.5, (o["head"][1] - feet) / 1.5
                        im.don_mouth(k, (hx, hy), code); c.restore()
                elif r == 1:
                    pm.pam(k, x, feet, 1.5, "stand", "stare", look=(0.9, -0.9), mouth=code or None)
                else:
                    o = rv.rush(k, x, feet, 1.5, "stand", "frantic", look=(0.5, 0.5), seed=639)
                    if code:
                        c.save(); c.translate(x, feet); c.scale(1.5, 1.5)
                        hx, hy = (o["head"][0] - x) / 1.5, (o["head"][1] - feet) / 1.5
                        rush_mouth(k, (hx, hy), code); c.restore()
            c.restore()
    s.write_to_png(out)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "pt_mouth_sheet.png")
