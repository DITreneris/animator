"""One Star v32 stage 6 (review 3, Tomas 22 Dec 12:03 "negriaunam, tobulinam"): after the gag the robot keeps the
phone. In 1.4 and 1.4b-b it stands as at the gag's last drawing (os32_gag.END): the claw up with Don's phone, the
1/5 on its visor; while it speaks (the V.O. "Reply drafted. Human approval required.") the 1/5 pulses with the words.
Opt-in: os32_strips passes `robot=` to its stills; the board and the gag are untouched.

  layer(cam, pulse=0.0)   -> RGBA layer at 1080 x 1920 (pulse 0..1: the 1/5's swell, 1 = +8 %, about the visor centre)"""
import math
import os32_gag as GG
import os32_set as O
import os32_stop3 as S
import pt_room as R
import kit

PULSE = 0.08
TALK = [0, 1, 0.5, 1, 0.2, 0.8, 1, 0.4]          # the swell per 1/10 s while it speaks (no two drawings alike in a row)


def layer(cam, pulse=0.0):
    import robot_ps
    s, c, k = GG._surf()
    c.save(); R.view(c, *cam)
    rx, rf, _ = O.MARKS["robot"]; rs = S._scale("robot")
    o = robot_ps.robot(k, rx, rf, rs, arms=((-35, -160), (8, 0)))     # the gag's last pose (up = 1)
    sx, sy = o["screen"]; r = 50 * rs
    c.set_source_rgb(0.06, 0.08, 0.12); c.arc(sx, sy, 0.84 * r, 0, 2 * math.pi); c.fill()
    z = 1.0 + PULSE * pulse
    c.save(); c.arc(sx, sy, 0.84 * r, 0, 2 * math.pi); c.clip()
    c.translate(sx, sy); c.scale(z, z); c.translate(-sx, -sy)
    GG._star(c, sx - 0.38 * r, sy - 0.02 * r, 0.50 * r, (1.0, 0.78, 0.0))
    kit.text(k, "1/5", sx + 0.30 * r, sy + 0.05 * r, 0.64 * r, (1.0, 1.0, 1.0), bold=True)
    c.restore()
    x, y = GG.geo()["claw"]
    GG.B.phone(c, x, y, 0.15, h=26)
    S._log_head(c, "robot", o, rs)
    c.restore()
    return GG._img(s)
