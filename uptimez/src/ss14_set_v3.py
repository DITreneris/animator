"""Secret Santa v14: set sheet v3 (Tomas 14 Dec, plan step 3; "A": every line gets its own shot, the speaker and a
wall for the box; two-shots stay for reactions without text). Stills only.

For each line a camera is searched: the speaker whole (18 px margin), everyone else present whole or out, faces left
of x 470 and under the title bar, the sign / Don's plate / the gifts whole or out, the floor never running out, and
the line's box placed by the canon's one drawer (speech.draw, series look) beside the mouth: not over a face, not in
the rail, not over the sign, plate or gifts, the tail 10-20 px. Then each picked frame is drawn whole (the room, the
stand-ins at their marks, the box) and speech_gate.check reads its pixels. Any fault: nothing is written, exit 1.
python3 ss14_set_v3.py OUTDIR"""
import math
import os
import sys

import cairo
import kit
import speech
import speech_gate as gate
import ss14_set_sheet as S

speech.series_look()
W, H = S.W, S.H
SC = {"PAM": 0.47, "SOFIA": 0.47, "DON": 0.60, "ROBOT": 0.48}
HEADUP = {"PAM": 272, "SOFIA": 272, "DON": 302, "ROBOT": 238}     # rig head centre above the feet at scale 1 (measured)
FACE_R = {"PAM": 50, "SOFIA": 50, "DON": 50, "ROBOT": 40}          # canon_picture: r = 50 x scale; the robot's screen 40
WHO = dict(S.WHO)
WHO.update({"SOFIA": "SOFIA", "PAM": "PAM", "DON": "DON", "ROBOT": "ROBOT"})
MARGIN = S.MARGIN

E, M_, L = S._EARLY, S._MID, S._LATE
# (label, time, speaker mark, line, present marks, mono, shout, card name)
LINES = [
    ("L1", "1.6", "PAM", "Sofía… do you think I could pull off nude?", E, False, False),
    ("L2", "3.0", "SOFIA", "On your lips, Pam.", E, False, False),
    ("L3", "5.3", "PAM", "Would Don notice?", E, False, False),
    ("L4", "6.5", "SOFIA", "Don notices mirrors.", E, False, False),
    ("L5", "9.0", "DON_DOOR", "Secret Santa! HR-approved!", E, False, True),
    ("L7", "16.0", "PAM", "Don… what would you like Santa to bring?", M_, False, False),
    ("L8", "18.2", "DON", "Sofía.", M_, False, False),
    ("L9", "19.8", "DON", "Or a full-length mirror.", M_, False, False),
    ("L10", "27.5", "ROBOT_DOOR", "Personal data detected. Anonymizing.", M_, True, False),
    ("L11", "34.6", "PAM", "Will Don get it?", ("SOFIA", "PAM", "ROBOT_DOOR", "DON_END"), False, False),   # her CU with the
                                                     # barred tag; the robot rolls to the counter after it
    ("L12", "35.4", "ROBOT_DOOR", "He won't.", ("SOFIA", "PAM", "ROBOT_DOOR", "DON_END"), True, False),   # at the door,
          # right after her question; at the counter its screen is at the gifts' height and no single holds it
]
CARDS = [("L6", "13.6", "Agent Santa. Licensed to gift.", "DON", "the glasses insert: Don is off the frame"),
         ("L13", "40.0", "You're welcome.", "HR", "the APPROVED insert: the robot is off the frame")]


def kind(n):
    return WHO.get(n, n)


def head_room(n):
    x, f = S.MARK[n]
    k = kind(n)
    return x, f - HEADUP[k] * SC[k]


def head_scr(n, cam):
    cx, cy, z = cam
    x, y = head_room(n)
    k = kind(n)
    return ((x - cx) * z + W / 2, (y - cy) * z + H / 2, FACE_R[k] * SC[k] * z)


HANDS_NOW = [()]     # this frame's hands (room), for the push's frame check
WHOLE = []           # room rects of held story props that must be whole in the frame (Don's card), set by the board
PROPS = []           # room rects of held props drawn late (Sofía's mirror), set by the board; kept clear like a sign


def keep_clear(cam):
    cx, cy, z = cam
    f = lambda x, y: ((x - cx) * z + W / 2, (y - cy) * z + H / 2)
    sx, sy, ss_ = S.SIGN
    out = []
    for x0, y0, x1, y1 in PROPS:
        a, b = f(x0, y0), f(x1, y1)
        out.append((a[0] - 6, a[1] - 6, b[0] + 6, b[1] + 6))
    for x0, y0, x1, y1 in ((sx - 80 * ss_, sy - 50 * ss_, sx + 80 * ss_, sy + 50 * ss_), (S.PLATE[0], 164, S.PLATE[1], 196),
                           (S.GIFTS_X[0], 295, S.GIFTS_X[1], 340)):
        a, b = f(x0, y0), f(x1, y1)
        out.append((a[0], a[1], b[0], b[1]))
    return out


def mouth_of(n, head):
    """The robot has no mouth: the tip goes to its screen's edge at the screen's middle (dark, so the tail reads)."""
    if kind(n) == "ROBOT":
        return (head[0], head[1])
    return None


def scalp_of(n, head):
    """Don is bald: the rules' `overhead` place (tail on the scalp). Everyone else: None."""
    if kind(n) == "DON":
        return (head[0], head[1] - head[2] * 0.88)        # on the skin, inside the outline
    return None


def frame_ok(cam, speaker, present, gifts, hands=()):
    """The set sheet's rules for this one camera: the speaker whole, the others whole or out, faces left of 470 and
    under the bar, the sign / plate / gifts whole or out, the floor not running out."""
    cx, cy, z = cam
    hw, hh, mg = W / 2.0 / z, H / 2.0 / z, MARGIN / z
    if cy + hh > 540 + 0.5:
        return False
    for n in set(present):
        x, feet = S.MARK[n]
        k = kind(n)
        lo, hi = S.ext(n)                                   # drawn widths, measured off the rigs
        inside = cx - hw + mg <= x + lo and x + hi <= cx + hw - mg
        out = x + hi <= cx - hw or x + lo >= cx + hw
        if n == speaker and not inside:
            return False
        if n == speaker:                                    # hands (and what they hold) whole too: ext() measures
            for hx, hy, kd in hands:                        # the wrist points, not the fingers
                r = HAND_R * SC[kd]
                if hy - r >= cy + hh:                       # wholly under the frame's bottom: a close crop, fine
                    continue
                if hx - r < cx - hw + mg or hx + r > cx + hw - mg or hy - r < cy - hh + mg or hy + r > cy + hh - mg:
                    return False                            # otherwise whole, never cut at an edge
        if n != speaker and not out:                        # Tomas 14 Dec "A": a line's shot is the speaker and a wall
            return False
        if inside:
            hx, hy, r = head_scr(n, cam)
            if hx + r * 0.8 > 470 or hy - r < 96:
                return False
    for x0, y0, x1, y1 in WHOLE:                           # a held story prop: whole, with the margin
        if x0 < cx - hw + mg or x1 > cx + hw - mg or y0 < cy - hh + mg or y1 > cy + hh - mg:
            return False
    if S.sign_faults(cam):                                  # every sign with words: whole or out
        return False
    things = []
    if gifts:
        things.append((S.GIFTS_X[0], S.GIFTS_X[1], 295, 340))
    for x0, x1, y0, y1 in things:
        hin = cx - hw <= x0 and x1 <= cx + hw
        hout = x1 <= cx - hw or x0 >= cx + hw
        vin = cy - hh <= y0 and y1 <= cy + hh
        vout = y1 <= cy - hh or y0 >= cy + hh
        if not ((hin and vin) or hout or vout):
            return False
    return True


def faces_in(cam, present, speaker):
    out = []
    for n in set(present):
        if n == speaker:
            continue
        hx, hy, r = head_scr(n, cam)
        if -r < hx < W + r and -r < hy < H + r:
            out.append((hx, hy, r))
    return out


def full_type(k, text, box, mono, shout):
    """The canon's own sizes: the box is what _metrics gives at the series size for its width, at most 3 rows.
    speech.draw shrinks the type and stacks a column when no wall fits; speech_gate does not read the size, so this does.
    Returns a fault or None."""
    if shout:
        return shout_fit(k, text, box)
    rows, size, font, bw, bh = speech._metrics(k, text.upper() if mono else text, mono, max(48, box[2] - box[0] - 28))
    want = speech.MONO_SIZE[0] if mono else speech.SIZE[0]
    if size != want or abs(bh - (box[3] - box[1])) > 2.5:
        return "TYPE shrunk or stacked (box %d x %d, the series size needs %d x %d)" % (box[2] - box[0], box[3] - box[1], bw, bh)
    if len(rows) > 3:
        return "TYPE %d rows (the rules: at most 3)" % len(rows)
    speech.SHOUT[0] = bool(shout)
    try:
        natural = speech._metrics(k, text.upper() if mono else text, mono)[0]          # rows at the full width (300)
    finally:
        speech.SHOUT[0] = False
    if len(rows) > len(natural) + 1:                       # one extra row at full size is the canon's own wrap; more is a column
        return "TYPE stacked into a column: %d rows where the line takes %d" % (len(rows), len(natural))
    return None


def shout_fit(k, text, box):
    """Tomas 14 Dec ("netelpa HR i buble"): every row of a shout, each glyph box corner, inside the spikes' inner ring
    with 6 px to spare, at the series size, from the box as drawn. Returns a fault or None."""
    speech.SHOUT[0] = True
    try:
        rows, size, font, bw, bh = speech._metrics(k, text, False)
    finally:
        speech.SHOUT[0] = False
    if size != speech.SIZE[0] or len(rows) > 3:
        return "TYPE shout shrunk or %d rows" % len(rows)
    x0, y0, x1, y1 = box
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    rw, rh = (x1 - x0) / 2 * speech.SHOUT_IN - 6, (y1 - y0) / 2 * speech.SHOUT_IN - 6
    lead = size * 1.15
    top = y0 + (y1 - y0 - lead * len(rows)) / 2 + lead * 0.55
    c = k.c
    c.select_font_face(font, cairo.FONT_SLANT_NORMAL, speech._weight(font)); c.set_font_size(size)
    for i, row in enumerate(rows):
        e = c.text_extents(row)
        bx0 = cx - e.x_advance / 2 + e.x_bearing
        by = top + i * lead
        for px, py in ((bx0, by + e.y_bearing), (bx0 + e.width, by + e.y_bearing), (bx0, by + e.y_bearing + e.height),
                       (bx0 + e.width, by + e.y_bearing + e.height)):
            if ((px - cx) / rw) ** 2 + ((py - cy) / rh) ** 2 > 1.0:
                return "TYPE '%s' touches the shout's spikes" % row
    return None


HAND_R = 20          # a hand, room units at scale 1, outline included (measured: Don 0.60 draws a ~16 px-room hand)
HANDS = {}           # label -> [(room x, room y, kind)], set by the board from the rigs as drawn


def hands_scr(hands, cam):
    cx, cy, z = cam
    return [((x - cx) * z + W / 2, (y - cy) * z + H / 2, HAND_R * SC[kd] * z) for x, y, kd in hands]


def hand_fault(box, tip, hands):
    """Tomas 14 Dec ("Uzdengia ranka!"): no box and no tail over any hand in the frame, 6 px to spare."""
    x0, y0, x1, y1 = box
    for hx, hy, r in hands:
        dx = max(x0 - hx, 0, hx - x1); dy = max(y0 - hy, 0, hy - y1)
        if math.hypot(dx, dy) < r + 6:
            return "HAND covered by the box at (%d, %d)" % (hx, hy)
        if tip is not None:
            bx, by = min(max(tip[0], x0), x1), min(max(tip[1], y0), y1)       # the tail: box edge to tip
            vx, vy = tip[0] - bx, tip[1] - by
            L2 = vx * vx + vy * vy or 1.0
            t = max(0.0, min(1.0, ((hx - bx) * vx + (hy - by) * vy) / L2))
            if math.hypot(bx + t * vx - hx, by + t * vy - hy) < r + 4:
                return "HAND covered by the tail at (%d, %d)" % (hx, hy)
    return None


def box_ok(cam, speaker, present, text, mono, shout, hands=()):
    """The canon drawer's own placement for this camera, then the gate's geometric rules on it."""
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 8, 8)
    k = kit.Ctx(cairo.Context(s), 0)
    head = head_scr(speaker, cam)
    others = faces_in(cam, present, speaker)
    hs = hands_scr(hands, cam)
    avoid = keep_clear(cam)
    box, tip = speech.draw(k, text, head, mouth=mouth_of(speaker, head), above=scalp_of(speaker, head),
                           others=others + hs, avoid=avoid, mono=mono,
                           shout=shout)
    if hand_fault(box, tip, hs):
        return False
    x0, y0, x1, y1 = box
    if x0 < gate.SAFE[0] or y0 < gate.SAFE[1] or x1 > gate.SAFE[2] or y1 > gate.SAFE[3]:
        return False
    if gate._overlap(box, gate.RAIL):
        return False
    if any(gate._overlap(box, a) for a in avoid):
        return False
    if any(gate._over_face(box, f) for f in [head] + others):
        return False
    if full_type(k, text, box, mono, shout):
        return False
    d = gate._dist(tip, box)
    return gate.TAIL_MIN <= d <= gate.TAIL_MAX + 1


def solve(speaker, present, text, mono, shout, gifts, hands=()):
    """Tightest first (big characters), then the eye line nearest the target, then the centre nearest the speaker."""
    x, _ = S.MARK[speaker]
    _, hy = head_room(speaker)
    for z in (4.2, 3.9, 3.6, 3.3, 3.0, 2.8, 2.6, 2.4, 2.2, 2.0, 1.9, 1.85, 1.8, 1.78, 4.6, 5.0, 5.3, 5.6):
        target = 325.0 if z >= 3.5 else 375.0
        cy0 = min(hy + (480.0 - target) / z, 540 - 480.0 / z)
        best = None
        for dx in range(-160, 161, 4):
            for dy in (0, -10, 10, -20, 20, -30, 30, 40):    # +: the head higher, for a box above the rail
                cam = (x + dx, cy0 + dy, z)
                if not frame_ok(cam, speaker, present, gifts, hands):
                    continue
                if not box_ok(cam, speaker, present, text, mono, shout, hands):
                    continue
                score = abs(dy) * 2 + abs(dx) * 0.1
                if best is None or score < best[0]:
                    best = (score, cam)
        if best:
            return best[1]
    return None


def stand_in(c, n):
    """A stand-in whose head is where the rig's head is (HEADUP) and as big as the face the bubble avoids (FACE_R):
    the set sheet's stand-ins put the robot's head 34 units higher than the rig, and the box missed its screen."""
    x, feet = S.MARK[n]
    k = kind(n)
    hx, hy = head_room(n)
    r = FACE_R[k] * SC[k]
    col = S.COL[k]
    c.save()
    c.set_source_rgba(0.506, 0.455, 0.388, 0.35); c.save(); c.translate(x, feet); c.scale(S.HT[k] * 0.22, 5)
    c.arc(0, 0, 1, 0, 6.2832); c.restore(); c.fill()
    bw = S.HT[k] * 0.30
    c.rectangle(x - bw / 2, hy + r, bw, feet - hy - r)
    c.set_source_rgba(*col, 0.88); c.fill_preserve(); c.set_source_rgb(*kit.INK); c.set_line_width(1.6); c.stroke()
    c.arc(hx, hy, r, 0, 6.2832)
    c.set_source_rgba(0.98, 0.86, 0.72, 0.95) if k != "ROBOT" else c.set_source_rgba(0.12, 0.14, 0.22, 0.95)
    c.fill_preserve(); c.set_source_rgb(*kit.INK); c.stroke()
    c.select_font_face("Inter", 0, 1); c.set_font_size(max(7.0, S.HT[k] * 0.075)); e = c.text_extents(k)
    c.move_to(x - e.x_advance / 2, hy + r + 24); c.set_source_rgb(1, 1, 1) if k != "ROBOT" else c.set_source_rgb(*kit.INK)
    c.show_text(k)
    c.restore()


def draw_frame(lay, cam, speaker, present, text, mono, shout, gifts):
    back, desk = lay
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(s); k = kit.Ctx(c, 0)
    c.set_source_surface(back, 0, 0); c.paint()
    c.save(); S.cam(c, *cam); S.wall_dressing(k); c.restore()
    c.set_source_surface(desk, 0, 0); c.paint()
    c.save(); S.cam(c, *cam)
    if gifts:
        S.gifts(k)
    for n in sorted(set(present), key=lambda n: S.MARK[n][1]):
        stand_in(c, n)
    c.restore()
    s.flush()
    before = gate.snapshot(s)
    head = head_scr(speaker, cam)
    others = faces_in(cam, present, speaker)
    avoid = keep_clear(cam)
    box, tip = speech.draw(k, text, head, mouth=mouth_of(speaker, head), above=scalp_of(speaker, head), others=others,
                           avoid=avoid, mono=mono, shout=shout)
    s.flush()
    fill = speech.SHOUT_FILL if shout else (speech.TINT if mono else None)
    faults = gate.check(s, box, tip, [head] + others, before=before, avoid=avoid, fill=fill, above=scalp_of(speaker, head))
    ft = full_type(k, text, box, mono, shout)
    if ft:
        faults.append(ft)
    return s, faults


def main(d):
    picks, faults = [], []
    for lab, t, spk, text, present, mono, shout in LINES:
        gifts = present is L or lab == "L11"
        cam = solve(spk, present, text, mono, shout, gifts)
        if cam is None:
            faults.append((lab, text, "NO CAMERA: no frame holds this line beside the speaker"))
            continue
        picks.append((lab, t, spk, text, present, mono, shout, gifts, cam))
    lays = S.layers([p[-1] for p in picks]) if picks else []
    frames = []
    for p, lay in zip(picks, lays):
        lab, t, spk, text, present, mono, shout, gifts, cam = p
        f, fl = draw_frame(lay, cam, spk, present, text, mono, shout, gifts)
        faults += [(lab, text, x) for x in fl]
        frames.append((p, f))
    for lab, t, spk, text, present, mono, shout, gifts, cam in picks:
        print("%-4s %5s s  %-10s cam (%.0f, %.0f, %.2f)  %s" % (lab, t, spk, cam[0], cam[1], cam[2], text))
    if faults:
        for f in faults:
            print("FAULT", *f)
        print("faults: %d. NOTHING WRITTEN." % len(faults))
        sys.exit(1)
    os.makedirs(d, exist_ok=True)
    sheet(os.path.join(d, "ss14_set_sheet_v3.png"), frames)
    for (p, f) in frames:
        f.write_to_png(os.path.join(d, "ss14_v3_%s.png" % p[0]))
    print("faults: 0")


def sheet(out, frames):
    tw, th, pad, cols = 216, 384, 18, 6
    rows = math.ceil(len(frames) / cols)
    Wd = pad + cols * (tw + pad)
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, Wd, 120 + rows * (th + 56) + 60)
    c = cairo.Context(s)
    c.set_source_rgb(0.97, 0.96, 0.93); c.paint()
    c.select_font_face("Inter", 0, 1); c.set_font_size(22); c.set_source_rgb(*kit.INK)
    c.move_to(pad, 38); c.show_text("SECRET SANTA v14  ·  SET SHEET v3: ONE SHOT PER LINE")
    c.select_font_face("Inter", 0, 0); c.set_font_size(12.5)
    c.move_to(pad, 62); c.show_text("Every box drawn by speech.draw (series look) and read by speech_gate.check: 0 faults, or nothing is written. "
                                    "Stand-ins at set sheet v2's marks.")
    c.move_to(pad, 80); c.show_text("Two-shots without text stay as in v2 (reactions). Cards: L6 'Agent Santa. Licensed to gift.' (DON) in the glasses "
                                    "insert; L13 'You're welcome.' (HR) in the APPROVED insert.")
    c.move_to(pad, 98); c.show_text("Red: the platform overlays.")
    for i, (p, f) in enumerate(frames):
        lab, t, spk, text = p[:4]
        x = pad + (i % cols) * (tw + pad)
        y = 116 + (i // cols) * (th + 56)
        c.save(); c.translate(x, y); c.scale(tw / W, th / H); c.set_source_surface(f, 0, 0); c.paint(); S.dead_zones(c); c.restore()
        c.set_source_rgb(*kit.INK); c.set_line_width(1); c.rectangle(x, y, tw, th); c.stroke()
        c.select_font_face("Inter", 0, 1); c.set_font_size(11.5); c.move_to(x, y + th + 16)
        c.show_text("%s  %s s  %s" % (lab, t, WHO.get(spk, spk)))
        c.select_font_face("Inter", 0, 0); c.set_font_size(10); c.move_to(x, y + th + 31)
        c.show_text(text if len(text) < 38 else text[:36] + "…")
    s.write_to_png(out)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "../secret-santa")
