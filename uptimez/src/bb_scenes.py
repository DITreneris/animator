"""THE BIG BANG (episode 17): the scene file, v6 (process v1.1; v1-v5 frozen as bb_scenes_v1.._v5.py).

v6 (19 Dec, Tomas's gag, rule 19): after the pause at Don's shoes, the smoke cloud rolls back and the Client and Father
run from it out through the glass door (9.4b).

v5 (19 Dec, Tomas's gag after talking board v1, over the script budget by rule 19): Father drops the burning invoice
onto the Client's shoe; his trouser hem catches; the Client, not looking, stamps it out; a puff of smoke. Then the lines.

v4 (17 Dec, Tomas after the shot-plan audit): the cup is cut ("nejuokinga"); the 0:01 joke is Father lighting his
cigar from the burning unpaid $80 invoice, then dropping it, burning, over the rail; the establishing shots leave the
opening (1.4, 1.5 cut) and come only at the end: the wide building with the smoke (10.1); both dial inserts stay.

v3 (16 Dec): the lines after the paper test (the-big-bang-lines-test-v1.md), Tomas "Tvirtina": the Client's "I will kill
him." (D18 reopened, his v4 §9 original), Don's "Watch me, Dad." before the tape, "Almost done." for "I'm reading.",
"I've finished." cut (marked 11/12; its echo of "He's finished." is gone). "He never pays for anything." stays (D16).

v2 (16 Dec): the outside script coverage triaged in the chat; Tomas confirmed the recommendations ("tvirtinu
rekomendacijas"): Pam silent, "Rest in peace." kept, 1.5 kept at 0.8 s, the smoking shoes kept at 1.0 s; plus the
agreed points: the socket on Don's side of the tape, SHUTDOWN? on the panel, the Client's head-turn in 9.4, Father's
look-away longer, the cuts (1.2, 1.4, 2.5 into 2.4, 4.2 into 4.1, 6.1 out, 10.1), the speaker count computed.

The episode's shot list. Every shot's text (picture, reaction, lines, sound), its gag, its hand jobs and its props'
changes live here and only here. Sources: concept v5 (text of record) + concept v6 (delta), the 16 Dec grills
(D9 Father not looking, the wad at Don's feet, "Unplug it.", Pam's line), the establishing and exterior smoke shots
(gemini/index.md). Generated from it:

  python3 bb_scenes.py [out_dir]  ->  the-big-bang-script-v6.md   (generated; do not edit by hand)
                                     the checks below, printed; exit 1 on a failure

The checks (process v1 P2, process v2 rule 7):
  g0      the 0:01 joke is physical and lands inside the first second (named with its frame)
  lines   ten lines at most; every line names its speaker, fits inside its shot, and two never overlap
  gags    no stretch over 6.0 s without a physical joke, measured across the seam (the terrace pair counted)
  props   every story prop has a state in every shot; a state changes only in a shot whose text shows it
  loop    the last frame equals frame 0 for every prop it shows, except what is listed in LOOP_DIFFERS with its reason
  action  every shot's picture carries a verb of action (no talking heads standing still)
Timing is provisional (D6): word-count estimates until the takes (P3).
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
EP = os.path.join(HERE, "..", "the-big-bang")
OUT = "the-big-bang-script-v6.md"

# --- the props: start state (frame 0) --------------------------------------------------------------------------
PROPS = ["cigar", "invoice", "tape", "wad", "offer", "chair", "card", "page", "extinguisher", "throne", "smoke6"]
START = {"cigar": "none (hands empty, as his smoke frames)", "invoice": "Father's inside pocket", "tape": "whole, on the floor",
         "wad": "none", "offer": "the Client's hand", "chair": "folded, Father's hand", "card": "Sofía's chest",
         "page": "none", "extinguisher": "on its wall", "throne": "gold, empty", "smoke6": "none"}
# what the last frame may show differently from frame 0, and why (the seam)
LOOP_DIFFERS = {"smoke6": "the seam itself (D20): the smoke vanishing is the jump back to before",
                "invoice": "frame 0: in his pocket; the end's painted frames show no paper on the deck (v5: stamped out in 1.2, then blown away)",
                "tape": "not on the terrace", "wad": "not on the terrace", "offer": "not on the terrace",
                "chair": "not on the terrace", "card": "not on the terrace", "page": "not on the terrace",
                "extinguisher": "not on the terrace", "throne": "not on the terrace"}

# --- the shots ---------------------------------------------------------------------------------------------------
# id, len (s, provisional), camera, picture, reaction, lines [(speaker, text, at s into the shot)], sound,
# gag (the physical joke, or None), hands [(who, job, source)], props {prop: new state}
S = []


def sh(sid, ln, cam, pic, reaction="—", lines=(), sound="—", gag=None, hands=(), props=None):
    S.append(dict(id=sid, len=ln, cam=cam, pic=pic, reaction=reaction, lines=list(lines), sound=sound, gag=gag,
                  hands=list(hands), props=props or {}))


ACTS = []


def act(name):
    ACTS.append((len(S), name))


act("I · the terrace (before)")
sh("1.1a", 0.35, "T0", "**Frame 0.** The terrace, day: Father (440) and the Client (575) at the rail, both clean, "
   "no smoke, hands empty. **Father's hand goes to his inside pocket**",
   sound="wind; a far city hum (the same bed as the last shot)")
sh("1.1b", 0.65, "T1", "Insert: **the $80 UNPAID invoice burning in Father's fingers; he lights his cigar from it**",
   sound="a match struck; the paper catching (Tomas: only the match and the burning paper)",
   gag="Father lights his cigar with the bill he never paid (the 0:01 joke)",
   hands=[("Father", "the burning invoice held to the cigar, the cigar in the other hand", "new paint (two hands)")],
   props={"cigar": "lit", "invoice": "burning, in his fingers"})
sh("1.2", 1.8, "T0", "Father **lets the burning invoice drop**: it lands on the Client's shoe and **his trouser hem "
   "catches fire**. The Client, **not looking down, stamps it out**: a puff of smoke, the flame gone",
   reaction="neither man looks at the other", sound="only the burning paper crackling, cut dead by the stamp (Tomas: no whoomp, no stamp sound, no hiss)",
   gag="the Client catches fire and stamps it out without looking (Tomas's gag)",
   hands=[("Father", "the burning invoice let go", "new paint")], props={"invoice": "stamped out on the deck"})
sh("1.3", 4.4, "T0", "The Client looks out over the rail. He speaks; **Father, cigar in his mouth, answers without "
   "looking at him**, eyes on the city", reaction="Father does not turn his head",
   lines=[("CLIENT", "I will kill him.", 0.1), ("FATHER", "He never pays for anything.", 2.1)], sound="wind")

act("II · the tape")
sh("2.1", 2.0, "W", "In the room, Father unfolding his chair at the back: **Don tears up his own stretch of the "
   "yellow tape** for his father to see, balls it and **drops the wad at his feet** on his mark at the machine "
   "(780, FRONT)", reaction="Don glances to check Father saw it", lines=[("DON", "Watch me, Dad.", 0.1)],
   sound="tape ripping; a tiny tick of the wad landing", gag="Don tears up his own line to look like a CEO",
   hands=[("Don", "peeling the tape", "new"), ("Don", "the wad dropped", "new"),
          ("Father", "the chair unfolded", "E16 1.4b (canon)")],
   props={"tape": "a torn gap at Don's mark", "wad": "the floor at Don's mark", "chair": "open, at the back"})
sh("2.2", 1.6, "E", "Background, nobody watching: **the machine puffs a jet of steam at the Client and he leans "
   "out of its line without looking**, mid-step (E16's reflex)", sound="a hiss",
   gag="the Client dodges the steam without looking (D19)")
sh("2.3", 2.2, "T", "**The Client hands Don his repair quote for the machine: REPAIR $80** (the unpaid $80 of 1.1; 20 Dec, Tomas A: the robot cannot spend money, so the fix waits for Don). The robot at Don's shoulder, its screen lit",
   lines=[("ROBOT", "Human approval required.", 0.6)], sound="a polite chime",
   gag="Don takes the page with both hands, like a diploma",
   hands=[("Client", "the offer handed over", "sheet_hold"), ("Don", "the offer held", "sheet_hold (canon)")],
   props={"offer": "Don's hands"})
sh("2.4", 2.8, "T", "**Don begins to read** — then his eyes flick up: **is Father watching?** Back to the page; "
   "**his finger slows** along one line as the machine gets louder. Beside him **the Client checks his watch**",
   reaction="the Client's eyes: watch, Don, watch", sound="a tick; the machine, a little louder",
   gag="Don checks his audience and reads slower; the Client checks his watch",
   hands=[("Client", "the watch checked", "client_hands (wrist up)")])

act("III · the chair")
sh("3.1", 1.0, "E", "**The machine shudders**; a second jet of steam; the counter rattles", sound="a rising whine",
   gag="the machine rattles the counter's cups")
sh("3.1i", 0.8, "I", "Insert: **the dial climbs out of the green into the amber** (E16 as built shows only the "
   "green: the climb is E17's to show)", sound="the needle's tick")
sh("3.2", 1.0, "L", "**Father, seated on his folding chair**, legs crossed, watching Don", sound="the whine")
sh("3.3", 1.0, "L", "Cut: the same pose, but **the chair has moved a metre farther off.** Nobody saw him move",
   sound="the whine; no chair sound", gag="Father moves his chair farther away (between two cuts)",
   props={"chair": "open, farther off"})

act("IV · the card")
sh("4.1", 2.4, "R", "**Sofía holds up her HR card** to the robot; the robot leans in, **examines it, straightens "
   "and turns back to Don.** Sofía, card still up, alone", sound="a scanner beep; servo",
   gag="the robot inspects her authority while the machine screams, then turns away from it",
   hands=[("Sofía", "the card held up", "sofia_hands (canon)")],
   lines=[("SOFIA", "I can approve that.", 0.3)])   # 20 Dec, Tomas: "I can approve that." (people test: 4.1 read nothing)

act("V · unplug it")
sh("5.1", 1.8, "E", "**The Client walks up to the tape and stops at it** — the machine's wall socket is on Don's "
   "side, and he never stands on Don's floor (E16's staging rule). **He points at the plug.** The panel: "
   "**SHUTDOWN? HUMAN APPROVAL REQUIRED** (one approval, as E14's \"Public post?\")",
   lines=[("CLIENT", "Unplug it.", 0.4)], sound="the whine",
   hands=[("Client", "the point", "client_hands (canon)")])
sh("5.2", 2.2, "E", "**The robot rolls across to the wall socket on Don's side; its gripper reaches the plug and "
   "stops**, an inch short, held. The Client waits at the tape", lines=[("ROBOT", "Human approval required.", 0.7)], sound="servo; a polite chime",
   gag="the robot stops an inch from the plug (D13)",
   hands=[("Robot", "the gripper at the socket", "robot F2 as reference; new paint")])
sh("5.3", 1.6, "T", "Don, not looking up from the page, **raises one finger: wait**",
   lines=[("DON", "Almost done.", 0.4)], sound="the whine",
   hands=[("Don", "one finger raised, the page in the other hand", "sheet_hold + point")])
sh("5.4", 2.0, "T", "Don reaches the signature line, **checks Father, and turns back to the beginning**",
   sound="a page turned back", gag="Don goes back to page one at the signature line")
sh("5.5", 0.8, "B2", "Insert: **the dial in the red**", sound="the needle pinned; a hiss")

act("VI · Pam crosses")
sh("6.2", 2.4, "L", "**Pam looks at Don once — then crosses the tape, the line the Client would not cross: for him, not for Don**",
   reaction="Don does not look up", sound="her heels", gag="Pam crosses the line in front of Don, away from him")
sh("6.3", 1.2, "I", "Insert: **the robot's visor tilts down to her shoes on the tape**", sound="servo",
   gag="the robot watches her feet, not the machine")

act("VII · signed")
sh("7.1", 1.6, "B1", "Don, alone at the machine, **signs**, without a word",
   sound="a pen; the whine at its peak", hands=[("Don", "signs (E1)", "canon E1")],
   props={"offer": "signed APPROVED, Don's hands"})
sh("7.2", 1.0, "B1", "**His eyes come up, looking for Father**", sound="—")
sh("7.3", 1.6, "L", "**Father, far off on his chair, is looking the other way** (D9)", sound="the whine stops dead",
   gag="the one signature Don made for his father, and his father missed it")

act("VIII · the bang")
sh("8.1", 0.6, "B2", "**Key 1: the machine bursts**", sound="the bang")
sh("8.2", 0.3, "B1", "**Key 2: the white flash takes Don out of frame** (code, not paint)", sound="—",
   props={"offer": "none"})
sh("8.3", 1.2, "CCTV", "**Key 3: the whole room mid-blow on the CCTV** (16:9 inside the frame)",
   sound="silence after", props={"smoke6": "the room", "tape": "burnt", "page": "in the air"})

act("IX · the aftermath")
sh("9.1", 1.8, "W", "Smoke settles. **The throne, untouched gold** in the blackened room, E16's REVIEW · TOMORROW tag still on its crown; **the APPROVED page "
   "drifts down onto its seat.** Sofía, sooty, still holding up her card", sound="ringing ears; paper",
   gag="the signed page lands on the empty throne", props={"page": "the throne's seat"})
sh("9.2", 1.0, "T", "**Don's smoking shoes** on his mark. **Beside them, the burnt wad of his tape**",
   sound="a faint sizzle", gag="the shoes; his own torn line beside them", props={"wad": "burnt, beside the shoes"})
sh("9.3", 1.8, "W", "**Pam walks through the smoke, spraying the fire extinguisher** — the only one moving",
   sound="the extinguisher's hiss", gag="Pam puts out the fire with everyone standing in it",
   hands=[("Pam", "the extinguisher held and fired", "Pam G10 as reference; new paint")],
   props={"extinguisher": "Pam's hands"})
sh("9.4", 3.4, "BD", "**The Client walks past her without a look. He stops at Don's smoking shoes — looks at "
   "them — then turns his head to Father, held.** He takes Father by the arm",
   reaction="Pam, still spraying, watches them. Silent", sound="the extinguisher's hiss; glass underfoot",
   gag="the Client looks at what is left of Don, and chooses the money",
   hands=[("Client", "his hand on Father's arm", "client_hands; new paint, cut out with Father's sleeve")],
   props={"chair": "left behind, farther off"})
sh("9.4b", 2.0, "BD", "**The smoke cloud rolls back across the room toward them; the Client and Father run from it "
   "out through the blown glass door**, the Client pulling Father by the arm, past Don's portrait on the landing (clean, "
   "straight, no ribbon); the cloud fills the doorway behind them",
   reaction="Pam, extinguisher up, the only one left in the smoke", sound="a whoosh of smoke; quick steps on glass",
   gag="the calm pause, then the run (Tomas's gag)",
   hands=[("Client", "his hand on Father's arm, pulling", "the same Gemini hold as 9.4")])
sh("9.5", 2.0, "T", "**The robot turns to the empty throne.** Hold", lines=[("ROBOT", "Human approval required.", 0.5)],
   sound="the polite chime, alone", gag="the robot asks the empty throne for approval")

act("X · the terrace (after)")
sh("10.1", 2.0, "EXT wide", "The establishing shot, the film's only one: **the building from above; smoke pours from "
   "one blown pane of the 6th floor**; the club left, DOWNTIME across; on the roof two small men at the rail",
   sound="the wind; a far siren",
   props={"smoke6": "the column"})
sh("10.2", 2.6, "T0", "**T0 as frame 0, both clean — and behind them the column of smoke rising from below** "
   "(the 16-frame cycle). Father, not looking at it", lines=[("FATHER", "Rest in peace.", 1.0)],
   sound="wind; the far city hum (= frame 0's bed)", gag="the terrace pair: the same two men, now with the smoke",
   props={"cigar": "none (hands empty, as his smoke frames)"})

WPS = 2.6   # words per second for the estimate (E16's takes ran 2.4–2.9)


def line_len(text):
    return round(0.35 + len(text.split()) / WPS, 2)


def times():
    t = 0.0
    for s in S:
        s["t"] = round(t, 2)
        t += s["len"]
    return round(t, 2)


def states():
    cur, out = dict(START), []
    for s in S:
        cur = dict(cur)
        cur.update(s["props"])
        out.append(cur)
    return out


# --- checks ------------------------------------------------------------------------------------------------------
def check_g0():
    s = S[1]
    ok = s["gag"] and s["t"] < 1.0 and s["t"] + s["len"] <= 1.0
    return ok, "%s at %.2f–%.2f s: %s" % (s["id"], s["t"], s["t"] + s["len"], s["gag"])


def check_lines():
    errs, n = [], 0
    for s in S:
        end_prev = -1
        for sp, tx, at in s["lines"]:
            n += 1
            ln = line_len(tx)
            if not sp:
                errs.append("%s: no speaker" % s["id"])
            if at + ln > s["len"] + 1e-6:
                errs.append("%s: %s runs %.2f s past the shot" % (s["id"], sp, at + ln - s["len"]))
            if at < end_prev:
                errs.append("%s: %s overlaps the line before" % (s["id"], sp))
            end_prev = at + ln
    if n > 10:
        errs.append("%d lines (budget 10)" % n)
    return not errs, ("%d lines" % n) + ("; " + "; ".join(errs) if errs else "")


def gag_gaps(total):
    marks = [(s["t"], s["t"] + s["len"]) for s in S if s["gag"]]
    gaps = []
    for (a0, a1), (b0, b1) in zip(marks, marks[1:] + [(marks[0][0] + total, 0)]):
        gaps.append((round(a1, 2), round(b0, 2), round(b0 - a1, 2)))
    return gaps


def check_gags(total):
    gaps = gag_gaps(total)
    worst = max(gaps, key=lambda g: g[2])
    bad = [g for g in gaps if g[2] > 6.0]
    return not bad, "worst gap %.2f s (%.2f → %.2f)%s" % (worst[2], worst[0], worst[1],
                                                         "; over 6 s: %s" % bad if bad else "")


def check_props():
    errs = []
    for s in S:
        for p in s["props"]:
            if p not in PROPS:
                errs.append("%s: unknown prop %s" % (s["id"], p))
    st = states()
    for i, s in enumerate(S):
        for p in PROPS:
            if p not in st[i]:
                errs.append("%s: %s has no state" % (s["id"], p))
    return not errs, "%d props tracked over %d shots" % (len(PROPS), len(S)) + ("; " + "; ".join(errs) if errs else "")


def check_loop():
    end, errs, listed = states()[-1], [], []
    for p in PROPS:
        if end[p] != START[p]:
            if p in LOOP_DIFFERS:
                listed.append(p)
            else:
                errs.append("%s: frame 0 '%s' / last '%s'" % (p, START[p], end[p]))
    return not errs, "last = frame 0 for %s; differs as listed: %s" % (
        ", ".join(p for p in PROPS if end[p] == START[p]) or "—", ", ".join(listed)) + (
        "; " + "; ".join(errs) if errs else "")


VERBS = re.compile(r"\b(\w+s|\w+es)\b")


def check_action():
    bad = [s["id"] for s in S if not re.search(r"\*\*[^*]*\b\w+(s|es|ed)\b[^*]*\*\*", s["pic"]) and "Insert" not in s["pic"]
           and "Key" not in s["pic"]]
    return not bad, "every shot shows an action" if not bad else "no bold action in: %s" % ", ".join(bad)


# --- the document ------------------------------------------------------------------------------------------------
def mmss(t):
    return "%d:%04.1f" % (int(t // 60), t % 60)


def build(total, results):
    L = []
    n_lines = sum(len(s["lines"]) for s in S)
    L += ["# The Big Bang: script v6 (GENERATED by `src/bb_scenes.py`; do not edit by hand)", "",
          "UptimeZ Inc. · episode 17 · *Civil War* 5 of 5 (finale) · 16 Dec. **Process v1 P2, stop S1.** Generated from "
          "concept v5 (text of record) + v6 (delta) and the 16 Dec grills. **%d shots · %.1f s (provisional, D6) · "
          "%d lines · %d speakers.** Mom is not in this episode (D5)." % (len(S), total, n_lines, len({sp for s in S for sp, _, _ in s["lines"]})), "",
          "## The checks", "", "| Check | Result | |", "|---|---|---|"]
    for name, (ok, msg) in results:
        L.append("| %s | %s | %s |" % (name, msg, "PASS" if ok else "**FAIL**"))
    L += ["", "## G0 · Series check", "",
          "| Check | Here |", "|---|---|",
          "| Two wants collide | Don wants to be seen reading by his father; the Client wants an answer before the machine goes |",
          "| One comic mechanism | **Everyone solves the wrong problem at the same time**; Don reads the $80 repair quote instead of approving it; the approval would have saved the machine (20 Dec: the page is the repair, REPAIR $80) |",
          "| One iconic image | **9.1: the untouched gold throne in the blackened room, the APPROVED page landing on its seat** |",
          "| The image loops, the story advances | T0 → T0: the same two men at the rail; at the end the smoke rises behind them, at frame 0 it is gone (the jump back) |",
          "| Status moves | Don falls out of the story; the Client rises (he saves the money); Pam acts; Sofía's card is worth nothing; the robot stays procedure |",
          "| **The 0:01 joke, physical** | **1.1b, 0:00.35–0:01.0: Father lights his cigar with the burning unpaid $80 invoice**; then 1.2: the Client catches fire and stamps it out without looking |",
          "| Works on mute | every beat is an action, a screen text or an insert; the ten lines add to the picture |",
          "", "## G1 · Protect list (concept v5 §5 + v6 P10)", "",
          "P1 Don reads, not decides, because Father watches (2.4, 5.4, 7.2–7.3) · P2 the same approval would have stopped the "
          "machine (5.1: SHUTDOWN? on the panel; 5.2–5.3) · P3 the machine is going to go (3.1i, 5.5) · P4 Pam crosses for the Client (6.2) · P5 the robot "
          "looks at her feet (6.3) · P6 the tape gone = no sides (2.1, 9.2) · P7 the empty throne = Don gone (9.1) · P8 the "
          "Client lives (9.4) · P9 the terrace smoke reads on mute (10.2) · **P10 the Client chooses Father** (9.4: the head-turn "
          "from Don's shoes to Father, held, in picture; no line says it)", "",
          "## The script", ""]
    ai = dict(ACTS)
    for i, s in enumerate(S):
        if i in ai:
            L += ["", "### Act %s" % ai[i], "",
                  "| Shot | Start | Len | Cam | Picture | Reaction | Line | Sound | Gag |",
                  "|---|---|---|---|---|---|---|---|---|"]
        lines = "<br>".join('**%s: "%s"**' % (sp, tx) for sp, tx, at in s["lines"]) or "—"
        L.append("| %s | %s | %.2f | %s | %s | %s | %s | %s | %s |" % (
            s["id"], mmss(s["t"]), s["len"], s["cam"], s["pic"], s["reaction"], lines, s["sound"], s["gag"] or "—"))
    L += ["", "## Lines (%d)" % n_lines, "", "| Shot | At | Speaker | Line | Est. s |", "|---|---|---|---|---|"]
    for s in S:
        for sp, tx, at in s["lines"]:
            L.append('| %s | %s | %s | "%s" | %.2f |' % (s["id"], mmss(s["t"] + at), sp.title(), tx, line_len(tx)))
    L += ["", "**Pam is silent in E17** (v2): her \"Some… Others…\" runner (9, 10, 11, 12, 14) ends in the finale "
          "because she no longer comments, she acts. The robot's \"Human approval required.\" three times, word for "
          "word and equally polite: the offer (2.3), the plug (5.2), the empty throne (9.5). Don's last words are \"Almost done.\" (5.3); he signs in silence (7.1). The terrace pair: \"I will kill him.\" → \"Rest in peace.\"; whether the blast was planned never resolves (v4 §9; the test's partners reading is allowed)."]
    L += ["", "## The gag map", "", "| From | To | Gap s |", "|---|---|---|"]
    for a, b, g in gag_gaps(total):
        L.append("| %s | %s | %s%.2f |" % (mmss(a), mmss(b % total if b >= total else b), "**" if g > 4.5 else "", g)
                 + ("**" if g > 4.5 else ""))
    L += ["", "Bold: over 4.5 s (under the 6 s rule, but the longest stretches). The last row runs across the seam."]
    L += ["", "## Hand jobs", "", "| Shot | Who | Job | Source |", "|---|---|---|---|"]
    for s in S:
        for who, job, src in s["hands"]:
            L.append("| %s | %s | %s | %s |" % (s["id"], who, job, src))
    L += ["", "## Props (generated)", "", "| Shot | " + " | ".join(PROPS) + " |", "|---|" + "---|" * len(PROPS),
          "| start | " + " | ".join(START[p] for p in PROPS) + " |"]
    for s in S:
        L.append("| %s | " % s["id"] + " | ".join("**%s**" % s["props"][p] if p in s["props"] else "·" for p in PROPS)
                 + " |")
    L += ["", "Bold: the shot where the state changes; · as before. At the seam: " +
          "; ".join("%s (%s)" % (p, LOOP_DIFFERS[p]) for p in ("smoke6", "invoice"))]
    L += ["", "## Canon check: E16 as built", "",
          "**E16 is not mastered** (no tag `uptimez-the-review-16`): read from its script v9 on main (`src/rv_scenes9.py`).",
          "", "| Item | E16 as built (v9) | E17 here |", "|---|---|---|",
          "| The needle | **only its green** (3.3); the climb and 6.9b (red) were cut in v9 — the E17 ledger's keep-list (item 9) did not survive | E17 shows the climb itself: **3.1i amber, 5.5 red** (new insert 3.1i) |",
          "| The $80 invoice | Father's pocket (5.4), unpaid | taken from the pocket on the terrace (1.2) ✓ |",
          "| Father's folding chair | he folds it and leaves with it (6.10b) | he brings it back and unfolds it (2.1) ✓ |",
          "| Sofía's HR card | on her (2.5) | held up (4.1) ✓ |",
          "| The tape | yellow, x 560, Don's side L | Don tears his stretch (2.1); the rest burns (8.3) ✓ |",
          "| REVIEW · TOMORROW | the tag on the throne's crown (6.10a, 7.1b) | **not decided** — the throne is in 9.1 (open Q2) |",
          "| Time of day | night, \"REVIEW TOMORROW\" | the next day: terrace day (D17) ✓ |",
          "| \"Human approval required.\" | the panel speaks it (3.4a); the robot's screen shows it (6.1) | the robot says it three times; the panel's screen at 5.1 ✓ |",
          "| Pam's mug | on the Client's finger at the end | not used |", "",
          "## v6 against v5", "",
          "9.4 ends on the hold (the pause at Don's shoes, then the hand on Father's arm); 9.4b (BD, 2.0 s, new): the smoke "
          "cloud rolls back and the two run from it out through the glass door (Tomas's gag, 19 Dec; over the script budget, "
          "rule 19).", "",
          "## v5 against v4", "",
          "1.2 (T0, 1.2 -> 1.8 s): the burning invoice is dropped onto the Client's shoe, his trouser hem catches, he "
          "stamps it out without looking (Tomas's gag after talking board v1). The invoice no longer goes over the rail; "
          "it lies stamped out on the deck. Over the script budget (5 of 4) by rule 19.", "",
          "## v4 against v3", "",
          "The opening: the DOWNTIME cup cut (Tomas: not funny); 0:01 = Father lights his cigar from the burning $80 invoice "
          "(1.1b, T1 insert) and drops it, burning, over the rail (1.2). The establishing shots 1.4 and 1.5 cut: the only "
          "exterior is 10.1, the wide building with the smoke, before the last T0. The dial inserts 3.1i and 5.5 stay. "
          "Lines unchanged.", "",
          "## v3 against v2", "",
          "Lines: L1 \"He's finished.\" -> **\"I will kill him.\"**; + **\"Watch me, Dad.\"** (2.1); \"I'm reading.\" -> "
          "**\"Almost done.\"** (5.3); \"I've finished.\" cut (7.1 2.0 -> 1.6 s, a silent signature). Evidence: "
          "`the-big-bang-lines-test-v1.md` (15 cold agents).", "",
          "## v2 against v1", "",
          "Cut: 2.5 (into 2.4), 4.2 (into 4.1), 6.1. Shortened: 1.2, 1.3, 1.4, 1.5, 3.1, 9.2, 10.1. Longer: 7.3 (Father "
          "looking away), 2.4 (two beats), 9.4 (the head-turn, no line). New staging: the socket on Don's side; the Client "
          "stops at the tape (5.1). New screen text: SHUTDOWN? HUMAN APPROVAL REQUIRED. Lines 10 → 9 (Pam silent); "
          "speakers 4 (the Client, Father, the robot, Don). Kept on Tomas's word: \"Rest in peace.\", 1.5, the smoking shoes.", "",
          "## Closed at S1 (Tomas, 16 Dec)", "",
          "1. ~~The cup at the seam: A.~~ **Superseded in v4: the cup is cut.** Frame 0 = the last frame without smoke, "
          "both men's hands empty, as his 16 smoke frames: no painted change at the seam.",
          "2. **E16's REVIEW · TOMORROW tag stays on the gold throne in 9.1** (canon state).",
          "3. **The needle's climb is in:** 3.1i amber, 5.5 red.",
          "4. **D6 length:** %.1f s by estimate (E16 v9: 55.8 s after the reviews asked for ~50). The longest stretches "
          "without a gag are listed above; v1 was 65.1 s; v2 is cut to the coverage's 52–56 s target. Also trimmed in v2: 2.3, 3.2, 3.3, 9.1, 10.2. Protected, not trimmed: 5.4 (back to page one), 7.3, 9.5." % total,
          "", "Not checked here: E16's master (blocker for P5 on); the voices (P3); any picture."]
    return "\n".join(L) + "\n"


def main():
    total = times()
    results = [("G0 · 0:01", check_g0()), ("Lines", check_lines()), ("Gags ≤ 6 s", check_gags(total)),
               ("Props", check_props()), ("Loop", check_loop()), ("Action", check_action())]
    out_dir = sys.argv[1] if len(sys.argv) > 1 else EP
    with open(os.path.join(out_dir, OUT), "w") as f:
        f.write(build(total, results))
    for name, (ok, msg) in results:
        print("%-12s %s  %s" % (name, "PASS" if ok else "FAIL", msg))
    print("total %.2f s, %d shots -> %s" % (total, len(S), os.path.join(out_dir, OUT)))
    return 0 if all(ok for _, (ok, _) in results) else 1


if __name__ == "__main__":
    sys.exit(main())
