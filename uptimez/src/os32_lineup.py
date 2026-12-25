"""One Star v32, stage 3 step 1: the line-up at one depth (feet 500), no badges, canon rest hands, measured.
The Client twice: E16's ratio (238/230 of Don, as the cameras use now) and the concept's "a head taller than Don"
(first-search-concept-v1/v2, plan v32 rule 2), for Tomas to pick.

  python3 os32_lineup.py OUT.png
"""
import sys
import cairo
import kit
import os32_cams as OC

FEET = 500.0


def draw(out, hi=2):
    OC._measure(); OC.hands_setup()
    don_h = OC.AT500["don"]
    don_s = don_h / OC.H1["don"]
    head = 2 * OC.R_BODY["don"] * don_s                                   # Don's head, measured on the rig
    cast = [("don", "DON", don_h), ("pam", "PAM", OC.AT500["pam"]), ("sofia", "SOFÍA", OC.AT500["sofia"]),
            ("robot", "ROBOT", OC.AT500["robot"]), ("client", "CLIENT  A: E16 238/230", OC.AT500["client"]),
            ("client", "CLIENT  B: a head taller", don_h + head)]
    W, H = 1180, 600
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W * hi, H * hi)
    c = cairo.Context(s); c.scale(hi, hi)
    c.set_source_rgb(0.96, 0.95, 0.92); c.paint()
    k = kit.Ctx(c, 0)
    for y in range(int(FEET), 120, -20):                                   # a 20-unit ruler
        c.set_source_rgba(0.3, 0.3, 0.4, 0.25); c.set_line_width(0.6); c.move_to(20, y); c.line_to(W - 20, y); c.stroke()
    c.set_source_rgba(0.85, 0.1, 0.1, 0.7); c.set_line_width(1.2); c.set_dash([6, 4])
    c.move_to(20, FEET - don_h); c.line_to(W - 20, FEET - don_h); c.stroke(); c.set_dash([])
    c.select_font_face("Inter", 0, 1); c.set_font_size(11); c.set_source_rgb(0.85, 0.1, 0.1)
    c.move_to(24, FEET - don_h - 4); c.show_text("Don's top")
    x = 110
    for who, label, h in cast:
        sc = h / OC.H1[who]
        OC._draw(who, k, x, FEET, sc)
        c.set_source_rgb(0.1, 0.1, 0.15); c.set_font_size(12); e = c.text_extents(label)
        c.move_to(x - e.width / 2, FEET + 30); c.show_text(label)
        c.set_font_size(11); t = "%d (%.0f %% of Don)" % (round(h), 100 * h / don_h); e = c.text_extents(t)
        c.move_to(x - e.width / 2, FEET + 48); c.show_text(t)
        x += 192 if who != "robot" else 170
    c.set_source_rgb(0.1, 0.1, 0.15); c.set_font_size(15)
    c.move_to(20, 26); c.show_text("One Star v32 line-up at feet 500 (Day One v4: Pam = Sofía, Don x1.10; E16 robot 149/230), no badges, canon rest hands")
    s.write_to_png(out)
    return out


if __name__ == "__main__":
    print(draw(sys.argv[1]))
