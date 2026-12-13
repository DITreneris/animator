"""Blueprint leg canon: forty stills, one pose each.

Front is the office body with two hips. Side is one hip. Both are bp_leg_side.
Films still call on4_scenes.stepped. The robot is not here.
Writes the-blueprint/rough_work/pic_legs/.
Exits 1 when a standing sole moves, a sole goes through the floor, the bones slip, a front frame paints below the floor ticks, a leg-coloured bar joins the thighs below the seam, or an old shoe sits outside the new footprints.

  python bp_leg_canon.py
"""
import os
import sys
import time

import cairo

import bp_leg_side as side
import bp_set as room
import kit
from kit import Ctx

OUT = os.path.normpath(os.path.join(
    os.path.dirname(__file__), "..", "the-blueprint", "rough_work", "pic_legs"))
W, H = 480, 640
FEET = 560
PAPER = (0.93, 0.89, 0.82)
INK = (0.16, 0.11, 0.09)


def _don_hip():
    body_top = -300 * kit.PEOPLE["DON"]["h"] + 78
    return -(body_top + 150)


def _label(c, text, x, y, size, bold=False):
    c.set_source_rgb(*INK)
    c.select_font_face("Inter", 0, 1 if bold else 0)
    c.set_font_size(size)
    c.move_to(x, y)
    c.show_text(text)


def _floor(c):
    c.set_source_rgb(0.45, 0.38, 0.30)
    c.set_line_width(2)
    c.move_to(40, FEET)
    c.line_to(W - 40, FEET)
    c.stroke()
    c.set_line_width(1)
    for x in range(40, W - 20, 20):
        c.move_to(x, FEET)
        c.line_to(x, FEET + 8)
        c.stroke()


def _page(title, note):
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W * 2, H * 2)
    surf.set_device_scale(2, 2)
    c = cairo.Context(surf)
    c.set_source_rgb(*PAPER)
    c.paint()
    _label(c, title, 28, 40, 18, bold=True)
    _label(c, note, 28, 64, 13)
    _floor(c)
    return surf, Ctx(c, 0)


def _don(k, x, feet, s):
    import don_v4 as dv
    dv.don(k, x, feet, s, "stand", "neutral", look=(-1, 0), seed=500, legs="cuffs")


def _client(k, x, feet, s):
    import client_ob as co
    co.client(k, x, feet, s, "stand", "confident", (0.4, 0))


def _sofia(k, x, feet, s):
    import sofia_fs as sfs
    sfs.NOSE[0] = True
    sfs.HEEL[0] = True
    try:
        sfs.sofia(k, x, feet, s, "hold", "charm", look=(0.6, -0.2))
    finally:
        sfs.NOSE[0] = False
        sfs.HEEL[0] = False


def _pam(k, x, feet, s):
    import pam_mf as pm
    pm.NOSE[0] = True
    try:
        pm.pam(k, x, feet, s, "stand", "neutral", look=(0, 0))
    finally:
        pm.NOSE[0] = False


def _mom(k, x, feet, s):
    import acts_ob as ac
    import mom_fs as mfs
    with ac.arms():
        mfs.mom(k, x, feet, s, "fists", "unimpressed", look=(-0.4, 0.2), chin=True)


CAST = (
    ("don", room.DON[2], _don_hip, _don),
    ("client", room.CLIENT[2], lambda: abs(__import__("client_ob", fromlist=["HIP"]).HIP), _client),
    ("sofia", room.SOFIA[2], lambda: 70.0, _sofia),
    ("pam", room.PAM[2], lambda: 112.0, _pam),
    ("mom", room.MOM[2], lambda: 64.0, _mom),
)


def _below_floor(surf):
    """The first non-paper pixel under the floor ticks, or None.

    Cairo RGB24 is native-endian, so the bytes of a pixel are blue, green, red.
    """
    data = surf.get_data()
    stride = surf.get_stride()
    pr, pg, pb = (int(round(v * 255)) for v in PAPER)
    y0 = (FEET + 12) * 2
    y1 = min(surf.get_height(), y0 + 100)
    for y in range(y0, y1):
        row = y * stride
        for x in range(360, 600):
            off = row + x * 4
            b, g, r = data[off], data[off + 1], data[off + 2]
            if abs(r - pr) > 3 or abs(g - pg) > 3 or abs(b - pb) > 3:
                return y, x, (r, g, b)
    return None


def _rgb(surf, x, y):
    data = surf.get_data()
    stride = surf.get_stride()
    if y < 0 or y >= surf.get_height() or x < 0 or x * 4 + 3 >= stride:
        return None
    off = y * stride + x * 4
    b, g, r = data[off], data[off + 1], data[off + 2]
    return r, g, b


def _near(rgb, colour, tol):
    if rgb is None:
        return False
    target = tuple(int(round(v * 255)) for v in colour)
    return all(abs(a - b) <= tol for a, b in zip(rgb, target))


def _dev_x(local_x, scale):
    return (W / 2.0 + local_x * scale) * 2.0


def _local_y(pixel_y, scale):
    return ((pixel_y + 0.5) / 2.0 - FEET) / scale


def _plate(surf, scale, who, pose_name):
    """The first leg-coloured bridge below the seam, or None.

    Paper between the thighs below the seam is the two legs, and is not a failure.
    """
    seam_y, knee_y = side.seam(who, pose_name)
    if knee_y <= seam_y:
        return None
    y0 = int((FEET + seam_y * scale) * 2.0) + 1
    y1 = int((FEET + knee_y * scale) * 2.0)
    leg = side.COSTUME[who]["leg"]
    y0 = max(0, y0)
    y1 = min(surf.get_height() - 1, y1)
    for y in range(y0, y1 + 1):
        local = _local_y(y, scale)
        if local <= seam_y or local > knee_y:
            continue
        left, right = side.inners(who, pose_name, local)
        x0, x1 = _dev_x(left, scale), _dev_x(right, scale)
        if x1 - x0 < 2.0:
            continue
        mid = int(round((x0 + x1) * 0.5))
        if _near(_rgb(surf, mid, y), leg, 12):
            return y, mid, int(round(x1 - x0))
    return None


def _old_shoe(surf, scale, who, pose_name):
    """The first shoe-coloured pixel in the floor band outside the new shoes, or None."""
    shoe = side.COSTUME[who]["shoe"]
    band0 = FEET * 2 - 16
    band1 = FEET * 2
    spans = []
    for cx, half, top, bot in side.shoes(who, pose_name):
        shoe0 = (FEET + top * scale) * 2.0
        shoe1 = (FEET + bot * scale) * 2.0
        if shoe1 < band0 or shoe0 > band1:
            continue
        spans.append((_dev_x(cx - half, scale), _dev_x(cx + half, scale)))
    for y in range(band0, band1 + 1):
        for x in range(400, 561):
            if not _near(_rgb(surf, x, y), shoe, 8):
                continue
            if any(a - 1.0 <= x <= b + 1.0 for a, b in spans):
                continue
            return y, x
    return None


def _png(surf, path):
    """Write beside the still, then replace it. A preview can hold the PNG for a moment."""
    tmp = path + ".tmp"
    last = None
    for _ in range(8):
        try:
            surf.write_to_png(tmp)
            os.replace(tmp, path)
            return
        except (cairo.Error, OSError) as err:
            last = err
            time.sleep(0.25)
    raise last


def _front(who, scale, draw, pose_name, tag):
    surf, k = _page("UPTIMEZ  ·  %s  ·  FRONT %s" % (who.upper(), pose_name.upper()),
                    "scale %0.2f    hips under the clothes    sole on the floor" % scale)
    side.front(k, W / 2, FEET, scale, who, pose_name, draw)
    path = os.path.join(OUT, "bp_leg_%s_front_%s.png" % (who, tag))
    _png(surf, path)
    return path, _below_floor(surf), _plate(surf, scale, who, pose_name), _old_shoe(surf, scale, who, pose_name)


def _side(who, scale, pose_name):
    surf, k = _page("UPTIMEZ  ·  %s  ·  SIDE %s" % (who.upper(), pose_name.upper()),
                    "scale %0.2f    one hip    sole x 0" % scale)
    side.draw(k, W / 2, FEET, scale, who, pose_name)
    path = os.path.join(OUT, "bp_leg_%s_side_%s.png" % (who, pose_name))
    _png(surf, path)
    return path


def main():
    os.makedirs(OUT, exist_ok=True)
    bad = []
    for who in side.COSTUME:
        bad.extend(side.faults(who))
    if bad:
        for line in bad:
            print(line)
        return 1
    paths = []
    sunk = []
    plates = []
    leftovers = []
    for who, scale, hip_of, draw in CAST:
        for pose_name, tag in side.FRONT:
            path, hit, plate, old = _front(who, scale, draw, pose_name, tag)
            paths.append(path)
            if hit:
                y, x, rgb = hit
                print("%s %s below floor y %s x %s rgb %s" % (who, pose_name, y, x, rgb))
                sunk.append(who)
            if plate:
                y, x, width = plate
                print("%s %s plate y %s x %s w %s" % (who, pose_name, y, x, width))
                plates.append(who)
            if old:
                y, x = old
                print("%s %s old shoe y %s x %s" % (who, pose_name, y, x))
                leftovers.append(who)
        for pose_name in side.POSES:
            stay = [leg for leg in side.cycle(side.COSTUME[who]["hip"])[pose_name]["legs"] if leg["stay"]]
            print("%s %s sole %0.2f" % (who, pose_name, stay[0]["contact"][0]))
            paths.append(_side(who, scale, pose_name))
    for path in paths:
        print(path)
    return 0 if len(paths) == 40 and not sunk and not plates and not leftovers else 1


if __name__ == "__main__":
    sys.exit(main())
