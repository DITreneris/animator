# 2.3c (16 Dec, ledger 153): "After you." / "I know." moved into the car (grill). Blocking v3's 2.3c at a wider car
# camera (0.75, -1.0, eye 1.6, B3's f): B3 itself left Sofía no wall. Tips: the Client's at mouth height (not on the
# sideburn), Sofía's on the cheek between her eye and the earring (looked at 1.5x).
import sys
sys.path.insert(0, ".")
import rv_board4_act1  # noqa
import bld_blocking as B, bld_rooms as R, bld_talk as T, ctm_scenes as CS, speech
import ctm_big_hands
ctm_big_hands.SOFIA[0] = True; ctm_big_hands.BAG[0] = True; T.INVITE[0] = False; ctm_big_hands.install()
speech.series_look()
ST = "../coming-to-the-meeting/stills/"
B.CAMS3["B3w"] = ("car", R.Cam(0.75, -1.0, (0, 1), eye=1.6, f=B.CAMS3["B3"][1].f), "2.3c wide")
src = dict(CS.shot_src("2.3c"), cam="B3w"); src.pop("patch", None)
T.v5_people(True)
try:
    R.render(B.shot3_fn(src), B.MOOD["car"]).write_to_png(ST + "ctm_2.3c_plain.png")
    heads = T.heads_building(src)
finally:
    T.v5_people(False)
T.src_id[0] = "2.3c"
T.EAR_SAFE["client"] = 0.42; T.EAR_SAFE["sofia"] = 0.33
for lines, out in (([("client", "After you.")], "ctm_2.3c_talk1.png"),
                   ([("client", "After you."), ("sofia", "I know.")], "ctm_2.3c_talk.png")):
    got = T.place(ST + "ctm_2.3c_plain.png", ST + out, lines, heads)
    for g in got:
        print(out, g[0], [round(v) for v in g[2]], [round(v) for v in g[3]], g[4] or "ok")
