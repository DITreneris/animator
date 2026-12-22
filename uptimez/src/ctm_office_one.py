"""One office still with the board v6 switches: python3 ctm_office_one.py <sid> [stool] <out.png> (ledger 129)."""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); os.chdir(HERE)
import bld_office as O
import rv_board4_act1  # noqa: F401
import ctm_big_hands
ctm_big_hands.install()
sid, out = sys.argv[1], sys.argv[-1]
O.LIFT_GLOWS[0] = True; O.DOOR_BACK_X[0] = 190; O.DOOR_ZOOM[0] = 1.8
O.V3[0] = True; O.BLOCK_X[0] = 694; O.BACK_X[0] = (864, 858)
O.door_setup(); O.DOOR_BASE[0] = True
O.STOOL_36[0] = "stool" in sys.argv
fn = {"3.6": O.s36v5, "3.6b": O.s36b}[sid]
O._sheet = lambda *a, **k: None
O.board("/tmp/_one.png", {sid: fn}, {sid: "R''"}, [(sid, 1.0, "office")], "one")
os.replace("/tmp/ctm_office_%s.png" % sid, out)
