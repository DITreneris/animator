"""The Zoe film's pictures out of Tomas's Gemini clips (the clips are not in git, nor are these pictures: 270 MB).
    python3 wom_zoe_clips.py <folder with the clips>   -> wom_zoe/ruby_green/{a,c,d}NNN.png, wom_zoe/cain_clip/NNN.jpg
a = ..9dbcb6e8.mp4 "who is he" / c = ..fe06abb5.mp4 "our witness", "thank you" / d = ..0fe90b87.mp4 the last two lines and the first two / cain = ..4bb79d85.mp4
NNN is the clip's own frame, from 1, at 24 a second. d208-212: his mouths on the hand of d207, because there her arm drops."""
import glob, os, sys, subprocess, tempfile, cv2, numpy as np
H = os.path.join(os.path.dirname(os.path.abspath(__file__)), "wom_zoe"); CLIPS = {"a": ("9dbcb6e8", 112, 148), "c": ("fe06abb5", 1, 213), "d": ("0fe90b87", 1, 212)}


def frames(src, key, out):
    f = sorted(glob.glob(os.path.join(src, "*%s*.mp4" % key)))
    if not f: sys.exit("no clip *%s*.mp4 in %s" % (key, src))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f[0], "-vsync", "0", os.path.join(out, "%03d.png")], check=True)


def mouths(I):
    b = I(207); g = lambda x: np.float32(cv2.cvtColor(x[250:350, 190:470], cv2.COLOR_BGR2GRAY)); w = cv2.createHanningWindow((280, 100), cv2.CV_32F); o = {}
    for k in range(208, 213):
        (dx, dy), _ = cv2.phaseCorrelate(g(I(k)), g(b), w); q = cv2.warpAffine(I(k), np.float32([[1, 0, dx], [0, 1, dy]]), (720, 1280)); e = np.zeros((1280, 720), np.uint8); cv2.ellipse(e, (334, 384), (92, 52), -4, 0, 360, 255, -1); a = cv2.GaussianBlur(e, (9, 9), 0)[..., None] / 255.; o[k] = np.uint8(b * (1 - a) + q * a)
    return o


def green(src, dst):
    os.makedirs(dst, exist_ok=True)
    for n, (key, a, b) in CLIPS.items():
        with tempfile.TemporaryDirectory() as t:
            frames(src, key, t); I = lambda k: cv2.imread(os.path.join(t, "%03d.png" % k)); new = mouths(I) if n == "d" else {}
            for k in range(a, b + 1): cv2.imwrite(os.path.join(dst, "%s%03d.png" % (n, k)), new[k] if k in new else I(k))


if __name__ == "__main__":
    green(sys.argv[1], os.path.join(H, "ruby_green")); c = os.path.join(H, "cain_clip"); os.makedirs(c, exist_ok=True)
    with tempfile.TemporaryDirectory() as t:
        frames(sys.argv[1], "4bb79d85", t); [cv2.imwrite(os.path.join(c, "%03d.jpg" % k), cv2.imread(os.path.join(t, "%03d.png" % k)), [cv2.IMWRITE_JPEG_QUALITY, 95]) for k in range(1, 122)]
