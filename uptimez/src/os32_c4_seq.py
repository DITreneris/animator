"""One Star v32, 4.3a from Tomas's four Gemini frames (21 Dec 20:22, "darom 1"). **Exception, this shot only**
(as 3.5's Runway take): the Client in 4.3a is Gemini's whole frame, his arm included; the rig can't reach Gemini's
arm in frames 02-04 (35-58 px off), and moved onto the rig the piece leaves the pocket. 4.3s (OS-C5) stays ours.

Gemini drew the four on OS-C5's camera shifted 54 px up (the head matches at scale 1.0): shifted back here.
Order: C4_04 hand in the pocket -> 03 the piece coming out -> 02 out to the flap -> 01 lifted to the chest -> cut
to 4.3s (OS-C5_check, the piece up by his head). Held drawings, no blends (paper cut-out).

  python3 os32_c4_seq.py          -> gemini32/batch2/c4seq/*_al.png, OS-C4_seq_strip.png (10 fps, 0.0-1.8 s)
  python3 os32_c4_seq.py clip     -> gemini32/batch2/c4seq/os32_4.3a_4.3s_v1.mp4 (only on Tomas's word)
"""
import os
import subprocess
import sys
import numpy as np
from PIL import Image, ImageDraw

D = os.path.join(os.path.dirname(__file__), "..", "customer-success", "gemini32", "batch2")
SEQ = os.path.join(D, "c4seq")
SHIFT = 54
FPS = 30
# (drawing, frames at 30 fps): 4.3a = 1.30 s, then 4.3s held 0.5 s here (its full length is the scene's)
TIMING = [("C4_04", 12), ("C4_03", 6), ("C4_02", 6), ("C4_01", 15), ("C5", 15)]


def aligned(name):
    if name == "C5":
        return Image.open(os.path.join(D, "OS-C5_check.png")).convert("RGB")
    p = os.path.join(SEQ, name + "_al.png")
    if not os.path.exists(p):
        g = np.asarray(Image.open(os.path.join(SEQ, name + ".png")).convert("RGB").resize((1080, 1920)))
        sh = np.empty_like(g); sh[SHIFT:] = g[:-SHIFT]; sh[:SHIFT] = g[:1]
        Image.fromarray(sh).save(p)
    return Image.open(p).convert("RGB")


def frames():
    out = []
    for name, n in TIMING:
        im = aligned(name)
        out += [(name, im)] * n
    return out


def strip():
    fr = frames()
    picks = fr[::3]                                   # 10 fps
    w, h = 216, 384
    cols = 6
    rows = (len(picks) + cols - 1) // cols
    sh = Image.new("RGB", (w * cols, (h + 28) * rows), "white")
    d = ImageDraw.Draw(sh)
    for i, (name, im) in enumerate(picks):
        x, y = (i % cols) * w, (i // cols) * (h + 28)
        sh.paste(im.resize((w, h)), (x, y + 28))
        d.text((x + 6, y + 8), "%.1f s  %s" % (i / 10, name), fill=(0, 0, 0))
    sh.save(os.path.join(D, "OS-C4_seq_strip.png"))


def clip():
    tmp = os.path.join(SEQ, "clip")
    os.makedirs(tmp, exist_ok=True)
    for i, (_, im) in enumerate(frames()):
        im.save(os.path.join(tmp, "f%03d.png" % i))
    out = os.path.join(SEQ, "os32_4.3a_4.3s_v1.mp4")
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-framerate", str(FPS), "-i", os.path.join(tmp, "f%03d.png"),
                    "-c:v", "libx264", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-colorspace", "bt709",
                    "-color_primaries", "bt709", "-color_trc", "bt709", out], check=True)
    return out


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "clip":
        print(clip())
    else:
        strip()
        print("ok")
