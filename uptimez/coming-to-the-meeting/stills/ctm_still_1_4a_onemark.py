import sys
sys.path.insert(0, ".")
import rv_board4_act1  # noqa
import bld_blocking as B, bld_rooms as R, bld_talk as T, ctm_scenes as CS
import ctm_big_hands
ctm_big_hands.SOFIA[0] = True; ctm_big_hands.BAG[0] = True; T.INVITE[0] = False; ctm_big_hands.install()
pass
src = dict(CS.shot_src("1.4a")); src.pop("patch", None); src.pop("patch_v4", None)
src['who'] = [('sofia', (4.05, 6.3), w[2]) if w[0] == 'sofia' else w for w in src['who']]; src['open'] = 1.0
T.v5_people(True)
try:
    R.render(B.shot3_fn(src), B.MOOD[B.CAMS3[src["cam"]][0]]).write_to_png("/tmp/gk/s14a.png")
finally:
    T.v5_people(False)
