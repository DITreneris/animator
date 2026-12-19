import sys, os, itertools
sys.path.insert(0, ".")
import rv_board4_act1  # noqa
import ctm_scenes as CS
import bld_blocking as B, bld_rooms as R, bld_talk as T, speech
import ctm_big_hands
ctm_big_hands.SOFIA[0] = True; ctm_big_hands.BAG[0] = True; T.INVITE[0] = False
ctm_big_hands.install()
speech.series_look()
from PIL import Image
which = sys.argv[1]
if which == "1.5b":
    who = [("sofia", (3.85, 7.35), B.DISP)]
    lines = [("sofia", "Charming. In a historical sense.")]
    grid = [(x, y) for y in (5.4, 5.9) for x in (3.2, 3.5, 4.4, 4.7)]
    base = dict(id="1.5b", t=2.5, open=0.0, lit=5, hands="sofia: quiet, quiet")
else:
    who = [("sofia", (3.0, 7.15), (3.95, 7.25, 1.9)), ("client", (3.95, 7.25), (3.0, 7.15, 1.6))]
    lines = [("client", "Going up?"), ("sofia", "Professionally, yes.")]
    grid = [(3.5, 5.6)]
    T.EAR_SAFE["client"] = 0.35    # 2.2b: the tip under his sideburn, on the cheek at mouth height (looked at 3x)
    base = dict(id="2.2b", t=2.4, open=1.0, hands="gemini")
res = []
for i, (x, y) in enumerate(grid):
    cid = "S%d" % i
    B.CAMS3[cid] = ("lobby", R.Cam(x, y, (0, 1), f=B.MED), "search")
    src = dict(base, cam=cid, who=who)
    CS.EXTRA[base["id"]] = src
    plain = "/tmp/cs_%s_%d_plain.png" % (base["id"], i)
    T.v5_people(True)
    try:
        R.render(B.shot3_fn(src), B.MOOD["lobby"]).write_to_png(plain)
        heads = T.heads_building(src)
    finally:
        T.v5_people(False)
    T.src_id[0] = base["id"]
    out = "/tmp/cs_%s_%d.png" % (base["id"], i)
    got = T.place(plain, out, lines, heads)
    ok = all(not g[4] for g in got) and len(got) == len(lines)
    res.append((i, x, y, ok, out if ok else plain, [g[4] for g in got if g[4]]))
    print(i, x, y, "CLEAR" if ok else "fail", [g[4] for g in got if g[4]][:1], flush=True)
W = Image.new("RGB", (len(res) * 275, 500), "white")
from PIL import ImageDraw
d = ImageDraw.Draw(W)
for j, (i, x, y, ok, p, f) in enumerate(res):
    W.paste(Image.open(p).convert("RGB").resize((270, 480)), (j * 275, 0))
    d.text((j * 275 + 4, 484), "%d (%.1f,%.1f) %s" % (i, x, y, "CLEAR" if ok else "fail"), fill=(0, 0, 0))
W.save("/tmp/cs_%s.png" % base["id"])
