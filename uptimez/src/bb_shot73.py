"""THE BIG BANG (E17) P7b step 4: 7.3, Father turns away (D9), as held keys from the asset library (20 Dec, Tomas
"do 2-6 step by step" / "Proceed").

Key A is the board's own 7.3 (Father seated on mark 2, looking at Don); key B is a Gemini paint on that same frame
(`gemini/work_7_3.png` -> `gemini/gemini_7_3_turn.png`) asked to turn him to side profile, looking to the LEFT, drawn
from his turnaround sheet (uptimez asset library v2, `father_library_T_turn.png`, the seated and head side cells).
Only the pixels the paint changed (a difference mask in his box, holes filled, feathered) go over key A, so the set
stays the board's. A cut, not a dissolve: A holds while the whine is still on, B lands on the 7.3 silence.
  python3 bb_shot73.py   ->  runway/shot73/bb_7_3_v1.mp4 (1.0 s) + a check sheet
"""
import os
import sys
import subprocess
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage

HERE = os.path.dirname(os.path.abspath(__file__))
EP = os.path.join(HERE, "..", "the-big-bang")
OUT = os.path.join(EP, "runway", "shot73")
V = 1
BOX = (0, 380, 300, 960)            # Father's box at 540 (the chair, his head, his shoes)
A_LEN, LEN, FPS = 0.3, 1.0, 30


def key_b(a_rgb):
    g = Image.open(os.path.join(EP, "gemini", "gemini_7_3_turn.png")).convert("RGB").resize(a_rgb.size, Image.LANCZOS)
    A = np.asarray(a_rgb).astype(int); G = np.asarray(g).astype(int)
    d = np.abs(A - G).max(-1) > 40
    box = np.zeros_like(d); x0, y0, x1, y1 = BOX; box[y0:y1, x0:x1] = True
    m = ndimage.binary_opening(d & box, iterations=1)
    m = ndimage.binary_closing(m, iterations=4)
    lab, n = ndimage.label(m)
    if n:
        sz = ndimage.sum(np.ones_like(lab), lab, range(1, n + 1))
        m = np.isin(lab, 1 + np.where(sz > 400)[0])
    m = ndimage.binary_fill_holes(ndimage.binary_dilation(m, iterations=3))
    ma = Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2))
    return Image.composite(g, a_rgb, ma), m


def main():
    sys.path.insert(0, HERE); os.chdir(HERE)
    import bb_talkboard3 as T
    T.CLIPS.pop("7.3", None)
    T.setup()
    import bb_talkboard as B
    surf, heads, cam = B.key_image("7.3")
    os.makedirs(OUT, exist_ok=True)
    pa = os.path.join(OUT, "key_a.png"); surf.write_to_png(pa)
    a = Image.open(pa).convert("RGB")
    b, m = key_b(a)
    b.save(os.path.join(OUT, "key_b.png"))
    fr = os.path.join(OUT, "fr"); os.makedirs(fr, exist_ok=True)
    n = int(round(LEN * FPS)); na = int(round(A_LEN * FPS))
    for i in range(n):
        (a if i < na else b).save(os.path.join(fr, "%04d.png" % i))
    mp = os.path.join(OUT, "bb_7_3_v%d.mp4" % V)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", os.path.join(fr, "%04d.png"),
                    "-vf", "scale=540:960", "-c:v", "libx264", "-preset", "veryfast", "-crf", "14", "-pix_fmt", "yuv420p",
                    mp], check=True)
    sh = Image.new("RGB", (540 * 2 + 600, 960), "white")
    sh.paste(a, (0, 0)); sh.paste(b, (540, 0))
    sh.paste(b.crop((0, 380, 300, 960)).resize((600, 1160 * 600 // 600)).crop((0, 0, 600, 960)), (1080, 0))
    sh.save(os.path.join(EP, "v4", "bb_p7b_step4_73_keys.png"))
    print("wrote", mp, n, "frames; mask px", int(m.sum()))


if __name__ == "__main__":
    main()
