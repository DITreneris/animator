"""THE BIG BANG (E17) P7b step 5: 7.1, Don signs the REPAIR $80 page (Runway, 20 Dec, Tomas "Proceed", 128 credits).

The take (`runway/sign71/rw71_v1.mp4`, Seedance 2.6, first + last frame = the board's 7.1 key without / with the
signature) is cut 0.9-3.0 s and sped x1.5 (the signature drawn left to right), then the last frame holds while the red
APPROVED stamp lands on the page (3 frames from 1.3x to 1.0x; the thud in `bb_talkboard3.foley`, STAMP71_AT), as the
stamp of 1.2 at the opening.
  python3 bb_shot71.py   ->  runway/sign71/bb_7_1_v1.mp4 (LEN s)
"""
import os
import subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(HERE, "..", "the-big-bang", "runway", "sign71")
V = 1
IN, OUT_T, SPEED = 0.9, 3.0, 1.5
HOLD = 0.35
STAMP_C = (219, 622)            # on the page at 540, under $80 over the signature
STAMP_AT = (OUT_T - IN) / SPEED   # the stamp lands as the signing ends
LEN = STAMP_AT + HOLD
FPS = 30


def stamp(scale=1.0):
    f = ImageFont.truetype("DejaVuSans-Bold.ttf", int(10 * scale))
    w, h = int(64 * scale), int(19 * scale)
    st = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(st)
    d.rounded_rectangle((1, 1, w - 2, h - 2), radius=int(4 * scale), outline=(200, 25, 25, 235), width=max(2, int(2 * scale)))
    tw = d.textlength("APPROVED", font=f)
    d.text(((w - tw) / 2, h * 0.12), "APPROVED", fill=(200, 25, 25, 235), font=f)
    return st.rotate(14, expand=True, resample=Image.BICUBIC)


def main():
    fr = os.path.join(D, "fr"); os.makedirs(fr, exist_ok=True)
    for f in os.listdir(fr):
        os.remove(os.path.join(fr, f))
    src = os.path.join(D, "rw71_v1.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(IN), "-t", str(OUT_T - IN), "-i", src,
                    "-vf", "setpts=PTS/%g,fps=%d,scale=540:960" % (SPEED, FPS), os.path.join(fr, "a%04d.png")], check=True)
    a = sorted(f for f in os.listdir(fr) if f.startswith("a"))
    last = Image.open(os.path.join(fr, a[-1])).convert("RGB")
    n_hold = int(round(HOLD * FPS))
    for i in range(n_hold):
        im = last.copy().convert("RGBA")
        st = stamp([1.3, 1.12, 1.0][min(i, 2)])
        im.alpha_composite(st, (STAMP_C[0] - st.width // 2, STAMP_C[1] - st.height // 2))
        im.convert("RGB").save(os.path.join(fr, "b%04d.png" % i))
    lst = os.path.join(fr, "list.txt")
    with open(lst, "w") as f:
        for x in a + sorted(x for x in os.listdir(fr) if x.startswith("b")):
            f.write("file '%s'\nduration %f\n" % (os.path.join(fr, x), 1 / FPS))
    mp = os.path.join(D, "bb_7_1_v%d.mp4" % V)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-vf", "fps=%d" % FPS,
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "14", "-pix_fmt", "yuv420p", mp], check=True)
    print("wrote", mp, len(a), "+", n_hold, "frames; stamp at %.2f s, len %.2f s" % (STAMP_AT, LEN))


if __name__ == "__main__":
    main()
