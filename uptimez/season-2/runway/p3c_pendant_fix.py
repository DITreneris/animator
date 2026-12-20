"""P3c (Runway take v1, Ruby leans to a guest, R01 -> R02): R02's library paint carries a red pendant Gemini added
(not Ruby's canon chain), so it pops in at ~1.6 s. Per frame: the red drop and its dark rim in the neck box are
inpainted from the skin around; the gold chain stays. 720x1280 in, 1080x1920 30 fps out.
  python3 p3c_pendant_fix.py <take.mp4> <out.mp4> [<strip.png>]"""
import sys, subprocess
import cv2, numpy as np

BOX = (270, 440, 440, 600)                          # x0, y0, x1, y1 at 720x1280: below the lips, left of the mic


def fix(fr, idx=99):
    x0, y0, x1, y1 = BOX
    roi = fr[y0:y1, x0:x1]
    b, g, r = [roi[..., i].astype(int) for i in range(3)]
    red = ((r > 140) & (g < 90) & (b < 100) & (r - g > 90)).astype(np.uint8)
    if red.sum() < 20 or idx < 24:                  # before 1 s the mic and the nails sit in the box; no pendant yet
        return fr, 0
    red = cv2.morphologyEx(red, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(red)
    keep = np.zeros_like(red)
    for i in range(1, n):
        if 12 <= st[i, 4] <= 1500 and st[i, 2] < 60 and st[i, 3] < 70:   # a drop, not the mic or a hand
            keep[lab == i] = 1
    if keep.sum() == 0:
        return fr, 0
    m = cv2.dilate(keep, np.ones((3, 3), np.uint8), iterations=7)
    ys, xs = np.nonzero(keep)                       # the bail above the drop: the box grows 12 px up
    m[max(0, ys.min() - 14):ys.min(), max(0, xs.min() - 3):xs.max() + 4] = 1
    m = m * 255
    out = fr.copy()
    ring = cv2.dilate(m, np.ones((3, 3), np.uint8), iterations=6) & ~m      # the skin around the hole: its median fills it
    rr = roi[ring > 0].astype(int)
    skin = rr[(rr[:, 2] > 190) & (rr[:, 1] > 130) & (rr[:, 1] < 200) & (rr[:, 0] < 170)]
    col = np.median(skin, axis=0) if len(skin) > 20 else np.array([130, 171, 236])
    a = cv2.GaussianBlur((m > 0).astype(np.float32), (5, 5), 0)[..., None]
    patch = roi.astype(np.float32) * (1 - a) + col[None, None, :] * a
    out[y0:y1, x0:x1] = patch.astype(np.uint8)
    return out, int(keep.sum())


if __name__ == "__main__":
    src, dst = sys.argv[1], sys.argv[2]
    cap = cv2.VideoCapture(src)
    frames, hits = [], []
    while True:
        ok, fr = cap.read()
        if not ok:
            break
        f2, n = fix(fr, len(frames)); frames.append(f2); hits.append(n)
    h, w = frames[0].shape[:2]
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{w}x{h}", "-r", "24",
                          "-i", "-", "-vf", "scale=1080:1920:flags=lanczos,fps=30,setsar=1", "-c:v", "libx264", "-preset",
                          "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", "-color_primaries", "bt709", "-color_trc", "bt709",
                          "-colorspace", "bt709", "-an", dst], stdin=subprocess.PIPE)
    for f in frames:
        p.stdin.write(f.tobytes())
    p.stdin.close(); p.wait()
    print("frames", len(frames), "with pendant", sum(1 for x in hits if x), "max px", max(hits))
    if len(sys.argv) > 3:
        idx = [0, 38, 48, 58, 77, 96]
        tiles = [cv2.resize(frames[i][380:640, 220:520], (300, 260)) for i in idx]
        cv2.imwrite(sys.argv[3], np.hstack(tiles))
