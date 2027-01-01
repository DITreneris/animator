# polish 2 (1 Jan 2027, K12): 3.2b's line placed again on the no-badge plain; v39's talk still had lost its tail
# 3.2b reframed (Tomas 17 Dec: props out; the review: Don left, the guard off the throne): cam (448, 285, 1.6), the
# guard at 556, no cabinet/shredder/ficus; Don's line placed again ("Mm… boom.", his rec 91 take W)
import sys, os
HERE = "/home/claude/ditreneris/animator/uptimez/src"; sys.path.insert(0, HERE); os.chdir(HERE)
import rv_board4_act1  # noqa
import bld_talk as T, speech, ctm_big_hands
speech.series_look(); ctm_big_hands.install()
T.NAMES.update({"don": "DON", "guard": "GUARD"})
T.OFFICE_HEADS.update({"3.2b": {"don": (157, 511, 40), "guard": (452, 478, 50)}})   # old heads x1.1 about (170,470)->(88,448)
T.AVOID.update({"3.2b": [(143, 419, 236, 476)]})                                     # the REVIEW TOMORROW tag
T.SIDE[("3.2b", "don")] = lambda h: [(330, 400, 540, 700)]
T.EAR_SAFE["don"] = 0.64   # the tip on the cheek beside the tilted mouth (head -27 deg); r 40 so it passes the face outline
speech.MAX_W[0] = 80
T.src_id[0] = "3.2b"
D = "../coming-to-the-meeting/stills/"
got = T.place(D + "ctm_3.2bnb_plain.png", D + "ctm_3.2bnb_talk_tail.png", [("don", "Mm… boom.")], T.heads_office("3.2b"))
print([(g[0], g[2], g[3], g[4]) for g in got])
