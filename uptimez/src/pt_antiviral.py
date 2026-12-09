"""RUSH's ANTI-VIRAL spray (Prompt Telephone loop, Tomas 9 Dec: "ant buteliuko ANTI-VIRAL", the prop, its hold and
the spray moment each on its own sheet first). One drawing at every size: the bottle upright in its own frame, the
fist's centre at the origin (the body runs up from the fist; the label sits ABOVE the fist so the fingers never
cover it), the pump head on top with its nozzle to `side`.

  antiviral(k, w, press=0.0, side=1)    the bottle; w = the fist's width (canon wrap_palm w)
  nozzle(w, press, side)                the nozzle tip in the bottle's frame
  mist(k, x, y, dx, dy, u, size)        the spray puff from (x, y) along (dx, dy), u 0..1 (out, then thinning)
  hold(k, cx, cy, w, ang, skin, side, press)   the canon fist (thumb toward the pump, v10c) round the bottle
"""
import math
import kit
import canon_hands

INK = (0.13, 0.11, 0.10)
BODY = (0.80, 0.94, 0.88)
LABEL = (1.0, 1.0, 1.0)
GREEN = (0.30, 0.68, 0.36)
RED = (0.86, 0.16, 0.14)
FONT = "Lilita One"


def _rrect(c, x, y, w, h, r):
    c.new_path()
    c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi)
    c.close_path()


def _fill_ink(c, col, lw):
    c.set_source_rgb(*col); c.fill_preserve()
    c.set_source_rgb(*INK); c.set_line_width(lw); c.stroke()


def _virus_no(c, x, y, r, lw):
    """The label's icon: a green virus (a ball with knobbed spikes) under a red NO ring and slash."""
    c.set_line_width(lw * 0.8); c.set_line_cap(1)
    for i in range(8):
        a = i * math.pi / 4 + 0.2
        c.move_to(x + math.cos(a) * r * 0.45, y + math.sin(a) * r * 0.45)
        c.line_to(x + math.cos(a) * r * 0.74, y + math.sin(a) * r * 0.74)
        c.set_source_rgb(*INK); c.stroke()
        c.arc(x + math.cos(a) * r * 0.76, y + math.sin(a) * r * 0.76, r * 0.10, 0, 2 * math.pi)
        _fill_ink(c, GREEN, lw * 0.6)
    c.arc(x, y, r * 0.46, 0, 2 * math.pi); _fill_ink(c, GREEN, lw * 0.8)
    c.set_source_rgb(*RED); c.set_line_width(r * 0.16)
    c.arc(x, y, r * 0.95, 0, 2 * math.pi); c.stroke()
    c.move_to(x - r * 0.67, y - r * 0.67); c.line_to(x + r * 0.67, y + r * 0.67); c.stroke()


def nozzle(w, press=0.0, side=1):
    bw = w * 1.15
    top = -w * 2.55
    head_y = top - w * 0.55 + press * w * 0.16
    return side * (bw * 0.22 + w * 0.62), head_y + w * 0.10


def antiviral(k, w, press=0.0, side=1):
    c = k.c
    lw = max(1.4, w * 0.055)
    bw = w * 1.15                                   # a bottle a little wider than the fist: the label reads
    top, bot = -w * 2.55, w * 0.62
    _rrect(c, -bw / 2, top, bw, bot - top, bw * 0.22); _fill_ink(c, BODY, lw)
    # the label, above the fist
    lt, lb = top + w * 0.22, -w * 0.62
    _rrect(c, -bw * 0.42, lt, bw * 0.84, lb - lt, bw * 0.08); _fill_ink(c, LABEL, lw * 0.8)
    _virus_no(c, 0, lt + w * 0.42, w * 0.30, lw)
    c.select_font_face(FONT)
    for i, word in enumerate(("ANTI-", "VIRAL")):
        size = bw * 0.30
        c.set_font_size(size)
        e = c.text_extents(word)
        sx = min(1.0, bw * 0.78 / e.x_advance)
        c.save(); c.translate(0, lt + w * 0.92 + i * size * 0.98); c.scale(sx, 1)
        c.move_to(-e.x_advance / 2, 0); c.set_source_rgb(*(RED if i else INK)); c.show_text(word); c.restore()
    # neck, collar, pump head with its nozzle to `side`
    _rrect(c, -bw * 0.20, top - w * 0.30, bw * 0.40, w * 0.34, w * 0.05); _fill_ink(c, (0.96, 0.96, 0.96), lw)
    hy = top - w * 0.55 + press * w * 0.16
    c.new_path()
    c.move_to(-side * bw * 0.26, hy); c.line_to(side * bw * 0.22, hy)
    c.line_to(side * (bw * 0.22 + w * 0.62), hy + w * 0.04); c.line_to(side * (bw * 0.22 + w * 0.62), hy + w * 0.18)
    c.line_to(side * bw * 0.22, hy + w * 0.26); c.line_to(-side * bw * 0.26, hy + w * 0.26); c.close_path()
    _fill_ink(c, (0.96, 0.96, 0.96), lw)
    c.set_line_width(lw * 0.8)


def mist(k, x, y, dx, dy, u, size, seed=7):
    """A cone of puffs out of the nozzle: out to full length by u 0.35, then thinning to nothing by u 1."""
    c = k.c
    n = math.hypot(dx, dy) or 1.0
    dx, dy = dx / n, dy / n
    px, py = -dy, dx
    reach = min(1.0, u / 0.35)
    fade = 1.0 - max(0.0, (u - 0.35) / 0.65)
    for i in range(14):
        t = ((i * 0.37 + seed * 0.11) % 1.0) * reach
        spread = (((i * 0.61) % 1.0) - 0.5) * 2 * t * size * 0.42
        r = size * (0.08 + 0.20 * t)
        cx, cy = x + dx * t * size + px * spread, y + dy * t * size + py * spread
        c.arc(cx, cy, r, 0, 2 * math.pi)
        c.set_source_rgba(0.82, 0.93, 1.0, 0.80 * fade)
        c.fill()
    for i in range(22):                              # droplets: small darker dots through the cloud (read at 270)
        t = ((i * 0.53 + seed * 0.07) % 1.0) * reach
        spread = (((i * 0.29 + 0.13) % 1.0) - 0.5) * 2 * t * size * 0.50
        c.arc(x + dx * t * size + px * spread, y + dy * t * size + py * spread, max(1.0, size * 0.018), 0, 2 * math.pi)
        c.set_source_rgba(0.40, 0.66, 0.84, 0.95 * fade); c.fill()


def hold(k, cx, cy, w, ang, skin, side, press=0.0, nozzle_side=1):
    """The canon fist round the bottle, the thumb toward the pump (hands_v6.wrap_palm with its axis turned and side
    swapped, as Pam's marker v10c). ang: the bottle's axis toward the pump."""
    c = k.c
    canon_hands.wrap_palm(c, cx, cy, w, ang + math.pi, skin, -side, "back")
    c.save(); c.translate(cx, cy); c.rotate(ang + math.pi / 2)
    antiviral(k, w, press, nozzle_side)
    c.restore()
    canon_hands.wrap_palm(c, cx, cy, w, ang + math.pi, skin, -side, "front")


def nozzle_world(cx, cy, w, ang, press=0.0, nozzle_side=1):
    nx, ny = nozzle(w, press, nozzle_side)
    r = ang + math.pi / 2
    return cx + nx * math.cos(r) - ny * math.sin(r), cy + nx * math.sin(r) + ny * math.cos(r)


def wrist_anchor(cx, cy, w, ang, side):
    """Where the forearm meets this hold's fist (the swapped wrap_palm's wrist end)."""
    import hands_v6
    return hands_v6.wrap_wrist_anchor(cx, cy, w, ang + math.pi, -side)
