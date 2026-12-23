"""Season 2: the guarantee seal on every UptimeZ contract (Tomas 23 Dec: "ant kiekvienos sutarties turi būti
microgag ... kad vėliau visi klientai galėtų sue jį", picked "Garantijos antspaudas").
The Client signs every sale without reading it (his eyes on Ruby). Each contract carries the same red seal: the
client's own picture inside it, and a magnifier with a tick on a badge at its edge: "you WILL be found, guaranteed".
UptimeZ Find always returns 0 RESULTS, so every guarantee is broken, and every client can later wave this seal at him.
One picture, no words (D81). Colours from s2_contract (SEAL red, OUTLINE ink).

  seal(c, x, y, r, client)   client in CLIENTS: "flowers" (Flora), "bagel" (Benny), "dentist" (Otto),
                             "downtime" (Ruby's studio); draws in the context's own units.
  python3 s2_guarantee_seal.py <out.png>   a review sheet of all four at 540 and 270 sizes"""
import math, os, sys
import cairo

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import s2_contract as K

CREAM = (1.0, 0.97, 0.88)
CLIENTS = ("flowers", "bagel", "dentist", "downtime")


def _ink(c, w):
    c.set_source_rgb(*K.OUTLINE); c.set_line_width(w); c.stroke()


def _bagel(c, s):
    c.new_path(); c.arc(0, 0, 0.62 * s, 0, 2 * math.pi); c.new_sub_path(); c.arc(0, 0, 0.22 * s, 0, 2 * math.pi)
    c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.set_source_rgb(0.85, 0.55, 0.20); c.fill_preserve()
    _ink(c, 0.09 * s); c.set_fill_rule(cairo.FILL_RULE_WINDING)
    c.set_source_rgb(1, 0.96, 0.82)
    for a in (0.3, 1.4, 2.5, 3.6, 4.7, 5.6):
        c.arc(0.42 * s * math.cos(a), 0.42 * s * math.sin(a), 0.055 * s, 0, 2 * math.pi); c.fill()


def _flowers(c, s):
    c.new_path(); c.move_to(0, 0.15 * s); c.curve_to(0.05 * s, 0.4 * s, -0.05 * s, 0.6 * s, 0, 0.75 * s)
    c.set_source_rgb(0.25, 0.55, 0.25); c.set_line_width(0.1 * s); c.stroke()
    for k in range(5):
        a = k / 5 * 2 * math.pi - math.pi / 2
        c.new_path(); c.arc(0.3 * s * math.cos(a), -0.12 * s + 0.3 * s * math.sin(a), 0.22 * s, 0, 2 * math.pi)
        c.set_source_rgb(0.93, 0.45, 0.62); c.fill_preserve(); _ink(c, 0.06 * s)
    c.new_path(); c.arc(0, -0.12 * s, 0.16 * s, 0, 2 * math.pi); c.set_source_rgb(0.98, 0.80, 0.20); c.fill_preserve()
    _ink(c, 0.06 * s)


def _dentist(c, s):
    c.new_path()
    c.move_to(-0.5 * s, -0.25 * s)
    c.curve_to(-0.55 * s, -0.7 * s, -0.1 * s, -0.65 * s, 0, -0.5 * s)
    c.curve_to(0.1 * s, -0.65 * s, 0.55 * s, -0.7 * s, 0.5 * s, -0.25 * s)
    c.curve_to(0.48 * s, 0.1 * s, 0.35 * s, 0.25 * s, 0.32 * s, 0.7 * s)
    c.curve_to(0.2 * s, 0.75 * s, 0.12 * s, 0.4 * s, 0, 0.25 * s)
    c.curve_to(-0.12 * s, 0.4 * s, -0.2 * s, 0.75 * s, -0.32 * s, 0.7 * s)
    c.curve_to(-0.35 * s, 0.25 * s, -0.48 * s, 0.1 * s, -0.5 * s, -0.25 * s)
    c.close_path(); c.set_source_rgb(1, 1, 1); c.fill_preserve(); _ink(c, 0.09 * s)


def _downtime(c, s):
    c.new_path(); c.move_to(-0.2 * s, -0.75 * s); c.line_to(0, -0.5 * s); c.line_to(0.22 * s, -0.78 * s)
    _ink(c, 0.07 * s)
    w, h, r = 1.2 * s, 0.85 * s, 0.14 * s
    x0, y0 = -w / 2, -0.5 * s
    c.new_path()
    c.arc(x0 + w - r, y0 + r, r, -math.pi / 2, 0); c.arc(x0 + w - r, y0 + h - r, r, 0, math.pi / 2)
    c.arc(x0 + r, y0 + h - r, r, math.pi / 2, math.pi); c.arc(x0 + r, y0 + r, r, math.pi, 1.5 * math.pi)
    c.close_path(); c.set_source_rgb(0.25, 0.22, 0.24); c.fill_preserve(); _ink(c, 0.08 * s)
    c.rectangle(x0 + 0.12 * s, y0 + 0.12 * s, w - 0.24 * s, h - 0.24 * s)
    c.set_source_rgb(0.78, 0.14, 0.16); c.fill()                         # Ruby's red studio on the screen
    c.new_path(); c.arc(0, y0 + h / 2, 0.14 * s, 0, 2 * math.pi); c.set_source_rgb(1, 0.85, 0.75); c.fill()


ICONS = {"bagel": _bagel, "flowers": _flowers, "dentist": _dentist, "downtime": _downtime}


def _found_badge(c, x, y, s):
    """The promise: a magnifier with a tick (found, guaranteed)."""
    c.new_path(); c.arc(x, y, s, 0, 2 * math.pi); c.set_source_rgb(*CREAM); c.fill_preserve(); _ink(c, 0.14 * s)
    gx, gy, gr = x - 0.12 * s, y - 0.12 * s, 0.5 * s
    c.new_path(); c.move_to(gx + gr * 0.7, gy + gr * 0.7); c.line_to(x + 0.72 * s, y + 0.72 * s)
    c.set_line_cap(cairo.LINE_CAP_ROUND); _ink(c, 0.22 * s)
    c.new_path(); c.arc(gx, gy, gr, 0, 2 * math.pi); c.set_source_rgb(0.85, 0.93, 1.0); c.fill_preserve()
    _ink(c, 0.14 * s)
    c.new_path(); c.move_to(gx - 0.26 * s, gy); c.line_to(gx - 0.06 * s, gy + 0.2 * s); c.line_to(gx + 0.28 * s, gy - 0.22 * s)
    c.set_source_rgb(0.15, 0.6, 0.25); c.set_line_width(0.13 * s); c.stroke()


def seal(c, x, y, r, client):
    """The guarantee seal at (x, y), radius r: two ribbon tails, the scalloped red disc, the client's picture on a
    cream disc, the FOUND badge at the lower right."""
    assert client in ICONS, client
    c.save()
    for sx in (-1, 1):                                                    # ribbon tails
        c.new_path(); c.move_to(x + sx * 0.25 * r, y + 0.5 * r); c.line_to(x + sx * 0.55 * r, y + 1.45 * r)
        c.line_to(x + sx * 0.38 * r, y + 1.3 * r); c.line_to(x + sx * 0.25 * r, y + 1.5 * r)
        c.line_to(x + sx * 0.02 * r, y + 0.6 * r); c.close_path()
        c.set_source_rgb(*K.SEAL); c.fill_preserve(); _ink(c, 0.06 * r)
    c.new_path()
    for k in range(33):
        a = k / 32 * 2 * math.pi
        rr = r * (1 if k % 2 == 0 else 0.9)
        (c.move_to if k == 0 else c.line_to)(x + rr * math.cos(a), y + rr * math.sin(a))
    c.close_path(); c.set_source_rgb(*K.SEAL); c.fill_preserve(); _ink(c, 0.08 * r)
    c.new_path(); c.arc(x, y, 0.68 * r, 0, 2 * math.pi); c.set_source_rgb(*CREAM); c.fill_preserve(); _ink(c, 0.05 * r)
    c.save(); c.translate(x, y); ICONS[client](c, 0.62 * r); c.restore()
    _found_badge(c, x + 0.72 * r, y + 0.62 * r, 0.42 * r)
    c.restore()


if __name__ == "__main__":
    import numpy as np, cv2
    out = sys.argv[1]
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, 1080, 300)
    c = cairo.Context(s); c.set_source_rgb(*CREAM); c.paint()
    for i, cl in enumerate(CLIENTS):
        seal(c, 135 + i * 270, 120, 80, cl)
    s.flush()
    a = np.ndarray((300, 1080, 4), np.uint8, s.get_data())[..., :3].copy()
    small = cv2.resize(a, (540, 150), interpolation=cv2.INTER_AREA)       # the seal at r 40 (540) = r 20 at 270
    tiny = cv2.resize(a, (270, 75), interpolation=cv2.INTER_AREA)
    pad = np.full((150, 540, 3), 255, np.uint8); pad[:75, :270] = tiny
    cv2.imwrite(out, np.vstack([a, np.hstack([small, pad])]))
    print("wrote", out)
