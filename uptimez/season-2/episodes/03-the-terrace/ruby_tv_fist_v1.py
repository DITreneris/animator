"""Ruby TV, the fist, from Tomas's Gemini take (fist_take1.mp4): flirt + raise + slam (frames 14-38) -> his own POW painting on the hit -> POW! over the block."""
import sys, ruby_tv_opening_v2 as O
from ruby_tv_opening_v2 import *
@once
def fist():
    c = cv2.VideoCapture("/home/claude/ag/out/e03/gemini_video/fist_take1.mp4"); F = []
    while True:
        k, f = c.read()
        if not k: return F
        F.append(f)
def up(d):
    a = cv2.resize(fist()[min(38, round(14 + d * 1.6))], (W, H), interpolation=cv2.INTER_LANCZOS4); a = cv2.addWeighted(a, 1.45, cv2.GaussianBlur(a, (0, 0), 2.2), -.45, 0); return show(cam(a, 1000, 505, 880))
def crash(d):
    j = settle(d, 22, 1.7, .3); x, y = shake(d, 34); im = base("pow")
    im = bend(im, (ell(335, 940, 44, 70, 14), 330, 1010, -.4 * j, 0, -.6 * abs(j))); return show(cam(im, 960, 530 + x, 870 + y))
SH = [(up, 16), (crash, 8), (spow, 11)]
if __name__ == "__main__":
    o = sys.argv[1]; i = 0
    with open(o + "/list.txt", "w") as t:
        for f, n in SH:
            for d in range(n): cv2.imwrite(o + "/%03d.png" % i, f(d), [cv2.IMWRITE_PNG_COMPRESSION, 1]); t.write("file '%03d.png'\nduration 0.0666666667\n" % i); i += 1
        t.write("file '%03d.png'\nduration 0.0666666667\n" % (i - 1))
