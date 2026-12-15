"""bld_office's v5 run with the board v6 switches (stills to /tmp/ctm_office_<sid>.png); the v5 board and doc untouched."""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); os.chdir(HERE)
import bld_office as O
import rv_board4_act1  # noqa: F401
import ctm_big_hands
ctm_big_hands.install()   # the big men's hands (15 Dec)
O.LIFT_GLOWS[0] = True
O.DOOR_BACK_X[0] = int(sys.argv[1]) if len(sys.argv) > 1 else 190
orig = O.board
O.board = lambda out, *a, **k: orig("/tmp/ctm_office_v6_board.png", *a, **k)
O.doc = lambda *a, **k: None
O.DOOR_ZOOM[0] = float(sys.argv[2]) if len(sys.argv) > 2 else 1.8
O.main()
