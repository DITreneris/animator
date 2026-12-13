"""ANTI-VIRAL: three spray holds for the canon test (Tomas 9 Dec, after the review "REDO, ne POLISH": a hand that
works the prop, the pump pressed by a finger, a directed jet). Canon section 0: a gesture with meaning goes as three
black silhouettes at 270 px to two cold viewers before it enters a shot. Every hand here is an existing canon shape
(hands_ps after canon_hands.setup()); no new hand is drawn.

  A finger pump  two hands: the left wrap_palm round the body, the right `point_t` pressing the head from above
  B trigger      one hand: `point` as a pistol grip, the fist round the neck, the index forward on the trigger
  C aerosol      one hand: `thumb`, the can through the fist, the thumb on the button

Phases (the review's table): 0 hold, 1 finger on, 2 head down, 3 jet out, 4 release, 5 head back, 6 droplets away,
7 gone. phase_state(p) gives press (0..1) and the jet's (age, attached).
"""
import math
import cairo
import kit
import canon_hands
import hands_ps as hp

INK = (0.13, 0.11, 0.10)
BODY = (0.80, 0.94, 0.88)
WHITE = (0.97, 0.97, 0.97)
RED = (0.86, 0.16, 0.14)
GREEN = (0.30, 0.68, 0.36)
SKIN = (0.62, 0.42, 0.26)
SLEEVE = (0.93, 0.93, 0.95)


def _poly(c, pts, col, lw):
    c.new_path(); c.move_to(*pts[0])
    for p in pts[1:]:
        c.line_to(*p)
    c.close_path(); c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(lw); c.stroke()


def _rr(c, x, y, w, h, r, col, lw):
    c.new_path()
    c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); c.close_path()
    c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(lw); c.stroke()


def _label(c, x, y, w, h, lw):
    """The label: ANTI- / VIRAL in two lines, the virus icon beside, never over the words (review: 'persidengia')."""
    _rr(c, x, y, w, h, min(w, h) * 0.08, (1, 1, 1), lw * 0.7)
    c.select_font_face("Lilita One")
    size = h * 0.34
    for i, (word, col) in enumerate((("ANTI-", INK), ("VIRAL", RED))):
        c.set_font_size(size)
        e = c.text_extents(word)
        sx = min(1.0, (w * 0.92) / e.x_advance)
        c.save(); c.translate(x + w / 2, y + h * 0.42 + i * size * 1.02); c.scale(sx, 1)
        c.move_to(-e.x_advance / 2, 0); c.set_source_rgb(*col); c.show_text(word); c.restore()


def _sleeve(c, x0, y0, x1, y1, w):
    """A forearm out of the hand's wrist: skin a short way, then the shirt sleeve to the frame (its owner implied)."""
    n = math.hypot(x1 - x0, y1 - y0) or 1.0
    d = ((x1 - x0) / n, (y1 - y0) / n)
    for col, lw_ in ((INK, w * 0.62), (SKIN, w * 0.50)):
        c.set_source_rgb(*col); c.set_line_width(lw_); c.set_line_cap(0)
        c.move_to(x0, y0); c.line_to(x0 + d[0] * w * 0.9, y0 + d[1] * w * 0.9); c.stroke()
    for col, lw_ in ((INK, w * 0.80), (SLEEVE, w * 0.68)):
        c.set_source_rgb(*col); c.set_line_width(lw_); c.set_line_cap(0)
        c.move_to(x0 + d[0] * w * 0.8, y0 + d[1] * w * 0.8); c.line_to(x1, y1); c.stroke()


def phase_state(p):
    """p 0..7 (may be fractional). press: the head's travel; jet: (age 0..1 or None, attached?)."""
    press = {0: 0.0, 1: 0.0, 2: 1.0, 3: 1.0, 4: 0.5, 5: 0.0, 6: 0.0, 7: 0.0}[int(min(7, max(0, p)))]
    jet = {0: None, 1: None, 2: None, 3: (0.35, True), 4: (0.55, False), 5: (0.70, False), 6: (0.85, False),
           7: (1.0, False)}[int(min(7, max(0, p)))]
    return press, jet


def hover(p):
    """the finger off the pump before it goes on (phase 0) and after it lets go (phases 6-7)"""
    return 1.0 if int(p) in (0, 6, 7) else 0.0


def jet(c, x, y, dx, dy, age, attached, L, lw=2.0):
    """A directed jet of fine droplets: a narrow cone from the nozzle while attached; then a cloud that leaves the
    nozzle and keeps going, spreading and fading (review: no soap circles, a direction, it drifts away)."""
    n = math.hypot(dx, dy) or 1.0
    dx, dy = dx / n, dy / n
    px, py = -dy, dx
    lead = L * min(1.0, age / 0.35)
    tail = 0.0 if attached else L * (age - 0.35) / 0.65 * 0.9
    fade = 1.0 if age < 0.75 else max(0.0, 1.0 - (age - 0.75) / 0.25)
    if fade <= 0:
        return
    if attached:                                                     # the cone itself, pale, outlined thinly
        c.new_path(); c.move_to(x, y)
        c.line_to(x + dx * lead + px * lead * 0.16, y + dy * lead + py * lead * 0.16)
        c.line_to(x + dx * lead - px * lead * 0.16, y + dy * lead - py * lead * 0.16); c.close_path()
        c.set_source_rgba(0.80, 0.92, 1.0, 0.75 * fade); c.fill()
    for i in range(46):                                              # droplets: many small dots, denser at the axis
        t = tail + (lead - tail) * (((i * 0.618) % 1.0))
        spread = ((((i * 0.371) % 1.0) - 0.5) * 2) ** 3 * (0.06 * L + t * 0.20)
        r = max(1.0, lw * (0.8 + 0.9 * ((i * 0.53) % 1.0)))
        c.arc(x + dx * t + px * spread, y + dy * t + py * spread, r, 0, 2 * math.pi)
        c.set_source_rgba(0.30, 0.58, 0.82, 0.95 * fade); c.fill()


# ---------------------------------------------------------------- A: finger pump, two hands
def variant_a(k, x, y, w, press, jet_state, face_x, hov=0.0):
    c = k.c
    lw = max(1.6, w * 0.05)
    bw, bh = w * 1.05, w * 2.0                                       # a short, wide bottle (review: not long and thin)
    top = y - bh
    import hands_v6
    gy = y - bh * 0.30                                               # the left hand round the body, below the label
    ax, ay = hands_v6.wrap_wrist_anchor(x, gy, w, -math.pi / 2, 1)
    _sleeve(c, ax, ay, ax + w * 1.6, ay + w * 2.0, w)
    canon_hands.wrap_palm(c, x, gy, w, -math.pi / 2, SKIN, 1, "back")
    _rr(c, x - bw / 2, top, bw, bh, bw * 0.18, BODY, lw)
    _label(c, x - bw * 0.40, top + bh * 0.10, bw * 0.80, bh * 0.34, lw)
    neck_h = w * 0.22
    _rr(c, x - bw * 0.16, top - neck_h, bw * 0.32, neck_h + 2, 2, WHITE, lw)
    dn = press * w * 0.14
    hy = top - neck_h - w * 0.30 + dn
    _poly(c, [(x - bw * 0.24, hy), (x + bw * 0.24, hy), (x + bw * 0.24 + w * 0.42, hy + w * 0.06),
              (x + bw * 0.24 + w * 0.42, hy + w * 0.20), (x + bw * 0.24, hy + w * 0.30), (x - bw * 0.24, hy + w * 0.30)],
          WHITE, lw)
    c.set_source_rgb(*INK); c.arc(x + bw * 0.24 + w * 0.42, hy + w * 0.13, w * 0.035, 0, 2 * math.pi); c.fill()
    canon_hands.wrap_palm(c, x, gy, w, -math.pi / 2, SKIN, 1, "front")                    # the left hand on the body
    # the right index from above on the head (point_t; its tip lands on the head's top)
    tip = (x, hy - 1.0 - hov * w * 0.45)
    hx, hy_ = tip[0] - 0.2 * w, tip[1] - 1.5 * w
    _sleeve(c, hx, hy_ - w * 0.2, hx - w * 1.6, hy_ - w * 2.6, w)
    hp.draw(k, "point_t", hx, hy_, w, SKIN, (0, 1), 1)
    nz = (x + bw * 0.24 + w * 0.44, hy + w * 0.13)
    if jet_state:
        jet(c, nz[0], nz[1], face_x - nz[0], -w * 0.05, jet_state[0], jet_state[1], face_x - nz[0], lw)
    return nz


# ---------------------------------------------------------------- B: trigger spray, a pistol grip
def variant_b(k, x, y, w, press, jet_state, face_x, hov=0.0):
    """(x, y) = the hand point of `point` with d = (1, 0): the fist round the neck, the index forward on the trigger."""
    c = k.c
    lw = max(1.6, w * 0.05)
    fx = x + 0.25 * w                                                # the fist's centre
    bw, bh = w * 1.15, w * 2.1
    _rr(c, fx - bw / 2, y + w * 0.42, bw, bh, bw * 0.18, BODY, lw)  # the bottle below the fist
    _label(c, fx - bw * 0.40, y + w * 0.42 + bh * 0.22, bw * 0.80, bh * 0.36, lw)
    _rr(c, fx - w * 0.26, y - w * 0.30, w * 0.52, w * 0.80, w * 0.08, WHITE, lw)   # the neck through the fist
    head_y = y - w * 0.95
    _poly(c, [(fx - w * 0.45, head_y), (x + 1.25 * w, head_y + w * 0.04), (x + 1.55 * w, head_y + w * 0.14),
              (x + 1.55 * w, head_y + w * 0.36), (x + 1.25 * w, head_y + w * 0.44), (fx + w * 0.30, head_y + w * 0.50),
              (fx + w * 0.30, head_y + w * 0.66), (fx - w * 0.45, head_y + w * 0.66)], WHITE, lw)
    tx = x + 1.02 * w - press * w * 0.16                             # the trigger, pulled back by the index
    _poly(c, [(tx - w * 0.10, head_y + w * 0.44), (tx + w * 0.12, head_y + w * 0.44), (tx + w * 0.06, y - w * 0.02),
              (tx - w * 0.06, y - w * 0.02)], WHITE, lw)
    _sleeve(c, x - w * 0.2 - hov * w * 0.35, y, x - w * 3.0, y + w * 1.0, w)
    hp.draw(k, "point", x - press * w * 0.10 - hov * w * 0.35, y + w * 0.05, w, SKIN, (1, 0), 1)
    nz = (x + 1.57 * w, head_y + w * 0.25)
    c.set_source_rgb(*INK); c.arc(nz[0], nz[1], w * 0.04, 0, 2 * math.pi); c.fill()
    if jet_state:
        jet(c, nz[0], nz[1], face_x - nz[0], 0, jet_state[0], jet_state[1], face_x - nz[0], lw)
    return nz


# ---------------------------------------------------------------- C: aerosol, the thumb on the button
def variant_c(k, x, y, w, press, jet_state, face_x, hov=0.0):
    """(x, y) = the hand point of `thumb` (screen-aligned): the can through the fist, the thumb on its button."""
    c = k.c
    lw = max(1.6, w * 0.05)
    cx = x + 0.25 * w
    cw, ch = w * 0.95, w * 2.4
    top = y - w * 0.95 + press * w * 0.10
    _rr(c, cx - cw / 2, top, cw, ch, cw * 0.12, BODY, lw)
    _label(c, cx - cw * 0.42, top + ch * 0.48, cw * 0.84, ch * 0.30, lw)
    _rr(c, cx - cw * 0.30, top - w * 0.16, cw * 0.60, w * 0.18, w * 0.06, WHITE, lw)     # the shoulder cap
    _rr(c, cx + cw * 0.02, top - w * 0.30, cw * 0.28, w * 0.16, w * 0.04, WHITE, lw)     # the button
    _sleeve(c, x - w * 0.05, y + w * 0.85, x - w * 1.8, y + w * 3.2, w)
    hp.draw(k, "thumb", x, y + press * w * 0.10 + hov * w * 0.25, w, SKIN, (1, 0), 1)
    nz = (cx + cw * 0.32, top - w * 0.22)
    if jet_state:
        jet(c, nz[0], nz[1], face_x - nz[0], -w * 0.1, jet_state[0], jet_state[1], face_x - nz[0], lw)
    return nz
