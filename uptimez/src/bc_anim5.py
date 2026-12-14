"""THE BEST CANDIDATE, animation v5 (13 Dec, Tomas, after an outside Shorts audit and /grill-me):
the first three seconds rewritten and the room brought to the canon. Wraps v4 (bc_anim4.py, unchanged; it still
builds v4 bit for bit). What v5 changes, and nothing else:
  - frame 0 and the last door shot are the canon office, The Blueprint (DITreneris/uptimez src/bp_set.py lock v3,
    vendored here byte for byte as bp_set_canon.py from uptimez d11ab8d), seen through a 9:16 view: the glass door,
    the ficus, the wall screen. The screen's words change only (grill: A, as DLX's DOWNLOADS plate): the search box
    reads "assistant to don" and the result reads NOW HIRING. Nothing is added to the canon room;
  - the opening gag, s_door (1.67 s): the door slides open (0.33 s); cut to the doorway at an adult's face height:
    nobody (B1, 0.5 s); the camera tilts straight down (0.33 s) to the small one on the mat, hugging his CV (0.5 s).
    His rig is the episode's (cand_bc, pose "hug", as v4's s_small_out), at Don's ratio (0.60 in the canon);
  - then a plain cut to the interview room (grill: A): "First candidate." (Don, not looking), the small one on the
    chair, as v4; the CLIENT · 47 MISSED CALLS insert moves to just before the first "What if I made a mistake?";
  - the interview room is reskinned with the canon's surfaces (bc_reskin.py: wall, floor, window light, baseboard,
    the INTERVIEWS door with a gold plate, the poster's frame, the canon ficus, the BIAS MONITOR in the canon screen's
    frame with v4's words at v4's size). People, poses, cameras, bubbles and marks are v4's;
  - the last door shot is the Blueprint door sliding back to frame 0's opening: the last drawing is frame 0.
The sound is sound_bc_mix5.py.
  python3 bc_anim5.py timing            -> bc_timing_v5.json
  python3 bc_anim5.py stills OUT t ...  -> OUT/bc_anim_<t>.png
  python3 bc_anim5.py loop              -> exit 1 unless the last drawing is frame 0, pixel for pixel
  python3 bc_anim5.py qa [all]          -> the bubble rules of qa_bc.py
  python3 bc_anim5.py render OUT [1080] -> OUT silent video"""
import json
import os
import sys
import bc_anim4 as A4
import bp_set_canon as bs
import set_ob as st
import cand_bc as cb
import bc_reskin

A = A4.A
B, S, kit = A.B, A.S, A.kit
V = "v5"

# ---------------------------------------------------------------- the order: the phone insert moves to the first question
_names = [s[4].__name__ for s in B.SHOTS]
_p = B.SHOTS.pop(_names.index("s_phone47"))
_names = [s[4].__name__ for s in B.SHOTS]
_q = _names.index("s_q1")
B.SHOTS.insert(_q, (_p[0], B.SHOTS[_q][1]) + tuple(_p[2:]))     # in q1's section, so the sections stay whole
_names = [s[4].__name__ for s in B.SHOTS]
assert _names[:4] == ["s_door", "s_first", "s_small_low", "s_feet"] and _names[_names.index("s_q1") - 1] == "s_phone47"

A.HOLD["s_door"] = 20 / 12.0                                   # door 4, nobody 6, tilt 4, there he is 6 drawings
A.LINES["s_first"] = ("first", 0.2, 0.4)                       # no second buzz to ignore here any more
# v5.2 (13 Dec, Tomas: grill "B, trim silence", plan approved): only the stillness after an action or a line, outside
# the protected beats (the three questions, the two apologies, the pause, the scrub, Father, "For whom?"); every
# action ends before its new cut (checked on each shot's last drawing). "Good boy." keeps 0.40 (the last clue).
A.HOLD.update({"s_small_low": 0.58, "s_small_out": 0.58, "s_loom": 0.58, "s_legs": 0.58, "s_upright": 0.5,
               "s_mom_sits": 0.58, "s_leaves": 0.58})
for _n, _h in (("s_first", 0.25), ("s_data", 0.25), ("s_short", 0.25), ("s_thanks", 0.25), ("s_true", 0.25),
               ("s_no_worries", 0.25), ("s_forty", 0.25), ("s_good_boy", 0.40), ("s_approved", 0.25)):
    A.LINES[_n] = A.LINES[_n][:2] + (_h,)
A.T = A.build()
A.SHOT.clear(); A.SHOT.update({s["name"]: s for s in A.T["shots"]})
A.DURATION = A.T["total"]
T, DURATION = A.T, A.DURATION
A4.T, A4.DURATION = T, DURATION
A4.OFF.clear(); A4.OFF.update({x["name"]: A4._V3[x["name"]] - x["t0"] for x in T["shots"]})

# ---------------------------------------------------------------- the canon office: frame 0, the gag, the last shot
F = bs.F
S_SMALL = 0.60                                                 # Don is 1.0 here and 0.60 in the canon
SMALL_AT = (76, F + 22)                                        # just inside the door, on the mat
LOOP_DOOR = 0.56                                               # v4's, how far the door is open at the join
WIDE = (146, 294, 1.8)                                         # the door, the ficus, the screen whole
HEAD = (64, 124, 3.6)                                          # B1: the doorway at an adult's face height
LOW = (64, 347, 3.6)                                           # the small one whole, feet at 78 % of the frame


def hiring_screen(k, x=148, y=48, w=136, h=72):
    """The canon screen UPTIMEZ FIND, drawn by fs_set.screen as it is; then its words change: the search box reads
    "assistant to don" (the canon's "blueprint" is a later episode's word), the result area reads NOW HIRING."""
    fs = bs.fs
    fs.screen(k, "query", x, y, w, h, cursor=False)
    c = k.c
    sc = w / 150.0
    bx, by, bw, bh = x + 8 * sc, y + 21 * sc, w - 16 * sc, 18 * sc
    c.set_source_rgb(1, 1, 1); c.rectangle(bx + 1, by + 1, bw - 2, bh - 2); c.fill()
    fs._text(c, "assistant to don", bx + 5 * sc, by + 13 * sc, 10.5 * sc, col=kit.INK, bold=False, center=False)
    cy = y + 44 * sc
    c.set_source_rgb(*fs.GRN); c.rectangle(x + 8 * sc, cy, w - 16 * sc, h - 52 * sc); c.fill()
    fs._text(c, "NOW HIRING", x + w / 2, cy + (h - 52 * sc) / 2 + 6 * sc, 17 * sc)


def office(k, door_open, small=False):
    """bp_set.draw's room, piece by piece, nothing moved: the home cast is not drawn (this is before they are all
    here), the screen carries the job. Only what the door cameras can see is drawn."""
    saved = st.DOOR
    st.DOOR = (18, F - 214, 116, 214)
    try:
        x0, w = bs._span()
        k.c.set_source_rgb(*bs.WALL); k.c.rectangle(x0, -40, w, F + 40); k.c.fill()
        bs._wall_band(k); bs._floor(k); bs._ambience(k)
        st.door(k, door_open); bs._glass_cool(k)
        if bs.DOOR_BLINDS[0]:
            bs.blinds.draw(k, st.DOOR, bs.DOOR_BLINDS[0], tone=bs._day_tone, seed=4900, cord=2)
        bs._mat(k); bs._ficus(k)
        hiring_screen(k)
        bs._logo(k)
        bs._poster(k, 300, 78)
        if small:
            x, feet = SMALL_AT
            bs._contact(k, x, feet, 22)
            cb.small(k, x, feet, S_SMALL, "hug", "hopeful", look=(0.6, -0.5), cv=True)
    finally:
        st.DOOR = saved


def in_office(k, cam, door_open, small=False):
    c = k.c
    c.save()
    c.translate(270, 480); c.scale(cam[2], cam[2]); c.translate(-cam[0], -cam[1])
    office(k, door_open, small)
    c.restore()


def _smooth(u):
    u = min(max(u, 0.0), 1.0)
    return u * u * (3 - 2 * u)


def a_door(k):
    """0.00 the door slides open; 0.33 nobody at face height; 0.83 the tilt; 1.17 there he is."""
    tl = A.CUR["tl"]
    if tl < 4 / 12.0:
        u = tl / (4 / 12.0)
        in_office(k, WIDE, LOOP_DOOR + (0.85 - LOOP_DOOR) * _smooth(u))
    elif tl < 10 / 12.0:
        in_office(k, HEAD, 0.85, small=True)
    elif tl < 14 / 12.0:
        e = _smooth((tl - 10 / 12.0) / (4 / 12.0))
        cam = tuple(a + (b - a) * e for a, b in zip(HEAD, LOW))
        in_office(k, cam, 0.85, small=True)
    else:
        in_office(k, LOW, 0.85, small=True)


def a_door_end(k):
    """The glass door slides from shut to frame 0's opening; the last drawing is frame 0, exactly."""
    x = A.CUR["tl"] / max(A.CUR["d"] - 1 / 12, 1e-6)
    op = LOOP_DOOR if x > 0.995 else LOOP_DOOR * A.ease(x)
    in_office(k, WIDE, op)


A.ANIM["s_door"], A.ANIM["s_door_end"] = a_door, a_door_end
A.NO_PUSH.update({"s_door", "s_door_end"})
bc_reskin.setup(S, bs)
A.O["table"], A.O["wood"] = S.table, bc_reskin.WOOD_INSERT[0]   # bc_anim keeps its own handles on these two

# ---------------------------------------------------------------- v5.1 (13 Dec, after a text and monitor count)
# The ruling does not hang on: in "Sorry." and the two-second pause the monitor is back to ACTIVE (v4 held FAMILY
# STATUS: PROTECTED, red, for three more seconds over Don's reflex and the silence).
QUIET = ("s_sorry", "s_pause")
_bd = S.backdrop


def _backdrop(k, door_open=0.0, state="idle", t=0.0, **kw):
    if A.CUR["name"] in QUIET and state == "family":
        state = "idle"
    return _bd(k, door_open, state, t, **kw)


S.backdrop = _backdrop
# The job is filled: from the HIRED stamp on, the NOW HIRING sheet is down (the end shots carried a bubble, the
# poster and the sheet, up to 17 words; the poster stays, it is the episode's irony). A set change with a story
# reason: listed here, as set_gate's exceptions are.
NOTICE_DOWN_FROM = A.SHOT["s_stamp"]["t0"]
_notice = S.notice


def _notice_or_not(k, *a, **kw):
    if A.CUR["t"] >= NOTICE_DOWN_FROM - 1e-6:
        return None
    return _notice(k, *a, **kw)


S.notice = _notice_or_not

# The HIRED insert lies on the canon desk's warm front colour, not its light top: the cream slip and its green stamp
# read against it (on the light top the slip melted into the table; Tomas: B).
_wood = A.O["wood"]


def _wood_stamp(k):
    if A.CUR["name"] != "s_stamp":
        return _wood(k)
    c = k.c
    kit.rect(k, -20, -20, 580, 1000, bs.FRONT_V3, 930, shadow=False, outline=False)
    c.set_source_rgb(*bs.FRONT_DARK_V3); c.set_line_width(3)
    for y in (250, 700):
        c.move_to(-10, y); c.line_to(550, y + 14); c.stroke()


A.O["wood"] = _wood_stamp

import bc_pen_up                                               # v5.3: s_dropped, the raised pen hand
bc_pen_up.setup(A, B)
import bc_paddle_hands                                         # v5.3: Sofía's YES fist, Don's pushing finger
bc_paddle_hands.setup(A, B)


def _light(k, world_lit=True):
    """v5.3 (Tomas: Don "goes green"): A.light with the monitor's flash on the room a third as strong: the room
    still answers the screen, the faces keep their colour."""
    import math as _m, cairo as _c
    c = k.c
    if world_lit:
        g = _c.LinearGradient(0, 0, 420, 620)
        g.add_color_stop_rgba(0, 1.0, 0.96, 0.84, 0.16); g.add_color_stop_rgba(1, 1.0, 0.96, 0.84, 0.0)
        c.set_source(g); c.paint()
        mon = next((b for n, b in B.QA["labels"] if n == "monitor"), None)
        if mon and A.CUR["mon"] != "idle" and mon[2] > 0 and mon[0] < 540 and mon[3] > 0:
            col = (0.85, 0.12, 0.14) if A.CUR["mon"] in ("ageism", "family") else (0.12, 0.72, 0.38)
            a = 0.04 + 0.07 * _m.exp(-max(0.0, A.CUR["t"] - A.CUR["mon_t"]) / 0.3)
            mx, my = (mon[0] + mon[2]) / 2, (mon[1] + mon[3]) / 2
            g = _c.RadialGradient(mx, my, 0, mx, my, 560)
            g.add_color_stop_rgba(0, *col, 0.0); g.add_color_stop_rgba(0.30, *col, 0.0)
            g.add_color_stop_rgba(0.46, *col, a); g.add_color_stop_rgba(1, *col, 0.0)
            c.set_source(g); c.paint()
    g = _c.RadialGradient(270, 450, 300, 270, 450, 660)
    g.add_color_stop_rgba(0, 0.10, 0.07, 0.05, 0.0); g.add_color_stop_rgba(1, 0.10, 0.07, 0.05, 0.30)
    c.set_source(g); c.paint()


A.light = _light

import bc_deadzones                                            # v5.5: out of the apps' dead zones
bc_deadzones.setup(A, B)


def loop_ok():
    s0 = A.still(0.0)
    s1 = A.still(DURATION - 1 / 30.0, last=True)
    a, b = bytes(s0.get_data()), bytes(s1.get_data())
    diff = sum(1 for i in range(0, len(a), 4) if a[i:i + 4] != b[i:i + 4])
    print("loop join: %d differing pixels" % diff)
    return diff == 0


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "timing"
    if cmd == "timing":
        json.dump(T, open(os.path.join(A.HERE, "bc_timing_v5.json"), "w"), indent=1)
        for s in T["shots"][:10]:
            print("%s %-16s %6.2f  %.2f" % (s["id"], s["name"], s["t0"], s["d"]))
        print("total %.2f s, %d lines" % (T["total"], len(T["lines"])))
    else:
        A.load_pushes()
        if cmd == "stills":
            for a in sys.argv[3:]:
                A.still(float(a)).write_to_png(os.path.join(sys.argv[2], "bc_anim_%07.2f.png" % float(a)))
        elif cmd == "loop":
            sys.exit(0 if loop_ok() else 1)
        elif cmd == "qa":
            sys.exit(1 if A.qa(1 if "all" in sys.argv else 4) else 0)
        elif cmd == "render":
            A.render(sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 540)
