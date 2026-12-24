"""E16 v11 (21 Dec, Tomas "darom serijoje išraiškų įvairovę"): Don's face map, shot by shot, from his Gemini faces
30-65 (rv_don_faces). (t0, t1, face, mode): "full" = the paint's whole face; "upper" = its eyes and brows over the
film's own lip-synced mouth; "_m" = flipped (his eyes to the other side). Shots not named keep the rig's faces.
Import to switch on (rv_film4_act1 reads rv_don_faces.SCHEDULE)."""
import rv_don_faces as DF

INF = 99.0
# v12 (21 Dec, Tomas "proceed"; grill: every Don face from Gemini, talk triples on his lines, blinks on holds >= 1 s).
# Every shot where Don is drawn at s >= 0.4 (probed shot by shot); 6.2 = K2 (locked) keeps its coded face.
# Composed faces (rv_don_faces.COMPOSED): 121/122 = 116 FAKE CONFIDENCE with 70/71's mouths; 123-126 blinks.
MAP = {
    # Act I
    "1.1a": [(0, INF, 54, "full")],                           # asleep
    "1.1c": [(0, INF, 54, "full")],
    "1.1b1": [(0, INF, 54, "full")],                          # the fall: still asleep
    "1.1b2": [(0, INF, 54, "full")],
    "1.2": [(0, INF, (66, 67, 68), "talk")],                  # "Pam! Coffee." in his sleep
    "1.4a": [(0, INF, (116, 121, 122), "talk")],              # "Good evening, Dad." caught: the fake confidence
    "1.4b": [(0, 1.15, (72, 73, 74), "talk"), (1.15, INF, 50, "full")],   # "...Tomorrow?" begging; "Yesterday too." guilt
    # Act II
    "2.1": [(0, INF, 37, "full")],                            # scrambles up, busted
    "2.3": [(0, INF, 35, "full")],                            # the robot rejected: he scoffs
    # Act III
    "3.2": [(0, 0.5, 64, "full"), (0.5, INF, 75, "full")],    # whistles, then proud
    "3.4a": [(0, INF, (75, 76, 76), "talk")],                 # "Approved."
    "3.4c": [(0, INF, 35, "full")],                           # smug on the red needle
    "3.7a": [(0, INF, 49, "full")],
    "3.7b": [(0, INF, 93, "full")],                           # the catch: busted
    "3.7c": [(0, INF, 49, "full")],
    # Act IV
    "4.2b a": [(0, INF, 92, "full")],                         # "Good hands." for the Client: disapproving
    "4.2b b": [(0, 0.40, 90, "full"), (0.40, 1.46, (78, 79, 80), "talk"), (1.46, INF, 49, "full")],   # the mug; "Thank you, Dad."; forced smile
    # Act V
    "5.2": [(0, INF, 91, "full")],                            # the report over his shoes
    "5.8b": [(0, INF, (81, 82, 82), "talk")],                 # "Excellent margins." (two nods kept)
    "5.9": [(0, INF, 84, "full")],                            # on the throne, in love
    "5.10": [(0, INF, (84, 85, 86), "talk")],                 # "Executive infrastructure."
    # Act VI: shock, calculation, realisation, satisfaction
    "6.1": [(0, INF, 99, "full")],                            # HUMAN APPROVAL REQUIRED
    "6.3a": [(0, INF, 49, "full")],                           # all heads turn to him
    "6.4": [(0, 0.45, 99, "full"), (0.45, INF, 101, "full")],  # reads, then his own face
    "6.5": [(0, INF, 101, "full")],                           # that's me?
    "6.6": [(0, 0.40, 94, "full"), (0.40, INF, 95, "full")],  # robot -> crown
    "6.7": [(0, INF, 35, "full")],                            # satisfied (no brows to the nose)
    "6.7b": [(0, INF, (87, 88, 88), "talk")],                 # "...Tomorrow?"
    "6.9": [(0, INF, 94, "full")],                            # the robot rises
    "6.10b": [(0, INF, 96, "full")],                          # relief: Father leaves
    # Act VII
    "7.1a": [(0, 0.40, 97, "full"), (0.40, INF, 98, "full")],  # down on the tail, up to TOMORROW
    "7.1b": [(0, 0.45, 100, "full"), (0.45, 0.95, 45, "full"), (0.95, INF, 54, "full")],   # the heel; comfy; asleep
    "7.2": [(0, INF, 54, "full")],                            # = 1.1a (the loop's seam)
}
# 22 Dec cold test: the wide-open mouths 77 / 83 / 89 under heavy lids read as a yawn or a sneer: those lines open only to half
BLINKS = {"1.4a": [(2.20, 124)], "1.4b": [(2.30, 110)], "3.4a": [(0.15, 123)],
          "4.2b a": [(1.30, 125)], "5.10": [(1.95, 126)]}      # off the lines (Don's takes end 1.24 / 0.92 / 1.23 / - / 1.84)
DF.SCHEDULE.update(MAP)
DF.BLINKS.update(BLINKS)
