"""UptimeZ Inc. YouTube channel banner, 2560x1440 (YouTube: 2560x1440, under 6 MB; the part every device shows is
the centre 1546x423, x 507-2053, y 508-931).

Layout (Tomas, 9 Dec): the UptimeZ lockup and the line "Corporate Life. System Failure." in the middle, two big busts
on each side so the faces still read on a phone: Don and Sofía on the left, Pam and the robot on the right, each
looking in toward the name. Office looks only (characters/README: an episode's costume stays in its episode):
don_v4, sofia_mf, pam_mf, the HR robot without a costume. Usage: python3 yt_banner.py out.png [--guides]
"""
import sys
import math
import cairo
import kit
import brand
import don_v4 as dv
import sofia_mf as sm
import pam_mf as pm
import robot_ss as rs

ORIG_SCREEN = rs.screen

W, H = 2560, 1440
SAFE = (507, 508, 1546, 423)                  # x, y, w, h: shown on every device
FADE = (960, 1130)                            # the busts fade out here, just under the safe zone
SLOGAN = ("Corporate Life.", "System Failure.")
RED = (0.95, 0.33, 0.33)

# x on the banner, feet y, scale, and what each one does
CAST = {                                      # v2: 9 % smaller (heads ~205 px); Don's head and the robot's
    "don":   dict(x=620, feet=1244, s=2.0, face="smug", look=(1, 0)),        # antenna now inside the 1546x423 zone
    "sofia": dict(x=825, feet=1215, s=2.0, face="knowing", look=(1, 0)),
    "pam":   dict(x=1733, feet=1195, s=2.0, face="stare", look=(-1, 0)),
    "robot": dict(x=1945, feet=1132, s=2.0, state="error", look=(-1, 0)),   # v3: System Failure, in his face
}


def backdrop(c):
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0, 0.09, 0.13, 0.22)
    g.add_color_stop_rgb(0.75, *brand.NAVY)
    g.add_color_stop_rgb(1, *brand.NAVY)
    c.set_source(g); c.paint()
    # v2: the pulse tells the slogan: a steady green beat on the left, a red, broken one on the right
    lg = cairo.LinearGradient(0, 0, W, 0)
    lg.add_color_stop_rgba(0.0, *brand.GREEN, 0.16)
    lg.add_color_stop_rgba(0.42, *brand.GREEN, 0.16)
    lg.add_color_stop_rgba(0.58, *RED, 0.18)
    lg.add_color_stop_rgba(1.0, *RED, 0.18)
    c.set_source(lg); c.set_line_width(10); c.set_line_join(1)
    y = 720
    c.move_to(0, y)
    wild = [(-70, 60), (-150, 40), (-20, 110), (-120, 130), (-40, 20), (-160, 90)]
    for i, x0 in enumerate(range(0, W, 320)):
        up, dn = (-70, 60) if x0 + 160 < W * 0.5 else wild[i % len(wild)]
        c.line_to(x0 + 120, y); c.line_to(x0 + 150, y + up); c.line_to(x0 + 185, y + dn); c.line_to(x0 + 215, y)
        c.line_to(x0 + 320, y)
    c.stroke()


def error_screen(k, state, look=(0, 0), talk=0.0, side=1, seed=0, t=0.0):
    """v3: the robot's ERROR face, no words (it would be ~5 px on a phone): red glow, X eyes, a jagged mouth and
    two glitch bars, drawn like robot_ss's own screens (same ellipse, same glow) so it is the same robot."""
    if state != "error":
        return ORIG_SCREEN(k, state, look, talk, side, seed, t)
    c = k.c
    SRX, SRY = rs.SRX, rs.SRY
    c.set_source_rgba(*RED, 0.32)
    c.save(); c.scale(SRX + 10, SRY + 10); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.fill()
    rs.ellipse(k, 0, 0, SRX, SRY, rs.w.SCREEN, seed, shadow=False, lw=2)
    c.save(); c.scale(SRX - 3, SRY - 3); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
    c.set_source_rgba(*RED, 0.16); c.fill_preserve(); c.clip()
    c.set_source_rgba(*RED, 0.35)                                   # glitch bars across the screen
    c.rectangle(-SRX, -20, SRX * 2, 4); c.fill(); c.rectangle(-SRX + 14, 15, SRX * 2, 3); c.fill()
    c.set_source_rgb(*RED); c.set_line_cap(1); c.set_line_width(5)
    for ex in (-15, 15):                                            # X eyes
        c.move_to(ex - 7, -12); c.line_to(ex + 7, 2); c.stroke()
        c.move_to(ex + 7, -12); c.line_to(ex - 7, 2); c.stroke()
    c.set_line_width(4); c.set_line_join(1)                         # a jagged mouth
    c.move_to(-16, 18)
    for i, dx in enumerate(range(-10, 17, 6)):
        c.line_to(dx, 14 if i % 2 == 0 else 21)
    c.stroke()


def busts(k, c):
    c.save()                                               # whole figures: TV shows them standing
    for name in ("don", "sofia", "robot", "pam"):          # back to front: the outer two behind the inner two
        p = CAST[name]
        c.save(); c.translate(p["x"], p["feet"]); c.scale(p["s"], p["s"])
        if name == "don":
            dv.don(k, 0, 0, 1.0, "stand", p["face"], look=p["look"])
        elif name == "sofia":
            sm.sofia(k, 0, 0, 1.0, "stand", p["face"], look=p["look"])
        elif name == "pam":
            pm.pam(k, 0, 0, 1.0, "stand", p["face"], look=p["look"])
        else:
            rs.screen = error_screen
            try:
                rs.robot(k, 0, 0, 1.0, "stand", p["state"], look=p["look"], side=-1)
            finally:
                rs.screen = ORIG_SCREEN
        c.restore()
    c.restore()
    g = cairo.LinearGradient(0, FADE[0], 0, FADE[1])          # the bodies fade into the navy under the safe zone:
    g.add_color_stop_rgba(0, *brand.NAVY, 0.0)                 # no floor to mismatch, no hard cut on TV
    g.add_color_stop_rgba(1, *brand.NAVY, 1.0)
    c.set_source(g); c.rectangle(0, FADE[0], W, H - FADE[0]); c.fill()


def title(c):
    """v2: the name ~30 % bigger than the stock lockup and first to read; INC. smaller and dimmer."""
    h, name_sz, inc_sz = 130, 66, 40
    c.select_font_face(brand.CORP, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    c.set_font_size(name_sz); wn = c.text_extents("UPTIMEZ").x_advance
    c.set_font_size(inc_sz); wi = c.text_extents(" INC.").x_advance
    w = h * 1.22 + wn + wi
    x, y = W / 2 - w / 2, 585
    brand.mark(c, x, y, h, bg=(0.06, 0.09, 0.16))
    tx, base = x + h * 1.22, y + h * 0.70
    c.set_font_size(name_sz)
    for txt, col in (("UPTIME", (1, 1, 1)), ("Z", brand.GREEN)):
        c.move_to(tx, base); c.set_source_rgb(*col); c.show_text(txt); tx += c.text_extents(txt).x_advance
    c.set_font_size(inc_sz); c.move_to(tx, base); c.set_source_rgba(1, 1, 1, 0.62); c.show_text(" INC.")
    c.select_font_face("Lilita One"); c.set_font_size(44)        # the show's own type: the comedy half of the banner
    a, b = SLOGAN
    wa, wb, gap = c.text_extents(a).x_advance, c.text_extents(b).x_advance, 24
    x = W / 2 - (wa + gap + wb) / 2
    y = 800
    c.move_to(x, y); c.set_source_rgb(1, 1, 1); c.show_text(a)
    c.move_to(x + wa + gap, y); c.set_source_rgb(*RED); c.show_text(b)


def guides(c):
    x, y, w, h = SAFE
    c.set_source_rgba(1, 0.2, 0.6, 0.9); c.set_line_width(4); c.rectangle(x, y, w, h); c.stroke()
    c.set_source_rgba(0.2, 0.8, 1, 0.8); c.rectangle(0, y, W, h); c.stroke()     # desktop: full width, same band


def main(out, show_guides=False):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(surf)
    k = kit.Ctx(c, 0)
    backdrop(c)
    busts(k, c)
    title(c)
    if show_guides:
        guides(c)
    surf.write_to_png(out)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "uptimez_yt_banner.png", "--guides" in sys.argv)
