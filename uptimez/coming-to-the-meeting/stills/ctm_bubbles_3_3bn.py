# 3.3b reframed (v43, cam (760, 300, 2.4): Pam, the machine and the bowed guard fill the frame): "Coffee?" above her
import sys, os
HERE = "/home/claude/ditreneris/animator/uptimez/src"; sys.path.insert(0, HERE); os.chdir(HERE)
import rv_board4_act1  # noqa
import bld_talk as T, speech, ctm_big_hands
speech.series_look(); ctm_big_hands.install()
T.NAMES.update({"pam": "PAM"})
T.OFFICE_HEADS.update({"3.3b": {"pam": (115, 340, 65)}})
T.AVOID.update({"3.3b": [(260, 300, 540, 560)]})          # the machine and the guard
T.SIDE[("3.3b", "pam")] = lambda h: [(0, 300, 260, 560)]   # her sides (the earring chains): the box above her
T.src_id[0] = "3.3b"
D = "../coming-to-the-meeting/stills/"
got = T.place(D + "ctm_3.3bn_plain.png", D + "ctm_3.3bn_talk.png", [("pam", "Coffee?")], T.heads_office("3.3b"))
print([(g[0], g[4]) for g in got])
