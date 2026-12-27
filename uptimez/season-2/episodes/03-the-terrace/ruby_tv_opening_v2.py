"""Ruby TV opening from Tomas's Gemini take (wine_take1.mp4, 24 fps): wide throw (frames 46-64) -> his close painting on the hit -> studio. No idle sway."""
import sys, ruby_tv_terrace_v1 as V
from ruby_tv_terrace_v1 import *
TAKE = "/home/claude/ag/out/e03/gemini_video/wine_take1.mp4"
@once
def take():
    c = cv2.VideoCapture(TAKE); F = []
    while True:
        k, f = c.read()
        if not k: return F
        F.append(f)
def wide_throw(d):
    a = cv2.resize(take()[round(46 + d * 1.6)], (W, H), interpolation=cv2.INTER_LANCZOS4); a = cv2.addWeighted(a, 1.45, cv2.GaussianBlur(a, (0, 0), 2.2), -.45, 0); x, y = shake(d - 8, 14) if d >= 8 else (0, 0); return show(cam(a, 930, 520 + x, 890 + y))
def hit(d):
    j = settle(d, 11, 1.5, .42); im = bend(base("close"), (ell(700, 690, 230, 220, 60), 690, 900, .26 * j, .5 * j, 0)); im = drops(im, d, ((640, 930, 13, 1), (800, 900, 11, 0), (720, 1010, 12, 2))); x, y = shake(d, 20); return show(cam(im, 800, 660 + x, 820 + y))
def studio(d):
    j = settle(d, 16, 1.2, .3); im = bend(base("R25"), (poly(((-20, 270), (540, 270), (560, 1200), (430, 1340), (100, 1340), (-20, 1100)), 60), 285, 1340, .05 * j, 0, 0)); return show(cam(im, 1080 if d < 9 else 760, 540 if d < 9 else 390, 960 if d < 9 else 730))
SH = [(wide_throw, 12), (hit, 8), (studio, 17)]
if __name__ == "__main__":
    o = sys.argv[1]; i = 0
    with open(o + "/list.txt", "w") as t:
        for f, n in SH:
            for d in range(n): cv2.imwrite(o + "/%03d.png" % i, f(d), [cv2.IMWRITE_PNG_COMPRESSION, 1]); t.write("file '%03d.png'\nduration 0.0666666667\n" % i); i += 1
        t.write("file '%03d.png'\nduration 0.0666666667\n" % (i - 1))
