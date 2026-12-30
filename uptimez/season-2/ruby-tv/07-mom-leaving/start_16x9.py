"""The first frame for a Gemini video, 16:9: the guards carry Mom, armchair and all, out of the studio to the right. No text.   UPTIMEZ_CANON=<uptimez> python3 start_16x9.py <out.png> [green]"""
import sys, os; GREEN = 'green' in sys.argv; O = os.path.abspath(sys.argv[1]); sys.argv = ["x", "/tmp/mom-leaving"]
from board import *
X0, Y0, CW, CH = -190, 545, 2816, 1584; G = 250; FEET = 2060                      # the picture's window on the studio, plate pixels
both = PT.bare(PT.L_, PT.R_); a = PT.bare(PT.R_); q = both.copy(); q[1264:] = both[1264:, 500:501]                                            # no table in the walls we add
im = np.hstack([q[:, ::-1][:, -400:], a, q[:, ::-1]])[:, :400 + 1512 + 1512].astype(np.uint8); OX = 400
im[2060:] = np.median(im[2040:2060], (0, 1))
def lay(l, dx=0):
    global im
    x = OX + dx; w = 1512; x1 = min(im.shape[1], x + w); im[:, x:x1] = over(im[:, x:x1], l[:, :x1 - x])
def shade(x, y, w): global im; o = im.copy(); cv2.ellipse(o, (OX + x, y), (w, 24), 0, 0, 360, (38, 30, 120), -1, cv2.LINE_AA); im = cv2.addWeighted(im, .55, o, .45, 0)
if GREEN: im[:] = (0, 255, 0); X0 = 240                                          # the three alone, same size, more room on the right to walk out
else: lay(CL); lay(fig(16, "ruby")); shade(1180 + G, FEET - 45, 330)
g1, f1_ = guard(735, FEET, (922, 1600)); g2, f2_ = guard(675, FEET, (624, 1612), flip=True)          # the second man on his own sheet, 800 px to the right
if GREEN:                                                                          # the rig's soft shadows would stay as dark green
    for g in (g1, g2): g[g[..., 3] < 90] = 0
lay(g1, G); lay(g2, G + 800); lay(move(stack(CR, fig(15, "mom")), -100, -140, -5, (1180, 1600)), G + 100); lay(f1_, G); lay(f2_, G + 800)
c = im[Y0:Y0 + CH, OX + X0:OX + X0 + CW]; print(c.shape); cv2.imwrite(O, cv2.resize(c, (1920, 1080), interpolation=cv2.INTER_AREA))
