# 1.2n (v35): Father stopped inside the street door says "My men go in first." (head measured at 2x on the last frame)
import sys, os
HERE = "/home/claude/ditreneris/animator/uptimez/src"; sys.path.insert(0, HERE); os.chdir(HERE)
import rv_board4_act1  # noqa
import bld_talk as T, speech, ctm_big_hands
speech.series_look(); ctm_big_hands.install()
T.NAMES.update({"father": "FATHER"})
T.OFFICE_HEADS.update({"1.2n": {"father": (302, 340, 87)}})

T.AVOID.update({"1.2n": [(385, 280, 540, 700)]})                     # Sofía on his right
speech.MAX_W[0] = 170
T.src_id[0] = "1.2n"
D = "../coming-to-the-meeting/stills/"
got = T.place(D + "ctm_1.2nc_plain.png", D + "ctm_1.2nc_talk.png", [("father", "My men go in first.")], T.heads_office("1.2n"))
print([(g[0], g[4]) for g in got])
