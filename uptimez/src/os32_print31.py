"""One Star v32 3.1p (grill 22 Dec 13:5x, "Skeliam 3.1"): the robot prints the plan while it speaks. Don and the robot
in the DON camera; its visor reads PRINT, the printout (os32_printout.band, the AI plan's one look) runs out of its
chest, down to the floor and along it to screen left (the door), its rolled end (os32_printout.roll_end) turning ahead
of it; when the line ends the visor shows a green tick. 3.1b then has the roll arrive at the door.

  layer(cam, t) -> RGBA layer at 1080 x 1920 (the robot, its visor and the paper), t: seconds into 3.1p"""
import math
import os32_gag as GG
import os32_set as O
import os32_stop3 as S
import pt_room as R

PRINT = (0.3, 2.3)          # the paper runs out
TICK = 2.3                  # the tick on its visor
RUN = 75.0                  # world units of paper on the floor at the end


def _u(t, a):
    return max(0.0, min(1.0, (t - a[0]) / (a[1] - a[0])))


def layer(cam, t):
    import robot_ps
    import os32_printout as PO
    s_, c, k = GG._surf()
    c.save(); R.view(c, *cam)
    rx, rf, _ = O.MARKS["robot"]; rs = S._scale("robot")
    o = robot_ps.robot(k, rx, rf, rs)
    sx, sy = o["screen"]; r = 50 * rs
    u = _u(t, PRINT)
    if t >= PRINT[0]:                                       # the visor
        c.set_source_rgb(*robot_ps.VISOR); c.arc(sx, sy, 0.86 * r, 0, 2 * math.pi); c.fill()
        if t < TICK:
            c.set_source_rgb(*robot_ps.CYAN); c.select_font_face("Lilita One"); c.set_font_size(0.36 * r)
            e = c.text_extents("PRINT"); c.move_to(sx - e.x_advance / 2, sy + 0.12 * r); c.show_text("PRINT")
        else:
            c.set_source_rgb(0.25, 0.85, 0.40); c.set_line_width(0.14 * r); c.set_line_cap(1); c.set_line_join(1)
            c.move_to(sx - 0.34 * r, sy + 0.02 * r); c.line_to(sx - 0.08 * r, sy + 0.28 * r); c.line_to(sx + 0.38 * r, sy - 0.26 * r)
            c.stroke()
    if u > 0:                                               # the paper: out of its chest, down, along the floor
        L = RUN * (1 - (1 - u) ** 1.6)
        slot = (rx - 4 * rs / 0.386, rf - 42 * rs / 0.386)
        foot = (rx - 14, rf - 1.5)
        pts = [slot, (slot[0] - 2, slot[1] + 10), (foot[0] + 4, foot[1] - 4), foot]
        tip = foot[0] - L
        n = max(1, int(L / 3))
        pts += [(foot[0] - L * (i + 1) / n, foot[1]) for i in range(n)]
        PO.band(c, pts, 7.0)
        PO.roll_end(c, tip - 4.0, rf - 4.5, 4.5, turn=-L / 4.5)
    S._log_head(c, "robot", o, rs)
    c.restore()
    return GG._img(s_)
