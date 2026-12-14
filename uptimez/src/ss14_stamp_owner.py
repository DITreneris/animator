"""Secret Santa v14 (14 Dec): the three stamps (v13 s11b, s12b, s13b) held by the robot itself.
Tomas: "koks yra robot grep? ... negali buti pakibusi ranka, ji turi buti prirista prie roboto kuno".
Canon: an arm in the middle of the frame needs its owner in the shot (rules-hands-and-phones "Close-ups", lessons
221, 1060, 1098; lesson 273 found both stamps ownerless); the robot keeps its own hands (149, 207): its rig arm
(kit.arm, STEEL, two bones, its round hand) closed on the knob, as robot_ss.robot(stamp=...) holds it; one arm for all
three stamps (186, 333); the elbow inside 80-140 deg (268), the range set by shortening the travel and placing the
shoulder, never by the bones (926): the stamp lifts half as high (TRAVEL), anchored at its contact.
The robot stands behind the tag: its body is cut at the tag's top edge, its arm comes over in front.
Drawn in the shot's 98-unit space (ss_mid62._M98) in place of ss_mid62._arm_to."""
import math
import kit
import robot_ss as rs
import waiter_kit as w

# shot: (shoulder x, shoulder y, scale); from a search over every drawing of the shot (elbow 80-140 deg, the screen
# in the frame's top-left)
PLACE = {"s11b": (23.0, 71.0, 0.525), "s12b": (47.0, 79.0, 0.525), "s13b": (29.0, 68.0, 0.525)}   # one size
YMAX = {"s11b": 70.0, "s12b": 90.7, "s13b": 91.8}    # the knob at contact (98 units)
TRAVEL = {"s11b": 0.5, "s12b": 0.5, "s13b": 0.4}
TAG_TOP = 84.0
LOG = []
# the face (Tomas 14 Dec: the face changes through the stamps; v13's line just before is "Personal data detected.
# Anonymizing.", the lines after are "He won't." / "You're welcome."): WORK while stamping, a blink after each hit
# (the rig's one-drawing flat line, waiter_kit "blink"), PROUD after the third; the eyes follow the knob.
HIT = {"s11b": 0.33, "s12b": 0.4, "s13b": 0.95}          # ss_anim5.HITS (shot time of contact)
WORK = ["stern"]      # "personal" (PERSONAL DATA DETECTED) is cut to "NAL DATA" where the head meets the edge
PROUD = "proud"
BLINK = (0.10, 0.17)                                     # after the hit (shot time), one drawing on twos


def face(name, tl):
    h = HIT[name]
    if h + BLINK[0] <= tl < h + BLINK[1]:
        return "blink"
    if name == "s13b" and tl >= h + BLINK[1]:
        return PROUD
    return WORK[0]


def shot(name, tx):
    """the storyboard clock names the shot one drawing late at the s11b -> s12b cut; s12b's knob is the one at x ~81"""
    if name == "s11b" and tx > 70:
        return "s12b"
    return name


def lift(name, y):
    """the knob's new height: half the way from contact."""
    m = YMAX[name]
    return m - TRAVEL[name] * (m - y) if y < m else y


def ik(sx, sy, tx, ty, ln):
    vx, vy = tx - sx, ty - sy
    D = min(math.hypot(vx, vy), 2 * ln - 1e-6)
    phi = math.degrees(math.atan2(vx, vy))
    al = math.degrees(math.acos(D / (2 * ln)))
    best = None
    for sg in (1, -1):
        a1, a2 = phi + sg * al, -sg * 2 * al
        ey = sy + math.cos(math.radians(a1)) * ln
        if best is None or ey < best[2]:
            best = (a1, a2, ey)
    return best[0], best[1], 180 - 2 * al


def draw(k, name, tx, ty, tl=0.0):
    sx, sy, s = PLACE[name]
    ln = 44 * s
    a1, a2, elbow = ik(sx, sy, tx, ty, ln)
    LOG.append((name, round(elbow, 1)))
    x, feet = sx - 46 * s, sy + 150 * s
    c = k.c
    c.save(); c.rectangle(-50, -50, 300, TAG_TOP + 50); c.clip()          # behind the tag
    hx, hy = sx - 46 * s, sy - 88 * s                                    # the screen's centre
    d = math.hypot(tx - hx, ty - hy) or 1.0
    look = ((tx - hx) / d, (ty - hy) / d)
    rs.robot(k, x, feet, s, (0.0, 0, 0, (-20, 0), (a1, a2)), face(name, tl), look=look)
    c.restore()
    c.save(); c.translate(x, feet); c.scale(s, s)                         # its front arm again, over the tag
    kit.arm(k, 46, w.SHOULDER_Y, a1, a2, w.STEEL, w.STEEL_DARK, 900 + 21, ln=44, w=12)
    c.restore()
