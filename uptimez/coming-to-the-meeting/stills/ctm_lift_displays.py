# v42 (ledger 222): the lobby lift's display stepping in 1.5b (2 -> 3) and 2.2b (4 -> 3 -> 2 -> 1): the shot rendered
# again with each lit floor, only the display's box (where the renders differ) laid on the approved plain still
import sys, os
HERE = "/home/claude/ditreneris/animator/uptimez/src"; sys.path.insert(0, HERE); os.chdir(HERE)
import numpy as np
from PIL import Image
import rv_board4_act1  # noqa
import ctm_scenes as CS, bld_blocking as B, bld_rooms as R, bld_talk as T, ctm_big_hands
ctm_big_hands.SOFIA[0] = True; ctm_big_hands.BAG[0] = True; T.INVITE[0] = False; ctm_big_hands.install()
STL = "../coming-to-the-meeting/stills/"
B.CAMS3["S0"] = ("lobby", R.Cam(3.5, 5.4, (0, 1), f=B.MED), "1.5b")
B.CAMS3["S22b"] = ("lobby", R.Cam(3.5, 5.6, (0, 1), f=B.MED), "2.2b")
SHOTS = {"1.5b": (dict(id="1.5b", t=2.5, open=0.0, hands="sofia: quiet, quiet", cam="S0",
                       who=[("sofia", (3.85, 7.35), B.DISP)]), "ctm_1.5b3_plain.png", [2, 3]),
         "2.2b": (dict(id="2.2b", t=2.4, open=1.0, hands="gemini", cam="S22b",
                       who=[("sofia", (3.0, 7.15), (3.95, 7.25, 1.9)), ("client", (3.95, 7.25), (3.0, 7.15, 1.6))]),
                  "ctm_2.2b_plain.png", [4, 3, 2, 1])}
for sid, (src, plain, lits) in SHOTS.items():
    CS.EXTRA[sid] = src
    renders = {}
    for n in sorted(set(lits + [1, 6])):
        s2 = dict(src, lit=n)
        T.v5_people(True)
        try:
            R.render(B.shot3_fn(s2), B.MOOD["lobby"]).write_to_png("/tmp/_ld.png")
        finally:
            T.v5_people(False)
        renders[n] = np.asarray(Image.open("/tmp/_ld.png").convert("RGB")).astype(int)
    d = np.abs(renders[1] - renders[6]).max(2) > 20
    ys, xs = np.where(d); x0, x1, y0, y1 = xs.min() - 30, xs.max() + 30, ys.min() - 6, ys.max() + 6
    base = np.asarray(Image.open(STL + plain).convert("RGB").resize((540, 960))).copy()
    print(sid, "display box", x0, y0, x1, y1)
    for n in lits:
        o = base.copy(); o[y0:y1, x0:x1] = renders[n][y0:y1, x0:x1]
        Image.fromarray(o.astype(np.uint8)).save(STL + "ctm_%s_lit%d_plain.png" % (sid, n))
