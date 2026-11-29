"""The picture of the bubble places. One sheet, the room, no film.

side is Sofía, "Oh...", the tip on cheek skin. overhead is Don's "Approved."
on the scalp. antenna is the robot's "Zero results." on the antenna. card is
Mom, off the frame, in empty wall. reframe is PUSH with no bubble. above is
the measurement: her mouth is too far under the hair for a 20 px tail.

The fail plants must already be on disk. This run does not copy them, and it
does not write a pass frame until all six panels agree. speech.py and
speech_gate.py are not edited. The locked stills stay.
"""
import math
import os
import sys

import cairo
import numpy as np
from PIL import Image

import bp_frame as fr
import bp_picture as pic
import bp_scenes as bs
import bp_set
import kit
import sofia_fs as sfs
import speech
import speech_gate as sg
import waiter_kit as wk
from speech_gate import SAFE_16X9, TAIL_MAX

OUT = os.path.join(bs.EP, "rough_work", "canon")
OH = "Oh..."
PUSH = fr.PUSH
PLANTS = (
    "bp_canon_side_fail.png",
    "bp_canon_side_fail_joint.png",
    "bp_canon_card_fail.png",
    "bp_canon_card_fail_joint.png",
)
_BUFFERS = {}


def frame(world, cam):
    cx, cy, z = cam
    x, y = world
    return (x - cx) * z + fr.W / 2.0, (y - cy) * z + fr.H / 2.0


def sofia_world():
    x, feet, s = bp_set.SOFIA
    return (x, feet + sfs.HY * s), s


def sofia(cam):
    (x, y), s = sofia_world()
    z = cam[2]
    head = (*frame((x, y), cam), 50.0 * s * z)
    mouth = frame((bp_set.SOFIA[0], bp_set.SOFIA[1] + (sfs.HY + 33) * s), cam)
    return head, mouth


def don(cam):
    hgt = 300 * 1.12
    hy = (-hgt + 78) - 44
    x, feet, s = bp_set.DON
    return (*frame((x, feet + hy * s), cam), 50.0 * s * cam[2])


def robot(cam):
    """The drawn head and the antenna tip. waiter_kit draws the glow 62 local units above the head."""
    x, feet, s = bp_set.ROBOT
    hy = wk.HEAD_Y
    z = cam[2]
    head = (*frame((x, feet + hy * s), cam), 50.0 * s * z)
    tip = frame((x, feet + (hy - 62) * s), cam)
    return head, tip


def tail_len(tip, box):
    return None if tip is None or box is None else sg._dist(tip, box)


def rows_of(text, width=220, mono=False):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, 8, 8)
    k = kit.Ctx(cairo.Context(surf), 0)
    rows, size, font, bw, bh = speech._metrics(k, text, mono, width)
    return rows, size, font, bw, bh


def room(cam):
    with pic._look(5):
        return fr.paint(cam, hide_plan=True, grade=1.0)


def _buffer(surf):
    key = id(surf)
    buf = _BUFFERS.get(key)
    if buf is None:
        surf.flush()
        view = np.ndarray((surf.get_height(), surf.get_stride() // 4, 4), np.uint8, surf.get_data())
        buf = np.array(view, copy=True)
        _BUFFERS[key] = buf
    return buf


def pixel(surf, x, y):
    scale = surf.get_device_scale()[0]
    buf = _buffer(surf)
    ix = min(buf.shape[1] - 1, max(0, int(round(x * scale))))
    iy = min(buf.shape[0] - 1, max(0, int(round(y * scale))))
    b, g, r = (int(v) for v in buf[iy, ix, :3])
    return r, g, b


def kind(rgb):
    r, g, b = rgb
    if r > 220 and g > 180 and b < 140 and g > b + 40:
        return "glow"
    if r > 160 and 90 < g < 180 and b < 90 and (r - b) > 90 and (r - g) > 30:
        return "gold"
    if r > 180 and 120 < g < 210 and 80 < b < 180 and (r - b) > 50 and (r - g) > 15:
        return "skin"
    wr, wg, wb = (int(round(c * 255)) for c in kit.WALL)
    if abs(r - wr) < 28 and abs(g - wg) < 28 and abs(b - wb) < 28:
        return "wall"
    if r < 90 and g < 90 and b < 90:
        return "ink"
    return "other"


def sample(surf, x, y):
    return kind(pixel(surf, x, y))


def wall_fraction(surf, box, step=6):
    x0, y0, x1, y1 = box
    hits, n = 0, 0
    y = y0 + 2
    while y < y1 - 2:
        x = x0 + 2
        while x < x1 - 2:
            n += 1
            if sample(surf, x, y) == "wall":
                hits += 1
            x += step
        y += step
    return 1.0 if n == 0 else hits / float(n)


def skin_in(surf, box, step=4):
    x0, y0, x1, y1 = box
    y = y0 + 2
    while y < y1 - 2:
        x = x0 + 2
        while x < x1 - 2:
            if sample(surf, x, y) in ("skin", "gold"):
                return True
            x += step
        y += step
    return False


def near(surf, x, y, want, radius):
    for dy in range(-radius, radius + 1):
        for dx in range(-radius, radius + 1):
            if dx * dx + dy * dy > radius * radius:
                continue
            if sample(surf, x + dx, y + dy) == want:
                return True
    return False


def cheek_aims(surf, head, mouth):
    """Cheek skin on the open side, above the earring as well as beside it."""
    hx, hy, r = head
    my = mouth[1]
    found = []
    for dy in (-64, -56, -48, -42, -36, -30, -24, -16, -8, 0):
        y = my + dy
        if y < hy - 0.05 * r:
            continue
        x = hx - 4
        outermost = None
        while x > hx - r * 2.0 and x > 12:
            if sample(surf, x, y) == "skin" and not near(surf, x, y, "gold", 16) and _clear_left(surf, x, y):
                outermost = (x, y)
            x -= 1
        if outermost is not None:
            found.append(outermost)
            # The outermost pixel is the outline. The tail is 15 px, so a tip that far out
            # still covers the hook. Points further onto the cheek leave the earring beside it.
            for step in (20, 32):
                inward = (outermost[0] + step, outermost[1])
                if sample(surf, inward[0], inward[1]) == "skin" and not near(surf, inward[0], inward[1], "gold", 16):
                    found.append(inward)
    return found


def _clear_left(surf, x, y):
    """The tail comes in from the left. Gold on that path is the earring."""
    run = 0
    left = x
    while left > 8 and run < 8:
        got = sample(surf, left, y)
        if got == "gold":
            return False
        run = run + 1 if got == "wall" else 0
        left -= 1
    return True


def tail_triangle(box, tip):
    """The same triangle speech._paint draws. Local copy, so speech.py stays."""
    x0, y0, x1, y1 = box
    if tip[1] >= y1 - 1:
        mid = min(max(tip[0], x0 + 18), x1 - 18)
        base = ((mid - 11, y1), (mid + 11, y1))
    elif tip[1] <= y0 + 1:
        mid = min(max(tip[0], x0 + 18), x1 - 18)
        base = ((mid - 11, y0), (mid + 11, y0))
    elif tip[0] >= x1 - 1:
        mid = min(max(tip[1], y0 + 14), y1 - 14)
        base = ((x1, mid - 11), (x1, mid + 11))
    else:
        mid = min(max(tip[1], y0 + 14), y1 - 14)
        base = ((x0, mid - 11), (x0, mid + 11))
    return (tip, base[0], base[1])


def _in_triangle(px, py, tri):
    (x1, y1), (x2, y2), (x3, y3) = tri
    den = (y2 - y3) * (x1 - x3) + (x3 - x2) * (y1 - y3)
    if abs(den) < 1e-6:
        return False
    a = ((y2 - y3) * (px - x3) + (x3 - x2) * (py - y3)) / den
    b = ((y3 - y1) * (px - x3) + (x1 - x3) * (py - y3)) / den
    c = 1 - a - b
    return a >= -0.02 and b >= -0.02 and c >= -0.02


def _earring_pixel(surf, x, y):
    got = sample(surf, x, y)
    # The hook's top loop is ink about 26 px above the gold, so 8 px misses it.
    return got == "gold" or (got == "ink" and near(surf, x, y, "gold", 28))


def on_earring(surf, box, tip):
    """Gold or the hook, in the tail or under the box. The earring has to hang beside the tip."""
    if box is None or tip is None:
        return True
    y = int(box[1]) + 1
    while y < int(box[3]) - 1:
        x = int(box[0]) + 1
        while x < int(box[2]) - 1:
            if _earring_pixel(surf, x, y):
                return True
            x += 1
        y += 1
    tri = tail_triangle(box, tip)
    xs = [p[0] for p in tri]
    ys = [p[1] for p in tri]
    y = int(math.floor(min(ys)))
    y_end = int(math.ceil(max(ys)))
    x_end = int(math.ceil(max(xs)))
    while y <= y_end:
        x = int(math.floor(min(xs)))
        while x <= x_end:
            if _in_triangle(x + 0.5, y + 0.5, tri) and _earring_pixel(surf, x, y):
                return True
            x += 1
        y += 1
    return False


def fits(text, box, mono=False):
    """The default size still fits the box draw() painted. A narrower box is the squeeze."""
    if box is None:
        return False
    shown = text.upper() if mono else text
    inner = max(32, (box[2] - box[0]) - 28)
    rows, _size, _font, bw, _bh = rows_of(shown, inner, mono)
    # Extents move by about a pixel between contexts. A real squeeze is much wider than that.
    return len(rows) <= 3 and bw <= (box[2] - box[0]) + 2.0


def all_wall(surf, box):
    x0, y0, x1, y1 = box
    y = y0 + 1
    while y < y1 - 1:
        x = x0 + 1
        while x < x1 - 1:
            if sample(surf, x, y) != "wall":
                return False
            x += 2
        y += 2
    return y0 + 1 < y1 - 1


def covers_head(box, head):
    """The box meets the face, or the hair 0.6 radius above that circle."""
    x0, y0, x1, y1 = box
    hx, hy, r = head
    hair_top = hy - r - 0.6 * r
    if x1 < hx - r or x0 > hx + r:
        return False
    if y1 < hair_top or y0 > hy + r:
        return False
    return True


def paint_draw(surf, text, head, **kw):
    trial = pic.clone(surf)
    before = sg.snapshot(trial)
    box, tip = speech.draw(kit.Ctx(cairo.Context(trial), 0), text, head, safe=SAFE_16X9, **kw)
    faces = [h for h in ([head] if head else []) + list(kw.get("others") or [])]
    fill = speech.TINT if kw.get("mono") else None
    faults = sg.check(trial, box, tip, faces, before=before, safe=SAFE_16X9,
                       above=kw.get("above"), aim=kw.get("aim"), fill=fill)
    rows, size, _font, _bw, _bh = speech._metrics(
        kit.Ctx(cairo.Context(trial), 0), text.upper() if kw.get("mono") else text, bool(kw.get("mono")))
    return trial, box, tip, faults, rows, size


def crop_joint(surf, box, tip, path, also=None):
    if box is None:
        return None
    scale = surf.get_device_scale()[0]
    pts = [box[0], box[1], box[2], box[3]]
    if tip is not None:
        pts[0] = min(pts[0], tip[0])
        pts[1] = min(pts[1], tip[1])
        pts[2] = max(pts[2], tip[0])
        pts[3] = max(pts[3], tip[1])
    if also is not None:
        ax, ay, ar = also
        pts[0] = min(pts[0], ax - ar)
        pts[1] = min(pts[1], ay - ar)
        pts[2] = max(pts[2], ax + ar)
        pts[3] = max(pts[3], ay + ar)
    x0, y0 = int(pts[0] * scale) - 24, int(pts[1] * scale) - 24
    x1, y1 = int(pts[2] * scale) + 24, int(pts[3] * scale) + 24
    surf.flush()
    buf = np.ndarray((surf.get_height(), surf.get_stride() // 4, 4), np.uint8, surf.get_data())
    x0, y0 = max(0, x0), max(0, y0)
    x1, y1 = min(buf.shape[1], x1), min(buf.shape[0], y1)
    rgb = buf[y0:y1, x0:x1, :3][:, :, ::-1].copy()
    Image.fromarray(rgb, "RGB").save(path)
    return x0, y0, x1, y1


def write(name, surf, box, tip, also=None):
    os.makedirs(OUT, exist_ok=True)
    path = os.path.join(OUT, name + ".png")
    surf.write_to_png(path)
    joint = None
    if box is not None:
        joint = crop_joint(surf, box, tip, os.path.join(OUT, name + "_joint.png"), also)
    return path, joint


def plants_missing():
    """The fail files are the plants. A missing one is not filled from today's pass."""
    return [name for name in PLANTS if not os.path.exists(os.path.join(OUT, name))]


def _side_ok(surf, box, tip, faults):
    if tip is None or box is None or sample(surf, tip[0], tip[1]) != "skin":
        return False
    if on_earring(surf, box, tip) or faults or not fits(OH, box, False):
        return False
    length = tail_len(tip, box)
    return bool(length) and 10 <= length <= 20


def find_side():
    """A camera with wall on her left, Don outside, and a cheek that is not the earring.
    Closer frames are tried first so the earring stays readable beside the tip.
    The aim sits on the cheek above the earring, so the box draw() centers on that aim stays clear of the pendant."""
    (wx, wy), _s = sofia_world()
    dx = bp_set.DON[0]
    for z in (4.0, 3.6, 3.2, 2.8, 2.4):
        for fx in (700, 760, 640, 820):
            cam = (wx - (fx - fr.W / 2.0) / z, wy - (300 - fr.H / 2.0) / z, z)
            if 0 < frame((dx, wy), cam)[0] < fr.W:
                continue
            surf = room(cam)
            head, mouth = sofia(cam)
            for aim in cheek_aims(surf, head, mouth):
                trial, box, tip, faults, rows, size = paint_draw(
                    surf, OH, head, mouth=mouth, aim=aim, others=[don(cam)])
                if _side_ok(surf, box, tip, faults):
                    return cam, surf, trial, box, tip, faults, rows, size, aim, head
    return None


def find_card(surf, text, heads):
    """speech.draw parks a card in the safe corner, which is the Client's hair on PUSH.
    The same paint, pinned into a rectangle that is wall and misses the heads."""
    shown = 'Mom: "%s"' % text
    rows, size, font, bw, bh = rows_of(shown)
    chosen = None
    y = SAFE_16X9[1]
    while y + bh < SAFE_16X9[3] and chosen is None:
        x = SAFE_16X9[0]
        while x + bw < SAFE_16X9[2] and chosen is None:
            box = (x, y, x + bw, y + bh)
            if (not any(covers_head(box, h) for h in heads)
                    and all_wall(surf, box)):
                chosen = box
            x += 16
        y += 16
    if chosen is None:
        return None
    box = chosen
    trial = pic.clone(surf)
    before = sg.snapshot(trial)
    speech._paint(kit.Ctx(cairo.Context(trial), 0), box, None, rows, size, font)
    faults = sg.check(trial, box, None, [], before=before, safe=SAFE_16X9)
    return trial, box, None, faults, rows, size


def label(surf, text, x, y):
    kit.text(kit.Ctx(cairo.Context(surf), 0), text, x, y, 18, center=False)


def caption_on_wall(surf, text):
    """A baseline on empty wall, so the reframe line does not cross a sign or a head."""
    c = cairo.Context(surf)
    c.select_font_face(kit.FONT, 0, 0)
    c.set_font_size(18)
    tw = c.text_extents(text).x_advance + 12
    y = 40
    while y < 260:
        x = SAFE_16X9[0]
        while x + tw < SAFE_16X9[2]:
            box = (x, y - 18, x + tw, y + 6)
            if wall_fraction(surf, box, step=3) >= 0.98 and not skin_in(surf, box):
                return int(x), int(y)
            x += 24
        y += 12
    return 36, 500


def face_gap(surf, shead, dhead):
    """User pixels of wall between Sofía's cheek and Don's head. None when either face is missing."""
    for y in (int(round(shead[1])), int(round(dhead[1])), int(round((shead[1] + dhead[1]) / 2))):
        left = None
        seen = False
        x = int(shead[0])
        while x < dhead[0]:
            got = sample(surf, x, y)
            if got == "skin":
                left = x
                seen = True
            elif seen and got == "wall":
                break
            x += 1
        right = None
        seen = False
        x = int(dhead[0])
        while x > shead[0]:
            if sample(surf, x, y) != "wall":
                right = x
                seen = True
            elif seen:
                break
            x -= 1
        if left is not None and right is not None and right > left:
            return right - left
    return None


def above_panel(gap):
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, int(fr.W * fr.SCALE), int(fr.H * fr.SCALE))
    surf.set_device_scale(fr.SCALE, fr.SCALE)
    c = cairo.Context(surf)
    c.set_source_rgb(*kit.WALL)
    c.paint()
    lines = (
        "above",
        "not on this cast",
        "mouth is %.0f px under the hair crown" % gap,
        "the tail max is %d" % TAIL_MAX,
        "a box clear of the hair cannot reach the cheek",
    )
    y = 180
    for line in lines:
        kit.text(kit.Ctx(c, 0), line, fr.W / 2.0, y, 28)
        y += 42
    return surf


def contact(panels):
    cols, cw, ch, cap = 3, 480, 270, 40
    width, height = cols * cw, 2 * (ch + cap)
    sheet = cairo.ImageSurface(cairo.FORMAT_RGB24, width, height)
    c = cairo.Context(sheet)
    c.set_source_rgb(*kit.WALL)
    c.paint()
    for i, (name, src) in enumerate(panels):
        col, row = i % cols, i // cols
        x, y = col * cw, row * (ch + cap)
        c.save()
        c.translate(x, y)
        c.rectangle(0, 0, cw, ch)
        c.clip()
        sx, sy = src.get_device_scale()
        c.scale(cw / (src.get_width() / sx), ch / (src.get_height() / sy))
        c.set_source_surface(src, 0, 0)
        c.paint()
        c.restore()
        kit.text(kit.Ctx(c, 0), name, x + cw / 2.0, y + ch + 26, 16)
    path = os.path.join(OUT, "bp_canon_sheet_v1.png")
    sheet.write_to_png(path)
    return path


def main():
    before = {name: pic._md5(os.path.join(bs.EP, "stills", name)) for name in pic.LOCKED}
    missing = plants_missing()
    if missing:
        print("REFUSED missing plant %s" % " ".join(missing))
        return 1
    bad = []
    ready = []

    found = find_side()
    if found is None:
        print("SIDE no camera put the tip on skin clear of the earring")
        bad.append("side")
    else:
        cam, pre, trial, box, tip, faults, rows, size, aim, head = found
        at = sample(pre, tip[0], tip[1]) if tip else "none"
        print("SIDE cam %s size %s rows %d tip %s aim %s gate %s" % (
            tuple(round(v, 2) for v in cam), size, len(rows), at,
            None if aim is None else tuple(round(v) for v in aim), faults or "clear"))
        if faults or not fits(OH, box, False) or at != "skin" or on_earring(pre, box, tip):
            bad.append("side")
        else:
            ready.append(("side  Oh...", "bp_canon_side", trial, box, tip, head))

    base = room(PUSH)
    dhead = don(PUSH)
    shead, _mouth = sofia(PUSH)
    rhead, antenna = robot(PUSH)
    crown = (dhead[0], dhead[1] - dhead[2])
    speech.TOP_FIRST[0] = True
    try:
        trial, box, tip, faults, rows, size = paint_draw(
            base, "Approved.", dhead, above=crown, others=[shead])
    finally:
        speech.TOP_FIRST[0] = False
    at = sample(base, tip[0], tip[1]) if tip else "none"
    on_crown = tip is not None and math.hypot(tip[0] - crown[0], tip[1] - crown[1]) <= 18
    print("OVERHEAD size %s rows %d tip %s tail %s crown %s gate %s" % (
        size, len(rows), at, None if tip is None else round(tail_len(tip, box), 1),
        on_crown, faults or "clear"))
    if (faults or not fits("Approved.", box, False) or not on_crown
            or at in ("gold", "wall", "none")):
        bad.append("overhead")
    else:
        ready.append(("overhead  Approved.", "bp_canon_overhead", trial, box, tip, None))

    speech.ROBOT[0] = True
    speech.TOP_FIRST[0] = True
    try:
        trial, box, tip, faults, rows, size = paint_draw(
            base, "Zero results.", rhead, above=antenna, mono=True, others=[shead, dhead])
    finally:
        speech.ROBOT[0] = False
        speech.TOP_FIRST[0] = False
    at = sample(base, tip[0], tip[1]) if tip else "none"
    on_antenna = tip is not None and math.hypot(tip[0] - antenna[0], tip[1] - antenna[1]) <= 18
    print("ANTENNA size %s rows %d tip %s near %s gate %s" % (
        size, len(rows), at, on_antenna, faults or "clear"))
    if (faults or not fits("Zero results.", box, True) or not on_antenna
            or at not in ("glow", "ink")):
        bad.append("antenna")
    else:
        ready.append(("antenna  Zero results.", "bp_canon_antenna", trial, box, tip, None))

    got = find_card(base, "Young man.", (shead, dhead, rhead))
    if got is None:
        print("CARD no empty wall")
        bad.append("card")
    else:
        trial, box, tip, faults, rows, size = got
        print("CARD size %s rows %d box %s gate %s" % (
            size, len(rows), tuple(round(v) for v in box), faults or "clear"))
        if (faults or size < 26 or len(rows) > 3 or not all_wall(base, box)
                or any(covers_head(box, h) for h in (shead, dhead, rhead))):
            bad.append("card")
        else:
            ready.append(("card  Mom, empty wall", "bp_canon_card", trial, box, tip, None))

    gap_px = face_gap(base, shead, dhead)
    if gap_px is None:
        print("REFRAME the gap was not measured")
        bad.append("reframe")
    else:
        ref = pic.clone(base)
        caption = "%.0f px between the faces — a new camera" % gap_px
        lx, ly = caption_on_wall(ref, caption)
        label(ref, caption, lx, ly)
        print("REFRAME no bubble, %.0f px between the faces, label at %s" % (gap_px, (lx, ly)))
        ready.append(("reframe  %.0f px, no bubble" % gap_px, "bp_canon_reframe", ref, None, None, None))

    gap = (_mouth_y(PUSH) - (shead[1] - shead[2]))
    print("ABOVE mouth is %.0f px under the hair crown" % gap)
    above = above_panel(gap)
    ready.append(("above  %.0f px, not on this cast" % gap, "bp_canon_above", above, None, None, None))

    if bad or len(ready) != 6:
        print("REFUSED %s" % " ".join(bad))
    else:
        panels = []
        for caption, name, surf, box, tip, also in ready:
            write(name, surf, box, tip, also)
            panels.append((caption, surf))
        print("sheet %s" % contact(panels))

    after = {name: pic._md5(os.path.join(bs.EP, "stills", name)) for name in pic.LOCKED}
    moved = [name for name in before if before[name] != after[name]]
    print("locked stills %s" % ("CHANGED " + " ".join(moved) if moved else "unchanged"))
    return 1 if bad or moved or len(ready) != 6 else 0


def _mouth_y(cam):
    return frame((bp_set.SOFIA[0], bp_set.SOFIA[1] + (sfs.HY + 33) * bp_set.SOFIA[2]), cam)[1]


if __name__ == "__main__":
    sys.exit(main())
