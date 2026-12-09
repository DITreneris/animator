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
CAM_HOOK = (882, 255.5, 3.2)                     # bar 1: the door, the sill, the desk's leg. Reframed 9 Dec (bubble rules, `reframe`):
                                                 # 100 px of empty wall above the blinds for Pam's card; the sill stays at y 930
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


def desk_jolt(f, t0=30, amp=9.0):
    return amp * math.exp(-(f - t0) / 3.5) * (1 if f >= t0 else 0)


def on_sill(k, cam, drop, lean=4.0, hand=0, beard=0, lamp=0.0, face="dlx_flat", jolt=0.0, lag=(0.0, 0.0), extra=(),
            pose=None, rope_floor=False):
    """RUSH on the rope in the open DOWNLOADS door, `drop` world units below the sill (the floor's edge hides the
    rest), the rope taut from the desk leg through both fists; the desk pulled `jolt` units toward the door."""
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
            o = RX.rush_x(k_, x, feet, s, pose or ("rope_a" if hand == 0 else "rope_b"), face, rope=False, hat_lag=lag,
                          lamp=lamp, beard=beard)
        m = c.get_matrix()
        c.restore()
        inv = c.get_matrix(); inv.invert()
        got["h"] = [inv.transform_point(*m.transform_point(*p)) for p in o["hands"]]   # his fists in world units

    def rope(k_):
        c = k_.c
        if rope_floor:                                                     # not yet in his hands: on the floor to his feet
            D.rope_anchor(to=(D.RUSH_MARK[0] + 14, D.RUSH_MARK[1] - 2))(k_)
            return
        c.save()
        ax, ay = D.ANCHOR[0] + jolt, D.ANCHOR[1]
        sx, sy = D.SILL
        fists = sorted(got["h"], key=lambda p: p[0])                       # the rope comes from the left
        if beard:                                                          # his fists are under the beard: so is the rope
            bx, by = D.RUSH_MARK[0], D.RUSH_MARK[1] + drop + RX.HY * D.RUSH_MARK[2]
            c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
            c.rectangle(-2000, -2000, 5000, 5000)
            c.rectangle(bx - 23, by, 70, 125); c.clip()
            c.set_fill_rule(cairo.FILL_RULE_WINDING)
        for col, lw in ((INK, 3.4), (ROPE, 1.9)):
            c.set_source_rgb(*col); c.set_line_width(lw); c.set_line_cap(1); c.set_line_join(1)
            c.move_to(ax, ay)
            if max(p[1] for p in fists) < sy - 3:                          # fists above the floor: taut to them, through both
                for p in fists:                                            # (the rest hangs behind him, down the shaft)
                    c.line_to(*p)
            else:
                c.line_to(sx, sy - 1)                                      # over the sill, his weight on it
            c.stroke()
            c.arc(ax - 3, ay, 3.2, 0, 2 * math.pi); c.stroke()
        c.restore()
    try:
        D.office(k, cam, behind=[rush, rope] + list(extra), door=1.0)
    finally:
        bs._counter, R.desk_things = keep_c, keep_t


def b1_hook(k, f):
    drop, lean, hand = descent(f)
    on_sill(k, CAM_HOOK, drop, lean, hand, lamp=1.0 if f >= 22 else 0.0, lag=hat_lag(f))


# ------------------------------------------------------------------ bar 8: the beard goes into the office shredder
CAM_SHRED = (560, 368, 2.6)                      # the room's own shredder (ARCHIVE), RUSH behind it
RUSH_SHRED = (562.5, 474, 0.66)                  # over the slot
SLOT_Y = bs.SHRED_AT[1] - 119.5 * bs.SHRED_AT[2]  # the slot's line, world
B8 = 84                                          # 6 beats, 2.8 s (review 9 Dec: the shredder gets the time)
PAPER_ON, ON, OFF = 4, 24, 66                    # the motor takes the sheet (4), then his beard (24); it stops (66)
RUSH_FEED = 541.0                                # he stands a step left of the slot to feed the sheet, then leans over it
D_CHIN = 76.0                                    # world units from standing to his chin at the slot
kit.ARM_POSES["feed_r"] = (-8, 0, 35, -98)       # his right fist over the slot (pose search: 0 canon faults)


def shred(f):
    """Grill 9 Dec: FINAL (28) goes in first; he looks after it; the machine takes his beard and him down with it.
    Returns: his x, how far down he is, beard on?, bin fill 0..1, motor on?, the sheet's fall (None = gone), arm t."""
    x = RUSH_FEED + (RUSH_SHRED[0] - RUSH_FEED) * ease((f - 17) / 6.0)
    fall = (f - PAPER_ON) * 5.0 if PAPER_ON <= f < 15 else (0.0 if f < PAPER_ON else None)
    arm = (f - 8) / 8.0
    paper = 0.14 * ease((f - PAPER_ON) / 11.0)
    if f < ON:
        return x, 0.0, True, paper, f >= PAPER_ON, fall, arm
    if f < OFF - 4:
        t = 5.0 * ease((f - ON) / 7.0)                                    # the pull takes up first
        u = max(0.0, (f - ON - 4) / float(OFF - 4 - ON - 4))              # then a steady feed: an office machine
        return x, max(t, 5.0 + (D_CHIN - 5.0) * u), True, paper + (1 - paper) * u, True, None, 1.0
    if f < OFF + 2:
        return x, D_CHIN, False, 1.0, f < OFF, None, 1.0                  # the last of it; the motor stops; a beat down there
    return x, D_CHIN * (1 - ease((f - OFF - 2) / 13.0)), False, 1.0, False, None, 1.0   # and he stands up again


def b8_shred(k, f):
    import acts_ob as ac
    x, down, bearded, full, motor, fall, arm = shred(f)
    _, feet, s = RUSH_SHRED
    hy = feet + RX.HY * s
    over = abs(x - RUSH_SHRED[0]) < 2.0                                   # over the slot: the beard's end is in it
    shake = (0.5 if f % 2 else -0.5) if motor else 0.0
    got = {}

    def rush(k_):
        c = k_.c
        c.save(); c.rectangle(0, 0, 960, feet + 3); c.clip()              # he goes down on his knees behind it
        c.translate(0, down)
        hands_lr.figure()
        if f < 16:
            pose, right = mix_pose("feed_r", "stand", arm), "fist" if arm < 0.5 else "quiet"
        else:
            pose, right = mix_pose("stand", "type", (down - 24) / 30.0), "quiet"     # going down, his hands come to his knees
        with canon_hands.people(right=right):
            o = RX.rush_x(k_, x, feet, s, pose, "dlx_after", lamp=0.0, beard=1 if bearded else 0,
                          look=(0.3, 0.9) if 12 <= f < ON else (0, 0))
        got["hand"] = o["hands"][1]
        c.restore()

    def whiskers(k_):                                                     # in front of the machine's top, down to the slot
        c = k_.c
        if fall is not None:                                              # FINAL (28), on its end, going into the slot
            hx, hy_ = got["hand"] if f < 8 else (566.0, 388.0)
            c.save(); c.rectangle(0, 0, 960, SLOT_Y + shake * 0.5); c.clip()
            c.translate(566.0, 388.0 + 20 + fall); c.rotate(-math.pi / 2)
            sheet_at(k_, 0, 0, "(28)", rot=0.0)
            c.restore()
        if not (bearded and over):
            return
        c.save(); c.rectangle(0, 0, 960, SLOT_Y + shake * 0.5); c.clip()
        RX._in_lean(k_, x, feet)
        c.translate(0, down)
        RX.beard2(k_, x, hy, s)
        c.restore(); c.restore()
    keep, strip, keep_s = ac.shredder, ac.STRIP, bs._shredder
    ac.STRIP = RX.BEARD2 if f >= ON + 6 else (0.93, 0.92, 0.88)           # paper first, then hair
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


# ================================================================ the film: 9 bars on the beat (14 frames), 504 frames
# Review 9 Dec: uneven bars; cuts stay on beats. Beats: 4 5 3 4 3 4 4 6 3.
import json as _json
import os as _os
import random as _random
import speech
import pam_mf as pm
import don_v4 as dv
import kevin_v3 as KV
import iwry_mouths as _im
from kit import text, file_sheet

BEATS = (4, 5, 3, 4, 3, 4, 4, 6, 3)
STARTS = [14 * sum(BEATS[:i]) for i in range(9)]
N = 14 * sum(BEATS)                              # 504
CAM_DESK = (762, 292, 2.4)                       # Pam, the desk's end, RUSH
CAM_TWO = (838, 288, 2.7)                        # Don and RUSH
RUSH_DESK = (826, 452, 0.60)
LYING = (780, 327)                               # where a FINAL lies on the desk: his fist and Pam's hand both reach it
kit.ARM_POSES["desk_l"] = (-45, -104, 8, 0)      # his left fist on the desk's sheet (pose search: 0 canon faults)
kit.ARM_POSES["carry_l"] = (10, -104, 8, 0)      # the sheet at his chest
HY_D = -300 * kit.PEOPLE["DON"]["h"] + 78 - 44
HY_P = -300 * kit.PEOPLE["PAM"]["h"] + 78 - 44
_G = [0]                                         # the film's frame, for breath, typing and lips
try:
    _LIPS = _json.load(open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "dlx_lips.json")))
except FileNotFoundError:
    _LIPS = {}
BUBBLES = [True]
STRESS = (229, 236, 358, 366)                    # RUSH's stressed syllables, film frames: GOT it; DOWN-loads (from dlx_lips' spans)


def lip(who):
    seq = _LIPS.get(who)
    return seq[int(((_G[0] + 2) / 30.0) * 12) % len(seq)] if seq else ""


def scr(cam, x, y):
    return 270 + cam[2] * (x - cam[0]), 480 + cam[2] * (y - cam[1])


def head(cam, mark, hy):
    x, y = scr(cam, mark[0], mark[1] + hy * mark[2])
    return (x, y, 50 * mark[2] * cam[2])


_PINS = {}


def say(k, words, who_head, others=(), name=None, aim=None, above=None, avoid=()):
    """The canon drawer (speech.draw; docs/rules-bubbles.md). The box is measured on the line's first drawing and
    held (pin); avoid: the signs, story props and hands in this shot, and the button rail on 9:16; above: Don's bare
    scalp (`overhead`); aim: a tip measured on the cheek's skin."""
    if not BUBBLES[0]:
        return None
    import speech_gate
    top = speech.TOP_FIRST[0]
    speech.TOP_FIRST[0] = above is not None
    try:
        box, tip = speech.draw(k, words, who_head, others=list(others), name=name, aim=aim, above=above,
                               avoid=list(avoid) + [speech_gate.RAIL], pin=_PINS.get(words))
    finally:
        speech.TOP_FIRST[0] = top
    _PINS.setdefault(words, box)
    return box, tip


def srect(cam, x0, y0, x1, y1):
    """A world rect as a 540x960 rect, for avoid."""
    a, b = scr(cam, x0, y0), scr(cam, x1, y1)
    return (a[0], a[1], b[0], b[1])


def mix_pose(a, b, t, name="_m"):
    """Between two arm poses. The elbow folds before the arm lifts and opens after it has come down, so no in-between
    is a straight raised arm (canon FOLD)."""
    pa, pb = kit.ARM_POSES[a], kit.ARM_POSES[b]
    t = 0.0 if t < 0.14 else (1.0 if t > 0.86 else t)                     # the ends snap: a nearly straight arm is not a pose
    out = []
    for i in (0, 2):
        bend = abs(pb[i + 1]) > abs(pa[i + 1])
        wr = ease(t / 0.3) if bend else ease((t - 0.7) / 0.3)
        wu = ease((t - 0.3) / 0.7) if bend else ease(t / 0.7)
        out += [pa[i] + (pb[i] - pa[i]) * wu, pa[i + 1] + (pb[i + 1] - pa[i + 1]) * wr]
    kit.ARM_POSES[name] = tuple(out)
    return name


def sheet_at(k, x, y, label, w=44, rot=-0.08):
    label = "FINAL " + label
    file_sheet(k, x, y, w, w * 0.62, "", 9000 + len(label), rot=rot)
    text(k, label, x, y + 0.5, w * 0.155, INK)


def breathe(k, x, feet, ph):
    c = k.c
    c.translate(x, feet); c.scale(1, 1 + 0.008 * math.sin(2 * math.pi * _G[0] / 100.0 + ph)); c.translate(-x, -feet)


def rush_fig(k, mark, pose="stand", face="dlx_after", look=(0, 0), beard=1, lamp=0.0, left="quiet", right="quiet",
             speak=False):
    """RUSH in the office: breath, the beard's mouth moving when he speaks. Returns the rig's dict."""
    x, feet, s = mark
    c = k.c
    g = min((_G[0] - t0 for t0 in STRESS if 0 <= _G[0] - t0 < 9), default=None) if speak else None
    dip = 0.0 if g is None else 1.6 * (ease(g / 3.0) * (1 - ease((g - 3) / 6.0)))     # down in 3 frames, back in 6
    c.save(); c.translate(0, dip * s / 0.6); breathe(k, x, feet, 4.0)
    hands_lr.figure()
    with canon_hands.people(left=left, right=right):
        o = RX.rush_x(k, x, feet, s, pose, face, look=look, beard=beard, lamp=lamp)
    code = lip("RUSH") if speak else ""
    if code:
        RX._in_lean(k, x, feet)
        c.translate(x, feet + RX.HY * s); c.scale(s, s)
        jaw = 1.0 + (0.22 if g is not None and g < 6 else 0.0)            # a little more jaw on the stress
        c.translate(0, 31); c.scale(jaw, jaw)
        _im.mouth(k, 0, 0, code, kit.PEOPLE["RUSH"]["skin"], erase=(15, 8.5), seed=660 + (_G[0] // 2) % 2)
        c.restore()
    m = c.get_matrix(); c.restore()
    inv = c.get_matrix(); inv.invert()
    o["hands"] = [inv.transform_point(*m.transform_point(*p)) for p in o["hands"]]
    return o


def pam_fig(k, reach=0.0, speak=False, clip=None):
    """Pam at her place, typing (a small bob on twos), eyes on her screen; reach 0..1: her right hand out to LYING."""
    x, feet, s = D.PAM_MARK
    feet = feet + 0.35 * ((_G[0] // 4) % 2)
    kit.ARM_POSES["_pam"] = (-50, 60, 50 + 5 * ease(reach), -60 + 20 * ease(reach))
    c = k.c
    c.save()
    if clip:
        c.rectangle(*clip); c.clip()
    hands_lr.figure()
    kw = {"mouth": lip("PAM")} if speak and lip("PAM") else {}
    with canon_hands.people():
        o = pm.pam(k, x, feet, s, "_pam", "stare", look=(0.2, 0.9), **kw)
    c.restore()
    return o


def office_shot(k, cam, front=(), behind=(), sheets=(("(27)", LYING),), pam_reach=0.0, pam_speak=False, door=0.0,
                jolt=0.0, pam_sheet=None, rope_to=None, taut=False, wobble=0.0):
    """An office bar: Pam typing behind the desk, the lying FINAL, the rope from the desk leg, then the people in front."""
    got = {}
    keep_c, keep_t = bs._counter, R.desk_things

    def moved(fn):
        def d(k_, *a, **kw):
            k_.c.save(); k_.c.translate(jolt, 0); fn(k_, *a, **kw); k_.c.restore()
        return d
    def rocked(fn):                                                       # the monitor rocks on its foot
        def d(k_, *a, **kw):
            c = k_.c
            c.save(); c.translate(jolt + 676, bs.TOP_FRONT - 10); c.rotate(wobble); c.translate(-676, -(bs.TOP_FRONT - 10))
            fn(k_, *a, **kw); c.restore()
        return d
    if jolt or wobble:
        bs._counter, R.desk_things = moved(keep_c), rocked(keep_t)

    def pam(k_):
        got["pam"] = pam_fig(k_, pam_reach, pam_speak)

    def rope(k_):
        k_.c.save(); k_.c.translate(jolt, 0)
        D.rope_anchor(to=rope_to, taut=taut)(k_)
        k_.c.restore()

    def desk(k_):
        k_.c.save(); k_.c.translate(jolt, 0)
        for label, (sx, sy) in sheets:
            sheet_at(k_, sx, sy, label, rot=0.04)
        if pam_sheet:                                                     # under her hand, locked to it
            hx, hy = got["pam"]["hands"][1]
            sheet_at(k_, hx - 4, hy - 4, pam_sheet, rot=0.04)
        k_.c.restore()
        if pam_reach > 0.02:                                              # her arm over the desk's top, not behind it
            pam_fig(k_, pam_reach, pam_speak, clip=(D.PAM_MARK[0] + 22, 0, 400, bs.TOP_FRONT + 2))
    try:
        D.office(k, cam, behind=[pam, rope] + list(behind), on_desk=[desk], front=front, door=door)
    finally:
        bs._counter, R.desk_things = keep_c, keep_t
    return got


def bar1(k, f):
    if f < 30:
        b1_hook(k, f)
        say(k, "Where's the final?", None, name="PAM")
        return
    g = f - 33                                                            # 1.0 s: she types; at 1.1 s the rope jerks the desk hard
    wob = 0.07 * math.exp(-g / 7.0) * math.cos(g * 0.85) if g >= 0 else 0.0
    office_shot(k, CAM_DESK, jolt=desk_jolt(f, 33, 18.0), taut=True, door=1.0, pam_speak=True, wobble=wob)


# ------------------------------------------------------------------ below
def kevin_on_ledge(k, y3, s=0.8, x=404):
    k.c.save(); k.c.translate(x, y3(D.LEDGE_Y) - 5); k.c.rotate(math.radians(4)); k.c.translate(-x, -(y3(D.LEDGE_Y) - 5))
    KV.kevin(k, x, y3(D.LEDGE_Y) - 5, s, "sit")
    k.c.restore()


def rope_behind_head(k, o, x, feet, s, sway=0.0):
    """The cave's rope through his fists, passing behind his head and hat (it crossed his face: review 9 Dec)."""
    c = k.c
    hx, hy = x, feet + RX.HY * s
    c.save()
    c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
    c.rectangle(-2000, -2000, 5000, 5000); c.arc(hx, hy - 16 * s, 70 * s, 0, 2 * math.pi); c.clip()
    c.set_fill_rule(cairo.FILL_RULE_WINDING)
    hi = min(o["hands"], key=lambda p: p[1])
    D.rope_through(c, hi[0] + sway, o["hands"], s)
    c.restore()


def dust(k, a, b, f, amount):
    """Motes drifting in the lamp's beam between a and b (frame units): the only thing that moves in the hold."""
    c = k.c
    r = _random.Random(77)
    dx, dy = b[0] - a[0], b[1] - a[1]
    ln = math.hypot(dx, dy) or 1.0
    nx, ny = -dy / ln, dx / ln
    for i in range(44):
        t0, w, sp, ph, rad = r.uniform(0.18, 1.0), r.uniform(-1, 1), r.uniform(0.0012, 0.004), r.uniform(0, 6.3), r.uniform(1.3, 3.0)
        t = (t0 + sp * f) % 1.0
        off = w * (10 + 46 * t) + 4 * math.sin(f / 17.0 + ph)
        x, y = a[0] + dx * t + nx * off, a[1] + dy * t + ny * off + 3 * math.sin(f / 23.0 + ph * 2)
        c.set_source_rgba(1.0, 0.97, 0.82, amount * (0.45 + 0.5 * abs(math.sin(f / 31.0 + ph))))
        c.arc(x, y, rad, 0, 2 * math.pi); c.fill()


def bar2(k, f):
    """Down the rope (0-26), the lamp swings to the ledge and the camera closes (26-40): KEVIN. Then nobody moves."""
    q = ease((f - 26) / 14.0)
    down = 150 * (1 - ease(f / 26.0))
    z = 1 + 0.32 * q
    cx, cy = 270 + (306 - 270) * q, 480 + (350 - 480) * q
    feet_w = D.LEDGE_Y + 130 - down
    k.c.save(); k.c.translate(270, 480); k.c.scale(z, z); k.c.translate(-cx, -cy)

    def act(k_, y3):
        kevin_on_ledge(k_, y3)
        hands_lr.figure()
        pose = ("rope_a", "rope_b")[(f // 4) % 2] if f < 26 else "rope_a"
        with canon_hands.people(left="fist", right="fist"):
            o = RX.rush_x(k_, 210, y3(feet_w), 0.95, pose, "dlx_stare" if q > 0.5 else "dlx_flat",
                          look=(q, 1 - 1.2 * q), rope=False)
        rope_behind_head(k_, o, 210, y3(feet_w), 0.95, sway=3.0 * math.sin(f / 9.0))
    tx, ty = 200 + (404 - 200) * q, (D.LEDGE_Y - 600 + 420) + (-110 - 420) * q
    D.cave(k, cam_y=600, action=act, rope=[], planes=(0, 1, 2, 3), action_dark=0.90 - 0.28 * q,
           lamp=(D.lamp_of(210, feet_w - 600, 0.95), (tx, ty)), beam=0.20 + 0.16 * q)
    if q > 0.2:
        dust(k, D.lamp_of(210, feet_w - 600, 0.95), (tx + 40, ty + 60), f, q)
    k.c.restore()


kit.ARM_POSES["dig_low"] = (-12, 40, 20, 55)


def bar3(k, f):
    """The bottom: his fist in the paper (0-12), one sheet out and up (12-22), the camera closes on FINAL (27)."""
    p = ease((f - 12) / 10.0)
    q = ease((f - 12) / 16.0)
    z = 1 + 0.4 * q
    cx, cy = 270 + 20 * q, 480 + 20 * q
    k.c.save(); k.c.translate(270, 480); k.c.scale(z, z); k.c.translate(-cx, -cy)

    def act(k_, y3):
        hands_lr.figure()
        with canon_hands.people(right="fist"):
            o = RX.rush_x(k_, 200, y3(D.PILE_Y) - 70, 0.95, mix_pose("dig_low", "dig", p), "dlx_flat", look=(1, 0.6 - 0.4 * p))
        hx, hy = o["hands"][1]
        sx, sy = hx + 30, hy - 8 + 34 * (1 - p)                           # held by its top edge; it turns up as it comes out
        file_sheet(k_, sx, sy, 112, 76, "", 7700, rot=-0.08 - 0.3 * (1 - p)); text(k_, "FINAL (27)", sx, sy + 1, 19, INK)
        r = _random.Random(5)                                             # the pile in front of it: it comes out of the paper
        ft = y3(D.PILE_Y) - 70
        for i in range(6):
            file_sheet(k_, 150 + i * 22 + r.uniform(-6, 6), y3(D.PILE_Y) - 84 + r.uniform(-10, 14), 92, 60, "", 7600 + i,
                       rot=r.uniform(-0.4, 0.4))
        for i in range(9):                                                # a mound at his right hand
            file_sheet(k_, 268 + (i % 3) * 34 + r.uniform(-6, 6), ft - 12 - (i // 3) * 34 + r.uniform(-5, 5), 92, 60, "", 7620 + i,
                       rot=r.uniform(-0.4, 0.4))
        if p >= 1:                                                        # out: over the pile, whole
            file_sheet(k_, sx, sy, 112, 76, "", 7700, rot=-0.08); text(k_, "FINAL (27)", sx, sy + 1, 19, INK)
    D.cave(k, cam_y=1500, action=act, rope=[(270, -80), (262, D.PILE_Y - 330)],
           lamp=(D.lamp_of(200, D.PILE_Y - 70 - 1500, 0.95), (330 - 10 * p, D.PILE_Y - 1500 - 120 - 80 * p)), beam=0.17, dark=0.80)
    k.c.restore()


def bar4(k, f):
    """Up the same rope with a beard (0-22), out onto the floor (22-30), the door shut (32). Nobody looks."""
    if f < 22:
        drop = D_GONE * (1 - ease(f / 22.0))
        on_sill(k, D.CAM_DOOR, drop, lean=4.0 * (1 - ease((f - 14) / 8.0)), hand=(f // 4) % 2, beard=1, face="dlx_after")
        return
    u = ease((f - 22) / 8.0)
    mark = (D.RUSH_MARK[0] - 26 * u, D.RUSH_MARK[1] + 6 * u, D.RUSH_MARK[2] + 0.02 * u)

    def rush(k_):
        rush_fig(k_, mark)
    D.office(k, D.CAM_DOOR, behind=[D.rope_anchor(to=(mark[0] + 14, mark[1] - 2)), rush], door=1.0 if f < 32 else 0.0)


# Bars 5-6 are one two-shot (Tomas 9 Dec: "jie turi būti viename kadre"; a shot each was tried and refused). It is not
# a tight two-shot: about 190 px of clear wall between her cheek and his hat, so each line sits in wall beside its
# speaker at size 26, pinned, its tip on skin, clear of the sheets (docs/rules-bubbles.md; lesson 253 is about a gap
# that cannot hold the line).


def bar5(k, f):
    """He lays FINAL (27) on the one that lies there. "Got it." Pam types."""
    lay, back = ease((f - 10) / 8.0), ease((f - 21) / 8.0)

    def rush(k_):
        if f < 21:
            o = rush_fig(k_, RUSH_DESK, mix_pose("carry_l", "desk_l", lay), look=(-1, 0.2), left="fist", speak=True)
            hx, hy = o["hands"][0]
            sheet_at(k_, hx + 2, hy + 2, "(27)", rot=0.04 - 0.12 * (1 - lay))
        else:
            rush_fig(k_, RUSH_DESK, mix_pose("desk_l", "stand", back), look=(-1, 0.3), speak=True)
    office_shot(k, CAM_DESK, front=[rush], rope_to=(D.RUSH_MARK[0] - 12, D.RUSH_MARK[1] + 4))
    if 4 <= f < 22:                                                       # to one drawing after the last word (frame 18)
        rh = head(CAM_DESK, RUSH_DESK, RX.HY)
        say(k, "Got it.", rh, [head(CAM_DESK, D.PAM_MARK, HY_P)],
            aim=(rh[0] - 0.80 * rh[2], rh[1] + 0.07 * rh[2]),             # his cheek's skin, between the hat and the beard
            avoid=[srect(CAM_DESK, 756, 313, 812, 376)])                  # the sheet in his hand and the one on the desk


def bar6(k, f):
    """Pam, typing with the other hand, slides FINAL (28) onto the pile. "New version." He takes it. One blink."""
    reach = ease((f - 2) / 9.0) * (1 - ease((f - 15) / 8.0))
    left = f >= 13                                                        # her hand has let go of it
    took = f >= 38
    grab, lift = ease((f - 31) / 7.0), ease((f - 40) / 8.0)

    def rush(k_):
        face = "dlx_blink" if 50 <= f < 53 else "dlx_after"
        if f < 31:
            rush_fig(k_, RUSH_DESK, "stand", face, look=(-1, 0.5))
        elif not took:
            rush_fig(k_, RUSH_DESK, mix_pose("stand", "desk_l", grab), face, look=(-1, 0.5), left="fist")
        else:
            o = rush_fig(k_, RUSH_DESK, mix_pose("desk_l", "carry_l", lift), face, look=(-1 + lift, 0.5 * (1 - lift)), left="fist")
            hx, hy = o["hands"][0]
            sheet_at(k_, hx + 2, hy + 2, "(28)", rot=0.04 - 0.12 * lift)
    lying = [("(27)", LYING)] + ([("(28)", (LYING[0] + 2, LYING[1] - 2))] if left and not took else [])
    office_shot(k, CAM_DESK, front=[rush], sheets=lying, pam_reach=reach, pam_speak=True,
                pam_sheet=None if left else "(28)", rope_to=(D.RUSH_MARK[0] - 12, D.RUSH_MARK[1] + 4))
    if 3 <= f < 31:
        ph = head(CAM_DESK, D.PAM_MARK, HY_P)
        say(k, "New version.", ph, [head(CAM_DESK, RUSH_DESK, RX.HY)],
            aim=(ph[0] + 0.66 * ph[2], ph[1] + 0.36 * ph[2]),             # on her cheek, under the glasses and above the earring
            avoid=[srect(CAM_DESK, 716, 306, 812, 344)])                  # her hand and the sheets on the desk


WALK_FROM, WALK_TO, WALK_AT = D.DON_MARK[0], D.DON_MARK[0] - 84, 32    # he goes on his last word (frame 31): the box is held still
                                                                        # while he speaks (bubble rules), so he does not walk under it


def don_walk(k, x, look, code):
    """Don at path x, on the series' front walk (bp_leg_side.front and bp_scenes' phase: the stance sole planted, the
    swing ankle travelling, the lift of the step back). His costume is in bp_leg_side.COSTUME."""
    import bp_leg_side as side
    import bp_scenes as bsc
    feet, s = D.DON_MARK[1], D.DON_MARK[2]

    def body(bk, bx, bfeet, bs_):
        hands_lr.figure()
        with canon_hands.people():
            o = dv.don(bk, bx, bfeet, bs_, "stand", "neutral", look=look)
        if code and o and "head" in o:
            bk.c.save(); bk.c.translate(*o["head"]); bk.c.scale(bs_, bs_); _im.don_mouth(bk, (0, 0), code); bk.c.restore()
        return o
    if x >= WALK_FROM - 0.01:                                             # standing: the leg canon's own still, so the legs
        k.c.save(); breathe(k, x, feet, 0.0)                              # he walks on are the legs he stood on (pick A, 9 Dec)
        side.front(k, x, feet, s, "don", "contact", body)
        k.c.restore()
        return
    spec = side.COSTUME["don"]
    step = 0.42 * spec["hip"] * s
    trav = WALK_FROM - x
    n = int(trav / step)
    frac = min(0.999, (trav - n * step) / step)
    pose = side.POSES[min(3, int(frac * 4))]
    at = lambda j: max(WALK_TO, min(WALK_FROM, WALK_FROM - (j + 0.5) * step))
    plant = at(n)
    swing = at(n - 1) + frac * (at(n + 1) - at(n - 1))
    origin = plant - side.stance_local("don", pose, -1) * s
    body_x = x + side._shift(pose, side._gap(spec["hip"])) * s
    lift = bsc._back_swing_lift(pose, frac) * spec["hip"]
    side.front(k, origin, feet, s, "don", pose, body, root=body_x, forward=-1, swing=swing, swing_lift=lift)


def bar7(k, f):
    """Don: "Got the original?" On his last word he is already walking on, out of the frame. RUSH, the same face, to
    the empty room: "Downloads." """
    u = max(0.0, (f - WALK_AT) / float(56 - WALK_AT))
    x = WALK_FROM + (WALK_TO - WALK_FROM) * (u * u * (2 - u) if u < 1 else 1.0)       # off slowly, then a steady walk

    def people(k_):
        don_walk(k_, x, (1, 0) if f < WALK_AT - 4 else (-1, 0), lip("DON"))
        o = rush_fig(k_, D.RUSH_FRONT, "carry_l", "dlx_blink" if 30 <= f < 33 else "dlx_after",
                     look=(-1, 0) if f < 40 else (0, 0), left="fist", speak=True)
        hx, hy = o["hands"][0]
        sheet_at(k_, hx + 2, hy + 2, "(28)", rot=-0.08)
    office_shot(k, CAM_TWO, front=[people], rope_to=(D.RUSH_MARK[0] - 12, D.RUSH_MARK[1] + 4))
    sheet = srect(CAM_TWO, D.RUSH_FRONT[0] - 66, D.RUSH_FRONT[1] - 116, D.RUSH_FRONT[0] - 14, D.RUSH_FRONT[1] - 78)
    plate = srect(CAM_TWO, 880, 168, 940, 200)
    if 2 <= f < 34:                                                       # `overhead`: his bare scalp; the box clear of RUSH
        dh = head(CAM_TWO, D.DON_MARK, HY_D)
        say(k, "Got the original?", dh, [head(CAM_TWO, D.RUSH_FRONT, RX.HY)], above=(dh[0], dh[1] - 0.98 * dh[2]),
            avoid=[sheet, plate])
    elif f >= 35:
        say(k, "Downloads.", head(CAM_TWO, D.RUSH_FRONT, RX.HY), [], avoid=[sheet, plate])


def bar9(k, f):
    """Wide: back at the door. It opens on black (6); he steps onto the sill (8-22). Pam types. Cut in at 28 as he
    turns (the turn is in the cut): bar 1's own shot, he takes up the rope (28-36) and stands as frame 0 has him."""
    if f >= 28:
        on_sill(k, CAM_HOOK, 0.0, lean=0.0, pose="stand" if f < 32 else "rope_a", rope_floor=f < 32)   # a swap, on the beat's half
        return
    u = ease((f - 8) / 14.0)
    mark = (D.RUSH_MARK[0] - 26 * (1 - u), D.RUSH_MARK[1] + 6 * (1 - u), D.RUSH_MARK[2] + 0.02 * (1 - u))

    def rush(k_):
        hands_lr.figure()
        with canon_hands.people():
            RX.rush_x_back(k_, *mark)
    office_shot(k, D.CAM_OFFICE, behind=[rush], door=1.0 if f >= 6 else 0.0, rope_to=(mark[0] + 14, mark[1] - 2))


BARS = [bar1, bar2, bar3, bar4, bar5, bar6, bar7, b8_shred, bar9]


def frame(k, f):
    f = int(f) % N
    _G[0] = f
    i = max(j for j in range(9) if STARTS[j] <= f)
    BARS[i](k, f - STARTS[i])
