"""A prop is taken before it is held, and nobody changes sides over a cut (31 Dec, two reviews: the robot had the clip in its gripper
before it bent down; it left at the right and stood at the left in the next shot). No gate looked at where a thing IS.
  EARLY   the clip has left its place before the gripper has been at it
  JUMP    the clip moves more than 30 units between two drawings while no gripper carries it
  SIDE    robot and Don have changed sides over the cut"""
import math


def clip(rows):
    """rows: per drawing the list da_throne15.LOG74 of (what, x, y)"""
    out, home, touched, last = [], None, False, None
    for n, row in enumerate(rows):
        d = {w: (x, y) for w, x, y in row}; c, g = d.get("clip"), d.get("grip")
        if not c:
            continue
        home = home or c
        if g and math.dist(g, home) < 34:
            touched = True
        if math.dist(c, home) > 8 and not touched:
            out.append("EARLY drawing %d: the clip is %.0f from its place, no gripper has been there" % (n, math.dist(c, home)))
        if last and math.dist(c, last) > 30 and not g:
            out.append("JUMP drawing %d" % n)
        last = c
    return out


def side(before, after):
    """before, after: (robot x, don x) in the last drawing of one shot and in the first of the next"""
    return [] if (before[0] - before[1]) * (after[0] - after[1]) > 0 else ["SIDE the robot is on his %s before the cut, on his %s after" % (("left", "right")[before[0] > before[1]], ("left", "right")[after[0] > after[1]])]
