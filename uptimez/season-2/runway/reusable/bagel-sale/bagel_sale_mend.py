"""The take, 720 -> 1080: what does not move comes from the 1080 key, what moves from the take. TAKE=<the mp4> python3 bagel_sale_mend.py -> bagel_sale.webm, bagel_sale_zoom.webm"""
import os, subprocess, cv2, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); F = []; c = cv2.VideoCapture(os.environ.get("TAKE", ""))
while c.isOpened():
    ok, i = c.read()
    if not ok: break
    F.append(i)
KEY = cv2.imread(os.path.join(H, "bagel_sale_first.png")); W, HH = 1080, 1920; base = F[0] if F else None


def frame(i):
    d = cv2.absdiff(cv2.GaussianBlur(F[i], (5, 5), 0), cv2.GaussianBlur(base, (5, 5), 0)).max(2); m = (d > 15).astype(np.uint8); m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)); m = cv2.dilate(cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((21, 21), np.uint8)), np.ones((13, 13), np.uint8)); a = cv2.GaussianBlur(cv2.resize(m.astype(np.float32), (W, HH)), (0, 0), 4)[..., None]; up = cv2.resize(F[i], (W, HH), interpolation=cv2.INTER_LANCZOS4); up = cv2.addWeighted(up, 1.45, cv2.GaussianBlur(up, (0, 0), 1.6), -.45, 0); return (KEY * (1 - a) + up * a).astype(np.uint8)


ez = lambda u: (lambda q: q * q * (3 - 2 * q))(min(1., max(0., u)))
def push(im, u, to=(36, 262, 650)):
    """u 0 the whole street, 1 Benny, his empty palm and the Client's head."""
    w = W + (to[2] - W) * u; x, y = to[0] * u, to[1] * u; return cv2.warpAffine(im, np.float32([[W / w, 0, -x * W / w], [0, W / w, -y * W / w]]), (W, HH), flags=cv2.INTER_CUBIC)


if __name__ == "__main__":
    G = [frame(i) for i in range(len(F))]
    for n, f in (("bagel_sale", lambda i: G[i]), ("bagel_sale_zoom", lambda i: push(G[i], ez((i - 14) / 26.)))):
        p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1080x1920", "-r", "24", "-i", "-", "-c:v", "libvpx-vp9", "-crf", "16", "-b:v", "0", "-row-mt", "1", "-cpu-used", "3", "-pix_fmt", "yuv420p", os.path.join(H, n + ".webm")], stdin=subprocess.PIPE); [p.stdin.write(f(i).tobytes()) for i in range(len(G))]; p.stdin.close(); p.wait()
    b = cv2.resize(KEY, (720, 1280), interpolation=cv2.INTER_AREA); print("key vs frame 0", cv2.absdiff(b, base).mean(), len(G))
