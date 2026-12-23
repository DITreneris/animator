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
V = 2
FPS = 30
LIFE = [V >= 2]
# v2 (21 Dec, polish #2, Tomas "proceed"; motion_gate M1: 44 still frames here, the film's worst hold): a take on the
# robot's screen face, the room's smoke moving, ash settling. No new face: its own eyes (measured on the key) moved,
# shut to a line, or curved to ^^ on the screen, as its smile is.
#   0.05-0.35 a glance at the throne (eyes left, up a little) and back by 0.5 (the line's start)
#   0.5-1.92 the line, eyes front; blink at 1.05
#   1.70 the accent on "REQUIRED.": a polite ^^ (anticipation: a 2-frame squash down), held to the end
EYES = [(415.0, 333.0), (458.0, 333.0)]
EYE_R = 10.0
WISPS = [((56.0, 559.0), 140.0), ((163.0, 663.0), 87.0), ((480.0, 733.0), 111.0)]   # the paint's three, base and height
WISP_BOXES = [(38, 412, 75, 562), (150, 570, 177, 666), (464, 616, 497, 736)]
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


def ease(u):
    u = max(0.0, min(1.0, u))
    return u * u * (3 - 2 * u)


def face(c, t):
    """the screen's eyes for time t: their place, a blink, the ^^ at the end"""
    import bb_life as LF
    gx = -6.0 * (ease((t - 0.05) / 0.15) - ease((t - 0.35) / 0.15))
    gy = -2.5 * (ease((t - 0.05) / 0.15) - ease((t - 0.35) / 0.15))
    happy = ease((t - 1.74) / 0.1)
    squash = 1.5 * (ease((t - 1.66) / 0.06) - ease((t - 1.74) / 0.08))     # down a little before the ^^
    k = LF.blink_curve(t, 1.05)
    for ex, ey in EYES:
        c.set_source_rgb(*SCREEN); c.arc(ex, ey, EYE_R + 2.2, 0, 2 * 3.14159); c.fill()
    for ex, ey in EYES:
        x, y = ex + gx, ey + gy + squash
        if happy > 0.5:                                                    # ^^: the eye's top arc, cyan line
            c.set_source_rgb(*CYAN); c.set_line_width(3.0); c.set_line_cap(cairo.LINE_CAP_ROUND)
            c.arc(x, y + 4, EYE_R * 0.8, 3.14159 * 1.12, 3.14159 * 1.88); c.stroke()
        elif k > 0.6:
            c.set_source_rgb(*CYAN); c.set_line_width(3.0); c.set_line_cap(cairo.LINE_CAP_ROUND)
            c.move_to(x - EYE_R * 0.8, y); c.line_to(x + EYE_R * 0.8, y); c.stroke()
        else:
            c.save(); c.translate(x, y); c.scale(1.0, 1.0 - 0.8 * max(k, 0) - 0.15 * (squash / 1.5))
            c.arc(0, 0, EYE_R, 0, 2 * 3.14159); c.restore()
            c.set_source_rgb(*CYAN); c.fill()


def unwisp(img):
    """the paint's three still wisps off (inpainted from the room round them): moving ones are drawn instead"""
    import cv2
    w, h, st = img.get_width(), img.get_height(), img.get_stride()
    a = np.ndarray((h, st // 4, 4), np.uint8, img.get_data())[:, :w]
    rgb = np.ascontiguousarray(a[..., :3])
    m = np.zeros(rgb.shape[:2], np.uint8)
    lite = (rgb.min(2) > 160) & (rgb.max(2).astype(int) - rgb.min(2) < 30)
    for x0, y0, x1, y1 in WISP_BOXES:
        m[y0:y1, x0:x1] = lite[y0:y1, x0:x1]
    m = cv2.dilate(m, np.ones((5, 5), np.uint8))
    a[..., :3] = cv2.inpaint(rgb, m * 255, 5, cv2.INPAINT_TELEA)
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
    if LIFE[0]:
        unwisp(img)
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
        if LIFE[0]:
            import bb_life as LF
            for k_, ((wx, wy), hgt) in enumerate(WISPS):
                LF.wisp(c, (wx, wy), t, n=3, rise=hgt, lean=18.0, col=(0.90, 0.90, 0.91), al=0.95, lw=4.2, seed=k_ * 1.9)
            face(c, t)
        smile(c, env[i])
        if LIFE[0]:
            LF.dust(c, t, n=22, seed=17, col=(0.14, 0.12, 0.11))
            LF.dust(c, t + 0.7, n=14, seed=41, col=(0.82, 0.80, 0.78))     # ash: light flakes over the dark walls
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
