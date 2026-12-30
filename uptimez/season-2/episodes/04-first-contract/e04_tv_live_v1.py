"""E04 6.2, Ruby's show on the CEO office TV is a real moving picture (Tomas 30 Dec: "the still was made to sway, but we have one where she
moves"). The footage is his own Runway take of E02 (runway-Flat_2D_sss.mp4, 720x1280, 24 fps): Don speaks into the microphone and Ruby's hair is
blown back. Only the people are shown (16:9), over it the same red crawl as the still, WANT TO BE FOUND?. d = drawing of the shot, 15 a second.
Crops of the frames used are kept in set/tv_live/ (python3 e04_tv_live_v1.py <clip.mp4> writes them)."""
import os, sys, cv2, numpy as np
import e04_office_tv_v1 as OT
HERE = os.path.dirname(os.path.abspath(__file__)); DIR = os.path.join(HERE, "set/tv_live"); W, H = 1080, 1920
START, STEP, N, Y0 = 19, 24 / 15., 23, 331
_c = {}
def pic(d):
    if d not in _c:
        g = cv2.imread(os.path.join(DIR, "tv_%02d.jpg" % min(d, N - 1))); g = cv2.resize(g, (1080, 608), interpolation=cv2.INTER_CUBIC); b = cv2.imread(OT.PIC); g[486:] = b[486:]; _c[d] = g
    return _c[d]
def screen(im, d):
    """im: the office before any camera; the TV's glass gets drawing d, dimmed and with the same sheen as before"""
    if "q" not in _c:
        q = OT.screen_quad(cv2.resize(cv2.imread(OT.PLATE), (W, H), interpolation=cv2.INTER_AREA)); M = cv2.getPerspectiveTransform(np.float32([[0, 0], [1080, 0], [1080, 608], [0, 608]]), q)
        a = cv2.GaussianBlur(cv2.warpPerspective(np.full((608, 1080), 255, np.uint8), M, (W, H)), (3, 3), 0).astype(np.float32) / 255; yy, xx = np.mgrid[0:H, 0:W]; s = np.where(np.abs((xx - q[0][0]) + (yy - q[0][1]) * .9 - (q[2][0] - q[0][0]) * .35) < 90, 18, 0).astype(np.float32)
        _c["q"] = M, a[..., None], cv2.GaussianBlur(s, (61, 61), 0)[..., None]
    M, a, s = _c["q"]; w = np.clip(cv2.warpPerspective(pic(d), M, (W, H), flags=cv2.INTER_AREA).astype(np.float32) * .92 + s, 0, 255); return (im * (1 - a) + w * a).astype(np.uint8)
if __name__ == "__main__":
    os.makedirs(DIR, exist_ok=True); c = cv2.VideoCapture(sys.argv[1]); fr = []
    while True:
        ok, f = c.read()
        if not ok: break
        fr.append(f)
    for d in range(N): cv2.imwrite(os.path.join(DIR, "tv_%02d.jpg" % d), fr[int(round(START + d * STEP))][Y0:Y0 + 405], [cv2.IMWRITE_JPEG_QUALITY, 93])
