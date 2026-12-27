"""Ruby TV v2: the evening as Ruby tells it. 18.0 s, 270 drawings. The action is Tomas's four Gemini takes; nothing sways: pose to pose, still between.
  python3 ruby_tv_terrace_v2.py <dir> [shot ...] | list"""
import sys
import e03_film_v1 as M
from ruby_tv_opening_v2 import *
import ruby_tv_opening_v2 as O, ruby_tv_fist_v1 as FI, ruby_tv_napkins_v1 as NA
SAY["forgive"] = ("I forgive her.", "say", 5)
CUTS = [("throw", 0, 12), ("hit", 12, 8), ("studio", 20, 17), ("fist", 37, 23), ("crash", 60, 8), ("pow", 68, 11), ("naps", 79, 38), ("slow", 117, 18), ("hit2", 135, 8), ("shout", 143, 14), ("cry", 157, 56), ("say", 213, 28), ("lips", 241, 29)]
def up2(a, u=1.45): a = cv2.resize(a, (W, H), interpolation=cv2.INTER_LANCZOS4); return cv2.addWeighted(a, u, cv2.GaussianBlur(a, (0, 0), 2.2), 1 - u, 0)
def fist(d): return show(cam(up2(FI.fist()[min(38, round(2 + d * 1.6))]), 1000, 505, 880))
def slow(d):
    """the throw once more, slowly and closer: the first time was the teaser, here it happens."""
    return show(cam(up2(O.take()[min(65, 47 + d)]), 860 - 5 * d, 590, 760))
def hit2(d): return show(cam(drops(wine(base("close"), 60), d, ((640, 930, 13, 1), (800, 900, 11, 0), (720, 1010, 12, 2))) if False else drops(base("close"), d, ((640, 930, 13, 1), (800, 900, 11, 0), (720, 1010, 12, 2))), 660, 690 + shake(d, 14)[0], 740 + shake(d, 14)[1]))
def shout(d):
    """three jabs of the finger, the head thrown with each, still between."""
    q = d % 5; p = (1., .75, .35, 0, 0)[q]; im = base("shout"); im = bend(im, (ell(265, 740, 200, 190, 44), 270, 920, -3.2 * p, 11 * p, 4 * p), (ell(300, 850, 64, 48, 18), 300, 815, 0, 0, 0, 1 + .06 * p, 1 + .28 * p), (ell(570, 905, 75, 60, 28), 500, 990, 0, 12 * p, 0), (ell(655, 640, 120, 150, 26), 670, 830, 2.4 * p, 6 * p, 0)); return show(cam(im, 900 - 40 * (d // 5), 470, 860))
@once
def hug():
    c = cv2.VideoCapture("/home/claude/ag/out/e03/gemini_video/hug_take1.mp4"); F = []
    while True:
        k, f = c.read()
        if not k: return F
        F.append(f)
def cry(d): i = min(92, round(6 + d * 1.6)); x, y = shake(d - 6, 10) if d >= 6 else (0, 0); return show(cam(up2(hug()[i]), 1040, 535 + x, 860 + y))
def say(d):
    im = base("R24"); im = mouth(im, "forgive", d, 281, 663, 158, (194, 640, 370, 732), (150, 640)); e = code("forgive", d)[1]
    im = bend(im, (ell(270, 520, 250, 260, 60), 280, 790, 2.4 * e - keys(d, (2, 0), (5, 3.2), (19, 3.2), (22, 0)), 0, 5 * e), (ell(330, 860, 100, 85, 50), 480, 1000, 0, 0, -keys(d, (1, 0), (4, 9), (19, 9), (22, 0)))); im = lid(im, [(208, 555, 50, 32), (352, 555, 50, 32)], bl(d, 20), px(im, 280, 600)); im = show(im, d < 24); return K.cap(im, "ruby", "I forgive her.") if said("forgive", d) else im
sys.path.insert(0, HERE + "/../../characters/ruby_library/runway")
LP = [0, 2, 3, 5, 6, 8, 10, 11, 13, 15, 20, 22, 24, 27, 29, 62, 65, 67, 69, 71, 73, 75, 77, 80, 80, 80, 80, 80, 80]
def lips(d):
    """the library's own gag (characters/ruby_library/runway, 24 Dec): off air, on the phone, painting her lips; the lamp comes on and the hand slips."""
    import ruby_phone as RP
    z = 1.7; j = settle(d - 21, 16, 1.9, .35) if d >= 21 else 0; im = cv2.warpAffine(up2(RP.frame(LP[d])) if False else RP.frame(LP[d]), np.float32([[z, 0, 540 - 384 * z], [0, z, 205 + .6 * j]]), (W, H), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE); im = cv2.addWeighted(im, 1.4, cv2.GaussianBlur(im, (0, 0), 2.4), -.4, 0)
    return show(im, d >= 18)
DRAW = {"throw": wide_throw, "hit": O.hit, "studio": studio, "fist": fist, "crash": FI.crash, "pow": spow, "naps": NA.fall_, "slow": slow, "hit2": hit2, "shout": shout, "cry": cry, "say": say, "lips": lips}
M.CUTS, M.DRAW = CUTS, DRAW
if __name__ == "__main__": M.main()
