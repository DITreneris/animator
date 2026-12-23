import sys
sys.path.insert(0, ".")
import rv_board4_act1  # noqa
import bld_talk as T, speech
speech.series_look()
T.src_id[0] = "1.1c"
speech.MAX_W[0] = 140                  # two rows: the glass between the guard and her is ~150 wide
T.AVOID["1.1c"] = [(405, 455, 540, 552), (410, 585, 500, 680), (0, 380, 152, 960)]   # + the guard     # the plate, the intercom
T.EAR_SAFE["sofia"] = 0.4
got = T.place("/tmp/gv/plain11c.png", "/tmp/gv/talk11c.png", [("sofia", "Hi, I'm on the list.")], {"sofia": (367, 525, 50)})
print(got)
