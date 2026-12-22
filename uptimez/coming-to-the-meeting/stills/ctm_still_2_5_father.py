import sys
sys.path.insert(0, ".")
import rv_board4_act1  # noqa
import bld_blocking as B, bld_rooms as R, bld_talk as T, ctm_scenes as CS
import ctm_big_hands
ctm_big_hands.SOFIA[0] = True; ctm_big_hands.BAG[0] = True; T.INVITE[0] = False; ctm_big_hands.install()
src = dict(CS.shot_src("2.5"))
for name, fp in (("A", (3.3, 4.45)), ("B", (3.6, 4.5))):
    who = list(src["who"]) + [("father", fp, (3.35, 5.2, 1.9))]
    s = dict(src, who=who); s.pop("patch", None); s.pop("patch_v4", None)
    T.v5_people(True)
    try: R.render(B.shot3_fn(s), B.MOOD[B.CAMS3[s["cam"]][0]]).write_to_png("/tmp/gk/s25_%s.png" % name)
    finally: T.v5_people(False)
