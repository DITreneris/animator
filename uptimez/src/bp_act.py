"""One still on the signed sheet look. Shot 02, Sofía's pearl.

The open mouth keeps her charm corner. The bubble sits beside the drawn head.
This file does not render a film and does not rewrite bp_pic_v5 or the locked stills.
"""
import os
import sys

import cairo
import numpy as np
import soundfile as snd
from PIL import Image

import bp_frame as fr
import bp_picture as pic
import bp_scenes as bs
import bp_set
import sofia_fs as sfs
import sofia_v4 as sv
import speech
from speech_gate import SAFE_16X9, TAIL_MAX, TAIL_MIN

KEY = "ob_3.2"
OUT = os.path.join(bs.EP, "rough_work", "act_mouth", "bp_mouth_02_v2.png")
CAVITY = (0.22, 0.04, 0.05)
BURGUNDY = (0.45, 0.08, 0.10)


def _wav(key):
    x, sr = snd.read(os.path.join(bs.SRC, "bp_voices", key + ".wav"))
    if getattr(x, "ndim", 1) > 1:
        x = x[:, 0]
    return np.asarray(x, dtype=np.float64), int(sr)


def loudest(key, t0):
    """The open moment inside this take. Time is shot time. Height is the ps_film loudness."""
    x, sr = _wav(key)
    win = max(1, int(sr / 15.0))
    peak = max(1e-6, float((x ** 2).mean() ** 0.5) * 3.0)
    best_o, best_i = 0.0, 0
    for i in range(0, max(1, len(x) - win), win):
        w = x[i:i + win]
        o = float(min(1.0, (w ** 2).mean() ** 0.5 / peak))
        if o > best_o:
            best_o, best_i = o, i
    return t0 + best_i / float(sr), best_o


def _frame(world, cam):
    cx, cy, z = cam
    x, y = world
    return (x - cx) * z + fr.W / 2.0, (y - cy) * z + fr.H / 2.0


def _scale(cam):
    _x, _feet, s = bp_set.SOFIA
    return s * cam[2]


def drawn_head(cam):
    """The head sofia() returns, in this frame. The audit head sits on the coat."""
    x, feet, s = bp_set.SOFIA
    hx, hy = _frame((x, feet + sfs.HY * s), cam)
    return hx, hy, 50.0 * _scale(cam)


def drawn_mouth(cam):
    """fs_face is called at HY+4. The charm line is 29 under that. One corner stays up."""
    x, feet, s = bp_set.SOFIA
    return _frame((x, feet + (sfs.HY + 33) * s), cam)


def _don_head(cam):
    """The head kit.person draws for Don. His audit point sits on the vest."""
    hgt = 300 * 1.12
    hy = (-hgt + 78) - 44
    x, feet, s = bp_set.DON
    return (*_frame((x, feet + hy * s), cam), 50.0 * s * cam[2])


def charm_open(c, cam):
    """The charm curve, opened. The right corner stays high. Red is the lip; burgundy is only the outer edge."""
    ox, oy = drawn_mouth(cam)
    u = _scale(cam)
    # Local units of fs_face. The closed smile runs (-11, -2) to (13, -5), right corner up.
    # The hole sits under that curve. The two inners stay apart, so the cavity reads open.
    outer_u = ((-11, -2), (-4, 4), (6, 3), (13, -5))
    inner_u = ((-9, 1), (-3, 6), (5, 5), (11, -2))
    inner_l = ((11, -1), (6, 12), (-3, 13), (-9, 3))
    outer_l = ((13, -5), (7, 16), (-4, 17), (-11, -2))

    def pt(p):
        return ox + p[0] * u, oy + p[1] * u

    def curve(a, b):
        c.move_to(*pt(a[0]))
        c.curve_to(*pt(a[1]), *pt(a[2]), *pt(a[3]))
        c.curve_to(*pt(b[1]), *pt(b[2]), *pt(b[3]))
        c.close_path()

    # The closed smile is already on the sheet. Cover that stroke, then the open mouth.
    c.save()
    c.translate(ox, oy)
    c.scale(16 * u, 8 * u)
    c.new_path()
    c.arc(0, 0, 1, 0, 2 * np.pi)
    c.restore()
    c.set_source_rgb(*sv.SKIN)
    c.fill()
    c.new_path()
    curve(outer_u, outer_l)
    c.set_source_rgb(*sv.RED)
    c.fill()
    c.new_path()
    curve(inner_u, inner_l)
    c.set_source_rgb(*CAVITY)
    c.fill()
    c.new_path()
    curve(outer_u, outer_l)
    c.set_source_rgb(*BURGUNDY)
    c.set_line_width(1.2)
    c.set_line_cap(1)
    c.set_line_join(1)
    c.stroke()


def _crop_span(surf, head, don, box, path):
    """Sofía, the bubble and Don, so a covered head is visible in the crop."""
    scale = surf.get_device_scale()[0]
    pts = [head[0] - head[2], head[1] - head[2], don[0] + don[2], don[1] + don[2] * 1.6]
    if box is not None:
        pts[0] = min(pts[0], box[0])
        pts[1] = min(pts[1], box[1])
        pts[2] = max(pts[2], box[2])
        pts[3] = max(pts[3], box[3])
    x0, y0 = int(pts[0] * scale) - 8, int(pts[1] * scale) - 8
    x1, y1 = int(pts[2] * scale) + 8, int(pts[3] * scale) + 8
    surf.flush()
    buf = np.ndarray((surf.get_height(), surf.get_stride() // 4, 4), np.uint8, surf.get_data())
    x0, y0 = max(0, x0), max(0, y0)
    x1, y1 = min(buf.shape[1], x1), min(buf.shape[0], y1)
    rgb = buf[y0:y1, x0:x1, :3][:, :, ::-1].copy()
    Image.fromarray(rgb, "RGB").save(path)
    return x0, y0, x1, y1


def _over_head(box, head):
    x0, y0, x1, y1 = box
    hx, hy, r = head
    return x0 < hx + r * 0.85 and x1 > hx - r * 0.85 and y0 < hy + r * 0.9 and y1 > hy - r * 0.55


def _tail(tip, box):
    x0, y0, x1, y1 = box
    dx = 0 if x0 <= tip[0] <= x1 else (x0 - tip[0] if tip[0] < x0 else tip[0] - x1)
    dy = 0 if y0 <= tip[1] <= y1 else (y0 - tip[1] if tip[1] < y0 else tip[1] - y1)
    return (dx * dx + dy * dy) ** 0.5


def _gap_box(head, mouth, don):
    """The wall between Sofía's cheek and Don's face. A wide box lands on his head."""
    tip = (head[0] + 0.82 * head[2], mouth[1])
    x0 = tip[0] + 15.0
    x1 = don[0] - don[2]
    return tip, (x0, x1)


def _bubble(surf, text, head, mouth, don, others):
    """Beside the cheek, in the gap before Don. above stays off, so the box cannot sit on the hair."""
    tip, (x0, x1) = _gap_box(head, mouth, don)
    if x1 - x0 < 64:
        return None, tip, ["gap %.0f is too narrow" % (x1 - x0)]
    saved = speech.SIZE[0]
    faults = []
    box = None
    try:
        k = kit_ctx(surf)
        for size in (18, 16, 15, 14, 13):
            speech.SIZE[0] = size
            rows, size, font, bw, bh = speech._metrics(k, text, False, max(48, (x1 - x0) - 28))
            if bw > (x1 - x0) + 0.5:
                faults = ["line wider than the gap at %d" % size]
                continue
            y0 = mouth[1] - bh * 0.55
            y0 = min(max(y0, SAFE_16X9[1]), SAFE_16X9[3] - bh)
            if not (y0 + 8 <= tip[1] <= y0 + bh - 8):
                y0 = min(max(tip[1] - bh + 10, SAFE_16X9[1]), tip[1] - 10)
            box = (x0, y0, x0 + bw, y0 + bh)
            faces = [head, don] + list(others)
            if _over_head(box, head) or _over_head(box, don) or speech._hits(box, faces, (), SAFE_16X9):
                faults = ["box meets a head"]
                box = None
                continue
            if not (TAIL_MIN <= _tail(tip, box) <= TAIL_MAX):
                faults = ["tail %.1f" % _tail(tip, box)]
                box = None
                continue
            speech._paint(k, box, tip, rows, size, font, False)
            return box, tip, []
    finally:
        speech.SIZE[0] = saved
    return box, tip, faults or ["no bubble clear of both heads"]


def kit_ctx(surf):
    import kit
    return kit.Ctx(cairo.Context(surf), 0)


def still():
    before = {name: pic._md5(os.path.join(bs.EP, "stills", name)) for name in pic.LOCKED}
    shot = pic._shot("02")
    line = next(r for r in pic.rows("full", 5) if r["key"] == KEY)
    t, _o = loudest(KEY, line["t0"])
    if not (line["t0"] <= t < line["t1"]):
        t = (line["t0"] + line["t1"]) / 2.0
    with pic._look(5):
        draw, (cam, _name) = pic.maker(shot, "hold", True, 5)
        surf = pic.clone(draw(0, 1))
    found = dict(pic.heads(pic.drawn(shot), cam, t))
    if "SOFIA" not in found:
        raise SystemExit("Sofía is outside PUSH")
    head = drawn_head(cam)
    mouth = drawn_mouth(cam)
    don = _don_head(cam)
    charm_open(cairo.Context(surf), cam)
    others = [h for who, h in found.items() if who != "SOFIA"]
    box, tip, faults = _bubble(surf, line["text"], head, mouth, don, others)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    surf.write_to_png(OUT)
    face = os.path.join(os.path.dirname(OUT), "bp_mouth_02_v2_face.png")
    crop = _crop_span(surf, head, don, box, face)
    after = {name: pic._md5(os.path.join(bs.EP, "stills", name)) for name in pic.LOCKED}
    moved = [name for name in before if before[name] != after[name]]
    print("shot 02  %s  t %.3f" % (KEY, t))
    print("head %.1f %.1f r %.1f" % head)
    print("don %.1f %.1f r %.1f" % don)
    print("mouth %.1f %.1f" % mouth)
    print("bubble %s  tip %s  %s" % (box, tip, "; ".join(faults) if faults else "clear of the head"))
    if box and tip:
        print("tail %.1f" % _tail(tip, box))
    print("face crop %s" % (crop,))
    print("locked stills %s" % ("CHANGED " + " ".join(moved) if moved else "unchanged"))
    print(OUT)
    print("%d x %d" % (surf.get_width(), surf.get_height()))
    if moved or faults:
        return 1
    return 0


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "still"
    if cmd != "still":
        raise SystemExit("still  — one frame, shot 02. No film.")
    sys.exit(still())
