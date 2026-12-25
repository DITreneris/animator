"""Mike burns, cut out of the green (Runway take r2, 3c43aae7): RGBA frames for any scene.   RW=/tmp/rw python3 cain_burning_key.py -> runway_cain/mike_burning{,_loop}.webm (VP9 with alpha, 24 fps)"""
import os, subprocess, cv2, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); RW = os.environ.get("RW", "/tmp/rw")


def key(n):
    """frame n (1..121) of f2: premultiplied nothing, straight alpha."""
    i = cv2.imread(os.path.join(RW, "f2", "%03d.png" % n)).astype(np.float32); b, g, r = cv2.split(i); m = np.maximum(b, r); a = 1 - np.clip((g - m - 14) / 70, 0, 1); i[..., 1] = np.minimum(g, m + 6)
    h = i[840:1480, 120:400]; sk = (h[..., 2] > h[..., 0] + 12) & (h[..., 2] > 90); h[..., 1] = np.where(sk, np.minimum(h[..., 1], .80 * h[..., 2]), h[..., 1]); h[..., 0] = np.where(sk, np.maximum(h[..., 0], .58 * h[..., 2]), h[..., 0])      # green spill on the waving hand
    s = i.max(2) - i.min(2); hole = np.zeros(a.shape, bool)
    for x0, x1, y0, y1 in ((384, 412, 1130, 1335), (672, 698, 1130, 1335), (522, 548, 1395, 1470), (360, 378, 1385, 1420), (700, 716, 1385, 1420)):      # pale slivers left between the arms and the body
        hole[y0:y1, x0:x1] = ((s < 34) & (i.max(2) > 175))[y0:y1, x0:x1]
    a[cv2.dilate(hole.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0] = 0; a = cv2.GaussianBlur(cv2.erode(a, np.ones((3, 3), np.uint8)), (0, 0), .7); return np.dstack([i, a * 255]).clip(0, 255).astype(np.uint8)


def loop():
    """the pair of frames in the steady fire that join best (before he lifts the hand)."""
    S = {n: cv2.resize(cv2.imread(os.path.join(RW, "f2", "%03d.png" % n)), (270, 480)).astype(np.float32) for n in range(44, 121)}; return min((np.abs(S[a] - S[b]).mean(), a, b) for a in range(46, 53) for b in range(60, 69))


def webm(frames, out):
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", "1080x1920", "-r", "24", "-i", "-", "-c:v", "libvpx-vp9", "-pix_fmt", "yuva420p", "-crf", "24", "-b:v", "0", "-row-mt", "1", "-cpu-used", "4", out], stdin=subprocess.PIPE)
    for n in frames:
        p.stdin.write(key(n).tobytes())
    p.stdin.close(); p.wait()


if __name__ == "__main__":
    d, a, b = loop(); print("loop", a, b, "%.2f" % d); webm(range(1, 122), os.path.join(H, "runway_cain", "mike_burning.webm")); webm(range(a, b), os.path.join(H, "runway_cain", "mike_burning_loop.webm"))
