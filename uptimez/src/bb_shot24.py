"""THE BIG BANG (E17) P7b step 4: 2.4, the Client checks his watch (script: "the Client's eyes: watch, Don, watch"),
as held keys painted by Gemini on the board's own 2.4 frame (20 Dec), the method of bb_shot73.

  gemini/work_2_4.png        the board's 2.4 key (phase "watch") at 1080
  gemini/gemini_2_4_watch.png  the watch arm raised, he looks down at it (his hands as his library sheet)
  gemini/gemini_2_4_look.png   the same arm, his head turned to Don
Per phase of B.SPLIT["2.4"] (watch / don / rattle) the board's key is drawn as before (Don's eyes, the cups' rattle)
and only the Client's changed pixels (a difference mask in his box) are laid over it: watch, look, watch.
  python3 bb_shot24.py   ->  runway/shot24/bb_2_4_v1.mp4
"""
import os
import sys
import subprocess
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage

HERE = os.path.dirname(os.path.abspath(__file__))
EP = os.path.join(HERE, "..", "the-big-bang")
OUT = os.path.join(EP, "runway", "shot24")
V = 1
BOX = (0, 120, 330, 960)
PAINT = {"watch": "gemini_2_4_watch.png", "don": "gemini_2_4_look.png", "rattle": "gemini_2_4_watch.png"}
FPS = 30


def lay(key, paint, work):
    g = Image.open(os.path.join(EP, "gemini", paint)).convert("RGB").resize(key.size, Image.LANCZOS)
    w = Image.open(os.path.join(EP, "gemini", "work_2_4.png")).convert("RGB").resize(key.size, Image.LANCZOS)
    G = np.asarray(g).astype(int); W = np.asarray(w).astype(int)
    d = np.abs(G - W).max(-1) > 40
    box = np.zeros_like(d); x0, y0, x1, y1 = BOX; box[y0:y1, x0:x1] = True
    m = ndimage.binary_closing(ndimage.binary_opening(d & box, iterations=1), iterations=4)
    lab, n = ndimage.label(m)
    if n:
        sz = ndimage.sum(np.ones_like(lab), lab, range(1, n + 1))
        m = np.isin(lab, 1 + np.where(sz > 300)[0])
    m = ndimage.binary_fill_holes(ndimage.binary_dilation(m, iterations=3))
    ma = Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2))
    return Image.composite(g, key, ma)


def main():
    sys.path.insert(0, HERE); os.chdir(HERE)
    import bb_talkboard3 as T
    T.CLIPS.pop("2.4", None)
    T.setup()
    import bb_talkboard as B
    L = T.LENS["2.4"]
    ph = B.SPLIT["2.4"]
    keys = {}
    os.makedirs(OUT, exist_ok=True)
    for p in ph:
        B.PHASE[0] = p
        surf, _, _ = B.key_image("2.4")
        pa = os.path.join(OUT, "key_%s.png" % p); surf.write_to_png(pa)
        keys[p] = lay(Image.open(pa).convert("RGB"), PAINT[p], None)
        keys[p].save(os.path.join(OUT, "key_%s_g.png" % p))
    fr = os.path.join(OUT, "fr"); os.makedirs(fr, exist_ok=True)
    for f in os.listdir(fr):
        os.remove(os.path.join(fr, f))
    n = int(round(L * FPS))
    for i in range(n):
        keys[ph[min(len(ph) - 1, int(i / n * len(ph)))]].save(os.path.join(fr, "%04d.png" % i))
    mp = os.path.join(OUT, "bb_2_4_v%d.mp4" % V)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", os.path.join(fr, "%04d.png"),
                    "-vf", "scale=540:960", "-c:v", "libx264", "-preset", "veryfast", "-crf", "14", "-pix_fmt", "yuv420p",
                    mp], check=True)
    sh = Image.new("RGB", (540 * 3, 960), "white")
    for i, p in enumerate(ph):
        sh.paste(keys[p], (540 * i, 0))
    sh.save(os.path.join(EP, "v4", "bb_p7b_step4_24_keys.png"))
    print("wrote", mp, n, "frames")


if __name__ == "__main__":
    main()
