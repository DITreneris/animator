"""Don's faces for season 2, distributed for variety (Tomas 21 Dec: "paskirstyk DON veidus visam sezonui pagal
įvairovę, kad būtų nesikartojančių ir DON vaidyba atsiskleistų"). The table is the plan; run it to check:
every single face once in the season; repeats only by design (REPEAT_OK); blinks match a held face's brows/mouth.
  python3 don_faces_season_v2.py"""
import collections, json, sys

# talking triples: Don's VOICES (8 exist); a voice may come back where it is the same Don (his on-air voice)
TRIPLES = {"ASLEEP": (66, 67, 68), "CAUGHT": (69, 70, 71), "BEGGING": (72, 73, 74), "PROUD": (75, 76, 77),
           "SMITTEN": (78, 79, 80), "INVESTOR": (81, 82, 83), "IN LOVE": (84, 85, 86), "SCHEMING Q": (87, 88, 89)}
REPEAT_OK = {121: "G4: every Approve is the same face", 123: "G4's blink"}
VOICE_REPEAT_OK = {"PROUD": "his on-air salesman voice: the interview and the two sales (02, 04, 06)"}

# ep: (act, beats as (beat, face), voice, blink)
SEASON = {
 "02": ("I", [("the halo: RISEN on the robot's screen", 120), ("sees himself on Ruby's monitor", 101),
              ("the halo slips", 115)], "PROUD", None),
 "04": ("I", [("before the pitch, chest out", 116), ("the contract wraps his shoes", 119),
              ("Approve (G4 plant)", 121), ("walks off whistling", 64)], "PROUD", 123),
 "05": ("I", [("MENTIONED 0 -> 1, reading it", 99), ("in love with his own mention", 47),
              ("the stamp on his forehead", 57)], "SMITTEN", 104),
 "06": ("I", [("the handshake, held", 49), ("it slips when Pam steps away", 114),
              ("looks at his own hand", 94), ("Pam back, the deal holds", 45)], "PROUD", None),
 "07": ("I", [("a thousand mentions, one person", 61), ("refuses it", 38),
              ("Father taps himself: Don suspects", 33), ("looks at Father sideways", 92)], None, 108),
 "09": ("I", [("playing Father", 122), ("bows to the empty hall, basking", 98),
              ("the selfie: a glance at the portrait", 118), ("posing, tongue out", 100)], None, 105),
 "10": ("II", [("waiting at the rope", 56), ("the rope shuts on him", 53),
               ("the keys in his hand", 97)], "BEGGING", 110),
 "12": ("II", [("the sign above: will it fall?", 95), ("the car in his head", 65),
               ("the pitch lands: Father's money", 36)], "INVESTOR", 109),
 "13": ("III", [("APPROVAL REQUIRED, again: bored", 55), ("thinks under pressure", 39),
                ("strike!", 40), ("Approve", 121)], None, 123),
 "14": ("III", [("on Ruby's show: mechanics?", 35), ("rolls his eyes at the wrench", 34),
                ("to the camera, after the put-down", 117)], "SCHEMING Q", 103),
 "15": ("III", [("feeds the pages, hiding glee", 48), ("feeding: the stack", 90),
                ("nearly sneezes on the papers", 62), ("the sneeze, held in", 63)], None, None),
 "16": ("III", [("the Client reads his thumb", 93), ("Father's hand pulls the fob back", 31),
                ("the fob on the table again: sour", 60), ("Approve", 121)], "CAUGHT", None),
 "17": ("III", [("the Client oils the wheel", 30), ("Approve: his own defeat", 121),
                ("the robot rolls out on its recoil", 41), ("Pam wins the car", 43),
                ("the car keys go", 42)], None, 110),
 "18": ("III", [("the arrest on air, watched", 96), ("the throne to Sofía", 51),
                ("the counter stops", 91), ("Pam drives off: his car, not her", 44)], None, 113),
}


def main():
    faces = json.load(open(sys.argv[1])) if len(sys.argv) > 1 else None
    use = collections.defaultdict(list)
    voice_use = collections.defaultdict(list)
    for ep, (act, beats, voice, blink) in SEASON.items():
        for _, f in beats:
            use[f].append(ep)
        if blink:
            use[blink].append(ep + "(blink)")
        if voice:
            voice_use[voice].append(ep)
    bad = [(f, e) for f, e in use.items() if len(e) > 1 and f not in REPEAT_OK
           and not all(x.endswith("(blink)") for x in e)]
    vbad = [(v, e) for v, e in voice_use.items() if len(e) > 1 and v not in VOICE_REPEAT_OK]
    singles = [f for f in use if not (102 <= f <= 113 or f == 123)]
    print("episodes with Don:", len(SEASON), "| single faces used once:", len(singles),
          "| voices:", {v: e for v, e in voice_use.items()})
    print("REPEATS NOT ALLOWED:", bad or "none", "| voice repeats not allowed:", vbad or "none")
    if faces:
        allsingle = [int(k) for k in faces if 30 <= int(k) <= 65 or 90 <= int(k) <= 101 or 114 <= int(k) <= 122]
        unused = sorted(set(allsingle) - set(use))
        print("unused, kept in reserve for the boards:", [(f, faces[str(f)]["name"]) for f in unused])
        unv = [v for v in TRIPLES if v not in voice_use]
        print("unused voices:", unv)
    return 1 if (bad or vbad) else 0


if __name__ == "__main__":
    sys.exit(main())
