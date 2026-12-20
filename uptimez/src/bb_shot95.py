"""THE BIG BANG (episode 17), P7 segment 2: shot 9.5 animated (20 Dec, Tomas: "Smile opens to the voice").

The board's 9.5 key (the robot by the untouched throne in the black room, no HR badge: Tomas "No badge anywhere")
held for the shot, the robot's smile opening and closing with "Human approval required." by the take's loudness (an
open smile drawn over the rig's arc, the screen's own colours), its bubble as the board placed it.

  python3 bb_shot95.py   ->  ../the-big-bang/runway/shot95/bb_9_5_v1.mp4 (540, no sound: the board mixes the take)
"""
import json
import os
import subprocess
import sys

import cairo
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "the-big-bang", "runway", "shot95")
V = 1
FPS = 30
SMILE = (422.0, 450.0, 362.0)           # the rig's smile at 540: x from, x to, its top y
SCREEN = (31 / 255.0, 42 / 255.0, 68 / 255.0)
CYAN = (150 / 255.0, 215 / 255.0, 225 / 255.0)


def smile(c, o):
    if o <= 0:
        return
    x0, x1, y = SMILE
    c.set_source_rgb(*SCREEN); c.rectangle(x0 - 4, y - 6, x1 - x0 + 8, 20); c.fill()
    d = 3.0 + 9.0 * o
    cx, w = (x0 + x1) / 2, (x1 - x0) / 2
    c.save(); c.translate(cx, y); c.scale(w, d)
    c.move_to(-1, 0); c.arc_negative(0, 0, 1, 3.14159, 0); c.close_path(); c.restore()
    c.set_source_rgb(0.04, 0.06, 0.11); c.fill_preserve()
    c.set_source_rgb(*CYAN); c.set_line_width(2.6); c.stroke()


BADGE = (396, 449, 477, 514)            # the HR badge and its clip baked into the Gemini paint (540): Tomas 20 Dec, "No
                                        # badge anywhere" -- inpainted from the robot's body round it


def unbadge(img):
    import cv2
    W, H = img.get_width(), img.get_height()
    d = np.ndarray((H, W, 4), np.uint8, img.get_data(), strides=(img.get_stride(), 4, 1))
    bgr = np.ascontiguousarray(d[..., :3])
    m = np.zeros((H, W), np.uint8)
    x0, y0, x1, y1 = BADGE
    m[y0:y1, x0:x1] = 255
    d[..., :3] = cv2.inpaint(bgr, m, 6, cv2.INPAINT_TELEA)
    img.mark_dirty()


def main():
    sys.path.insert(0, HERE); os.chdir(HERE)
    import bb_talkboard3 as T
    T.CLIPS.pop("9.5", None)
    T.setup()
    import bb_talkboard as B
    import bb_shot13 as S13
    tm = json.load(open(os.path.join(HERE, "..", "the-big-bang", "bb_timing_v3.json")))
    sh = [s for s in tm["shots"] if s["shot"] == "9.5"][0]
    ln = sh["lines"][0]
    L = T.LENS.get("9.5", sh["len"])
    n = int(round(L * FPS))
    env = S13.envelope(os.path.join(HERE, "bb_voices", "takes", "%s_%s.wav" % (ln["id"], ln["take"])), n, ln["at"])
    B.PHASE[0] = "x"
    img, heads, cam = B.key_image("9.5")
    unbadge(img)
    im_, fb = B.bubble(img, ln["text"], "robot", heads, cam)
    print("bubble", "ok" if not fb else fb)
    if fb:
        raise SystemExit("bubble fault")
    a = np.ndarray((960, 540, 4), np.uint8, img.get_data(), strides=(img.get_stride(), 4, 1)).copy()
    b = np.ndarray((960, 540, 4), np.uint8, im_.get_data(), strides=(im_.get_stride(), 4, 1)).copy()
    m = np.abs(b.astype(int) - a.astype(int)).max(axis=2) > 6
    on, off = ln["at"], min(L, ln["at"] + max(ln["len"] + 0.4, 1.0))
    os.makedirs(OUT, exist_ok=True)
    fr = os.path.join(OUT, "_frames"); os.makedirs(fr, exist_ok=True)
    for f in os.listdir(fr):
        os.remove(os.path.join(fr, f))
    for i in range(n):
        t = i / FPS
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 540, 960)
        c = cairo.Context(s); c.set_source_surface(img, 0, 0); c.paint()
        smile(c, env[i])
        s.flush()
        if on <= t < off:
            d = np.ndarray((960, 540, 4), np.uint8, s.get_data(), strides=(s.get_stride(), 4, 1))
            d[m] = b[m]
            s.mark_dirty()
        s.write_to_png(os.path.join(fr, "f%03d.png" % i))
    mp = os.path.join(OUT, "bb_9_5_v%d.mp4" % V)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", os.path.join(fr, "f%03d.png"),
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", mp], check=True)
    print("wrote", mp, n, "frames, %.2f s" % L)


if __name__ == "__main__":
    main()
