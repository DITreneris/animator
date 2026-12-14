"""Raises for Everyone v5, the opening's wide (Tomas 13 Dec, "b" after the outside review: "the first 3 seconds show
nearly one Don pose; v4 had the establishing wide"): joke A runs to A_CUT, then the whole party in the v5 room until
2.6 (v4's s1/s2 boundary). No bubble: O4 stands, his line is on the note. The same world as A (Don on his mark with
the caught leg, the turkey with one leg, the form and its note), seen through v4's wide camera (tg_sb.CAM1B), with
Sofía, Pam and the robot on their marks. Nothing of tg_sb is edited: A.draw is called with sb.room wrapped."""
import tg_sb as sb
import tg_set as ts
import robot_tg as rt
import tg_a5 as A

A_CUT = 1.6                                   # A1: after the bite and the chew (1.10-1.45), the cut
CAM = (404.0, 548.0, 0.75)                    # v4's wide (CAM1B 446, 528, 1.04) cut Sofía at the left edge, the canon
#                                               screen and logo at the frame (G3) and put the robot's face in the right
#                                               rail: wider, every sign whole, the robot's face at x ~452 (rail x > 470)


def lips_on(t):
    """Don's line (1.50-3.46, sound_tg_v5) on his lips, tg_animatic's way: dt.don wrapped until the caller puts it
    back. Returns (don_tg, the original don)."""
    import don_tg as dt
    import tg_animatic as an
    import iwry_mouths as im
    don0 = dt.don

    def don(k_, *a, **kw):
        out = don0(k_, *a, **kw)
        an.CUR[0] = t
        code = an.code("DON")
        if code:
            im.don_mouth(k_, out["head"], code)
        return out
    dt.don = don
    return dt, don0


def wide(k, t, tl):
    """t: film time (A's clock goes on, so Don's held pose and his face continue across the cut)."""
    room0 = sb.room

    def room(k_, t_):
        room0(k_, t_)
        sb.sofia(k_, t_, face="neutral", look=(0.9, 0))
        sb.pam(k_, face="neutral", look=(0.9, 0))
        rt.robot(k_, sb.X["robot"], ts.FEET_BACK, 1.0, "stand", "eager", seed=97)
    sb.room = room
    dt, don0 = lips_on(t)
    c = k.c
    c.save(); ts.with_cam(c, CAM)
    try:
        A.draw(k, t)
    finally:
        c.restore()
        sb.room = room0
        dt.don = don0
