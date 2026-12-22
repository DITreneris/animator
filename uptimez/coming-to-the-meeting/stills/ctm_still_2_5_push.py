"""2.5 pick A (Tomas, 17 Dec, ledger 167): for "Is he awake?" the camera pushes in on the Client until Father and
Sofía leave the frame; the Client's line goes on the wall to his left. The pushed still is rendered at 3x and cut
down, not upscaled. WINDOW is the push's end, in 540 px still coordinates (9:16)."""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "src")); os.chdir(os.path.join(HERE, "..", "..", "src"))
import cairo
import rv_board4_act1  # noqa
import bld_blocking as B, bld_rooms as R, bld_talk as T, ctm_scenes as CS
import speech
import ctm_big_hands
from PIL import Image
ctm_big_hands.SOFIA[0] = True; ctm_big_hands.BAG[0] = True; T.INVITE[0] = False; ctm_big_hands.install()
WINDOW = (125, 216, 365, 643)          # x0, y0, x1, y1: Sofía's face ends at 125, Father's starts at 365
K = 3
src = dict(CS.shot_src("2.5"))
src["who"] = list(src["who"]) + [("father", (3.3, 4.45), (3.35, 5.2, 1.9))]
s = dict(src); s.pop("patch", None); s.pop("patch_v4", None)
T.v5_people(True)
try:
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, R.WF * K, R.HF * K)
    c = cairo.Context(surf); c.scale(K, K)
    c.set_source_rgb(*R.C["sky"]); c.paint()
    B.shot3_fn(s)(c)
    if R.STYLE[0]:
        R.mood(c, *B.MOOD[B.CAMS3[s["cam"]][0]])
        import kit; kit.grain(R._K(c), 0.06)
finally:
    T.v5_people(False)
T.v5_people(True)
try:
    heads = T.heads_building(s)      # after the drawing: measuring first left the board's props in (16 Dec)
finally:
    T.v5_people(False)
big = "/tmp/ctm_2.5_x3.png"; surf.write_to_png(big)
x0, y0, x1, y1 = WINDOW
z = 540.0 / (x1 - x0)
Image.open(big).convert("RGB").crop((x0 * K, y0 * K, x1 * K, y1 * K)).resize((540, 960), Image.LANCZOS).save(
    os.path.join(HERE, "ctm_2.5p_plain.png"))
ph = {w: ((hx - x0) * z, (hy - y0) * z, r * z) for w, (hx, hy, r) in heads.items()}
ph = {w: h for w, h in ph.items() if -h[2] < h[0] < 540 + h[2]}
print("zoom", z, "heads", ph)
speech.series_look()
T.src_id[0] = "2.5p"
got = T.place(os.path.join(HERE, "ctm_2.5p_plain.png"), os.path.join(HERE, "ctm_2.5p_talk.png"),
              [("client", "Is he awake?")], {w: h for w, h in ph.items() if w == "client"})
for who, text, box, tip, f in got:
    print(who, repr(text), "box", box, "tip", tip, "FAULT" if f else "ok", f or "")
