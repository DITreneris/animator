"""Ruby's on-air loops (P3a laugh, P3b sip: Runway, R01/R14 first = last) as the picture on a set's TV.
The set is drawn twice, its TV picture black and then white; every video frame is laid in by the linear rule
out = black + (white - black) * picture, so the bezel, the sheen and anything in front stay exactly as drawn.
The picture is the anchor's own 16:9 crop (rows CROP_Y..CROP_Y+608 of the 1080x1920 library frame: hair to chest).
Opt-in: no set script changes.
  python3 tv_loop_comp.py <loop.mp4> <out.mp4> [office|office_gemini] [crop_y]   (P3a 40, P3b 150: the mug)"""
import os, sys, subprocess
import cv2, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
SPLIT = os.path.join(HERE, "..", "split")
sys.path.insert(0, SPLIT); sys.path.insert(0, os.path.join(HERE, "..", "..", "src"))
LOOP, OUT = sys.argv[1], sys.argv[2]
SET = sys.argv[3] if len(sys.argv) > 3 else "office_gemini"
CROP_ARG = int(sys.argv[4]) if len(sys.argv) > 4 else None
STILL = "/tmp/_tv_black_still.png"
cv2.imwrite(STILL, np.zeros((1920, 1080, 3), np.uint8))
sys.argv = [sys.argv[0], STILL, "/tmp"]
import office_hands_s2 as OH                                # imports office_s2_v2 -> split_s2_v1 (canon setup)
SP = OH.O.SP
TV = (77, 132, 386)                                         # office_s2_v2: TV_OUT x + 7, top + 7, width - 14 (frame units)
CROP_Y = 40                                                 # the library frames: hair to chest (ruby_16x9 uses 470 for the hero film's framing)


def plates():
    keep = SP.ruby_16x9
    res = []
    try:
        for v in (0, 255):
            SP.ruby_16x9 = lambda v=v: np.full((608, 1080, 3), v, np.uint8)
            res.append(OH.render_gemini("V1") if SET == "office_gemini" else OH.O.render("V1"))
    finally:
        SP.ruby_16x9 = keep
    return res


if __name__ == "__main__":
    if CROP_ARG is not None:
        CROP_Y = CROP_ARG
    black, white = [p.astype(np.float32) for p in plates()]
    A = np.clip((white - black) / 255.0, 0, 1)
    x, y, w = TV; h = w * 9 / 16
    X, Y, Wd, Hd = round(x * 2), round(y * 2), round(w * 2), round(h * 2)
    cap = cv2.VideoCapture(LOOP)
    fps = cap.get(cv2.CAP_PROP_FPS)
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1080x1920", "-r",
                          str(fps), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p",
                          "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-an", OUT],
                         stdin=subprocess.PIPE)
    n = 0
    while True:
        ok, fr = cap.read()
        if not ok:
            break
        if fr.shape[:2] != (1920, 1080):
            fr = cv2.resize(fr, (1080, 1920), interpolation=cv2.INTER_LANCZOS4)
        pic = np.zeros_like(black)
        pic[Y:Y + Hd, X:X + Wd] = cv2.resize(fr[CROP_Y:CROP_Y + 608], (Wd, Hd), interpolation=cv2.INTER_AREA)
        out = black + A * pic
        p.stdin.write(np.clip(out, 0, 255).astype(np.uint8).tobytes()); n += 1
    p.stdin.close(); p.wait()
    print("frames", n, "->", OUT)
