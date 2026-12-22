# K1a reframed (cam 445, 398, 2.35: Don 127 px to the left, the frame balanced): his line placed again
import sys, os
HERE = "/home/claude/ditreneris/animator/uptimez/src"; sys.path.insert(0, HERE); os.chdir(HERE)
import rv_board4_act1  # noqa
import bld_talk as T, speech, ctm_big_hands
speech.series_look(); ctm_big_hands.install()
T.NAMES.update({"don": "DON"})
T.OFFICE_HEADS.update({"K1a": {"don": (230 - 127, 262, 66)}})
T.AVOID.update({"K1a": [(215 - 127, 125, 355 - 127, 205)]})
T.EAR_SAFE["don"] = 0.85
T.src_id[0] = "K1a"
D = "../coming-to-the-meeting/stills/"
got = T.place(D + "ctm_K1an_plain.png", D + "ctm_K1an_talk.png", [("don", "Move tomorrow to Friday.")], T.heads_office("K1a"))
print([(g[0], g[4]) for g in got])
