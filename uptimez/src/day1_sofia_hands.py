"""Day One v4: Sofía's hands are the canon's (Tomas 9 Dec: "tobulinam", the hand-job table of that day).
sofia_v4 with NO_BALL (the Noir 2 v44 way): her rig draws the arms and leaves the wrists bare; this draws the canon
hand of the job at each wrist, along the forearm, screen-left arm -1 / screen-right +1 (hands_lr's sides).

  pose            left        right       row
  stand / REST    quiet       quiet       hands_ps
  tuck            clutch      quiet       canon_hands.clutch (the folder's edge)
  offer           board_two   board_two   hands_v6.board_two (the folder, then a clutch at each upper corner)
  mug             quiet       wrap_palm   hands_v6.wrap_palm round the mug (back, the mug, front)
  "Pam?" raised   quiet       palm        hands_ps (v6 palm)
  press (0:00)    point       quiet       hands_ps: the fingertip on the BREW button, level
  hit (JUMP)      palm        palm        both hands up to her chest, open
  reach (E2)      palm        quiet       the hand that reaches for a thing
JOBS[0] overrides the table for one drawing: (left, right)."""
import math
import kit
import anim
import sofia_v4 as sv
import canon_hands
import hands_ps as hp
import hands_v6 as h6

canon_hands.setup(edition="2026-12-10")
W_F = 15 * 1.15 * 1.25          # the canon's female hand (15) through kit.arm's hook scale (x1.15, x1.25)
JOBS = [None]
MUG_HAND = [1]             # which hand holds the mug: 1 screen-right (as shipped), 0 screen-left (the film: the hand by Pam)
MUG_FN = [None]            # opt-in: fn(k, wx, wy, d, w, skin, arm, s): the canon mug in its CUP_GRIP (da_cups), replaces wrap_palm
MUG = [(1.0, (1, 1, 1))]   # (scale, colour) of the mug in her wrapped hand; the film sets red x1.4
ASK = [None]               # a pose key that asks with the screen-left palm (the film sets it)
SKIN = sv.SKIN
FOLDER = sv.FOLDER


def _d(a):
    return math.sin(math.radians(a)), math.cos(math.radians(a))


def jobs_for(pose):
    if JOBS[0] is not None:
        return JOBS[0]
    if pose in ("stand",):
        return ("quiet", "quiet")
    if ASK[0] is not None and pose == ASK[0][0]:
        return ASK[0][1]
    if pose == "tuck":
        return ("clutch", "quiet")
    if pose == "offer":
        return ("board_two", "board_two")
    if pose == "mug" or pose == anim.key(sv.POSES["mug"]):
        return ("wrap_palm", "quiet") if MUG_HAND[0] == 0 else ("quiet", "wrap_palm")
    if isinstance(pose, str) and pose.startswith("_tw_"):
        return ("quiet", "palm")                       # "Pam?": the right hand raised, open
    if pose == "press":
        return ("point", "quiet")
    return ("quiet", "quiet")


def sofia(orig, k, x, feet, s=1.0, pose="tuck", face_kind="neutral", look=(0, 0), lag=(0, 0), seed=7, badge=True,
          folder=None, mug=False):
    """sofia_v4.sofia with the canon's hands. orig: the function that draws the rig (sofia_v4.sofia or a proxy).
    mug: draw the mug in her right hand here (between the wrap's back and front)."""
    left, right = jobs_for(pose)
    rig_folder = "none" if left == "board_two" else folder
    sv.NO_BALL[0] = True
    try:
        o = orig(k, x, feet, s, pose, face_kind, look=look, lag=lag, seed=seed, badge=badge, folder=rig_folder)
    finally:
        sv.NO_BALL[0] = False
    a = sv.POSES.get(pose) or kit.ARM_POSES[pose]
    bt = -300 * sv.H + 78
    c = k.c
    c.save(); c.translate(x, feet); c.scale(s, s)
    ends = []
    for i, side in enumerate((-1, 1)):
        a1, a2 = a[2 * i], a[2 * i + 1]
        sx, sy = side * 40, bt + 14
        ln = 40 if (pose == "twirl" and side == 1) else 48
        ex, ey = sx + _d(a1)[0] * ln, sy + _d(a1)[1] * ln
        hx, hy = ex + _d(a1 + a2)[0] * ln, ey + _d(a1 + a2)[1] * ln
        ends.append((hx, hy, _d(a1 + a2), side))
    if left == "board_two":
        (ax, ay, _, _), (bx, by, _, _) = ends
        fx, fy = (ax + bx) / 2, (ay + by) / 2 - 6
        def board(k_):
            kit.rect(k_, fx - 34, fy - 26, 68, 50, FOLDER, seed + 51, lw=2)
            k_.c.set_source_rgb(1, 1, 1); k_.c.rectangle(fx - 22, fy - 16, 30, 7); k_.c.fill()
        h6.board_two(k, fx, fy - 1, 68, 50, 0.0, W_F, SKIN, SKIN, board)
    else:
        for (hx, hy, d, side), job in zip(ends, (left, right)):
            if job == "clutch":
                canon_hands.clutch(k, hx, hy, W_F, SKIN, side)
            elif job == "wrap_palm" and MUG_FN[0] is not None:
                if mug:
                    MUG_FN[0](k, hx, hy, d, W_F, SKIN, side, 1.7)
                else:
                    hp.draw(k, "quiet", hx, hy, W_F, SKIN, d, side)
            elif job == "wrap_palm":
                ang = math.atan2(d[1], d[0]) + math.pi / 2
                h6.wrap_palm(c, hx, hy, W_F, math.pi / 2, SKIN, side, "back")
                if mug:
                    import day1_kit as dk
                    ms, mcol = MUG[0]
                    dk.mug(k, hx - 19.5 * ms + 1.5, hy + 13 * ms, ms, steam=1.0, col=mcol, rim=ms != 1.0)    # her fingers round its handle (handle at mug x+16..23, y-13)
                h6.wrap_palm(c, hx, hy, W_F, math.pi / 2, SKIN, side, "front")
            else:
                if job == "palm" and d[1] > 0.7:
                    job = "quiet"      # an open hand is for a raised arm; on a hanging arm the open fingers and the thumb
                                       # read as "thumb down" (Tomas 9 Dec, frames 2 and 6); hanging = quiet (rules row 43, 94)
                arm = side
                if job in ("palm", "point") and abs(d[1]) < 0.6:
                    # a level forearm (the hand on her chest, the reach for the cup): the thumb UP, as Don's palm
                    # (Tomas 9 Dec: frames 2 and 6, "nykštys į apačią"). hands_lr's hanging rule puts it down here.
                    arm = -side                  # hands_lr maps arm to the side arm*sign(sin a): the mirror side is the thumb up
                hp.draw(k, job, hx, hy, W_F, SKIN, d, arm)
    c.restore()
    o["canon_hands"] = (left, right)
    return o
