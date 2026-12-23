"""1.5 (ledger 184): "Charming. In a historical sense." moves from 1.5b onto 1.5, said while she presses the button
(Tomas: why change the shot). Placed on the press test's last frame (ctm_1.5_plain.png); her head measured there."""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "src")); os.chdir(os.path.join(HERE, "..", "..", "src"))
import rv_board4_act1  # noqa
import bld_talk as T
import speech
speech.series_look()
heads = {"sofia": (230.0, 560.0, 75.0)}
T.src_id[0] = "1.5"
T.SIDE[("1.5", "sofia")] = lambda h: [(300, 0, 540, 960)]   # right of her: the hand, the button, the rail: the lift door side
speech.MAX_W[0] = 150
got = T.place(os.path.join(HERE, "ctm_1.5_plain.png"), os.path.join(HERE, "ctm_1.5_talk.png"),
              [("sofia", "Charming. In a historical sense.")], heads)
for who, text, box, tip, f in got:
    print(who, repr(text), "box", box, "tip", tip, "FAULT" if f else "ok", f or "")
