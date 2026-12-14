"""Approved. (episode 16): script v7, a delta on script v6 (14 Dec).

Sources, in this order: script v6 (rv_scenes6: the S1 picks), the v2 dialogue (Tomas's /grill-me picks, process §7:
opening A, Father's lines A, Don Act V A, climax A, "Good hands." A, Dad bigger A: no name card), and the shot plan v1
(`the-review-shotplan-v1.md`; 1.4a on the low camera LL, Tomas 14 Dec, Tomas "1 gerai 2 gerai 3 gerai 4 gerai"): every shot on one of the six cameras v3
(W R T L E D) or an insert (I); the chair gag in L; the needle's walk in inserts, red at 6.9b.

The new lines have no takes yet (the takes are the next step): their shots carry an ESTIMATED length (EST, below),
the lines check lists them as pending, by name, and nothing else is excused. rv_scenes and rv_scenes6 are not changed.

  python3 rv_scenes7.py   ->  ../the-review/rv_timing_v3.json, ../the-review/the-review-script-v7.md
"""
import copy
import json
import os
import re
import sys

import rv_scenes as v5
import rv_scenes6 as v6

EP = v5.EP
TIMING3 = os.path.join(EP, "rv_timing_v3.json")
OUT = os.path.join(EP, "the-review-script-v7.md")

SIZE = {"LL": "M", "W": "W", "R": "M", "T": "MC", "L": "M", "E": "M", "D": "M", "I": "I"}

# the shot plan v1's order and cameras (the-review-shotplan-v1.md); "+" marks a shot new in v7
PLAN = [
    ("1.1", "T"), ("1.2", "L"), ("1.3", "D"), ("+1.4a", "LL"), ("+1.4b", "L"), ("1.5", "I"), ("1.6", "L"), ("1.7", "T"),
    ("2.1", "W"), ("2.3", "W"), ("2.4", "I"), ("2.5", "R"), ("2.6", "R"),
    ("3.1", "E"), ("3.2", "E"), ("3.3", "I"), ("3.4", "E"), ("3.5", "I"), ("3.6", "E"), ("3.7", "E"), ("3.8", "I"),
    ("3.9", "L"),
    ("4.2", "I"), ("+4.2b", "E"), ("4.4", "D"),
    ("5.1", "R"), ("5.2", "L"), ("5.3", "L"), ("5.4", "I"), ("5.6", "I"), ("5.7", "T"), ("5.8", "I"), ("+5.8b", "T"),
    ("5.9", "L"), ("5.10", "W"), ("5.11", "L"), ("+5.11b", "I"),
    ("6.1", "W"), ("6.2", "T"), ("6.3", "L"), ("6.4", "T"), ("6.5", "T"), ("6.6", "T"), ("6.7", "T"), ("6.8", "W"),
    ("+6.7b", "T"), ("6.9", "W"), ("+6.9b", "I"), ("+6.10a", "T"), ("+6.10b", "L"),
    ("7.1", "W"), ("7.2", "T"),
]
CUT_V7 = ["1.4", "4.1", "4.3", "6.10"]          # 1.4 and 6.10 split into a/b; 4.1 cut (no card); 4.3 folded into 4.2b

# estimated lengths (no take yet): ~2.6 words/s per line, 0.25 s between two speakers, the action's own hold
EST = {"1.4a": 2.6, "1.4b": 2.4, "4.2b": 1.8, "5.8b": 1.4, "5.10": 2.1, "5.11b": 0.7, "6.7b": 1.4, "6.9b": 0.7,
       "6.10a": 0.9, "6.10b": 1.3}
TAKES7 = os.path.join(os.path.dirname(os.path.abspath(__file__)), "rv_voices", "takes7", "takes_v7.json")
# the takes picked 14 Dec (rv_voices7: Tomas "you choose"), in speaking order per shot; with them the shot's length is
# the lead (0.15) + the takes + 0.25 between two speakers + the tail (0.35), never shorter than its action needs (EST)
SHOT_TAKES = {"1.4a": ["1.4a_don", "1.4a_father"], "1.4b": ["1.4b_don", "1.4b_father"], "4.2b": ["4.2", "4.2b_don"],
              "5.8b": ["5.8b_don"], "5.10": ["5.10_don"], "6.7b": ["6.7b_don"]}
PENDING_V1 = {"1.4a": ["DON", "FATHER"], "1.4b": ["DON", "FATHER"], "4.2b": ["DON"], "5.8b": ["DON"], "5.10": ["DON"],
           "6.7b": ["DON"]}
PENDING = {} if os.path.exists(TAKES7) else PENDING_V1


def line(*pairs):
    return " / ".join('**%s: "%s"**' % p for p in pairs)


def T(setup, picture, line_="—", reaction="—", sound="—"):
    return dict(setup=setup, picture=picture, reaction=reaction, line=line_, sound=sound)


def st(cam, cast, don="-", client=None, peak=False, cross=None):
    return v5.st(cam, SIZE[cam], cast, don, client, peak, cross)


NEW_TEXT = {
    "1.4a": T("LL · M", "Polished shoes and the burgundy hem walk in, mid-step, and **stop over Don** on the floor, his cup "
                       "still up: **Father, standing, the largest thing in the frame**, his folded chair under his arm. "
                       "Behind, at the frame's left edge, the robot hooks the tag (REVIEW · TOMORROW) back on the crown",
              line(("DON", "Good evening, Dad."), ("FATHER", "Review.")), "Don's cup comes down slowly",
              "the shoes stop"),
    "1.4b": T("L · M", "**Father unfolds the cheap folding chair on the tape**; it rocks on its short leg. Don, still "
                       "flat, looks up at him",
              line(("DON", "...Tomorrow?"), ("FATHER", "Yesterday too.")), "—", "the chair clacks open, rocks"),
    "4.2b": T("E · M", "Father, beside the Client, says it with **a barely visible smile, for the Client only**. Don, at "
                       "the desk's left end, **thinks it was about him**: he beams at Father. Father doesn't look at him. "
                       "**Don looks down at his own hands**",
              line(("FATHER", "Good hands."), ("DON", "Thank you, Dad.")), "0.6 s on Don's hands", "—"),
    "5.8b": T("T · MC", "Don, by the throne, nods at the robot's numbers like an investor", line(("DON", "Excellent margins.")),
              "—", "—"),
    "5.11b": T("I", "The machine's dial: **the needle in the orange**, nobody looking", sound="a low gurgle"),
    "6.7b": T("T · MC", "After the silence, **fearful**, Don's eyes up to Father (his shoulder at the frame's right edge)",
              line(("DON", "...Tomorrow?")), "—", "—"),
    "6.9b": T("I", "The machine's dial: **the needle in the red**; the machine shudders; nobody looks",
              sound="the gurgle, louder"),
    "6.10a": T("T · MC", "**Father, saying nothing, turns the tag at the crown: REVIEW · TODAY → REVIEW · TOMORROW**",
               sound="tag flick"),
    "6.10b": T("L · M", "He folds his chair and leaves with the report, the invoice in his pocket. **The spilled tail of "
                        "the report stays on the floor**", reaction="Don watches him go", sound="chair clack; steps"),
}
NEW_STAGE = {
    "1.4a": st("LL", ["father", "don", "robot"], "L"),       # LL: the low camera (Tomas 14 Dec)
    "1.4b": st("L", ["father", "don"], "L"),
    "4.2b": st("E", ["don", "father", "client"], "L", client="C"),
    "5.8b": st("T", ["don"], "L"),
    "5.11b": st("I", []),
    "6.7b": st("T", ["don", "father"], "L", peak=True),
    "6.9b": st("I", []),
    "6.10a": st("T", ["father"]),
    "6.10b": st("L", ["father", "don"], "L"),
}


def build():
    """v6's records, then v7: cameras, the new shots, the cuts, the lines and the prop changes."""
    v6.amend()
    TEXT, STAGE, CHANGES = copy.deepcopy(v6.TEXT), copy.deepcopy(v6.STAGE), copy.deepcopy(v6.CHANGES)
    TEXT.update(NEW_TEXT); STAGE.update(NEW_STAGE)
    for sid in CUT_V7:
        TEXT.pop(sid, None); STAGE.pop(sid, None)
    # the cameras: every kept shot on its plan camera
    for sid, cam in PLAN:
        sid = sid.lstrip("+")
        TEXT[sid]["setup"] = cam if cam == "I" else "%s · %s" % (cam, SIZE[cam])
        STAGE[sid]["cam"], STAGE[sid]["size"] = cam, SIZE[cam]
    # the rewrites the plan and the dialogue ask for
    TEXT["1.5"]["picture"] = TEXT["1.5"]["picture"].replace("a washer between its fingers",
                                                            "a sheet folded four times between its fingers")
    TEXT["1.5"]["sound"] = "a paper crunch"
    TEXT["3.3"]["picture"] += "; **the needle in the green**"
    TEXT["5.10"].update(line=line(("DON", "Executive infrastructure.")))
    TEXT["5.11"]["picture"] = "Father, seated, **the report in his hands**. Doubt"
    TEXT["6.3"]["picture"] = TEXT["6.3"]["picture"].replace("Father turns to Don.", "Father, in his chair, turns to Don.")
    TEXT["7.1"]["sound"] = "the machine's gurgle, far off"
    STAGE["6.3"].update(cast=["father", "don", "sofia", "robot", "client"], client="C")
    STAGE["1.6"].update(client="C")
    STAGE["3.1"].update(cast=["don", "father", "client"], client="C")
    STAGE["3.4"].update(cast=["don", "father", "client"], client="C")
    STAGE["3.9"].update(cast=["don", "father"])
    STAGE["5.2"].update(cast=["robot", "father", "don"], don="L")
    STAGE["6.2"].update(cast=["robot", "father"], don="-")
    STAGE["5.10"].update(cast=["don"], don="L")
    # the props: no card; the tag and the chair as the plan; the needle in its inserts
    CHANGES.pop("4.1", None)
    CHANGES["1.4a"] = dict(tag="crown TOMORROW")
    CHANGES["1.4b"] = dict(chair="open, short leg up")
    CHANGES.pop("1.4", None)
    CHANGES["5.11"] = {}
    CHANGES.pop("5.11")
    CHANGES["5.11b"] = dict(needle="orange")
    CHANGES["6.9b"] = dict(needle="red")
    CHANGES["7.1"].pop("needle", None)
    CHANGES.pop("6.10", None)
    CHANGES["6.10a"] = dict(tag="crown TOMORROW")
    CHANGES["6.10b"] = dict(chair="gone", invoice="gone")
    catch_standing(TEXT, STAGE)
    order = [s.lstrip("+") for s, _ in PLAN]
    TEXT = {k: TEXT[k] for k in order}
    STAGE = {k: STAGE[k] for k in order}
    return TEXT, STAGE, CHANGES, order


def catch_standing(TEXT, STAGE):
    """Tomas, 14 Dec ("o kodėl klientas guli? ... A"): one lying figure per episode (Don's fall is the 0:01 joke); the
    Client catches the mug STANDING, one-handed, without looking. The dive failed the outside visual audit (3/10), three
    motion-test versions (M2) and three board v4 tries; R6 ("why does he drop before the steam?") closes with it."""
    TEXT["3.7"]["picture"] = ("**Three keys, cause then effect in one frame each.** **a:** the machine shakes; Pam's mug "
                              "tips off the counter's edge; the Client, at the desk's left front, is not looking at it. "
                              "**b:** his hand shoots out low and **closes round the mug in the air**, his eyes still "
                              "elsewhere. **c:** a jet of steam with a hiss passes an inch from his head as he tips it "
                              "aside; the mug upright in his fist, not a drop spilled. **Cut-in:** his fist round the mug")
    STAGE["3.7"].update(cast=["client", "pam"], client="C")
    TEXT["4.2"].update(picture=("**Insert (Tomas 14 Dec, A):** the Client's fist round the caught mug, not a drop "
                                "spilled; **Father's fingertip comes in from the frame's left edge and stops just apart "
                                "from it** (point_t). The praise is for the hands; the line is in 4.2b (lesson 266)"),
                       line="—", reaction="—", sound="—")
    STAGE["4.2"].update(cast=[], client=None, peak=True)
    TEXT["6.3"]["picture"] = TEXT["6.3"]["picture"].replace("the Client's eyes over the counter's edge",
                                                            "the Client at the desk's end")
    TEXT["1.6"]["picture"] = ("Father sits and **leans hard to one side**; the chair doesn't budge. His eyes go to the "
                              "gold throne. Don, still flat, watches him (the Client is back at the desk after 1.5)")
    STAGE["1.6"].update(cast=["father", "don"], don="L", client=None)
    for key, rows in list(v6.HANDS.items()):                 # the hands table: the catch is a fist (canon row: a glass
        if key.startswith(("3.7", "4.2")):                   # whose long axis runs along the forearm), not a palm hold
            v6.HANDS[key] = [(w, sd, "fist" if j == "saucer_hold" else j, "fist" if r == "saucer_hold" else r)
                             for (w, sd, j, r) in rows]
        if key == "1.6":
            v6.HANDS[key] = [r for r in rows if r[0] != "client"]


def timing3(order):
    tm = json.load(open(v6.TIMING2))
    old = {s["shot"]: s for s in tm["shots"]}
    shots, t = [], 0.0
    for sid in order:
        s = dict(old.get(sid, dict(scene="", shot=sid, script=None, picture="", line=None, takes=[], picks=[],
                                   take_at=[], run_on=None, duck={}, longer=0)))
        if sid in PENDING:
            s.update(takes=[], picks=[], take_at=[], line=None, est=True)
            s["len"] = EST.get(sid, s.get("len", 1.0))
        elif sid == "4.2" and not PENDING:                    # the insert: its line went to 4.2b (lesson 266)
            s.update(takes=[], picks=[], take_at=[], line=None)
            s["len"] = 1.2
        elif sid in SHOT_TAKES and not PENDING:
            meta = json.load(open(TAKES7))
            at, cur = [], 0.15
            for i, k in enumerate(SHOT_TAKES[sid]):
                at.append(round(cur, 2)); cur += meta[k]["len"] + (0.25 if i + 1 < len(SHOT_TAKES[sid]) else 0.0)
            s.update(takes=list(SHOT_TAKES[sid]), picks=[meta[k]["pick"] for k in SHOT_TAKES[sid]], take_at=at,
                     est=False)
            s["len"] = round(max(cur + 0.35, 0.8), 2)
        else:
            s["len"] = EST.get(sid, s.get("len", 1.0))
        s["start"] = round(t, 2); t += s["len"]
        shots.append(s)
    return dict(total=round(t, 2), from_v2=tm["total"], shots=shots, estimated=sorted(EST))


def install(TEXT, STAGE, CHANGES, order):
    v5.TEXT.clear(); v5.TEXT.update(TEXT)
    v5.STAGE.clear(); v5.STAGE.update(STAGE)
    v5.CHANGES.clear(); v5.CHANGES.update(CHANGES)
    v5.ORDER[:] = order
    v5.TIMING = TIMING3
    if not PENDING:
        v5.TAKES = TAKES7
    v5.START.pop("card", None)                                 # the name card is gone (Dad bigger A)
    v5.K1_HIDES.pop("card", None)


def script_v7(tm, order):
    times = {s["shot"]: s for s in tm["shots"]}
    acts = {"1": "Act I · midnight and the review", "2": "Act II · the chair", "3": "Act III · the coffee",
            "4": "Act IV · good hands", "5": "Act V · the robot's numbers", "6": "Act VI · approval",
            "7": "Act VII · back to frame 0"}
    n_lines = sum(len(v5.SPEAKER.findall(v5.TEXT[s]["line"])) or (1 if '"' in v5.TEXT[s]["line"] and
                  "animatic" not in v5.TEXT[s]["line"] else 0) for s in order)
    out = ["# Approved.: script v7 (GENERATED by `src/rv_scenes7.py`, a delta on script v6; do not edit by hand)", "",
           "Script v6 + the v2 dialogue (process §7) + the shot plan v1 (`the-review-shotplan-v1.md`). **%d shots, "
           "%.1f s** (v6: 47 shots, %.1f s), **%d lines**. Cameras: the six cameras v3 (`rv_set_bp.CAMS_V3`), I = "
           "an insert. **Est.**: a shot whose line has no take yet; its length is an estimate until the takes step "
           "(the lines check lists them as pending). Timing `rv_timing_v3.json`." %
           (len(order), tm["total"], tm["from_v2"], n_lines), "",
           "**Cut or folded in v7:** 1.4 → 1.4a + 1.4b; 4.1 cut (no name card); 4.3 folded into 4.2b; 6.10 → 6.10a + "
           "6.10b. **New:** 1.4a, 1.4b, 4.2b, 5.8b, 5.11b, 6.7b, 6.9b, 6.10a, 6.10b. **Changed:** 1.5 the paper, not "
           "a washer; 3.3 the needle in the green; 5.10 \"Executive infrastructure.\" (was \"It reclines.\"); 5.11 the "
           "report, no card; the needle's walk only in inserts (3.3 G, 3.5 Y, 5.11b O, 6.9b R).", ""]
    cur = None
    for sid in order:
        a = sid.split(".")[0]
        if a != cur:
            cur = a
            out += ["", "## " + acts[a], "", "| Shot | Start | Len | Camera | Picture | Reaction | Line | Sound |",
                    "|---|---|---|---|---|---|---|---|"]
        t, s = v5.TEXT[sid], times[sid]
        mm, ss = divmod(s["start"], 60)
        ln = "%.2f%s" % (s["len"], " est." if (sid in EST and s.get("est", sid not in SHOT_TAKES)) else "")
        out.append("| %s | %d:%04.1f | %s | %s | %s | %s | %s | %s |" % (sid, mm, ss, ln, t["setup"], t["picture"],
                   t["reaction"], t["line"], t["sound"]))
    out += ["", "## Lines (%d)" % n_lines, "", "| Shot | Speaker | Line | Take |", "|---|---|---|---|"]
    for sid in order:
        for who, txt in re.findall(r'\*\*([A-ZÁÉÍÓÚ ]+): "([^"]+)"\*\*', v5.TEXT[sid]["line"]):
            out.append("| %s | %s | \"%s\" | %s |" % (sid, who.title(), txt,
                       "**pending**" if sid in PENDING else ("v7 take" if sid in SHOT_TAKES else "kept (v6)")))
    sts = v5.states()
    props = list(v5.START)
    out += ["", "## The staging and the props (generated)", "",
            "| Shot | Camera · size | In frame | Don | Client | " + " | ".join(props) + " |",
            "|---" * (5 + len(props)) + "|",
            "| start | | | | | " + " | ".join(v5.START[p] for p in props) + " |"]
    for sid in order:
        s_ = v5.STAGE[sid]; ch = v5.CHANGES.get(sid, {})
        cells = ["**%s**" % sts[sid][p] if p in ch else "·" for p in props]
        out.append("| %s | %s · %s | %s | %s | %s | %s |" % (sid, s_["cam"], s_["size"], ", ".join(s_["cast"]) or "—",
                   s_["don"], s_["client"] or "—", " | ".join(cells)))
    out += ["", "Bold: the shot where the state changes; · as before. K1 hides: " +
            "; ".join("%s (%s)" % kv for kv in v5.K1_HIDES.items()) + ".",
            "", "The protect list, the comic mechanism and the prose of script v4–v6 stand; where they name a cut "
            "shot, the card or a cut line, this script wins."]
    open(OUT, "w").write("\n".join(out) + "\n")


def main():
    if not v5.selftest():
        print("a check misses its planted fault: not trusted"); return False
    TEXT, STAGE, CHANGES, order = build()
    tm = timing3(order)
    json.dump(tm, open(TIMING3, "w"), indent=1)
    install(TEXT, STAGE, CHANGES, order)
    pend = []
    lines_bad = []
    for b in v5.check_lines(tm):
        m = re.match(r"([\d.]+[ab]?): a line with no take", b)
        if m and m.group(1) in PENDING:
            pend.append(m.group(1))
        else:
            lines_bad.append(b)
    res = dict(lines=lines_bad, loop=v5.check_loop(), tape=v5.check_tape(), props=v5.check_props())
    ok = True
    for k, bad in res.items():
        print("%-6s %s" % (k, "PASS" if not bad else "FAIL"))
        for b in bad:
            print("    " + b)
        ok = ok and not bad
    print("pending takes (by name, not excused otherwise): " + ", ".join(pend))
    if sorted(pend) != sorted(PENDING):
        print("    PENDING and the lines check disagree:", sorted(set(pend) ^ set(PENDING))); ok = False
    script_v7(tm, order)
    n_est = sum(1 for s in tm["shots"] if s["shot"] in EST and s.get("est", s["shot"] not in SHOT_TAKES))
    print("wrote", OUT, "| %d shots, %.1f s (%d lengths still estimated: shots without a line)" % (len(order), tm["total"], n_est))
    return ok


if __name__ == "__main__":
    sys.exit(0 if main() else 1)
