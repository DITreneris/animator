import re, sys, json
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "..", "src"))
import bb_scenes as b
b.times()
FIX = {  # leaky picture text -> what a viewer sees
 "2.1": "In an office, an old man in a red coat unfolds a folding chair at the back of the room. Don tears up a stretch of the yellow tape that runs across the floor, balls it up and drops it at his feet, next to a big coffee machine. He glances at the old man.",
 "2.2": "In the background, the coffee machine puffs a jet of steam at the man in the white T-shirt (the Client); he leans out of its way without looking, mid-step.",
 "2.4": "Don begins to read. His eyes flick up to the old man, then back to the page; his finger slows along one line as the machine gets louder. Beside him the Client checks his watch.",
 "3.1i": "Insert: a dial on the machine; the needle climbs out of the green into the amber.",
 "3.2": "The old man, seated on his folding chair, legs crossed, watching Don.",
 "3.3": "Cut: the same pose, but the chair is now a metre farther from the machine.",
 "5.1": "The Client walks up to the yellow tape on the floor and stops at it. The machine's wall socket is on the other side of the tape. He points at the plug. The machine's panel reads: SHUTDOWN? HUMAN APPROVAL REQUIRED.",
 "5.2": "The robot rolls to the wall socket; its gripper reaches for the plug and stops an inch short. The Client waits at the tape.",
 "5.3": "Don, not looking up from the page, raises one finger.",
 "5.4": "Don reaches the signature line, glances at the old man, and turns back to the first page.",
 "6.2": "A woman with a ponytail (Pam) looks at Don once, then steps across the yellow tape to the Client's side.",
 "6.3": "Insert: the robot's visor tilts down to her shoes on the tape.",
 "7.2": "Don's eyes come up, looking toward the old man.",
 "7.3": "The old man, far off on his chair, is looking the other way.",
 "8.1": "The coffee machine bursts.",
 "8.2": "A white flash. Don is gone from the frame.",
 "8.3": "The whole room mid-blow, seen on a security camera.",
 "5.5": "Insert: the dial in the red.",
 "9.1": "Smoke settles in a blackened room. A gold throne stands untouched, a tag on its crown: REVIEW · TOMORROW. A signed page marked APPROVED drifts down onto its seat. A young woman (Sofía), sooty, still holds up her ID card.",
 "9.2": "Don's shoes, smoking, on the floor where he stood. Beside them, a burnt ball of yellow tape.",
 "9.4": "The Client walks past Pam without a look. He stops at the smoking shoes, looks at them, then turns his head to the old man and holds the look. He takes the old man by the arm and leads him out through the blown glass door, past a framed portrait of Don on the landing. Pam, still spraying, watches them go.",
 "10.1": "Outside: the office building. Smoke pours from one blown window on the 6th floor; on the roof above, two small figures stand at the rail.",
 "10.2": "The roof terrace again, same camera as the start: the old man and the Client at the rail, both clean. Behind them a column of smoke rises from below. The old man does not look at it.",
}
def clean(t):
    t = re.sub(r"\([^)]*\)", "", t).replace("**", "")
    t = t.replace("Father's", "the old man's").replace("Father", "the old man").replace("his father", "the old man")
    return re.sub(r"\s+", " ", t).strip()
BASE_START = {"1.1a": "A sunny roof terrace above a city. An old man in a red coat (gold chain) and a burly man in a white T-shirt with oily hands (the Client) stand at the rail. The Client's fist begins to close on a paper cup marked DOWNTIME.",
              "1.2": "The old man takes a crumpled invoice ($80 REPAIR — UNPAID) from his inside pocket, holds it out over the rail and lets go.",
              "1.4": "The office building from outside: the crumpled paper tumbles past the 6th-floor windows; the two men small on the roof above.",
              "1.5": "Wide view of the building between a black-fronted nightclub and a café called DOWNTIME; the camera tilts down toward the 6th floor."}
FIX.update(BASE_START)
SETS = {
 "V0": {"1.3": [("CLIENT", "I will kill him.")]},
 "V1": {"1.3": [("CLIENT", "I will kill him.")], "2.1+": [("DON (to the old man)", "Watch me, Dad.")]},
 "V2": {"1.3": [("CLIENT", "I will kill him.")], "2.1+": [("DON (to the old man)", "Watch me, Dad.")], "5.3": [("DON", "Almost done.")]},
 "V3": {"1.3": [("CLIENT", "I will kill him.")], "2.1+": [("DON (to the old man)", "Watch me, Dad.")], "5.3": [("DON", "I read these now.")]},
}
WHO = {"CLIENT": "THE CLIENT", "FATHER": "THE OLD MAN", "ROBOT": "THE ROBOT", "DON": "DON"}
def strip(v):
    o = SETS[v]; L = []
    for s in b.S:
        pic = FIX.get(s["id"], clean(s["pic"]))
        lines = [(WHO.get(sp, sp), tx) for sp, tx, _ in s["lines"]]
        if s["id"] == "1.3":
            lines = [("THE CLIENT", o["1.3"][0][1]), ("THE OLD MAN (not looking at him, eyes on the falling paper)", "He never pays for anything.")]
            pic = "Both men watch the paper fall."
        if s["id"] == "2.1" and "2.1+" in o:
            lines = [(o["2.1+"][0][0], o["2.1+"][0][1])]
        if s["id"] == "5.3" and "5.3" in o:
            lines = [o["5.3"][0]]
        L.append("[%d:%04.1f] %s" % (s["t"] // 60, s["t"] % 60, pic))
        for sp, tx in lines:
            L.append('      %s: "%s"' % (sp, tx))
    return "\n".join(L)
for v in SETS:
    open(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "strip_%s.txt" % v), "w").write(strip(v))
print(strip("V2"))
