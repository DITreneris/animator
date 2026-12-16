"""Office reframes for lines v6 (16 Dec, ledger 149): 3.2b (Don's "Mm… boom." under the guard) and 3.3b (Pam's
"Coffee?"), the v5 shots s32 / s33v2 at a new camera, with ctm_office_one's switches.
python3 ctm_office_reframe.py <sid> <cx> <cy> <zoom> <out.png>"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); os.chdir(HERE)
import bld_office as O
import rv_board4_act1  # noqa: F401
import ctm_big_hands
ctm_big_hands.install()
sid, cx, cy, z, out = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), sys.argv[5]
O.LIFT_GLOWS[0] = True; O.DOOR_BACK_X[0] = 190; O.DOOR_ZOOM[0] = 1.8
O.V3[0] = True; O.BLOCK_X[0] = 694; O.BACK_X[0] = (864, 858)
O.door_setup(); O.DOOR_BASE[0] = True
base = {"3.2b": O.s32, "3.3b": O.s33v2}[sid]
fn = lambda: dict(base(), cam=(cx, cy, z))
O._sheet = lambda *a, **k: None
O.board("/tmp/_one.png", {sid: fn}, {sid: "new"}, [(sid, 1.0, "office")], "one")
os.replace("/tmp/ctm_office_%s.png" % sid, out)
