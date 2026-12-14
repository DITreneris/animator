"""Approved. (episode 16): script v6, the S1 picks applied to the scene file as a delta (14 Dec).

Tomas 14 Dec, stop S1 ("All A", the-review-chain-v1.md): D4 A, the REVIEW ticket hangs at the crown where the price hung
(E15 as built: da_split.review_front(), "replace the tag, not two"), no $49,999 and no "There it is."; D5 A, the trim
plus "I usually delegate." and "We'll be in touch." cut; D6 A, the concept's card nudge in 4.1; D7 A, people's name
badges off (E15's ds.no_badges(); a drawing flag, noted here, nothing in the records).

rv_scenes.py stays as it was (script v5 and rv_timing_v1.json rebuild unchanged). This module copies its records,
applies the delta below, runs the same four checks with their self-test, and writes:

  python3 rv_scenes6.py   ->  ../the-review/rv_timing_v2.json   (the takes kept where they were in their shots)
                              ../the-review/the-review-script-v6.md
"""
import copy
import json
import os
import re
import sys

import rv_scenes as v5

EP = v5.EP
TIMING2 = os.path.join(EP, "rv_timing_v2.json")
OUT = os.path.join(EP, "the-review-script-v6.md")

TEXT = copy.deepcopy(v5.TEXT)
STAGE = copy.deepcopy(v5.STAGE)
v5_STAGE = copy.deepcopy(v5.STAGE)                             # v5's staging, kept for board keys of folded shots
CHANGES = copy.deepcopy(v5.CHANGES)
HANDS = copy.deepcopy(v5.HANDS)
START = dict(v5.START)

CUT = ["2.2", "2.7", "3.10", "4.5", "5.5"]                    # folded into a neighbour or cut (chain v1 §d)
LEN = {"1.3": 0.9, "1.5": 0.8, "1.6": 0.8, "2.1": 1.4, "2.5": 1.2, "3.1": 0.8, "3.2": 1.2, "3.3": 1.8, "3.5": 0.7,
       "3.9": 1.0, "4.1": 2.0, "4.3": 0.8, "5.9": 1.0, "5.11": 1.0, "6.3": 0.8, "6.7": 1.2, "6.9": 1.2, "6.10": 1.4,
       "7.1": 1.8}
NO_LINE = ["2.5", "3.2", "5.9"]                                # D5 A (two lines), D4 A ("There it is.")
DEVIATIONS = [
    "3.1 kept at 0.8 s instead of cut: the tape check fails without it (Don must be seen crossing to the counter; "
    "the crossing back is 3.9)",
    "3.3 trimmed to 1.8 s, not 1.2: the panel's take (1.42 s at 0.3) must end inside its shot",
    "5.5 folded into 5.4 (not 5.3): the insert shows the invoice before it is pocketed, so the pocketing ends the insert",
    "5.9 kept as a 1.0 s silent shot: Father straightens and looks up at the throne, which sets up \"It reclines.\" "
    "(D4 A asks for that look)",
    "6.8 kept after 6.7 at 0.8 s: the silence runs 2.0 s across 6.7 (1.2) and 6.8 (0.8), as chain v1 §d proposes",
]


def amend():
    for sid in CUT:
        TEXT.pop(sid); STAGE.pop(sid); CHANGES.pop(sid, None); HANDS.pop(sid, None)
    for sid in NO_LINE:
        TEXT[sid]["line"] = "—"
    T = lambda sid, **kw: TEXT[sid].update(kw)

    # D4 A: the REVIEW ticket at the crown, where E15 left it; the price is not drawn
    T("1.4", picture=TEXT["1.4"]["picture"].replace("back on the throne's back by its string",
                                                     "back on the crown by its string, where E15 left it"))
    T("1.7", picture="The ringed hand turns the tag at the crown: **REVIEW · TOMORROW → REVIEW · TODAY**. **Father "
                     "himself is in the close, his arm out to the tag** (whose hand: 3/3 unsure)")
    T("6.10", picture=TEXT["6.10"]["picture"].replace("Father turns the tag:", "Father turns the tag at the crown:"))
    T("7.1", picture=TEXT["7.1"]["picture"].replace("Don unhooks the tag,", "Don unhooks the tag from the crown,"))
    for sid, ch in CHANGES.items():
        if ch.get("tag", "").startswith("back "):
            ch["tag"] = "crown " + ch["tag"][5:]
    T("5.9", picture="Father **straightens in his cheap chair**; his eyes go up to the gold throne (the REVIEW "
                     "ticket at the crown). No price: he weighs the robot's $0 against the chair",
      reaction="0.5 s", sound="the chair creaks now")

    # Act II folded (2.2 into 2.1; 2.7 into 2.6)
    T("2.1", picture="Don scrambles up. Sofía is quicker: she sits in the throne, chin up, legs crossing. **Father "
                     "raises his palm to her: no.** She rises, smoothing her skirt, **her eyes already on the robot**",
      reaction="—")
    T("2.6", picture=TEXT["2.6"]["picture"] + "; it rolls off to its corner, the report still in its gripper",
      reaction="0.5 s, Don watches it go, pleased")
    T("2.5", reaction="the robot looks at the corner; her pointing finger says it (no line)")

    # Act III
    T("3.2", picture=TEXT["3.2"]["picture"] + ". He turns to Father, proud (no line)")
    T("3.9", reaction="Father doesn't touch it, his eyes on the cup, then away; 0.6 s")

    # D6 A: the card nudge, in 4.1, two keys
    T("4.1", picture=TEXT["4.1"]["picture"] + ". **Don, petty, nudges the card crooked with one finger; Father "
                                              "straightens it with one finger without looking**")
    HANDS["4.1"] = HANDS.pop("4.1")                            # key a (Father props it, as v5) stays
    HANDS["4.1b"] = v5._h("don: -, point; father: -, point")   # key b: the two fingertips (rows to confirm at P4)

    # Act V: the invoice is pocketed at the end of its insert
    T("5.4", picture=TEXT["5.4"]["picture"] + "; Father's fingers fold it into his inside pocket")
    CHANGES["5.4"] = dict(invoice="Father's pocket")
    CHANGES["5.3"] = dict(invoice="Father's hand")
    HANDS["5.4"] = v5._h("father: pinch, -")

    # Act VI: the silence across 6.7 and 6.8
    T("6.7", reaction="**the silence starts: 2.0 s across 6.7 and 6.8, never trimmed**")
    T("6.8", picture="Sofía adjusts her new HR card (a cut-away inside the silence)", reaction="the silence ends")


def timing2():
    tm = json.load(open(v5.TIMING))
    shots, t = [], 0.0
    for s in tm["shots"]:
        sid = s["shot"]
        if sid in CUT:
            continue
        s = dict(s)
        if sid in NO_LINE:
            s.update(takes=[], picks=[], take_at=[], line=None)
        s["len"] = LEN.get(sid, s["len"]); s["start"] = round(t, 2); t += s["len"]
        shots.append(s)
    return dict(total=round(t, 2), script_total=tm["script_total"], shots=shots, from_v1=tm["total"])


def install():
    """point rv_scenes' checks at the v6 records (the checks read the module's globals)."""
    v5.TEXT.clear(); v5.TEXT.update(TEXT)
    v5.STAGE.clear(); v5.STAGE.update(STAGE)
    v5.CHANGES.clear(); v5.CHANGES.update(CHANGES)
    v5.ORDER[:] = list(TEXT)
    v5.TIMING = TIMING2
    v5.HANDS = HANDS


def script_v6(tm):
    v5.TEMPLATE_ROWS = None
    out = OUT + ".tmp"
    v5.script_v5(tm, out)
    body = open(out).read(); os.remove(out)
    body = body.split("\n", 4)[4]                              # v5's own title and its timing note, replaced below
    keep = []
    for ln in body.split("\n"):
        m = re.match(r"\| (\d\.\d+) \| \d:\d\d", ln)
        if m and m.group(1) in CUT:
            continue                                           # a cut shot's row (the template still has it)
        if re.match(r"\| (2\.5|3\.2|5\.9) \| (Sofía|Don|Father) \|", ln):
            continue                                           # a cut line's row in the lines table
        keep.append(ln.replace("## Lines (11)", "## Lines (8)"))
    head = ("# Approved.: script v6 (GENERATED by `src/rv_scenes6.py`, a delta on `src/rv_scenes.py`; do not edit by "
            "hand)\n\nTomas, stop S1, 14 Dec (\"All A\", `the-review-chain-v1.md`): **D4** the REVIEW ticket at the "
            "crown as E15 ends it, no $49,999, no \"There it is.\"; **D5** the trim plus \"I usually delegate.\" and "
            "\"We'll be in touch.\" cut; **D6** the card nudge in 4.1; **D7** people's name badges off (a drawing flag, "
            "E15's `no_badges`). **%d shots, %.1f s** (v5: 52 shots, %.1f s), **%d lines**. Timing "
            "`rv_timing_v2.json`. The prose under the tables is script v4's, as v5 kept it: where it names a cut shot, "
            "a cut line or the price, this header wins.\n\n**Cut or folded:** %s. **Deviations from chain v1 §d (the "
            "checks or the takes forced them):**\n\n%s\n\n" %
            (len(TEXT), tm["total"], tm["from_v1"], sum(len(s["takes"]) for s in tm["shots"]), ", ".join(CUT),
             "\n".join("- " + d for d in DEVIATIONS)))
    open(OUT, "w").write(head + "\n".join(keep))


def main():
    if not v5.selftest():
        print("a check misses its planted fault: not trusted"); return False
    amend()
    tm = timing2()
    json.dump(tm, open(TIMING2, "w"), indent=1)
    install()
    res = dict(lines=v5.check_lines(tm), loop=v5.check_loop(), tape=v5.check_tape(), props=v5.check_props())
    ok = True
    for k, bad in res.items():
        print("%-6s %s" % (k, "PASS" if not bad else "FAIL"))
        for b in bad:
            print("    " + b)
        ok = ok and not bad
    script_v6(tm)
    print("wrote", OUT, "| %d shots, %.1f s" % (len(TEXT), tm["total"]))
    return ok


if __name__ == "__main__":
    sys.exit(0 if main() else 1)
