"""Row `cuffed_wrist` (Tomas 11 Dec: "tvarkom"; silhouette test docs/hands-cuffed-wrist-test-v1.md: the cuff across the
wrist right behind the hand, 2/2 best with `fist`; a cuff off the wrist loses the hand, 2/2 worst).

v2 (11 Dec, after the review of cuffed_wrist_rigs_v1, Tomas: "taip"): the cuff is a RING round the wrist, not a plate:
a foreshortened ellipse whose back half (behind the arm) shows past the arm's edges and whose front half crosses over it;
about 0.95 w tall (v1: 1.25 w, "a vertical gold plate"); it sits at the wrist's mouth (0.10 w behind the hand point) so
no bare wrist shows between it and the fist ("two wrists"). It turns with the forearm. The chain has a fixed number of
links of a fixed size: it sags at rest and is straight only when the wrists are its length apart; the loops on both cuffs
turn toward the pull.

A cuff is worn, not held: the rig draws its own arm and hand (`fist` when the chain pulls, `quiet` at rest), and the
cuff is drawn round that wrist in two passes, a sandwich:
  part="back"    before the rig: the ring's far half
  part="front"   after the rig: the ring's near half, keyhole, hinge, and the loop the chain hangs from (when the
                 pull turns the loop to the hand's side, it is drawn in the back pass, under the hand)
Both take the hand point and direction the rig's hand was drawn with (hands_ps.hand's (hx, hy) and d).

  canon_hands.cuffed_wrist(k, hx, hy, w, d, part, toward, pull)  -> the loop's centre
  hands_cuff.chain(k, a, b, links, link)                          -> fixed links from loop a to loop b

Colours are Mandatory Fun's toy cuffs (props_mf.TOY_YELLOW), flat, no shine."""
import math

import hands_ps as hp

INK, LW = hp.INK, hp.LW
YELLOW = (1.00, 0.84, 0.08)
YELLOW_DARK = (0.80, 0.58, 0.02)
AT = -0.10                                       # the ring's centre along the forearm from the hand point (x w)
RX, RY, T = 0.17, 0.40, 0.17                     # the ring: half depth (foreshortened), half height, band thickness (x w)
                                                 # (T 0.13 -> 0.17, links x1.3, 11 Dec: thin at 270 px, 2/2)


def wrist_point(hx, hy, w, d):
    m = math.hypot(*d) or 1.0
    return hx + d[0] / m * AT * w, hy + d[1] / m * AT * w


def _band(c, w, a0, a1, col):
    c.new_path()
    c.save(); c.scale(RX * w, RY * w); c.arc(0, 0, 1, a0, a1); c.restore()
    c.set_line_cap(1)
    c.set_source_rgb(*INK); c.set_line_width(T * w + 2 * LW); c.stroke_preserve()
    c.set_source_rgb(*col); c.set_line_width(T * w); c.stroke()
    c.set_line_cap(0)


def _loop_angle(a, toward, wx, wy, pull):
    """The ring angle (local) whose point faces the pull: toward the other wrist, mixed with down by 1 - pull."""
    tx, ty = toward[0] - wx, toward[1] - wy
    m = math.hypot(tx, ty) or 1.0
    vx, vy = (1 - pull) * 0.0 + pull * tx / m, (1 - pull) * 1.0 + pull * ty / m
    lx = vx * math.cos(-a) - vy * math.sin(-a)                   # into the ring's frame
    ly = vx * math.sin(-a) + vy * math.cos(-a)
    return math.atan2(ly / RY, lx / RX)


def cuffed_wrist(k, hx, hy, w, d, part="front", toward=None, pull=0.0):
    """toward: the other cuff's wrist (user space); pull 0 (hangs) .. 1 (taut). Returns the loop's centre."""
    c = k.c
    wx, wy = wrist_point(hx, hy, w, d)
    a = math.atan2(d[1], d[0])
    th = _loop_angle(a, toward or (wx, wy + 1), wx, wy, pull)
    c.save(); c.translate(wx, wy); c.rotate(a)
    if part == "back":                                              # the far half: toward the hand, behind the arm
        _band(c, w, -math.pi / 2, math.pi / 2, YELLOW_DARK)
    else:
        _band(c, w, math.pi / 2, 1.5 * math.pi, YELLOW)              # the near half, over the arm
        c.new_path(); c.arc(-RX * w, 0, 0.05 * w, 0, 2 * math.pi); c.set_source_rgb(*INK); c.fill()   # keyhole
        hy_ = -RY * w if math.sin(th) > 0 else RY * w                                                 # hinge, far end
        c.new_path(); c.arc(-0.02 * w, hy_, 0.09 * w, 0, 2 * math.pi)
        c.set_source_rgb(*YELLOW_DARK); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(1.2); c.stroke()
    px, py = RX * w * math.cos(th), RY * w * math.sin(th)          # the loop, just outside the ring at angle th
    r = 0.15 * w
    m = math.hypot(px / (RX * w) ** 2, py / (RY * w) ** 2) or 1.0
    nx, ny = px / (RX * w) ** 2 / m, py / (RY * w) ** 2 / m
    lx, ly = px + nx * (T * w / 2 + r), py + ny * (T * w / 2 + r)
    behind = math.cos(th) > 0.35                                    # the loop on the hand's side goes under the hand
    if (part == "back") == behind:
        c.new_path(); c.arc(lx, ly, r, 0, 2 * math.pi)
        c.set_source_rgb(*INK); c.set_line_width(0.13 * w + 2); c.stroke_preserve()
        c.set_source_rgb(*YELLOW); c.set_line_width(0.13 * w); c.stroke()
    ux, uy = c.user_to_device(lx, ly)
    c.restore()
    return c.device_to_user(ux, uy)


def _sag_for(span, length):
    """The sag (a parabola's depth) whose arc over `span` is `length`; 0 when the chain is taut."""
    if length <= span:
        return 0.0
    lo, hi = 0.0, length
    for _ in range(40):
        mid = (lo + hi) / 2
        n, s = 40, 0.0
        for i in range(n):
            t0, t1 = i / n, (i + 1) / n
            y0, y1 = 4 * mid * t0 * (1 - t0), 4 * mid * t1 * (1 - t1)
            s += math.hypot(span / n, y1 - y0)
        lo, hi = (mid, hi) if s < length else (lo, mid)
    return (lo + hi) / 2


def chain(k, a, b, links=10, link=10.0):
    """Fixed links of a fixed size from loop a to loop b. Shorter span: the chain sags (gravity down the screen);
    span equal to its length: straight. A span longer than the chain is the caller's error (the rigs must not be
    further apart than the chain): it is drawn straight, links not stretched, and reported."""
    c = k.c
    length = links * link
    span = math.hypot(b[0] - a[0], b[1] - a[1])
    sag = _sag_for(span, length)
    n = 200
    pts = []
    for i in range(n + 1):
        t = i / n
        pts.append((a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t + 4 * sag * t * (1 - t)))
    cum = [0.0]
    for i in range(n):
        cum.append(cum[-1] + math.hypot(pts[i + 1][0] - pts[i][0], pts[i + 1][1] - pts[i][1]))
    total = cum[-1]

    def at(s):
        s = min(max(s, 0.0), total)
        j = next((j for j in range(1, n + 1) if cum[j] >= s), n)
        f = (s - cum[j - 1]) / ((cum[j] - cum[j - 1]) or 1.0)
        x = pts[j - 1][0] + (pts[j][0] - pts[j - 1][0]) * f
        y = pts[j - 1][1] + (pts[j][1] - pts[j - 1][1]) * f
        return x, y, math.atan2(pts[j][1] - pts[j - 1][1], pts[j][0] - pts[j - 1][0])
    step = min(link, total / links)
    for i in range(links):
        x, y, ang = at((i + 0.5) * step + (total - step * links) / 2)
        c.save(); c.translate(x, y); c.rotate(ang)
        c.new_path()
        if i % 2 == 0:                                              # a link seen flat: an open ring
            c.save(); c.scale(link * 0.62, link * 0.36); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
            c.set_source_rgb(*INK); c.set_line_width(link * 0.29 + 2); c.stroke_preserve()
            c.set_source_rgb(*YELLOW); c.set_line_width(link * 0.29); c.stroke()
        else:                                                       # the next link, side on: a bar
            c.rectangle(-link * 0.55, -link * 0.13, link * 1.10, link * 0.26)
            c.set_source_rgb(*YELLOW_DARK); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(1.2); c.stroke()
        c.restore()
    return {"span": span, "length": length, "sag": sag, "over": max(0.0, span - length)}
