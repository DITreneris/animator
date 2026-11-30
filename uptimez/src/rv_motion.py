"""Approved. (episode 16), stage 6: the motion tests (Tomas 28 Nov "darom", after board v2's G4).

Each test is the hardest moment of one beat at film rate: drawings change 15 times a second (acting), frames at
30 fps; anticipation -> action -> settle -> hold. The world, the rigs, the night lock and every frame check are the
layouts' (rv_layouts.render); only the cast and the props move. Episode 15's da_motion is the model (its build: the
mp4 and a 10 fps strip of the encoded file for the cold viewers).

  M1  1.1  the 0:01 joke: the robot's gripper pulls the card from under the caster, the throne rolls back off it,
           Don slides off its front onto the floor (board v2: "how does he end up on the floor" 0/3 name the pull)

  M2  3.6-3.7  the tick, his head turns, the mug tips, he dives under it, it lands on his palm, the steam
  python3 rv_motion.py M1   ->  ../the-review/rv_motion_M1_v1.mp4 and rv_motion_M1_v1_10fps.png
"""
import math
import os
import subprocess
import sys

import rv_layouts as L
from rv_layouts import F, TX, SC, R, pss, nc, pr, rpo, kit, INK

EP = L.EP
FPS, DRAW = 30, 15


def ease(x):
    x = min(1.0, max(0.0, x)); return x * x * (3 - 2 * x)


def ease_out(x):
    x = min(1.0, max(0.0, x)); return 1 - (1 - x) ** 3


def seg(t, a, b):
    return min(1.0, max(0.0, (t - a) / (b - a)))


K1_CAM = (TX - 40, F - 80, 1.25)   # v1b: wider than K1, so the pulled card and Don on the floor stay whole
CARD = (TX - 80, F + 4)


def m1(t):
    """v4 (Tomas 28 Nov, after three versions: "the arm pulls the throne"): one visible cause. 0-0.27 K1 held, the
    card under the front-left caster; 0.27-0.40 the jaws come out from behind and close on the throne's base (a squeeze,
    the anticipation: the throne leans a hair toward Don); 0.40-0.60 the YANK: the throne shoots left with the arm,
    off the card (the card stays on the floor, flat), speed lines; Don stays in the air, asleep (the hang: three
    drawings, 0.47-0.67); 0.67-0.87 he drops, turning to lie, in three drawings; 0.87 the bump, the puff behind him;
    the throne rocks to rest; held to 1.6. (v3's faults fixed too: the hang 5 -> 3 drawings, the in-betweens, his
    head in frame, less dead air.)"""
    import rv_keys as rk
    reach = ease_out(seg(t, 0.27, 0.40))
    yank = ease(seg(t, 0.40, 0.60))
    fall = seg(t, 0.67, 0.87)
    down = t >= 0.87
    lean = 0.03 * math.sin(math.pi * seg(t, 0.33, 0.43))
    rock = 0.07 * math.exp(-6 * (t - 0.6)) * math.sin(2 * math.pi * 3 * (t - 0.6)) if t >= 0.6 else 0.0
    DX = -150 * yank
    grip = (TX - 66 + DX, F - 170)                              # the back's left gold edge, at Don's height
    left = K1_CAM[0] - 270 / K1_CAM[2] - 30                     # the arm comes in from beyond the frame's left edge
    tip = (left + (grip[0] - left) * reach, grip[1] + 20 * (1 - reach))

    def draw(k):
        keep_t = pss.throne
        pss.throne = lambda *a, **kw: None
        try:
            nc._room(k, pam_behind=False)
        finally:
            pss.throne = keep_t
        c = k.c
        floor_y = F + 26
        if nc._PASS[0] != "mask":
            rk._card_under_caster(k, CARD[0], CARD[1], 1.45)    # the card stays where it was, flat on the floor
            keep = pss.THRONE
            pss.THRONE = (keep[0] + DX, keep[1], keep[2])
            try:
                c.save(); c.translate(keep[0] + DX, keep[1]); c.rotate(rock + lean)
                c.translate(-(keep[0] + DX), -keep[1])
                nc._shadow(k, keep[0] + DX, keep[1], 70)
                pss.throne(k)
                c.restore()
            finally:
                pss.THRONE = keep
            if 0.40 <= t < 0.60:                                # speed lines behind it (to its right: it goes left)
                c.set_source_rgba(*INK, 0.85); c.set_line_width(3.2); c.set_line_cap(1)
                for i in range(4):
                    y_ = F - 60 - i * 70
                    c.move_to(TX + 100 + DX + 15, y_); c.line_to(TX + 100 + DX + 70, y_); c.stroke()
                c.set_line_cap(0)
            if reach > 0:                                       # the robot's arm (its style, thicker to read at this size)
                elbow = ((left + tip[0]) / 2, tip[1] + 34)              # level, a slight sag: it hauls
                for (ax, ay), (bx, by) in (((left, tip[1] + 24), elbow), (elbow, tip)):
                    for col, wdt in ((INK, 16), (rk.STEEL, 10)):
                        c.set_source_rgb(*col); c.set_line_width(wdt); c.set_line_cap(1)
                        c.move_to(ax, ay); c.line_to(bx, by); c.stroke()
                kit.ellipse(k, elbow[0], elbow[1], 9, 9, rk.STEEL_D, 3, shadow=False, lw=2)
                for dy in (-12, 5):                             # the jaws, closed round the gold edge
                    kit.cut(k, [(tip[0] - 6, tip[1] + dy), (tip[0] + 14, tip[1] + dy), (tip[0] + 14, tip[1] + dy + 7),
                                (tip[0] - 6, tip[1] + dy + 7)], rk.STEEL, lw=1.6, shadow=False)
        if down:
            if nc._PASS[0] != "mask" and t < 1.13:              # the puff behind him
                a = 1.0 - seg(t, 0.87, 1.13)
                c.set_source_rgba(0.85, 0.86, 0.90, 0.75 * a)
                for dx_, r_ in ((-100, 16), (-40, 24), (30, 20), (90, 15)):
                    c.arc(TX - 10 + dx_, floor_y - 4, r_, 0, 2 * math.pi); c.fill()
            o = rpo.don_on_back(k, TX - 10, floor_y, SC["don"], "B", cup=False, arm=(-8, 0, 8, 0))
            if nc._PASS[0] != "mask":
                pr.report(k, TX - 10, floor_y - 34, 0.55)       # the report on his belly
            if nc._PASS[0] != "mask" and t < 1.07:              # the bump marks
                c.set_source_rgb(*INK); c.set_line_width(2.6); c.set_line_cap(1)
                for a_ in (-0.5, 0.0, 0.5):
                    c.move_to(TX - 10 + 80 * math.sin(a_), floor_y - 50 - 30 * math.cos(a_))
                    c.line_to(TX - 10 + 100 * math.sin(a_), floor_y - 62 - 38 * math.cos(a_)); c.stroke()
                c.set_line_cap(0)
            return {"don": (o["head"][0], o["head"][1], R["don"] * SC["don"])}
        hip = (TX - 30, F - 120)                                # he hangs, then drops, turning toward lying
        c.save()
        c.translate(20 * fall, (floor_y - 30 - hip[1]) * fall * fall)
        c.translate(*hip); c.rotate(-1.1 * fall * fall); c.translate(-hip[0], -hip[1])
        o = rpo.don_sprawl(k, "B", report=True)
        v_ = rpo.SPRAWL["B"]                                    # his head where it is drawn (the picture pass masks faces):
        hd, (px_, py_) = o["head"], v_["hip"]                   # don_sprawl tilts the rig about his hip
        ca, sa = math.cos(v_["tilt"]), math.sin(v_["tilt"])
        dv = c.user_to_device(px_ + (hd[0] - px_) * ca - (hd[1] - py_) * sa, py_ + (hd[0] - px_) * sa + (hd[1] - py_) * ca)
        c.restore()
        hx_, hy_ = c.device_to_user(*dv)
        return {"don": (hx_, hy_, R["don"] * SC["don"])}

    g = [(TX - 70, F - 120, 70, 90, L.bp.NIGHT_MONITOR, 0.40)]
    li = [(TX - 70, F - 120, 180, 1.0), (nc.DOOR[0], nc.DOOR[1], 260, 0.4)]

    def rim(k_):
        keep = pss.THRONE; pss.THRONE = (keep[0] + DX, keep[1], keep[2])
        try:
            pss.throne(k_)
        finally:
            pss.THRONE = keep
    return dict(cam=K1_CAM, draw=draw, glows=g, lights=li, rim=rim, search=False)


def m2(t):
    """M2, 3.6-3.7. v2 (cold v1, 2 viewers: "the mug hits his head and knocks him out", "it floats above his fist",
    "the steam pops in from nowhere"): cause, dodge, catch, one at a time. He stands where 3.6 has him (606).
    0-0.27 the tick at the machine; 0.13-0.33 his head snaps to it, he leans back; 0.33-0.60 the machine shakes, the
    mug walks to the edge and tips; 0.60-0.80 HE DROPS FIRST, pivoting right about his feet, away from under the mug,
    in three drawings; 0.80 flat, the palm up; 0.80-1.07 the jet of steam blasts LEVEL out of the wand, through the
    space where his head was (the danger he dodged); 0.73-1.00 the mug falls, clear of him, and lands ON his palm
    (base on the palm, a small bounce); held to 1.8, the steam thinning, his eyes shut."""
    import da_cups as cups
    XM = 758.5
    tick = False                                                # v3: the "<" read as nothing 2/2; the needle jumps instead
    turn = ease(seg(t, 0.13, 0.33))
    shake = 0.33 <= t < 0.80
    tipping = ease(seg(t, 0.40, 0.60))
    dive = ease(seg(t, 0.53, 0.87))                             # v3: five drawings (8 -> 9 "no fall in between" 2/2)
    down = t >= 0.87
    jet = seg(t, 0.67, 0.93)                                    # v3: the jet fires WHILE he goes down, over him, at the
    fall = seg(t, 0.80, 1.07)                                   # height his head was ("nothing comes of it" 2/2)

    def draw(k):
        c = k.c
        h = L.counter_people(k, don=dict(x=500, f=F + 46, face="smug", look=(-1, -0.2)))
        cups.install()
        palm = None
        if down:
            c.save(); c.translate(XM, 0); c.scale(-1, 1); c.translate(-XM, 0)
            o = L.client_flat(k, 900, F + 20, mug_hand=None)
            c.restore()
            palm = (2 * XM - L.PALM[0][0], L.PALM[0][1])
            h["client"] = (2 * XM - o[0], o[1], o[2])
        else:
            ang = -0.16 * turn * (1 - dive) + 1.45 * dive
            nc._shadow(k, 606, F + 10, 34)
            o = L.L.tilted(k, 606, F + 8, ang,
                           lambda: L.cp.client(k, 606, F + 8, SC["client"], look=(1, -0.6) if turn else (-1, 0)))
            hx_, hy_, hr_ = L.head(o, "client")                 # the head turned with him (the picture pass masks faces)
            ca, sa = math.cos(ang), math.sin(ang)
            h["client"] = (606 + (hx_ - 606) * ca - (hy_ - F - 8) * sa, F + 8 + (hx_ - 606) * sa + (hy_ - F - 8) * ca, hr_)
        if nc._PASS[0] != "mask":
            L.dial(k, "3.6" if t < 0.13 else "3.7")             # the needle jumps to red: the warning
            if tick:
                c.set_source_rgb(0.98, 0.95, 0.80); c.set_line_width(3); c.set_line_cap(1)
                for a_ in (-0.5, 0.0, 0.5):
                    c.move_to(L.MX + 60 + 6 * math.cos(a_), L.MB - 120 + 6 * math.sin(a_))
                    c.line_to(L.MX + 60 + 16 * math.cos(a_), L.MB - 120 + 16 * math.sin(a_)); c.stroke()
                c.set_line_cap(0)
            if shake:
                c.set_source_rgb(0.98, 0.95, 0.80); c.set_line_width(3); c.set_line_cap(1)
                for sx_ in (-1, 1):
                    for j_ in range(2):
                        c.move_to(L.MX + sx_ * (70 + 9 * j_) * L.MS, L.MB - 150 * L.MS)
                        c.line_to(L.MX + sx_ * (70 + 9 * j_) * L.MS, L.MB - 40 * L.MS); c.stroke()
                c.set_line_cap(0)
            m0 = (L.MUG_AT[0] + 12 * tipping, L.MUG_AT[1])
            if t < 0.80:
                c.save(); c.translate(*m0); c.rotate(0.6 * tipping)
                cups.mug(k, 0, 0, cups.MUG_FLOOR * 0.9, handle=-1, kind="mustard"); c.restore()
            else:
                end = (palm[0] - 2, palm[1] - 14) if palm else (740, F - 20)
                mx_ = m0[0] + (end[0] - m0[0]) * fall
                my_ = m0[1] + (end[1] - m0[1]) * fall * fall
                if t >= 1.07:
                    my_ = end[1] - 8 * math.exp(-9 * (t - 1.07)) * abs(math.sin(12 * (t - 1.07)))
                c.save(); c.translate(mx_, my_); c.rotate(0.6 * (1 - fall))
                cups.mug(k, 0, 0, cups.MUG_FLOOR * 0.9, handle=-1, kind="mustard"); c.restore()
                if t < 1.07:
                    c.set_source_rgb(0.98, 0.95, 0.80); c.set_line_width(2.6); c.set_line_cap(1)
                    for dx_ in (-12, 0, 12):
                        c.move_to(mx_ + dx_, my_ - 56); c.line_to(mx_ + dx_, my_ - 34); c.stroke()
                    c.set_line_cap(0)
            if t >= 0.67:                                       # the jet: a dense white blast, level, out of the wand to
                wx, wy = L.MX - 40 * L.MS, F - 196              # the left, through where his head was, reaching past
                reach_ = 40 + 150 * ease_out(jet)               # his standing spot; then it thins
                c.push_group()
                for i in range(18):
                    u = i / 17.0
                    if u * 190 > reach_:
                        break
                    cx_, cy_ = wx - u * 190, wy + 6 * math.sin(u * 9 + t * 20)
                    r_ = 6 + 22 * u
                    gr = L.cairo.RadialGradient(cx_, cy_, 0.5, cx_, cy_, r_)
                    gr.add_color_stop_rgba(0, 1, 1, 1, 0.95); gr.add_color_stop_rgba(1, 1, 1, 1, 0.0)
                    c.set_source(gr); c.arc(cx_, cy_, r_, 0, 2 * math.pi); c.fill()
                c.pop_group_to_source(); c.paint_with_alpha(1.0 - 0.7 * seg(t, 1.2, 1.8))
        return h

    g, li = L.glows_room()
    return dict(cam=(708, F - 70, 1.6), draw=draw, glows=g, lights=li, search=False)


STAND, POINT65 = (-8, 0, 8, 0), (-8, 0, 118, 20)


def lerp4(a, b, u):
    return tuple(x + (y - x) * u for x, y in zip(a, b))


def path4(keys, t):
    """keys: [(t, arm4)], eased segment by segment."""
    if t <= keys[0][0]:
        return keys[0][1]
    for (t0, a0), (t1, a1) in zip(keys, keys[1:]):
        if t < t1:
            return lerp4(a0, a1, ease(seg(t, t0, t1)))
    return keys[-1][1]


def m3(t):
    """M3, 5.2 (S1 W): the robot spits out the report; it runs LEFT along the floor to Don's shoes; Don steps back, the
    paper follows; another step, more paper.
    v2 (cold v1: shocked too early, a frozen T-pose shrug, "a plank that slides", the paper stops first).
    v3 (cold v2 2/2: the knee lifted toward the paper "a kick, a stomp"; "jumps left, no step"; the paper's rise "a
    stiff board standing up"; the shrug frozen. Tomas /grill-me: a step BACK, not a knee forward): each step is two
    little foot-falls, his body bobbing and swaying back as he goes, no knee; the strip comes out from behind the
    robot's base (drawn first, so its drop is hidden: no standing board); his palms tremble.
    0-0.55 the strip runs to his shoes; 0.45-0.65 he looks down; 0.65 the shock, palms up; 0.85-1.15 step 1;
    1.15-1.40 the paper catches up; 1.45-1.75 step 2; 1.75-2.00 the paper again; held to 2.4."""
    rx = L.LINE_X - 110
    s1, s2 = seg(t, 0.85, 1.15), seg(t, 1.45, 1.75)
    step = 45 * ease(s1) + 45 * ease(s2)
    bob = 5 * (abs(math.sin(2 * math.pi * s1)) + abs(math.sin(2 * math.pi * s2)))   # two foot-falls a step
    sway = -0.05 * (math.sin(math.pi * s1) + math.sin(math.pi * s2))                # leaning back as he goes
    arms_up = ease(seg(t, 0.65, 0.80))
    shake = 4 * math.sin(t * 55) if t >= 0.80 else 0.0
    arm = tuple(a_ + (b_ - a_) * arms_up for a_, b_ in zip((-8, 0, 8, 0), (-20, -100, 20, 100)))
    arm = (arm[0], arm[1] + shake, arm[2], arm[3] - shake)
    dx0 = rx - 165
    feet_at = [dx0, dx0 - 45, dx0 - 90]

    def run_to(x_tip, gx):
        need = (gx - x_tip) / 0.9 - 20
        return need / 260.0 if need <= 260 else 1.0 + (need - 260) / 70.0

    def draw(k):
        c = k.c
        nc._room(k)
        L.drawn(lambda: pss.throne(k))
        h = {"father": L.father_on_chair(k, look=(-1, 0.4))}
        gx, gy = rx - 40, F - 48                            # from its gripper height, drawn BEHIND it: only a short
                                                            # loop shows under its base (v2: "a stiff board")
        u0 = run_to(feet_at[0] - 25, gx) * ease(seg(t, 0.0, 0.55))
        u1, u2 = run_to(feet_at[1] - 25, gx), run_to(feet_at[2] - 25, gx)
        unfurl = u0
        if t >= 1.15:
            unfurl = run_to(feet_at[0] - 25, gx) + (u1 - run_to(feet_at[0] - 25, gx)) * ease(seg(t, 1.15, 1.40))
        if t >= 1.75:
            unfurl = u1 + (u2 - u1) * ease(seg(t, 1.75, 2.00))

        def strip():                                        # mirrored: the run goes to screen left; behind the robot
            c.save(); c.translate(gx, gy); c.scale(-1, 1)
            pr.report(k, 0, 0, 0.9, unfurl=max(0.02, unfurl))
            c.restore()
        L.drawn(strip)
        with L.no_badge():
            nc._shadow(k, rx, F + 30, 26)
            o = L.rp.robot(k, rx, F + 28, SC["robot"], arms=((-8, 0), (8, 0)), look=(-1, 0.2))
        h["robot"] = L.head(o, "robot", "screen")
        dx = dx0 - step
        nc._shadow(k, dx, F + 90, 34)
        look = (0.3, 0.9) if t >= 0.45 else (1, 0.2)
        face = "shock" if t >= 0.65 else "neutral"
        hands = ("palm", "palm") if t >= 0.65 else ("quiet", "quiet")
        h["don"] = L.head(L.L.tilted(k, dx, F + 88 - bob, sway, lambda: L.dp.don(k, dx, F + 88 - bob, SC["don"], arm, face,
                                                                                look=look, hands=hands)), "don")
        return h
    g, li = L.glows_room(robot_screen=(rx, F - 40))
    return dict(cam=(300, F - 70, 1.25), draw=draw, glows=g, lights=li, search=False)   # still; Father off right (his
                                                                # face sat in the button rail: G3), one hand of his in


def throne_sunk(k, d, cut=None):
    """The throne with its gas lift let down by d (world units): the casters and the base stay; the seat, the back,
    the crown and the tag drop by d over the column. Two passes of pss.throne: the base below the cut (its tag off:
    the tag is redrawn late wherever it was drawn), then the whole throne set d lower (pss.THRONE), clipped above
    the cut + d."""
    c = k.c
    cut = cut if cut is not None else L.SEAT_Y + 58
    import dh_props as dhp
    keep_tag, keep_th, keep_t2 = pss.price_tag, pss.THRONE, dhp.TAG[0]
    try:
        pss.price_tag = lambda *a, **kw: None
        dhp.TAG[0] = False                                  # the swing ticket on the crown (drawn outside the clip)
        c.save(); c.rectangle(-2000, cut, 6000, 4000); c.clip(); pss.throne(k); c.restore()
    finally:
        pss.price_tag = keep_tag
        dhp.TAG[0] = keep_t2
    try:
        pss.THRONE = (keep_th[0], keep_th[1] + d, keep_th[2])
        c.save(); c.rectangle(-2000, -4000, 6000, cut + d + 4000); c.clip(); pss.throne(k); c.restore()
    finally:
        pss.THRONE = keep_th

def m5_sink(t):
    """M5, 6.9 (S1 W): the robot leaves the throne, formal to the last, and the throne is left empty for Don.
    v1-v3 (climbing off the seat read "a teleport", "a hop", "it floats" 2/2 each time; beside Father "it joins his
    side"). v4, a new gesture (rule 7; Tomas /grill-me 29 Nov, "the throne sinks"): seated, the robot telescopes its
    arm down to the throne's own lever (the red knob), the gas lift lets the seat down onto the casters with it on it,
    it tips forward off the low seat (a 27-unit curb, its wheel always touching), and rolls out of the frame to the
    right, past Father, without stopping. The empty, sunk throne is held; Don's eyes go to it.
    v5g: 0-0.45 still; 0.45-0.95 the telescope to the lever, the pull, back; 0.95-1.55 the seat sinks; 1.65-2.05 off
    the low seat; 2.15-2.55 a bow to Don; 2.65-3.65 out of the frame to the right; held to 4.2."""
    # v5g (cold v4g 2/2: the telescope "a pole, a cane" held for 1.6 s; "it hangs beside the chair" at the step off;
    # "it jumps" on the way out; Don "passed over"): the telescope out, a pull, back, BEFORE the sink (0.45-0.95); the
    # step off without the tilt about its wheel; a stiff bow to Don on the floor; out of the frame over 1.0 s
    tel = ease(seg(t, 0.45, 0.62)) * (1 - ease(seg(t, 0.80, 0.95)))
    sink = 55 * ease(seg(t, 0.95, 1.55))
    off = ease(seg(t, 1.65, 2.05))
    bow = math.sin(math.pi * seg(t, 2.15, 2.55))
    out = ease(seg(t, 2.65, 3.65))
    sx, sy = L.TX, L.SEAT_Y + 4
    x = sx - 40 * off + 440 * out
    y = sy + sink + (F + 28 - sy - 55) * off
    tilt = -0.20 * bow                                         # the bow, toward Don
    knob = (524.8, 766.1)

    def draw(k):
        c = k.c
        keep_t = pss.throne                                     # the room's own throne off: only the sunk one (1.1b's way)
        pss.throne = lambda *a, **kw: None
        try:
            nc._room(k)
        finally:
            pss.throne = keep_t
        h = {}
        L.drawn(lambda: throne_sunk(k, sink))
        h["father"] = L.father_on_chair(k, look=(-1, 0) if t < 2.65 else (-1, 0.2))
        with L.no_badge():
            if t >= 1.55:
                nc._shadow(k, x, F + 30, 26)
            o = L.rp.robot(k, x, y, SC["robot"], tilt=tilt, look=(0, 0), arms=((-8, 0), (30, 50)))
            if tel > 0:                                     # its telescope from the gripper to the knob (the robot's
                hx, hy = o["hands"][1]                      # own arm, robot_ps.telescope)
                kx, ky = knob[0], knob[1] + 6 * math.sin(math.pi * seg(t, 0.62, 0.80))   # the pull
                dist = math.hypot(kx - hx, ky - hy)
                ang = math.atan2(kx - hx, -(ky - hy))
                L.rp.telescope(k, hx, hy, SC["robot"], tel * dist / (230 * SC["robot"]), angle=ang)
        h["robot"] = L.head(o, "robot", "screen")
        nc._shadow(k, 290, F + 80, 34)
        look = (1, -0.2) if t < 1.65 else (0.8, 0.6) if t < 3.0 else (1, 0.1)   # the robot, its bow, then the seat
        h["don"] = L.head(L.dp.don(k, 290, F + 78, SC["don"], L.HIPS2, "neutral", look=look,
                                   hands=("fist", "fist")), "don")
        return h
    g, li = L.glows_room(robot_screen=(x, y - 70))
    return dict(cam=(420, F - 110, 1.32), draw=draw, glows=g, lights=li, search=False,
                rim=lambda k_: throne_sunk(k_, sink))           # the warm rim on the sunk throne (one tag, not two)

M5_KEEP = ["v3"]   # Tomas 29 Nov: M5 closed to the animatic with sound on v3; "sink": the throne-sinks gesture (v4g-v5g)


def m5(t):
    return m5_v3(t) if M5_KEEP[0] == "v3" else m5_sink(t)


def m5_v3(t):
    """M5 v3 (kept): three servo jerks up; to the cushion's edge, down the seat's front; aside to the right between
    the throne and Father (his chair 70 right); a stiff bow, its near arm bent out to the empty throne. Cold v3:
    the slow rise and the empty throne 2/2; off the seat "floats" 2/2; "joins the old man's side" 1/2. The meaning
    (it makes way for Don) goes to the animatic with sound: the servo whine, the pause, 6.10."""
    jerk = sum(0.33 * ease(seg(t, 0.45 + 0.17 * i, 0.55 + 0.17 * i)) for i in range(3))
    edge = ease(seg(t, 0.95, 1.20))
    d_ = seg(t, 1.20, 1.55)
    down = d_ * d_
    bounce = 5 * math.sin(math.pi * seg(t, 1.55, 1.65))
    aside = ease(seg(t, 1.70, 2.15))
    bow = ease(seg(t, 2.20, 2.45))
    arm_out = ease(seg(t, 2.25, 2.55))
    sx, sy = L.TX, L.SEAT_Y + 4
    ex = sx - 34
    x = sx + (ex - sx) * edge + 120 * aside
    y = sy - 12 * jerk * (1 - edge) + (F + 28 - sy) * down - bounce
    tilt = -0.18 * bow

    def draw(k):
        nc._room(k)
        L.drawn(lambda: pss.throne(k))
        h = {"father": L.father_on_chair(k, look=(-1, 0), dx=70)}
        with L.no_badge():
            nc._shadow(k, x, F + 30, 26 if t >= 1.2 else 0.1)
            arms = ((-8 - 62 * arm_out, -40 * min(1.0, 4 * arm_out)), (8, 0))
            o = L.rp.robot(k, x, y, SC["robot"], tilt=tilt, look=(0, 0), arms=arms)
        h["robot"] = L.head(o, "robot", "screen")
        nc._shadow(k, 290, F + 80, 34)
        look = (1, -0.2) if t < 1.2 else (1, 0.2) if t < 2.5 else (1, -0.5)
        h["don"] = L.head(L.dp.don(k, 290, F + 78, SC["don"], L.HIPS2, "neutral", look=look,
                                   hands=("fist", "fist")), "don")
        return h
    g, li = L.glows_room(robot_screen=(x, y - 70))
    return dict(cam=(440, F - 110, 1.25), draw=draw, glows=g, lights=li, search=False)


OPEN_WAY = [False]   # M4 v7, Tomas 29 Nov: back to v6 (the fist on the way); True: v7's open hand


def m4(t):
    """6.5-6.7 in one camera, on the canon. v3 (28 Nov): the canon rows (quiet, the raised point, fists on the hips).
    v5 (29 Nov, Tomas /grill-me): a 35 deg elbow (RAISED) and Don a step nearer (DX_6); the robot's arm folded out of his
    reach (ROBOT_ARMS_6); slower: the rise 0.45 s, the drop 0.40 s, and the upper arm never level with the forearm level
    (v4b: "snaps" 2/2, "a tube from the chest" at the level frames 1/2): the forearm comes up by the chest first, then
    the upper arm lifts with the forearm held up toward the screen, and down the same way.
    0-0.20 he reads the screen; 0.20-0.27 the dip; 0.27-0.72 the rise, hand quiet; 0.72 the finger points; 0.72-1.12 the
    hover; 1.12 his eyes up, shock, frozen to 1.59; 1.59 the finger curls back (quiet); 1.59-1.99 down the same way to
    hanging; 1.99-2.20 both hands to the hips, the fists close there; held to 3.05."""
    import rv_layouts as LL
    up = lambda u: (u, max(36, 150 - u))                       # the forearm held up toward the screen while the upper lifts
    R = [(0.20, (8, 0)), (0.27, (2, 0)),
         (0.42, up(30)), (0.57, up(55)), (0.72, LL.RAISED[2:]),
         (1.59, LL.RAISED[2:]), (1.73, up(55)), (1.87, up(30)), (1.99, (10, 10)),
         (2.20, LL.HIPS2[2:])]
    r = path4([(k, (0, 0) + tuple(v)) for k, v in R], t)[2:]
    l = path4([(1.99, (-8, 0)), (2.20, LL.HIPS2[:2])], t)
    if 0.72 <= t < 1.59:
        r = (r[0] + 1.0 * math.sin(t * 60), r[1])
    arm = tuple(l) + tuple(r)
    if 0.72 <= t < 1.59:
        hands = ("relax", "point")
    elif OPEN_WAY[0] and (0.33 <= t < 0.72 or 1.59 <= t < 1.99):  # v7 (off): open on the way; read "a wave, high five" 2/2
        hands = ("relax", "palm")
    elif t >= 2.20:
        hands = ("fist", "fist")
    else:
        hands = ("relax", "relax")
    if t < 1.12:
        look, face = (1, -0.5), "neutral"
    elif t < 2.20:
        look, face = (0.6, -1.0), "shock"
    else:
        look, face = (1, -0.2), "neutral"
    sp = LL.don_close(arm=arm, hands=hands, look=look, face=face, size=2.4, dx=LL.DX_6)
    sp["search"] = False
    return sp

TESTS = {"M1": dict(fn=m1, sid="1.1", dur=1.6, v=4, label=lambda t: "1.1b"),
         "M2": dict(fn=m2, sid="3.7", dur=1.8, v=3, label=lambda t: "3.7ms" if t < 0.87 else "3.7ml"),
         "M3": dict(fn=m3, sid="5.2", dur=2.4, v=3, label=lambda t: "5.2q" if t < 0.65 else "5.2m"),
         "M5": dict(fn=m5, sid="6.9", dur=3.0, v=3, label=lambda t: "6.9m"),
         "M4": dict(fn=m4, sid="6.5", dur=3.05, v=6,
                   label=lambda t: "6.5r" if t < 0.33 else ("6.5o" if OPEN_WAY[0] else "6.5r") if t < 0.72 else "6.5" if t < 1.12
                   else "6.6" if t < 1.59 else ("6.7o" if OPEN_WAY[0] else "6.7r") if t < 1.99 else "6.7r" if t < 2.20
                   else "6.7")}


# ---- the hand gate on every drawing (28 Nov, Tomas "rankos vis dar nesilaiko kanono"): build() rendered through
# L.render without a LABEL, so rv_layouts.hand_pass never ran; M1, M2 and M4 v1-v2 went to cold viewers unchecked.
def gate(name, plant=None):
    """-> [(t, fault)] for every drawing of a test; plant(t, spec) may break one first (the self-test)."""
    spec = TESTS[name]
    out, last = [], None
    for i in range(int(spec["dur"] * FPS)):
        t = math.floor(i / FPS * DRAW) / DRAW
        if t == last:
            continue
        last = t
        sp = spec["fn"](t)
        if plant:
            sp = plant(t, sp) or sp
        lab = spec["label"](t)
        cam = sp["cam"]
        out += [(round(t, 2), lab, f) for f in L.hand_pass(lab, spec["sid"], cam, sp["draw"])]
        out += [(round(t, 2), lab, f) for f in L.picture_pass(spec["sid"], cam, sp["draw"])]   # rules-hands 5: the picture
    return out


def build(name):
    from PIL import Image, ImageDraw
    spec = TESTS[name]
    out = os.path.join(EP, "rv_motion_%s_v%s.mp4" % (name, spec["v"]))
    tmp = "/tmp/rv_motion_%s" % name; os.makedirs(tmp, exist_ok=True)
    n = int(spec["dur"] * FPS)
    last, fails = None, []
    for i in range(n):
        t = math.floor(i / FPS * DRAW) / DRAW                   # 15 drawings a second, each held two frames
        path = os.path.join(tmp, "%03d.png" % i)
        if t != last:
            surf, msgs = L.render(spec["sid"], spec["fn"](t))
            surf.write_to_png(path)
            fails += [(round(t, 2), m) for m in msgs if not m.startswith("CAST") and not m.startswith("FRAME")]
            last, keep = t, path
        else:
            subprocess.run(["cp", keep, path], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", str(FPS), "-i", os.path.join(tmp, "%03d.png"),
                    "-vf", "format=yuv420p", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", out], check=True)
    # the strip: 10 fps out of the ENCODED file (rules-hands 6: "a 10 fps strip of the encoded file"; until 29 Nov it was
    # cut from the PNGs and named "8fps" while it was 10)
    dec = os.path.join(tmp, "dec")
    os.makedirs(dec, exist_ok=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", out, "-vf", "fps=10", os.path.join(dec, "%03d.png")], check=True)
    picks = sorted(f for f in os.listdir(dec) if f.endswith(".png"))
    tw, th = 240, 427
    S = Image.new("RGB", (len(picks) * (tw + 6) + 6, th + 34), (245, 244, 240)); d = ImageDraw.Draw(S)
    for j, f in enumerate(picks):
        im = Image.open(os.path.join(dec, f)).convert("RGB").resize((tw, th), Image.LANCZOS)
        S.paste(im, (6 + j * (tw + 6), 28)); d.text((8 + j * (tw + 6), 6), "%d" % (j + 1), fill=(20, 20, 20))
    png = os.path.join(EP, "rv_motion_%s_v%s_10fps.png" % (name, spec["v"]))
    S.save(png)
    for f in fails:
        print("FAIL", f)
    print("wrote", out, png, n, "frames")
    return out, png


if __name__ == "__main__":
    if sys.argv[1:2] == ["gate"]:
        for nm in (sys.argv[2:] or list(TESTS)):
            fs = gate(nm)
            print(nm, len(fs), "hand faults")
            for f in fs:
                print("  ", f)
        sys.exit(0)
    for nm in (sys.argv[1:] or list(TESTS)):
        fs = gate(nm)
        for f in fs:
            print("HAND", f)
        build(nm)
