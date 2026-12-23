"""2.5 with Father by the bench (ledger 163, pick A): the two lines placed again on ctm_2.5f_plain.png, Father's
head among the heads so no box lands on him. Writes ctm_2.5f_talk1.png (Sofía's line) and ctm_2.5f_talk.png (both)."""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "src")); os.chdir(os.path.join(HERE, "..", "..", "src"))
import rv_board4_act1  # noqa
import ctm_scenes as CS
import bld_talk as T
import speech
speech.series_look()
speech.MAX_W[0] = 200        # Father now stands at the bench end: two rows keep Sofía's box off his face
import ctm_big_hands
ctm_big_hands.SOFIA[0] = True; ctm_big_hands.BAG[0] = True; T.INVITE[0] = False
src = dict(CS.shot_src("2.5"))
src["who"] = list(src["who"]) + [("father", (3.3, 4.45), (3.35, 5.2, 1.9))]
T.v5_people(True)
try:
    heads = T.heads_building(src)
finally:
    T.v5_people(False)
print("heads", heads)
plain = os.path.join(HERE, "ctm_2.5f_plain.png")
T.src_id[0] = "2.5"
# the Client's line has no wall in this frame: it goes on the pushed still (ctm_still_2_5_push.py, Tomas's pick A),
# so the wide frame carries only Sofía's line, as talk1 and as talk
import shutil
for name, lines in (("talk1", [("sofia", "He's expecting you.")]),):
    got = T.place(plain, os.path.join(HERE, "ctm_2.5f_%s.png" % name), lines, heads)
    for who, text, box, tip, f in got:
        print(name, who, repr(text), "box", box, "tip", tip, "FAULT" if f else "ok", f or "")
shutil.copyfile(os.path.join(HERE, "ctm_2.5f_talk1.png"), os.path.join(HERE, "ctm_2.5f_talk.png"))
