"""One Star v32 stage 6, 4.4 (shot list: "robot rolls to robot_step: the paddle flips FOUND BY: HUMAN, its arrow at
Pam"): the robot rolls in from screen right to its mark, its screen-left claw lifts a paddle, the paddle flips from
its grey back to its face. The robot's claws are its own (robot_ps), the paddle is a code prop.

  layer(cam, t)  -> RGBA layer at 1080 x 1920 for the shot's time t (s)
  ROLL (0.0-0.5 s, eased, from 70 units right, leaning back as it brakes), LIFT (0.5-0.8), FLIP (0.8-1.1)"""
import math
import os32_gag as GG
import os32_set as O
import os32_stop3 as S
import pt_room as R
import kit

ROLL, LIFT, FLIP = (0.0, 0.5), (0.5, 0.8), (0.8, 1.1)
FROM = 70.0


def _u(t, a):
    return max(0.0, min(1.0, (t - a[0]) / (a[1] - a[0])))


def _ease(u):
    return 3 * u * u - 2 * u * u * u


def _paddle(c, k, x, y, s, flip, top):
    """the paddle on its stick, held at (x, y), its board above the robot's head (top: the head's top);
    flip 0 = back, 1 = face (scaled through 0)"""
    w, h = 128 * s, 70 * s
    bx, by = x - 0.45 * w, top - 10 * s - h / 2               # above its head, over toward Pam (clear of the rail)
    c.save()
    c.set_line_join(1); c.set_line_cap(1)
    c.set_source_rgb(0.42, 0.30, 0.20); c.set_line_width(5 * s)
    c.move_to(x, y + 6 * s); c.line_to(x, by + h / 2); c.stroke()
    sx = abs(math.cos(math.pi * flip))
    face = flip >= 0.5
    c.translate(bx, by); c.scale(max(sx, 0.04), 1.0)
    c.rectangle(-w / 2, -h / 2, w, h)
    c.set_source_rgb(*((1.0, 0.99, 0.95) if face else (0.62, 0.64, 0.68))); c.fill_preserve()
    c.set_source_rgb(0.13, 0.11, 0.12); c.set_line_width(3.2 * s); c.stroke()
    if face:
        kit.text(k, "FOUND BY:", 0, -h * 0.20, 15 * s, (0.13, 0.11, 0.12), bold=True)
        kit.text(k, "HUMAN", 8 * s, h * 0.24, 21 * s, (0.80, 0.16, 0.12), bold=True)
        c.set_source_rgb(0.80, 0.16, 0.12)                     # the arrow, at Pam (screen left)
        ax, ay = -w * 0.40, h * 0.16
        c.move_to(ax - 12 * s, ay); c.line_to(ax + 2 * s, ay - 10 * s); c.line_to(ax + 2 * s, ay + 10 * s)
        c.close_path(); c.fill()
    c.restore()


VISOR_ON = [True]   # opt-in (22 Dec, grill 5/5: the robot's first defeat): its smile freezes, thinks, admits, sags
VISOR = ((1.1, None), (1.5, "frozen"), (1.9, "dots"), (2.3, "HUMAN"), (99, "sad"))   # (until t, kind); None = its smile


def _visor(c, sx, sy, r, kind):
    import robot_ps as RP
    c.save()
    c.set_source_rgb(*RP.VISOR); c.arc(sx, sy, 0.86 * r, 0, 2 * math.pi); c.fill()
    c.set_source_rgb(*RP.CYAN); c.set_line_cap(1); c.set_line_width(0.08 * r)
    if kind in ("frozen", "sad"):
        for ex in (-0.28, 0.28):                                  # the eyes: round as its smile's, the same place
            c.arc(sx + ex * r, sy - 0.12 * r, 0.12 * r, 0, 2 * math.pi); c.fill()
        if kind == "frozen":                                      # the mouth stops: a flat line
            c.move_to(sx - 0.22 * r, sy + 0.26 * r); c.line_to(sx + 0.22 * r, sy + 0.26 * r); c.stroke()
        else:                                                     # the smile turned over
            c.arc_negative(sx, sy + 0.50 * r, 0.24 * r, -0.35, -math.pi + 0.35); c.stroke()
    elif kind == "dots":
        for dx in (-0.30, 0.0, 0.30):
            c.arc(sx + dx * r, sy + 0.02 * r, 0.09 * r, 0, 2 * math.pi); c.fill()
    elif kind == "HUMAN":
        c.select_font_face("Lilita One"); c.set_font_size(0.40 * r)
        e = c.text_extents("HUMAN"); c.move_to(sx - e.x_advance / 2 - e.x_bearing, sy + e.height / 2); c.show_text("HUMAN")
    c.restore()


def layer(cam, t):
    import robot_ps
    s_, c, k = GG._surf()
    c.save(); R.view(c, *cam)
    rx, rf, _ = O.MARKS["robot_step"]; rs = S._scale("robot_step")
    ur = _ease(_u(t, ROLL))
    x = rx + FROM * (1 - ur)
    tilt = 0.10 * math.sin(math.pi * _u(t, (0.35, 0.65)))     # it leans back as it brakes, then rights itself
    ul = _ease(_u(t, LIFT))
    arms = ((-8, 0), (8 + 27 * ul, 160 * ul))                 # the screen-right claw: away from the Client
    o = robot_ps.robot(k, x, rf, rs, arms=arms, tilt=tilt, look=(-1, 0))
    if VISOR_ON[0]:
        kind = next((kd for t1, kd in VISOR if t < t1), VISOR[-1][1])
        if kind:
            _visor(c, *o["screen"], 50 * rs, kind)
    if ul > 0:
        hx, hy = o["hands"][1]
        _paddle(c, k, hx, hy, rs, _u(t, FLIP), o["head"][1] - 50 * rs)
    S._log_head(c, "robot", o, rs)
    c.restore()
    return GG._img(s_)
