"""2.1a (ledger 173): Sofía names the Client as her compact snaps shut, "The Client. Of course."; placed on the snap
test's frame 13 (ctm_2.1a_plain.png), heads measured on it at 540 (2x grid). Also the top card "Meanwhile,
downstairs" (narration under the bar, y 96) for 2.1a's first second, written as ctm_card_meanwhile.png (RGBA)."""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "src")); os.chdir(os.path.join(HERE, "..", "..", "src"))
import rv_board4_act1  # noqa
import bld_talk as T
import speech
speech.series_look()
speech.MAX_W[0] = 170        # wraps at the full stop: "The Client." / "Of course."
heads = {"sofia": (375.0, 570.0, 80.0), "client": (198.0, 440.0, 45.0)}
T.src_id[0] = "2.1a"
got = T.place(os.path.join(HERE, "ctm_2.1a_plain.png"), os.path.join(HERE, "ctm_2.1a_talk.png"),
              [("sofia", "The Client. Of course.")], heads)
for who, text, box, tip, f in got:
    print(who, repr(text), "box", box, "tip", tip, "FAULT" if f else "ok", f or "")
