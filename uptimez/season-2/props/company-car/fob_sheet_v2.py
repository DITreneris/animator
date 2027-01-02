"""Season 2 prop sheet v2: the company car fob, hot pink (PINK LOCK, Tomas 2 Jan) (Pam-Cat, All In, The House Loses, Approved).
The company car's fob Father pays for; Don slides it into the betting dish, Father yanks it back, Pam wins it.
Reused, not invented: the red of Don's convertible in the canon gag library (don_drive_side/first.png, median 240,27,42),
the fob's build from the Client's fob (canon src/client_ob.py keys(): plastic body, one button, steel ring), the series
ink and outline widths. Kept apart on purpose: the Client's fob is dark with a red dot; this one is car-red with the
car's own side outline, so at 270 px it reads as "the red car's key". Props only: no hand is drawn (hands are Gemini).
  fob(c, x, y, s=1.0, ang=0.0, state="front")   (x, y) = the ring's centre; s = 1.0 is 100 units long body
  states: "front" (flat, face up), "tilt" (sliding, seen a little from the side), "hang" (hanging from the ring)
  python3 fob_sheet_v2.py <out dir>
v2 (2 Jan, outside review 8/10, Tomas: "mums reikia pultelio ir auto gag"): lying on the table it rests ring at 12-1
o'clock, car level, tilt 17 deg at most (v1 lay at 90 deg and the car read as a bone); the car icon 15 % bigger with a
thicker body, a light windscreen and bigger wheels; the button near-black bordeaux; an amber LED that lights when the
button is pressed (led=1), so the press reads without a hand.
  Colour (Tomas 2 Jan, after pink vs mustard on the club sets, "PINK LOCK"): hot pink for the company car and its fob
  (red is Don's, gold is money); the LED bright cyan so the state change reads on pink; the icon +15 %.
"""
import os as _os
def _repo(p):
    """a path from the repository root (works from any checkout of DITreneris/animator)"""
    d = _os.path.dirname(_os.path.abspath(__file__))
    while not _os.path.isdir(_os.path.join(d, "uptimez")) and d != "/":
        d = _os.path.dirname(d)
    full = _os.path.join(d, p)
    if not _os.path.exists(full):                 # a sparse checkout: read the file from git instead
        import subprocess, tempfile
        data = subprocess.run(["git", "-C", d, "show", "HEAD:" + p], capture_output=True, check=True).stdout
        full = _os.path.join(tempfile.gettempdir(), p.replace("/", "_"))
        open(full, "wb").write(data)
    return full

import math, os, sys
import cairo, numpy as np
from PIL import Image

INK = (0.13, 0.10, 0.12)
RED, RED_D, RED_L = (0.96, 0.36, 0.64), (0.70, 0.14, 0.42), (1.0, 0.70, 0.86)   # hot pink (names kept)
STEEL, STEEL_D = (0.78, 0.80, 0.83), (0.45, 0.47, 0.52)
CREAM = (1.0, 0.93, 0.82)
BODY_W, BODY_H, R = 66.0, 100.0, 18.0
BUTTON = (0.30, 0.04, 0.16)
AMBER, AMBER_OFF = (0.30, 0.92, 1.0), (0.16, 0.26, 0.32)        # the LED: bright cyan on, slate off (names kept)
GLASS = (0.72, 0.88, 0.97)


def rrect(c, x, y, w, h, r):
    c.new_path()
    c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi)
    c.close_path()


def car_icon(c, w):
    """the convertible's side outline, simplified: long low body, light windscreen, two big wheels"""
    s = w / 100.0
    c.save(); c.scale(s, s)
    c.new_path(); c.move_to(-8, -12); c.line_to(3, -35); c.line_to(15, -35); c.line_to(8, -12); c.close_path()
    c.set_source_rgb(*GLASS); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(3.0); c.stroke()
    c.new_path()
    c.move_to(-48, 8); c.curve_to(-48, -6, -41, -11, -30, -12); c.line_to(34, -12)
    c.curve_to(45, -11, 50, -3, 50, 8); c.close_path()
    c.set_source_rgb(*CREAM); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4.4); c.stroke()
    for wx in (-28, 30):
        c.new_path(); c.arc(wx, 9, 13.2, 0, 2 * math.pi); c.set_source_rgb(*INK); c.fill()
        c.new_path(); c.arc(wx, 9, 5.0, 0, 2 * math.pi); c.set_source_rgb(*STEEL); c.fill()
    c.restore()


def fob(c, x, y, s=1.0, ang=0.0, state="front", lw=3.0, sil=False, led=0.0, press=0.0):
    c.new_path(); c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    # the ring and its little loop (the ring's centre is the origin)
    c.set_line_width(8); c.set_source_rgb(*((0, 0, 0) if sil else STEEL))
    c.new_path(); c.arc(0, 0, 17, 0, 2 * math.pi); c.stroke()
    c.set_line_width(lw * .6); c.set_source_rgb(*((0, 0, 0) if sil else INK))
    c.new_path(); c.arc(0, 0, 21, 0, 2 * math.pi); c.stroke(); c.new_path(); c.arc(0, 0, 13, 0, 2 * math.pi); c.stroke()
    top = 24
    flat = 0.55 if state == "tilt" else 1.0
    c.save(); c.translate(0, top)
    c.scale(1.0, 1.0)
    # the loop joining ring and body
    rrect(c, -10, -8, 20, 20, 7); c.set_source_rgb(*((0, 0, 0) if sil else STEEL_D)); c.fill_preserve()
    c.set_source_rgb(*((0, 0, 0) if sil else INK)); c.set_line_width(lw * .7); c.stroke()
    c.translate(0, 8)
    c.scale(flat, 1.0)
    if state == "tilt" and not sil:                                           # the side wall shows when it slides
        rrect(c, -BODY_W / 2 + 7, 5, BODY_W, BODY_H, R); c.set_source_rgb(*RED_D); c.fill_preserve()
        c.set_source_rgb(*INK); c.set_line_width(lw / flat); c.stroke()
    rrect(c, -BODY_W / 2, 0, BODY_W, BODY_H, R)
    c.set_source_rgb(*((0, 0, 0) if sil else RED)); c.fill_preserve()
    c.set_source_rgb(*((0, 0, 0) if sil else INK)); c.set_line_width(lw / (flat if state == "tilt" else 1)); c.stroke()
    if not sil:
        c.set_source_rgb(*RED_L); c.set_line_width(5); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(-BODY_W / 2 + 10, 20); c.line_to(-BODY_W / 2 + 10, 44); c.stroke()      # one shine
        c.save(); c.translate(0, 42); car_icon(c, 57.5); c.restore()
        c.new_path(); c.arc(0, 81, 9.8, 0, 2 * math.pi); c.set_source_rgb(*RED_L); c.fill_preserve()   # the raised rim
        c.set_source_rgb(*INK); c.set_line_width(lw * .7); c.stroke()
        c.new_path(); c.arc(0, 81 + 1.2 * press, 7 - 1.0 * press, 0, 2 * math.pi); c.set_source_rgb(*BUTTON); c.fill()
        if press:                                                                    # pressed: a dark lip on top
            c.new_path(); c.arc(0, 81, 7.6, math.pi * 1.1, math.pi * 1.9); c.set_source_rgb(*INK); c.set_line_width(2.2); c.stroke()
        if led > 0:                                                                  # one flat turquoise ring, no blur
            c.new_path(); c.arc(BODY_W / 2 - 13, 14, 9.5, 0, 2 * math.pi)
            c.set_source_rgba(0.12, 0.78, 0.82, .85 * led); c.fill()
        c.new_path(); c.arc(BODY_W / 2 - 13, 14, 4.6, 0, 2 * math.pi)
        mix = [AMBER_OFF[i] + (AMBER[i] - AMBER_OFF[i]) * led for i in range(3)]
        c.set_source_rgb(*mix); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(1.4); c.stroke()
    c.restore(); c.restore()


PLACE = (560, 1355)


def on_table(img, x, y, s, ang):
    """lay the fob on a painted table with a soft drop shadow, as the painted chips and notes have"""
    from PIL import ImageFilter
    sh, csh = canvas(img.width, img.height)
    fob(csh, x + 9 * s, y + 13 * s, s, ang, "front", sil=True)
    a = to_pil(sh).split()[3].filter(ImageFilter.GaussianBlur(5 * s)).point(lambda v: int(v * .62))
    shadow = Image.new("RGBA", img.size, (10, 20, 12, 0)); shadow.putalpha(a)
    img = Image.alpha_composite(img, shadow)
    ss, cc = canvas(img.width, img.height)
    fob(cc, x, y, s, ang, "front")
    return Image.alpha_composite(img, to_pil(ss))


def canvas(w, h, bg=None):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h); c = cairo.Context(s)
    c.set_antialias(cairo.ANTIALIAS_BEST)
    if bg is not None:
        c.set_source_rgb(*bg); c.paint()
    return s, c


def to_pil(s):
    a = np.ndarray((s.get_height(), s.get_width(), 4), np.uint8, s.get_data()).copy()
    return Image.fromarray(a[..., [2, 1, 0, 3]], "RGBA")


def label(c, x, y, t, size=30):
    c.select_font_face("DejaVu Sans", 0, 1); c.set_font_size(size); c.set_source_rgb(*INK)
    c.new_path(); c.move_to(x, y); c.show_text(t); c.new_path()


def sheet(out, above):
    W, H = 2250, 1400
    s, c = canvas(W, H, (0.96, 0.95, 0.92))
    label(c, 40, 60, "COMPANY CAR FOB  v2 (PINK LOCK)  (Pam-Cat, All In, The House Loses, Approved)  props only, hands are Gemini", 30)
    cells = [("front", 0.0, "front"), ("tilt", -0.5, "slides (tilt)"), ("front", -0.38, "hangs (swings)"),
             ("front", 0.30, "lies on the table")]
    for i, (st, a, name) in enumerate(cells):
        x = 170 + i * 330
        fx, fy = x, 250
        if name == "lies on the table":                                              # a contact shadow under it
            c.save(); c.translate(fx, fy); c.rotate(a); c.translate(8, 150); c.scale(1.0, 2.0)
            g = cairo.RadialGradient(0, 0, 0, 0, 0, 70)
            g.add_color_stop_rgba(0, 0.1, 0.1, 0.1, .45); g.add_color_stop_rgba(.75, 0.1, 0.1, 0.1, .25); g.add_color_stop_rgba(1, 0.1, 0.1, 0.1, 0)
            c.set_source(g); c.new_path(); c.arc(0, 0, 70, 0, 2 * math.pi); c.fill(); c.restore()
        fob(c, fx, fy, 2.0, a, st); label(c, x - 110, 640, name, 24)
    fob(c, 1790, 250, 2.0, 0.0, "front", sil=True)
    fob(c, 1470, 250, 2.0, 0.0, "front", led=1.0, press=1.0); label(c, 1380, 640, "pressed: LED on", 24); label(c, 1720, 640, "silhouette", 24)
    # the Client's fob beside it, for the difference (canon client_ob.keys look, redrawn at the same size)
    c.save(); c.translate(2040, 250); c.scale(2, 2); c.new_path()
    c.set_source_rgb(*STEEL); c.set_line_width(3.5); c.new_path(); c.arc(0, 0, 9, 0, 2 * math.pi); c.stroke()
    c.translate(0, 14); rrect(c, -8, 0, 16, 27, 4); c.set_source_rgb(0.14, 0.14, 0.17); c.fill_preserve()
    c.set_source_rgb(*INK); c.set_line_width(1.5); c.stroke()
    c.set_source_rgb(0.85, 0.22, 0.20); c.new_path(); c.arc(0, 9, 3, 0, 2 * math.pi); c.fill(); c.restore()
    label(c, 1930, 640, "the Client's fob (not this)", 20)
    # in the shot: the club table from the rope (club kit sets/above), chips for scale
    bg = Image.open(above).convert("RGBA")
    shot = bg.resize((1080, int(bg.height * 1080 / bg.width))).crop((0, 0, 1080, 1920))
    shot = on_table(shot, PLACE[0], PLACE[1], 0.95, 0.30)
    big = shot.crop((300, 1060, 900, 1560))
    im = to_pil(s)
    im.paste(big.resize((600, 500)), (40, 700))
    small = shot.resize((270, 480))
    im.paste(small, (700, 700))
    med = shot.crop((330, 840, 870, 1800)).resize((270, 480))          # a medium shot of the table, seen on a phone
    im.paste(med, (1010, 700))
    d = cairo.ImageSurface.create_for_data(bytearray(im.tobytes("raw", "BGRA")), cairo.FORMAT_ARGB32, im.width, im.height)
    cl = cairo.Context(d)
    for xx, t in ((40, "in the shot (club kit sets/above), full size"), (700, "the wide at 270 px"), (1010, "a medium shot at 270 px")):
        label(cl, xx, 1240, t, 22)
    im = to_pil(d)
    im.save(os.path.join(out, "fob_sheet_v2.png"))
    shot.convert("RGB").save(os.path.join(out, "fob_in_shot_1080.png"))
    small.convert("RGB").save(os.path.join(out, "fob_in_shot_270.png"))
    return shot


if __name__ == "__main__":
    out = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else "/tmp/fob"
    os.makedirs(out, exist_ok=True)
    sheet(out, _repo("uptimez/season-2/location-pack/club/sets/above.jpg"))
    print("ok", out)
