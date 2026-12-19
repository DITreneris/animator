# lines v6 (16 Dec, ledger 149): bubbles for 1.7, 3.2, 3.3; heads measured on the plain stills at 540 (2x grid)
import sys, os
sys.path.insert(0, ".")
import rv_board4_act1  # noqa
import bld_talk as T
import speech
speech.series_look()
import ctm_big_hands
ctm_big_hands.SOFIA[0] = True; ctm_big_hands.BAG[0] = True; T.INVITE[0] = False
T.NAMES.update({"guard": "GUARD", "guard_b": "GUARD", "pam": "PAM", "father": "FATHER", "don": "DON"})
T.OFFICE_HEADS.update({"1.7": {"father": (265, 495, 47)},
                       "3.2": {"don": (135, 452, 55)},
                       "3.3": {"pam": (127, 355, 45)},
                       "3.2b": {"don": (233, 527, 46), "guard": (453, 500, 45)},        # reframes (ctm_office_reframe.py: 3.2b (403, 272, 1.45),
                       "3.3b": {"pam": (236, 405, 66)}})       # 3.3b (712, 300, 2.1)); 3.2 and 3.3 had no wall (ledger 149)
T.AVOID.update({"1.7": [(180, 290, 330, 450)],                 # Don's painted face in the portrait
                "3.2": [(127, 327, 227, 387)],                 # the REVIEW TOMORROW tag
                "3.3": [(253, 320, 387, 473)],                 # the coffee machine (the "bomb")
                "3.2b": [(220, 440, 305, 495)],                # the REVIEW TOMORROW tag
                "3.3b": [(380, 330, 540, 560)]})               # the machine
T.SIDE[("3.2b", "don")] = lambda h: [(280, 420, 540, 700)]    # the guard's chest and arms: the wall is on the left
T.SIDE[("3.3b", "pam")] = lambda h: [(18, 380, 172, 520), (300, 380, 540, 520)]   # the tip at her side lands on the earring chain: above, as her approved 3.6b
NEW = [("1.7", [("father", "Check his office.")]), ("3.2b", [("don", "M… m… boom.")]), ("3.3b", [("pam", "Coffee?")])]
for sid, lines in NEW:
    T.src_id[0] = sid
    got = T.place("/tmp/ctm_scenes/%s_plain.png" % sid, "/tmp/bub6_%s.png" % sid, lines, T.heads_office(sid))
    for who, text, box, tip, f in got:
        print(sid, who, repr(text), "box", box, "tip", tip, "FAULT" if f else "ok", f or "")
