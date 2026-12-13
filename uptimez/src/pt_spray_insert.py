"""ANTI-VIRAL insert (Tomas 9 Dec, option 2 after the review "REDO, ne POLISH"): the press is shown in an INSERT with
the canon row tap_insert (hands_v10_insert v10, attempt 2: the pad on the thing, the hand's back, the forearm and a
cuffed stub out of the frame's edge). The one addition: the stub comes from the TOP edge, so the pad presses the
pump head DOWN (the row has bottom/left/right only) -- pending Tomas's approval as a row extension.

The bottle is the review's: short and wide, a real pump head with a visible nozzle hole, the label clear of the
icon; its body runs out of the bottom edge (his other hand holds it, off frame). The jet: a directed cone of fine
droplets out of the hole, then the cloud leaves the nozzle and thins (no soap circles).

  insert(k, phase)    phase 0..7: hover, on, down, jet, release, back, away, gone
"""
import math
import kit
import hands_v10_insert as hv

INK = (0.13, 0.11, 0.10)
BODY = (0.80, 0.94, 0.88)
WHITE = (0.97, 0.97, 0.97)
RED = (0.86, 0.16, 0.14)
GREEN = (0.30, 0.68, 0.36)
SKIN = kit.PEOPLE["RUSH"]["skin"]
CUFF = (0.93, 0.93, 0.95)                 # RUSH's white shirt
WALL = (0.90, 0.86, 0.78)


def tap_from_top(k, x, y, w, skin, cuff, arm=1, far=1100):
    """hands_v10_insert.tap_insert_v10 (attempt 2) with d = (0, 1): the same hand, forearm and cuff, from above."""
    d = (0.0, 1.0)
    hx, hy = hv.tap_hand_point(x, y, d, w, arm)
    c = k.c
    ex, ey = hx - d[0] * far, hy - d[1] * far
    for col, lw_ in ((INK, 0.58 * w + 2 * hv.LW), (skin, 0.58 * w)):
        c.set_source_rgb(*col); c.set_line_width(lw_); c.set_line_cap(0)
        c.move_to(hx - d[0] * 0.58 * w, hy - d[1] * 0.58 * w); c.line_to(ex, ey); c.stroke()
    cx0, cy0 = hx - d[0] * 0.9 * w, hy - d[1] * 0.9 * w
    for col, lw_ in ((INK, 0.90 * w + 2 * hv.LW), (cuff, 0.90 * w)):
        c.set_source_rgb(*col); c.set_line_width(lw_); c.set_line_cap(0)
        c.move_to(cx0, cy0); c.line_to(ex, ey); c.stroke()
    hv.tap_draw(k, hx, hy, w, skin, d, arm)


def _rr(c, x, y, w, h, r, col, lw=4.0):
    c.new_path()
    c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); c.close_path()
    c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(lw); c.stroke()


def _icon(c, x, y, r):
    c.set_line_cap(1)
    for i in range(8):
        a = i * math.pi / 4 + 0.2
        c.set_source_rgb(*INK); c.set_line_width(r * 0.10)
        c.move_to(x + math.cos(a) * r * 0.45, y + math.sin(a) * r * 0.45)
        c.line_to(x + math.cos(a) * r * 0.70, y + math.sin(a) * r * 0.70); c.stroke()
        c.arc(x + math.cos(a) * r * 0.74, y + math.sin(a) * r * 0.74, r * 0.10, 0, 2 * math.pi)
        c.set_source_rgb(*GREEN); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(r * 0.05); c.stroke()
    c.arc(x, y, r * 0.46, 0, 2 * math.pi); c.set_source_rgb(*GREEN); c.fill_preserve()
    c.set_source_rgb(*INK); c.set_line_width(r * 0.07); c.stroke()
    c.set_source_rgb(*RED); c.set_line_width(r * 0.16)
    c.arc(x, y, r * 0.95, 0, 2 * math.pi); c.stroke()
    c.move_to(x - r * 0.67, y - r * 0.67); c.line_to(x + r * 0.67, y + r * 0.67); c.stroke()


def bottle(k, cx, top, press):
    """Body top at `top`, centred on cx, 290 wide, running out of the frame's bottom. Returns (nozzle hole, head top)."""
    c = k.c
    bw = 290
    _rr(c, cx - bw / 2, top, bw, 900, 58, BODY)
    # label: the icon on the left, the words on the right (never over each other)
    lx, ly, lw_, lh = cx - bw * 0.42, top + 70, bw * 0.84, 210
    _rr(c, lx, ly, lw_, lh, 16, (1, 1, 1), 3)
    _icon(c, lx + 62, ly + lh / 2, 52)
    c.select_font_face("Lilita One")
    for i, (word, col) in enumerate((("ANTI-", INK), ("VIRAL", RED))):
        c.set_font_size(66)
        e = c.text_extents(word)
        sx = min(1.0, (lw_ - 140) / e.x_advance)
        c.save(); c.translate(lx + 128, ly + 92 + i * 70); c.scale(sx, 1)
        c.move_to(0, 0); c.set_source_rgb(*col); c.show_text(word); c.restore()
    # collar and stem
    _rr(c, cx - 62, top - 44, 124, 50, 10, WHITE)
    dn = press * 26
    c.set_source_rgb(*WHITE); c.rectangle(cx - 16, top - 90 + dn, 32, 52 - dn); c.fill_preserve()
    c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
    # the pump head: a flat top to press, a spout forward with its hole
    hy = top - 150 + dn
    c.new_path()
    c.move_to(cx - 70, hy); c.line_to(cx + 60, hy); c.line_to(cx + 175, hy + 20); c.line_to(cx + 175, hy + 52)
    c.line_to(cx + 60, hy + 62); c.line_to(cx - 70, hy + 62); c.close_path()
    c.set_source_rgb(*WHITE); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
    c.move_to(cx - 60, hy + 14); c.line_to(cx + 50, hy + 14); c.set_source_rgba(0, 0, 0, 0.15); c.set_line_width(3); c.stroke()
    hole = (cx + 175, hy + 36)
    c.arc(hole[0] - 3, hole[1], 7, 0, 2 * math.pi); c.set_source_rgb(*INK); c.fill()
    return hole, (cx - 5, hy)


def jet(c, x, y, age, attached, L):
    """Fine droplets along +x: a narrow cone while attached; then it leaves the hole, spreads and thins."""
    lead = L * min(1.0, age / 0.35)
    tail = 0.0 if attached else L * (age - 0.35) / 0.65 * 0.9
    fade = 1.0 if age < 0.75 else max(0.0, 1.0 - (age - 0.75) / 0.25)
    if fade <= 0:
        return
    if attached:
        c.new_path(); c.move_to(x, y)
        c.line_to(x + lead, y - lead * 0.15); c.line_to(x + lead, y + lead * 0.15); c.close_path()
        c.set_source_rgba(0.80, 0.92, 1.0, 0.7 * fade); c.fill()
    for i in range(90):
        t = tail + (lead - tail) * ((i * 0.618) % 1.0)
        spread = ((((i * 0.371) % 1.0) - 0.5) * 2) ** 3 * (8 + t * 0.22)
        r = 2.2 + 2.4 * ((i * 0.53) % 1.0)
        c.arc(x + t, y + spread, r, 0, 2 * math.pi)
        c.set_source_rgba(0.28, 0.56, 0.82, 0.95 * fade); c.fill()


PHASES = ["01 hover", "02 pad on", "03 head down", "04 jet", "05 release", "06 head back", "07 away", "08 gone"]


def insert(k, phase):
    """The whole 540 x 960 insert at a phase (0..7)."""
    c = k.c
    c.set_source_rgb(*WALL); c.rectangle(0, 0, 540, 960); c.fill()
    p = int(phase)
    press = {2: 1.0, 3: 1.0, 4: 0.5}.get(p, 0.0)
    lift = {0: 70, 6: 50, 7: 80}.get(p, 0)
    hole, head_top = bottle(k, 200, 560, press)
    tap_from_top(k, head_top[0], head_top[1] - lift, 130, SKIN, CUFF, arm=1)
    js = {3: (0.35, True), 4: (0.55, False), 5: (0.70, False), 6: (0.85, False), 7: (1.0, False)}.get(p)
    if js:
        jet(c, hole[0] + 4, hole[1], js[0], js[1], 540 - hole[0])
