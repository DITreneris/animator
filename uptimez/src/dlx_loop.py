"""Downloads Expedition loop: the film's bars (work in progress, 9 Dec 2026). Bar 1 first: the hook.
Grill picks: frame 0 is RUSH facing us in the open DOWNLOADS door, already on the rope; Pam asks "Where's the final?"
over his descent; 9 bars of 56 frames.
Bar 1's descent after the motion review of the first strip ("a PNG sliding down"): he takes the rope's tension and
leans back 4 degrees (0-4), lowers himself hand under hand at a controlled speed (5-18), stops with only his eyes and
his hat above the floor (19-27), and is gone (28-30). His face never changes."""
import math
import cairo
import kit
from kit import INK
import bp_set as bs
import pt_room as R
import canon_hands
import hands_lr
import dlx_set as D
import rush_dlx as RX

FPB = 56
CAM_HOOK = (882, 280, 3.4)                       # bar 1: the door, the sill, the desk's leg; his face a sixth of the width
ROPE = (0.60, 0.51, 0.40)
kit.ARM_POSES["rope_a"] = (40, 100, -12, -80)    # both fists on the rope at his chest, one a hand higher;
kit.ARM_POSES["rope_b"] = (12, 80, -40, -100)    # rope_b is the other hand's turn (hand under hand)
HY = -300 * kit.PEOPLE["RUSH"]["h"] + 78 - 44
D_EYES = (D.SILL[1] - 1) - D.RUSH_MARK[1] - (HY + 13) * D.RUSH_MARK[2]     # the floor just under his eyes
D_GONE = (D.SILL[1] - 1) - D.RUSH_MARK[1] - (HY - 84) * D.RUSH_MARK[2]     # the hat's top under the floor


def ease(u):
    u = max(0.0, min(1.0, u))
    return u * u * (3 - 2 * u)


def descent(f):
    """World units he has gone down by frame f, the lean in degrees, and which hand is uppermost."""
    if f < 5:
        return 3.0 * ease(f / 4.0), 4.0 * ease(f / 4.0), 0
    if f < 19:
        u = (f - 5) / 13.0
        g = u * u * (1.6 - 0.6 * u)                      # slow off the sill, then a steady, controlled slide
        return 3.0 + (D_EYES - 3.0) * g, 4.0, int((f - 5) // 4) % 2
    if f < 28:
        return D_EYES + 1.2 * math.exp(-(f - 19) / 2.0) * math.cos((f - 19) * 1.1), 4.0, 0   # a held beat: eyes and hat
    return D_EYES + (D_GONE - D_EYES) * ease((f - 27) / 3.0), 4.0, 0


def hat_lag(f):
    """The hat is a beat behind the head: 2-3 px late when he starts down and when he stops (frame px / zoom)."""
    v = descent(f)[0] - descent(max(0, f - 1))[0]
    v0 = descent(max(0, f - 1))[0] - descent(max(0, f - 2))[0]
    return (0.0, max(-1.0, min(1.0, -(v - v0) * 0.35)))


def desk_jolt(f, t0=30):
    return 9.0 * math.exp(-(f - t0) / 3.5) * (1 if f >= t0 else 0)


def b1_hook(k, f):
    drop, lean, hand = descent(f)
    jolt = desk_jolt(f)
    keep_c, keep_t = bs._counter, R.desk_things

    def moved(fn):
        def d(k_, *a, **kw):
            k_.c.save(); k_.c.translate(jolt, 0); fn(k_, *a, **kw); k_.c.restore()
        return d
    bs._counter, R.desk_things = moved(keep_c), moved(keep_t)
    got = {}

    def rush(k_):
        x, feet, s = D.RUSH_MARK[0], D.RUSH_MARK[1] + drop, D.RUSH_MARK[2]
        xx, yy, w, h = D.DOOR
        c = k_.c
        c.save(); c.rectangle(xx - 60, 0, w + 120, yy + h - 1); c.clip()   # the floor's edge hides what is below it
        c.translate(x, feet); c.rotate(math.radians(-lean)); c.translate(-x, -feet)
        hands_lr.figure()
        with canon_hands.people(left="fist", right="fist"):
            o = RX.rush_x(k_, x, feet, s, "rope_a" if hand == 0 else "rope_b", "dlx_flat", rope=False, hat_lag=hat_lag(f),
                          lamp=1.0 if f >= 22 else 0.0)        # the lamp comes on in the hold, at the edge of the dark
        m = c.get_matrix()
        c.restore()
        inv = c.get_matrix(); inv.invert()
        got["h"] = [inv.transform_point(*m.transform_point(*p)) for p in o["hands"]]   # his fists in world units

    def rope(k_):
        c = k_.c
        ax, ay = D.ANCHOR[0] + jolt, D.ANCHOR[1]
        sx, sy = D.SILL
        fists = sorted(got["h"], key=lambda p: p[0])                       # the rope comes from the left
        for col, lw in ((INK, 3.4), (ROPE, 1.9)):
            c.set_source_rgb(*col); c.set_line_width(lw); c.set_line_cap(1); c.set_line_join(1)
            c.move_to(ax, ay)
            if max(p[1] for p in fists) < sy - 3:                          # fists above the floor: taut to them, through both
                                                                           # (the rest hangs behind him, down the shaft)
                for p in fists:
                    c.line_to(*p)
            else:
                c.line_to(sx, sy - 1)                                      # over the sill, his weight on it
            c.stroke()
            c.arc(ax - 3, ay, 3.2, 0, 2 * math.pi); c.stroke()
    try:
        D.office(k, CAM_HOOK, behind=[rush, rope], door=1.0)
    finally:
        bs._counter, R.desk_things = keep_c, keep_t


# ------------------------------------------------------------------ bar 8: the beard goes into the office shredder
CAM_SHRED = (560, 368, 2.6)                      # the room's own shredder (ARCHIVE), RUSH behind it
RUSH_SHRED = (562.5, 474, 0.66)                  # over the slot
SLOT_Y = bs.SHRED_AT[1] - 119.5 * bs.SHRED_AT[2]  # the slot's line, world
B8 = 84                                          # 6 beats, 2.8 s (review 9 Dec: the shredder gets the time)
ON, OFF = 10, 64                                 # the motor starts by itself, and stops


D_CHIN = 76.0                                    # world units from standing to his chin at the slot


def shred(f):
    """v2 (A): the beard stays on his chin and the machine takes him down with it. Returns how far down he is (world
    units), whether the beard is still there, how full the bin is (0..1), motor on?"""
    if f < ON:
        return 0.0, True, 0.0, False
    if f < OFF - 4:
        t = 5.0 * ease((f - ON) / 7.0)                                    # the pull takes up first
        u = max(0.0, (f - ON - 4) / float(OFF - 4 - ON - 4))              # then a steady feed: an office machine
        d = max(t, 5.0 + (D_CHIN - 5.0) * u)
        return d, True, u, True
    if f < OFF + 2:
        return D_CHIN, False, 1.0, f < OFF                                # the last of it; the motor stops; a beat down there
    return D_CHIN * (1 - ease((f - OFF - 2) / 13.0)), False, 1.0, False   # and he stands up again


def b8_shred(k, f):
    import acts_ob as ac
    down, bearded, full, motor = shred(f)
    x, feet, s = RUSH_SHRED
    hy = feet + RX.HY * s
    shake = (0.5 if f % 2 else -0.5) if motor else 0.0

    def rush(k_):
        c = k_.c
        c.save(); c.rectangle(0, 0, 960, feet + 3); c.clip()              # he goes down on his knees behind it
        c.translate(0, down)
        hands_lr.figure()
        with canon_hands.people():
            RX.rush_x(k_, x, feet, s, "stand", "dlx_after", lamp=0.0, beard=1 if bearded else 0)
        c.restore()

    def whiskers(k_):                                                     # in front of the machine's top, down to the slot
        if not bearded:
            return
        c = k_.c
        c.save(); c.rectangle(0, 0, 960, SLOT_Y + shake * 0.5); c.clip()
        RX._in_lean(k_, x, feet)
        c.translate(0, down)
        RX.beard2(k_, x, hy, s)
        c.restore(); c.restore()
    keep, strip, keep_s = ac.shredder, ac.STRIP, bs._shredder
    ac.STRIP = RX.BEARD2
    ac.shredder = lambda k_, x_, f_, s_, fill=0.0, seed=20: keep(k_, x_, f_, s_, fill=0.72 * full, seed=seed)

    def between(k_):                                                      # he stands in front of the cabinet, behind the shredder
        rush(k_)
        c = k_.c
        c.save(); c.translate(shake, 0)
        keep_s(k_)
        sx, fl, ss = bs.SHRED_AT                                          # a wider feed slot for this shot: the beard's width
        c.translate(sx, fl); c.scale(ss, ss)
        bs.rect(k_, -17, -124.5, 52, 10, (0.06, 0.06, 0.08), 21, shadow=False, lw=1.4)
        c.set_source_rgb(*((0.35, 0.95, 0.50) if motor else (0.20, 0.42, 0.28))); c.arc(22 + 14, -84, 3.4, 0, 2 * math.pi); c.fill()
        c.restore()
    bs._shredder = between
    try:
        D.office(k, CAM_SHRED, front=[whiskers], door=0.0)
    finally:
        ac.shredder, ac.STRIP, bs._shredder = keep, strip, keep_s
