import sys, os
sys.path.insert(0, ".")
import rv_board4_act1  # noqa
import ctm_scenes as CS, bld_blocking as B, bld_rooms as R, bld_talk as T, speech
import ctm_big_hands
ctm_big_hands.SOFIA[0] = True; ctm_big_hands.BAG[0] = True; T.INVITE[0] = False
ctm_big_hands.install(); speech.series_look()
STL = "../coming-to-the-meeting/stills/"
import numpy as np
from PIL import Image
def heads_of(src):
    T.v5_people(True)
    try: return T.heads_building(src)
    finally: T.v5_people(False)
jobs = []
# 2.2b: the closer two-shot (cam (3.5, 5.6)), the Client's line alone
B.CAMS3["S22b"] = ("lobby", R.Cam(3.5, 5.6, (0, 1), f=B.MED), "2.2b")
src22 = dict(id="2.2b", t=2.4, open=1.0, hands="gemini", cam="S22b",
             who=[("sofia", (3.0, 7.15), (3.95, 7.25, 1.9)), ("client", (3.95, 7.25), (3.0, 7.15, 1.6))])
T.EAR_SAFE["client"] = 0.35
jobs.append(("2.2b", STL + "ctm_2.2b_plain.png", [("client", "Going up?")], heads_of(src22), STL + "ctm_2.2b_talk.png"))
T.src_id[0] = "2.2b"
# run one by one (EAR_SAFE differs per shot)
out = []
for sid, plain, lines, heads, both in jobs:
    T.src_id[0] = sid
    dst = STL + "ctm_%s_talk1.png" % sid
    got = T.place(plain, dst, lines, heads)
    print(sid, [(g[0], g[4]) for g in got])
    out.append((sid, dst, both))
del T.EAR_SAFE["client"]
# 2.4b: the board's own place, the Client's line alone (OVER_HAIR as approved)
T.src_id[0] = "2.4b"
got = T.place("/tmp/ctm_scenes/2.4b_plain.png", STL + "ctm_2.4b_talk1.png", [("client", "After you.")], heads_of(CS.shot_src("2.4b")))
print("2.4b", [(g[0], g[4]) for g in got]); out.append(("2.4b", STL + "ctm_2.4b_talk1.png", "/tmp/ctm_scenes/2.4b.png"))
# 2.5: Sofía's line alone (bub5's heads)
T.src_id[0] = "2.5"
got = T.place(STL + "ctm_2.5_plain.png", STL + "ctm_2.5_talk1.png", [("sofia", "He's expecting you.")], heads_of(CS.shot_src("2.5")))
print("2.5", [(g[0], g[4]) for g in got]); out.append(("2.5", STL + "ctm_2.5_talk1.png", STL + "ctm_2.5_talk.png"))
# the first bubble must sit exactly where it sits in the two-bubble still
for sid, one, both in out:
    a = np.asarray(Image.open(one).convert("RGB")).astype(int); b = np.asarray(Image.open(both).convert("RGB")).astype(int)
    p = np.asarray(Image.open(one.replace("_talk1", "_plain") if "2.4b" not in sid else "/tmp/ctm_scenes/2.4b_plain.png").convert("RGB")).astype(int)
    m = np.abs(a - p).sum(2) > 30
    print(sid, "first bubble px", int(m.sum()), "differs from the two-bubble still in", int((np.abs(a - b).sum(2)[m] > 30).sum()))
