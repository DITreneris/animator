"""Dr. Otto's mask: the Runway take -> clean clear-ground clips (VP9 with alpha, 1080x1920, 24 fps).   python3 otto_key.py take.mp4
Colours brought back to his library cells, the specks by the fingers inked over, the collar's step closed, magenta out (../suzan-walk/walk_key.py)."""
import os, sys, subprocess, cv2, numpy as np
G_ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(G_, '..', 'suzan-walk'))
from walk_key import key, read
PAIR = [((165, 200, 248), (167, 194, 240)), ((237, 195, 150), (234, 192, 155)), ((165, 216, 255), (173, 212, 250)), ((240, 229, 226), (233, 220, 217)), ((252, 240, 220), (250, 236, 217)), ((200, 153, 109), (197, 155, 118)), ((67, 61, 59), (79, 70, 71)), ((26, 27, 40), (43, 43, 55))]      # ours, the take's (BGR)
LUT = np.stack([np.clip(np.polyval(np.polyfit([p[1][c] for p in PAIR], [p[0][c] for p in PAIR], 1), np.arange(256)), 0, 255) for c in range(3)], 1).astype(np.uint8); INKC = (24, 26, 40)
def clean(f, i):
    k = key(f); a = k[..., 3]; c = np.dstack([LUT[k[..., j], j] for j in range(3)])
    if 28 <= i <= 52:
        y0, y1, x0, x1 = 900, 1260, 470, 600; z = c[y0:y1, x0:x1]; n, l, s, _ = cv2.connectedComponentsWithStats((z.min(2) > 118).astype(np.uint8), connectivity=4)
        for j in range(1, n):
            if s[j, 4] < 170 and 0 < s[j, 0] and s[j, 0] + s[j, 2] < x1 - x0: z[cv2.dilate((l == j).astype(np.uint8), np.ones((3, 3), np.uint8)) > 0] = INKC
    if i < 38:
        for m in (0, 1):
            if m == 0 and 24 <= i <= 37: continue
            P = np.array([(474, 1104), (494, 1104), (507, 1140), (495, 1140)]); P = P if m == 0 else np.array([(1083 - x, y) for x, y in P]); cv2.fillPoly(c, [P.astype(np.int32)], INKC, cv2.LINE_AA)
    return np.dstack([c, a])
def save(F, name):
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', '1080x1920', '-r', '24', '-i', '-', '-c:v', 'libvpx-vp9', '-pix_fmt', 'yuva420p', '-crf', '16', '-b:v', '0', '-row-mt', '1', '-cpu-used', '4', os.path.join(G_, name)], stdin=subprocess.PIPE)
    for f in F: p.stdin.write(f.tobytes())
    p.stdin.close(); p.wait()
if __name__ == '__main__':
    F, _ = read(sys.argv[1]); K = [clean(f, i) for i, f in enumerate(F)]; print(len(K)); save(K, 'otto_mask_full.webm'); save(K[14:48], 'otto_mask_pull.webm'); save(K[48:80], 'otto_thumb_up.webm')
    if len(sys.argv) > 2:
        r = []
        for i in (0, 24, 30, 34, 38, 44, 50, 56, 60, 90): q = np.full((1920, 1080, 3), (190, 205, 180), np.uint8); a = K[i][..., 3:] / 255.; q = (q * (1 - a) + K[i][..., :3] * a).astype(np.uint8); r.append(cv2.resize(q[400:1920], (384, 540), interpolation=3))
        cv2.imwrite(sys.argv[2], np.vstack([np.hstack(r[:5]), np.hstack(r[5:])]))
