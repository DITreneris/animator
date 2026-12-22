import sys, os
HERE = "/home/claude/ditreneris/animator/uptimez/src"; sys.path.insert(0, HERE); os.chdir(HERE)
import bld_office as O
import rv_board4_act1 as A
import ctm_big_hands
ctm_big_hands.install()
cx, cy, z, out = float(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
fn = lambda: dict(A.s11a(), cam=(cx, cy, z))
O._sheet = lambda *a, **k: None
O.board("/tmp/_one.png", {"K1a": fn}, {"K1a": "new"}, [("K1a", 1.0, "office")], "one")
os.replace("/tmp/ctm_office_K1a.png", out)
