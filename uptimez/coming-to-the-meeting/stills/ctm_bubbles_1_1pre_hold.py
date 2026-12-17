# 1.1pre held (Tomas "B"): Sofía at the intercom, door shut, says her line before the guard opens it
import sys, os
HERE = "/home/claude/ditreneris/animator/uptimez/src"; sys.path.insert(0, HERE); os.chdir(HERE)
import rv_board4_act1  # noqa
import bld_talk as T, speech, ctm_big_hands
speech.series_look(); ctm_big_hands.install()
T.NAMES.update({"sofia": "SOFIA"})
T.OFFICE_HEADS.update({"1.1pre": {"sofia": (352, 505, 30)}})   # measured at 3x on the door test's frame 0
T.src_id[0] = "1.1pre"
D = "../coming-to-the-meeting/stills/"
got = T.place(D + "ctm_1.1pre_hold_plain.png", D + "ctm_1.1pre_hold_talk.png", [("sofia", "Hi, I'm on the list.")], T.heads_office("1.1pre"))
print([(g[0], g[4]) for g in got])
