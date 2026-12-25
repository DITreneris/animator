"""DADDY'S HOME, the two loops' covers (25 Dec; /cover, docs/rules-covers.md par. 0-2): three versions for each loop, one emotion / one
conflict / one object / one headline each. Drawn by the loops' own shot renderers at 1080 under a cover camera; no film frame is cropped.
The portrait, the logo and the bubbles are off: the title has the plain wall. One title type and place for both loops.
  loop 1  A I'M THE CEO.    Don under the wet coffee filter          B TOMORROW?       DAD on the phone, Don in panic
          C WRONG MAN.      Don sells himself to the coffee repairman
  loop 2  A FIND MY MONEY.  Father, Don, the price over their heads  B WHAT MONEY?     Don, hand on heart, under the price
          C DADDY'S HOME.   Father between his two guards
python3 thumb_dh_loops.py OUT 1|2 [A B C]     (one loop a process: the two loops patch the same rigs)
python3 thumb_dh_loops.py OUT checks 1|2"""
import os
import sys

import cairo
from PIL import Image, ImageDraw, ImageFont

VERS = {   # shot, drawing, cover camera (x, y, zoom at 540), headline
    "1A": ("7.5", 4, (433, 288, 3.15), "I'M THE CEO."), "1B": ("0.4", 6, (448, 288, 3.10), "TOMORROW?"), "1C": ("6.1", 6, (384, 303, 2.55), "WRONG MAN."),
    "2A": ("10.4a'", 8, (393, 298, 2.70), "FIND MY MONEY."), "2B": ("2.2", 6, (446, 288, 3.10), "WHAT MONEY?"), "2C": ("9.2'", 10, (110, 290, 2.02), "DADDY'S HOME.")}
VERS.update({   # after an outside review (25 Dec): the camera about a tenth closer, the title up to the app's own controls; nothing redrawn
    "1D": ("7.5", 4, (441.5, 284.4, 3.45), "I'M THE CEO."), "2D": ("10.4a'", 8, (403.5, 296.4, 3.00), "FIND MY MONEY.")})
TITLE_Y = {"1D": 382, "2D": 380}
INK, GOLD = (0.13, 0.11, 0.10), (0.98, 0.80, 0.22)
TY = 415


def shot(key):
    sid, i, cam, _ = VERS[key]
    import bp_set as bs
    if key[0] == "1":
        import dh_loop1_v2 as V  # noqa: F401  (installs the loop's own fixes)
        import dh_loop1_film as F
        Q, O = F.L, F.L.O; Q.BUB[0] = False
    else:
        import dh_loop2_film as F
        import dh_cam2 as CM
        Q, O = F.Q, F.Q.O2; Q.BUB[0] = None; Q.AC.MARGIN[0] = 200 if key == "2D" else 0     # Father's lean needs room beyond the frame
    p0 = bs.fs.portrait; bs.fs.portrait = lambda *a, **kw: None; n = Q.SETUP[sid]
    try:
        if key[0] == "1":
            keep = O.CAMS[n]; O.CAMS[n] = (cam, "cover")
            try:
                s = Q.frame(sid, i, 2)[0]
            finally:
                O.CAMS[n] = keep
        else:
            keep = CM.STILL.get(sid); CM.STILL[sid] = cam
            try:
                s = Q.frame(sid, i, 2)[0]
            finally:
                CM.STILL.pop(sid) if keep is None else CM.STILL.__setitem__(sid, keep)
    finally:
        bs.fs.portrait = p0
    return s


def headline(s, txt, y=TY, size=190):
    """the series' joke title (thumb_rv16.headline): Lilita One, a fat ink outline, a soft drop, gold"""
    c = cairo.Context(s); c.identity_matrix(); c.select_font_face("Lilita One"); c.set_font_size(size); e = c.text_extents(txt)
    while e.x_advance > 950:
        size -= 2; c.set_font_size(size); e = c.text_extents(txt)
    x = 540 - e.x_advance / 2
    c.move_to(x + 8, y + 11); c.text_path(txt); c.set_source_rgba(0, 0, 0, 0.35); c.set_line_width(24); c.set_line_join(1); c.stroke_preserve(); c.fill()
    c.move_to(x, y); c.text_path(txt); c.set_source_rgb(*INK); c.set_line_width(26); c.stroke_preserve(); c.set_source_rgb(*GOLD); c.fill()


def build(key, out):
    s = shot(key); headline(s, VERS[key][3], TITLE_Y.get(key, TY)); p = "%s/dh_loop%s_cover_%s.png" % (out, key[0], key[1]); s.write_to_png(p)
    return p


def checks(out, loop):
    """rules-covers par. 2: full, the profile-grid crop (y 240-1680), the feed's 120 x 213"""
    f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 22); sh = Image.new("RGB", (3 * 700 + 10, 1010), (250, 246, 238)); d = ImageDraw.Draw(sh)
    for j, v in enumerate("ABC"):
        im = Image.open("%s/dh_loop%s_cover_%s.png" % (out, loop, v)).convert("RGB"); assert im.size == (1080, 1920); x = 10 + j * 700
        d.text((x, 10), "%s   %s" % (v, VERS[loop + v][3]), fill=(30, 20, 20), font=f); sh.paste(im.resize((540, 960), Image.LANCZOS), (x, 42))
        sh.paste(im.resize((120, 213), Image.LANCZOS), (x + 552, 42)); sh.paste(im.crop((0, 240, 1080, 1680)).resize((120, 160), Image.LANCZOS), (x + 552, 275))
    p = "%s/dh_loop%s_cover_checks.png" % (out, loop); sh.save(p); return p


if __name__ == "__main__":
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    if sys.argv[2] == "checks":
        print(checks(out, sys.argv[3])); sys.exit()
    for v in sys.argv[3:] or "ABC":
        print(build(sys.argv[2] + v, out), flush=True)
