import sys
sys.path.insert(0, ".")
import rv_board4_act1  # noqa
import bld_blocking as B, bld_rooms as R, bld_talk as T, ctm_scenes as CS
import ctm_big_hands
ctm_big_hands.SOFIA[0] = True; ctm_big_hands.BAG[0] = True; T.INVITE[0] = False; ctm_big_hands.install()
R.LAND6[0] = True; R.FLOORSIGN[0] = True
src = dict(CS.shot_src("2.5")); src.pop("patch", None); src.pop("patch_v4", None)
cl = [w for w in src["who"] if w[0] == "client"][0]
src["who"] = [("client", (cl[1][0], 4.42), cl[2]) if w[0] == "client" else w for w in src["who"]]
T.v5_people(True)
try:
    R.render(B.shot3_fn(src), B.MOOD[B.CAMS3[src["cam"]][0]]).write_to_png("/tmp/gk/s25_new.png")
finally:
    T.v5_people(False)
