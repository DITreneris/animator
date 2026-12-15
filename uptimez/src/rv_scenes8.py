"""Approved. (episode 16): script v8, a delta on script v7 (15 Dec): board v4 as built.

Sources: script v7 (rv_scenes7), board v4 (rv_board4_act1..7, Tomas's picks 14-15 Dec; process §7 "Decisions taken in
board v4"), the act VII grill and comedy review (15 Dec), the whole-film continuity pass (15 Dec), NIGHT v6 locked.
Shots split only where the camera changes; keys inside one camera stay one shot (their keys are in the picture).
rv_scenes, rv_scenes6 and rv_scenes7 are not changed.

  python3 rv_scenes8.py   ->  ../the-review/rv_timing_v4.json, ../the-review/the-review-script-v8.md
"""
import copy
import json
import os
import re
import sys

import rv_scenes as v5
import rv_scenes7 as v7

EP = v5.EP
TIMING4 = os.path.join(EP, "rv_timing_v4.json")
OUT = os.path.join(EP, "the-review-script-v8.md")
SIZE = dict(v7.SIZE, C="MC")
T = v7.T


def st(cam, cast, don="-", client=None, peak=False, cross=None):
    return v5.st(cam, SIZE[cam], cast, don, client, peak, cross)


# split shots: parent -> [(child, camera, share of the parent's length, gets the parent's takes)]
SPLIT = {
    "1.1": [("1.1a", "T", 0.40, False), ("1.1c", "T", 0.30, False), ("1.1b", "L", 0.30, False)],
    "3.4": [("3.4a", "C", 1.00, True), ("3.4b", "I", 0.0, False)],
    "6.3": [("6.3a", "W", 0.50, False), ("6.3b", "E", 0.50, False)],
    "7.1": [("7.1a", "W", 0.45, False), ("7.1b", "T", 0.55, False)],
}
ADD = {"2.5i": ("I", 0.6, "2.5")}             # a new shot: camera, length, after which shot
EXTRA = {"7.1b": 0.8, "3.4b": 0.6}                          # the heel gag (15 Dec grill)

TXT = {
    "1.1a": T("T · MC", "**Frame 0 (K1):** Don asleep ACROSS the throne, legs over the right armrest, the unread report "
                        "over his belly; the ticket **REVIEW · TOMORROW on the crown**. From behind the throne the "
                        "robot's gripper closes on **the red lever's knob**", sound="a soft servo"),
    "1.1c": T("T · push-in", "Push in: **the robot peeks out from behind the throne**, looks at the sleeping Don, and "
                             "presses the lever", sound="a click"),
    "1.1b": T("L · M", "Cut wide: the throne tips back and springs up; **Don flies out and lands on the floor** (the 0:01 "
                       "joke), the report's paper on the floor", reaction="the throne rocks still", sound="the thud"),
    "2.5i": T("I", "Insert: **Sofía's hand (pearl bracelet, ponytail tip) unclips the HR card from the robot's chest** "
                   "(canon pinch)", sound="a clip"),
    "3.4a": None,                              # filled from 3.4 (the line stays here)
    "3.4b": T("I", "Insert: **Don's fingertip presses the green APPROVE button** under the readable panel (canon "
                   "tap_insert)", sound="a beep"),
    "6.3a": T("W · W", "Father, standing by the throne, turns to Don; **Sofía and the robot in the throne turn to Don**",
              "—", "—", "—"),
    "6.3b": T("E · M", "**The Client, Pam's mug still on his finger, and Pam turn to Don** (off left)", "—", "—", "—"),
    "7.1a": T("W · W", "The room empty. Don, by the throne's left, has picked up **the report's spilled tail**, folded "
                       "once: **eyes down on it, then up to REVIEW · TOMORROW on the crown: pleased** (the work or the "
                       "chair? the chair)", sound="paper"),
    "7.1b": T("T · MC", "Across the throne, too lazy to sit up: **his heel feels for the red lever, a finger short; "
                        "finds it, presses**: the throne tips back properly and springs up; he stays on, quietly "
                        "pleased; the report's paper as his blanket, the REVIEW · TOMORROW tag on the crown above him, chin down, eyes shut (no fall: one fall per loop, 1.1b)",
              sound="a shoe scrape; a precise click; expensive leather creak; paper"),
}


def build():
    TEXT, STAGE, CHANGES, order = v7.build()
    TEXT, STAGE, CHANGES = copy.deepcopy(TEXT), copy.deepcopy(STAGE), copy.deepcopy(CHANGES)
    new_order = []
    for sid in order:
        if sid in SPLIT:
            for child, cam, _, takes in SPLIT[sid]:
                TEXT[child] = copy.deepcopy(TXT.get(child) or TEXT[sid])
                STAGE[child] = copy.deepcopy(STAGE[sid]); STAGE[child]["cam"], STAGE[child]["size"] = cam, SIZE[cam]
                new_order.append(child)
            CHANGES.setdefault(SPLIT[sid][-1][0], {}).update(CHANGES.pop(sid, {}))   # the state change lands on the
            TEXT.pop(sid); STAGE.pop(sid)                                            # last part
        else:
            new_order.append(sid)
        for child, (cam, _, after) in ADD.items():
            if sid == after:
                TEXT[child] = copy.deepcopy(TXT[child]); STAGE[child] = st(cam, [])
                new_order.append(child)
    # 3.4a keeps the line and the picture of 3.4, as a close
    TEXT["3.4a"]["setup"] = "C · MC"
    TEXT["3.4a"]["picture"] = ("Close: Don beside the machine, hands down, **eyes on Father, not on the panel**: "
                               "\"Approved.\" (his press is the insert 3.4b)")
    STAGE["3.4b"].update(cast=[], peak=False, don="-", client=None)
    STAGE["2.5i"].update(cast=[])
    STAGE["6.3a"].update(cast=["father", "don", "sofia", "robot"], client=None)
    STAGE["6.3b"].update(cast=["client", "pam"], client="C", don="-")
    STAGE["1.1c"].update(cast=["don", "robot"])
    STAGE["1.1b"].update(cast=["don"])
    STAGE["7.1a"].update(cast=["don"])
    # the texts as board v4
    TEXT["1.7"]["picture"] = ("Father, deadpan, **hops** for the ticket's cord on the crown (he is not tall), pulls "
                              "it down to his height and turns it: **TOMORROW → TODAY** (three keys: the hop, the "
                              "pull, the turn)")
    TEXT["2.3"]["picture"] = "**Sofía still in the throne**; " + TEXT["2.3"]["picture"]
    TEXT["3.1"].update(setup="I", picture=("Insert low on the tape: **Don's shoes step over his own tape** (the yellow "
                                           "line) toward the counter; the cheap chair's feet on the tape behind (Father's "
                                           "side)"))
    STAGE["3.1"].update(cam="I", size="I")
    TEXT["3.7"]["picture"] = TEXT["3.7"]["picture"].replace(
        "the mug upright in his fist, not a drop spilled. **Cut-in:** his fist round the mug",
        "the mug hanging upright **on one hooked finger**, not a drop spilled. **Cut-in:** the mug on his finger "
        "(the Client's hands: Gemini cut-outs, canon row \"Mug on a finger\")")
    TEXT["3.7"]["picture"] = TEXT["3.7"]["picture"].replace("closes round the mug in the air",
                                                            "hooks the mug's handle in the air")
    TEXT["4.2"]["picture"] = TEXT["4.2"]["picture"].replace("the Client's fist round the caught mug",
                                                            "the caught mug on the Client's hooked finger")
    TEXT["4.2b"]["picture"] = ("Father, **standing at the Client's left** (his chair empty in front), says it with **a "
                               "barely visible smile, for the Client only**. Don, at the machine, **thinks it was "
                               "about him**: he beams at Father. Father doesn't look at him. **Don looks down at his "
                               "own palms**")
    TEXT["5.10"]["picture"] = ("Don, **at the throne's left**, smiling proudly at Father across it: **his palm on the "
                               "back's gold edge, he tilts it back** to show it")
    for sid in ("6.1", "6.4", "6.5", "6.6", "6.7", "6.7b", "6.9"):
        TEXT[sid]["picture"] += " (K2's staging: Father standing by the throne's right, his empty chair on its mark)"
    TEXT["6.10b"]["picture"] = ("He folds his chair and leaves with it **and the report**, the invoice in his pocket. "
                                "**The spilled tail of the report stays on the floor**")
    TEXT["7.2"]["picture"] = "**= 1.1a (the same drawing):** the gripper on the same knob → frame 0"
    # the props: frame 0's ticket on the crown (Tomas's grill pick A); no caster wedge; no card pull
    v5.START["tag"] = "crown TOMORROW"
    CHANGES["1.1a"] = {}
    CHANGES["1.1b"] = dict(paper="floor", don_pose="sliding")
    CHANGES["7.1a"] = dict(spill="none")                 # he picks up the tail (7.1a's text)
    CHANGES["7.1b"] = dict(tag="crown TOMORROW", paper="on Don", don_pose="asleep across")
    CHANGES["7.2"] = {}                                   # board v4: frame 0 shows the gripper, not the screen
    v5.K1_SHOWS = tuple(p for p in v5.K1_SHOWS if p != "screen")
    v5.K1_HIDES["screen"] = ("board v4: the robot is behind the throne in K1, only its gripper shows (its screen is "
                             "seen in 1.1c's push-in)")
    return TEXT, STAGE, CHANGES, new_order


def timing4(order):
    tm3 = json.load(open(v7.TIMING3))
    old = {s["shot"]: s for s in tm3["shots"]}
    parent = {c: (p, share, takes) for p, kids in SPLIT.items() for c, _, share, takes in kids}
    shots, t = [], 0.0
    for sid in order:
        if sid in parent:
            p, share, takes = parent[sid]
            s = copy.deepcopy(old[p]); s["shot"] = sid
            if not takes:
                s.update(takes=[], picks=[], take_at=[], line=None)
                s["len"] = round(old[p]["len"] * share, 2)
            else:
                s["len"] = round(max(old[p]["len"] * share, (s["take_at"][-1] if s.get("take_at") else 0) + 0.6), 2)
        elif sid in ADD:
            s = dict(scene="", shot=sid, script=None, picture="", line=None, takes=[], picks=[], take_at=[],
                     run_on=None, duck={}, longer=0, len=ADD[sid][1])
        else:
            s = copy.deepcopy(old[sid])
        s["len"] = round(s["len"] + EXTRA.get(sid, 0.0), 2)
        s["start"] = round(t, 2); t += s["len"]
        shots.append(s)
    return dict(total=round(t, 2), from_v3=tm3["total"], shots=shots)


def main():
    if not v5.selftest():
        print("a check misses its planted fault: not trusted"); return False
    TEXT, STAGE, CHANGES, order = build()
    tm = timing4(order)
    json.dump(tm, open(TIMING4, "w"), indent=1)
    v7.install(TEXT, STAGE, CHANGES, order)
    v5.TIMING = TIMING4
    res = dict(lines=v5.check_lines(tm), loop=v5.check_loop(), tape=v5.check_tape(), props=v5.check_props())
    ok = True
    for k, bad in res.items():
        print("%-6s %s" % (k, "PASS" if not bad else "FAIL"))
        for b in bad:
            print("    " + b)
        ok = ok and not bad
    keep = v7.OUT
    v7.OUT = OUT
    v7.EST.clear()
    try:
        v7.script_v7(dict(tm, from_v2=tm["from_v3"]), order)
    finally:
        v7.OUT = keep
    s = open(OUT).read()
    s = s.replace("# Approved.: script v7 (GENERATED by `src/rv_scenes7.py`, a delta on script v6; do not edit by hand)",
                  "# Approved.: script v8 (GENERATED by `src/rv_scenes8.py`, a delta on script v7: board v4 as built; "
                  "do not edit by hand)")
    a = s.index("Script v6 + the v2 dialogue"); b = s.index("## Act I")
    s = s[:a] + ("Script v7 + board v4 as built (14-15 Dec). **%d shots, %.1f s** (v7: 52 shots, %.1f s), **14 lines**. "
                 "Cameras: the six cameras v3 (`rv_set_bp.CAMS_V3`), C = a close, I = an insert. Timing "
                 "`rv_timing_v4.json`. NIGHT v6 locked (15 Dec).\n\n"
                 "**Split in v8 (where the camera changes):** 1.1 → 1.1a (frame 0: the gripper on the lever) + 1.1c "
                 "(push-in: the robot peeks, presses) + 1.1b (L: the fall); 3.4 → 3.4a (close, the line) + 3.4b "
                 "(insert: the press); 6.3 → 6.3a + 6.3b (Tomas A); 7.1 → 7.1a + 7.1b (the heel gag, +0.8 s). "
                 "**New:** 2.5i (Sofía takes the HR card). **Changed:** frame 0's ticket on the crown (no caster "
                 "wedge, no card pull); 1.7 the hop and the cord; 2.3 Sofía still in the throne; 3.1 an insert on "
                 "the tape; 3.7 / 4.2 the mug on the Client's hooked finger (Gemini cut-outs, canon); 4.2b Father "
                 "standing; 5.10 from the throne's left; act VI on K2's staging (Father standing, his empty chair on "
                 "its mark); 6.10b he leaves with the chair and the report; 7.2 = 1.1a. **K1 hides the screen** "
                 "(only the gripper shows; the screen is seen in 1.1c).\n\n"
                 % (len(order), tm["total"], tm["from_v3"])) + s[b:].replace("Timing `rv_timing_v3.json`", "Timing `rv_timing_v4.json`")
    open(OUT, "w").write(s)
    print("wrote", OUT, "| %d shots, %.1f s (v7 %.1f s)" % (len(order), tm["total"], tm["from_v3"]))
    return ok


if __name__ == "__main__":
    sys.exit(0 if main() else 1)
